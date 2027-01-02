---
title: "vnl-sort(1)"
name: "vnl-sort"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vnl-sort/"
description: "vnl-sort – sorts an vnlog file, preserving the legend"
---

<p>vnl-sort – sorts an vnlog file, preserving the legend</p> <h2>SYNOPSIS</h2>
<pre><code> $ cat a.vnl
 # a b
 AA 11
 bb 12
 CC 13
 dd 14
 dd 123
 Sort lexically by a:
 $ &lt;a.vnl vnl-sort -k a
 # a b
 AA 11
 CC 13
 bb 12
 dd 123
 dd 14
 Sort lexically by a, ignoring case:
 $ &lt;a.vnl vnl-sort -k a --ignore-case
 # a b
 AA 11
 bb 12
 CC 13
 dd 123
 dd 14
 Sort lexically by a, then numerically by b:
 $ &lt;a.vnl vnl-sort -k a -k b.n
 # a b
 AA 11
 CC 13
 bb 12
 dd 14
 dd 123
 Sort lexically by a, then numerically by b in reverse:
 $ &lt;a.vnl vnl-sort -k a -k b.nr
 # a b
 AA 11
 CC 13
 bb 12
 dd 123
 dd 14
 Sort by month and then day:
 $ cat dat.vnl
 # month day
 March 5
 Jan 2
 Feb 1
 March 30
 Jan 21
 $ &lt;dat.vnl vnl-sort -k month.M -k day.n
 # month day
 Jan 2
 Jan 21
 Feb 1
 March 5
 March 30</code></pre><h2>DESCRIPTION</h2>
<pre>  Usage: vnl-sort [options] logfile logfile logfile ... &lt; logfile
</pre>
<p>This tool sorts given vnlog files in various ways. &quot;vnl-sort&quot; is a wrapper around the GNU coreutils &quot;sort&quot; tool. Since this is a wrapper, most commandline options and behaviors of the &quot;sort&quot; tool are present; consult the <b><a href="/docs/linux/man/1-sort/">sort</a></b>(1) manpage for detail. The differences from GNU coreutils &quot;sort&quot; are</p>
<ul> <li>The input and output to this tool are vnlog files, complete with a legend</li> <li>The columns are referenced by name, not index. So instead of saying  <pre>  sort -k1
    </pre> <p>to sort by the first column, you say</p>  <pre>  sort -k time
    </pre> <p>to sort by column &quot;time&quot;.</p> </li> <li>The fancy &quot;KEYDEF&quot; spec from &quot;sort&quot; is only partially supported. I only allow us to sort by full <i>fields</i>, so the start/stop positions don't make sense. I <i>do</i> support the &quot;OPTS&quot; to change the type of sorting in a given particular column. For instance, to sort by month and then by day, do this (see example above):  <pre>  vnl-sort -k month.M -k day.n
    </pre> </li> <li>&quot;--files0-from&quot; is not supported due to lack of time. If somebody really needs it, talk to me.</li> <li>&quot;--output&quot; is not supported due to an uninteresting technical limitation. The output always goes to standard out.</li> <li>&quot;--field-separator&quot; is not supported because vnlog assumes whitespace-separated fields</li> <li>&quot;--zero-terminated&quot; is not supported because vnlog assumes newline-separated records</li> <li>By default we call the &quot;sort&quot; tool to do the actual work. If the underlying tool has a different name or lives in an odd path, this can be specified by passing &quot;--vnl-tool TOOL&quot;</li>
</ul>
<p>Past that, everything &quot;sort&quot; does is supported, so see that man page for detailed documentation. Note that all non-legend comments are stripped out, since it's not obvious where they should end up.</p> <h2>COMPATIBILITY</h2>
<p>I use GNU/Linux-based systems exclusively, but everything has been tested functional on FreeBSD and OSX in addition to Debian, Ubuntu and CentOS. I can imagine there's something I missed when testing on non-Linux systems, so please let me know if you find any issues.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sort/">sort</a></b>(1)</p> <h2>REPOSITORY</h2>
<p>https://github.com/dkogan/vnlog/</p> <h2>AUTHOR</h2>
<p>Dima Kogan &quot;&lt;dima@secretsauce.net&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2018 Dima Kogan &quot;&lt;dima@secretsauce.net&gt;&quot;</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.</p>
