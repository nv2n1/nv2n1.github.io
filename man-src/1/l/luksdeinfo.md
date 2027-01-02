---
title: "luksdeinfo(1)"
name: "luksdeinfo"
section: "1"
letter: "l"
url: "/docs/linux/man/1-luksdeinfo/"
description: "luksdeinfo – determines information about a Linux Unified Key Setup (LUKS) Disk Encryption volume"
---

<p><code>luksdeinfo</code> – determines information about a Linux Unified Key Setup (LUKS) Disk Encryption volume</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>luksdeinfo</code></td> <td>[<code>-k</code> <var>key</var>] [<code>-o</code> <var>offset</var>] [<code>-p</code> <var>password</var>] [<code>-huvV</code>] <var>source</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>luksdeinfo</code> is a utility to determine information about a Linux Unified Key Setup (LUKS) Disk Encryption volume</p>
<p><code>luksdeinfo</code> is part of the <code>libluksde</code> package. <code>libluksde</code> is a library to access the Linux Unified Key Setup (LUKS) Disk Encryption format</p>
<p><var>source</var> is the source file.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-h</code></dt> 
<dd>shows this help</dd> 
<dt><code>-k</code> <var>key</var></dt> 
<dd>specify the volume master key formatted in base16</dd> 
<dt><code>-o</code> <var>offset</var></dt> 
<dd>specify the volume offset</dd> 
<dt>fl p <var>password</var></dt> 
<dd>specify the password</dd> 
<dt><code>-u</code></dt> 
<dd>unattended mode (disables user interaction)</dd> 
<dt><code>-v</code></dt> 
<dd>verbose output to stderr</dd> 
<dt><code>-V</code></dt> 
<dd>print version</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>None</p> <h2>FILES</h2>
<p>None</p> <h2>EXAMPLES</h2> <pre># luksdeinfo -p Password /dev/sda1
luksdeinfo 20130704

Linux Unified Key Setup Disk Encryption information:
	Encryption method:		AES 128-bit

</pre> <h2>DIAGNOSTICS</h2>
<p>Errors, verbose and debug output are printed to stderr when verbose output -v is enabled. Verbose and debug output are only printed when enabled at compilation.</p> <h2>BUGS</h2>
<p>Please report bugs of any kind to &lt;joachim.metz@gmail.com&gt; or on the project website: https://github.com/libyal/libluksde/</p> <h2>AUTHOR</h2>
<p>These man pages were written by Joachim Metz.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013-2024, Joachim Metz &lt;joachim.metz@gmail.com&gt;. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>luksdemount(1)</p>
