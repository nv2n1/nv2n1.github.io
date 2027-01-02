---
title: "cdist-type__install_stage(7)"
name: "cdist-type__install_stage"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__install_stage/"
description: "cdist-type__install_stage – download and unpack a stage file"
---

<p>cdist-type__install_stage – download and unpack a stage file</p> <h2>DESCRIPTION</h2>
<p>Downloads a operating system stage using curl and unpacks it to /target using tar. The stage tarball is expected to be gzip compressed.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>uri</b></dt> 
<dd>The uri from which to fetch the tarball. Can be anything understood by curl, e.g: | &lt;http://path/to/stage.tgz&gt; | &lt;tftp:///path/to/stage.tgz&gt; | &lt;file:///local/path/stage.tgz&gt;</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>target</b></dt> 
<dd>where to unpack the tarball to. Defaults to /target.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>insecure</b></dt> 
<dd>run curl in insecure mode so it does not check the servers ssl certificate</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__install_stage --uri tftp:///path/to/stage.tgz
__install_stage --uri http://path/to/stage.tgz --target /mnt/foobar
__install_stage --uri file:///path/to/stage.tgz --target /target
__install_stage --uri https://path/to/stage.tgz --target /mnt/foobar --insecure
</pre>
<h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011 - 2013 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
