---
title: "co2brinepvt(1)"
name: "co2brinepvt"
section: "1"
letter: "c"
url: "/docs/linux/man/1-co2brinepvt/"
description: "co2brinepvt – compute and print pvt properties for co2 with brine"
---

<p>co2brinepvt – compute and print pvt properties for co2 with brine</p> <h2>SYNOPSIS</h2>
<pre><code>co2brinepvt [OPTIONS] PROPERTY PHASE PRESSURE TEMPERATURE [SALINITY] [RS] [RV] [SALTMODEL] [THERMAL_MIXING_MODEL_GAS] [THERMAL_MIXING_MODEL_LIQUID] [THERMAL_MIXING_MODEL_SALT]</code></pre><h2>DESCRIPTION</h2>
<p>co2brinepvt computes PVT PROPERTY of a brine/co2 system. The computation is performed for a given PHASE (oil or brine), PRESSURE (in bar), TEMPERATURE (in Celsius), SALINITY (salt molality in mol/kg) and RS (amount of dissolved CO2 in Brine in SM3/SM3), RV (amount of vaporized water in Gas in SM3/SM3), salt model (SALTMODEL), model of thermal mixing of gas, liquid, amd salt (THERMAL_MIXING_MODEL_GAS ans THERMAL_MIXING_MODEL_LIQUID, respectively).</p>
<p>See CO2STORE in the OPM manual for more details.</p>
<p>PROPERTY, the property computed, may be one of</p> <pre>- density (the density)
- invB (the inverse phase formation volume factor
- viscosity
- rSat (saturated dissolution factor)
- internalEnergy (internal Energy)
- enthalpy
- diffusionCoefficient (the diffusion coefficient)</pre> <pre>SALTMODEL, the model to use for salt, may be one of</pre> <pre>- 0 = no salt activity
- 1 = Rumpf et al (1996) [default]
- 2 = Duan-Sun in Spycher &amp; Pruess (2009)
- 3 = Duan-Sun in Sycher &amp; Pruess (2005)</pre> <pre>THERMAL_MIXING_MODEL_GAS, the model of thermal mixing for gas, may be
one of</pre> <pre>- 0 = pure component [default]
- 1 = ideal mixing</pre> <pre>THERMAL_MIXING_MODEL_LIQUID, the model of thermal mixing for liquid, may be
one of</pre> <pre>- 0 = pure component
- 1 = ideal mixing
- 2 = heat of dissolution according to duan sun [default]</pre> <pre>THERMAL_MIXING_MODEL_SALT, the model of thermal mixing for salt, may be
one of</pre> <pre>- 0 = pure water
- 1 = model in MICHAELIDES [default]</pre> <h2>OPTIONS</h2>
<p><b>--h</b>/--help Print help and exit.</p>
