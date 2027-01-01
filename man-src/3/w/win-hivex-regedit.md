---
title: "Win::Hivex::Regedit(3)"
name: "win-hivex-regedit"
section: "3"
letter: "w"
url: "/docs/linux/man/3-win-hivex-regedit/"
description: "Win::Hivex::Regedit – Helper for reading and writing regedit format files"
---

<p>Win::Hivex::Regedit – Helper for reading and writing regedit format files</p> <h2>SYNOPSIS</h2>
<pre><code> use Win::Hivex;
 use Win::Hivex::Regedit qw(reg_import reg_export);
 $h = Win::Hivex-&gt;open ('SOFTWARE', write =&gt; 1);
 open FILE, "updates.reg";
 reg_import (\*FILE, $h);
 $h-&gt;commit (undef);
 reg_export ($h, "\\Microsoft\\Windows NT\\CurrentVersion", \*OUTFILE,
    prefix =&gt; "HKEY_LOCAL_MACHINE\\SOFTWARE");</code></pre><h2>DESCRIPTION</h2>
<p>Win::Hivex::Regedit is a helper library for reading and writing the Windows regedit (or &quot;.REG&quot;) file format. This is the textual format that is commonly used on Windows for distributing groups of Windows Registry changes, and this format is read and written by the proprietary &quot;reg.exe&quot; and &quot;regedit.exe&quot; programs supplied with Windows. It is <i>not</i> the same as the binary &quot;hive&quot; format which the hivex library itself can read and write. Note that the regedit format is not well-specified, and hence deviations can occur between what the Windows program can read/write and what we can read/write. (Please file bugs for any deviations found).</p>
<p>Win::Hivex::Regedit is the low-level Perl library. There is also a command line tool for combining hive files and reg files (<b><a href="/docs/linux/man/1-hivexregedit/">hivexregedit</a></b>(1)). If you have a Windows virtual machine that you need to merge regedit-format changes into, use the high-level <b><a href="/docs/linux/man/1-virt-win-reg/">virt-win-reg</a></b>(1) tool (part of libguestfs tools).</p> <h3>FUNCTIONS</h3> <h3>reg_import</h3>
<pre> reg_import ($fh, ($h|$map), [encoding =&gt; &quot;UTF-16LE&quot;]);
</pre>
<p>This function imports the registry keys from file handle $fh either into the hive $h or via a map function.</p>
<p>The hive handle $h must have been opened for writing, ie. using the &quot;write =&gt; 1&quot; flag to &quot;Win::Hivex-&gt;open&quot;.</p>
<p>In the binary hive file, the first part of the key name (eg. &quot;HKEY_LOCAL_MACHINE\SOFTWARE&quot;) is not stored. You just have to know (somehow) that this maps to the &quot;SOFTWARE&quot; hive. Therefore if you are given a file containing a mixture of keys that have to be added to different hives, you have to have a way to map these to the hive handles. This is outside the scope of the hivex library, but if the second argument is a CODEREF (ie. reference to a function) then this $map function is called on each key name:</p>

<pre> map ($keyname)
 ==&gt; ($h, $keyname)
</pre>
<p>As shown, the function should return a pair, hive handle, and the true key name (with the prefix stripped off). For example:</p>

<pre> sub map {
   if ($_[0] =~ /^HKEY_LOCAL_MACHINE\\SOFTWARE(.*)/i) {
     return ($software_h, $1);
   } else ...
 }
</pre>
<p>&quot;encoding&quot; is the encoding used by default for strings. If not specified, this defaults to &quot;UTF-16LE&quot;, however we highly advise you to specify it. See &quot;ENCODING STRINGS&quot; below.</p>
<p>As with the regedit program, we merge the new registry keys with existing ones, and new node values with old ones. You can use the &quot;-&quot; (minus) character to delete individual keys and values. This is explained in detail in the Wikipedia page on the Windows Registry.</p>
<p>Remember you need to call &quot;$h-&gt;commit (undef)&quot; on the hivex handle before any changes are written to the hive file. See &quot;WRITING TO HIVE FILES&quot; in <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3).</p> <h3>reg_export</h3>
<pre> reg_export ($h, $key, $fh,
             [prefix =&gt; $prefix],
             [unsafe_printable_strings =&gt; 1]);
