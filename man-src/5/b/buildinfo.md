---
title: "BUILDINFO(5)"
name: "buildinfo"
section: "5"
letter: "b"
url: "/docs/linux/man/5-buildinfo/"
description: "BUILDINFO – Makepkg package build information file"
---

<p>BUILDINFO – Makepkg package build information file</p> <h2>SYNOPSIS</h2>
<p>This manual page describes the format of a BUILDINFO file found in the root of a package created by makepkg. The file contains a description of the package’s build environment. The information is formatted in key-value pairs separated by a =, one value per line. Arrays are represented as multiple key-value pairs having the same key.</p><h2>DESCRIPTION</h2>
<p>This is a description of the contents of version <i>2</i> of the BUILDINFO file format.</p>
<p><b>format</b></p>
<p>Denotes the file format version, represented by a plain positive integer.</p>
<p><b>pkgname</b></p>
<p>The name of the package.</p>
<p><b>pkgbase</b></p>
<p>The base name of a package, usually the same as the pkgname except for split packages.</p>
<p><b>pkgver</b></p>
<p>The version of the package including pkgrel and epoch.</p>
<p><b>pkgarch</b></p>
<p>The architecture of the package.</p>
<p><b>pkgbuild_sha256sum</b></p>
<p>The sha256sum in hex format of the PKGBUILD used to build the package.</p>
<p><b>packager</b></p>
<p>The details of the packager that built the package.</p>
<p><b>builddate</b></p>
<p>The build date of the package in epoch.</p>
<p><b>builddir</b></p>
<p>The directory where the package was built.</p>
<p><b>startdir</b></p>
<p>The directory from which makepkg was executed.</p>
<p><b>buildtool</b></p>
<p>The name of the tool ecosystem used to set up the build environment. Used for defining a spec for reproducible builds, e.g. the source of the <b>makepkg.conf</b>(5) used.</p>
<p><b>buildtoolver</b></p>
<p>The full version of the <i>buildtool</i>, for example: &quot;$pkgver-$pkgrel-$pkgarch&quot;.</p>
<p><b>buildenv (array)</b></p>
<p>The build environment specified in makepkg.conf.</p>
<p><b>options (array)</b></p>
<p>The options set specified when building the package.</p>
<p><b>installed (array)</b></p>
<p>The installed packages at build time including the version information of the package. Formatted as &quot;$pkgname-$pkgver-$pkgrel-$pkgarch&quot;.</p> <h2>SEE ALSO</h2>
<p><b>makepkg</b>(8), <b>pacman</b>(8), <b>makepkg.conf</b>(5)</p>
<p>See the pacman website at https://archlinux.org/pacman/ for current information on pacman and its related tools.</p> <h2>BUGS</h2>
<p>Bugs? You must be kidding; there are no bugs in this software. But if we happen to be wrong, please report them to the issue tracker at https://gitlab.archlinux.org/pacman/pacman/-/issues with specific information such as your command-line, the nature of the bug, and even the package database if it helps.</p> <h2>AUTHORS</h2>
<p>Current maintainers:</p>

<p>•Allan McRae &lt;allan@archlinux.org&gt;</p>

<p>•Andrew Gregory &lt;andrew.gregory.8@gmail.com&gt;</p>

<p>•Morgan Adamiec &lt;morganamilo@archlinux.org&gt;</p>
<p>Past major contributors:</p>

<p>•Judd Vinet &lt;jvinet@zeroflux.org&gt;</p>

<p>•Aurelien Foret &lt;aurelien@archlinux.org&gt;</p>

<p>•Aaron Griffin &lt;aaron@archlinux.org&gt;</p>

<p>•Dan McGee &lt;dan@archlinux.org&gt;</p>

<p>•Xavier Chantry &lt;shiningxc@gmail.com&gt;</p>

<p>•Nagy Gabor &lt;ngaba@bibl.u-szeged.hu&gt;</p>

<p>•Dave Reisner &lt;dreisner@archlinux.org&gt;</p>

<p>•Eli Schwartz &lt;eschwartz@archlinux.org&gt;</p>
<p>For additional contributors, use git shortlog -s on the pacman.git repository.</p>
