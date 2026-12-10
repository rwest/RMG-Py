#!/usr/bin/env python
# encoding: utf-8

name = "drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0"
shortDesc = "/home/prometheus/Importer/RMG-models-drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt"
longDesc = """
b'Stephen J. Klippenstein, Raghu Sivaramakrishnan, Nicole J. Labbe, Yujie Tao, Michael P. Burke, Sarah N. Elliott, C. Franklin Goldsmith, Clayton R. Mulvihill, Ahren W. Jasper, Branko Ruscic, David H. Bross, Peter Glarborg, Nils Hansen, Judit Z?dor, James A. Miller,\nTheoretically Informed Kinetics (ThInK): Establishing a modern C0-C3 mechanism for combustion modeling,\nCombustion and Flame,\nVolume 282,\n2025,\n114501,\nISSN 0010-2180,\nhttps://doi.org/10.1016/j.combustflame.2025.114501.\n(https://www.sciencedirect.com/science/article/pii/S0010218025005383)\nAbstract: In contrast to the adage ?Models are to be used, not believed?, combustion kinetics models have been intended to be predictive in nature. Theoretical chemical kinetics is now understood to provide a firm foundation for the reaction parameters, thereby facilitating predictive simulations of chemical reactivity, even in regimes that are poorly characterized by chemical kinetic and/or combustion experiments. We describe here a theory-informed kinetics model (ThInK) for small molecule combustion chemistry (H2 and C1 ? C3 species) that is based on the prodigious use of theoretical predictions for reaction rate coefficients, thermochemistry, and transport parameters. The distinct features of this kinetics model, which was developed over the course of several decades, are illustrated through simulations of flame propagation and auto-ignition.\nNovelty and significance statement\nThe novelty of the ?ThInK? C0?C3 mechanism is that an overwhelming number of its parameters are derived from a priori theoretical predictions. It marks a significant departure from traditional models that rely heavily on experimental data and adjusted or empirical parameters. This advancement represents a transformative step in the modeling of combustion kinetics, providing an exceptionally robust small-molecule core mechanism upon which larger models can be based.\nKeywords: Master equation; Prompt dissociation; Energy transfer; Flames; Ignition\n'
"""
entry(
    index = 0,
    label = "H2O",
    molecule = 
"""
1 O u0 p2 c0 {2,S} {3,S}
2 H u0 p0 c0 {1,S}
3 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.20148,-0.00205584,6.56547e-06,-5.52907e-09,1.78283e-12,-30295.1,-0.860611], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[2.73118,0.00295137,-8.3536e-07,1.26089e-10,-8.40532e-15,-29917,6.55183], Tmin=(1000,'K'), Tmax=(6000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (6000,'K'),
        E0 = (-251.854,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (58.2013,'J/mol/K'),
    ),
    shortDesc = """ATcT""",
    longDesc = 
"""
ATcT
H2O <g> ATcT ver. 1.122, DHf298 = -241.834 ± 0.026 kJ/mol - fit FEB15.
O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 1,
    label = "H2",
    molecule = 
"""
1 H u0 p0 c0 {2,S}
2 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.37694,0.00773917,-1.88735e-05,1.95517e-08,-7.17096e-12,-921.173,0.547185], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[2.90208,0.000868993,-1.65864e-07,1.90852e-11,-9.31122e-16,-797.949,-0.845591], Tmin=(1000,'K'), Tmax=(6000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (6000,'K'),
        E0 = (-8.64162,'kJ/mol'),
        Cp0 = (29.1007,'J/mol/K'),
        CpInf = (37.4151,'J/mol/K'),
    ),
    shortDesc = """ATcT""",
    longDesc = 
"""
ATcT
H2 <g> ATcT ver. 1.122, DHf298 = 0.000 ± 0.000 kJ/mol - fit FEB15.
[H][H]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 2,
    label = "CO2",
    molecule = 
"""
1 O u0 p2 c0 {3,D}
2 O u0 p2 c0 {3,D}
3 C u0 p0 c0 {1,D} {2,D}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.20664,0.010097,-9.96339e-06,5.47156e-09,-1.27734e-12,-48353,10.5262], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.63537,0.00274559,-9.98282e-07,1.61014e-10,-9.22019e-15,-49020.4,-1.92888], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-402.729,'kJ/mol'),
        Cp0 = (29.1007,'J/mol/K'),
        CpInf = (62.3585,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
DHf(0K) =   -59.23 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
DHf(0K) =   -46.59 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
CO2 <g> ATcT ver. 1.122, DHf298 = -393.475 ± 0.014 kJ/mol - fit FEB15.
O=C=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 3,
    label = "CO",
    molecule = 
"""
1 O u0 p1 c+1 {2,T}
2 C u0 p1 c-1 {1,T}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.59508,-0.000721197,1.28238e-06,6.52429e-10,-8.21715e-13,-14344.9,3.44356], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[3.03397,0.00137328,-4.96445e-07,8.10281e-11,-4.85332e-15,-14258.6,6.10076], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-119.165,'kJ/mol'),
        Cp0 = (29.1007,'J/mol/K'),
        CpInf = (37.4151,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    42.84 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    42.84 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    -5.20 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    37.20 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    37.63 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    57.39 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    62.97 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
CO <g> ATcT ver. 1.122, DHf298 = -110.523 ± 0.025 kJ/mol - fit FEB15
DHf(0K) =     0.88 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =     2.21 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =     4.92 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    26.09 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    29.17 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    31.25 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    32.46 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    -9.68 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    -7.67 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[C-]#[O+]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 4,
    label = "AR",
    molecule = 
"""
1 Ar u0 p4 c0
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.5,0,0,0,0,-745.375,4.366], Tmin=(298,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[2.5,0,0,0,0,-745.375,4.366], Tmin=(1000,'K'), Tmax=(5000,'K')),
        ],
        Tmin = (298,'K'),
        Tmax = (5000,'K'),
        E0 = (-6.19738,'kJ/mol'),
        Cp0 = (20.7862,'J/mol/K'),
        CpInf = (20.7862,'J/mol/K'),
    ),
    shortDesc = """120186""",
    longDesc = 
"""
120186
_low T polynomial Tmin changed from 300.0 to 298.0 K when importing to RMG.
[Ar]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 5,
    label = "CH4",
    molecule = 
"""
1 C u0 p0 c0 {2,S} {3,S} {4,S} {5,S}
2 H u0 p0 c0 {1,S}
3 H u0 p0 c0 {1,S}
4 H u0 p0 c0 {1,S}
5 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[5.00702,-0.0126484,4.66821e-05,-4.59211e-08,1.57634e-11,-10222.4,-4.04227], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[1.68377,0.010013,-3.31268e-06,5.30234e-10,-3.13372e-14,-10018.8,9.71477], Tmin=(1000,'K'), Tmax=(6000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (6000,'K'),
        E0 = (-84.6645,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (108.088,'J/mol/K'),
    ),
    shortDesc = """CH4 <g> ATcT ver. 1.122, DHf298 = -74.519 ± 0.055 kJ/mol - fit FEB15""",
    longDesc = 
"""
CH4 <g> ATcT ver. 1.122, DHf298 = -74.519 ± 0.055 kJ/mol - fit FEB15.
C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 6,
    label = "C2H6",
    molecule = 
"""
1 C u0 p0 c0 {2,S} {3,S} {4,S} {5,S}
2 C u0 p0 c0 {1,S} {6,S} {7,S} {8,S}
3 H u0 p0 c0 {1,S}
4 H u0 p0 c0 {1,S}
5 H u0 p0 c0 {1,S}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {2,S}
8 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.22756,-0.00449126,5.5901e-05,-6.6095e-08,2.50813e-11,-11697.6,2.87551], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[0.728893,0.0222215,-1.05317e-05,2.42535e-09,-2.20506e-13,-11480.9,17.0323], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-97.1458,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (178.761,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -16.67 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -16.67 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
CC
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 7,
    label = "C3H8",
    molecule = 
"""
1  C u0 p0 c0 {2,S} {3,S} {4,S} {5,S}
2  C u0 p0 c0 {1,S} {6,S} {7,S} {8,S}
3  C u0 p0 c0 {1,S} {9,S} {10,S} {11,S}
4  H u0 p0 c0 {1,S}
5  H u0 p0 c0 {1,S}
6  H u0 p0 c0 {2,S}
7  H u0 p0 c0 {2,S}
8  H u0 p0 c0 {2,S}
9  H u0 p0 c0 {3,S}
10 H u0 p0 c0 {3,S}
11 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.92832,0.00525855,5.90494e-05,-7.88944e-08,3.15205e-11,-14466.9,7.34879], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[2.02922,0.0302783,-1.45121e-05,3.37687e-09,-3.09922e-13,-14758.9,12.7622], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-120.216,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (249.434,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -19.91 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -19.91 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
CCC
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 8,
    label = "C2H4",
    molecule = 
"""
1 C u0 p0 c0 {2,D} {3,S} {4,S}
2 C u0 p0 c0 {1,D} {5,S} {6,S}
3 H u0 p0 c0 {1,S}
4 H u0 p0 c0 {1,S}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.92116,-0.00747862,5.63881e-05,-6.84095e-08,2.68033e-11,4965.17,4.26033], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[2.12645,0.0142928,-6.50672e-06,1.43705e-09,-1.2523e-13,4763.15,9.78363], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (41.2465,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (133.032,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   121.26 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   121.26 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    14.32 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C=C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 9,
    label = "C2H2",
    molecule = 
"""
1 C u0 p0 c0 {2,T} {3,S}
2 C u0 p0 c0 {1,T} {4,S}
3 H u0 p0 c0 {1,S}
4 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[0.864023,0.0215996,-3.00301e-05,2.15363e-08,-5.92169e-12,26342.3,13.8399], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.05743,0.00605957,-2.55492e-06,5.30002e-10,-4.39377e-14,25836.5,-0.884263], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (216.878,'kJ/mol'),
        Cp0 = (29.1007,'J/mol/K'),
        CpInf = (87.302,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    54.49 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    54.49 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C#C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 10,
    label = "CH3CHCH2",
    molecule = 
"""
1 C u0 p0 c0 {2,S} {4,S} {5,S} {6,S}
2 C u0 p0 c0 {1,S} {3,D} {7,S}
3 C u0 p0 c0 {2,D} {8,S} {9,S}
4 H u0 p0 c0 {1,S}
5 H u0 p0 c0 {1,S}
6 H u0 p0 c0 {1,S}
7 H u0 p0 c0 {2,S}
8 H u0 p0 c0 {3,S}
9 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.85642,0.00315498,5.02746e-05,-6.64191e-08,2.64186e-11,673.6,7.44642], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[2.43049,0.023896,-1.14689e-05,2.67393e-09,-2.45937e-13,369.863,11.0623], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (5.60421,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (203.705,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =     8.13 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =     8.13 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C=CC
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 11,
    label = "CH3CCH",
    molecule = 
"""
1 C u0 p0 c0 {2,S} {4,S} {5,S} {6,S}
2 C u0 p0 c0 {1,S} {3,T}
3 C u0 p0 c0 {2,T} {7,S}
4 H u0 p0 c0 {1,S}
5 H u0 p0 c0 {1,S}
6 H u0 p0 c0 {1,S}
7 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.49331,0.0161991,2.36888e-06,-1.42948e-08,7.10072e-12,20699.4,10.6894], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[3.47385,0.0166973,-7.99984e-06,1.86854e-09,-1.72573e-13,20339.9,5.03282], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (171.074,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (153.818,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    45.76 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    45.76 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C#CC
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 12,
    label = "N2",
    molecule = 
"""
1 N u0 p1 c0 {2,T}
2 N u0 p1 c0 {1,T}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.29868,0.00140824,-3.96322e-06,5.64152e-09,-2.44485e-12,-1020.9,3.95037], Tmin=(298,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[2.92664,0.00148798,-5.68476e-07,1.0097e-10,-6.75335e-15,-922.798,5.98053], Tmin=(1000,'K'), Tmax=(5000,'K')),
        ],
        Tmin = (298,'K'),
        Tmax = (5000,'K'),
        E0 = (-8.62479,'kJ/mol'),
        Cp0 = (29.1007,'J/mol/K'),
        CpInf = (37.4151,'J/mol/K'),
    ),
    shortDesc = """121286""",
    longDesc = 
"""
121286
_low T polynomial Tmin changed from 300.0 to 298.0 K when importing to RMG.
N#N
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 13,
    label = "HE",
    molecule = 
"""
1 He u0 p1 c0
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.5,0,0,0,0,-745.375,0.915349], Tmin=(298,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[2.5,0,0,0,0,-745.375,0.915349], Tmin=(1000,'K'), Tmax=(5000,'K')),
        ],
        Tmin = (298,'K'),
        Tmax = (5000,'K'),
        E0 = (-6.19738,'kJ/mol'),
        Cp0 = (20.7862,'J/mol/K'),
        CpInf = (20.7862,'J/mol/K'),
    ),
    shortDesc = """120186""",
    longDesc = 
"""
120186
_low T polynomial Tmin changed from 300.0 to 298.0 K when importing to RMG.
[He]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 14,
    label = "CH2CCH2",
    molecule = 
"""
1 C u0 p0 c0 {3,D} {4,S} {5,S}
2 C u0 p0 c0 {3,D} {6,S} {7,S}
3 C u0 p0 c0 {1,D} {2,D}
4 H u0 p0 c0 {1,S}
5 H u0 p0 c0 {1,S}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.44356,0.0127567,1.72079e-05,-3.35813e-08,1.51771e-11,21329.6,10.9771], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[3.97189,0.0160336,-7.58981e-06,1.74714e-09,-1.58844e-13,20663.8,1.59966], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (176.779,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (157.975,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    46.96 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    46.96 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
CH2CCH2                 H  4 C  3 O  0      G   200.0   3000.0   1000.0        1
3.97162093E+00 1.60341658E-02-7.59027275E-06 1.74729232E-09-1.58863338E-13    2
2.06639258E+04 2.29421411E+00 2.44356416E+00 1.27566808E-02 1.72079495E-05    3
-3.35813464E-08 1.51770950E-11 2.13296191E+04 1.16702536E+01                   4
DHf(0K) =    46.96 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  13Sep2013.
C=C=C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 15,
    label = "CH3OCHO",
    molecule = 
"""
1 O u0 p2 c0 {3,S} {4,S}
2 O u0 p2 c0 {4,D}
3 C u0 p0 c0 {1,S} {5,S} {6,S} {7,S}
4 C u0 p0 c0 {1,S} {2,D} {8,S}
5 H u0 p0 c0 {3,S}
6 H u0 p0 c0 {3,S}
7 H u0 p0 c0 {3,S}
8 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[6.65878,-0.0140949,8.56079e-05,-9.80252e-08,3.64599e-11,-44981.3,-1.98082], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[2.54343,0.024346,-1.33855e-05,3.44353e-09,-3.41087e-13,-45095.6,12.88], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-371.469,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (174.604,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    55.09 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    55.09 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =   -99.90 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =   -82.45 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
COC=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 16,
    label = "O2",
    molecule = 
"""
multiplicity 3
1 O u1 p2 c0 {2,S}
2 O u1 p2 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.78446,-0.00301444,9.89939e-06,-9.74639e-09,3.27155e-12,-1064.1,3.64978], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[3.4805,0.00104091,-3.88727e-07,6.58742e-11,-3.97789e-15,-1156.39,4.38636], Tmin=(1000,'K'), Tmax=(6000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (6000,'K'),
        E0 = (-8.68236,'kJ/mol'),
        Cp0 = (29.1007,'J/mol/K'),
        CpInf = (37.4151,'J/mol/K'),
    ),
    shortDesc = """ATcT""",
    longDesc = 
"""
ATcT
O2 <g, triplet> ATcT ver. 1.122, DHf298 = 0.000 ± 0.000 kJ/mol - fit FEB15.
[O][O]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 17,
    label = "H",
    molecule = 
"""
multiplicity 2
1 H u1 p0 c0
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.49976,6.73824e-07,1.11807e-09,-3.70192e-12,2.14234e-15,25473.8,-0.445574], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[2.49985,2.34583e-07,-1.16172e-10,2.25708e-14,-1.52992e-18,25473.8,-0.445865], Tmin=(1000,'K'), Tmax=(6000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (6000,'K'),
        E0 = (211.801,'kJ/mol'),
        Cp0 = (20.7862,'J/mol/K'),
        CpInf = (20.7862,'J/mol/K'),
    ),
    shortDesc = """ATcT""",
    longDesc = 
"""
ATcT
KR  REF Elements  g 8/97KR  1               G  0200.00   6000.00  1000.00      1
2.50001436E+00-2.78190281E-08 1.74071629E-11-4.31400304E-15 3.66743374E-19    2
-7.45380247E+02 5.49087778E+00 2.50000000E+00 0.00000000E+00 0.00000000E+00    3
0.00000000E+00 0.00000000E+00-7.45375000E+02 5.49095651E+00 0.00000000E+00    4
------------------------------------------------------------------------------
All HxOy species taken from ATcT Branko 2/2015
H <g> ATcT ver. 1.122, DHf298 = 217.998 ± 0.000 kJ/mol - fit FEB15.
[H]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 18,
    label = "C",
    molecule = 
"""
multiplicity 3
1 C u2 p1 c0
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.55153,-0.000301367,6.83841e-07,-6.82044e-10,2.48958e-13,85469.3,4.54247], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[2.50397,-4.82097e-06,2.1428e-09,-4.05219e-13,2.74664e-17,85475.2,4.75029], Tmin=(1000,'K'), Tmax=(6000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (6000,'K'),
        E0 = (710.689,'kJ/mol'),
        Cp0 = (20.7862,'J/mol/K'),
        CpInf = (20.7862,'J/mol/K'),
    ),
    shortDesc = """ATcT""",
    longDesc = 
"""
ATcT
------------------------------------------------------------------------------
All C_{1}H_{0-4} species taken from ATcT Branko2/2015
C <g, triplet> ATcT ver. 1.122, DHf298 = 716.886 ± 0.049 kJ/mol - fit FEB15.
[C]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 19,
    label = "C2",
    molecule = 
"""
1 C u0 p1 c0 {2,D}
2 C u0 p1 c0 {1,D}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.70273,-0.00189038,5.25987e-06,-3.87742e-09,8.76908e-13,98065.5,2.17045], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[2.74403,0.00232985,-1.31639e-06,3.50039e-10,-3.58194e-14,98231.8,6.67987], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (815.529,'kJ/mol'),
        Cp0 = (29.1007,'J/mol/K'),
        CpInf = (37.4151,'J/mol/K'),
    ),
    shortDesc = """------------------------------------------------------------------------------""",
    longDesc = 
"""
------------------------------------------------------------------------------
ab initio thermo with RRHO+1DHR partition functions using DFT for frequencies(except COand CO2)
------------------------------------------------------------------------------
DHf(0K) =   195.41 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[C]=[C]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 20,
    label = "CH",
    molecule = 
"""
multiplicity 2
1 C u1 p1 c0 {2,S}
2 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.49432,0.000297619,-1.65965e-06,3.22284e-09,-1.50277e-12,70650.1,2.06434], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[2.79006,0.00147367,-4.89952e-07,8.42815e-11,-5.69435e-15,70861.7,5.84023], Tmin=(1000,'K'), Tmax=(6000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (6000,'K'),
        E0 = (587.479,'kJ/mol'),
        Cp0 = (29.1007,'J/mol/K'),
        CpInf = (37.4151,'J/mol/K'),
    ),
    shortDesc = """ATcT""",
    longDesc = 
"""
ATcT
C <g, singlet> ATcT ver. 1.122, DHf298 = 838.478 ± 0.049 kJ/mol - fit FEB15
CH <g, doublet> ATcT ver. 1.122, DHf298 = 596.12 ± 0.11 kJ/mol - fit FEB15.
[CH]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 21,
    label = "CH3",
    molecule = 
"""
multiplicity 2
1 C u1 p0 c0 {2,S} {3,S} {4,S}
2 H u0 p0 c0 {1,S}
3 H u0 p0 c0 {1,S}
4 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.61264,0.00309209,9.25475e-07,-1.65777e-09,6.07244e-13,16385,1.79995], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[2.92198,0.00537479,-1.99748e-06,2.97585e-10,-1.7186e-14,16544.7,5.25397], Tmin=(1000,'K'), Tmax=(6000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (6000,'K'),
        E0 = (135.891,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (83.1447,'J/mol/K'),
    ),
    shortDesc = """CH3 <g> ATcT ver. 1.122, DHf298 = 146.374 ± 0.078 kJ/mol - fit FEB15""",
    longDesc = 
"""
CH3 <g> ATcT ver. 1.122, DHf298 = 146.374 ± 0.078 kJ/mol - fit FEB15.
[CH3]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 22,
    label = "O",
    molecule = 
"""
multiplicity 3
1 O u2 p2 c0
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.15907,-0.0032151,6.49256e-06,-5.98755e-09,2.06876e-12,29129.8,2.09078], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[2.56356,-6.96013e-05,2.84669e-08,-5.0088e-12,3.18531e-16,29225.4,4.8139], Tmin=(1000,'K'), Tmax=(6000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (6000,'K'),
        E0 = (243.031,'kJ/mol'),
        Cp0 = (20.7862,'J/mol/K'),
        CpInf = (20.7862,'J/mol/K'),
    ),
    shortDesc = """ATcT""",
    longDesc = 
"""
ATcT
O <g, triplet> ATcT ver. 1.122, DHf298 = 249.229 ± 0.002 kJ/mol - fit FEB15.
[O]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 23,
    label = "OH",
    molecule = 
"""
multiplicity 2
1 O u1 p2 c0 {2,S}
2 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.97585,-0.00228555,4.33443e-06,-3.59927e-09,1.26707e-12,3393.41,-0.0355397], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[2.84582,0.00109724,-2.89121e-07,4.091e-11,-2.31382e-15,3717.07,5.8034], Tmin=(1000,'K'), Tmax=(6000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (6000,'K'),
        E0 = (28.7571,'kJ/mol'),
        Cp0 = (29.1007,'J/mol/K'),
        CpInf = (37.4151,'J/mol/K'),
    ),
    shortDesc = """ATcT""",
    longDesc = 
"""
ATcT
O <g, singlet> ATcT ver. 1.122, DHf298 = 438.523 ± 0.002 kJ/mol - fit FEB15
OH <g> ATcT ver. 1.122, DHf298 = 37.490 ± 0.026 kJ/mol - fit FEB15.
[OH]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 24,
    label = "C2H",
    molecule = 
"""
multiplicity 2
1 C u0 p0 c0 {2,T} {3,S}
2 C u1 p0 c0 {1,T}
3 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.62688,0.01011,-2.25674e-05,2.42899e-08,-9.31634e-12,66886.9,3.14511], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[3.75153,0.00375355,-1.71848e-06,3.92525e-10,-3.60772e-14,67109.2,3.86177], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (556.369,'kJ/mol'),
        Cp0 = (29.1007,'J/mol/K'),
        CpInf = (62.3585,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   134.55 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   134.55 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[C]#C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 25,
    label = "C2H5",
    molecule = 
"""
multiplicity 2
1 C u0 p0 c0 {2,S} {3,S} {4,S} {5,S}
2 C u1 p0 c0 {1,S} {6,S} {7,S}
3 H u0 p0 c0 {1,S}
4 H u0 p0 c0 {1,S}
5 H u0 p0 c0 {1,S}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.11028,-0.0020891,4.44371e-05,-5.50378e-08,2.15136e-11,12998.4,5.45937], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[2.06339,0.0172194,-7.99045e-06,1.80241e-09,-1.60644e-13,12991.7,12.976], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (108.132,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (153.818,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    86.31 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    86.31 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    89.04 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    31.29 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C[CH2]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 26,
    label = "CH3OH",
    molecule = 
"""
1 O u0 p2 c0 {2,S} {6,S}
2 C u0 p0 c0 {1,S} {3,S} {4,S} {5,S}
3 H u0 p0 c0 {2,S}
4 H u0 p0 c0 {2,S}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[5.58996,-0.0141148,6.25335e-05,-6.87643e-08,2.54887e-11,-25659,-1.05163], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[1.97073,0.0136985,-6.17666e-06,1.35886e-09,-1.18438e-13,-25452.4,13.5183], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-212.151,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (128.874,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -45.47 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -45.47 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
CO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 27,
    label = "HO2",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {2,S} {3,S}
2 O u1 p2 c0 {1,S}
3 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.26251,-0.00445642,2.05165e-05,-2.35794e-08,9.05614e-12,262.442,3.88224], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.10564,0.00204047,-3.65878e-07,1.85973e-11,4.98818e-16,43.2899,3.30808], Tmin=(1000,'K'), Tmax=(6000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (6000,'K'),
        E0 = (2.45528,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (58.2013,'J/mol/K'),
    ),
    shortDesc = """ATcT""",
    longDesc = 
"""
ATcT
O2 <g, singlet> ATcT ver. 1.122, DHf298 = 94.383 ± 0.000 kJ/mol - fit FEB15
HO2 <g> ATcT ver. 1.122, DHf298 = 12.26 ± 0.16 kJ/mol - fit FEB15.
[O]O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 28,
    label = "H2O2",
    molecule = 
"""
1 O u0 p2 c0 {2,S} {3,S}
2 O u0 p2 c0 {1,S} {4,S}
3 H u0 p0 c0 {1,S}
4 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.23854,-0.000249611,1.59858e-05,-2.0692e-08,8.29766e-12,-17648.6,3.5885], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.54017,0.00415971,-1.30877e-06,2.00824e-10,-1.15509e-14,-17951.4,0.855882], Tmin=(1000,'K'), Tmax=(6000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (6000,'K'),
        E0 = (-146.41,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (78.9875,'J/mol/K'),
    ),
    shortDesc = """ATcT""",
    longDesc = 
"""
ATcT
H2O2 <g> ATcT ver. 1.122, DHf298 = -135.457 ± 0.062 kJ/mol - fit FEB15.
OO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 29,
    label = "CH2CHCH2",
    molecule = 
"""
multiplicity 2
1 C u0 p0 c0 {2,S} {3,D} {4,S}
2 C u1 p0 c0 {1,S} {5,S} {6,S}
3 C u0 p0 c0 {1,D} {7,S} {8,S}
4 H u0 p0 c0 {1,S}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {3,S}
8 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[1.47215,0.0177371,1.80437e-05,-3.95394e-08,1.83247e-11,18902,16.8402], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.22974,0.0188239,-8.86343e-06,2.03225e-09,-1.84215e-13,17878.9,0.928205], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (156.013,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (178.761,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    42.99 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    42.99 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH2]C=C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 30,
    label = "CH2CCH",
    molecule = 
"""
multiplicity 2
1 C u0 p0 c0 {2,D} {4,S} {5,S}
2 C u0 p0 c0 {1,D} {3,D}
3 C u1 p0 c0 {2,D} {6,S}
4 H u0 p0 c0 {1,S}
5 H u0 p0 c0 {1,S}
6 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[1.38749,0.0296084,-3.82329e-05,2.75163e-08,-7.97612e-12,40660.3,15.2817], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[5.12717,0.0114699,-5.44696e-06,1.27088e-09,-1.17851e-13,40050.9,-2.02173], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (336.39,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (133.032,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    84.31 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    84.31 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH]=C=C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 31,
    label = "CH3CHCH3",
    molecule = 
"""
multiplicity 2
1  C u0 p0 c0 {3,S} {4,S} {5,S} {6,S}
2  C u0 p0 c0 {3,S} {7,S} {8,S} {9,S}
3  C u1 p0 c0 {1,S} {2,S} {10,S}
4  H u0 p0 c0 {1,S}
5  H u0 p0 c0 {1,S}
6  H u0 p0 c0 {1,S}
7  H u0 p0 c0 {2,S}
8  H u0 p0 c0 {2,S}
9  H u0 p0 c0 {2,S}
10 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[6.14584,-0.0113303,8.90852e-05,-1.05408e-07,4.03741e-11,8521.28,-0.0314889], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[1.97064,0.0271768,-1.30308e-05,3.02745e-09,-2.77059e-13,8502.99,15.3783], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (72.7837,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (224.491,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    24.89 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    24.89 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C[CH]C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 32,
    label = "FULVENE",
    molecule = 
"""
1  C u0 p0 c0 {2,S} {3,S} {6,D}
2  C u0 p0 c0 {1,S} {4,D} {7,S}
3  C u0 p0 c0 {1,S} {5,D} {10,S}
4  C u0 p0 c0 {2,D} {5,S} {8,S}
5  C u0 p0 c0 {3,D} {4,S} {9,S}
6  C u0 p0 c0 {1,D} {11,S} {12,S}
7  H u0 p0 c0 {2,S}
8  H u0 p0 c0 {4,S}
9  H u0 p0 c0 {5,S}
10 H u0 p0 c0 {3,S}
11 H u0 p0 c0 {6,S}
12 H u0 p0 c0 {6,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[-0.718132,0.0379343,1.13988e-05,-4.13335e-08,1.80559e-11,24223.8,27.8557], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[11.1035,0.0206007,-7.53022e-06,1.23887e-09,-7.5416e-14,20361.8,-36.6652], Tmin=(1000,'K'), Tmax=(5000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (5000,'K'),
        E0 = (196.905,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (282.692,'J/mol/K'),
    ),
    shortDesc = """0""",
    longDesc = 
"""
0.
C=C1C=CC=C1
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 33,
    label = "CH3CHCH",
    molecule = 
"""
multiplicity 2
1 C u0 p0 c0 {2,S} {4,S} {5,S} {6,S}
2 C u0 p0 c0 {1,S} {3,D} {7,S}
3 C u1 p0 c0 {2,D} {8,S}
4 H u0 p0 c0 {1,S}
5 H u0 p0 c0 {1,S}
6 H u0 p0 c0 {1,S}
7 H u0 p0 c0 {2,S}
8 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.43431,0.00951945,2.62626e-05,-4.0537e-08,1.691e-11,30541.8,9.4387], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[3.3849,0.0196596,-9.46585e-06,2.21516e-09,-2.0455e-13,30165.4,7.53198], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (253.686,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (178.761,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    66.43 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    66.43 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH]=CC
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 34,
    label = "C2H3",
    molecule = 
"""
multiplicity 2
1 C u0 p0 c0 {2,D} {3,S} {4,S}
2 C u1 p0 c0 {1,D} {5,S}
3 H u0 p0 c0 {1,S}
4 H u0 p0 c0 {1,S}
5 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.85444,0.00475837,1.80941e-05,-2.82523e-08,1.21653e-11,34495.2,9.84045], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[3.23499,0.0100187,-4.55075e-06,1.00462e-09,-8.76431e-14,34169.1,6.58471], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (286.348,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (108.088,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   145.42 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   145.42 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    71.87 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH]=C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 35,
    label = "HCO",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {2,D}
2 C u1 p0 c0 {1,D} {3,S}
3 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.17956,-0.00285097,1.25531e-05,-1.21628e-08,3.99714e-12,3731.62,3.53923], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[2.54296,0.00531271,-2.75965e-06,6.86786e-10,-6.66795e-14,3991.03,11.07], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (31.1189,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (58.2013,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =     9.73 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =     9.73 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH]=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 36,
    label = "CH3CHO",
    molecule = 
"""
1 O u0 p2 c0 {3,D}
2 C u0 p0 c0 {3,S} {4,S} {5,S} {6,S}
3 C u0 p0 c0 {1,D} {2,S} {7,S}
4 H u0 p0 c0 {2,S}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.93568,-0.00546373,5.24298e-05,-6.20214e-08,2.35441e-11,-21511.7,3.41313], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[2.32086,0.0181088,-8.93883e-06,2.13361e-09,-2.0013e-13,-21516.9,13.1384], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-178.033,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (153.818,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    41.31 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    41.31 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =   -37.09 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
CC=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 37,
    label = "OCHOH",
    molecule = 
"""
1 O u0 p2 c0 {3,S} {5,S}
2 O u0 p2 c0 {3,D}
3 C u0 p0 c0 {1,S} {2,D} {4,S}
4 H u0 p0 c0 {3,S}
5 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.42976,0.000720439,3.24479e-05,-4.26127e-08,1.66845e-11,-46799.3,9.10467], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[3.1318,0.0133847,-7.66117e-06,2.01744e-09,-2.02841e-13,-47243.9,7.89829], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-389.496,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (103.931,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -30.96 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -30.96 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =   -88.76 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
O=CO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 38,
    label = "CH3CH2CH2",
    molecule = 
"""
multiplicity 2
1  C u0 p0 c0 {2,S} {3,S} {4,S} {5,S}
2  C u0 p0 c0 {1,S} {6,S} {7,S} {8,S}
3  C u1 p0 c0 {1,S} {9,S} {10,S}
4  H u0 p0 c0 {1,S}
5  H u0 p0 c0 {1,S}
6  H u0 p0 c0 {2,S}
7  H u0 p0 c0 {2,S}
8  H u0 p0 c0 {2,S}
9  H u0 p0 c0 {3,S}
10 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.57487,0.00957991,4.12477e-05,-6.00908e-08,2.47769e-11,10307.4,10.3418], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[3.04536,0.025699,-1.22242e-05,2.82643e-09,-2.58023e-13,9878.98,9.90271], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (85.5904,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (224.491,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    28.18 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    28.18 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH2]CC
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 39,
    label = "CH3O",
    molecule = 
"""
multiplicity 2
1 O u1 p2 c0 {2,S}
2 C u0 p0 c0 {1,S} {3,S} {4,S} {5,S}
3 H u0 p0 c0 {2,S}
4 H u0 p0 c0 {2,S}
5 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.71623,-0.00283501,3.77227e-05,-4.73648e-08,1.86739e-11,1358.98,6.55373], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[7.00915,0.00324497,-2.1668e-07,-1.44975e-10,2.06487e-14,-401.754,-14.3799], Tmin=(1000,'K'), Tmax=(6000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (6000,'K'),
        E0 = (10.3359,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (108.088,'J/mol/K'),
    ),
    shortDesc = """ATcT3E""",
    longDesc = 
"""
ATcT3E
DHf(0K) =     6.75 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
CH3O                    H  3 C  1 O  1      G   200.0   3000.0   1000.0        1
2.39164886E+00 1.16833614E-02-5.66485432E-06 1.32773700E-09-1.22359087E-13    2
1.16460735E+03 1.02641914E+01 3.76150315E+00-3.29737391E-03 3.61901082E-05    3
-4.43143472E-08 1.72756436E-11 1.26438705E+03 5.71935462E+00                   4
CH3O <g> ATcT ver. 1.122, DHf298 = 21.53 ± 0.33 kJ/mol - fit MAY16.
C[O]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 40,
    label = "c-CH2CH2O",
    molecule = 
"""
1 O u0 p2 c0 {2,S} {3,S}
2 C u0 p0 c0 {1,S} {3,S} {4,S} {5,S}
3 C u0 p0 c0 {1,S} {2,S} {6,S} {7,S}
4 H u0 p0 c0 {2,S}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {3,S}
7 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.51322,-0.00792707,7.74089e-05,-9.88463e-08,3.97116e-11,-7517.31,8.89299], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[3.239,0.0170216,-8.09035e-06,1.85793e-09,-1.67732e-13,-8417.84,4.99001], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-62.753,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (157.975,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    -9.55 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    -9.55 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C1CO1
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 41,
    label = "CH2(S)",
    molecule = 
"""
1 C u0 p1 c0 {2,S} {3,S}
2 H u0 p0 c0 {1,S}
3 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.1849,-0.00216397,7.68524e-06,-5.98243e-09,1.6791e-12,50392.3,-0.717772], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[2.86931,0.00339757,-1.006e-06,1.50563e-10,-8.61238e-15,50628.5,5.53164], Tmin=(1000,'K'), Tmax=(6000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (6000,'K'),
        E0 = (419.085,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (58.2013,'J/mol/K'),
    ),
    shortDesc = """ATcT""",
    longDesc = 
"""
ATcT
CH2 <g, singlet> ATcT ver. 1.122, DHf298 = 429.03 ± 0.12 kJ/mol - fit FEB15.
[CH2]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 42,
    label = "CH2",
    molecule = 
"""
multiplicity 3
1 C u2 p0 c0 {2,S} {3,S}
2 H u0 p0 c0 {1,S}
3 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.74843,0.00107656,3.62462e-06,-4.46166e-09,1.95225e-12,45899,1.63509], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[2.81413,0.00379513,-7.38425e-07,7.19949e-11,-2.63189e-15,46186,6.52946], Tmin=(1000,'K'), Tmax=(6000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (6000,'K'),
        E0 = (381.341,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (58.2013,'J/mol/K'),
    ),
    shortDesc = """ATcT""",
    longDesc = 
"""
ATcT
CH <g, quartet> ATcT ver. 1.122, DHf298 = 667.88 ± 0.58 kJ/mol - fit FEB15
CH2 <g, triplet> ATcT ver. 1.122, DHf298 = 391.52 ± 0.12 kJ/mol - fit FEB15.
[CH2]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 43,
    label = "c-CHCH2CH",
    molecule = 
"""
1 C u0 p0 c0 {2,S} {3,S} {4,S} {5,S}
2 C u0 p0 c0 {1,S} {3,D} {6,S}
3 C u0 p0 c0 {1,S} {2,D} {7,S}
4 H u0 p0 c0 {1,S}
5 H u0 p0 c0 {1,S}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.11135,0.00606603,4.3588e-05,-6.60697e-08,2.83238e-11,32838.6,13.9812], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.10055,0.0157724,-7.37597e-06,1.67179e-09,-1.49327e-13,31743.4,0.553689], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (272.1,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (157.975,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    69.68 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    69.68 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C1=CC1
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 44,
    label = "CH2O",
    molecule = 
"""
1 O u0 p2 c0 {2,D}
2 C u0 p0 c0 {1,D} {3,S} {4,S}
3 H u0 p0 c0 {2,S}
4 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.76544,-0.00962987,3.63158e-05,-3.68783e-08,1.28355e-11,-14430.3,0.685038], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[1.49101,0.00973932,-4.89469e-06,1.18557e-09,-1.12556e-13,-14030,15.0892], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-119.499,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (83.1447,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -25.28 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -25.28 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 45,
    label = "CH2C",
    molecule = 
"""
1 C u0 p0 c0 {2,D} {3,S} {4,S}
2 C u0 p1 c0 {1,D}
3 H u0 p0 c0 {1,S}
4 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.46256,0.00713133,-3.42302e-06,2.24302e-10,3.76123e-13,48204.1,5.04625], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[3.5293,0.00670499,-3.10213e-06,7.02248e-10,-6.31152e-14,48211.9,4.80164], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (400.483,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (83.1447,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    98.27 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    98.27 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[C]=C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 46,
    label = "OCOH",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {3,S} {4,S}
2 O u0 p2 c0 {3,D}
3 C u1 p0 c0 {1,S} {2,D}
4 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[1.84881,0.0174998,-1.85417e-05,9.39317e-09,-1.69096e-12,-23379,15.3207], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.99555,0.00623351,-3.57799e-06,9.55882e-10,-9.78089e-14,-24089.8,-0.217629], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-196.159,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (78.9875,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -43.43 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -43.43 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
O=[C]O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 47,
    label = "CH3CCH2",
    molecule = 
"""
multiplicity 2
1 C u0 p0 c0 {3,S} {4,S} {5,S} {6,S}
2 C u0 p0 c0 {3,D} {7,S} {8,S}
3 C u1 p0 c0 {1,S} {2,D}
4 H u0 p0 c0 {1,S}
5 H u0 p0 c0 {1,S}
6 H u0 p0 c0 {1,S}
7 H u0 p0 c0 {2,S}
8 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.66869,0.000958458,4.49556e-05,-5.77939e-08,2.27522e-11,28605.1,4.53584], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[3.02218,0.0202241,-9.7914e-06,2.29887e-09,-2.12645e-13,28437.6,9.72776], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (238.462,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (178.761,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    62.75 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    62.75 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C=[C]C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 48,
    label = "c-CH2CH2CH2",
    molecule = 
"""
1 C u0 p0 c0 {2,S} {3,S} {4,S} {5,S}
2 C u0 p0 c0 {1,S} {3,S} {6,S} {7,S}
3 C u0 p0 c0 {1,S} {2,S} {8,S} {9,S}
4 H u0 p0 c0 {1,S}
5 H u0 p0 c0 {1,S}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {2,S}
8 H u0 p0 c0 {3,S}
9 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.43686,-0.0022357,8.55321e-05,-1.15678e-07,4.76412e-11,5246.73,12.4593], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[3.33825,0.022729,-1.0521e-05,2.35835e-09,-2.08236e-13,3941.47,1.9114], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (42.8384,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (207.862,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    16.86 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    16.86 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C1CC1
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 49,
    label = "OCHCHO",
    molecule = 
"""
1 O u0 p2 c0 {3,D}
2 O u0 p2 c0 {4,D}
3 C u0 p0 c0 {1,D} {4,S} {5,S}
4 C u0 p0 c0 {2,D} {3,S} {6,S}
5 H u0 p0 c0 {3,S}
6 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.3978,0.00323513,3.37486e-05,-4.66764e-08,1.84127e-11,-27400.9,5.37926], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[6.05355,0.0124111,-7.03537e-06,1.88226e-09,-1.9376e-13,-28468.4,-6.37687], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-227.165,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (128.874,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =     5.02 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =     5.02 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =   -49.77 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
O=CC=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 50,
    label = "CHCHOH",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {2,S} {6,S}
2 C u0 p0 c0 {1,S} {3,D} {4,S}
3 C u1 p0 c0 {2,D} {5,S}
4 H u0 p0 c0 {2,S}
5 H u0 p0 c0 {3,S}
6 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[1.20387,0.0232942,-3.70046e-06,-2.16775e-08,1.34521e-11,14392,18.1404], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[8.51857,0.00578658,-2.04179e-06,3.26941e-10,-1.81222e-14,12471.1,-19.6768], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (117.214,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (128.874,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    28.97 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    28.97 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    32.78 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH]=CO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 51,
    label = "CH3CH2OH",
    molecule = 
"""
1 O u0 p2 c0 {2,S} {9,S}
2 C u0 p0 c0 {1,S} {3,S} {4,S} {5,S}
3 C u0 p0 c0 {2,S} {6,S} {7,S} {8,S}
4 H u0 p0 c0 {2,S}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {3,S}
7 H u0 p0 c0 {3,S}
8 H u0 p0 c0 {3,S}
9 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.39542,0.00112963,5.36903e-05,-7.02643e-08,2.80188e-11,-30018.6,6.44288], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[3.28314,0.0217421,-1.01629e-05,2.31648e-09,-2.08952e-13,-30427.8,8.3037], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-249.15,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (199.547,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =     3.14 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =     3.14 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =   -52.04 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
CCO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 52,
    label = "CH2CH2OH",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {2,S} {8,S}
2 C u0 p0 c0 {1,S} {3,S} {4,S} {5,S}
3 C u1 p0 c0 {2,S} {6,S} {7,S}
4 H u0 p0 c0 {2,S}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {3,S}
7 H u0 p0 c0 {3,S}
8 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.97437,0.0077951,2.14028e-05,-3.18909e-08,1.30049e-11,-4935.74,3.616], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.5712,0.0169102,-7.8007e-06,1.76404e-09,-1.58512e-13,-5136.7,3.96012], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-40.1939,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (174.604,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    -3.01 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    -3.01 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH2]CO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 53,
    label = "CH3OO",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {2,S} {3,S}
2 O u1 p2 c0 {1,S}
3 C u0 p0 c0 {1,S} {4,S} {5,S} {6,S}
4 H u0 p0 c0 {3,S}
5 H u0 p0 c0 {3,S}
6 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[5.25056,-0.00865194,5.56064e-05,-6.60268e-08,2.54487e-11,50.2276,3.1771], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[3.46859,0.0131679,-6.35919e-06,1.48632e-09,-1.36679e-13,-183.72,8.54146], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (1.45322,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (128.874,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -37.80 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -37.80 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =     5.55 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
CO[O]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 54,
    label = "CH2CHCH2OOH",
    molecule = 
"""
1  O u0 p2 c0 {2,S} {3,S}
2  O u0 p2 c0 {1,S} {11,S}
3  C u0 p0 c0 {1,S} {4,S} {6,S} {7,S}
4  C u0 p0 c0 {3,S} {5,D} {8,S}
5  C u0 p0 c0 {4,D} {9,S} {10,S}
6  H u0 p0 c0 {3,S}
7  H u0 p0 c0 {3,S}
8  H u0 p0 c0 {4,S}
9  H u0 p0 c0 {5,S}
10 H u0 p0 c0 {5,S}
11 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[8.6504,0.00244419,5.60183e-05,-7.42346e-08,2.95626e-11,-9034.16,-10.5746], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[7.96659,0.0233054,-1.12152e-05,2.62716e-09,-2.43049e-13,-9624.11,-11.2647], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-72.0862,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (245.277,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
C=CCOO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 55,
    label = "C4H5C2H",
    molecule = 
"""
1  C u0 p0 c0 {2,S} {3,D} {5,S}
2  C u0 p0 c0 {1,S} {4,D} {7,S}
3  C u0 p0 c0 {1,D} {10,S} {11,S}
4  C u0 p0 c0 {2,D} {8,S} {9,S}
5  C u0 p0 c0 {1,S} {6,T}
6  C u0 p0 c0 {5,T} {12,S}
7  H u0 p0 c0 {2,S}
8  H u0 p0 c0 {4,S}
9  H u0 p0 c0 {4,S}
10 H u0 p0 c0 {3,S}
11 H u0 p0 c0 {3,S}
12 H u0 p0 c0 {6,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[-0.232203,0.0540929,-3.61343e-05,6.91046e-09,1.37342e-12,39978.5,25.9329], Tmin=(200,'K'), Tmax=(1100,'K')),
            NASAPolynomial(coeffs=[13.9036,0.0174532,-6.30266e-06,1.03165e-09,-6.34409e-14,35975.5,-47.6714], Tmin=(1100,'K'), Tmax=(5000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (5000,'K'),
        E0 = (329.926,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (274.378,'J/mol/K'),
    ),
    shortDesc = """0""",
    longDesc = 
"""
0.
C#CC=CC=C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 56,
    label = "CH3OCO",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {3,S} {4,S}
2 O u0 p2 c0 {4,D}
3 C u0 p0 c0 {1,S} {5,S} {6,S} {7,S}
4 C u1 p0 c0 {1,S} {2,D}
5 H u0 p0 c0 {3,S}
6 H u0 p0 c0 {3,S}
7 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[6.4272,-0.00797126,5.91519e-05,-6.9822e-08,2.64882e-11,-21166,-0.78472], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.11346,0.0172351,-9.15632e-06,2.30733e-09,-2.2553e-13,-21375.6,6.7811], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-174.796,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (149.66,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -36.23 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -36.23 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
CO[C]=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 57,
    label = "CH2OCHO",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {3,S} {4,S}
2 O u0 p2 c0 {4,D}
3 C u1 p0 c0 {1,S} {5,S} {6,S}
4 C u0 p0 c0 {1,S} {2,D} {7,S}
5 H u0 p0 c0 {3,S}
6 H u0 p0 c0 {3,S}
7 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[5.05191,0.00542835,3.54413e-05,-5.13688e-08,2.08691e-11,-20938.6,3.76448], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[6.31125,0.0160695,-9.12319e-06,2.40781e-09,-2.4348e-13,-21885.3,-5.94108], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-173.671,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (149.66,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -35.79 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -35.79 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH2]OC=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 58,
    label = "CH3CHOH",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {3,S} {8,S}
2 C u0 p0 c0 {3,S} {4,S} {5,S} {6,S}
3 C u1 p0 c0 {1,S} {2,S} {7,S}
4 H u0 p0 c0 {2,S}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {3,S}
8 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.90188,0.00220897,4.13987e-05,-5.5544e-08,2.23614e-11,-8601.85,4.32536], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.47527,0.0171733,-7.9631e-06,1.80336e-09,-1.61823e-13,-9035.64,3.50393], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-70.7128,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (174.604,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -10.40 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -10.40 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C[CH]O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 59,
    label = "CH2OH",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {2,S} {5,S}
2 C u1 p0 c0 {1,S} {3,S} {4,S}
3 H u0 p0 c0 {2,S}
4 H u0 p0 c0 {2,S}
5 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.08921,0.00176205,2.03333e-05,-2.88074e-08,1.2007e-11,-3456.68,4.82093], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.46231,0.00736631,-2.98572e-06,5.86554e-10,-4.53274e-14,-3796.95,1.51394], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-28.5981,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (103.931,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    -2.60 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    -2.60 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH2]O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 60,
    label = "CH2CHOH",
    molecule = 
"""
1 O u0 p2 c0 {2,S} {7,S}
2 C u0 p0 c0 {1,S} {3,D} {4,S}
3 C u0 p0 c0 {2,D} {5,S} {6,S}
4 H u0 p0 c0 {2,S}
5 H u0 p0 c0 {3,S}
6 H u0 p0 c0 {3,S}
7 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[1.61277,0.0227559,-7.20611e-06,-1.03573e-08,7.12211e-12,-16471,15.7518], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[5.67689,0.0129129,-5.8502e-06,1.30347e-09,-1.15704e-13,-17533.2,-5.23462], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-138.77,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (153.818,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -27.44 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -27.44 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C=CO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 61,
    label = "CH2CHO",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {3,D}
2 C u1 p0 c0 {3,S} {4,S} {5,S}
3 C u0 p0 c0 {1,D} {2,S} {6,S}
4 H u0 p0 c0 {2,S}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.53293,0.0108256,1.41393e-05,-2.76096e-08,1.23193e-11,552.282,13.0941], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.04392,0.0132949,-6.54788e-06,1.5634e-09,-1.469e-13,-97.6862,3.923], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (3.87234,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (128.874,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =     5.46 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =     5.46 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH2]C=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 62,
    label = "CH2CHOO",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {2,S} {3,S}
2 O u1 p2 c0 {1,S}
3 C u0 p0 c0 {1,S} {4,D} {5,S}
4 C u0 p0 c0 {3,D} {6,S} {7,S}
5 H u0 p0 c0 {3,S}
6 H u0 p0 c0 {4,S}
7 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.52245,0.0119796,2.44883e-05,-4.55763e-08,2.04912e-11,11445.3,10.1784], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[7.13916,0.0126624,-6.25e-06,1.49416e-09,-1.40434e-13,10092.1,-10.6508], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (95.1085,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (153.818,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -16.52 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -16.52 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    28.30 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C=CO[O]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 63,
    label = "CH3CO",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {3,D}
2 C u0 p0 c0 {3,S} {4,S} {5,S} {6,S}
3 C u1 p0 c0 {1,D} {2,S}
4 H u0 p0 c0 {2,S}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.49552,-0.00240434,3.78909e-05,-4.63781e-08,1.79139e-11,-2825.11,5.90608], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[2.92707,0.0139653,-6.84799e-06,1.62522e-09,-1.51692e-13,-2916.23,11.2556], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-23.1374,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (128.874,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    64.45 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    64.45 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    -1.06 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C[C]=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 64,
    label = "CH2CHCHCH",
    molecule = 
"""
multiplicity 2
1 C u0 p0 c0 {2,S} {3,D} {5,S}
2 C u0 p0 c0 {1,S} {4,D} {6,S}
3 C u0 p0 c0 {1,D} {7,S} {8,S}
4 C u1 p0 c0 {2,D} {9,S}
5 H u0 p0 c0 {1,S}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {3,S}
8 H u0 p0 c0 {3,S}
9 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[1.1457,0.0255644,2.15879e-05,-5.75056e-08,2.82649e-11,41905.8,19.7686], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[8.62468,0.016455,-7.56198e-06,1.68853e-09,-1.48864e-13,39582.4,-20.8379], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (345.954,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (203.705,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    88.91 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    88.91 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH]=CC=C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 65,
    label = "CH2CHCHCH2",
    molecule = 
"""
1  C u0 p0 c0 {2,S} {3,D} {5,S}
2  C u0 p0 c0 {1,S} {4,D} {6,S}
3  C u0 p0 c0 {1,D} {7,S} {8,S}
4  C u0 p0 c0 {2,D} {9,S} {10,S}
5  H u0 p0 c0 {1,S}
6  H u0 p0 c0 {2,S}
7  H u0 p0 c0 {3,S}
8  H u0 p0 c0 {3,S}
9  H u0 p0 c0 {4,S}
10 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.84946,0.00803297,7.46508e-05,-1.13376e-07,4.86429e-11,11514.1,12.12], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[8.01039,0.0201403,-9.22096e-06,2.04975e-09,-1.79783e-13,9164.74,-19.9715], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (95.468,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (228.648,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    29.74 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    29.74 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C=CC=C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 66,
    label = "CH2CHCCH",
    molecule = 
"""
1 C u0 p0 c0 {2,D} {3,S} {5,S}
2 C u0 p0 c0 {1,D} {6,S} {7,S}
3 C u0 p0 c0 {1,S} {4,T}
4 C u0 p0 c0 {3,T} {8,S}
5 H u0 p0 c0 {1,S}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {2,S}
8 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[1.31348,0.028689,-1.24493e-05,-7.31864e-09,6.33095e-12,33156.8,17.9383], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[5.47422,0.0178773,-8.62721e-06,2.03e-09,-1.88794e-13,32094.7,-3.38869], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (273.834,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (178.761,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    70.59 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    70.59 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C#CC=C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 67,
    label = "CH2CO",
    molecule = 
"""
1 O u0 p2 c0 {3,D}
2 C u0 p0 c0 {3,D} {4,S} {5,S}
3 C u0 p0 c0 {1,D} {2,D}
4 H u0 p0 c0 {2,S}
5 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.1298,0.017849,-1.66762e-05,8.48858e-09,-1.65223e-12,-7242.5,12.2487], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.15868,0.00970748,-4.75568e-06,1.13558e-09,-1.07083e-13,-7644.89,2.47969], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-61.5828,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (108.088,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -11.06 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -11.06 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C=C=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 68,
    label = "CH3CH2O",
    molecule = 
"""
multiplicity 2
1 O u1 p2 c0 {3,S}
2 C u0 p0 c0 {3,S} {4,S} {5,S} {6,S}
3 C u0 p0 c0 {1,S} {2,S} {7,S} {8,S}
4 H u0 p0 c0 {2,S}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {3,S}
8 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.65518,0.00367636,3.77564e-05,-5.02756e-08,1.99366e-11,-3238.72,4.78565], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[3.41089,0.0200421,-9.81586e-06,2.32924e-09,-2.1754e-13,-3440.3,8.30485], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-26.3012,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (178.761,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =     0.27 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =     0.27 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
CC[O]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 69,
    label = "CH3OOH",
    molecule = 
"""
1 O u0 p2 c0 {2,S} {3,S}
2 O u0 p2 c0 {1,S} {7,S}
3 C u0 p0 c0 {1,S} {4,S} {5,S} {6,S}
4 H u0 p0 c0 {3,S}
5 H u0 p0 c0 {3,S}
6 H u0 p0 c0 {3,S}
7 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.46378,0.00412284,2.9303e-05,-4.10537e-08,1.66846e-11,-16992.3,6.17677], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.39791,0.0146332,-6.98319e-06,1.62143e-09,-1.48733e-13,-17388.3,4.24784], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-140.836,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (149.66,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -27.36 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -27.36 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
COO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 70,
    label = "CH2CHCCH2",
    molecule = 
"""
multiplicity 2
1 C u0 p0 c0 {2,D} {4,S} {5,S}
2 C u0 p0 c0 {1,D} {6,S} {7,S}
3 C u0 p0 c0 {4,D} {8,S} {9,S}
4 C u1 p0 c0 {1,S} {3,D}
5 H u0 p0 c0 {1,S}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {2,S}
8 H u0 p0 c0 {3,S}
9 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[1.79403,0.0271476,6.96203e-07,-2.36657e-08,1.27854e-11,36507.1,16.8923], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[5.71267,0.0211049,-1.02577e-05,2.42344e-09,-2.25826e-13,35341.1,-4.10067], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (302.177,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (203.705,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    78.32 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    78.32 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C=[C]C=C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 71,
    label = "CH3CH2CHO",
    molecule = 
"""
1  O u0 p2 c0 {4,D}
2  C u0 p0 c0 {3,S} {4,S} {5,S} {6,S}
3  C u0 p0 c0 {2,S} {7,S} {8,S} {9,S}
4  C u0 p0 c0 {1,D} {2,S} {10,S}
5  H u0 p0 c0 {2,S}
6  H u0 p0 c0 {2,S}
7  H u0 p0 c0 {3,S}
8  H u0 p0 c0 {3,S}
9  H u0 p0 c0 {3,S}
10 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[8.50549,-0.0165808,9.56237e-05,-1.08858e-07,4.08199e-11,-24848.5,-9.85421], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[3.32125,0.0263055,-1.28845e-05,3.05213e-09,-2.8424e-13,-24694.8,10.2976], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-204.268,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (224.491,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -40.89 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -40.89 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
CCC=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 72,
    label = "HCCO",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {3,D}
2 C u1 p0 c0 {3,D} {4,S}
3 C u0 p0 c0 {1,D} {2,D}
4 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.34281,0.0198576,-3.3114e-05,2.93478e-08,-1.00964e-11,19859.5,11.5902], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.59125,0.00624386,-3.22937e-06,8.12549e-10,-8.03406e-14,19587,1.73776], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (164.102,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (83.1447,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   107.02 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   107.02 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    41.86 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH]=C=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 73,
    label = "CH3C(O)CH3",
    molecule = 
"""
1  O u0 p2 c0 {4,D}
2  C u0 p0 c0 {4,S} {5,S} {6,S} {7,S}
3  C u0 p0 c0 {4,S} {8,S} {9,S} {10,S}
4  C u0 p0 c0 {1,D} {2,S} {3,S}
5  H u0 p0 c0 {2,S}
6  H u0 p0 c0 {2,S}
7  H u0 p0 c0 {2,S}
8  H u0 p0 c0 {3,S}
9  H u0 p0 c0 {3,S}
10 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.76438,0.00159939,6.06691e-05,-7.86765e-08,3.10393e-11,-28049.1,6.03675], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[3.09283,0.0264852,-1.29739e-05,3.07919e-09,-2.87603e-13,-28446.3,10.0989], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-232.572,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (224.491,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    27.62 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    27.62 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    28.65 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    33.97 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =   -47.96 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
CC(C)=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 74,
    label = "CH2CHCHO",
    molecule = 
"""
1 O u0 p2 c0 {4,D}
2 C u0 p0 c0 {3,D} {4,S} {5,S}
3 C u0 p0 c0 {2,D} {6,S} {7,S}
4 C u0 p0 c0 {1,D} {2,S} {8,S}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {3,S}
7 H u0 p0 c0 {3,S}
8 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.63684,0.0190379,7.86356e-06,-2.38291e-08,1.09534e-11,-9605.77,12.066], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.51822,0.0204327,-1.07168e-05,2.69204e-09,-2.63625e-13,-10378,0.929143], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-80.5632,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (178.761,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -39.80 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -39.80 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    69.30 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    31.40 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    32.15 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    24.42 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    42.42 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    45.50 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =   -13.39 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C=CC=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 75,
    label = "H2C4O",
    molecule = 
"""
1 O u0 p2 c0 {5,D}
2 C u0 p0 c0 {3,D} {6,S} {7,S}
3 C u0 p0 c0 {2,D} {4,D}
4 C u0 p0 c0 {3,D} {5,D}
5 C u0 p0 c0 {1,D} {4,D}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.81097,0.01314,9.86507e-07,-6.12072e-09,1.64e-12,25458,2.11342], Tmin=(298,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[10.2689,0.00489616,-4.88508e-07,-2.70857e-10,5.10701e-14,23469,-28.1598], Tmin=(1000,'K'), Tmax=(4000,'K')),
        ],
        Tmin = (298,'K'),
        Tmax = (4000,'K'),
        E0 = (213.612,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (157.975,'J/mol/K'),
    ),
    shortDesc = """120189""",
    longDesc = 
"""
120189
_low T polynomial Tmin changed from 300.0 to 298.0 K when importing to RMG.
C=C=C=C=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 76,
    label = "CH2CC",
    molecule = 
"""
1 C u0 p0 c0 {2,D} {4,S} {5,S}
2 C u0 p0 c0 {1,D} {3,D}
3 C u0 p1 c0 {2,D}
4 H u0 p0 c0 {1,S}
5 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.49913,0.00274181,1.64924e-05,-2.2529e-08,8.95057e-12,65045.3,2.55337], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[3.98255,0.0100687,-4.97573e-06,1.1916e-09,-1.12274e-13,64936.9,3.88782], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (541.226,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (108.088,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   132.15 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   132.15 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[C]=C=C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 77,
    label = "c-CH2OCH(CH2O)",
    molecule = 
"""
multiplicity 2
1  O u0 p2 c0 {3,S} {4,S}
2  O u1 p2 c0 {5,S}
3  C u0 p0 c0 {1,S} {4,S} {5,S} {6,S}
4  C u0 p0 c0 {1,S} {3,S} {7,S} {8,S}
5  C u0 p0 c0 {2,S} {3,S} {9,S} {10,S}
6  H u0 p0 c0 {3,S}
7  H u0 p0 c0 {4,S}
8  H u0 p0 c0 {4,S}
9  H u0 p0 c0 {5,S}
10 H u0 p0 c0 {5,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.85787,0.00257457,7.58749e-05,-1.05905e-07,4.37117e-11,-3419.21,7.76842], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[6.62418,0.0237876,-1.18882e-05,2.86059e-09,-2.6965e-13,-4932.67,-7.02398], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-27.4059,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (228.648,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
[O]CC1CO1
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 78,
    label = "C5H5(L)",
    molecule = 
"""
multiplicity 2
1  C u0 p0 c0 {2,D} {3,S} {6,S}
2  C u0 p0 c0 {1,D} {4,S} {7,S}
3  C u1 p0 c0 {1,S} {8,S} {9,S}
4  C u0 p0 c0 {2,S} {5,T}
5  C u0 p0 c0 {4,T} {10,S}
6  H u0 p0 c0 {1,S}
7  H u0 p0 c0 {2,S}
8  H u0 p0 c0 {3,S}
9  H u0 p0 c0 {3,S}
10 H u0 p0 c0 {5,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[-0.860045,0.051832,-4.67951e-05,2.14123e-08,-3.87183e-12,47193.2,28.285], Tmin=(298,'K'), Tmax=(1402,'K')),
            NASAPolynomial(coeffs=[13.8816,0.0114455,-3.83729e-06,5.88208e-10,-3.3838e-14,42712.7,-48.7035], Tmin=(1402,'K'), Tmax=(5000,'K')),
        ],
        Tmin = (298,'K'),
        Tmax = (5000,'K'),
        E0 = (388.887,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (224.491,'J/mol/K'),
    ),
    shortDesc = """Burcat""",
    longDesc = 
"""
Burcat
_low T polynomial Tmin changed from 300.0 to 298.0 K when importing to RMG.
C#CC=C[CH2]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 79,
    label = "CH2CCHCH3",
    molecule = 
"""
1  C u0 p0 c0 {2,S} {5,S} {6,S} {7,S}
2  C u0 p0 c0 {1,S} {4,D} {8,S}
3  C u0 p0 c0 {4,D} {9,S} {10,S}
4  C u0 p0 c0 {2,D} {3,D}
5  H u0 p0 c0 {1,S}
6  H u0 p0 c0 {1,S}
7  H u0 p0 c0 {1,S}
8  H u0 p0 c0 {2,S}
9  H u0 p0 c0 {3,S}
10 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.95094,0.0120547,3.67038e-05,-5.61056e-08,2.3352e-11,17541,7.83482], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.04192,0.0257709,-1.25447e-05,2.96374e-09,-2.75922e-13,16966.4,4.33164], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (146.235,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (228.648,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    41.95 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    41.95 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C=C=CC
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 80,
    label = "CHCCH",
    molecule = 
"""
multiplicity 3
1 C u0 p0 c0 {2,S} {3,T}
2 C u2 p0 c0 {1,S} {4,S}
3 C u0 p0 c0 {1,T} {5,S}
4 H u0 p0 c0 {2,S}
5 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[5.78079,0.0139699,-2.21823e-05,2.03067e-08,-7.20233e-12,63685.9,-4.1486], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[6.73269,0.00610046,-2.70454e-06,5.9727e-10,-5.31224e-14,63673.6,-7.81105], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (531.006,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (103.931,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   129.60 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   129.60 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH]C#C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 81,
    label = "c-CHCCH",
    molecule = 
"""
1 C u0 p0 c0 {2,D} {3,S} {4,S}
2 C u0 p0 c0 {1,D} {3,S} {5,S}
3 C u0 p1 c0 {1,S} {2,S}
4 H u0 p0 c0 {1,S}
5 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.99,0.00105144,3.60289e-05,-5.16243e-08,2.17512e-11,58363.7,9.90907], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.43245,0.00923785,-4.39098e-06,1.00919e-09,-9.12117e-14,57511.5,-0.115364], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (484.73,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (108.088,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   118.53 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   118.53 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[C]1C=C1
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 82,
    label = "CHOH",
    molecule = 
"""
1 O u0 p1 c+1 {2,D} {4,S}
2 C u0 p1 c-1 {1,D} {3,S}
3 H u0 p0 c0 {2,S}
4 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.77454,-0.0108968,4.47534e-05,-4.7966e-08,1.73119e-11,11843.5,1.50147], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[1.99559,0.0101668,-5.42903e-06,1.38068e-09,-1.37067e-13,11971.2,12.6387], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (98.9539,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (83.1447,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    26.92 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    26.92 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH-]=[OH+]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 83,
    label = "CCO",
    molecule = 
"""
multiplicity 3
1 O u0 p2 c0 {2,D}
2 C u0 p0 c0 {1,D} {3,D}
3 C u2 p0 c0 {2,D}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.0315,0.0110744,-1.64643e-05,1.40153e-08,-4.87136e-12,44548,8.17433], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.34401,0.00437479,-2.56e-06,6.99893e-10,-7.32214e-14,44319.7,2.09419], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (370.205,'kJ/mol'),
        Cp0 = (29.1007,'J/mol/K'),
        CpInf = (62.3585,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    90.08 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    90.08 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[C]=C=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 84,
    label = "CHCOH",
    molecule = 
"""
1 O u0 p2 c0 {2,S} {5,S}
2 C u0 p0 c0 {1,S} {3,T}
3 C u0 p0 c0 {2,T} {4,S}
4 H u0 p0 c0 {3,S}
5 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[1.70545,0.0256643,-3.70528e-05,2.85005e-08,-8.63988e-12,9673.13,13.8174], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[5.39095,0.00742966,-3.31368e-06,7.36586e-10,-6.58889e-14,9084.78,-3.16494], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (78.9381,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (103.931,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    22.54 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    22.54 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C#CO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 85,
    label = "OCHCH2CH2O",
    molecule = 
"""
multiplicity 2
1  O u1 p2 c0 {4,S}
2  O u0 p2 c0 {5,D}
3  C u0 p0 c0 {4,S} {5,S} {6,S} {7,S}
4  C u0 p0 c0 {1,S} {3,S} {8,S} {9,S}
5  C u0 p0 c0 {2,D} {3,S} {10,S}
6  H u0 p0 c0 {3,S}
7  H u0 p0 c0 {3,S}
8  H u0 p0 c0 {4,S}
9  H u0 p0 c0 {4,S}
10 H u0 p0 c0 {5,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[6.63727,-0.00168038,7.29564e-05,-9.52722e-08,3.80675e-11,-15295.7,1.68412], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[6.05557,0.0242008,-1.22419e-05,2.97743e-09,-2.83361e-13,-16147.4,-0.741876], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-125.692,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (224.491,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
[O]CCC=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 86,
    label = "CH2CCCH",
    molecule = 
"""
multiplicity 2
1 C u0 p0 c0 {2,D} {5,S} {6,S}
2 C u1 p0 c0 {1,D} {3,S}
3 C u0 p0 c0 {2,S} {4,T}
4 C u0 p0 c0 {3,T} {7,S}
5 H u0 p0 c0 {1,S}
6 H u0 p0 c0 {1,S}
7 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.99622,0.0301254,-3.6041e-05,2.51513e-08,-7.28266e-12,57706.7,10.7415], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[6.3787,0.0139906,-6.93802e-06,1.67833e-09,-1.6027e-13,57134.5,-4.99679], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (479.624,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (153.818,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   118.64 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   118.64 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C#C[C]=C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 87,
    label = "CHCHCCH",
    molecule = 
"""
multiplicity 2
1 C u0 p0 c0 {2,S} {3,D} {5,S}
2 C u0 p0 c0 {1,S} {4,T}
3 C u1 p0 c0 {1,D} {6,S}
4 C u0 p0 c0 {2,T} {7,S}
5 H u0 p0 c0 {1,S}
6 H u0 p0 c0 {3,S}
7 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[0.555767,0.0383734,-4.54351e-05,2.82911e-08,-6.88764e-12,63905.9,21.1051], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[6.35839,0.0138745,-6.81415e-06,1.63353e-09,-1.54727e-13,62796.9,-6.58685], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (529.095,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (153.818,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   130.61 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   130.61 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH]=CC#C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 88,
    label = "CH3CHCH2OH",
    molecule = 
"""
multiplicity 2
1  O u0 p2 c0 {2,S} {11,S}
2  C u0 p0 c0 {1,S} {4,S} {5,S} {6,S}
3  C u0 p0 c0 {4,S} {7,S} {8,S} {9,S}
4  C u1 p0 c0 {2,S} {3,S} {10,S}
5  H u0 p0 c0 {2,S}
6  H u0 p0 c0 {2,S}
7  H u0 p0 c0 {3,S}
8  H u0 p0 c0 {3,S}
9  H u0 p0 c0 {3,S}
10 H u0 p0 c0 {4,S}
11 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[6.59195,0.00159621,5.94167e-05,-7.6319e-08,2.99385e-11,-9362.82,0.460428], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.65161,0.0265376,-1.26229e-05,2.9263e-09,-2.68223e-13,-9649.95,6.07882], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-76.0844,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (245.277,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
C[CH]CO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 89,
    label = "CHCCCH",
    molecule = 
"""
1 C u0 p0 c0 {2,S} {3,T}
2 C u0 p0 c0 {1,S} {4,T}
3 C u0 p0 c0 {1,T} {5,S}
4 C u0 p0 c0 {2,T} {6,S}
5 H u0 p0 c0 {3,S}
6 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[-0.569945,0.0498913,-8.38899e-05,7.07814e-08,-2.29608e-11,53546.9,21.2015], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[6.60865,0.0108337,-5.37369e-06,1.30997e-09,-1.26536e-13,52526,-11.1383], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (442.73,'kJ/mol'),
        Cp0 = (29.1007,'J/mol/K'),
        CpInf = (133.032,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   108.98 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   108.98 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C#CC#C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 90,
    label = "OCCHO",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {3,D}
2 O u0 p2 c0 {4,D}
3 C u0 p0 c0 {1,D} {4,S} {5,S}
4 C u1 p0 c0 {2,D} {3,S}
5 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.91137,0.0106363,1.05275e-06,-9.41738e-09,4.68732e-12,-9472.58,8.42182], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[5.27351,0.00952594,-5.10455e-06,1.30509e-09,-1.29637e-13,-9944.34,0.831566], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-78.6306,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (103.931,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =     3.29 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =     3.29 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =   -15.22 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
O=[C]C=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 91,
    label = "C4H",
    molecule = 
"""
multiplicity 2
1 C u0 p0 c0 {2,S} {3,T}
2 C u0 p0 c0 {1,S} {4,T}
3 C u0 p0 c0 {1,T} {5,S}
4 C u1 p0 c0 {2,T}
5 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.19529,0.0312945,-5.28921e-05,4.61037e-08,-1.54892e-11,94954.2,11.6445], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[6.0382,0.00862128,-4.45675e-06,1.11996e-09,-1.10566e-13,94473,-5.29595], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (789.046,'kJ/mol'),
        Cp0 = (29.1007,'J/mol/K'),
        CpInf = (108.088,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   190.63 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   190.63 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[C]#CC#C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 92,
    label = "C3H",
    molecule = 
"""
multiplicity 2
1 C u1 p0 c0 {2,D} {4,S}
2 C u0 p0 c0 {1,D} {3,D}
3 C u0 p1 c0 {2,D}
4 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.35748,0.0120883,-1.94013e-05,1.79452e-08,-6.49578e-12,84943.8,2.21889], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[5.27068,0.00531394,-2.69315e-06,6.67824e-10,-6.53577e-14,84881.7,-1.51742], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (706.686,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (83.1447,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   170.74 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   170.74 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C=C=[CH]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 93,
    label = "c-CH2OCH(CH2OOH)",
    molecule = 
"""
1  O u0 p2 c0 {4,S} {5,S}
2  O u0 p2 c0 {3,S} {6,S}
3  O u0 p2 c0 {2,S} {12,S}
4  C u0 p0 c0 {1,S} {5,S} {6,S} {7,S}
5  C u0 p0 c0 {1,S} {4,S} {10,S} {11,S}
6  C u0 p0 c0 {2,S} {4,S} {8,S} {9,S}
7  H u0 p0 c0 {4,S}
8  H u0 p0 c0 {6,S}
9  H u0 p0 c0 {6,S}
10 H u0 p0 c0 {5,S}
11 H u0 p0 c0 {5,S}
12 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[1.1404,0.0571151,-4.38411e-05,7.36959e-09,4.22779e-12,-22747.4,19.8127], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[12.656,0.0217018,-1.06671e-05,2.56477e-09,-2.43846e-13,-25518.9,-38.1889], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-190.023,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (270.22,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
OOCC1CO1
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 94,
    label = "OHCH2CH2OO",
    molecule = 
"""
multiplicity 2
1  O u0 p2 c0 {3,S} {4,S}
2  O u0 p2 c0 {5,S} {10,S}
3  O u1 p2 c0 {1,S}
4  C u0 p0 c0 {1,S} {5,S} {6,S} {7,S}
5  C u0 p0 c0 {2,S} {4,S} {8,S} {9,S}
6  H u0 p0 c0 {4,S}
7  H u0 p0 c0 {4,S}
8  H u0 p0 c0 {5,S}
9  H u0 p0 c0 {5,S}
10 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.69624,0.027808,1.10169e-05,-4.55073e-08,2.39422e-11,-22608.4,11.3492], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[11.0091,0.0153907,-6.7655e-06,1.44306e-09,-1.2142e-13,-24710,-27.4918], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-187.317,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (220.334,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
DHf(0K) =   -23.97 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =   -66.75 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =   -36.89 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    18.64 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =   -71.75 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
[O]OCCO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 95,
    label = "OCHCH2CH2OOH",
    molecule = 
"""
1  O u0 p2 c0 {2,S} {5,S}
2  O u0 p2 c0 {1,S} {12,S}
3  O u0 p2 c0 {6,D}
4  C u0 p0 c0 {5,S} {6,S} {7,S} {8,S}
5  C u0 p0 c0 {1,S} {4,S} {9,S} {10,S}
6  C u0 p0 c0 {3,D} {4,S} {11,S}
7  H u0 p0 c0 {4,S}
8  H u0 p0 c0 {4,S}
9  H u0 p0 c0 {5,S}
10 H u0 p0 c0 {5,S}
11 H u0 p0 c0 {6,S}
12 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[7.81143,0.0257007,-7.37938e-06,-2.00858e-09,7.6706e-13,-34455.9,-6.63559], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[7.89997,0.0284112,-1.47533e-05,3.69581e-09,-3.62474e-13,-34641.9,-7.88988], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-283.851,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (266.063,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
O=CCCOO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 96,
    label = "CH2CCCH2",
    molecule = 
"""
1 C u0 p0 c0 {3,D} {5,S} {6,S}
2 C u0 p0 c0 {4,D} {7,S} {8,S}
3 C u0 p0 c0 {1,D} {4,D}
4 C u0 p0 c0 {2,D} {3,D}
5 H u0 p0 c0 {1,S}
6 H u0 p0 c0 {1,S}
7 H u0 p0 c0 {2,S}
8 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.49172,0.022743,-1.41463e-06,-1.62254e-08,9.01768e-12,36920.8,12.0358], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[5.22778,0.0184708,-9.03037e-06,2.14488e-09,-2.00829e-13,36110.5,-2.60306], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (306.233,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (182.918,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    78.25 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    78.25 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C=C=C=C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 97,
    label = "CH2CH2CHO",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {4,D}
2 C u0 p0 c0 {3,S} {4,S} {5,S} {6,S}
3 C u1 p0 c0 {2,S} {7,S} {8,S}
4 C u0 p0 c0 {1,D} {2,S} {9,S}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {3,S}
8 H u0 p0 c0 {3,S}
9 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[7.15412,-0.00189976,5.288e-05,-6.57258e-08,2.55273e-11,262.009,-4.02022], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[5.01384,0.0209562,-1.02285e-05,2.41947e-09,-2.25307e-13,124.623,3.18557], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (4.03791,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (199.547,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =     7.79 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =     7.79 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH2]CC=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 98,
    label = "CH2CHCH2O",
    molecule = 
"""
multiplicity 2
1 O u1 p2 c0 {2,S}
2 C u0 p0 c0 {1,S} {3,S} {5,S} {6,S}
3 C u0 p0 c0 {2,S} {4,D} {7,S}
4 C u0 p0 c0 {3,D} {8,S} {9,S}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {3,S}
8 H u0 p0 c0 {4,S}
9 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.99694,0.00424554,5.33619e-05,-7.52552e-08,3.11223e-11,10100.6,5.09006], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[5.6241,0.020804,-1.01169e-05,2.38065e-09,-2.20349e-13,9213.36,-2.10418], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (84.8438,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (203.705,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    26.99 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    26.99 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C=CC[O]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 99,
    label = "CH3CHCHO",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {4,D}
2 C u0 p0 c0 {3,S} {5,S} {6,S} {7,S}
3 C u1 p0 c0 {2,S} {4,S} {8,S}
4 C u0 p0 c0 {1,D} {3,S} {9,S}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {2,S}
8 H u0 p0 c0 {3,S}
9 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[5.87382,-0.000650185,5.72326e-05,-7.28124e-08,2.8541e-11,-5353,0.680501], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.06312,0.0230746,-1.13965e-05,2.69304e-09,-2.49393e-13,-5646.61,5.80725], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-43.1573,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (199.547,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    -3.55 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    -3.55 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C[CH]C=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 100,
    label = "CH3CHCO",
    molecule = 
"""
1 O u0 p2 c0 {4,D}
2 C u0 p0 c0 {3,S} {5,S} {6,S} {7,S}
3 C u0 p0 c0 {2,S} {4,D} {8,S}
4 C u0 p0 c0 {1,D} {3,D}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {2,S}
8 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.3534,0.00789875,2.83052e-05,-4.14211e-08,1.68644e-11,-9454.29,6.46581], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[3.98715,0.019626,-9.72683e-06,2.33467e-09,-2.20362e-13,-9796.32,5.97051], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-78.1335,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (178.761,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -12.91 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -12.91 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
CC=C=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 101,
    label = "CH3C(OH)CH3",
    molecule = 
"""
multiplicity 2
1  O u0 p2 c0 {4,S} {11,S}
2  C u0 p0 c0 {4,S} {5,S} {6,S} {7,S}
3  C u0 p0 c0 {4,S} {8,S} {9,S} {10,S}
4  C u1 p0 c0 {1,S} {2,S} {3,S}
5  H u0 p0 c0 {2,S}
6  H u0 p0 c0 {2,S}
7  H u0 p0 c0 {2,S}
8  H u0 p0 c0 {3,S}
9  H u0 p0 c0 {3,S}
10 H u0 p0 c0 {3,S}
11 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.80271,0.0161788,2.62133e-05,-4.43216e-08,1.86515e-11,-13821.3,4.57196], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[5.30525,0.0261207,-1.25828e-05,2.95628e-09,-2.74589e-13,-14397,-0.470991], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-114.001,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (245.277,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -14.55 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -14.55 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
C[C](C)O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 102,
    label = "C6H4",
    molecule = 
"""
1  C u0 p0 c0 {2,S} {3,D} {7,S}
2  C u0 p0 c0 {1,S} {4,D} {8,S}
3  C u0 p0 c0 {1,D} {6,S} {9,S}
4  C u0 p0 c0 {2,D} {5,S} {10,S}
5  C u0 p0 c0 {4,S} {6,T}
6  C u0 p0 c0 {3,S} {5,T}
7  H u0 p0 c0 {1,S}
8  H u0 p0 c0 {2,S}
9  H u0 p0 c0 {3,S}
10 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[-0.872654,0.0390644,-1.18484e-05,-1.10868e-08,6.26175e-12,53857.1,28.0098], Tmin=(200,'K'), Tmax=(1100,'K')),
            NASAPolynomial(coeffs=[10.8991,0.0153679,-5.59377e-06,9.15737e-10,-5.54783e-14,50111.1,-35.1593], Tmin=(1100,'K'), Tmax=(5000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (5000,'K'),
        E0 = (443.362,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (232.805,'J/mol/K'),
    ),
    shortDesc = """0""",
    longDesc = 
"""
0.
C1#CC=CC=C1
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 103,
    label = "C5H5",
    molecule = 
"""
multiplicity 2
1  C u1 p0 c0 {2,S} {5,S} {6,S}
2  C u0 p0 c0 {1,S} {3,D} {7,S}
3  C u0 p0 c0 {2,D} {4,S} {8,S}
4  C u0 p0 c0 {3,S} {5,D} {9,S}
5  C u0 p0 c0 {1,S} {4,D} {10,S}
6  H u0 p0 c0 {1,S}
7  H u0 p0 c0 {2,S}
8  H u0 p0 c0 {3,S}
9  H u0 p0 c0 {4,S}
10 H u0 p0 c0 {5,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[0.100744,0.0317884,6.44702e-06,-3.11695e-08,1.39593e-11,29811.9,26.555], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[10.0304,0.0160164,-5.815e-06,9.51907e-10,-5.77231e-14,26628.6,-27.3367], Tmin=(1000,'K'), Tmax=(5000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (5000,'K'),
        E0 = (244.2,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (232.805,'J/mol/K'),
    ),
    shortDesc = """0""",
    longDesc = 
"""
0.
[CH]1C=CC=C1
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 104,
    label = "C5H6",
    molecule = 
"""
1  C u0 p0 c0 {2,S} {3,S} {6,S} {7,S}
2  C u0 p0 c0 {1,S} {4,D} {8,S}
3  C u0 p0 c0 {1,S} {5,D} {9,S}
4  C u0 p0 c0 {2,D} {5,S} {10,S}
5  C u0 p0 c0 {3,D} {4,S} {11,S}
6  H u0 p0 c0 {1,S}
7  H u0 p0 c0 {1,S}
8  H u0 p0 c0 {2,S}
9  H u0 p0 c0 {3,S}
10 H u0 p0 c0 {4,S}
11 H u0 p0 c0 {5,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[-0.364333,0.0270777,2.75594e-05,-5.25463e-08,2.10007e-11,14666.5,26.1436], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[9.12525,0.0196816,-7.18964e-06,1.18187e-09,-7.1887e-14,11240.5,-27.2787], Tmin=(1000,'K'), Tmax=(5000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (5000,'K'),
        E0 = (119.769,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (257.749,'J/mol/K'),
    ),
    shortDesc = """0""",
    longDesc = 
"""
0.
C1=CCC=C1
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 105,
    label = "CH2CCC",
    molecule = 
"""
1 C u0 p0 c0 {2,D} {5,S} {6,S}
2 C u0 p0 c0 {1,D} {3,D}
3 C u0 p0 c0 {2,D} {4,D}
4 C u0 p1 c0 {3,D}
5 H u0 p0 c0 {1,S}
6 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.18619,0.0216713,-2.0649e-05,1.13475e-08,-2.66154e-12,76344.3,8.58178], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[5.72875,0.0118728,-6.05228e-06,1.48847e-09,-1.43371e-13,75796.5,-3.82475], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (634.566,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (133.032,'J/mol/K'),
    ),
    shortDesc = """vib model: harm""",
    longDesc = 
"""
vib model: harm
tors model: 1dhr
sym model: HCO_model
energy level: 1.00 x RRccsd(t)-f12/cc-pvtz-f12//RUb2plypd3/cc-pvtz
tors level: RUb2plypd3/cc-pvtz//RUb2plypd3/cc-pvtz
reference scheme: cbh2
Hf(0 K) = 154.69, Hf(298 K) = 155.19 kcal/mol.
[C]=C=C=C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 106,
    label = "CH2OCHCH2",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {2,S} {4,S}
2 C u0 p0 c0 {1,S} {3,D} {5,S}
3 C u0 p0 c0 {2,D} {6,S} {7,S}
4 C u1 p0 c0 {1,S} {8,S} {9,S}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {3,S}
7 H u0 p0 c0 {3,S}
8 H u0 p0 c0 {4,S}
9 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.55671,0.0166277,2.40291e-05,-4.71383e-08,2.12908e-11,8729.8,10.8175], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[6.77147,0.0186633,-8.97237e-06,2.09687e-09,-1.93383e-13,7485.74,-7.96488], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (72.7665,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (199.547,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    24.00 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    24.00 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH2]OC=C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 107,
    label = "CH2CHCHOH",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {3,S} {9,S}
2 C u0 p0 c0 {3,D} {4,S} {5,S}
3 C u0 p0 c0 {1,S} {2,D} {6,S}
4 C u1 p0 c0 {2,S} {7,S} {8,S}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {3,S}
7 H u0 p0 c0 {4,S}
8 H u0 p0 c0 {4,S}
9 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.09734,0.0267808,2.71083e-06,-2.77295e-08,1.47595e-11,-2781.84,15.5179], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[7.32032,0.0179675,-8.42942e-06,1.93731e-09,-1.76664e-13,-4314.21,-12.3326], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-24.1561,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (199.547,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =     0.08 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =     0.08 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =     1.14 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH2]C=CO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 108,
    label = "CH3CHCH2OOH",
    molecule = 
"""
multiplicity 2
1  O u0 p2 c0 {2,S} {3,S}
2  O u0 p2 c0 {1,S} {12,S}
3  C u0 p0 c0 {1,S} {5,S} {6,S} {7,S}
4  C u0 p0 c0 {5,S} {8,S} {9,S} {10,S}
5  C u1 p0 c0 {3,S} {4,S} {11,S}
6  H u0 p0 c0 {3,S}
7  H u0 p0 c0 {3,S}
8  H u0 p0 c0 {4,S}
9  H u0 p0 c0 {4,S}
10 H u0 p0 c0 {4,S}
11 H u0 p0 c0 {5,S}
12 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[6.86003,0.00564609,6.38283e-05,-8.82929e-08,3.59127e-11,-720.1,1.56282], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[6.96965,0.0274773,-1.33447e-05,3.14368e-09,-2.9177e-13,-1639.26,-3.8669], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-3.98498,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (266.063,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
C[CH]COO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 109,
    label = "CH2CH2CH2OH",
    molecule = 
"""
multiplicity 2
1  O u0 p2 c0 {3,S} {11,S}
2  C u0 p0 c0 {3,S} {4,S} {5,S} {6,S}
3  C u0 p0 c0 {1,S} {2,S} {7,S} {8,S}
4  C u1 p0 c0 {2,S} {9,S} {10,S}
5  H u0 p0 c0 {2,S}
6  H u0 p0 c0 {2,S}
7  H u0 p0 c0 {3,S}
8  H u0 p0 c0 {3,S}
9  H u0 p0 c0 {4,S}
10 H u0 p0 c0 {4,S}
11 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[8.66092,-0.0111429,9.5514e-05,-1.18241e-07,4.67676e-11,-8521.17,-9.27183], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[6.60232,0.0234687,-1.0661e-05,2.35403e-09,-2.05356e-13,-9130.85,-5.03073], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-67.6557,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (245.277,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
[CH2]CCO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 110,
    label = "CH3CH2CH2OO",
    molecule = 
"""
multiplicity 2
1  O u0 p2 c0 {2,S} {4,S}
2  O u1 p2 c0 {1,S}
3  C u0 p0 c0 {4,S} {5,S} {6,S} {7,S}
4  C u0 p0 c0 {1,S} {3,S} {8,S} {9,S}
5  C u0 p0 c0 {3,S} {10,S} {11,S} {12,S}
6  H u0 p0 c0 {3,S}
7  H u0 p0 c0 {3,S}
8  H u0 p0 c0 {4,S}
9  H u0 p0 c0 {4,S}
10 H u0 p0 c0 {5,S}
11 H u0 p0 c0 {5,S}
12 H u0 p0 c0 {5,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[5.49349,0.00861419,6.26085e-05,-8.95472e-08,3.69051e-11,-7322.65,6.13317], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[6.05391,0.0292393,-1.42844e-05,3.37991e-09,-3.14698e-13,-8352.5,-1.58755], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-59.6769,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (270.22,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
CCCO[O]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 111,
    label = "OHOCH2CH2CH2OO",
    molecule = 
"""
multiplicity 2
1  O u0 p2 c0 {3,S} {6,S}
2  O u0 p2 c0 {4,S} {7,S}
3  O u0 p2 c0 {1,S} {14,S}
4  O u1 p2 c0 {2,S}
5  C u0 p0 c0 {6,S} {7,S} {8,S} {9,S}
6  C u0 p0 c0 {1,S} {5,S} {12,S} {13,S}
7  C u0 p0 c0 {2,S} {5,S} {10,S} {11,S}
8  H u0 p0 c0 {5,S}
9  H u0 p0 c0 {5,S}
10 H u0 p0 c0 {7,S}
11 H u0 p0 c0 {7,S}
12 H u0 p0 c0 {6,S}
13 H u0 p0 c0 {6,S}
14 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[7.52451,0.0379778,-1.25011e-05,-1.06215e-08,7.22521e-12,-17957.6,-4.18426], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[11.6489,0.0296664,-1.50494e-05,3.69554e-09,-3.56419e-13,-19139.7,-25.9657], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-146.688,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (311.793,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
[O]OCCCOO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 112,
    label = "CH2CH(OOH)CH2OOH",
    molecule = 
"""
multiplicity 2
1  O u0 p2 c0 {4,S} {5,S}
2  O u0 p2 c0 {3,S} {6,S}
3  O u0 p2 c0 {2,S} {13,S}
4  O u0 p2 c0 {1,S} {14,S}
5  C u0 p0 c0 {1,S} {6,S} {7,S} {8,S}
6  C u0 p0 c0 {2,S} {5,S} {9,S} {10,S}
7  C u1 p0 c0 {5,S} {11,S} {12,S}
8  H u0 p0 c0 {5,S}
9  H u0 p0 c0 {6,S}
10 H u0 p0 c0 {6,S}
11 H u0 p0 c0 {7,S}
12 H u0 p0 c0 {7,S}
13 H u0 p0 c0 {3,S}
14 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[7.5375,0.0358055,7.14075e-06,-4.28201e-08,2.23102e-11,-11790.8,-1.46257], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[14.7509,0.0247367,-1.21237e-05,2.87916e-09,-2.69264e-13,-13957.3,-40.1784], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-94.8952,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (307.635,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
[CH2]C(COO)OO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 113,
    label = "CH3C(OOH)CH2",
    molecule = 
"""
1  O u0 p2 c0 {2,S} {4,S}
2  O u0 p2 c0 {1,S} {11,S}
3  C u0 p0 c0 {4,S} {6,S} {7,S} {8,S}
4  C u0 p0 c0 {1,S} {3,S} {5,D}
5  C u0 p0 c0 {4,D} {9,S} {10,S}
6  H u0 p0 c0 {3,S}
7  H u0 p0 c0 {3,S}
8  H u0 p0 c0 {3,S}
9  H u0 p0 c0 {5,S}
10 H u0 p0 c0 {5,S}
11 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[1.26166,0.0508044,-5.16661e-05,2.76693e-08,-5.59215e-12,-12198.6,19.4839], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[8.33996,0.0227823,-1.10028e-05,2.60127e-09,-2.43641e-13,-13622.9,-14.702], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-102.518,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (245.277,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
C=C(C)OO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 114,
    label = "CH2CH2CH2OOH",
    molecule = 
"""
multiplicity 2
1  O u0 p2 c0 {2,S} {4,S}
2  O u0 p2 c0 {1,S} {12,S}
3  C u0 p0 c0 {4,S} {5,S} {6,S} {7,S}
4  C u0 p0 c0 {1,S} {3,S} {8,S} {9,S}
5  C u1 p0 c0 {3,S} {10,S} {11,S}
6  H u0 p0 c0 {3,S}
7  H u0 p0 c0 {3,S}
8  H u0 p0 c0 {4,S}
9  H u0 p0 c0 {4,S}
10 H u0 p0 c0 {5,S}
11 H u0 p0 c0 {5,S}
12 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.20441,0.0273606,1.36932e-05,-3.99926e-08,1.90035e-11,551.907,12.1898], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[7.82562,0.0266731,-1.30321e-05,3.09166e-09,-2.89129e-13,-729.645,-8.3128], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (5.39564,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (266.063,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
[CH2]CCOO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 115,
    label = "CH3CHCHOH",
    molecule = 
"""
1  O u0 p2 c0 {4,S} {10,S}
2  C u0 p0 c0 {3,S} {5,S} {6,S} {7,S}
3  C u0 p0 c0 {2,S} {4,D} {8,S}
4  C u0 p0 c0 {1,S} {3,D} {9,S}
5  H u0 p0 c0 {2,S}
6  H u0 p0 c0 {2,S}
7  H u0 p0 c0 {2,S}
8  H u0 p0 c0 {3,S}
9  H u0 p0 c0 {4,S}
10 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.83375,0.0220208,5.21857e-06,-2.1392e-08,1.01094e-11,-19425.9,7.22684], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[5.35999,0.0231902,-1.11282e-05,2.61121e-09,-2.42639e-13,-20018.3,-1.72507], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-161.105,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (224.491,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -30.59 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -30.59 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
CC=CO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 116,
    label = "CH2CHCH2OH",
    molecule = 
"""
1  O u0 p2 c0 {2,S} {10,S}
2  C u0 p0 c0 {1,S} {3,S} {5,S} {6,S}
3  C u0 p0 c0 {2,S} {4,D} {7,S}
4  C u0 p0 c0 {3,D} {8,S} {9,S}
5  H u0 p0 c0 {2,S}
6  H u0 p0 c0 {2,S}
7  H u0 p0 c0 {3,S}
8  H u0 p0 c0 {4,S}
9  H u0 p0 c0 {4,S}
10 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.20262,0.0258588,-1.33011e-05,3.43983e-09,-4.87948e-13,-16932.7,5.50859], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.94312,0.0238823,-1.16216e-05,2.76994e-09,-2.61486e-13,-17122.5,1.69687], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-140.171,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (224.491,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -25.54 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -25.54 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C=CCO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 117,
    label = "CH3CHCHOOH",
    molecule = 
"""
1  O u0 p2 c0 {2,S} {5,S}
2  O u0 p2 c0 {1,S} {11,S}
3  C u0 p0 c0 {4,S} {6,S} {7,S} {8,S}
4  C u0 p0 c0 {3,S} {5,D} {9,S}
5  C u0 p0 c0 {1,S} {4,D} {10,S}
6  H u0 p0 c0 {3,S}
7  H u0 p0 c0 {3,S}
8  H u0 p0 c0 {3,S}
9  H u0 p0 c0 {4,S}
10 H u0 p0 c0 {5,S}
11 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[5.52832,0.0158004,3.22372e-05,-5.49643e-08,2.36887e-11,-10224.7,3.89014], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[7.45894,0.023919,-1.15515e-05,2.71613e-09,-2.52196e-13,-11250.3,-8.91198], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-83.6017,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (245.277,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
CC=COO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 118,
    label = "CH3C(O)CH2OOH",
    molecule = 
"""
1  O u0 p2 c0 {2,S} {4,S}
2  O u0 p2 c0 {1,S} {12,S}
3  O u0 p2 c0 {6,D}
4  C u0 p0 c0 {1,S} {6,S} {7,S} {8,S}
5  C u0 p0 c0 {6,S} {9,S} {10,S} {11,S}
6  C u0 p0 c0 {3,D} {4,S} {5,S}
7  H u0 p0 c0 {4,S}
8  H u0 p0 c0 {4,S}
9  H u0 p0 c0 {5,S}
10 H u0 p0 c0 {5,S}
11 H u0 p0 c0 {5,S}
12 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.65757,0.0405805,-1.31749e-05,-1.71604e-08,1.16184e-11,-37446.9,11.0268], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[10.8496,0.0241774,-1.21977e-05,2.97725e-09,-2.85431e-13,-39416.8,-26.4764], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-310.775,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (266.063,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
CC(=O)COO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 119,
    label = "CH3CH(OOH)CH2",
    molecule = 
"""
multiplicity 2
1  O u0 p2 c0 {2,S} {3,S}
2  O u0 p2 c0 {1,S} {12,S}
3  C u0 p0 c0 {1,S} {4,S} {5,S} {6,S}
4  C u0 p0 c0 {3,S} {7,S} {8,S} {9,S}
5  C u1 p0 c0 {3,S} {10,S} {11,S}
6  H u0 p0 c0 {3,S}
7  H u0 p0 c0 {4,S}
8  H u0 p0 c0 {4,S}
9  H u0 p0 c0 {4,S}
10 H u0 p0 c0 {5,S}
11 H u0 p0 c0 {5,S}
12 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[6.00885,0.0209612,2.42718e-05,-4.87788e-08,2.18404e-11,-1153.68,2.59149], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[8.75196,0.0249703,-1.19501e-05,2.78847e-09,-2.57298e-13,-2299.7,-13.9202], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-7.73547,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (266.063,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
[CH2]C(C)OO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 120,
    label = "CH3CH2OO",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {2,S} {3,S}
2 O u1 p2 c0 {1,S}
3 C u0 p0 c0 {1,S} {4,S} {5,S} {6,S}
4 C u0 p0 c0 {3,S} {7,S} {8,S} {9,S}
5 H u0 p0 c0 {3,S}
6 H u0 p0 c0 {3,S}
7 H u0 p0 c0 {4,S}
8 H u0 p0 c0 {4,S}
9 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.36443,0.00684962,4.35889e-05,-6.29252e-08,2.59911e-11,-4559.82,9.01979], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.84378,0.0211084,-1.02874e-05,2.42993e-09,-2.25958e-13,-5305.2,3.15707], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-37.241,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (199.547,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -72.57 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -72.57 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =   -65.59 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    -6.48 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =   -46.99 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =     9.46 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
DHf(0K) =    -1.47 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
CCO[O]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 121,
    label = "CH2CH2OOH",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {2,S} {3,S}
2 O u0 p2 c0 {1,S} {9,S}
3 C u0 p0 c0 {1,S} {4,S} {5,S} {6,S}
4 C u1 p0 c0 {3,S} {7,S} {8,S}
5 H u0 p0 c0 {3,S}
6 H u0 p0 c0 {3,S}
7 H u0 p0 c0 {4,S}
8 H u0 p0 c0 {4,S}
9 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[5.3498,0.00982408,3.23904e-05,-5.1763e-08,2.2195e-11,3897.35,5.38585], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[7.00977,0.0175413,-8.28834e-06,1.90706e-09,-1.73478e-13,2994.53,-5.7566], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (33.6821,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (195.39,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
[CH2]COO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 122,
    label = "CH3C(OH)CH",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {3,S} {9,S}
2 C u0 p0 c0 {3,S} {5,S} {6,S} {7,S}
3 C u0 p0 c0 {1,S} {2,S} {4,D}
4 C u1 p0 c0 {3,D} {8,S}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {2,S}
8 H u0 p0 c0 {4,S}
9 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[-0.443945,0.044085,-3.78756e-05,1.3919e-08,-1.15916e-12,9012.96,27.1642], Tmin=(298,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[8.86157,0.0151495,-6.90222e-06,1.55669e-09,-1.40213e-13,6737.53,-19.8012], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (298,'K'),
        Tmax = (3000,'K'),
        E0 = (71.5878,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (199.547,'J/mol/K'),
    ),
    shortDesc = """DHf(298 K)= 20.93 kcal/mole from from SJK correcting 20.70 from Zador-Miller 35th Symp""",
    longDesc = 
"""
DHf(298 K)= 20.93 kcal/mole from from SJK correcting 20.70 from Zador-Miller 35th Symp.
[CH]=C(C)O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 123,
    label = "CH3CCCH3",
    molecule = 
"""
1  C u0 p0 c0 {3,S} {5,S} {6,S} {7,S}
2  C u0 p0 c0 {4,S} {8,S} {9,S} {10,S}
3  C u0 p0 c0 {1,S} {4,T}
4  C u0 p0 c0 {2,S} {3,T}
5  H u0 p0 c0 {1,S}
6  H u0 p0 c0 {1,S}
7  H u0 p0 c0 {1,S}
8  H u0 p0 c0 {2,S}
9  H u0 p0 c0 {2,S}
10 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[5.34771,0.00327609,5.13617e-05,-6.59339e-08,2.56443e-11,15476.8,0.87453], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[2.9101,0.027297,-1.34009e-05,3.18819e-09,-2.98537e-13,15399.5,9.5183], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (129.673,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (224.491,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    37.99 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    37.99 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
CC#CC
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 124,
    label = "CH3CCHOH",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {3,S} {9,S}
2 C u0 p0 c0 {4,S} {5,S} {6,S} {7,S}
3 C u0 p0 c0 {1,S} {4,D} {8,S}
4 C u1 p0 c0 {2,S} {3,D}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {2,S}
8 H u0 p0 c0 {3,S}
9 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.86617,0.0228326,-5.6492e-06,-5.57075e-09,3.03105e-12,9125.05,15.4021], Tmin=(298,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.76959,0.0203577,-9.64484e-06,2.23171e-09,-2.04245e-13,8487.43,4.93461], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (298,'K'),
        Tmax = (3000,'K'),
        E0 = (75.6166,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (199.547,'J/mol/K'),
    ),
    shortDesc = """DHf(298 K)= 21.73 from SJK correcting 23.13 kcal/mole from Zador-Miller 35th Symp""",
    longDesc = 
"""
DHf(298 K)= 21.73 from SJK correcting 23.13 kcal/mole from Zador-Miller 35th Symp.
C[C]=CO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 125,
    label = "CH3CH(OO)CH3",
    molecule = 
"""
multiplicity 2
1  O u0 p2 c0 {2,S} {3,S}
2  O u1 p2 c0 {1,S}
3  C u0 p0 c0 {1,S} {4,S} {5,S} {6,S}
4  C u0 p0 c0 {3,S} {7,S} {8,S} {9,S}
5  C u0 p0 c0 {3,S} {10,S} {11,S} {12,S}
6  H u0 p0 c0 {3,S}
7  H u0 p0 c0 {4,S}
8  H u0 p0 c0 {4,S}
9  H u0 p0 c0 {4,S}
10 H u0 p0 c0 {5,S}
11 H u0 p0 c0 {5,S}
12 H u0 p0 c0 {5,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.51784,0.0224719,2.2393e-05,-4.52367e-08,1.99535e-11,-9692.11,7.67237], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[6.1568,0.029183,-1.43393e-05,3.42035e-09,-3.21401e-13,-10551.8,-3.14444], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-79.6758,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (270.22,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
CC(C)O[O]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 126,
    label = "CH3C(O)CH2O",
    molecule = 
"""
multiplicity 2
1  O u1 p2 c0 {4,S}
2  O u0 p2 c0 {5,D}
3  C u0 p0 c0 {5,S} {6,S} {7,S} {8,S}
4  C u0 p0 c0 {1,S} {5,S} {9,S} {10,S}
5  C u0 p0 c0 {2,D} {3,S} {4,S}
6  H u0 p0 c0 {3,S}
7  H u0 p0 c0 {3,S}
8  H u0 p0 c0 {3,S}
9  H u0 p0 c0 {4,S}
10 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.81577,0.00961326,5.36847e-05,-8.08827e-08,3.38693e-11,-17963.2,7.42202], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[7.70761,0.0221028,-1.11778e-05,2.72888e-09,-2.61142e-13,-19555.8,-11.9503], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-148.063,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (224.491,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
CC(=O)C[O]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 127,
    label = "c-CH2OCH(CH3)",
    molecule = 
"""
1  O u0 p2 c0 {2,S} {3,S}
2  C u0 p0 c0 {1,S} {3,S} {4,S} {5,S}
3  C u0 p0 c0 {1,S} {2,S} {6,S} {7,S}
4  C u0 p0 c0 {2,S} {8,S} {9,S} {10,S}
5  H u0 p0 c0 {2,S}
6  H u0 p0 c0 {3,S}
7  H u0 p0 c0 {3,S}
8  H u0 p0 c0 {4,S}
9  H u0 p0 c0 {4,S}
10 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.39215,0.00669319,5.93226e-05,-8.38784e-08,3.44566e-11,-12974.9,11.244], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[3.92507,0.0260629,-1.27351e-05,3.01395e-09,-2.80667e-13,-13949.1,3.942], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-108.044,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (228.648,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -19.74 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -19.74 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =   -18.04 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
CC1CO1
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 128,
    label = "CH3C(OH)CH2",
    molecule = 
"""
1  O u0 p2 c0 {3,S} {10,S}
2  C u0 p0 c0 {3,S} {5,S} {6,S} {7,S}
3  C u0 p0 c0 {1,S} {2,S} {4,D}
4  C u0 p0 c0 {3,D} {8,S} {9,S}
5  H u0 p0 c0 {2,S}
6  H u0 p0 c0 {2,S}
7  H u0 p0 c0 {2,S}
8  H u0 p0 c0 {4,S}
9  H u0 p0 c0 {4,S}
10 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[0.44878,0.0407428,-2.58484e-05,-4.44954e-10,5.22388e-12,-22091.2,21.5082], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[6.9993,0.0208285,-9.73241e-06,2.22958e-09,-2.02848e-13,-23639.9,-11.4197], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-185.976,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (224.491,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -36.47 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -36.47 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C=C(C)O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 129,
    label = "CH3CH(O)CH3",
    molecule = 
"""
multiplicity 2
1  O u1 p2 c0 {2,S}
2  C u0 p0 c0 {1,S} {3,S} {4,S} {5,S}
3  C u0 p0 c0 {2,S} {6,S} {7,S} {8,S}
4  C u0 p0 c0 {2,S} {9,S} {10,S} {11,S}
5  H u0 p0 c0 {2,S}
6  H u0 p0 c0 {3,S}
7  H u0 p0 c0 {3,S}
8  H u0 p0 c0 {3,S}
9  H u0 p0 c0 {4,S}
10 H u0 p0 c0 {4,S}
11 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.35057,0.0202678,2.35357e-05,-4.50885e-08,1.97531e-11,-7563.48,10.7228], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.54157,0.0280025,-1.36583e-05,3.2349e-09,-3.01995e-13,-8293.65,2.26394], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-62.8243,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (249.434,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    -6.22 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    -6.22 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
CC(C)[O]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 130,
    label = "CH3CH(OO)CH2OOH",
    molecule = 
"""
multiplicity 2
1  O u0 p2 c0 {3,S} {6,S}
2  O u0 p2 c0 {4,S} {5,S}
3  O u0 p2 c0 {1,S} {14,S}
4  O u1 p2 c0 {2,S}
5  C u0 p0 c0 {2,S} {6,S} {7,S} {8,S}
6  C u0 p0 c0 {1,S} {5,S} {9,S} {10,S}
7  C u0 p0 c0 {5,S} {11,S} {12,S} {13,S}
8  H u0 p0 c0 {5,S}
9  H u0 p0 c0 {6,S}
10 H u0 p0 c0 {6,S}
11 H u0 p0 c0 {7,S}
12 H u0 p0 c0 {7,S}
13 H u0 p0 c0 {7,S}
14 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.25896,0.0636006,-6.68928e-05,3.52135e-08,-6.39532e-12,-19287.4,8.44251], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[13.3332,0.0266252,-1.29444e-05,3.0555e-09,-2.84616e-13,-21039.4,-35.0474], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-158.779,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (311.793,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
CC(COO)O[O]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 131,
    label = "CH3CH(OOH)CH2OO",
    molecule = 
"""
multiplicity 2
1  O u0 p2 c0 {3,S} {5,S}
2  O u0 p2 c0 {4,S} {6,S}
3  O u0 p2 c0 {1,S} {14,S}
4  O u1 p2 c0 {2,S}
5  C u0 p0 c0 {1,S} {6,S} {7,S} {8,S}
6  C u0 p0 c0 {2,S} {5,S} {9,S} {10,S}
7  C u0 p0 c0 {5,S} {11,S} {12,S} {13,S}
8  H u0 p0 c0 {5,S}
9  H u0 p0 c0 {6,S}
10 H u0 p0 c0 {6,S}
11 H u0 p0 c0 {7,S}
12 H u0 p0 c0 {7,S}
13 H u0 p0 c0 {7,S}
14 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.92179,0.0658269,-6.96029e-05,3.95054e-08,-9.24655e-12,-19221.8,9.64782], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[14.2622,0.0266365,-1.34847e-05,3.31045e-09,-3.19747e-13,-21409.7,-40.8167], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-158.769,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (311.793,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
CC(CO[O])OO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 132,
    label = "c-CHCHCHCH",
    molecule = 
"""
1 C u0 p0 c0 {2,D} {4,S} {5,S}
2 C u0 p0 c0 {1,D} {3,S} {6,S}
3 C u0 p0 c0 {2,S} {4,D} {7,S}
4 C u0 p0 c0 {1,S} {3,D} {8,S}
5 H u0 p0 c0 {1,S}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {3,S}
8 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[0.503499,0.0225363,1.73042e-05,-4.54265e-08,2.18646e-11,50240.2,20.461], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[5.19574,0.0190538,-9.57416e-06,2.32923e-09,-2.22508e-13,48727.2,-5.42703], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (416.032,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (182.918,'J/mol/K'),
    ),
    shortDesc = """vib model: harm""",
    longDesc = 
"""
vib model: harm
tors model: 1dhr
sym model: HCO_model
energy level: 1.00 x RRccsd(t)-f12/cc-pvtz-f12//RUb2plypd3/cc-pvtz
tors level: RUb2plypd3/cc-pvtz//RUb2plypd3/cc-pvtz
reference scheme: cbh2
Hf(0 K) = 104.34, Hf(298 K) = 102.27 kcal/mol.
C1=CC=C1
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 133,
    label = "CH3CH2CHOH",
    molecule = 
"""
multiplicity 2
1  O u0 p2 c0 {4,S} {11,S}
2  C u0 p0 c0 {3,S} {4,S} {5,S} {6,S}
3  C u0 p0 c0 {2,S} {7,S} {8,S} {9,S}
4  C u1 p0 c0 {1,S} {2,S} {10,S}
5  H u0 p0 c0 {2,S}
6  H u0 p0 c0 {2,S}
7  H u0 p0 c0 {3,S}
8  H u0 p0 c0 {3,S}
9  H u0 p0 c0 {3,S}
10 H u0 p0 c0 {4,S}
11 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[5.19613,0.00968758,4.67507e-05,-6.85477e-08,2.84042e-11,-11418.5,5.64994], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[5.57436,0.0254233,-1.20266e-05,2.77261e-09,-2.52771e-13,-12170.9,0.0809801], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-93.8148,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (245.277,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -13.73 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -13.73 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
CC[CH]O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 134,
    label = "c-(CHCHC)CH2",
    molecule = 
"""
1 C u0 p0 c0 {2,S} {3,S} {4,D}
2 C u0 p0 c0 {1,S} {3,D} {5,S}
3 C u0 p0 c0 {1,S} {2,D} {6,S}
4 C u0 p0 c0 {1,D} {7,S} {8,S}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {3,S}
7 H u0 p0 c0 {4,S}
8 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[0.67762,0.0263504,2.37875e-06,-2.7192e-08,1.45524e-11,45323.3,20.1451], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[5.31366,0.0187688,-9.36494e-06,2.26501e-09,-2.15334e-13,43982,-4.55312], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (373.893,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (182.918,'J/mol/K'),
    ),
    shortDesc = """vib model: harm""",
    longDesc = 
"""
vib model: harm
tors model: 1dhr
sym model: HCO_model
energy level: 1.00 x RRccsd(t)-f12/cc-pvtz-f12//RUb2plypd3/cc-pvtz
tors level: RUb2plypd3/cc-pvtz//RUb2plypd3/cc-pvtz
reference scheme: cbh2
Hf(0 K) = 94.64, Hf(298 K) = 92.74 kcal/mol.
C=C1C=C1
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 135,
    label = "c-CH2CHCHCH",
    molecule = 
"""
multiplicity 2
1 C u0 p0 c0 {2,S} {3,S} {5,S} {6,S}
2 C u1 p0 c0 {1,S} {4,S} {7,S}
3 C u0 p0 c0 {1,S} {4,D} {8,S}
4 C u0 p0 c0 {2,S} {3,D} {9,S}
5 H u0 p0 c0 {1,S}
6 H u0 p0 c0 {1,S}
7 H u0 p0 c0 {2,S}
8 H u0 p0 c0 {3,S}
9 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[1.31513,0.014567,4.7366e-05,-7.96625e-08,3.51078e-11,38350.6,18.9266], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[5.52572,0.021217,-1.02106e-05,2.37949e-09,-2.18245e-13,36561.9,-6.53672], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (317.562,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (207.862,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    78.84 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    78.84 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    81.81 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH]1C=CC1
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 136,
    label = "CH3CH(OOH)CHO",
    molecule = 
"""
1  O u0 p2 c0 {2,S} {4,S}
2  O u0 p2 c0 {1,S} {12,S}
3  O u0 p2 c0 {6,D}
4  C u0 p0 c0 {1,S} {5,S} {6,S} {7,S}
5  C u0 p0 c0 {4,S} {8,S} {9,S} {10,S}
6  C u0 p0 c0 {3,D} {4,S} {11,S}
7  H u0 p0 c0 {4,S}
8  H u0 p0 c0 {5,S}
9  H u0 p0 c0 {5,S}
10 H u0 p0 c0 {5,S}
11 H u0 p0 c0 {6,S}
12 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.75711,0.0359122,-7.50937e-06,-1.88297e-08,1.11321e-11,-35140.4,6.43936], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[10.5163,0.0247608,-1.26301e-05,3.11706e-09,-3.01864e-13,-36816.9,-24.0892], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-291.109,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (266.063,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
CC(C=O)OO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 137,
    label = "CHCCH(S)",
    molecule = 
"""
1 C u0 p0 c0 {2,S} {3,T}
2 C u0 p1 c0 {1,S} {4,S}
3 C u0 p0 c0 {1,T} {5,S}
4 H u0 p0 c0 {2,S}
5 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.25947,0.0176201,-1.91172e-05,1.16064e-08,-2.8574e-12,69913.1,6.88306], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[5.46191,0.00814971,-3.94776e-06,9.35301e-10,-8.7736e-14,69503.2,-3.58052], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (581.081,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (103.931,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   141.68 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   141.68 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH]C#C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 138,
    label = "CH3CH(O)CHO",
    molecule = 
"""
multiplicity 2
1  O u1 p2 c0 {3,S}
2  O u0 p2 c0 {5,D}
3  C u0 p0 c0 {1,S} {4,S} {5,S} {6,S}
4  C u0 p0 c0 {3,S} {7,S} {8,S} {9,S}
5  C u0 p0 c0 {2,D} {3,S} {10,S}
6  H u0 p0 c0 {3,S}
7  H u0 p0 c0 {4,S}
8  H u0 p0 c0 {4,S}
9  H u0 p0 c0 {4,S}
10 H u0 p0 c0 {5,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[5.01388,0.0154384,3.05341e-05,-5.29017e-08,2.28529e-11,-16024.6,5.97222], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[7.19519,0.0226459,-1.14177e-05,2.77963e-09,-2.65411e-13,-17122.4,-8.10819], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-132.365,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (224.491,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
CC([O])C=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 139,
    label = "H2CCCCCH",
    molecule = 
"""
multiplicity 2
1 C u1 p0 c0 {2,S} {6,S} {7,S}
2 C u0 p0 c0 {1,S} {3,T}
3 C u0 p0 c0 {2,T} {4,S}
4 C u0 p0 c0 {3,S} {5,T}
5 C u0 p0 c0 {4,T} {8,S}
6 H u0 p0 c0 {1,S}
7 H u0 p0 c0 {1,S}
8 H u0 p0 c0 {5,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.39635,0.0367482,-3.63815e-05,1.78893e-08,-3.24747e-12,67437.7,12.84], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[10.0243,0.0106554,-3.87093e-06,6.34624e-10,-3.85502e-14,65691.2,-25.0652], Tmin=(1000,'K'), Tmax=(5000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (5000,'K'),
        E0 = (560.241,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (174.604,'J/mol/K'),
    ),
    shortDesc = """0""",
    longDesc = 
"""
0.
C#CC#C[CH2]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 140,
    label = "HCCCHCCH",
    molecule = 
"""
multiplicity 2
1 C u0 p0 c0 {2,D} {3,S} {6,S}
2 C u0 p0 c0 {1,D} {4,D}
3 C u0 p0 c0 {1,S} {5,T}
4 C u1 p0 c0 {2,D} {7,S}
5 C u0 p0 c0 {3,T} {8,S}
6 H u0 p0 c0 {1,S}
7 H u0 p0 c0 {4,S}
8 H u0 p0 c0 {5,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[1.04424,0.0445747,-5.09808e-05,2.9339e-08,-6.52469e-12,67852.5,19.0348], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[10.3136,0.0102786,-3.70866e-06,6.05687e-10,-3.67215e-14,65859.5,-26.3801], Tmin=(1000,'K'), Tmax=(5000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (5000,'K'),
        E0 = (562.58,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (178.761,'J/mol/K'),
    ),
    shortDesc = """0""",
    longDesc = 
"""
0.
[CH]=C=CC#C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 141,
    label = "CH3C(O)CH2",
    molecule = 
"""
multiplicity 2
1 O u1 p2 c0 {3,S}
2 C u0 p0 c0 {3,S} {5,S} {6,S} {7,S}
3 C u0 p0 c0 {1,S} {2,S} {4,D}
4 C u0 p0 c0 {3,D} {8,S} {9,S}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {2,S}
8 H u0 p0 c0 {4,S}
9 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.74216,0.018686,1.64516e-05,-3.55588e-08,1.59312e-11,-5599.49,15.1032], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.44428,0.0228646,-1.16209e-05,2.83459e-09,-2.7049e-13,-6391.43,4.45566], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-47.1762,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (203.705,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    15.46 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    15.46 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    -4.53 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
C=C(C)[O]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 142,
    label = "C5H2",
    molecule = 
"""
multiplicity 3
1 C u1 p0 c0 {2,D} {3,S}
2 C u0 p0 c0 {1,D} {4,D}
3 C u0 p0 c0 {1,S} {5,T}
4 C u1 p0 c0 {2,D} {6,S}
5 C u0 p0 c0 {3,T} {7,S}
6 H u0 p0 c0 {4,S}
7 H u0 p0 c0 {5,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.51838,0.0442925,-6.26017e-05,4.38506e-08,-1.18313e-11,87024.4,9.94431], Tmin=(200,'K'), Tmax=(900,'K')),
            NASAPolynomial(coeffs=[10.9122,0.00770904,-2.83351e-06,4.6991e-10,-2.88423e-14,85484.3,-29.8294], Tmin=(900,'K'), Tmax=(5000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (5000,'K'),
        E0 = (723.285,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (153.818,'J/mol/K'),
    ),
    shortDesc = """0""",
    longDesc = 
"""
0
------------------------------------------------------------------------------
old thermo for soot
------------------------------------------------------------------------------.
[CH]=C=[C]C#C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 143,
    label = "CH3CH2CH2O",
    molecule = 
"""
multiplicity 2
1  O u1 p2 c0 {4,S}
2  C u0 p0 c0 {3,S} {4,S} {5,S} {6,S}
3  C u0 p0 c0 {2,S} {7,S} {8,S} {9,S}
4  C u0 p0 c0 {1,S} {2,S} {10,S} {11,S}
5  H u0 p0 c0 {2,S}
6  H u0 p0 c0 {2,S}
7  H u0 p0 c0 {3,S}
8  H u0 p0 c0 {3,S}
9  H u0 p0 c0 {3,S}
10 H u0 p0 c0 {4,S}
11 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.96796,0.0155013,3.53535e-05,-5.68485e-08,2.39332e-11,-5882.11,9.7732], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.40307,0.0285077,-1.40376e-05,3.34867e-09,-3.14302e-13,-6556.48,4.45291], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-48.4459,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (249.434,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
DHf(0K) =    -2.80 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
CCC[O]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 144,
    label = "CH3CCCH2",
    molecule = 
"""
multiplicity 2
1 C u0 p0 c0 {3,S} {5,S} {6,S} {7,S}
2 C u1 p0 c0 {4,S} {8,S} {9,S}
3 C u0 p0 c0 {1,S} {4,T}
4 C u0 p0 c0 {2,S} {3,T}
5 H u0 p0 c0 {1,S}
6 H u0 p0 c0 {1,S}
7 H u0 p0 c0 {1,S}
8 H u0 p0 c0 {2,S}
9 H u0 p0 c0 {2,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.59653,0.0118732,2.45632e-05,-3.94084e-08,1.64726e-11,35381.3,5.20349], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.51962,0.0220279,-1.07659e-05,2.55422e-09,-2.38792e-13,35008.8,3.43488], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (294.866,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (199.547,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    76.42 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    76.42 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH2]C#CC
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 145,
    label = "CH3CH(OH)CH2",
    molecule = 
"""
multiplicity 2
1  O u0 p2 c0 {2,S} {11,S}
2  C u0 p0 c0 {1,S} {3,S} {4,S} {5,S}
3  C u0 p0 c0 {2,S} {6,S} {7,S} {8,S}
4  C u1 p0 c0 {2,S} {9,S} {10,S}
5  H u0 p0 c0 {2,S}
6  H u0 p0 c0 {3,S}
7  H u0 p0 c0 {3,S}
8  H u0 p0 c0 {3,S}
9  H u0 p0 c0 {4,S}
10 H u0 p0 c0 {4,S}
11 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.35705,0.0225955,1.1253e-05,-3.1305e-08,1.46737e-11,-9748.27,7.45505], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[6.37566,0.0241151,-1.12545e-05,2.57111e-09,-2.33078e-13,-10511.9,-4.32024], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-80.1635,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (245.277,'J/mol/K'),
    ),
    shortDesc = """RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013""",
    longDesc = 
"""
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013.
[CH2]C(C)O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 146,
    label = "CH2CCH2OH",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {2,S} {9,S}
2 C u0 p0 c0 {1,S} {4,S} {5,S} {6,S}
3 C u0 p0 c0 {4,D} {7,S} {8,S}
4 C u1 p0 c0 {2,S} {3,D}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {3,S}
8 H u0 p0 c0 {3,S}
9 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[4.78425,0.0176678,-8.48285e-07,-6.62232e-09,2.65581e-12,11394.5,5.69491], Tmin=(298,'K'), Tmax=(1100,'K')),
            NASAPolynomial(coeffs=[5.92026,0.0183117,-8.23725e-06,1.80192e-09,-1.55629e-13,10855.7,-1.20702], Tmin=(1100,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (298,'K'),
        Tmax = (3000,'K'),
        E0 = (95.8021,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (199.547,'J/mol/K'),
    ),
    shortDesc = """DHf(298 K)= 27.0 from SJK correcting 26.59 kcal/mole from Zador-Miller 35th Symp""",
    longDesc = 
"""
DHf(298 K)= 27.0 from SJK correcting 26.59 kcal/mole from Zador-Miller 35th Symp.
C=[C]CO
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 147,
    label = "CH3CH2CO",
    molecule = 
"""
multiplicity 2
1 O u0 p2 c0 {4,D}
2 C u0 p0 c0 {3,S} {4,S} {5,S} {6,S}
3 C u0 p0 c0 {2,S} {7,S} {8,S} {9,S}
4 C u1 p0 c0 {1,D} {2,S}
5 H u0 p0 c0 {2,S}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {3,S}
8 H u0 p0 c0 {3,S}
9 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[7.38275,-0.0103671,7.55905e-05,-8.90925e-08,3.40656e-11,-5747.18,-3.98573], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[3.96218,0.0220244,-1.0685e-05,2.50963e-09,-2.31959e-13,-5804.87,8.4294], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-45.9108,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (199.547,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    -4.22 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    -4.22 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
CC[C]=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 148,
    label = "CHCCH2CHCCH2",
    molecule = 
"""
1  C u0 p0 c0 {2,S} {5,S} {7,S} {8,S}
2  C u0 p0 c0 {1,S} {4,D} {9,S}
3  C u0 p0 c0 {4,D} {10,S} {11,S}
4  C u0 p0 c0 {2,D} {3,D}
5  C u0 p0 c0 {1,S} {6,T}
6  C u0 p0 c0 {5,T} {12,S}
7  H u0 p0 c0 {1,S}
8  H u0 p0 c0 {1,S}
9  H u0 p0 c0 {2,S}
10 H u0 p0 c0 {3,S}
11 H u0 p0 c0 {3,S}
12 H u0 p0 c0 {6,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[-2.08636,0.0722399,-8.82651e-05,6.19327e-08,-1.81797e-11,50592,34.3224], Tmin=(298,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[10.0195,0.0243436,-1.079e-05,2.2481e-09,-1.79622e-13,47930.4,-24.7482], Tmin=(1000,'K'), Tmax=(4000,'K')),
        ],
        Tmin = (298,'K'),
        Tmax = (4000,'K'),
        E0 = (416.53,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (274.378,'J/mol/K'),
    ),
    shortDesc = """""",
    longDesc = 
"""
_low T polynomial Tmin changed from 300.0 to 298.0 K when importing to RMG.
C#CCC=C=C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 149,
    label = "OCCHCCH",
    molecule = 
"""
1 O u0 p2 c0 {4,D}
2 C u0 p0 c0 {3,S} {4,D} {6,S}
3 C u0 p0 c0 {2,S} {5,T}
4 C u0 p0 c0 {1,D} {2,D}
5 C u0 p0 c0 {3,T} {7,S}
6 H u0 p0 c0 {2,S}
7 H u0 p0 c0 {5,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.28805,0.0222147,-7.46884e-06,-7.40673e-09,4.66045e-12,23372.4,10.8602], Tmin=(298,'K'), Tmax=(995,'K')),
            NASAPolynomial(coeffs=[9.23435,0.00891372,-3.40114e-06,5.76527e-10,-3.57878e-14,21664.1,-20.4352], Tmin=(995,'K'), Tmax=(5000,'K')),
        ],
        Tmin = (298,'K'),
        Tmax = (5000,'K'),
        E0 = (194.464,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (153.818,'J/mol/K'),
    ),
    shortDesc = """""",
    longDesc = 
"""
_low T polynomial Tmin changed from 300.0 to 298.0 K when importing to RMG.
C#CC=C=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 150,
    label = "CHOH(T)",
    molecule = 
"""
multiplicity 3
1 O u0 p2 c0 {2,S} {4,S}
2 C u2 p0 c0 {1,S} {3,S}
3 H u0 p0 c0 {2,S}
4 H u0 p0 c0 {1,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.92675,0.00151368,1.36109e-05,-1.98672e-08,8.38245e-12,24634,6.11502], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.38001,0.00481607,-2.00037e-06,4.02819e-10,-3.19579e-14,24348.7,2.83423], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (204.754,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (78.9875,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    52.26 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    52.26 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH]O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 151,
    label = "CH3C(O)O",
    molecule = 
"""
multiplicity 2
1 O u1 p2 c0 {4,S}
2 O u0 p2 c0 {4,D}
3 C u0 p0 c0 {4,S} {5,S} {6,S} {7,S}
4 C u0 p0 c0 {1,S} {2,D} {3,S}
5 H u0 p0 c0 {3,S}
6 H u0 p0 c0 {3,S}
7 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[3.05665,0.0104819,2.31168e-05,-3.9165e-08,1.68177e-11,-24695.6,12.8719], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[4.68472,0.0159069,-8.06835e-06,1.97405e-09,-1.89258e-13,-25524.5,2.33188], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (-206.033,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (153.818,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =   -39.35 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =   -39.35 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =   -34.78 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =    -4.71 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
DHf(0K) =   -53.89 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013
RQCISD(T)/CBS//B3LYP/6-311++G(d,p) + BAC by CFG. 06Sep2013
CH3C(O)O                H  3 C  2 O  2      G   200.0   3000.0   1000.0        1
4.68472461E+00 1.59068757E-02-8.06834965E-06 1.97405133E-09-1.89257509E-13    2
-2.49253844E+04 2.33188330E+00 3.05665049E+00 1.04818884E-02 2.31168271E-05    3
-3.91650101E-08 1.68176886E-11-2.40964994E+04 1.28719038E+01                   4
DHf(0K) =   -43.67 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
CC([O])=O
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 152,
    label = "C5H4",
    molecule = 
"""
1 C u0 p0 c0 {2,D} {3,S} {6,S}
2 C u0 p0 c0 {1,D} {4,S} {7,S}
3 C u0 p0 c0 {1,S} {5,D} {8,S}
4 C u0 p0 c0 {2,S} {5,D} {9,S}
5 C u0 p0 c0 {3,D} {4,D}
6 H u0 p0 c0 {1,S}
7 H u0 p0 c0 {2,S}
8 H u0 p0 c0 {3,S}
9 H u0 p0 c0 {4,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[0.983385,0.0214294,3.33901e-05,-6.69414e-08,3.05633e-11,64905.2,20.6828], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[10.1068,0.0134575,-4.88624e-06,7.94654e-10,-4.78217e-14,61714.7,-30.1553], Tmin=(1000,'K'), Tmax=(6000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (6000,'K'),
        E0 = (536.385,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (207.862,'J/mol/K'),
    ),
    shortDesc = """CYCLICBurcat00""",
    longDesc = 
"""
CYCLICBurcat00.
C1=CC=CC=1
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 153,
    label = "CHCHO",
    molecule = 
"""
multiplicity 3
1 O u1 p2 c0 {2,S}
2 C u0 p0 c0 {1,S} {3,D} {4,S}
3 C u1 p0 c0 {2,D} {5,S}
4 H u0 p0 c0 {2,S}
5 H u0 p0 c0 {3,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.06864,0.0187233,-1.21319e-05,-3.33727e-10,2.32882e-12,29739.4,14.7866], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[5.96288,0.00799899,-4.30606e-06,1.11076e-09,-1.11415e-13,28725.6,-5.17392], Tmin=(1000,'K'), Tmax=(3000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (3000,'K'),
        E0 = (245.848,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (108.088,'J/mol/K'),
    ),
    shortDesc = """DHf(0K) =    62.43 [kcal/mol], taken from SJK v0.9.""",
    longDesc = 
"""
DHf(0K) =    62.43 [kcal/mol], taken from SJK v0.9.
Q(T) from B3LYP/6-311++G(d,p) by CFG on  06Sep2013.
[CH]=C[O]
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 154,
    label = "C6H2",
    molecule = 
"""
1 C u0 p0 c0 {2,T} {3,S}
2 C u0 p0 c0 {1,T} {4,S}
3 C u0 p0 c0 {1,S} {5,T}
4 C u0 p0 c0 {2,S} {6,T}
5 C u0 p0 c0 {3,T} {7,S}
6 C u0 p0 c0 {4,T} {8,S}
7 H u0 p0 c0 {5,S}
8 H u0 p0 c0 {6,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[1.42817,0.0517607,-6.81135e-05,4.4581e-08,-1.12704e-11,80424.7,14.4684], Tmin=(200,'K'), Tmax=(1000,'K')),
            NASAPolynomial(coeffs=[11.7239,0.0096386,-3.52139e-06,5.80367e-10,-3.54228e-14,78412.5,-34.9675], Tmin=(1000,'K'), Tmax=(5000,'K')),
        ],
        Tmin = (200,'K'),
        Tmax = (5000,'K'),
        E0 = (668.121,'kJ/mol'),
        Cp0 = (29.1007,'J/mol/K'),
        CpInf = (178.761,'J/mol/K'),
    ),
    shortDesc = """0""",
    longDesc = 
"""
0.
C#CC#CC#C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

entry(
    index = 155,
    label = "CH2CHCHCHCCH",
    molecule = 
"""
1  C u0 p0 c0 {2,S} {3,D} {7,S}
2  C u0 p0 c0 {1,S} {4,D} {8,S}
3  C u0 p0 c0 {1,D} {5,S} {9,S}
4  C u0 p0 c0 {2,D} {10,S} {11,S}
5  C u0 p0 c0 {3,S} {6,T}
6  C u0 p0 c0 {5,T} {12,S}
7  H u0 p0 c0 {1,S}
8  H u0 p0 c0 {2,S}
9  H u0 p0 c0 {3,S}
10 H u0 p0 c0 {4,S}
11 H u0 p0 c0 {4,S}
12 H u0 p0 c0 {6,S}
""",
    thermo = NASA(
        polynomials = [
            NASAPolynomial(coeffs=[2.33664,0.0311158,2.78308e-05,-6.02961e-08,2.51974e-11,38894.8,15.8564], Tmin=(298,'K'), Tmax=(995,'K')),
            NASAPolynomial(coeffs=[16.5605,0.0130875,-4.01092e-06,5.79345e-10,-3.19978e-14,34126,-62.4342], Tmin=(995,'K'), Tmax=(5000,'K')),
        ],
        Tmin = (298,'K'),
        Tmax = (5000,'K'),
        E0 = (322.656,'kJ/mol'),
        Cp0 = (33.2579,'J/mol/K'),
        CpInf = (274.378,'J/mol/K'),
    ),
    shortDesc = """""",
    longDesc = 
"""
_low T polynomial Tmin changed from 300.0 to 298.0 K when importing to RMG.
Duplicate of species C4H5C2H (i.e. same molecular structure according to RMG)
C#CC=CC=C
_imported from drafts/12-CombFlame2025_ThinK_1.0/CombFlame2025_ThinK_1.0/ThInK_1_0_Therm.txt.
""",
)

