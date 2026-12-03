<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Fardin Abdullah. Software for starlight, and for the web. Below the name, the measured absorption spectrum of the star 18 Scorpii from 4800 to 4900 angstroms, with the hydrogen beta line marked.">
</picture>

<sub>The header is real data: light from 18 Scorpii, a near-twin of the Sun. Each dark line is a wavelength absorbed by atoms in the star's atmosphere. I analysed this spectrum in the first project below, and [this script](assets/build_header.py) draws it.</sub>

I build data pipelines in Python for astronomy, and full-stack web apps with React and FastAPI.

## Projects

### [Reading a star's temperature from one line](https://github.com/fardinabdullah/AST402_MidTerm_Project)

I compared the hydrogen Hβ line of 18 Scorpii with 108 PHOENIX model atmospheres. My first fit said 7000 K, about 1200 K too hot. The main cause was a wavelength mismatch: the models were in vacuum wavelengths, the observation was in air, and the Earth's own motion had not been removed. The corrected fit gives 6000 K, against a published 5823 K, and tests cover both results.

`Python` `Astropy` `SciPy` `pandas` `Matplotlib`

### [Smart Workspace Manager](https://github.com/fardinabdullah/cse_309_project)

A web app for organising research papers. You can upload PDFs or import a paper's details by DOI, search across a workspace, and track your reading progress. Accounts use JWT login, and each workspace is private to its owner. I also wrote the requirements, system design and test plan.

`React` `FastAPI` `MongoDB` `Docker`

### [Galaxy classifier](https://github.com/fardinabdullah/galaxy-classifier) (in progress)

Sorting galaxies by shape, using the 17,736 images in Galaxy10 DECaLS. The scripts that download, check and split the data are done, along with the first contrast filters. Feature extraction is next, then model training.

`Python` `OpenCV` `NumPy`
