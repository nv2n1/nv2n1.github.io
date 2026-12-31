---

title: "vig_optimize(1)"
name: "vig_optimize"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vig_optimize/"
description: "vig_optimize – Optimise photometric parameters"
---

<p>vig_optimize – Optimise photometric parameters</p> <h2>SYNOPSIS</h2>
<pre><code>vig_optimize [options] -o output.pto input.pto</code></pre><h2>DESCRIPTION</h2>
<p>Photometric calculation can be performed on the command-line with the vig_optimize tool. This functionally is configured via 'v' variable lines in the .pto project file in a similar way to the autooptimiser tool:</p>
<p>The camera response curve is simplified using the EMoR sensor model which reduces the variation to five numbers, these are the Ra, Rb, Rc, Rd &amp; Re image (i) parameters (the default values of 0.0 are equivalent to an 'average' generic sensor).</p>
<p>The vignetting model is represented by a polynomial with four parameters: Va (this is always 1.0 and doesn't need to be optimised) and Vb, Vc &amp; Vd (which default to 0.0 - equivalent to no vignetting). The vignetting centre can also be different from the geometrical centre, this is specified by Vx &amp; Vy (both default to 0.0).</p>
<p>Exposure (EV) is represented by a single value Ev (defaults 0.0, equivalent to no-change).</p>
<p>The white balance is represented by multipliers for the red and blue channels Er and Eb (the defaults of 1.0 are equivalent to no-change).</p>
<p>A typical 'v' variable line configuration would look like this, i.e. optimise camera response curve and vignetting for image 0 and exposure for images 1, 2, 3 and 4:</p>

<pre>  v Ra0 Rb0 Rc0 Rd0 Re0 Vb0 Vc0 Vd0
  v Ev1 Ev2 Ev3 Ev4
</pre>
<p>(vignetting centre and white balance are left unchanged)</p> <h2>OPTIONS</h2>
<p>General options:</p>
<dl> 
<dt><b>-o</b> <i>file</i></dt> 
<dd>Write results to output project</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose, print progress messages</dd> 
<dt><b>-p</b> <i>n</i></dt> 
<dd>Number of points to extract</dd> 
<dt><b>-r</b></dt> 
<dd>Extract random point (faster, but less accurate)</dd> 
<dt><b>-s</b> <i>level</i></dt> 
<dd>Work on downscaled images, every step halves width and height</dd> 
<dt><b>-h</b></dt> 
<dd>Display help summary.</dd>
</dl>
<p>Expert and debugging options:</p>
<dl> 
<dt><b>-i</b> <i>file</i></dt> 
<dd>Read corresponding points from file</dd> 
<dt><b>-w</b> <i>file</i></dt> 
<dd>Dump corresponding points to file</dd>
</dl> <h2>AUTHORS</h2>
<p>Written by Pablo d'Angelo. Also contains contributions from Douglas Wilkins, Ippei Ukai, Ed Halley, Bruno Postle, Gerry Patterson and Brent Townshend.</p>
<p>This man page was written by Cyril Brulebois &lt;cyril.brulebois@enst-bretagne.fr&gt; and is licensed under the same terms as the hugin package itself.</p>
