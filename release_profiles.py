plates = [1,2,3,4,5]
ratios = {
    1:'1:1',
    2:'1:3',
    3:'1:5',
    4:'3:1',
    5:'5:1'
}

b_ct = pd.DataFrame()
m_ct = pd.DataFrame()
# Getting controls for blood and mucus
for plate_num in range(1,4):
    plate1 = pd.read_csv(f"https://raw.githubusercontent.com/SanatRao13/engr100-finalproj/main/ENGR100_Plate{plate_num}Data.csv")
    plate1 = plate1.drop(columns=['Unnamed: 0'])

    #assemble b_ct and m_ct in order to graph as controls in the next for loop
    plate1_blood = plate1.iloc[3].reset_index(drop=True)
    plate1_mucus = plate1.iloc[7].reset_index(drop=True)

    # add above rows to b_ct and m_ct dfs
    b_ct = pd.concat([b_ct, plate1_blood], axis=1)
    m_ct = pd.concat([m_ct, plate1_mucus], axis=1)

b_ct = b_ct.T.reset_index(drop=True)
m_ct = m_ct.T.reset_index(drop=True)

b_ct.loc[4] = b_ct.loc[:3].mean()
m_ct.loc[4] = m_ct.loc[:3].mean()
b_ct = b_ct.reset_index(drop=True)
m_ct = m_ct.reset_index(drop=True)

b_ct = b_ct.iloc[:,:10]
m_ct = m_ct.iloc[:,:10]

b_ct = dye_mass(b_ct)*0.2
m_ct = dye_mass(m_ct)*0.2

cr_bct = b_ct.astype(float).cumsum(axis=1)
cr_bct = cr_bct.sub(cr_bct.iloc[:,0], axis=0)
ncr_bct = cr_bct.div(cr_bct.max(axis=1), axis=0)

cr_mct = m_ct.astype(float).cumsum(axis=1)
cr_mct = cr_mct.sub(cr_mct.iloc[:,0], axis=0)
ncr_mct = cr_mct.div(cr_mct.max(axis=1), axis=0)

sds_bct = b_ct.iloc[:3].std(axis=0)
sds_mct = m_ct.iloc[:3].std(axis=0)
nsds_bct = ncr_bct.iloc[:3].std(axis=0)
nsds_mct = ncr_mct.iloc[:3].std(axis=0)

