# Flexible-Hinge
Design and FE verification of an S355 steel flexible hinge (Digital Multiphysics Simulation for Machine Design). Parametric study on l2, symmetric vs. asymmetric geometry comparison, mesh refinement, 3D extrusion (5 mm), and stiffness/selectivity evaluation in MATLAB.

# Design and Verification of a Flexible Hinge

This project was developed for Assignment 1 of **Digital Multiphysics Simulation for Machine Design** (Master's Degree in Digital Automation Engineering) by **Antonio Iodice**. Its aim is to design and verify a flexible hinge made of S355 structural steel (`E = 210 GPa`, Poisson's ratio `nu = 0.30`) that achieves meaningful flexibility while preserving structural integrity.

To evaluate the hinge performance, the study focuses on minimizing in-plane stiffness `k_y = RF2 / U2` under an imposed vertical displacement `U2 = -0.5 mm` (alongside an out-of-plane displacement `U3 = -0.1 mm` in the 3D analysis), while keeping peak von Mises stress below the allowable limit `sigma_allow = 237 MPa` (derived from a 355 MPa yield strength with safety factor `N = 1.5`).

### Parametric Study and Geometry Comparison

The design begins from a baseline geometry with length `L = 60.0 mm`, height `W = 20.0 mm`, notch width parameter `w1 = 0.95 mm`, and spline heights `l1 = 6.5 mm` and `l3 = 6.5 mm`, sweeping the parameter `l2` from `3.5 mm` to `4.0 mm`. The parametric sweep shows that both peak von Mises stress and in-plane stiffness `k_y` increase as `l2` grows.

Comparing a symmetric configuration against an asymmetric one (`w2 = 0.20 mm`), only the symmetric layout stays within the `237 MPa` limit at the lowest tested values of `l2`:

* **`l2 = 3.5 mm`:** peak von Mises stress around `230.5 MPa` and in-plane stiffness `k_y = 1.62 N/mm`, offering the best balance of flexibility and safety.
* **`l2 = 3.6 mm`:** peak von Mises stress around `234.8 MPa` and stiffness `k_y = 1.72 N/mm`, also remaining below the allowable threshold.
* **Asymmetric geometry:** exceeds the stress limit across the tested range (starting from `349 MPa` and rising with `l2`), so the symmetric geometry is selected for further analysis.

### Mesh Refinement, 3D Extrusion, and Conclusions

In-plane mesh refinement was performed on the top symmetric candidates by reducing element size from `0.35 mm` to `0.20 mm` to better resolve steep stress gradients. The symmetric geometry was then extruded to a `5 mm` thickness to evaluate three-dimensional behavior and out-of-plane resistance.

Using reaction forces (`RF1`, `RF2`, `RF3`) from the 3D model, MATLAB post-processing computed the out-of-plane stiffness `k_z = RF3 / U3` and selectivity index `eta = k_y / k_z`, which increases steadily from roughly `0.78` to `0.97` as `l2` varies from `3.5 mm` to `4.0 mm`. Generative AI tools were used to assist with troubleshooting and debugging the scripting for 3D extrusion and kinematic `Coupling` / MPC setup.

Overall, `l2 = 3.5 mm` provides the most suitable trade-off between flexibility and allowable stress (`237 MPa`), while future work points toward non-linear elasto-plastic material modeling under large deformations.

<a name="versione-italiana"></a>
## Versione Italiana

# Progettazione e Verifica di una Cerniera Flessibile (Flexible Hinge)

Questo progetto nasce nell'ambito del primo assignment del corso di **Digital Multiphysics Simulation for Machine Design** (Laurea Magistrale in Digital Automation Engineering) ed è firmato da **Antonio Iodice**. L'obiettivo del lavoro è progettare e verificare una cerniera flessibile in acciaio strutturale S355 (`E = 210 GPa`, coefficiente di Poisson `nu = 0.30`) capace di garantire un buon livello di flessibilità nel piano senza compromettere l'integrità strutturale.

Per valutare la prestazione del componente, l'attenzione si concentra sulla riduzione della rigidezza nel piano `k_y = RF2 / U2` a fronte di uno spostamento verticale imposto `U2 = -0.5 mm` (a cui si aggiunge uno spostamento fuori piano `U3 = -0.1 mm` nell'analisi tridimensionale), rispettando il limite di tensione equivalente di von Mises `sigma_allow = 237 MPa`, ricavato dalla tensione di snervamento di 355 MPa con un fattore di sicurezza `N = 1.5`.

### Studio Parametrico e Confronto tra Geometrie

La progettazione parte da una geometria di riferimento con lunghezza `L = 60.0 mm`, altezza `W = 20.0 mm`, parametro di larghezza dell'intaglio `w1 = 0.95 mm` e altezze delle spline `l1 = 6.5 mm` e `l3 = 6.5 mm`, esplorando l'effetto della variazione del parametro `l2` tra `3.5 mm` e `4.0 mm`. Attraverso l'analisi parametrica emerge come sia la tensione massima di von Mises sia la rigidezza `k_y` crescano all'aumentare di `l2`.

Nel confronto tra una configurazione simmetrica e una configurazione asimmetrica (`w2 = 0.20 mm`), solo la geometria simmetrica riesce a restare entro la soglia ammissibile di `237 MPa` per i valori più bassi di `l2`:

* **`l2 = 3.5 mm`:** tensione massima di circa `230.5 MPa` e rigidezza nel piano `k_y = 1.62 N/mm`, risultando la soluzione più flessibile e sicura.
* **`l2 = 3.6 mm`:** tensione massima di circa `234.8 MPa` e rigidezza `k_y = 1.72 N/mm`, anch'essa entro il limite consentito.
* **Geometria asimmetrica:** supera ampiamente la soglia ammissibile (a partire da `349 MPa` e oltre al crescere di `l2`), motivo per cui viene scartata a favore del layout simmetrico.

### Raffinamento della Mesh, Modellazione 3D e Conclusioni

Sui candidati simmetrici più promettenti è stato condotto un affinamento della mesh nel piano, passando da una dimensione elemento di `0.35 mm` a `0.20 mm` per cogliere con maggiore accuratezza i gradienti di tensione nelle zone più sollecitate. Successivamente, la geometria simmetrica è stata estrusa a uno spessore di `5 mm` per analizzare il comportamento tridimensionale e il rigetto verso carichi trasversali fuori piano.

Dalle reazioni vincolari (`RF1`, `RF2`, `RF3`) ottenute sul modello 3D, l'elaborazione in MATLAB ha permesso di calcolare la rigidezza fuori piano `k_z = RF3 / U3` e il fattore di selettività `eta = k_y / k_z`, che cresce progressivamente da circa `0.78` a `0.97` al variare di `l2` da `3.5 mm` a `4.0 mm`. Durante la fase di script per l'estrusione 3D e la definizione del vincolo cinematico (`Coupling` / MPC), il supporto di strumenti di intelligenza artificiale generativa è stato utilizzato per velocizzare il debugging del codice.

In conclusione, il valore `l2 = 3.5 mm` rappresenta il compromesso più equilibrato tra flessibilità e sicurezza strutturale entro il limite di `237 MPa`, lasciando come naturale sviluppo futuro l'estensione a modelli costitutivi elasto-plastici non lineari in presenza di grandi deformazioni.

### Repository Structure

```text
├── docs/                # Assignment presentation (PPTX / PDF)
├── scripts/             # Modeling/automation scripts and MATLAB post-processing
└── README.md            # Complete project documentation
