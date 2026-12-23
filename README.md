![Hi, I am Soumik](./assets/banner.jpg)

Undergraduate researcher at Jadavpur University working across computational fluid dynamics, physics-informed machine learning, propulsion multiphysics, and AI engineering tooling. I enjoy building and contributing to open source.

[Website](https://blacknight-cloud12.github.io) · [LinkedIn](https://www.linkedin.com/in/soumik-ghosh-434164377) · [Email](mailto:soumikghosh30.03.07@gmail.com)

---

### Top Projects

#### 1. [NeuroFoil](https://github.com/BLACKNIGHT-cloud12/NeuroFoil-Core) — *Sample Project*
Automated OpenFOAM (`simpleFoam`, $k$-$\omega$ SST) 2D airfoil C-grid campaign and surrogate platform predicting aerodynamic forces ($R^2 = 0.966$ for $C_L$) and surface pressure $C_p(x)$ on unseen airfoils with split-conformal uncertainty quantification, aero-structural wingbox sizing, and an Electron + Three.js desktop interface.

![NeuroFoil Holdout Surface Pressure](https://raw.githubusercontent.com/BLACKNIGHT-cloud12/NeuroFoil-Core/main/report/figures/fig_cp_holdout.png)

#### 2. [ROCKET-X](https://github.com/BLACKNIGHT-cloud12/ROCKET-X)
Multiphysics computational framework for liquid rocket propulsion spanning NASA CEA thermochemistry, Cantera kinetics, quasi-1D & 2D axisymmetric OpenFOAM CFD (`rhoCentralFoam` / `reactingFoam`), Bartz & 2D conjugate heat transfer, thermo-elastic stress, and surrogate-assisted SLSQP design optimization.

![ROCKET-X Rao Bell 1D vs 2D CFD](https://raw.githubusercontent.com/BLACKNIGHT-cloud12/ROCKET-X/main/reports/milestone-06/rao_bell_1d_vs_cfd.png)

---

### Simulation Projects

#### 1. [tbnnFoam](https://github.com/BLACKNIGHT-cloud12/tbnnFoam) — *Turbulence Flow Simulation*
Galilean-invariant Tensor Basis Neural Network (TBNN) turbulence closure coupled directly into OpenFOAM C++ via LibTorch, recovering the 8 corner secondary circulation vortices missed by linear RANS.

![tbnnFoam Secondary Vortices](https://raw.githubusercontent.com/BLACKNIGHT-cloud12/tbnnFoam/main/docs/figures/animation_1_secondary_vortices.gif)

#### 2. [TO-PINN-Aerodynamics](https://github.com/BLACKNIGHT-cloud12/TO-PINN-Aerodynamics) — *Topology Optimization via PINNs*
Unsupervised aerodynamic shape and topology optimization governed directly by Navier-Stokes Physics-Informed Neural Network (PINN) residuals and Brinkman penalization—sculpting a low-drag airfoil profile without pre-computed CFD datasets.

![TO-PINN Airfoil Sculpting](https://raw.githubusercontent.com/BLACKNIGHT-cloud12/TO-PINN-Aerodynamics/main/assets/airfoil_sculpting.gif)

---

### More Work

- [**ple-engineer-harness**](https://github.com/BLACKNIGHT-cloud12/ple-engineer-harness) — Autonomous engineering agent harness with streaming execution and independent QA/QC verification
- [**Compliance-Guardian**](https://github.com/BLACKNIGHT-cloud12/Compliance-Guardian) — Atlassian Forge compliance & blast-radius analyzer using Teamwork Graph (Cypher), Rovo skills, and an MCP server
- **3D & Web Agent Skills** — [`3d-physics-simulations`](https://github.com/BLACKNIGHT-cloud12/3d-physics-simulations) · [`3d-hero-interactions`](https://github.com/BLACKNIGHT-cloud12/3d-hero-interactions) · [`scroll-driven-3d-story`](https://github.com/BLACKNIGHT-cloud12/scroll-driven-3d-story) · [`ai-website-aesthetics`](https://github.com/BLACKNIGHT-cloud12/ai-website-aesthetics)

---

### What I Work With

- **Open Source:** Building and contributing to open-source scientific, CFD, and engineering software (`OpenFOAM`, `SU2`, `MethodicConfigurator`, `heptapod`, and open `SKILL.md` modules)
- **CFD & Multiphysics:** OpenFOAM (`simpleFoam`, `rhoCentralFoam`, `reactingFoam`), SU2, NASA CEA / RocketCEA, Cantera, ParaView, 2D conjugate heat transfer & thermo-elastic stress
- **Scientific ML & Optimization:** PyTorch, LibTorch (C++ in-solver inference), JAX, SciPy, PINNs, Tensor Basis Neural Networks, conformal uncertainty quantification, SLSQP MDAO
- **AI Agents & Tooling:** Autonomous engineering harnesses, streaming tool-use & QA/QC verification loops, MCP servers, `SKILL.md` agent workflows, Atlassian Forge & Rovo
- **Systems, Desktop & 3D Web:** C++, Python (`uv`, `pytest`), TypeScript / JavaScript, React, Electron, FastAPI, Streamlit, Three.js, Linux, Docker

---

### Contributions

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/contrib-3d-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/contrib-3d-light.svg" />
  <img alt="3D GitHub Contribution Calendar" src="./assets/contrib-3d-dark.svg" width="100%" />
</picture>
