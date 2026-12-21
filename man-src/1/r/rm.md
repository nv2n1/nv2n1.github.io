---

title: "rm(1)"
name: "rm"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rm/"
description: "rm – remove files or directories"
---

<p>rm – remove files or directories</p> <h2>SYNOPSIS</h2>
<pre><code>rm [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the GNU version of <b>rm</b>. <b>rm</b> removes each specified file. By default, it does not remove directories.</p>
<p>If the <i>-I</i> or <i>--interactive=once</i> option is given, and there are more than three files or the <i>-r</i>, <i>-R</i>, or <i>--recursive</i> are given, then <b>rm</b> prompts the user for whether to proceed with the entire operation. If the response is not affirmative, the entire command is aborted.</p>
<p>Otherwise, if a file is unwritable, standard input is a terminal, and the <i>-f</i> or <i>--force</i> option is not given, or the <i>-i</i> or <i>--interactive=always</i> option is given, <b>rm</b> prompts the user for whether to remove the file. If the response is not affirmative, the file is skipped.</p> <h2>OPTIONS</h2>
<p>Remove (unlink) the FILE(s).</p>
<dl> 
<dt><b>-f, --force</b></dt> 
<dd>ignore nonexistent files and arguments, never prompt</dd> 
<dt><b>-i</b></dt> 
<dd>prompt before every removal</dd> 
<dt><b>-I</b></dt> 
<dd>prompt once before removing more than three files, or when removing recursively; less intrusive than <b>-i</b>, while still giving protection against most mistakes</dd> 
<dt><b>--interactive[=WHEN]</b></dt> 
<dd>prompt according to WHEN: never, once (<b>-I</b>), or always (<b>-i</b>); without WHEN, prompt always</dd> 
<dt><b>--one-file-system</b></dt> 
<dd>when removing a hierarchy recursively, skip any directory that is on a file system different from that of the corresponding command line argument</dd> 
<dt><b>--no-preserve-root</b></dt> 
<dd>do not treat '/' specially</dd> 
<dt><b>--preserve-root[=all]</b></dt> 
<dd>do not remove '/' (default); with 'all', reject any command line argument on a separate device from its parent</dd> 
<dt><b>-r, -R, --recursive</b></dt> 
<dd>remove directories and their contents recursively</dd> 
<dt><b>-d, --dir</b></dt> 
<dd>remove empty directories</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>explain what is being done</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>By default, rm does not remove directories. Use the <b>--recursive</b> (<b>-r</b> or <b>-R</b>) option to remove each listed directory, too, along with all of its contents.</p>
<p>Any attempt to remove a file whose last file name component is '.' or '..' is rejected with a diagnostic.</p>
<p>To remove a file whose name starts with a '-', for example '-foo', use one of these commands:</p>
<dl> 
 
<dd>rm <b>--</b> <b>-foo</b></dd> 
 
<dd>rm ./-foo</dd>
</dl>
<p>If you use rm to remove a file, it might be possible to recover some of its contents, given sufficient expertise and/or time. For greater assurance that the contents are unrecoverable, consider using <b><a href="/docs/linux/man/1-shred/">shred</a></b>(1).</p> <h2>AUTHOR</h2>
<p>Written by Paul Rubin, David MacKenzie, Richard M. Stallman, and Jim Meyering.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-unlink/">unlink</a></b>(1), <b><a href="/docs/linux/man/2-unlink/">unlink</a></b>(2), <b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1), <b><a href="/docs/linux/man/1-shred/">shred</a></b>(1)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/rm&gt; <br/> or available locally via: info '(coreutils) rm invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
