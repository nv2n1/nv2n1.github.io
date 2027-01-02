---
title: "cdist-type__go_get(7)"
name: "cdist-type__go_get"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__go_get/"
description: "cdist-type__go_get – Install go packages with go get"
---

<p>cdist-type__go_get – Install go packages with go get</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to install golang packages with go get. A sufficiently recent version of go must be present on the system.</p>
<p>The object ID is the go package to be installed.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2>
<p>None.</p> <h2>EXAMPLES</h2> 
<pre>__go_get github.com/prometheus/prometheus/cmd/...
# usually you'd need to require golang from somewhere:
require=&quot;__golang_from_vendor&quot; __go_get github.com/prometheus/prometheus/cmd/...
</pre>
<h2>AUTHORS</h2>
<p>Kamila Součková &lt;&lt;kamila@ksp.sk&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2017 Kamila Součková. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
