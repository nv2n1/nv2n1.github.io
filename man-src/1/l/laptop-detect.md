---

title: "laptop-detect(1)"
name: "laptop-detect"
section: "1"
letter: "l"
url: "/docs/linux/man/1-laptop-detect/"
description: "laptop-detect – attempt to detect a laptop"
---

<p>laptop-detect – attempt to detect a laptop</p> <h2>SYNOPSIS</h2>
<pre><code>laptop-detect [-h|--help|-v|--verbose|-V|--version|-D|--debug]</code></pre><h2>DESCRIPTION</h2>
<p>Laptop-detect attempts to determine whether it is being run on a laptop or a desktop and appraises its caller of this.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Output help information and exit.</dd> 
<dt><b>-v</b> <b>--verbose</b></dt> 
<dd>be verbose (messages go to STDOUT)</dd> 
<dt><b>-V</b> <b>--version</b></dt> 
<dd>Output version information and exit.</dd> 
<dt><b>-D</b> <b>--debug</b></dt> 
<dd>Debug mode.</dd>
</dl> <h2>EXIT STATUS</h2>
<pre><b>0</b>	most likely running on a laptop
<b>1</b>	most likely NOT running on a laptop
<b>2</b>	usage error (arguments supplied)</pre> <h2>FILES</h2>
<p><i>/proc/acpi/battery</i> <br/> <i>/proc/pmu/info</i> <br/> <i>/dev/mem</i> <br/> <i>/sys/devices/virtual/dmi/id/chassis_type</i> <br/> <i>/sys/class/power_supply/*/type</i> <br/> <i>/proc/apm</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-dmidecode/">dmidecode</a>(8)</p>
