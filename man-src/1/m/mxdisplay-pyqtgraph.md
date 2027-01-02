---
title: "mxdisplay-pyqtgraph(1)"
name: "mxdisplay-pyqtgraph"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mxdisplay-pyqtgraph/"
description: "mxdisplay – mcxtrace Graphical display of simulations"
---

<p><b>mxdisplay</b> - mcxtrace Graphical display of simulations</p> <h2>SYNOPSIS</h2>
<pre><code>mxdisplay [-h] [–default] [–dirname DIRNAME] [–inspect INSPECT] [–invcanvas] [-n N] INSTR [options ...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mxdisplay</b> front-end is a graphical debugging tool. It presents a schematic drawing of the instrument definition, showing the position of the components and the paths of the simulated xrays through the instrument. It is thus very useful for debugging a simulation, for example to spot components in the wrong position or to find out where xrays are getting lost. To use the <b>mxdisplay</b> front-end with a simulation, run it as follows: mxdisplay INSTR args... where INSTR is the name of either the instrument source INSTR.instr or the simulation program INSTR.out generated with mcxtrace, and args are the normal command line arguments for the simulation, as for <i>mxrun</i>. The -h option will list valid options.</p>
<p>The default plotting backend is mxdisplay-pyqtgraph, but there exists a number of additional plotters such as mxdisplay-matplotlib, mxdisplay-webgl-classic (using WebGL), mxdisplay-webgl (using WebGL and NodeJS), mxdisplay-matlab (using Matlab or Octave). This is the PyQtGraph plotting tool.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, –help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>–default</b></dt> 
<dd>automatically use instrument defaults for simulation run</dd> 
<dt><b>–dirname DIRNAME</b></dt> 
<dd>output directory name override</dd> 
<dt><b>–inspect INSPECT</b></dt> 
<dd>display only particle rays reaching this component</dd> 
<dt><b>–invcanvas</b></dt> 
<dd>invert canvas background from black to white</dd> 
<dt><b>-n N, –ncount N</b></dt> 
<dd>Number of particles to simulate</dd>
</dl> <h2>FILES</h2>
<p>/usr/share/mcxtrace/tools/Python /usr/share/mcxtrace/tools/Python/mccodelib/mccode_config.json ~/.mcxtrace/mccode_config.json http://www.mcxtrace.org</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Display the <i>Test_SX</i> example (Single crystal diffraction)</dt> 

</dl>
<dl> 
<dt>•</dt> 
<dd>mxdisplay Test_SX.instr -d output_dir -n 1e2 TTH=13.4</dd>
</dl> <h2>AUTHORS</h2>
<p>mcxtrace Team (mcxtrace.org)</p> <h2>SEE ALSO</h2>
<p>mcxtrace(1), mxdoc(1), mxplot(1), mxrun(1), mxgui(1), mxdisplay(1)</p> <h2>AUTHORS</h2>
<p>MCXTRACE xray Ray Tracing Team.</p>
