---
title: "ubertooth-specan(1)"
name: "ubertooth-specan"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ubertooth-specan/"
description: "ubertooth-specan – a spectrum analyzer for Ubertooth"
---

<p>ubertooth-specan – a spectrum analyzer for Ubertooth</p> <h2>SYNOPSIS</h2>
<pre><code>ubertooth-specan [-l &lt;freq&gt;] [-u &lt;freq&gt;] [-g|G]</code></pre><h2>DESCRIPTION</h2>
<p>ubertooth-specan(1) is a tool for using Ubertooth as a spectrum analyzer in the 2.4GHz band. It is often used as a helper for GUI tools, such as ubertooth-specan-ui or Spectools. It can also produce output suitable for user with the feedgnuplot tool.</p>

<p>Other options allow upper and lower bounds to be set on the frequencies monitored. Refer to the [OPTIONS][] section for full details.</p>
 <h2>OPTIONS</h2>
<p>Options:</p>
<ul> <li><b>-l</b> : lower frequency (default 2402)</li> <li><b>-u</b> : upper frequency (default 2480)</li> <li><b>-g</b> : format output for feedgnuplot</li> <li><b>-G</b> : format output for 3D feedgnuplot</li> <li><b>-d&lt;filename&gt;</b> : output to file &lt;filename&gt;</li> <li><b>-v</b> : print verbose output to stderr</li> <li><b>-U&lt;0-7&gt;</b> : set ubertooth device to use  </li>
</ul>
<p>##EXAMPLES</p>

<p>To monitor the 2.4GHz band and produce a file suitable for feedgnuplot:</p>

<p>ubertooth-specan -g -d output.dat</p>

<p>To monitor the upper half of the 2.4GHz band, use:</p>

<p>ubertooth-specan -l 2440</p>
 <h2>SEE ALSO</h2>
<p>ubertooth(7): overview of Project Ubertooth</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Dominic Spill.</p>
 <h2>COPYRIGHT</h2>
<p>ubertooth-specan(1) is Copyright (c) 2010-2017. This tool is released under the GPLv2. Refer to <b>COPYING</b> for further details.</p>
