---
title: "mcplot-pyqtgraph(1)"
name: "mcplot-pyqtgraph"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcplot-pyqtgraph/"
description: "mcplot – Plotting the results of a mcstas simulation"
---

<p><b>mcplot</b> - Plotting the results of a mcstas simulation</p> <h2>SYNOPSIS</h2>
<pre><code>mcplot [-h] [-t] [–invcanvas] [simulation ...]</code></pre><h2>DESCRIPTION</h2>
<p>The front-end <b>mcplot</b> is a program that produces plots of all the monitors in a simulation, and it is thus useful to get a quick overview of the simulation results. In the simplest case, the front-end is run simply by typing mcplot. This will plot any simulation data stored in the current directory, which is where simulations store their results by default. If the –dir or –file options have been used (see section 5.2), the name of the file or directory should be passed to <i>mcplot</i>, e.g. mcplot dir or mcplot file. It is also possible to plot one single text (not binary) data file from a given monitor, passing its name to mcplot. The -h option will list valid options.</p>
<p>The default plotting backend is mcplot-pyqtgraph, but there exists a number of additional plotters such as mcplot-matplotlib, mcplot-html (in a browser), mcplot-matlab (using Matlab or Octave).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>simulation</b></dt> 
<dd>file or directory to plot</dd>
</dl>
<p>options: <b>-h, –help</b> : show this help message and exit</p>
<dl> 
<dt><b>-t, –test</b></dt> 
<dd>mccode data loader test run</dd> 
<dt><b>–invcanvas</b></dt> 
<dd>invert canvas background from black to white</dd>
</dl> <h2>FILES</h2>
<p>/usr/share/mcstas/resources /usr/share/mcstas/tools/Python/mccodelib/mccode_config.json ~/.mcstas/mccode_config.json http://www.mcstas.org</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Run and plot the <i>Test_SX</i> example (Single crystal diffraction)</dt> 

</dl>
<ul> <li>mcrun Test_SX.instr -d output_dir -n 1e7 TTH=13.4</li> <li>mcplot output_dir</li>
</ul> <h2>AUTHORS</h2>
<p>mcstas Team (mcstas.org)</p> <h2>SEE ALSO</h2>
<p>mcstas(1), mcdoc(1), mcplot(1), mcrun(1), mcgui(1), mcdisplay(1)</p> <h2>AUTHORS</h2>
<p>MCSTAS neutron Ray Tracing Team.</p>
