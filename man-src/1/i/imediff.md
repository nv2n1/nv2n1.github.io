---
title: "imediff(1)"
name: "imediff"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imediff/"
description: "imediff – An interactive fullscreen merge tool for 2 or 3 files"
---

<p>imediff – An interactive fullscreen merge tool for 2 or 3 files</p> <h2>SYNOPSIS</h2>
<pre><code>imediff [-h] [-v] [-abcdfg] [-o OUTPUT] [-m] [-n] [-s] [-t] [-l] [-...] {file_a} {file_b} [file_c]</code></pre><h2>DESCRIPTION</h2>
<p>Merge two (slightly different) files with an optional common base file interactively with a user friendly fullscreen interface in the full screen text terminal mode.</p>
<p>For diff2 case, these files are:</p>

<p>•<i>file_a</i> == <i>OLDER</i></p>

<p>•<i>file_b</i> == <i>NEWER</i></p>
<p>For diff3 case, these files are:</p>

<p>•<i>file_a</i> == <i>MYFILE</i></p>

<p>•<i>file_b</i> == <i>OLDFILE</i> (base file)</p>

<p>•<i>file_c</i> == <i>YOURFILE</i></p>
<p><b>imediff</b> shows the differences of given two files (in color if the terminal supports them), lets you scroll the file and toggle changes between older and newer version for each chunk of difference. You can also select line diff and character wdiff mode for display. If you wish to make manual changes, you can edit each chunk with editor. The result of merge operation is saved in <i>OUTPUT</i>. If this is missing, STDERR is used.</p>
<p>Additionally, you can customize your choice of editor via <i>$EDITOR</i> or ~/.imediff. The default editor is <b>/usr/bin/editor</b>.</p>
<p>Removed lines are shown in reversed '???' as a placeholder, so you see that and you can select them. While it takes one line on display, it is naturally not saved into the output file.</p>
<p>To see the key binding, hit h in the main <b>imediff</b> screen.</p>
<p>To see the tutorial, hit H in the main <b>imediff</b> screen or simply start the <b>imediff</b> command without arguments.</p>
<p>The program exits with status 0 if the changes were saved, 1 if the merging was aborted and 2 if the parameters were invalid.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Show summary of options and exit.</p>
<p><b>-a</b></p>
<p>Start with all chunks to use <i>file_a</i>.</p>
<p><b>-b</b></p>
<p>Start with all chunks to use <i>file_b</i>.</p>
<p><b>-c</b></p>
<p>Start with all chunks to use <i>file_c</i> (only for diff3).</p>
<p><b>-d</b></p>
<p>Start with all chunks to use diff.</p>
<p><b>-f</b></p>
<p>Start with all chunks to use wdiff.</p>
<p><b>-g</b></p>
<p>Start with good merge mode. (only for diff3)</p>
<p><b>-o </b><b></b><i>OUTPUT</i>, <b>--output=</b><b></b><i>file_output</i></p>
<p>Write output to a given file. If this is missing, STDERR is used.</p>
<p><b>-l</b>, <b>--force-logging</b></p>
<p>Force LOGFILE=&quot;imediff.log&quot; and LOGLEVEL=&quot;INFO&quot;.</p>
<p><b>-n</b>, <b>--non-interactive</b></p>
<p>Use non-interactive CLI instead of normal TUI.</p>
<p><b>-s</b>, <b>--sloppy</b></p>
<p>Allow one to save unresolved contents.</p>
<p><b>-t</b>, <b>--template</b></p>
<p>Create a template configuration file ~/.imediff .</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Show version and license.</p>
<p><b>-...</b></p>
<p>For other options, see the tutorial by starting &quot;imediff&quot; without any arguments.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sdiff/">sdiff</a>(1), <a href="/docs/linux/man/1-diff/">diff</a>(1), <a href="/docs/linux/man/1-merge/">merge</a>(1), <a href="/docs/linux/man/1-diff3/">diff3</a>(1).</p> <h2>COPYRIGHT</h2>
<p>This manual page as well as the program itself was written by Jarno Elonen &lt;elonen@iki.fi&gt; and Osamu Aoki &lt;osamu@debian.org&gt;. Unlike the program itself, which is licensed under the GNU General Public License (GPL) version 2 (or any later version, at your option), this document has been placed into the Public Domain.</p> <h2>AUTHORS</h2>
<p><b>Jarno Elonen</b> &lt;elonen@iki.fi&gt;</p>
<p>Original author for 2 file merge in python2</p>
<p><b>Osamu Aoki</b> &lt;osamu@debian.org&gt;</p>
<p>Rewrite author for 2 and 3 file merge in python3</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2018-2025 Jarno Elonen &lt;elonen@iki.fi&gt;, Osamu Aoki &lt;osamu@debian.org&gt;</p>
