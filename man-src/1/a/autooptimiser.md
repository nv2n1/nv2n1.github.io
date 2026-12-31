---

title: "autooptimiser(1)"
name: "autooptimiser"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autooptimiser/"
description: "autooptimiser – Optimize image positions"
---

<p>autooptimiser – Optimize image positions</p> <h2>SYNOPSIS</h2>
<p>autooptimiser [options] project.pto</p><pre><code>(- can be specified to read the project from stdio.)</code></pre><h2>DESCRIPTION</h2>
<p>autooptimiser works similarly to PToptimizer but with extra command-line options.</p>
<p>It is also different in that PToptimizer appends its output onto the input file in the form of 'o' lines which need further processing. autooptimiser simply updates the project and writes it to a new file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b> <i>file.pto</i></dt> 
<dd>Output file. If omitted, stdout is used.</dd>
</dl>
<p>Optimisation options (if not specified, no optimisation takes place):</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Auto align mode, includes various optimisation stages, depending on the amount and distribution of the control points</dd> 
<dt><b>-p</b></dt> 
<dd>Pairwise optimisation of yaw, pitch and roll, starting from first image</dd> 
<dt><b>-m</b></dt> 
<dd>Optimise photometric parameters</dd> 
<dt><b>-n</b></dt> 
<dd>Optimize parameters specified in script file (like PToptimizer).</dd>
</dl>
<p>Post-processing options:</p>
<dl> 
<dt><b>-l</b></dt> 
<dd>Level horizon (works best for horizontal panoramas)</dd> 
<dt><b>-s</b></dt> 
<dd>Automatically select a suitable output projection and size</dd>
</dl>
<p>Other options:</p>
<dl> 
<dt><b>-q</b></dt> 
<dd>Quiet operation (no progress is reported)</dd> 
<dt><b>-v</b> <i>HFOV</i></dt> 
<dd>Specify horizontal field of view of input images. Used if the .pto file contains invalid HFOV values (autopano-SIFT writes .pto files with invalid HFOV)</dd>
</dl>
<p>When <b>-a</b>, <b>-l</b>, <b>-m</b> and <b>-s</b> options are used together, an operation similar to the one of the &quot;Align&quot; button in hugin is performed.</p> <h2>AUTHORS</h2>
<p>Written by Pablo d'Angelo. Also contains contributions from Douglas Wilkins, Ippei Ukai, Ed Halley, Bruno Postle, Gerry Patterson and Brent Townshend.</p>
<p>This man page was written by Cyril Brulebois &lt;cyril.brulebois@enst-bretagne.fr&gt; and is licensed under the same terms as the hugin package itself.</p>
