---
title: "wrap-and-sort(1)"
name: "wrap-and-sort"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wrap-and-sort/"
description: "wrap-and-sort – wrap long lines and sort items in Debian packaging files"
---

<p>wrap-and-sort – wrap long lines and sort items in Debian packaging files</p> <h2>SYNOPSIS</h2>
<pre><code>wrap-and-sort [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>wrap-and-sort</b> wraps the package lists in Debian control files. By default the lists will only split into multiple lines if the entries are longer than the maximum line length limit of 79 characters. <b>wrap-and-sort</b> sorts the package lists in Debian control files and all <i>.dirs</i>, <i>.docs</i>, <i>.examples</i>, <i>.info</i>, <i>.install</i>, <i>.links</i>, <i>.maintscript</i>, and <i>.manpages</i> files. Beside that <b>wrap-and-sort</b> removes trailing spaces in these files.</p>
<p>This script should be run in the root of a Debian package tree. It searches for <i>control</i>, <i>control*.in</i>, <i>copyright</i>, <i>copyright.in</i>, <i>install</i>, and <i>*.install</i> in the <i>debian</i> directory.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message and exit. Will also print the default values for the options below.</dd> 
<dt><b>-a</b>, <b>--[no-]wrap-always</b></dt> 
<dd>Wrap all package lists in the Debian <i>control</i> file even if they do not exceed the line length limit and could fit in one line.</dd> 
<dt><b>-s</b>, <b>--[no-]short-indent</b></dt> 
<dd>Indent wrapped lines by a single space, instead of in-line with the field name.</dd> 
<dt><b>-b</b>, <b>--[no-]sort-binary-packages</b></dt> 
<dd>Sort binary package paragraphs by name.</dd> 
<dt><b>-k</b>, <b>--[no-]keep-first</b></dt> 
<dd>When sorting binary package paragraphs, leave the first one at the top. <p>Unqualified <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7) configuration files are applied to the first package.</p> </dd> 
<dt><b>-n</b>, <b>--[no-]cleanup</b></dt> 
<dd>Remove trailing whitespaces.</dd> 
<dt><b>-t</b>, <b>--[no-]trailing-comma</b></dt> 
<dd>Add a trailing comma at the end of the sorted fields. This minimizes future differences in the VCS commits when additional dependencies are appended or removed.</dd> 
<dt><b>-d </b><i>path</i>, <b>--debian-directory=</b><i>path</i></dt> 
<dd>Location of the <i>debian</i> directory (default: <i>./debian</i>).</dd> 
<dt><b>-f </b><i>file</i>, <b>--file=</b><i>file</i></dt> 
<dd>Wrap and sort only the specified <i>file</i>. You can specify this parameter multiple times. All supported files will be processed if no files are specified.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print all files that are touched.</dd> 
<dt><b>--max-line-length=</b><i>max_line_length</i></dt> 
<dd>Set the maximum allowed line length. Package lists in the Debian <i>control</i> file that exceed this length limit will be wrapped. <p>The default maximum line length is 79 characters.</p> </dd> 
<dt><b>-N</b>, <b>--dry-run</b></dt> 
<dd>Do not modify any file, instead only print the files that would be modified.  </dd> 
<dt><b>--experimental-rts-parser</b></dt> 
<dd>Temporary option accepted for compatibility with an experiment. It no longer does anything. Please remove any use of it.  </dd>
</dl> <h2>AUTHORS</h2>
<p><b>wrap-and-sort</b> and this manpage have been written by Benjamin Drung &lt;bdrung@debian.org&gt;.</p>
<p>Both are released under the ISC license.</p>
