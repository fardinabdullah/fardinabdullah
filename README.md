<picture>
  <source media="(max-width: 600px)" srcset="assets/header-narrow.svg">
  <img src="assets/header.svg" width="100%" alt="Fardin Abdullah. Computer science and engineering, with astronomy and astrophysics. Understand the fundamentals. Build the systems. Advance the science. Engineer the future. Beside the text, the measured spectrum of the star 18 Scorpii is wrapped into a ring around a glowing star, with the hydrogen beta line marked.">
</picture>

<sub>The ring is real data: light from 18 Scorpii, a near-twin of the Sun, between 4800 and 4900 Å. Each dark line is a wavelength absorbed in the star's atmosphere. The look borrows from JARVIS. The numbers come from a telescope, and [this script](assets/build_art.py) draws them.</sub>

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

Sorting galaxies by shape, using the 17,736 images in Galaxy10 DECaLS. The scripts that download, check and split the data are written, along with three contrast filters. Feature extraction comes next, then training. There are no model results yet.

`Python` `OpenCV` `NumPy`

## Research in progress

The code for these is not public yet.

- **Cosmological data analysis.** A pipeline for Type Ia supernova data such as Union3: distance moduli, covariance matrices and parameter estimation. The goal is reusable software that can take other probes and models.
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
