#second_try_on_rebase
thermo_libs = [

    # 'C1_C2_Fluorine', 
    # 'PFCA_thermo',
    # #'C1_C2_Fluorine', 
    # 'FFCM1(-)',
    # 'NCSU_2025_revised',
    # 'C1_C2_Fluorine', 
    #'PFCA_thermo',
    # 'halogens',
    # 'CHOF_G4',
    # 'CHOCl_G4',
    # 'CHOBr_G4',
    # 'CHOFCl_G4',
    # 'CHOFBr_G4',
    # 'CHOFClBr_G4',
    # 'DFT_QCI_thermo',
    # 'Fluorine',
    # '2-BTP_G4',
    # 'thermo_DFT_CCSDTF12_BAC',
    # 'CurranPentane_edited',
    # 'Klippenstein_Glarborg2016',
    # 'DFT_QCI_thermo',
    # 'CBS_QB3_1dHR',
    # 'BurkeH2O2',
    '/Users/rwest/Code/RMG-Py/testing/think/RMG_libraries/thermo/CombFlame2025_ThinK_1.0.py',
    'primaryThermoLibrary',
]

kinetic_libs = [
    # 'FFCM1(-)',
    # 'CurranPentane_edited',
    # # 'ANL_Brown_pdep', 

    # 'halogens_pdep',
    # # "PFAS_charged_reactions", 
    # # "PFAS_HPL_multiple_matches",
    # 'combustion_core/version5',
    # 'Klippenstein_Glarborg2016',
    # 'BurkeH2O2inN2',
    # 'BurkeH2O2inArHe',
    # 'BurkeH2O2inN2',
]


database(
    thermoLibraries = thermo_libs,
    reactionLibraries = kinetic_libs,
    seedMechanisms = ['/Users/rwest/Code/RMG-Py/testing/think/RMG_libraries/CombFlame2025_ThinK_1.0'], #"ANL_Brown_pdep", "ANL_Brown_pdep_2", 'Brown_difluoromethane_seed'],  # no seed
    kineticsDepositories = ['training'],
    kineticsFamilies = ['default', 'Disproportionation-Y'],
    frequenciesLibraries = ['halogens_G4'],
    kineticsEstimator = 'rate rules',
)

#new F abstraction and H abstraction is retrained. In default and halogens. 

# species(
#     label = 'CH2F2',
#     reactive = True,
#     structure = SMILES('FCF')
# )

species(
    label = 'C3H8',
    reactive = True,
    structure = SMILES('CCC')
)
    
species(
    label = 'O2',
    reactive = True,
    structure = SMILES('[O][O]')
)
    
species(
    label = 'H2O',
    reactive = True,
    structure = SMILES('O')
)
    
species(
    label='Ar',    # argon
    reactive=False,
    structure=SMILES("[Ar]"),
)

species(
    label = 'N2',
    reactive = False,
    structure = SMILES('N#N')
)

# species(
#     label = 'OCHO',
#     reactive = True,
#     structure = adjacencyList("""multiplicity 2
# 1 O u1 p2 c0 {3,S}
# 2 O u0 p2 c0 {3,D}
# 3 C u0 p0 c0 {1,S} {2,D} {4,S}
# 4 H u0 p0 c0 {3,S}""")
# )
    


simpleReactor(
        temperature=[(400,'K'),(1900,'K')], #had this at a max of 2000K, gave error "Reaction system T is above pressure_dependence range."
        pressure= [(1.0,'bar'),(10.0,'bar')],
        nSims=12,
        initialMoleFractions={
        "C3H8": [0.1, 0.25], #  all propane case: {'C3H8(2)': 0.2, 'CH2F2(1)': 0.0, 'O2(3)': 1.0, 'N2': 3.7599999999999993}}
        #"CH2F2": [0,  1.0],   # all CH2F2 case: {'C3H8(2)': 0.0, 'CH2F2(1)': 1.0, 'O2(3)': 1.0, 'N2': 3.76},
        "O2": 1,
        "N2": 3.76,
        },
        terminationConversion={
        'C3H8': 0.999,
        },
        #terminationRateRatio=1e-8,
        #terminationTime=(10,'s'),
        terminationTime=(3,'s'),
        #sensitivity=['C2H6','OH'],
        #sensitivityThreshold=0.001,
        )


model(
    toleranceMoveToCore = 0.1,
    toleranceInterruptSimulation = 0.1,
    maximumEdgeSpecies = 5e5,
    filterReactions = True,
    filterThreshold = 5e8,
    minCoreSizeForPrune = 50,
    minSpeciesExistIterationsForPrune = 4,

    toleranceBranchReactionToCore=0.001, #using recommended values, which are said to be sufficient
    branchingIndex=0.5, #using recommended values,
    branchingRatioMax=1.0, #using recommended values,
)

pressureDependence(
    method='modified strong collision',
    maximumGrainSize=(0.5,'kcal/mol'),
    minimumNumberOfGrains=250,
    temperatures=(300,2000,'K',8), #due to thermo library max pdep=2500K cannot go to 3000K
    pressures=(0.01,100,'bar',5),
    interpolation=('Chebyshev', 6, 4),
    maximumAtoms=16,
)

simulator(
    atol = 1e-16,
    rtol = 1e-08,
    sens_atol = 1e-06,
    sens_rtol = 0.0001,
)

generatedSpeciesConstraints(
    allowed=['input species','seed mechanisms','reaction libraries'],
   # maximumCarbonAtoms=6,
   # maximumOxygenAtoms=4,
   # maximumRadicalElectrons=2,
   # maximumSingletCarbenes=1,
   # maximumCarbeneRadicals=0,
   allowSingletO2 = False,
)

options(
    units = "si",
    generateSeedEachIteration = True,
    generateOutputHTML = False,
    generatePlots = False,
    saveSimulationProfiles = False,
    saveEdgeSpecies = True,
    keepIrreversible = True,
    verboseComments = False,
    generateRMSYAML = True,
    generateCanteraYAML1 = True,
    generateCanteraYAML2 = True,
)
    

###################################################

# How I got the mole fractions: 
#  
# From Eduardo's presentation, I noticed he didn't use air, but instead used an Ar:93 O2:6 mix
#
#    O2/Ar = .06/.93 = 1/15.5     want O2 to be 1 in ratio

# Stoichiometric equation:

#  C3H8 + 5(O2 + 15.5 Ar) -> 3 CO2 + 4 H2O + 15.5 * 5 Ar  
#
# dividing everything by 5 leaves stoichiometric ratios of C3H8/O2/Ar to be .2/1/15.5, although can be anything.
#

#In cantera, I will be using  C3H8/O2/Ar to be 1/5/94,
#