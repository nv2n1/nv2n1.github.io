---
title: "gmx-eneconv(1)"
name: "gmx-eneconv"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-eneconv/"
description: "gmx-eneconv – Convert energy files"
---

<p>gmx-eneconv – Convert energy files</p> <h2>SYNOPSIS</h2>
<pre><code>gmx eneconv [-f [&lt;.edr&gt; [...]]] [-o [&lt;.edr&gt;]] [-b &lt;real&gt;] [-e &lt;real&gt;]
            [-dt &lt;real&gt;] [-offset &lt;real&gt;] [-[no]settime] [-[no]sort]
            [-[no]rmdh] [-scalefac &lt;real&gt;] [-[no]error]</code></pre><h2>DESCRIPTION</h2>
<p>With <i>multiple files</i> specified for the <b>-f</b> option:</p>
<p>Concatenates several energy files in sorted order. In the case of double time frames, the one in the later file is used. By specifying <b>-settime</b> you will be asked for the start time of each file. The input files are taken from the command line, such that the command <b>gmx eneconv -f *.edr -o fixed.edr</b> should do the trick.</p>
<p>With <i>one file</i> specified for <b>-f</b>:</p>
<p>Reads one energy file and writes another, applying the <b>-dt</b>, <b>-offset</b>, <b>-t0</b> and <b>-settime</b> options and converting to a different format if necessary (indicated by file extensions).</p>
<p><b>-settime</b> is applied first, then <b>-dt</b>/<b>-offset</b> followed by <b>-b</b> and <b>-e</b> to select which frames to write.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.edr&gt; [...]] (ener.edr)</b></dt> 
<dd>Energy file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.edr&gt;] (fixed.edr)</b></dt> 
<dd>Energy file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;real&gt; (-1)</b></dt> 
<dd>First time to use</dd> 
<dt><b><b>-e</b> &lt;real&gt; (-1)</b></dt> 
<dd>Last time to use</dd> 
<dt><b><b>-dt</b> &lt;real&gt; (0)</b></dt> 
<dd>Only write out frame when t MOD dt = offset</dd> 
<dt><b><b>-offset</b> &lt;real&gt; (0)</b></dt> 
<dd>Time offset for <b>-dt</b> option</dd> 
<dt><b><b>-[no]settime</b> (no)</b></dt> 
<dd>Change starting time interactively</dd> 
<dt><b><b>-[no]sort</b> (yes)</b></dt> 
<dd>Sort energy files (not frames)</dd> 
<dt><b><b>-[no]rmdh</b> (no)</b></dt> 
<dd>Remove free energy block data</dd> 
<dt><b><b>-scalefac</b> &lt;real&gt; (1)</b></dt> 
<dd>Multiply energy component by this factor</dd> 
<dt><b><b>-[no]error</b> (yes)</b></dt> 
<dd>Stop on errors in the file</dd>
</dl><h2>KNOWN ISSUES</h2> <dl> 
<dt>•</dt> 
<dd>When combining trajectories the sigma and E^2 (necessary for statistics) are not updated correctly. Only the actual energy is correct. One thus has to compute statistics in another way.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>
