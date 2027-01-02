---
title: "dh_haskell_shlibdeps(1)"
name: "dh_haskell_shlibdeps"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_haskell_shlibdeps/"
description: "dh_haskell_shlibdeps – calculates external dependencies for Haskell libraries"
---

<p>dh_haskell_shlibdeps – calculates external dependencies for Haskell libraries</p>
<p>dh_haskell_depends [debhelper options]</p> <h2>DESCRIPTION</h2>
<p>dh_haskell_shlibdeps is a debhelper program that helps with calculating external dependencies for building Haskell libraries.</p>
<p>It automates building libraries for the different supported Haskell systems in Debian.</p>
<p>This script writes the debian/$package.substvars file, including in it the shlibs:Depends variable. So, to use this package, include in the Depends: field in debian/control ${shlibs:Depends}.</p> <h2>BUGS</h2>
<p>hugs and ghc are the only supported targets at the moment. Cabal does not yet support nhc98.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Marco Túlio Gontijo e Silva &lt;marcot@debian.org&gt;</p>
<p>Based on ideas in mk-haskell-depends by Martin Sjögren &lt;sjogren@debian.org&gt;</p>
