---
title: "B::PerlReq(3)"
name: "b-perlreq"
section: "3"
letter: "b"
url: "/docs/linux/man/3-b-perlreq/"
description: "B::PerlReq – Perl compiler backend to extract Perl dependencies"
---

<p>B::PerlReq – Perl compiler backend to extract Perl dependencies</p> <h2>SYNOPSIS</h2>
<pre><code>perl -MO=PerlReq[,-strict][,-relaxed][,-v][,-d] prog.pl</code></pre><h2>DESCRIPTION</h2>
<p>B::PerlReq is a backend module for the Perl compiler that extracts dependencies from Perl source code, based on the internal compiled structure that Perl itself creates after parsing a program. The output of B::PerlReq is suitable for automatic dependency tracking (e.g. for RPM packaging).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-strict</b></dt> 
<dd>Operate in strict mode. See perl.req for details.</dd> 
<dt><b>-relaxed</b></dt> 
<dd>Operate in relaxed mode. See perl.req for details.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Output extra information about the work being done.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Enable debugging output (implies --verbose option).</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Alexey Tourbin &lt;at@altlinux.org&gt;.</p> <h2>COPYING</h2>
<p>Copyright (c) 2004, 2006 Alexey Tourbin, ALT Linux Team.</p>
<p>This is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p>B, B::Deparse, Module::Info, Module::ScanDeps, perl.req</p>
