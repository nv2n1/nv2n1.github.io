---
title: "cdist-type__consul(7)"
name: "cdist-type__consul"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__consul/"
description: "cdist-type__consul – Install consul"
---

<p>cdist-type__consul – Install consul</p> <h2>DESCRIPTION</h2>
<p>Downloads and installs the consul binary from &lt;https://dl.bintray.com/mitchellh/consul&gt;. Note that the consul binary is downloaded on the server (the machine running cdist) and then deployed to the target host using the __file type unless --direct parameter is used.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>either 'present' or 'absent'. Defaults to 'present'</dd> 
<dt><b>version</b></dt> 
<dd>which version of consul to install. See ./files/versions for a list of supported versions. Defaults to the latest known version.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>direct</b></dt> 
<dd>Download and deploy consul binary directly on the target machine.</dd>
</dl><h2>MESSAGES</h2>
<p>If consul binary is created using __staged_file then underlaying __file type messages are emitted.</p>
<p>If consul binary is created by direct method then the following messages are emitted:</p> <dl> 
<dt><b>/usr/local/bin/consul created</b></dt> 
<dd>consul binary was created</dd>
</dl><h2>EXAMPLES</h2> 
<pre># just install using defaults
__consul
# install by downloading consul binary directly on the target machine
__consul --direct
# specific version
__consul \
   --version 0.4.1
</pre>
<h2>AUTHORS</h2>
<pre>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;
Darko Poljak &lt;&lt;darko.poljak--@--gmail.com&gt;&gt;</pre>
 <h2>COPYING</h2>
<p>Copyright (C) 2015 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
