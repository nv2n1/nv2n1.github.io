---
title: "dh_haskell_extra_depends_ghc(1)"
name: "dh_haskell_extra_depends_ghc"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_haskell_extra_depends_ghc/"
description: "dh_haskell_extra_depends_ghc – store Haskell compiler info in substvars"
---

<p>dh_haskell_extra_depends_ghc – store Haskell compiler info in substvars</p> <h2>SYNOPSIS</h2>
<pre><code>dh_haskell_extra_depends_ghc [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p>dh_haskell_extra_depends_ghc is a Debhelper program that Debian prerequisites for Haskell programs and libraries.</p>
<p>You can use it like this: &quot;${haskell:Depends}&quot;</p>
<p>This script writes the debian/$package.substvars file, including in it the haskell:Depends variable. So, to use this package, include in the Depends: field in debian/control ${haskell:Depends}.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p> <h2>AUTHOR</h2>
<p>John Goerzen &lt;jgoerzen@complete.org&gt;</p>
<p>Based on ideas in dh_python by Josselin Mouette &lt;joss@debian.org&gt;</p>
