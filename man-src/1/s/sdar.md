---
title: "sdar(1)"
name: "sdar"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdar/"
description: "sdar – create, modify, and extract from archives. A part of SDCC"
---

<p>sdar – create, modify, and extract from archives. A part of SDCC</p> <h2>SYNOPSIS</h2>
<pre><code>sdar [emulation options] [-]{dmpqrstx}[abcDfilMNoPsSTuvV] [member-name] [count] archive-file file...</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd><i>/usr/bin/sdar</i> <b>-M</b> [&lt;mri-script]</dd> 
 
<dd>commands:</dd>
</dl>
<dl> 
<dt>d</dt> 
<dd>- delete file(s) from the archive</dd> 
<dt>m[ab]</dt> 
<dd>- move file(s) in the archive</dd> 
<dt>p</dt> 
<dd>- print file(s) found in the archive</dd> 
<dt>q[f]</dt> 
<dd>- quick append file(s) to the archive</dd> 
<dt>r[ab][f][u]</dt> 
<dd>- replace existing or insert new file(s) into the archive</dd> 
<dt>s</dt> 
<dd>- act as ranlib</dd> 
<dt>t</dt> 
<dd>- display contents of archive</dd> 
<dt>x[o]</dt> 
<dd>- extract file(s) from the archive</dd>
<dd>command specific modifiers:</dd></dl>
<dl> 
<dt>[a]</dt> 
<dd>- put file(s) after [member-name]</dd> 
<dt>[b]</dt> 
<dd>- put file(s) before [member-name] (same as [i])</dd> 
<dt>[D]</dt> 
<dd>- use zero for timestamps and uids/gids</dd> 
<dt>[U]</dt> 
<dd>- use actual timestamps and uids/gids (default)</dd> 
<dt>[N]</dt> 
<dd>- use instance [count] of name</dd> 
<dt>[f]</dt> 
<dd>- truncate inserted file names</dd> 
<dt>[P]</dt> 
<dd>- use full path names when matching</dd> 
<dt>[o]</dt> 
<dd>- preserve original dates</dd> 
<dt>[u]</dt> 
<dd>- only replace files that are newer than current archive contents</dd>
<dd>generic modifiers:</dd></dl>
<dl> 
<dt>[c]</dt> 
<dd>- do not warn if the library had to be created</dd> 
<dt>[s]</dt> 
<dd>- create an archive index (cf. ranlib)</dd> 
<dt>[S]</dt> 
<dd>- do not build a symbol table</dd> 
<dt>[T]</dt> 
<dd>- make a thin archive</dd> 
<dt>[v]</dt> 
<dd>- be verbose</dd> 
<dt>[V]</dt> 
<dd>- display the version number</dd> 
<dt>@&lt;file&gt;</dt> 
<dd>- read options from &lt;file&gt;</dd>
</dl>
<p><b>--target</b>=<i>BFDNAME</i> - specify the target object format as BFDNAME</p>
<dl> 
 
<dd>emulation options:</dd> 
 
<dd>No emulation specific options</dd>
</dl>
<p>/usr/bin/sdar: supported targets: asxxxx srec symbolsrec binary ihex</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;http://sourceforge.net/tracker/?group_id=599@report_bugs_to@atid=100599&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012 Free Software Foundation, Inc. This program is free software; you may redistribute it under the terms of the GNU General Public License version 3 or (at your option) any later version. This program has absolutely no warranty.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>ar</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>ar</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info ar</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
