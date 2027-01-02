---
title: "Debian::PkgPerl::Patch(3)"
name: "debian-pkgperl-patch"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-pkgperl-patch/"
description: "Debian::PkgPerl::Patch – Retrieves patch information to be forwarded."
---

<p>Debian::PkgPerl::Patch – Retrieves patch information to be forwarded.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Debian::PkgPerl::Patch;
    my $msg = Debian::PkgPerl::Patch-&gt;new();
    my %info = $msg-&gt;retrieve_patch_info();</code></pre><h2>DESCRIPTION</h2>
<p>Helper class that retrieves information related to the patch being forwarded upstream.</p> <h2>LICENSE AND COPYRIGHT</h2>
<dl> 
<dt>Copyright 2016 Alex Muntada.</dt> 
 
<dt>Copyright 2014 Salvatore Bonaccorso.</dt> 
 
<dt>Copyright 2014 Damyan Ivanov.</dt> 
 
<dt>Copyright 2011 Alessandro Ghedini.</dt> 

</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
