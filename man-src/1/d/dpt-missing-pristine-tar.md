---
title: "dpt-missing-pristine-tar(1)"
name: "dpt-missing-pristine-tar"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-missing-pristine-tar/"
description: "dpt-missing-pristine-tar – fix missing pristine-tar information"
---

<p>dpt-missing-pristine-tar – fix missing pristine-tar information</p> <h2>SYNOPSIS</h2>
<pre><code>dpt missing-pristine-tar</code></pre><h2>DESCRIPTION</h2>
<p><b>dpt missing-pristine-tar</b> fixes missing <b>pristine-tar</b>(1) information by downloading and importing upstream sources.</p>
<p>The download first tries apt-get source and if that fails, falls back to <b><a href="/docs/linux/man/1-uscan/">uscan</a></b>(1).</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2011 gregor herrmann &lt;gregoa@debian.org&gt; <br/> 2022 Damyan Ivanov &lt;dmn@debian.org&gt;</p>
<p>License: Artistic | GPL-1+</p>
