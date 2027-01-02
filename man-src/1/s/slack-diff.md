---
title: "slack-diff(1)"
name: "slack-diff"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slack-diff/"
description: "slack-diff – compare file contents, modes, etc"
---

<p>slack-diff – compare file contents, modes, etc</p> <h2>SYNOPSIS</h2>
<pre><code>slack-diff [OPTION]... FILE1 FILE2</code></pre><h2>DESCRIPTION</h2>
<p>A wrapper for diff that displays file modes and other metadata changes.</p>
<dl> 
<dt><b>-u</b> <b>-U</b> NUM <b>--unified</b>[=<i>NUM</i>]</dt> 
<dd>Tell <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1) to use unified output format.</dd> 
<dt><b>--diff</b> <i>PROG</i></dt> 
<dd>Use this program for diffing, instead of diff.</dd> 
<dt><b>--fakediff</b></dt> 
<dd>Make a fake diff for file modes and other things that are not file contents. Default is on, can be disabled with --nofakediff.</dd> 
<dt><b>-r</b> <b>--recursive</b></dt> 
<dd>Recursively compare any subdirectories found.</dd> 
<dt><b>-N</b> <b>--new-file</b></dt> 
<dd>Treat missing files as empty. Default is on, can be disabled with --nonew-file.</dd> 
<dt><b>--unidirectional-new-file</b></dt> 
<dd>Treat only missing files in the first directory as empty.</dd> 
<dt><b>--from-file</b></dt> 
<dd>Treat arguments as a list of files from which to read filenames to compare, two lines at a time.</dd> 
<dt><b>-0</b> <b>--null</b></dt> 
<dd>Use NULLs instead of newlines as the separator in --from-file mode.</dd> 
<dt><b>--devnullhack</b></dt> 
<dd>You have a version of diff that can't deal with -N when not in recursive mode, so we need to feed it /dev/null instead of the missing file. Default is on, can be disabled with --nodevnullhack.  </dd> 
<dt><b>--version</b></dt> 
<dd>Output version info.</dd> 
<dt><b>--help</b></dt> 
<dd>Output this help.</dd>
</dl>
<p>FILES are `FILE1 FILE2' or `DIR1 DIR2' or `DIR FILE...' or `FILE... DIR'. If <b>--from-file</b> or <b>--to-file</b> is given, there are no restrictions on FILES. If a FILE is `-', read standard input.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-diff/">diff</a></b>(1)</p>
