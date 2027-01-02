---
title: "ezz(1)"
name: "ezz"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ezz/"
description: "ezz – edit helper program for the generic zz clip board"
---

<p>ezz – edit helper program for the generic zz clip board</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ezz</code></td> <td><i>[args]</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>ezz</b> is the edit helper program for the generic <b>zz</b> clip board program. The clip board is $ZZ (default: $HOME/.zz).</p>
<p>This manual page was written for the Debian distribution because the original program does not have a manual page.</p> <h2>USAGE</h2>
<dl> 
<dt><b>ezz</b></dt> 
<dd>edit $ZZ</dd> 
<dt> ... | <b>ezz</b></dt> 
<dd>write STDIN from pipe to $ZZ and call editor</dd> 
<dt><b>ezz</b> <i>&quot;perl-script&quot;</i></dt> 
<dd>run perl-script on $ZZ</dd> 
<dt><b>ezz</b> - <i>&quot;perl-script&quot;</i></dt> 
<dd>run perl-script on $ZZ and write result to STDOUT</dd> 
<dt><b>ezz</b> <i>filter</i> [<i>args</i>]</dt> 
<dd>run filter [with args] on $ZZ</dd> 
<dt><b>ezz</b> - filter [<i>args</i>]</dt> 
<dd>run filter [with args] on $ZZ and write result to STDOUT</dd> 
<dt><b>ezz</b> -r</dt> 
<dd>restore $ZZ from last ezz operation ($ZZ~)</dd>
</dl> <h2>LIMITATIONS</h2>
<p><b>zz</b> does not work across different accounts</p> <h2>EXAMPLES</h2>
<p>ls -l | ezz <br/> ezz &quot;s/ /_/g&quot; <br/> ezz head -3 <br/> ezz - head -3</p> <h2>AUTHOR</h2>
<p>ezz was written by Ulli Horlacher &lt;framstag@rus.uni-stuttgart.de&gt;</p>
<p>This manual page was written by Michael Bussmann &lt;debian@mb-net.net&gt; for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2014 Ulli Horlacher &lt;framstag@rus.uni-stuttgart.de&gt;. License: Perl Artistic</p> <h2>SEE ALSO</h2>
<p>xx(1), zz(1)</p>
