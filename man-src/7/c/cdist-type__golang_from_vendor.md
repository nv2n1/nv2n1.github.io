---
title: "cdist-type__golang_from_vendor(7)"
name: "cdist-type__golang_from_vendor"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__golang_from_vendor/"
description: "cdist-type__golang_from_vendor – Install any version of golang from golang.org"
---

<p>cdist-type__golang_from_vendor – Install any version of golang from golang.org</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to install golang from archives provided by &lt;https://golang.org/dl/&gt;.</p>
<p>See &lt;https://golang.org/dl/&gt; for the list of supported versions, operating systems and architectures.</p>
<p>This is a singleton type.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>version</b></dt> 
<dd>The golang version to install, defaults to 1.8.1</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__golang_from_vendor --version 1.8.1
</pre>
<h2>AUTHORS</h2>
<p>Kamila Součková &lt;&lt;kamila@ksp.sk&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2017 Kamila Součková. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
