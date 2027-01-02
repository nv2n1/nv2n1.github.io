---
title: "Debian::PkgJs::PackageLock(3)"
name: "debian-pkgjs-packagelock"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-pkgjs-packagelock/"
description: "Debian::PkgJS::PackageLock – Perl module to build pkgjs-lock.json files"
---

<p>Debian::PkgJS::PackageLock – Perl module to build pkgjs-lock.json files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Debian::PkgJS::PackageLock;
  
  for my $path (@jsModulePaths) {
      buildPackageLock( $path, "$path/pkgjs-locj.json");
  }
  
  use Debian::Debhelper::Dh_Lib;
  
  addsubstvar( $pkg, builtUsing() );</code></pre><h2>DESCRIPTION</h2> <h3>EXPORT</h3>
<dl> 
<dt><b>buildPackageLock( </b><b>$path</b><b>, </b><b>$dest</b><b> )</b></dt> 
 
<dt><b>builtUsing()</b></dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright Yadd &lt;yadd@debian.org&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>On Debian systems, the complete text of version 2 of the GNU General Public License can be found in `/usr/share/common-licenses/GPL-2'. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
