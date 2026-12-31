---

title: "stest(1)"
name: "stest"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stest/"
description: "stest – filter a list of files by properties"
---

<p>stest – filter a list of files by properties</p> <h2>SYNOPSIS</h2>
<pre><code>stest [-abcdefghlpqrsuwx] [-n file] [-o file] [file...]</code></pre><h2>DESCRIPTION</h2>
<p><b>stest</b> takes a list of files and filters by the files' properties, analogous to <i><a href="/docs/linux/man/1-test/">test</a></i>(1). Files which pass all tests are printed to stdout. If no files are given, stest reads files from stdin.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Test hidden files.</dd> 
<dt><b>-b</b></dt> 
<dd>Test that files are block specials.</dd> 
<dt><b>-c</b></dt> 
<dd>Test that files are character specials.</dd> 
<dt><b>-d</b></dt> 
<dd>Test that files are directories.</dd> 
<dt><b>-e</b></dt> 
<dd>Test that files exist.</dd> 
<dt><b>-f</b></dt> 
<dd>Test that files are regular files.</dd> 
<dt><b>-g</b></dt> 
<dd>Test that files have their set-group-ID flag set.</dd> 
<dt><b>-h</b></dt> 
<dd>Test that files are symbolic links.</dd> 
<dt><b>-l</b></dt> 
<dd>Test the contents of a directory given as an argument.</dd> 
<dt><b>-n</b><i> file</i></dt> 
<dd>Test that files are newer than <i>file</i>.</dd> 
<dt><b>-o</b><i> file</i></dt> 
<dd>Test that files are older than <i>file</i>.</dd> 
<dt><b>-p</b></dt> 
<dd>Test that files are named pipes.</dd> 
<dt><b>-q</b></dt> 
<dd>No files are printed, only the exit status is returned.</dd> 
<dt><b>-r</b></dt> 
<dd>Test that files are readable.</dd> 
<dt><b>-s</b></dt> 
<dd>Test that files are not empty.</dd> 
<dt><b>-u</b></dt> 
<dd>Test that files have their set-user-ID flag set.</dd> 
<dt><b>-v</b></dt> 
<dd>Invert the sense of tests, only failing files pass.</dd> 
<dt><b>-w</b></dt> 
<dd>Test that files are writable.</dd> 
<dt><b>-x</b></dt> 
<dd>Test that files are executable.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>At least one file passed all tests.</dd> 
<dt><b>1</b></dt> 
<dd>No files passed all tests.</dd> 
<dt><b>2</b></dt> 
<dd>An error occurred.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-dmenu/">dmenu</a></i>(1), <i><a href="/docs/linux/man/1-test/">test</a></i>(1)</p>
