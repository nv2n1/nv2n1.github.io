---
title: "lat_mmap(8)"
name: "lat_mmap"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lat_mmap/"
description: "lat_mmap – costs of mmapping and unmmapping varying file sizes"
---

<p>lat_mmap – costs of mmapping and unmmapping varying file sizes</p> <h2>SYNOPSIS</h2>
<pre><code>lat_mmap [ -P &lt;parallelism&gt; ] [ -W &lt;warmups&gt; ] [ -N &lt;repetitions&gt; ] size file</code></pre><h2>DESCRIPTION</h2>
<p><b>lat_mmap</b> times how fast a mapping can be made and unmade. This is useful because it is a fundamental part of processes that use SunOS style shared libraries (the libraries are mapped in at process start up time and unmapped at process exit).</p>
<p>The benchmark maps in and unmaps the first <i>size</i> bytes of the file repeatedly and reports the average time for one mapping/unmapping.</p>
<p>The size specification may end with ``k'' or ``m'' to mean kilobytes (* 1024) or megabytes (* 1024 * 1024).</p> <h2>OUTPUT</h2>
<p>Output format is <b>&quot;%0.2f %d\n&quot;, megabytes, usecs</b>, i.e.,</p>
<p><b>8.00 1200</b></p> <h2>ACKNOWLEDGEMENT</h2>
<p>Funding for the development of this tool was provided by Sun Microsystems Computer Corporation.</p> <h2>SEE ALSO</h2>
<p>lmbench(8).</p> <h2>AUTHOR</h2>
<p>Carl Staelin and Larry McVoy</p>
<p>Comments, suggestions, and bug reports are always welcome.</p>
