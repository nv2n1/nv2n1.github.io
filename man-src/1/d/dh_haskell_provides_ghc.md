---
title: "dh_haskell_provides_ghc(1)"
name: "dh_haskell_provides_ghc"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_haskell_provides_ghc/"
description: "dh_haskell_provides_ghc – calculates Haskell virtual package names on Cabalized libraries"
---

<p>dh_haskell_provides_ghc – calculates Haskell virtual package names on Cabalized libraries</p> <h2>SYNOPSIS</h2>
<pre><code>dh_haskell_provides_ghc [debhelper options] [-Xpackage] [--exclude=package] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>dh_haskell_provides_ghc is a debhelper program that calculates the correct virtual package to provide, so that dependencies can guarantee ABI stability.</p>
<p>For a package with an idea of package-version-longhashstring, it generates a virtual package of the form libghc-package-dev-version-longh for the -dev package and libghc-package-prof-version-longh for the prof package respectively.</p>
<p>This script writes the debian/$package.substvars file, including in it the haskell:Provides. So, to use this package, include in the Provides: field in debian/control ${haskell:Provides}.</p> <h2>SEE ALSO</h2>
<p><b>dh_haskell_depends</b>(1) <b>dh_haskell_shlibdeps</b>(1) <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Joachim Breitner &lt;nomeata@debian.org&gt;</p>
<p>Based on ideas in dh_ocaml.</p>