for plate_num in plates:
    plate1 = pd.read_csv(f"https://raw.githubusercontent.com/SanatRao13/engr100-finalproj/main/ENGR100_Plate{plate_num}Data.csv")
    plate1 = plate1.drop(columns=['Unnamed: 0'])

    ser = []
    for col in plate1.columns:
        ser.append(plate1[col].mean())
    ser = pd.Series(ser)

    plate1_blood = plate1.iloc[:3].reset_index(drop=True)
    plate1_blood = plate1_blood.drop(columns=['12'])
    plate1_mucus = plate1.iloc[4:7].reset_index(drop=True)
    for col in plate1_mucus.columns:
        plate1_mucus[col] = plate1_mucus[col].sub(plate1_mucus['12'], axis=0)
    plate1_mucus = plate1_mucus.drop(columns=['12'])

    plate1_blood.loc[4] = plate1_blood.loc[:3].mean()
    plate1_mucus.loc[4] = plate1_mucus.loc[:3].mean()

    plate1_blood = plate1_blood.reset_index(drop=True)
    plate1_mucus = plate1_mucus.reset_index(drop=True)

    plate1_blood = plate1_blood.iloc[:,:10]
    plate1_mucus = plate1_mucus.iloc[:,:10]

    plate1_blood = dye_mass(plate1_blood)*0.2
    plate1_mucus = dye_mass(plate1_mucus)*0.2

    print("\n\n")

    cr_p1b = plate1_blood.astype(float).cumsum(axis=1)
    cr_p1b = cr_p1b.sub(cr_p1b.iloc[:,0], axis=0)
    ncr_p1b = cr_p1b.div(cr_p1b.max(axis=1), axis=0)

    cr_p1m = plate1_mucus.astype(float).cumsum(axis=1)
    cr_p1m = cr_p1m.sub(cr_p1m.iloc[:,0], axis=0)
    ncr_p1m = cr_p1m.div(cr_p1m.max(axis=1), axis=0)


    # get stdevs of each of the 4 different plots to plot error bars
    sds_blood = plate1_blood.iloc[:3].std(axis=0)
    sds_mucus = plate1_mucus.iloc[:3].std(axis=0)

    # get stdevs for normalized cumulative release plots
    nsds_blood = ncr_p1b.iloc[:3].std(axis=0)
    nsds_mucus = ncr_p1m.iloc[:3].std(axis=0)

    # graph w error bars
    times = [0,10]
    fig, (plt1, plt2) = plt.subplots(1, 2, figsize=(15, 6))

  
    times.extend([5*x+15 for x in range(len(cr_p1b.columns)-2)])

    if plate_num != 5:
        plt1.errorbar(times, ncr_p1b.iloc[3].T, fmt='ro-', yerr=nsds_blood, label=f'Plate {ratios[plate_num]}, Blood Sim', capsize=5)
        plt1.errorbar(times, ncr_p1m.iloc[3].T, fmt='yo-', yerr=nsds_mucus, label=f'Plate {ratios[plate_num]}, Mucus Sim', capsize=5)
        plt1.errorbar(times, ncr_bct.iloc[3].T, fmt='bx-', yerr=nsds_bct, label=f'Plate {ratios[plate_num]}, Blood Control', capsize=5)
        plt1.errorbar(times, ncr_mct.iloc[3].T, fmt='kx-', yerr=nsds_mct, label=f'Plate {ratios[plate_num]}, Mucus Control', capsize=5)
        plt1.set_title(f"Normalized Cumulative\nRelease Profiles\n({ratios[plate_num]} of PVA:Alg)")
        plt1.set_xticks(np.arange(0, 50, 5))
        plt1.set_yticks(np.arange(-0.1, 1.2, 0.1))
        plt1.set_xlabel("Release Time (min)")
        plt1.set_ylabel("Normalized Cumulative Release (au)")
        plt1.legend()
        plt1.grid()

        plt2.errorbar(times, cr_p1b.iloc[3].T, fmt='ro-', yerr=sds_blood, label=f'Plate {ratios[plate_num]}, Blood Sim', capsize=5)
        plt2.errorbar(times, cr_p1m.iloc[3].T, fmt='yo-', yerr=sds_mucus, label=f'Plate {ratios[plate_num]}, Mucus Sim', capsize=5)
        plt2.errorbar(times, cr_bct.iloc[3].T, fmt='bx-', yerr=sds_bct, label=f'Plate {ratios[plate_num]}, Blood Control', capsize=5)
        plt2.errorbar(times, cr_mct.iloc[3].T, fmt='kx-', yerr=sds_mct, label=f'Plate {ratios[plate_num]}, Mucus Control', capsize=5)
        plt2.set_title(f"Cumulative\nRelease Profiles\n({ratios[plate_num]} of PVA:Alg)")
        plt2.set_xticks(np.arange(0, max(times)+5, 5))
        plt2.set_yticks(np.arange(0, 0.20, 0.01))
        plt2.set_xlabel("Release Time (min)")
        plt2.set_ylabel("Cumulative Release (mg)")
        plt2.legend()
        plt2.grid()

        fig.show()
    else:
        plt1.errorbar(times, ncr_p1b.iloc[3].T, fmt='ro-', yerr=nsds_blood, label=f'Plate {ratios[plate_num]}, Blood Sim', capsize=5)
        plt1.errorbar(times, ncr_p1m.iloc[3].T, fmt='yo-', yerr=nsds_mucus, label=f'Plate {ratios[plate_num]}, Mucus Sim', capsize=5)
        plt1.errorbar(times, ncr_bct.iloc[3].T, fmt='bx-', yerr=nsds_bct, label=f'Plate {ratios[plate_num]}, Blood Control', capsize=5)
        plt1.errorbar(times, ncr_mct.iloc[3].T, fmt='kx-', yerr=nsds_mct, label=f'Plate {ratios[plate_num]}, Mucus Control', capsize=5)
        plt1.set_title(f"Normalized Cumulative\nRelease Profiles\n({ratios[plate_num]} of PVA:Alg)")
        plt1.set_xticks(np.arange(0, max(times)+5, 5))
        plt1.set_xlabel("Release Time (min)")
        plt1.set_ylabel("Normalized Cumulative Release (au)")
        plt1.legend()
        plt1.grid()

        plt2.errorbar(times, cr_p1b.iloc[3].T, fmt='ro-', yerr=sds_blood, label=f'Plate {ratios[plate_num]}, Blood Sim', capsize=5)
        plt2.errorbar(times, cr_p1m.iloc[3].T, fmt='yo-', yerr=sds_mucus, label=f'Plate {ratios[plate_num]}, Mucus Sim', capsize=5)
        plt2.errorbar(times, cr_bct.iloc[3].T, fmt='bx-', yerr=sds_bct, label=f'Plate {ratios[plate_num]}, Blood Control', capsize=5)
        plt2.errorbar(times, cr_mct.iloc[3].T, fmt='kx-', yerr=sds_mct, label=f'Plate {ratios[plate_num]}, Mucus Control', capsize=5)
        plt2.set_title(f"Cumulative\nRelease Profiles\n({ratios[plate_num]} of PVA:Alg)")
        plt2.set_xticks(np.arange(0, max(times)+5, 5))
        plt2.set_xlabel("Release Time (min)")
        plt2.set_ylabel("Cumulative Release (mg)")
        plt2.legend()
        plt2.grid()

        fig.show()   

    print(f"Plate {plate_num} AUC Scores:")
    # Full Test Length AUC Calcs
    auc_b = np.trapezoid(ncr_p1b, x=pd.Series(times)/pd.Series(times).max(), axis=1)
    auc_m = np.trapezoid(ncr_p1m, x=pd.Series(times)/pd.Series(times).max(), axis=1)
    auc_bct = np.trapezoid(ncr_bct, x=pd.Series(times)/pd.Series(times).max(), axis=1)
    auc_mct = np.trapezoid(ncr_mct, x=pd.Series(times)/pd.Series(times).max(), axis=1)
    auc_diff = auc_b - auc_m
    print(f"Blood Sim: {auc_b[-1]}")
    print(f"Mucus Sim: {auc_m[-1]}")
    print(f"Blood Control: {auc_bct[-1]}")
    print(f"Mucus Control: {auc_mct[-1]}")
    print(f"Difference: {auc_diff[-1]}")

    #10 minute AUC Calcs
    auc_b = np.trapezoid(ncr_p1b.iloc[:,:2], x=pd.Series(times[:2])/10, axis=1)
    auc_m = np.trapezoid(ncr_p1m.iloc[:,:2], x=pd.Series(times[:2])/10, axis=1)
    auc_bct = np.trapezoid(ncr_bct.iloc[:,:2], x=pd.Series(times[:2])/10, axis=1)
    auc_mct = np.trapezoid(ncr_mct.iloc[:,:2], x=pd.Series(times[:2])/10, axis=1)
    auc_diff = auc_b - auc_m
    print(f"Short-Term Blood Sim: {auc_b[-1]}")
    print(f"Short-Term Mucus Sim: {auc_m[-1]}")
    print(f"Short-Term Blood Control: {auc_bct[-1]}")
    print(f"Short-Term Mucus Control: {auc_mct[-1]}")
    print(f"Short-Term Difference: {auc_diff[-1]}")
