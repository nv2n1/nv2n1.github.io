---
title: "PerlReq::Utils(3)"
name: "perlreq-utils"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlreq-utils/"
description: "PerlReq::Utils – auxiliary routines for B::PerlReq, perl.req and perl.prov"
---

<p>PerlReq::Utils – auxiliary routines for B::PerlReq, perl.req and perl.prov</p> <h2>DESCRIPTION</h2>
<p>This module provides the following convenience functions:</p>
<dl> 
<dt><b>path2mod</b></dt> 
<dd>Convert file path to module name, e.g. <i>File/Find.pm</i> -&gt; <i>File::Find</i>.</dd> 
<dt><b>mod2path</b></dt> 
<dd>Convert module name to file path, e.g. <i>File::Find</i> -&gt; <i>File/Find.pm</i>.</dd> 
<dt><b>path2dep</b></dt> 
<dd>Convert file path to conventional dependency name, e.g. <i>File/Find.pm</i> -&gt; <i>perl(File/Find.pm)</i>. Note that this differs from RedHat conventional form <i>perl(File::Find)</i>.</dd> 
<dt><b>mod2dep</b></dt> 
<dd>Convert module name to conventional dependency name, e.g. <i>File::Find</i> -&gt; <i>perl(File/Find.pm)</i>. Note that this differs from RedHat conventional form <i>perl(File::Find)</i>.</dd> 
<dt><b>verf</b></dt> 
<dd>Format module version number, e.g. <i>2.12</i> -&gt; <i>2.120</i>. Currently truncated to 3 digits after decimal point, except for all zeroes, e.g. <i>2.000</i> -&gt; <i>2.0</i>. <p>Update. The algorithm has been amended in almost compatible way so that versions do not lose precision when truncated. Now we allow one more <i>.ddd</i> series at the end, but <i>.000</i> is still truncated by default, e.g. <i>2.123</i> -&gt; <i>2.123</i>, <i>2.123456</i> -&gt; <i>2.123.456</i>.</p> </dd> 
<dt><b>verf_perl</b></dt> 
<dd>Format Perl version number, e.g. <i>5.005_03</i> -&gt; <i>1:5.5.30</i>.</dd> 
<dt><b>sv_version</b></dt> 
<dd>Extract version number from B::SV object. v-strings converted to floats according to Perl rules, e.g. <i>1.2.3</i> -&gt; <i>1.002003</i>.</dd> 
<dt><b>argv</b></dt> 
<dd>Obtain a list of files passed on the command line. When command line is empty, obtain a list of files from standard input, one file per line. Die when file list is empty. Check that each file exists, or die otherwise. Canonicalize each filename with File::Spec::rel2abs() function (which makes no checks against the filesystem).</dd> 
<dt><b>inc</b></dt> 
<dd>Obtain a list of Perl library paths from @INC variable, except for current directory. The RPM_PERL_LIB_PATH environment variable, if set, is treated as a list of paths, seprarated by colons; put these paths in front of the list. Canonicalize each path in the list. <p>Finally, the RPM_BUILD_ROOT environment variable, if set, is treated as installation root directory; each element of the list is then prefixed with canonicalized RPM_BUILD_ROOT path and new values are put in front of the list.</p> <p>After all, only existent directories are returned.</p> </dd> 
<dt><b>explode</b></dt> 
<dd>Split given filename into its prefix (which is a valid Perl library path, according to the <b>inc()</b> function above) and basename. Return empty list if filename does not match any prefix.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Alexey Tourbin &lt;at@altlinux.org&gt;.</p> <h2>COPYING</h2>
<p>Copyright (c) 2004 Alexey Tourbin, ALT Linux Team.</p>
<p>This is free software; you can redistribute it and/or modify it under the terms of the GNU Library General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p>B::PerlReq, perl.req, perl.prov</p>
