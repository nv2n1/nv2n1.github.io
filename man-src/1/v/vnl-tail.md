---
title: "vnl-tail(1)"
name: "vnl-tail"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vnl-tail/"
description: "vnl-tail – tail a log file, preserving the legend"
---

<p>vnl-tail – tail a log file, preserving the legend</p> <h2>SYNOPSIS</h2>
<pre><code> $ read_temperature | tee temp.vnl
 # temperature
 29.5
 30.4
 28.3
 22.1
 ... continually produces data
 ... at the same time, in another terminal
 $ vnl-tail -f temp.vnl
 # temperature
 28.3
 22.1
 ... outputs data as it comes in</code></pre><h2>DESCRIPTION</h2>
<pre>  Usage: vnl-tail [options] logfile logfile logfile ... &lt; logfile
</pre>
<p>This tool runs &quot;tail&quot; on given vnlog files in various ways. &quot;vnl-tail&quot; is a wrapper around the GNU coreutils &quot;tail&quot; tool. Since this is a wrapper, most commandline options and behaviors of the &quot;tail&quot; tool are present; consult the <b><a href="/docs/linux/man/1-tail/">tail</a></b>(1) manpage for detail. The differences from GNU coreutils &quot;tail&quot; are</p>
<ul> <li>The input and output to this tool are vnlog files, complete with a legend</li> <li>&quot;-c&quot; is not supported because vnlog really doesn't want to break up lines</li> <li>&quot;--zero-terminated&quot; is not supported because vnlog assumes newline-separated records</li> <li>By default we call the &quot;tail&quot; tool to do the actual work. If the underlying tool has a different name or lives in an odd path, this can be specified by passing &quot;--vnl-tool TOOL&quot;</li>
</ul>
<p>Past that, everything &quot;tail&quot; does is supported, so see that man page for detailed documentation.</p> <h2>COMPATIBILITY</h2>
<p>I use GNU/Linux-based systems exclusively, but everything has been tested functional on FreeBSD and OSX in addition to Debian, Ubuntu and CentOS. I can imagine there's something I missed when testing on non-Linux systems, so please let me know if you find any issues.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tail/">tail</a></b>(1)</p> <h2>REPOSITORY</h2>
<p>https://github.com/dkogan/vnlog/</p> <h2>AUTHOR</h2>
<p>Dima Kogan &quot;&lt;dima@secretsauce.net&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2018 Dima Kogan &quot;&lt;dima@secretsauce.net&gt;&quot;</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.</p>
