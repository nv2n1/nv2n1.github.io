---
title: "file-rename(1)"
name: "file-rename"
section: "1"
letter: "f"
url: "/docs/linux/man/1-file-rename/"
description: "file-rename – renames multiple files"
---

<p>file-rename – renames multiple files</p> <h2>SYNOPSIS</h2>
<pre><code>file-rename [ -h|-m|-V ] [ -v ] [ -0 ] [ -n ] [ -f ] [ -d ] [ -u [enc]] [ -e|-E perlexpr]*|perlexpr [ files ]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;file-rename&quot; renames the filenames supplied according to the rule specified as the first argument. The <i>perlexpr</i> argument is a Perl expression which is expected to modify the $_ string in Perl for at least some of the filenames specified. If a given filename is not modified by the expression, it will not be renamed. If no filenames are given on the command line, filenames will be read via standard input.</p> <h3>Examples (Larry Wall, 1992)</h3>
<p>For example, to rename all files matching &quot;*.bak&quot; to strip the extension, you might say</p>

<pre>        file-rename -- 's/\.bak$//' *.bak
</pre>
<p>To translate uppercase names to lower, you'd use</p>

<pre>        file-rename 'y/A-Z/a-z/' ./*
</pre>
<p>Examples rewritten to avoid globs which could inject options.</p> <h3>More examples (2020)</h3>
<p>You can also use rename to move files between directories, possibly at the same time as making other changes (but see <b>--filename</b>)</p>

<pre>        file-rename 'y/A-Z/a-z/;s/^/my_new_dir\//' ./*.*
</pre>
<p>You can also write the statements separately (see <b>-e</b>/<b>-E</b>)</p>

<pre>        file-rename -E 'y/A-Z/a-z/' -E 's/^/my_new_dir\//' -- *.*
</pre>
<p>You can use the predefined variables &quot;$a, $b&quot; in the code; for instance to create sequences of numbers</p>

<pre>    rename -e '$a++;s/\w+/file_$a/' -- *.*
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose: print names of files successfully renamed.</dd> 
<dt><b>-0</b>, <b>--null</b></dt> 
<dd>Use \0 as record separator when reading from STDIN.</dd> 
<dt><b>-n</b>, <b>--nono</b></dt> 
<dd>No action: print names of files to be renamed, but don't rename.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Over write: allow existing files to be over-written.</dd> 
<dt><b>--path</b>, <b>--fullpath</b></dt> 
<dd>Rename full path: including any directory component. DEFAULT</dd> 
<dt><b>-d</b>, <b>--filename</b>, <b>--nopath</b>, <b>--nofullpath</b></dt> 
<dd>Do not rename directory: only rename filename component of path.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Help: print SYNOPSIS and OPTIONS.</dd> 
<dt><b>-m</b>, <b>--man</b></dt> 
<dd>Manual: print manual page.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Version: show version number.</dd> 
<dt><b>-u</b>, <b>--unicode</b> [<i>encoding</i>]</dt> 
<dd>Treat filenames as perl (unicode) strings when running the user-supplied code. <p>Decode/encode filenames using <i>encoding</i>, if present.</p> <p><i>encoding</i> is optional: if omitted, the next argument should be an option starting with '-', for instance <b>-e</b>.</p> </dd> 
<dt><b>-e</b></dt> 
<dd>Expression: code to act on files name. <p>May be repeated to build up code (like &quot;perl -e&quot;). If no <b>-e</b>, the first argument is used as code.</p> </dd> 
<dt><b>-E</b></dt> 
<dd>Statement: code to act on files name, as <b>-e</b> but terminated by ';'.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>No environment variables are used.</p> <h2>AUTHOR</h2>
<p>Larry Wall</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mv/">mv</a></b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>DIAGNOSTICS</h2>
<p>If you give an invalid Perl expression you'll get a syntax error.</p> <h2>BUGS</h2>
<p>The original &quot;rename&quot; did not check for the existence of target filenames, so had to be used with care.</p>
