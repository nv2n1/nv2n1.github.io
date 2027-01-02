---
title: "vnl-ts(1)"
name: "vnl-ts"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vnl-ts/"
description: "vnl-ts – add a timestamp to a vnlog stream"
---

<p>vnl-ts – add a timestamp to a vnlog stream</p> <h2>SYNOPSIS</h2>
<pre><code> $ read_temperature
 # temperature
 29.5
 30.4
 28.3
 22.1
 ... continually produces data at 1Hz
 $ read_temperature | vnl-ts -s %.s
 # time-rel temperature
 0.013893 30.2
 1.048695 28.6
 2.105592 29.3
 3.162873 22.0
 ...</code></pre><h2>DESCRIPTION</h2>
<pre>  Usage: vnl-ts [-i | -s] [-m] [--vnl-field t] format &lt; pipe
</pre>
<p>This tool runs &quot;ts&quot; on given vnlog streams. &quot;vnl-ts&quot; is a wrapper around the &quot;ts&quot; tool from Joey Hess's moreutils &lt;https://joeyh.name/code/moreutils/&gt; toolkit. Since this is a wrapper, most commandline options and behaviors of the &quot;ts&quot; tool are present; consult the <b><a href="/docs/linux/man/1-ts/">ts</a></b>(1) manpage for details. The differences from &quot;ts&quot; are</p>
<ul> <li>The input and output to this tool are vnlog files, complete with a legend</li> <li>The format <i>must</i> be passed-in by the user; no default is assumed.</li> <li>The given format <i>must not</i> contain whitespace, so that it fits a single vnlog field.</li> <li>&quot;-r&quot; is not supported: it assumes input timestamps with whitespace, which is incompatible with vnlog</li> <li>A &quot;vnl-ts&quot;-specific option &quot;--vnl-field&quot; is available to set the name of the new field. If omitted, a reasonable default will be used.</li> <li>By default we call the &quot;ts&quot; tool to do the actual work. If the underlying tool has a different name or lives in an odd path, this can be specified by passing &quot;--vnl-tool TOOL&quot;</li>
</ul>
<p>Past that, everything &quot;ts&quot; does is supported, so see that man page for detailed documentation.</p> <h2>COMPATIBILITY</h2>
<p>By default this calls the tool named &quot;ts&quot;. At least on FreeBSD, it's called &quot;moreutils-ts&quot;, so on such systems you should invoke &quot;vnl-ts --vnl-tool moreutils-ts ...&quot;</p>
<p>I use GNU/Linux-based systems exclusively, but everything has been tested functional on FreeBSD and OSX in addition to Debian, Ubuntu and CentOS. I can imagine there's something I missed when testing on non-Linux systems, so please let me know if you find any issues.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ts/">ts</a></b>(1)</p> <h2>REPOSITORY</h2>
<p>https://github.com/dkogan/vnlog/</p> <h2>AUTHOR</h2>
<p>Dima Kogan &quot;&lt;dima@secretsauce.net&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2018 Dima Kogan &quot;&lt;dima@secretsauce.net&gt;&quot;</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.</p>
