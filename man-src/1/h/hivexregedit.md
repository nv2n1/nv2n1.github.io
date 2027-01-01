---

title: "hivexregedit(1)"
name: "hivexregedit"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hivexregedit/"
description: "hivexregedit – Merge and export Registry changes from regedit-format files."
---

<p>hivexregedit – Merge and export Registry changes from regedit-format files.</p> <h2>SYNOPSIS</h2>
<pre><code> hivexregedit --merge [--prefix prefix] [--encoding enc] \
         hivefile [regfile]
 hivexregedit --export [--prefix prefix] hivefile key &gt; regfile</code></pre><h2>DESCRIPTION</h2>
<p>Please note hivexregedit is a low-level tool for manipulating hive files directly. To merge or export registry changes to Windows virtual machines it's better to use <b><a href="/docs/linux/man/1-virt-win-reg/">virt-win-reg</a></b>(1).</p>
<p>Given a local binary (&quot;hive&quot;) file, there are two modes. &quot;--merge&quot; imports (merges) changes from a regedit-format file into the hive. It is similar to using the &quot;/s&quot; switch in Windows regedit.exe.</p>
<p>&quot;--export&quot; exports a Registry key (recursively) into the regedit format.</p> <h3>ENCODING</h3>
<p>&quot;hivexregedit&quot; expects that regedit files have already been re-encoded in the local encoding. Usually on Linux hosts, this means UTF-8 with Unix-style line endings. Since Windows regedit files are often in UTF-16LE with Windows-style line endings, you may need to re-encode the whole file before or after processing.</p>
<p>To re-encode a file from Windows format to Linux (before processing it with the &quot;--merge&quot; option), you would do something like this:</p>

<pre> iconv -f utf-16le -t utf-8 &lt; win.reg | dos2unix &gt; linux.reg
</pre>
<p>To go in the opposite direction, after using &quot;--export&quot; and before sending the file to a Windows user, do something like this:</p>

<pre> unix2dos &lt; linux.reg | iconv -f utf-8 -t utf-16le &gt; win.reg
</pre>
<p>For more information about encoding, see <b>Win::Hivex::Regedit</b>(3).</p>
<p>If you are unsure about the current encoding, use the <b><a href="/docs/linux/man/1-file/">file</a></b>(1) command. Recent versions of Windows regedit.exe produce a UTF-16LE file with Windows-style (CRLF) line endings, like this:</p>

<pre> $ file software.reg
 software.reg: Little-endian UTF-16 Unicode text, with very long lines,
 with CRLF line terminators
</pre>
<p>This file would need conversion before you could &quot;--merge&quot; it.</p> <h3>SHELL QUOTING</h3>
<p>Be careful when passing parameters containing &quot;\&quot; (backslash) in the shell. Usually you will have to use 'single quotes' or double backslashes (but not both) to protect them from the shell.</p> <h3>CurrentControlSet etc.</h3>
<p>Registry keys like &quot;CurrentControlSet&quot; don't really exist in the Windows Registry at the level of the hive file, and therefore you cannot modify these.</p>
<p>&quot;CurrentControlSet&quot; is usually an alias for &quot;ControlSet001&quot;. In some circumstances it might refer to another control set. The way to find out is to look at the &quot;HKLM\SYSTEM\Select&quot; key:</p>

<pre> $ hivexregedit --export SYSTEM '\Select'
 [\Select]
 &quot;Current&quot;=dword:00000001
 &quot;Default&quot;=dword:00000001
 &quot;Failed&quot;=dword:00000000
 &quot;LastKnownGood&quot;=dword:00000002
</pre>
<p>&quot;Current&quot; is the one which Windows will choose when it boots.</p>
<p>Similarly, other &quot;Current...&quot; keys in the path may need to be replaced.</p> <h2>EXAMPLE</h2>
<pre> $ virt-cat WindowsGuest /Windows/System32/config/software &gt; software.hive
 $ hivexregedit --export \
     --prefix 'HKEY_LOCAL_MACHINE\SOFTWARE' \
     software.hive '\Microsoft' &gt; ms-keys.reg
 $ hivexregedit --merge system.hive \
     --prefix 'HKEY_LOCAL_MACHINE\SYSTEM' additions.reg
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display help.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable debugging in the hivex library. This is useful for diagnosing bugs and also malformed hive files.</dd> 
<dt><b>--merge</b></dt> 
<dd> <pre> hivexregedit --merge [--prefix prefix] [--encoding enc] \
         hivefile [regfile]
    </pre> <p>Merge &quot;regfile&quot; (a regedit-format text file) into the hive &quot;hivefile&quot;. If &quot;regfile&quot; is omitted, then the program reads from standard input. (Also you can give multiple input files).</p> <p>&quot;--prefix&quot; specifies the Windows Registry prefix. It is almost always necessary to use this when dealing with real hive files.</p> <p>&quot;--encoding&quot; specifies the encoding for unmarked strings in the input. It defaults to &quot;UTF-16LE&quot; which should work for recent versions of Windows. Another possibility is to use &quot;ASCII&quot;.</p> </dd> 
