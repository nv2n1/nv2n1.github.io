---
title: "Debian::Debhelper::Buildsystem::haskell(3)"
name: "debian-debhelper-buildsystem-haskell"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-debhelper-buildsystem-haskell/"
description: "Debian::Debhelper::Buildsystem::haskell – Debhelper build system for cabal-based Haskell packages"
---

<p>Debian::Debhelper::Buildsystem::haskell -- Debhelper build system for cabal-based Haskell packages</p> <h2>DESCRIPTION</h2>
<p>The dh-haskell package provides a build system for Debhelper which can be used this way:</p>

<pre> %:
        dh $@ --build-system=haskell
</pre>
<p>Usually it is all you need to know, and maybe you may want to adjust DEB_BUILD_OPTIONS <i>noopt</i> and <i>nocheck</i>. If you want to know precisely what and how is performed, read on implementation section.</p>
