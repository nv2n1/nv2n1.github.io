---
title: "d-devlibdeps(1)"
name: "d-devlibdeps"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-devlibdeps/"
description: "d-devlibdeps – Check and list dependencies of development library packages"
---

<p>d-devlibdeps – Check and list dependencies of development library packages</p> <h2>SYNOPSIS</h2>
<pre><code>d-devlibdeps [options] [substvars file] [shared-library] ...</code></pre><h2>DESCRIPTION</h2>
<p>This program gives out a list of development dependencies for a shared library, to be used in <b>Depends:</b> field of a Debian package.</p>
<p><b>devlibs:Depends</b> entry in substvars file is updated.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--override=[</b><i>override statement</i><b>]</b></dt> 
 
<dt><b>--override [</b><i>override statement</i><b>]</b></dt> 
<dd>Add an overriding sed expression, which looks like <i>--override s/libshared1-dev/libshared-dev/</i>. This expression is executed after the other rules. <p>Multiple <b>--override</b> can be specified.</p> <p>Added in version 0.30</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>None.</p>
 <h2>AUTHOR</h2>
<p>Junichi Uekawa &lt;dancer@debian.org&gt; &lt;dancer@netfort.gr.jp&gt;</p> <h2>SEE ALSO</h2>
<p>d-shlibmove (<i>1</i>)</p>