</pre>
<p>This function exports the registry keys starting at the root $key and recursively downwards into the file handle $fh.</p>
<p>$key is a case-insensitive path of the node to start from, relative to the root of the hive. It is an error if this path does not exist. Path elements should be separated by backslash characters.</p>
<p>$prefix is prefixed to each key name. The usual use for this is to make key names appear as they would on Windows. For example the key &quot;\Foo&quot; in the SOFTWARE Registry, with $prefix &quot;HKEY_LOCAL_MACHINE\SOFTWARE&quot;, would be written as:</p>

<pre> [HKEY_LOCAL_MACHINE\SOFTWARE\Foo]
 &quot;Key 1&quot;=...
 &quot;Key 2&quot;=...
</pre>
<p>If &quot;unsafe_printable_strings&quot; is not given or is false, then the output is written as pure 7 bit ASCII, with line endings which are the default for the local host. Strings are always encoded as hex bytes. This is safe because it preserves the original content and encoding of strings. See &quot;ENCODING STRINGS&quot; below.</p>
<p>If &quot;unsafe_printable_strings&quot; is true, then strings are assumed to be UTF-16LE and are converted to UTF-8 for output. The final zero codepoint in the string is removed if there is one. This is unsafe because it does not preserve the fidelity of the strings in the Registry and because the content type of strings is not always UTF-16LE. However it is useful if you just want to display strings for quick hacking and debugging.</p>
<p>You may need to convert the file's encoding using <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1) and line endings using <b><a href="/docs/linux/man/1-unix2dos/">unix2dos</a></b>(1) if sending to a Windows user.</p>
<p>Nodes and keys are sorted alphabetically in the output.</p>
<p>This function does <i>not</i> print a header. The real regedit program will print a header like:</p>

<pre> Windows Registry Editor Version 5.00
</pre>
<p>followed by a blank line. (Other headers are possible, see the Wikipedia page on the Windows Registry). If you want a header, you need to write it out yourself.</p> <h3>reg_export_node</h3>
<pre> reg_export_node ($h, $node, $fh, ...);
</pre>
<p>This is exactly the same as &quot;reg_export&quot; except that instead of specifying the path to a key as a string, you pass a hivex library $node handle.</p> <h2>ENCODING STRINGS</h2>
<p>The situation with encoding strings in the Registry on Windows is very confused. There are two main encodings that you would find in the binary (hive) file, 7 bit ASCII and UTF-16LE. (Other encodings are possible, it's also possible to have arbitrary binary data incorrectly marked with a string type).</p>
<p>The hive file itself doesn't contain any indication of string encoding. Windows probably guesses the encoding.</p>
<p>We think that regedit probably either guesses which encoding to use based on the file encoding, or else has different defaults for different versions of Windows. Neither choice is appropriate for a tool used in a real operating system.</p>
<p>When using &quot;reg_import&quot;, you should specify the default encoding for strings using the &quot;encoding&quot; parameter. If not specified, it defaults to UTF-16LE.</p>
<p>The file itself that is imported should be in the local encoding for files (usually UTF-8 on modern Linux systems). This means if you receive a regedit file from a Windows system, you may sometimes have to reencode it:</p>

<pre> iconv -f utf-16le -t utf-8 &lt; input.reg | dos2unix &gt; output.reg
</pre>
<p>When writing regedit files (&quot;reg_export&quot;) we bypass this madness completely. <i>All</i> strings (even pure ASCII) are written as hex bytes so there is no doubt about how they should be encoded when they are read back in.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2011 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>Please see the file COPYING.LIB for the full license.</p> <h2>SEE ALSO</h2>
<p><b>Win::Hivex</b>(3), <b><a href="/docs/linux/man/1-hivexregedit/">hivexregedit</a></b>(1), <b><a href="/docs/linux/man/1-virt-win-reg/">virt-win-reg</a></b>(1), <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1), <b><a href="/docs/linux/man/1-dos2unix/">dos2unix</a></b>(1), <b><a href="/docs/linux/man/1-unix2dos/">unix2dos</a></b>(1), <b><a href="/docs/linux/man/3-hivex/">hivex</a></b>(3), <b><a href="/docs/linux/man/1-hivexsh/">hivexsh</a></b>(1), &lt;http://libguestfs.org&gt;, <b>Sys::Guestfs</b>(3).</p>
