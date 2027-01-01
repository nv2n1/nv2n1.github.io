---

title: "libtool(1)"
name: "libtool"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libtool/"
description: "libtool – Provide generalized library-building support services"
---

<p>libtool – Provide generalized library-building support services</p> <h2>SYNOPSIS</h2>
<pre><code>libtool [OPTION]... [MODE-ARG]...</code></pre><h2>DESCRIPTION</h2>
<p>Provide generalized library-building support services.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--config</b></dt> 
<dd>show all configuration variables</dd> 
<dt><b>--debug</b></dt> 
<dd>enable verbose shell tracing</dd> 
<dt><b>-n</b>, <b>--dry-run</b></dt> 
<dd>display commands without modifying any files</dd> 
<dt><b>--features</b></dt> 
<dd>display basic configuration information</dd> 
<dt><b>--finish</b></dt> 
<dd>use operation '--mode=finish'</dd> 
<dt><b>--mode</b>=<i>MODE</i></dt> 
<dd>use operation mode MODE</dd> 
<dt><b>--no-finish</b></dt> 
<dd>don't update shared library cache</dd> 
<dt><b>--no-quiet</b>, <b>--no-silent</b></dt> 
<dd>print default informational messages</dd> 
<dt><b>--no-warnings</b></dt> 
<dd>equivalent to '-Wnone'</dd> 
<dt><b>--preserve-dup-deps</b></dt> 
<dd>don't remove duplicate dependency libraries</dd> 
<dt><b>--quiet</b>, <b>--silent</b></dt> 
<dd>don't print informational messages</dd> 
<dt><b>--reorder-cache</b>=<i>DIRS</i></dt> 
<dd>reorder shared library cache for preferred DIRS</dd> 
<dt><b>--tag</b>=<i>TAG</i></dt> 
<dd>use configuration variables from tag TAG</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print more informational messages than default</dd> 
<dt><b>--version</b></dt> 
<dd>print version information</dd> 
<dt><b>-W</b>, <b>--warnings</b>=<i>CATEGORY</i></dt> 
<dd>report the warnings falling in CATEGORY [all]</dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-all</b></dt> 
<dd>print short, long, or detailed help message</dd>
</dl> <h3>Warning categories include:</h3>
<dl> 
<dt>'all'</dt> 
<dd>show all warnings</dd> 
<dt>'none'</dt> 
<dd>turn off all the warnings</dd> 
<dt>'error'</dt> 
<dd>warnings are treated as fatal errors</dd>
</dl>
<p>MODE must be one of the following:</p>
<dl> 
<dt>clean</dt> 
<dd>remove files from the build directory</dd> 
<dt>compile</dt> 
<dd>compile a source file into a libtool object</dd> 
<dt>execute</dt> 
<dd>automatically set library path, then run a program</dd> 
<dt>finish</dt> 
<dd>complete the installation of libtool libraries</dd> 
<dt>install</dt> 
<dd>install libraries or executables</dd> 
<dt>link</dt> 
<dd>create a library or an executable</dd> 
<dt>uninstall</dt> 
<dd>remove libraries from an installed directory</dd>
</dl>
<p>MODE-ARGS vary depending on the MODE. When passed as first option, '--mode=MODE' may be abbreviated as 'MODE' or a unique abbreviation of that.</p>
<p>GNU libtool home page: &lt;https://www.gnu.org/software/libtool/&gt;.</p>
<p>When reporting a bug, please describe a test case to reproduce it and include the following information:</p>
<dl> 
<dt>host-triplet:</dt> 
<dd>aarch64-unknown-linux-gnu</dd> 
<dt>shell:</dt> 
<dd><i>/bin/bash</i></dd> 
<dt>compiler:</dt> 
<dd>gcc</dd>
<dd>compiler flags: <b>-Wall</b> <b>-g</b> <b>-O2</b> <b>-Werror</b>=<i>implicit-function-declaration</i> <b>-fno-omit-frame-pointer</b> <b>-mno-omit-leaf-frame-pointer</b> <b>-flto</b>=<i>auto</i> <b>-ffat-lto-objects</b> <b>-fstack-protector-strong</b> <b>-fstack-clash-protection</b> <b>-Wformat</b> <b>-Werror</b>=<i>format-security</i> <b>-mbranch-protection</b>=<i>standard</i> <b>-fdebug-prefix-map=</b>/build/libtool-qSfwTz/libtool-2.5.4=/usr/src/libtool-2.5.4-11 linker: <i>/usr/bin/aarch64-linux-gnu-ld</i> (gnu? yes) version: libtool (GNU libtool) 2.5.4 Debian-2.5.4-11 automake: automake (GNU automake) 1.18.1 autoconf: autoconf (GNU Autoconf) 2.72</dd></dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-libtool@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 Free Software Foundation, Inc. License GPLv2+: GNU GPL version 2 or later &lt;https://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
<p>Originally written by Gordon Matzigkeit, 1996 (See AUTHORS for complete contributor listing)</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtool</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtool</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtool</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
