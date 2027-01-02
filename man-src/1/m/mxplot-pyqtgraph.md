---
title: "mxplot-pyqtgraph(1)"
name: "mxplot-pyqtgraph"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mxplot-pyqtgraph/"
description: "mxplot – Plotting the results of a mcxtrace simulation"
---

<p><b>mxplot</b> - Plotting the results of a mcxtrace simulation</p> <h2>SYNOPSIS</h2>
<pre><code>mxplot [-h] [-t] [–invcanvas] [simulation ...]</code></pre><h2>DESCRIPTION</h2>
<p>The front-end <b>mxplot</b> is a program that produces plots of all the monitors in a simulation, and it is thus useful to get a quick overview of the simulation results. In the simplest case, the front-end is run simply by typing mxplot. This will plot any simulation data stored in the current directory, which is where simulations store their results by default. If the –dir or –file options have been used (see section 5.2), the name of the file or directory should be passed to <i>mxplot</i>, e.g. mxplot dir or mxplot file. It is also possible to plot one single text (not binary) data file from a given monitor, passing its name to mxplot. The -h option will list valid options.</p>
<p>The default plotting backend is mxplot-pyqtgraph, but there exists a number of additional plotters such as mxplot-matplotlib, mxplot-html (in a browser), mxplot-matlab (using Matlab or Octave).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>simulation</b></dt> 
<dd>file or directory to plot</dd>
</dl>
<p>options: <b>-h, –help</b> : show this help message and exit</p>
<dl> 
<dt><b>-t, –test</b></dt> 
<dd>mxcode data loader test run</dd> 
<dt><b>–invcanvas</b></dt> 
<dd>invert canvas background from black to white</dd>
</dl> <h2>FILES</h2>
<p>/usr/share/mcxtrace/resources /usr/share/mcxtrace/tools/Python/mccodelib/mccode_config.json ~/.mcxtrace/mccode_config.json http://www.mcxtrace.org</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Run and plot the <i>Test_SX</i> example (Single crystal diffraction)</dt> 

</dl>
<ul> <li>mxrun Test_SX.instr -d output_dir -n 1e7 TTH=13.4</li> <li>mxplot output_dir</li>
</ul> <h2>AUTHORS</h2>
<p>mcxtrace Team (mcxtrace.org)</p> <h2>SEE ALSO</h2>
<p>mcxtrace(1), mxdoc(1), mxplot(1), mxrun(1), mxgui(1), mxdisplay(1)</p> <h2>AUTHORS</h2>
<p>MCXTRACE xray Ray Tracing Team.</p>
