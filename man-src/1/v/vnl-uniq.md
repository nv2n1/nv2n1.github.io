---
title: "vnl-uniq(1)"
name: "vnl-uniq"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vnl-uniq/"
description: "vnl-uniq – uniq a log file, preserving the legend"
---

<p>vnl-uniq – uniq a log file, preserving the legend</p> <h2>SYNOPSIS</h2>
<pre><code> $ cat sizes-colors.vnl
 # size  color
 12     blue
 11     yellow
 13     yellow
 53     blue
 34     yellow
 22     orange
 11     orange
 $ &lt; sizes-colors.vnl | vnl-filter -p color | vnl-sort -k color | vnl-uniq -c
 # count color
       2 blue
       2 orange
       3 yellow
 $ &lt; sizes-colors.vnl | vnl-sort -k color | vnl-uniq --group -f -1
 # size color
 12     blue
 53     blue
 11     orange
 22     orange
 11     yellow
 13     yellow
 34     yellow</code></pre><h2>DESCRIPTION</h2>
<pre>  Usage: vnl-uniq [options] &lt; logfile
</pre>
<p>This tool runs &quot;uniq&quot; on a given vnlog dataset. &quot;vnl-uniq&quot; is a wrapper around the GNU coreutils &quot;uniq&quot; tool. Since this is a wrapper, most commandline options and behaviors of the &quot;uniq&quot; tool are present; consult the <b><a href="/docs/linux/man/1-uniq/">uniq</a></b>(1) manpage for detail. The differences from GNU coreutils &quot;uniq&quot; are</p>
<ul> <li>The input and output to this tool are vnlog files, complete with a legend</li> <li>&quot;--zero-terminated&quot; is not supported because vnlog assumes newline-separated records</li> <li>Only <i>one</i> input is supported (a file on the cmdline or data on standard input), and the output <i>always</i> goes to standard output. Specifying the output as a file on the commandline is not supported.</li> <li>&quot;--vnl-count NAME&quot; can be given to name the &quot;count&quot; column. &quot;-c&quot; is still supported to add the default new column named &quot;count&quot;, but if another name is wanted, &quot;--vnl-count&quot; does that. &quot;--vnl-count&quot; implies &quot;-c&quot;</li> <li>In addition to the normal behavior of skipping fields at the start, &quot;-f&quot; and &quot;--skip-fields&quot; can take a negative argument to skip the <i>all but the last</i> N fields. For instance, to use only the one last field, pass &quot;-f -1&quot; or &quot;--skip-fields=-1&quot;.</li> <li>By default we call the &quot;uniq&quot; tool to do the actual work. If the underlying tool has a different name or lives in an odd path, this can be specified by passing &quot;--vnl-tool TOOL&quot;</li>
</ul>
<p>Past that, everything &quot;uniq&quot; does is supported, so see that man page for detailed documentation.</p> <h2>COMPATIBILITY</h2>
<p>I use GNU/Linux-based systems exclusively, but everything has been tested functional on FreeBSD and OSX in addition to Debian, Ubuntu and CentOS. I can imagine there's something I missed when testing on non-Linux systems, so please let me know if you find any issues.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-uniq/">uniq</a></b>(1)</p> <h2>REPOSITORY</h2>
<p>https://github.com/dkogan/vnlog/</p> <h2>AUTHOR</h2>
<p>Dima Kogan &quot;&lt;dima@secretsauce.net&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2019 Dima Kogan &quot;&lt;dima@secretsauce.net&gt;&quot;</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.</p>
