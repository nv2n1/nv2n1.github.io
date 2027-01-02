---
title: "vnl-tac(1)"
name: "vnl-tac"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vnl-tac/"
description: "vnl-tac – concatenate and print vnlog data in reverse"
---

<p>vnl-tac – concatenate and print vnlog data in reverse</p> <h2>SYNOPSIS</h2>
<pre><code> $ cat tst.vnl
 # time temperature
 1.0 29.5
 2.0 30.4
 3.5 28.3
 6.0 22.1
 $ vnl-tac tst.vnl
 # time temperature
 6.0 22.1
 3.5 28.3
 2.0 30.4
 1.0 29.5</code></pre><h2>DESCRIPTION</h2>
<pre>  Usage: vnl-tac &lt; input.vnl
         vnl-tac input.vnl
</pre>
<p>This tool runs &quot;tac&quot; on given vnlog streams. &quot;vnl-tac&quot; is a wrapper around the GNU coreutils &quot;tac&quot; tool. The commandline options of &quot;tac&quot; don't make sense in the context of vnlog, so only one vnlog-specific option is supported:</p>
<dl> 
<dt>•</dt> 
<dd>By default we call the &quot;tac&quot; tool to do the actual work. If the underlying tool has a different name or lives in an odd path, this can be specified by passing &quot;--vnl-tool TOOL&quot;</dd>
</dl>
<p>See the &quot;tac&quot; manpage for detailed documentation.</p> <h2>COMPATIBILITY</h2>
<p>I use GNU/Linux-based systems exclusively, but everything has been tested functional on FreeBSD and OSX in addition to Debian, Ubuntu and CentOS. I can imagine there's something I missed when testing on non-Linux systems, so please let me know if you find any issues.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tac/">tac</a></b>(1)</p> <h2>REPOSITORY</h2>
<p>https://github.com/dkogan/vnlog/</p> <h2>AUTHOR</h2>
<p>Dima Kogan &quot;&lt;dima@secretsauce.net&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2018 Dima Kogan &quot;&lt;dima@secretsauce.net&gt;&quot;</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.</p>
