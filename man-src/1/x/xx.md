---
title: "xx(1)"
name: "xx"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xx/"
description: "xx – CLI client for the F*EX service (send, list, delete)"
---

<p>xx – CLI client for the F*EX service (send, list, delete)</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>xx</code></td> <td><i>args</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>F*EX (Frams' Fast File EXchange) is a service to send big (large, huge, giant, ...) files from a user A to a user B. This manual page documents briefly the <b>xx</b> command.</p>
<p>This manual page was written for the Debian distribution because the original program does not have a manual page.</p> <h2>USAGE</h2>
<dl> 
<dt><b>xx</b> [:slot] <i>file</i>...</dt> 
<dd>send file(s)</dd> 
<dt><b>xx</b> [:slot] -</dt> 
<dd>send STDIN</dd> 
<dt> ... | <b>xx</b> [:slot]</dt> 
<dd>send pipe</dd> 
<dt><b>xx</b> [:slot]</dt> 
<dd>get file(s) or STDIN</dd> 
<dt><b>xx</b> [:slot] --</dt> 
<dd>get file(s), no questions</dd>
</dl> <h2>EXAMPLES</h2>
<p>dmesg | <b>xx</b> <br/> <b>xx</b> project <br/> <b>xx</b> -- <br/> <b>xx</b> :conf /etc /boot</p> <h2>AUTHOR</h2>
<p>xx was written by Ulli Horlacher &lt;framstag@rus.uni-stuttgart.de&gt;</p>
<p>This manual page was written by Michael Bussmann &lt;debian@mb-net.net&gt; for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2014 Ulli Horlacher &lt;framstag@rus.uni-stuttgart.de&gt;. License: Perl Artistic</p> <h2>SEE ALSO</h2>
<p>ezz(1), zz(1)</p>
