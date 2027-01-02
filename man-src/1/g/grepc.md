---
title: "grepc(1)"
name: "grepc"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grepc/"
description: "grepc – find declarations, definitions, and uses in source code"
---

<p>grepc – find declarations, definitions, and uses in source code</p> <h2>SYNOPSIS</h2>
<pre><code>grepc [option ...] pattern [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>grepc</b>(1) searches for declarations, definitions, and/or uses of <i>pattern</i> in each source <i>file</i>.</p>
<p><i>pattern</i> is a PCRE pattern. It normally represents an identifier, and word boundaries are implicitly added to it in most cases.</p>
<p>If no <i>file</i> is given, this program reads standard input. Otherwise, it reads all files specified, and searches under any specified directories, recursively, without following symbolic links.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b><i> n</i></dt> 
<dd>Print <i>n</i> lines of trailing context after a match.</dd> 
<dt><b>-B</b><i> n</i></dt> 
<dd>Print <i>n</i> lines of leading context before a match.</dd> 
<dt><b>-C</b><i> n</i></dt> 
<dd>Print <i>n</i> lines of context surrounding a match.</dd> 
<dt><b>-c</b></dt> 
<dd>Do not print matches, and instead print a count of them.</dd> 
<dt><b>-h</b></dt> 
<dd>Suppress the prefixing of file names on output.</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore case distinctions in <i>pattern</i>.</dd> 
<dt><b>-l</b></dt> 
<dd>Suppress normal output; instead print the name of each input file from which output would normally have been printed. Each file is only printed once.</dd> 
<dt><b>-m</b><i> n</i></dt> 
<dd>Stop processing after finding <i>n</i> matches.</dd> 
<dt><b>-n</b></dt> 
<dd>Prefix each line of output with the 1-based line number within its input file.</dd> 
<dt><b>-t</b><i> type</i></dt> 
<dd>Restrict the search to a specific <i>type</i> of code. This option can be passed multiple times to search for various types of code. The acceptable values depend on the driver used for the language. See <b>grepc_c</b>(1), which is the default driver.</dd>
</dl> <h2>CAVEATS</h2> <h3>Crashes</h3>
<p>In some cases, internal calls to <b><a href="/docs/linux/man/1-pcre2grep/">pcre2grep</a></b>(1) may fail after consuming too much resources. To solve that, use <b>-t</b> to restrict the types of code of your search.</p> <h3>Seekable files</h3>
<p>Files specified in the command line must be seekable and able to be opened twice. If you need to read a non-seekable file, redirect it to the standard input.</p> <h2>EXAMPLES</h2>
<pre>alx@devuan:/usr/lib/gcc$<b> grepc -n alignof .</b>;
./x86_64-linux-gnu/15/include/stdalign.h:33:#define alignof _Alignof
</pre> <h2>SEE ALSO</h2>
<p><b>grepc_c</b>(1), <b><a href="/docs/linux/man/1-pcre2grep/">pcre2grep</a></b>(1), <b><a href="/docs/linux/man/3-pcre2syntax/">pcre2syntax</a></b>(3), <b><a href="/docs/linux/man/3-pcre2pattern/">pcre2pattern</a></b>(3)</p>
