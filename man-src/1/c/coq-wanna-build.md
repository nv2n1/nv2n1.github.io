---
title: "coq-wanna-build(1)"
name: "coq-wanna-build"
section: "1"
letter: "c"
url: "/docs/linux/man/1-coq-wanna-build/"
description: "coq-wanna-build – compute dak script for a transition"
---

<p>coq-wanna-build – compute dak script for a transition</p>
 <h2>SYNOPSIS</h2>
<pre><code>coq-wanna-build srcpkg1 debversion1 ... srcpkgN debversionN</code></pre><h2>DESCRIPTION</h2>
<p>This script is used after the planning phase of a transition, when it's time to file a transition bug report with a dak script to explain how things will happen: the arguments are the source packages to upload followed by their new Debian version, all space-separated.</p>
<p>It outputs the dak script.</p>
 <h2>EXAMPLES</h2>
<p>coq-wanna-build coq 3.14-159 ssreflect 2.71-828</p>
 <h2>AUTHORS</h2>
<p>Julien Puydt &lt;jpuydt@debian.org&gt;</p>
