---

title: "shred(1)"
name: "shred"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shred/"
description: "shred – overwrite a file to hide its contents, and optionally delete it"
---

<p>shred – overwrite a file to hide its contents, and optionally delete it</p> <h2>SYNOPSIS</h2>
<pre><code>shred [OPTION]... FILE...</code></pre><h2>DESCRIPTION</h2>
<p>Overwrite the specified FILE(s) repeatedly, in order to make it harder for even very expensive hardware probing to recover the data.</p>
<p>If FILE is -, shred standard output.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-f, --force</b></dt> 
<dd>change permissions to allow writing if necessary</dd> 
<dt><b>-n, --iterations=N</b></dt> 
<dd>overwrite N times instead of the default (3)</dd> 
<dt><b>--random-source=FILE</b></dt> 
<dd>get random bytes from FILE</dd> 
<dt><b>-s, --size=N</b></dt> 
<dd>shred this many bytes (suffixes like K, M, G accepted)</dd> 
<dt><b>-u</b></dt> 
<dd>deallocate and remove file after overwriting</dd> 
<dt><b>--remove[=HOW]</b></dt> 
<dd>like <b>-u</b> but give control on HOW to delete; See below</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>show details of data and metadata operations performed</dd> 
<dt><b>-x, --exact</b></dt> 
<dd>do not round file sizes up to the next full block; this is the default for non-regular files</dd> 
<dt><b>-z, --zero</b></dt> 
<dd>add a final overwrite with zeros to hide shredding</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>Delete FILE(s) if <b>--remove</b> (<b>-u</b>) is specified. The default is not to remove the files because it is common to operate on device files like <i>/dev/hda</i>, and those files usually should not be removed. The optional HOW parameter indicates how to remove a directory entry: 'unlink' =&gt; use a standard unlink call. 'wipe' =&gt; also first obfuscate bytes in the name. 'wipesync' =&gt; also sync each obfuscated byte to the device. The default mode is 'wipesync', but note it can be expensive.</p>
<p>CAUTION: shred assumes the file system and hardware overwrite data in place. Although this is common, many platforms operate otherwise. Also, backups and mirrors may contain unremovable copies that will let a shredded file be recovered later. See the GNU coreutils manual for details.</p> <h2>AUTHOR</h2>
<p>Written by Colin Plumb.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/shred&gt; <br/> or available locally via: info '(coreutils) shred invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
