---
title: "pristine-orig(1)"
name: "pristine-orig"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pristine-orig/"
description: "pristine-orig – acquire upstream source of the current package version"
---

<p>pristine-orig -- acquire upstream source of the current package version</p> <h2>SYNOPSIS</h2>
<pre><code> pristine-orig</code></pre><h2>DESCRIPTION</h2>
<p><b>pristine-orig</b> checks the current package name via <i>debian/control</i> and the current package version from <i>debian/changelog</i> and calls <b>pristine-tar</b>(1) with the right file name so that you get a pristine upstream source tarball ready.</p>
<p>It tries gzip, bzip2 and xz compression suffices.</p>
<p>The tarball is placed in the &quot;USCAN_DESTDIR&quot; directory (configured via <b><a href="/docs/linux/man/5-devscripts-conf/">devscripts.conf</a></b>(5), see <b><a href="/docs/linux/man/1-uscan/">uscan</a></b>(1)), or in the parent directory if no &quot;USCAN_DESTDIR&quot; is configured.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2011, 2017 Damyan Ivanov &lt;dmn@debian.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
