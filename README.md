<picture>
  <source media="(max-width: 600px)" srcset="assets/header-narrow.svg">
  <img src="assets/header.svg" width="100%" alt="Fardin Abdullah. Computer science and engineering, with astronomy and astrophysics. Understand the fundamentals. Build the systems. Advance the science. Engineer the future. Beside the text, the view flies through the night sky into the star 18 Scorpii, and its measured spectrum unrolls into a ring around it.">
</picture>

<sub>This is real data. The sky is a star catalogue, and the ring is light from 18 Scorpii, a near-twin of the Sun. Each dark line is a wavelength absorbed in the star's atmosphere. The look borrows from JARVIS, and [this script](assets/build_art.py) draws it.</sub>

I'm a Computer Science and Engineering undergraduate at Independent University, Bangladesh, with a minor in Astronomy and Astrophysics. I work on scientific computing, machine learning for images, and full-stack software. I like knowing how a thing works underneath before I build on top of it.

## Selected projects

### [Reading a star's temperature from one line](https://github.com/fardinabdullah/AST402_MidTerm_Project)

<img src="assets/fit.svg" width="100%" alt="Animated plot of the hydrogen beta line. The model spectrum starts 1.54 angstroms away from the observed one, with a first fit of 7000 K. It slides into place, giving a corrected fit of 6000 K. The published value is 5823 K.">

I compared the Hβ line of 18 Scorpii with 108 PHOENIX model atmospheres, and the first fit came out about 1200 K too hot. The main cause was a wavelength mismatch: the models were in vacuum wavelengths, the observation was in air, and the Earth's motion had not been removed. The corrected fit is within one 250 K grid step of the published temperature. Tests reproduce both the wrong answer and the right one.

`Python` `NumPy` `SciPy` `Astropy` `pytest`

### [Smart Workspace Manager](https://github.com/fardinabdullah/cse_309_project)

A web app for organising research papers and documents in separate workspaces, with accounts, PDF upload, import by DOI and search. The repository includes the requirements, system design and test plan. Security fixes, saved reading progress and 23 backend tests are in an [open pull request](https://github.com/fardinabdullah/cse_309_project/pull/22), not yet merged.

`React` `FastAPI` `MongoDB`

### [Shotej](https://github.com/Raiyan220/Shotej) (prototype)

A team entry for Aethermind 2026, a national innovation challenge at BRAC University. The idea is to photograph a crate of produce, estimate how long it will stay fresh, and find the buyer who pays most before it spoils. The interface works in English and Bangla. Grading, freshness and prices are simulated for now, and the image model has not been built yet.

`TypeScript` `Next.js` `Tailwind CSS`

### [Galaxy classifier](https://github.com/fardinabdullah/galaxy-classifier) (early stage)

<img src="assets/galaxy.svg" width="100%" alt="Animation of a simulated spiral galaxy. Face-on, its arms are in plain view. As it tilts edge-on the arms disappear, leaving a thin disc with a central bulge.">

Sorting galaxies by shape, using the 17,736 images in Galaxy10 DECaLS. Part of the difficulty is the viewing angle: one galaxy can belong to different classes depending on how it is tilted towards us. The scripts that download, check and split the data are written, along with three contrast filters. Feature extraction comes next, then training. There are no model results yet.

`Python` `OpenCV` `NumPy`

## Research in progress

### Cosmological data analysis

<img src="assets/supernovae.svg" width="100%" alt="Animated plot of 22 binned supernova distances from Union3 against redshift. The points rise above the flat line for a matter-only universe and follow the curve for a universe with dark energy.">

A pipeline for Type Ia supernova data: distance moduli, covariance matrices and parameter estimation. The goal is reusable software that can take other probes and models. The pipeline is not public yet.

The figure uses the public [Union3](https://github.com/rubind/union3_release) distances. [A short script](assets/prepare_data.py) fits a flat universe to them with the full covariance matrix and gets a matter density of 0.356, the same as the [published value](https://arxiv.org/abs/2311.12098). The points' errors are linked, so neighbouring points can sit on the same side of the curve.

### Also under way, not public yet

- **Brain MRI classification.** Experiments with ResNet-50 and DenseNet-121 on glioma, meningioma, pituitary and no-tumour scans, using Grad-CAM to see what the networks look at.
- **AirSense.** Analysis and visualisation of PM2.5 air quality in Dhaka.

## Tools

- **In the public projects above:** Python, NumPy, SciPy, Astropy, pandas, OpenCV, JavaScript, TypeScript, React, FastAPI, MongoDB, Git
- **In coursework and unpublished work:** C/C++, SQL, CNNs, Grad-CAM, FITS image analysis

## Where I'm heading

| Working on now | Studying | Long-term aims |
|---|---|---|
| Scientific computing | Deep learning and neural networks | Intelligent systems that act in the physical world |
| Computer vision | Statistical inference and MCMC | Robotics and embedded systems |
| Full-stack development | Computer architecture and operating systems | Scientific machine learning for astrophysics |
| Astronomy data analysis | Algorithms and software architecture | Quantum computing |

The last column is ambition, not experience.
