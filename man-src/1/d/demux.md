---
title: "demux(1)"
name: "demux"
section: "1"
letter: "d"
url: "/docs/linux/man/1-demux/"
description: "demux – Convert XPLOR distance restraints to Gromacs format"
---

<p>demux – Convert XPLOR distance restraints to Gromacs format</p> <h2>SYNOPSIS</h2>
<pre><code>demux md0.log extra</code></pre><h2>DESCRIPTION</h2>
<p>If you would like to make your trajectories continuous again you can use <b>demux</b> to read your md0.log file (you can concatenate several if necessary) and produce a few output files. One of these is a .xvg file (<i>replica_ndx.xvg</i>) that can be passed to <b>trjcat(1)</b> along with the original trajectory files, in order to produce continuous trajectories. The other file (<i>replica_temp.xvg</i>) contains the temperatures for each replica, starting at the original temperature. So if your replica of interest starts at, say, 300 K, you can follow its trajectory through temperature space. It would be interesting to add some functionality to make histograms of temperature distributions for each replica, which according to most authors, should be flat. The demuxed trajectories can be used with <b><a href="/docs/linux/man/1-g_kinetics/">g_kinetics</a>(1)</b> to obtain protein folding kinetics from REMD trajectories.</p>
 <h2>OPTIONS</h2>
<p><b>md0.log</b> Log file of the trajectory run you wish to make continuous. Multiple files can be appended together.</p>
<p><b>extra</b> Number of times each entry in the log file will be copied. (Integer)</p>
 <h2>LIMITATIONS</h2>
<p>If your exchange was every N ps and you saved every M ps you can make for the missing frames by setting <b>extra</b> to (N/M - 1). If N/M is not integer, you're out of luck and you will not be able to demux your trajectories at all.</p>
 <h2>SEE ALSO</h2>
<p><b>gromacs</b>(7), <b>trjcat</b>(1), <b><a href="/docs/linux/man/1-g_kinetics/">g_kinetics</a></b>(1), <i>&lt;http://wiki.gromacs.org/index.php/REMD&gt;</i></p>
