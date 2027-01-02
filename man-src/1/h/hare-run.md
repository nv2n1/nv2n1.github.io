---
title: "hare-run(1)"
name: "hare-run"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hare-run/"
description: "hare-run – compile and run a Hare program or module"
---

<p>hare-run – compile and run a Hare program or module</p> <h2>SYNOPSIS</h2>
<pre><code>hare run [-hqv]
[-a arch]
[-D ident[:type]=value]
[-j jobs]
[-L libdir]
[-l libname]
[-R]
[-T tagset]
[path [args...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>hare run</b> compiles and runs a Hare program or module. The <i>path</i> argument is a path to a Hare source file or to a directory which contains a Hare module (see <b>hare-module</b>(5)). If no path is given, the Hare module contained in the current working directory is run. The remaining <i>args</i> are passed to the compiled program.</p> <h2>OPTIONS</h2>
<p>Refer to <b>hare-build</b>(1).</p> <h2>ENVIRONMENT</h2>
<p>Refer to <b>hare-build</b>(1).</p> <h2>SEE ALSO</h2>
<p><b>hare-build</b>(1), <b>hare-test</b>(1), <b>hare-module</b>(5)</p>
