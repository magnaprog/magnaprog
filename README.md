<a href="https://magnapercept.com/"><picture><source media="(prefers-reduced-motion: no-preference)" srcset="observatory.webp"><img src="observatory.png" alt="Kevin Lee’s portfolio. A radio telescope and an ocean buoy beneath the aurora at sunset."></picture></a>

# Hi, I’m Kevin Lee

I’m an aerospace engineer and AI researcher. I build tools to [audit trading strategies](https://magnapercept.com/research/quantcortex) and [check the work of AI agents](https://magnapercept.com/research/ares). At [FDL Heliolab](https://fdl.ai/heliolab25), I test how agents solve physics problems. I’ve also worked on ocean measurements at NASA JPL and solar imaging at Lockheed Martin.

[<img src="profile/website.svg" width="96" height="40" alt="Website">](https://magnapercept.com/) [<img src="profile/contact.svg" width="96" height="40" alt="Contact">](https://magnapercept.com/#contact) [<img src="profile/linkedin.svg" width="96" height="40" alt="LinkedIn">](https://www.linkedin.com/in/percept-lee/) [<img src="profile/resume.svg" width="96" height="40" alt="Résumé">](https://magnapercept.com/resume) [<img src="profile/scholar.svg" width="96" height="40" alt="Google Scholar">](https://scholar.google.com/citations?user=uLh6KB8AAAAJ&hl=en) [<img src="profile/orcid.svg" width="96" height="40" alt="ORCID">](https://orcid.org/0009-0004-0388-9260)

## <img src="profile/neurips-2026.svg" alt="" width="80" height="25" align="middle"> NeurIPS workshops,&nbsp;2026

**QuantCortex** · [Trust-AI-Eval](https://neurips.cc/virtual/2026/loc/sydney/workshop/137525)<br>
Jimmy Chan and I tested ten country ETFs. Gradient boosting had a higher Sharpe ratio than cross-sectional momentum before fees. Charging 13 cents per $100 traded reversed their ranks.<br>
[Paper](https://arxiv.org/abs/2611.39297) · [Poster](https://github.com/magnaprog/quantcortex/blob/main/docs/quantcortex-poster.pdf) · [Program](https://neurips.cc/virtual/2026/loc/sydney/178268) · [Code](https://github.com/magnaprog/quantcortex) · [Compare trading costs](https://magnapercept.com/research/quantcortex)

**Ocean pressure and variational autoencoders** · [PriGM](https://neurips.cc/virtual/2026/loc/paris/workshop/137635) · [Schedule](https://sites.google.com/view/prigmneurips2026/home)<br>
I showed how copying part of a pressure reading can reduce reconstruction error without changing the distribution the model generates.<br>
[Paper](https://arxiv.org/abs/2610.37456) · [Poster](https://github.com/magnaprog/vae-skip-reparam/blob/main/presentation/Poster.pdf) · [Program](https://neurips.cc/virtual/2026/search?query=Input+Skip) · [Code](https://github.com/magnaprog/vae-skip-reparam) · [Adjust the copy fraction](https://magnapercept.com/research/dart)

**Filling gaps in solar wind data** · [PriGM](https://neurips.cc/virtual/2026/loc/paris/workshop/137635)<br>
I compared four diffusion models. The one that calculated magnetic field variance from five other variables had the best mean energy score on those five and the worst on all six.<br>
[Paper](https://arxiv.org/abs/2611.38528) · [Poster](https://github.com/magnaprog/diffusion-constraints/blob/main/presentation/Poster.pdf) · [Program](https://neurips.cc/virtual/2026/search?query=Algebraic+Completion) · [Code](https://github.com/magnaprog/diffusion-constraints) · [Reveal the missing hour](https://magnapercept.com/research/solar)

## <img src="profile/neurips-2025.svg" alt="" width="80" height="25" align="middle"> NeurIPS workshops,&nbsp;2025

**Reasoning With a Star** · [Machine Learning and the Physical Sciences](https://neurips.cc/virtual/2025/loc/san-diego/workshop/109577)<br>
We built 158 heliophysics problems for AI agents and checked their answers for numerical accuracy, units, and equivalent equations.<br>
[Paper](https://arxiv.org/abs/2511.20694) · [Poster](https://neurips.cc/media/PosterPDFs/NeurIPS%202025/123037.png) · [Program](https://neurips.cc/virtual/2025/loc/san-diego/123037) · [Dataset](https://huggingface.co/datasets/SpaceML/ReasoningWithAStar) · [Try three problems](https://magnapercept.com/research/reasoning)

**Checking a solar physics agent’s sources** · [AI for Science](https://neurips.cc/virtual/2025/loc/san-diego/workshop/109578)<br>
A tool returned observations for the wrong day. We used a second agent to compare each reply with the original request.<br>
[Paper](https://doi.org/10.56272/8etcg10b) · [Poster](https://neurips.cc/media/PosterPDFs/NeurIPS%202025/125788.png) · [Program](https://neurips.cc/virtual/2025/loc/san-diego/125788) · [Check the report dates](https://magnapercept.com/research/orchestration)

## <img src="profile/noaa.svg" alt="" width="80" height="25" align="middle"> [NOAA AI Workshop, 2026](https://www.noaa.gov/ai/events/8th-ncai-workshop-2026)

**Ocean hazard alerts**<br>
I removed one reading from each of two seafloor pressure records after earthquakes off Chile. Only one score fell below the review threshold.<br>
[March 19, session 3](https://www.noaa.gov/ai/events/8th-ncai-workshop-2026#:~:text=Agentic%20AI%20for%20Near-Real-Time%20Ocean%20Hazard%20Assessment) · [Inspect the pressure dips](https://magnapercept.com/research/hazard)

**Oceanography toolbox**<br>
At JPL, I built a MATLAB tool to compare seafloor pressure readings with ocean models and satellite estimates.<br>
[August 26, session 4](https://noaaai2026.sched.com/event/d4a4bda075032d585ed32c4dd2a70825) · [Recording](https://youtu.be/hBf8fQwnenw) · [Original interface](https://magnapercept.com/profile#jpl) · [Test the spike filter](https://magnapercept.com/research/toolbox)

## <img src="profile/eddy.svg" alt="" width="80" height="25" align="middle"> [NASA Eddy Symposium, 2026](https://cpaess.ucar.edu/meetings/nasa-5th-eddy-cross-disciplinary-symposium)

**PISCES**<br>
During the Gannon storm, the length of the average magnetic field vector fell from 17.90 to 5.29 nT in two minutes. The autoencoder Alison March and I trained missed most of that drop.<br>
[Preprint](https://arxiv.org/abs/2609.28022) · [Abstract](https://cpaess.ucar.edu/abstract-5th-eddy/physics-informed-convolutional-autoencoder-solar-wind-anomaly-detection-and-space) · [Poster](https://cpaess.ucar.edu/sites/default/files/poster-5th-eddy/march-alison-poster.pdf) · [Agenda](https://cpaess.ucar.edu/meetings/nasa-5th-eddy-cross-disciplinary-symposium-agenda) · [Alison March’s slides](https://cpaess.ucar.edu/sites/default/files/punch-6-presentation/march-alison.pdf) · [Code](https://github.com/magnaprog/PISCES) · [Replay the Gannon storm](https://magnapercept.com/research/pisces)

## <img src="profile/titan.svg" alt="" width="80" height="25" align="middle"> Research software and preprints

**CETUS**<br>
Of 484 Titan radar tiles my classifier labeled as craters, seven matched the geological map. I also [tested how pretraining affected the results](https://github.com/magnaprog/CETUS/tree/main/experiments/encoder-comparisons).<br>
[October 2026 preprint](https://arxiv.org/abs/2610.07576) · [Code](https://github.com/magnaprog/CETUS) · [Radar data](https://github.com/magnaprog/CETUS/releases/tag/v0.2.0) · [Explore the radar atlas](https://magnapercept.com/research/titan)

**ARES**<br>
I built ARES to check the work of coding agents. I traced all 80 iteration counts in a CETUS table back to the solver logs.<br>
[Trace a count](https://magnapercept.com/research/ares) · [Numerical checks](https://github.com/magnaprog/CETUS/blob/ae2ea523b774dacca70a87d66cf437d76fae6852/training/encoder-comparisons/docs/FITTING_SENSITIVITY.md#numerical-checks)

**Gaps in NOAA buoy records**<br>
I studied how repeated encoding and decoding could remove pressure spikes. A flat stretch in my first figure turned out to be a gap in the observations.<br>
[2024 preprint](https://arxiv.org/abs/2412.16375) · [NOAA observations](https://www.ndbc.noaa.gov/view_text_file.php?filename=23461t2022.txt.gz&dir=data/historical/dart/) · [Inspect the gaps](https://magnapercept.com/research/early-dart)

[Browse papers and talks by topic](https://magnapercept.com/papers)

<details>
<summary><img src="profile/engineering.svg" alt="" width="80" height="25" align="middle"> <strong>Space systems, hardware, and open source</strong></summary>

- **UCLA CubeSat imaging.** I wrote [Python code](https://github.com/magnaprog/CubeSat-Data-Procressing-and-Downlink/blob/b87bab6eac786e2c1ff60170adf172247887f6ed/compress_image.py) to reconstruct images from fewer components. [See how much detail survives](https://magnapercept.com/profile#rapid) on a solar image.
- **Solar imaging and flight software.** At Lockheed Martin, I optimized image processing for [NASA’s IRIS and MUSE missions](https://magnapercept.com/resume#lockheed) and helped plan integration tests for MUSE.
- **Cryogenics.** I co-founded [Harmonized Cryogenics Technology](https://magnapercept.com/resume#cryogenics) and simulated heat transfer and fluid flow in enclosures for quantum computers.
- **Radio JOVE.** My Ohio State team [raised two wire dipoles](https://magnapercept.com/profile#jove) on four masts to listen for the Sun and Jupiter.
- **Orbital mechanics and exploration.** At [Ohio State](https://magnapercept.com/resume#ohio), I modeled transfers from Earth to Mars, studied how satellites choose sites to revisit, and led a team proposing a drill to recover water from lunar and Martian ice.
- **State estimation.** My [lunar landing simulation](https://github.com/magnaprog/Lunar-Landing-Kalman-Filter) uses a Kalman filter to estimate a spacecraft’s motion. My [UCLA 271A coursework](https://github.com/magnaprog/UCLA-271A-Probability-and-Stochastic-Processes-in-Dynamical-Systems) explores Gaussian distributions, recursive estimation, and filtering in five notebooks.
- **Buck-i-Sat.** I led electronics and data acquisition for [our student rocket payload](https://magnapercept.com/profile#payload), which carried two inertial measurement units.
- **GRACE Follow-On and instrumentation.** At [NASA JPL](https://magnapercept.com/resume#jpl), I used Kalman filtering to estimate missing satellite values. I also designed circuit boards and wrote firmware for a portable chemical analyzer.
- **PyWavelets.** I [documented and tested](https://github.com/PyWavelets/pywt/pull/842) how doubling the sampling period halves the reported frequencies without changing the wavelet coefficients.
- **[Ask Either](https://github.com/magnaprog/ask-either)** lets you switch between Claude and GPT in one conversation. I built **[PromptDic](https://github.com/magnaprog/PromptDic)**, a SwiftUI editor for organizing prompts on your device.

</details>

[Email me](mailto:kevinlee69720@g.ucla.edu) about research collaborations, engineering roles, or funding for scientific software.