<dt><b>--export</b></dt> 
<dd> <pre> hivexregedit --export [--prefix prefix] hivefile key &gt; regfile
    </pre> <p>&quot;key&quot; is a path within the hive &quot;hivefile&quot;. (The key should not contain any prefix and should be quoted to defend backslashes from the shell). The key is exported, recursively, to standard output in the textual regedit format.</p> <p>&quot;--prefix&quot; specifies the Windows Registry prefix. It is almost always necessary to use this when dealing with real hive files.</p> </dd> 
<dt><b>--prefix</b> prefix</dt> 
<dd>Hive files and Windows Registry key names are indirectly related. For example, inside the software hive, all keys are stored relative to &quot;HKEY_LOCAL_MACHINE\SOFTWARE&quot;. Thus &quot;HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft&quot; appears in the hive file as &quot;\Microsoft&quot;. <p>The hive format itself does not store this prefix, so you have to supply it based on outside knowledge. (<b><a href="/docs/linux/man/1-virt-win-reg/">virt-win-reg</a></b>(1), amongst other things, already knows about this).</p> <p>Usually it is sufficient to pass the parameter &quot;--prefix 'HKEY_LOCAL_MACHINE\SOFTWARE'&quot; or similar when doing merges and exports.</p> </dd> 
<dt><b>--encoding</b> UTF-16LE|ASCII</dt> 
<dd>When merging (only), you may need to specify the encoding for strings to be used in the hive file. This is explained in detail in &quot;ENCODING STRINGS&quot; in <b>Win::Hivex::Regedit</b>(3). <p>The default is to use UTF-16LE, which should work with recent versions of Windows.</p> </dd> 
<dt><b>--unsafe-printable-strings</b></dt> 
<dd>When exporting (only), assume strings are UTF-16LE and print them as strings instead of hex sequences. Remove the final zero codepoint from strings if present. <p>This is unsafe and does not preserve the fidelity of strings in the original hive for various reasons:</p> </dd>
</dl> <ul> <li>Assumes the original encoding is UTF-16LE. ASCII strings and strings in other encodings will be corrupted by this transformation.</li> <li>Assumes that everything which has type 1 or 2 is really a string and that everything else is not a string, but the type field in real hives is not reliable.</li> <li>Loses information about whether a zero codepoint followed the string in the hive or not.</li>
</ul> <p>This all happens because the hive itself contains no information about how strings are encoded (see &quot;ENCODING STRINGS&quot; in <b>Win::Hivex::Regedit</b>(3)).</p>
<p>You should only use this option for quick hacking and debugging of the hive contents, and <i>never</i> use it if the output is going to be passed into another program or stored in another hive.</p> <dl> 
<dt><b>--unsafe</b></dt> 
<dd>Use heuristics to tolerate certain levels of corruption within hives. <p>This is unsafe but may allow to export/merge valid keys/values in an othewise corrupted hive.</p> </dd> 
<dt><b>--max-depth</b> depth</dt> 
<dd>Limits the recursion depth of the export. For example, an export with a max depth of 1 will only include values directly under the specified key/prefix. A max depth of 0 will return no values. <p>Exports include all child keys by default (fully recursive), which may take a while if the registry hive is large / bloated. This behavior can also be achieved by providing a negative max depth.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-virt-win-reg/">virt-win-reg</a></b>(1), <b>Win::Hivex::Regedit</b>(3), <b>Win::Hivex</b>(3), <b><a href="/docs/linux/man/1-hivexsh/">hivexsh</a></b>(1), <b><a href="/docs/linux/man/1-dos2unix/">dos2unix</a></b>(1), <b><a href="/docs/linux/man/1-unix2dos/">unix2dos</a></b>(1), <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1), &lt;http://libguestfs.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Richard W.M. Jones &lt;http://people.redhat.com/~rjones/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010 Red Hat Inc.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
