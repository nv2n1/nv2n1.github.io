---
title: "icecc-create-env(1)"
name: "icecc-create-env"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icecc-create-env/"
description: "icecc-create-env – Create an Icrecream environment tarball"
---

<p>icecc-create-env – Create an Icrecream environment tarball</p> <h2>SYNOPSIS</h2>
<pre><code>icecc-create-env
compiler-binary [--addfile file]...</code></pre><h2>DESCRIPTION</h2>
<p>icecc-create-env is an Icecream helper that creates a new .tar.gz archive with all the files (compiler, tools and libraries) needed to setup a build environment.</p>
<p>The resulting archive has a random file name like <i>ddaea39ca1a7c88522b185eca04da2d8.tar.gz</i>, which can then be renamed. See <a href="/docs/linux/man/7-icecream/">icecream</a>(7) for more information on using the environment tarballs.</p>
<p>Note that in the usual case it is not necessary to invoke icecc-create-env manually, as it will be called automatically for the native compiler used whenever necessary.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--addfile</b> file</dt> 
<dd>Add <i>file</i> to the environment archive; can be specified multiple times.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-icecream/">icecream</a>(7), <a href="/docs/linux/man/1-icecc-scheduler/">icecc-scheduler</a>(1), <a href="/docs/linux/man/1-iceccd/">iceccd</a>(1)</p> <h2>AUTHOR</h2>
<p>Pino Toscano</p>
