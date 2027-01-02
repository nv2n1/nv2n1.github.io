---
title: "zz(1)"
name: "zz"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zz/"
description: "zz – zz is the generic clip board program"
---

<p>zz – zz is the generic clip board program</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zz</code></td> <td><i>args</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>zz</b> is the generic clip board program. See also the edit helper program ezz. The clip board is $ZZ (default: $HOME/.zz)</p>
<p>This manual page was written for the Debian distribution because the original program does not have a manual page.</p> <h2>USAGE</h2>
<dl> 
<dt><b>zz</b></dt> 
<dd>write $ZZ to STDOUT</dd> 
<dt><b>zz</b> <i>files</i>...</dt> 
<dd>copy file(s) into $ZZ</dd> 
<dt><b>zz</b> -</dt> 
<dd>write STDIN to $ZZ</dd> 
<dt> ... | <b>zz</b></dt> 
<dd>write STDIN from pipe to $ZZ</dd> 
<dt><b>zz</b> | ...</dt> 
<dd>write $ZZ to pipe</dd>
</dl> <h2>LIMITATIONS</h2>
<p><b>zz</b> does not work across different accounts or hosts. Use xx instead.</p> <h2>EXAMPLES</h2>
<p>zz *.txt <br/> ls -l | zz <br/> zz | wc -l <br/> (within mutt:) | zz <br/> (within tin:) | azz <br/> (within vi:) :w !zz <br/> (within vi:) :r !zz</p> <h2>AUTHOR</h2>
<p>zz was written by Ulli Horlacher &lt;framstag@rus.uni-stuttgart.de&gt;</p>
<p>This manual page was written by Michael Bussmann &lt;debian@mb-net.net&gt; for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2014 Ulli Horlacher &lt;framstag@rus.uni-stuttgart.de&gt;. License: Perl Artistic</p> <h2>SEE ALSO</h2>
<p>ezz(1), xx(1)</p>
