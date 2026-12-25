---

title: "libtoolize(1)"
name: "libtoolize"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libtoolize/"
description: "libtoolize – Prepare a package to use libtool"
---

<p>libtoolize – Prepare a package to use libtool</p> <h2>SYNOPSIS</h2>
<pre><code>libtoolize [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>Prepare a package to use libtool.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--copy</b></dt> 
<dd>copy files rather than symlinking them</dd> 
<dt><b>--debug</b></dt> 
<dd>enable verbose shell tracing</dd> 
<dt><b>-n</b>, <b>--dry-run</b></dt> 
<dd>print commands rather than running them</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>replace existing files</dd> 
<dt><b>-i</b>, <b>--install</b></dt> 
<dd>copy missing auxiliary files</dd> 
<dt><b>--ltdl</b>[=<i>DIR</i>]</dt> 
<dd>install libltdl sources [default: libltdl]</dd> 
<dt><b>--no-warnings</b></dt> 
<dd>equivalent to '-Wnone'</dd> 
<dt><b>--nonrecursive</b></dt> 
<dd>prepare ltdl for non-recursive make</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>work silently</dd> 
<dt><b>--recursive</b></dt> 
<dd>prepare ltdl for recursive make</dd> 
<dt><b>--subproject</b></dt> 
<dd>prepare ltdl to configure and build independently</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbosely report processing</dd> 
<dt><b>--version</b></dt> 
<dd>print version information and exit</dd> 
<dt><b>-W</b>, <b>--warnings</b>=<i>CATEGORY</i></dt> 
<dd>report the warnings falling in CATEGORY [all]</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print short or long help message</dd>
</dl> <h3>Warning categories include:</h3>
<dl> 
<dt>'all'</dt> 
<dd>show all warnings</dd> 
<dt>'none'</dt> 
<dd>turn off all the warnings</dd> 
<dt>'error'</dt> 
<dd>warnings are treated as fatal errors</dd> 
<dt>'environment'</dt> 
<dd>show warnings about LIBTOOLIZE_OPTIONS content</dd> 
<dt>'file'</dt> 
<dd>show warnings about file copying and linking</dd>
</dl>
<p>The following space or comma delimited options can be passed to libtoolize via the environment variable LIBTOOLIZE_OPTIONS, unknown environment options are ignored:</p>
<dl> 
<dt><b>--debug</b></dt> 
<dd>enable verbose shell tracing</dd> 
<dt><b>--no-warnings</b></dt> 
<dd>don't display warning messages</dd> 
<dt><b>--quiet</b></dt> 
<dd>work silently</dd> 
<dt><b>--verbose</b></dt> 
<dd>verbosely report processing</dd>
</dl>
<p>You must 'cd' to the top directory of your package before you run 'libtoolize'.</p>
<p>When reporting a bug, please describe a test case to reproduce it and include the following information:</p>
<dl> 
<dt>host-triplet:</dt> 
<dd>x86_64-pc-linux-gnu</dd> 
<dt>version:</dt> 
<dd>libtoolize (GNU libtool) 2.5.4 Debian-2.5.4-11</dd> 
<dt>automake:</dt> 
<dd>automake (GNU automake) 1.18.1</dd> 
<dt>autoconf:</dt> 
<dd>autoconf (GNU Autoconf) 2.72</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Gary V. Vaughan &lt;gary@gnu.org&gt;, 2003</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-libtool@gnu.org&gt;. <br/> GNU libtool home page: &lt;https://www.gnu.org/software/libtool/&gt;. <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 Free Software Foundation, Inc. License GPLv2+: GNU GPL version 2 or later &lt;https://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtoolize</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtoolize</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtoolize</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
