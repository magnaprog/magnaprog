<a href="https://magnapercept.com/"><picture><source media="(prefers-reduced-motion: no-preference)" srcset="observatory.webp"><img src="observatory.png" alt="Kevin Lee’s portfolio. A radio telescope and an ocean buoy beneath the aurora at sunset."></picture></a>

# Hi, I’m Kevin Lee

I’m an aerospace engineer and AI researcher. I study how models fill gaps in solar wind and ocean pressure records. I also build tools to [test trading strategies](https://magnapercept.com/research/quantcortex) and [check the work of AI agents](https://magnapercept.com/research/ares).

At [FDL Heliolab](https://fdl.ai/heliolab25), I test how AI agents solve physics problems. I’ve worked on signal processing for ocean measurements at NASA JPL and solar images at Lockheed Martin.

[<img src="profile/website.svg" width="17" height="17" align="middle" alt="">&nbsp;Website](https://magnapercept.com/) &nbsp; [<img src="profile/contact.svg" width="17" height="17" align="middle" alt="">&nbsp;Contact](https://magnapercept.com/#contact)<br>
[<img src="profile/linkedin.svg" width="17" height="17" align="middle" alt="">&nbsp;LinkedIn](https://www.linkedin.com/in/percept-lee/) &nbsp; [<img src="profile/resume.svg" width="17" height="17" align="middle" alt="">&nbsp;Résumé](https://magnapercept.com/resume)<br>
[<img src="profile/scholar.svg" width="17" height="17" align="middle" alt="">&nbsp;Google&nbsp;Scholar](https://scholar.google.com/citations?user=uLh6KB8AAAAJ&hl=en) &nbsp; [<img src="profile/orcid.svg" width="17" height="17" align="middle" alt="">&nbsp;ORCID](https://orcid.org/0009-0004-0388-9260)

## <img src="profile/neurips-2026.svg" alt="" width="80" height="25" align="middle"> NeurIPS&nbsp;2026

### [Second Workshop on Principles of Generative Modeling (PriGM)](https://neurips.cc/virtual/2026/loc/paris/workshop/137635)

**An Input Skip Can Reparameterize a VAE Without Improving the Generator**<br>
Copying part of a pressure reading can lower a variational autoencoder’s reconstruction error without changing the distribution it generates. For the 09:30 UTC reading at NOAA station 44402 on October 23, 2016, copying 80% cut the absolute error from 7.04 cm to 1.41 cm.<br>
[Paper](https://arxiv.org/abs/2610.37456) · [Poster](https://github.com/magnaprog/vae-skip-reparam/blob/main/presentation/Poster.pdf) · [Code](https://github.com/magnaprog/vae-skip-reparam) · [Adjust the copy fraction](https://magnapercept.com/research/dart)

**Residual Penalties Versus Algebraic Completion In Conditional Diffusion**<br>
I compared four diffusion models on missing hours of solar wind data. One model calculated the variance of the magnetic field vector from five other quantities. It had the best mean energy score on those five and the worst on all six.<br>
[Paper](https://arxiv.org/abs/2611.38528) · [Poster](https://github.com/magnaprog/diffusion-constraints/blob/main/presentation/Poster.pdf) · [Code](https://github.com/magnaprog/diffusion-constraints) · [Reveal the missing hour](https://magnapercept.com/research/solar)

### Trust-AI-Eval Workshop

**QuantCortex: Auditing Financial ML Backtests with Evaluation Contracts and Executable Checks**<br>
Jimmy Chan and I replayed the same trades across ten country ETFs. With no fee, gradient boosting had a higher Sharpe ratio than cross-sectional momentum. At 13 cents per $100 traded, cross-sectional momentum came out ahead.<br>
[Paper](https://arxiv.org/abs/2611.39297) · [Poster](https://github.com/magnaprog/quantcortex/blob/main/docs/quantcortex-poster.pdf) · [Program](https://neurips.cc/virtual/2026/loc/sydney/178268) · [Code](https://github.com/magnaprog/quantcortex) · [Compare trading costs](https://magnapercept.com/research/quantcortex)

## <img src="profile/neurips-2025.svg" alt="" width="80" height="25" align="middle"> NeurIPS&nbsp;2025

### Machine Learning and the Physical Sciences Workshop (ML4PS)

**Reasoning With a Star: A Heliophysics Dataset and Benchmark for Agentic Scientific Reasoning**<br>
Russell Spiewak, James Walsh, and I built a benchmark of 158 heliophysics problems. We checked numerical answers for both value and units and tested whether different equations were equivalent.<br>
[Paper](https://arxiv.org/abs/2511.20694) · [Poster](https://neurips.cc/media/PosterPDFs/NeurIPS%202025/123037.png) · [Program](https://neurips.cc/virtual/2025/loc/san-diego/123037) · [Dataset](https://huggingface.co/datasets/SpaceML/ReasoningWithAStar) · [Try three problems](https://magnapercept.com/research/reasoning)

### AI for Science: The Reach and Limits of AI for Scientific Discovery Workshop

**An Agentic Orchestration System for Heliophysics Tasks**<br>
A tool gave our solar physics agent data for the wrong day. We used a second agent to check tool replies against the request. I recreated the date mix-up with NOAA sunspot reports.<br>
[Workshop paper](https://doi.org/10.56272/8etcg10b) · [Poster](https://neurips.cc/media/PosterPDFs/NeurIPS%202025/125788.png) · [Program](https://neurips.cc/virtual/2025/loc/san-diego/125788) · [Check the report dates](https://magnapercept.com/research/orchestration)

## <img src="profile/noaa.svg" alt="" width="80" height="25" align="middle"> NOAA AI Workshop talks, 2026

**Agentic AI for Near-Real-Time Ocean Hazard Assessment**<br>
I removed one reading from each of two seafloor pressure records after earthquakes off Chile. Both anomaly scores fell, but only one dropped below my threshold for review.<br>
[March 19 program, session 3](https://www.noaa.gov/ai/events/8th-ncai-workshop-2026) · [Inspect the pressure dips](https://magnapercept.com/research/hazard)

**An Intelligent Toolbox for Multi-Scale Oceanography Analysis**<br>
At JPL, I built a MATLAB tool to compare seafloor pressure readings with ocean models and satellite estimates. In my simulation, four large spikes cancel in the mean. The smallest spike shifts it and slips past the filter.<br>
[August 26 program, session 4](https://noaaai2026.sched.com/event/d4a4bda075032d585ed32c4dd2a70825) · [Session recording](https://youtu.be/hBf8fQwnenw) · [Original interface](https://magnapercept.com/profile#jpl) · [Test the spike filter](https://magnapercept.com/research/toolbox)

## <img src="profile/eddy.svg" alt="" width="80" height="25" align="middle"> NASA’s Fifth Eddy Cross-Disciplinary Symposium 2026

**PISCES: Physics-Informed Solar-wind Convolutional autoEncoder for Space-weather Anomaly Detection and Early Warning**<br>
Alison J. March and I trained an autoencoder to reconstruct the hour of solar wind data it receives. In the Gannon storm replay, the length of the average magnetic field vector fell from 17.90 to 5.29 nT in two minutes. Our reconstruction missed most of the drop.<br>
[Preprint](https://arxiv.org/abs/2609.28022) · [Symposium abstract](https://cpaess.ucar.edu/abstract-5th-eddy/physics-informed-convolutional-autoencoder-solar-wind-anomaly-detection-and-space) · [Poster](https://cpaess.ucar.edu/sites/default/files/poster-5th-eddy/march-alison-poster.pdf) · [Talk slides](https://cpaess.ucar.edu/sites/default/files/punch-6-presentation/march-alison.pdf) · [Code](https://github.com/magnaprog/PISCES) · [Replay the Gannon storm](https://magnapercept.com/research/pisces)

## <img src="profile/titan.svg" alt="" width="80" height="25" align="middle"> Preprints and research software

**CETUS: How Far Do Representations Trained on Earth Transfer to Cassini SAR of Titan?**<br>
I compared terrain predictions from Cassini radar images with a geological map of Titan. My classifier with CROMA features labeled 484 tiles as craters. Only seven matched the map. In [follow-up experiments](https://github.com/magnaprog/CETUS/tree/main/experiments/encoder-comparisons), I compared pretrained encoders with the same architectures initialized at random.<br>
[October 2026 preprint](https://arxiv.org/abs/2610.07576) · [Code](https://github.com/magnaprog/CETUS) · [Radar data](https://github.com/magnaprog/CETUS/releases/tag/v0.2.0) · [Explore the radar atlas](https://magnapercept.com/research/titan)

**ARES**<br>
I built ARES to check the work of coding agents. All 80 iteration counts in my CETUS table matched the original solver logs. Change any count to see which fit it came from.<br>
[Trace a count](https://magnapercept.com/research/ares) · [Numerical checks](https://github.com/magnaprog/CETUS/blob/ae2ea523b774dacca70a87d66cf437d76fae6852/training/encoder-comparisons/docs/FITTING_SENSITIVITY.md#numerical-checks)

**Iterative Encoding-Decoding VAEs Anomaly Detection in NOAA's DART Time Series: A Machine Learning Approach for Enhancing Data Integrity for NASA's GRACE-FO Verification and Validation**<br>
I studied how repeated encoding and decoding could remove spikes from ocean pressure records. A nearly flat line in Figure 1 spans a gap in the observations. Station 23461 reported routine measurements on just 196 days in 2022.<br>
[2024 preprint](https://arxiv.org/abs/2412.16375) · [NOAA observations](https://www.ndbc.noaa.gov/view_text_file.php?filename=23461t2022.txt.gz&dir=data/historical/dart/) · [Inspect the gaps](https://magnapercept.com/research/early-dart)

[<img src="profile/papers.svg" width="17" height="17" align="middle" alt="">&nbsp;Papers&nbsp;and&nbsp;talks by topic](https://magnapercept.com/papers)

## <img src="profile/engineering.svg" alt="" width="80" height="25" align="middle"> Engineering and open source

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

## Get in touch

If you’re hiring an engineer, looking for a research collaborator, or funding scientific software, [email me](mailto:kevinlee69720@g.ucla.edu). I’m happy to discuss my role in projects where the code is private.
