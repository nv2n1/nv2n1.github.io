---
title: "bdeinfo(1)"
name: "bdeinfo"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bdeinfo/"
description: "bdeinfo – determines information about a BitLocker Drive Encrypted (BDE) volume"
---

<p><code>bdeinfo</code> – determines information about a BitLocker Drive Encrypted (BDE) volume</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>bdeinfo</code></td> <td>[<code>-k</code> <var>keys</var>] [<code>-o</code> <var>offset</var>] [<code>-p</code> <var>password</var>] [<code>-r</code> <var>password</var>] [<code>-s</code> <var>filename</var>] [<code>-huvV</code>] <var>source</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>bdeinfo</code> is a utility to determine information about a BitLocker Drive Encrypted (BDE) volume</p>
<p><code>bdeinfo</code> is part of the <code>libbde</code> package. <code>libbde</code> is a library to access the BitLocker Drive Encryption (BDE) format</p>
<p><var>source</var> is the source file.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-h</code></dt> 
<dd>shows this help</dd> 
<dt><code>-k</code> <var>keys</var></dt> 
<dd>the full volume encryption key and tweak key formatted in base16 and separated by a : character e.g. FKEV:TWEAK</dd> 
<dt><code>-o</code> <var>offset</var></dt> 
<dd>specify the volume offset in bytes</dd> 
<dt>fl p <var>password</var></dt> 
<dd>specify the password</dd> 
<dt><code>-r</code> <var>password</var></dt> 
<dd>specify the recovery password</dd> 
<dt><code>-s</code> <var>filename</var></dt> 
<dd>specify the file containing the startup key. typically this file has the extension .BEK</dd> 
<dt><code>-u</code></dt> 
<dd>unattended mode (disables user interaction)</dd> 
<dt><code>-v</code></dt> 
<dd>verbose output to stderr</dd> 
<dt><code>-V</code></dt> 
<dd>print version</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>None</p> <h2>FILES</h2>
<p>None</p> <h2>EXAMPLES</h2> <pre># bdeinfo -p Password /dev/sda1
bdeinfo 20140403

BitLocker Drive Encryption information:
	Encryption method:		AES 128-bit
	Volume identifier:		a31a8153-5dc1-4bc3-a5b8-e6d77a17c4c0
	Creation time:			Aug 05, 2011 11:04:38.739926900 UTC
	Description			:MYPC BDE TEST 8/5/2011
	Number of key protectors:	2

Key protector 0:
	Identifier:			240c5287-d4a5-4f2d-8d38-06a2e563257f
	Type:				Password

Key protector 1:
	Identifier:			e70fad99-e63f-45c1-92e0-1cadabe08ae9
	Type:				Recovery password

</pre> <h2>DIAGNOSTICS</h2>
<p>Errors, verbose and debug output are printed to stderr when verbose output -v is enabled. Verbose and debug output are only printed when enabled at compilation.</p> <h2>BUGS</h2>
<p>Please report bugs of any kind to &lt;joachim.metz@gmail.com&gt; or on the project website: https://github.com/libyal/libbde/</p> <h2>AUTHOR</h2>
<p>These man pages were written by Joachim Metz.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011-2024, Joachim Metz &lt;joachim.metz@gmail.com&gt;. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>bdemount(1)</p>
