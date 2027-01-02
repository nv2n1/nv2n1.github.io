---
title: "q4wine-cli(1)"
name: "q4wine-cli"
section: "1"
letter: "q"
url: "/docs/linux/man/1-q4wine-cli/"
description: "q4wine-cli – console utility for wine applications and prefixes management."
---

<p>q4wine-cli – console utility for wine applications and prefixes management.</p> <h2>SYNOPSIS</h2>
<pre><code>q4wine-cli [KEY] ...
q4wine-cli -p &lt;prefix_name&gt; [-d &lt;dir_name&gt;] -i &lt;icon_name&gt;
q4wine-cli -p &lt;prefix_name&gt; -b &lt;windows_binary_path&gt; [args]</code></pre><h2>DESCRIPTION</h2>
<p>q4wine-cli is part of the Q4Wine project. It provides a console interface to the Q4Wine database and its core functions.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-ps, --procs</b></dt> 
<dd>output Wine process list for current prefix or for all prefixes and exit</dd> 
<dt><b>-p, --prefix</b></dt> 
<dd>sets the current prefix name</dd> 
<dt><b>-d, --dir</b></dt> 
<dd>sets the current directory name</dd> 
<dt><b>-i, --icon</b></dt> 
<dd>sets the current icon name</dd> 
<dt><b>-cd, --cdimage</b></dt> 
<dd>sets the cd image name</dd> 
<dt><b>-b, --binary</b></dt> 
<dd>sets the path to Windows binary for execute with current prefix settings</dd> 
<dt><b>-k, --kill</b></dt> 
<dd>sends -9 term signal to current prefix process or for all prefixes processes</dd> 
<dt><b>-pl, --prefixlist</b></dt> 
<dd>output all existing prefix names and exit</dd> 
<dt><b>-dl, --dirlist</b></dt> 
<dd>output all existing dir names for current prefix and exit</dd> 
<dt><b>-il, --iconlist</b></dt> 
<dd>output all existing icon names for current prefix/directory and exit</dd> 
<dt><b>-cl, --cdlist</b></dt> 
<dd>output list of all cd images and exit</dd> 
<dt><b>-ml, --mountlist</b></dt> 
<dd>output all mounted media for current prefix or all prefixes and exit</dd> 
<dt><b>-m, --mount</b></dt> 
<dd>mount a cd image or drive for current prefix and exit</dd> 
<dt><b>-u, --umount</b></dt> 
<dd>umount a cd image or drive for current prefix and exit</dd> 
<dt><b>-h, --help</b></dt> 
<dd>display help and exit</dd> 
<dt><b>-v, --version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>0</b> if OK or <b>-1</b> if serious troubles</p> <h2>FILES</h2>
<dl> 
<dt><i>/usr/bin/q4wine</i></dt> 
<dd>The <b>Q4Wine</b> main gui program</dd> 
<dt><i>/usr/bin/q4wine-cli</i></dt> 
<dd>The <b>Q4Wine</b> command line interface program</dd> 
<dt><i>/usr/bin/q4wine-helper</i></dt> 
<dd>The <b>Q4Wine</b> runner helper program</dd> 
<dt><i>/usr/lib/q4wine</i></dt> 
<dd>Directory containing <b>Q4Wine's</b> shared libraries</dd> 
<dt><i>$HOME/.config/q4wine</i></dt> 
<dd>Directory containing Q4Wine config, icons, database and temporary files.  </dd>
</dl> <h2>AUTHORS</h2> <h3>Thanks to all:</h3>
<p>Q4Wine is available thanks to the work of many to all people, who was involved in the development process, testing, bugreporting, packaging or translation creation. For a full listing of the authors, please see the file <b>AUTHORS</b> in the top-level directory of the source distribution.</p>
 <h3>Active developers:</h3>
<dl> 
<dt>Oleksii S. Malakhov (brezerk) &lt;<b>brezerk at gmail.com</b>&gt;</dt> 
<dd>Project maintainer, lead developer, web site designer and developer, project documentation, support, etc. ;)  </dd> 
<dt>Sergey Skrypnic (opium) &lt;<b>opium@jabber.com.ua</b>&gt;</dt> 
<dd>Website developer, hosting administration  </dd>
</dl> <h3>Inactive developers:</h3>
<dl> 
<dt>Pavel Zinin (pashazz) &lt;<b>pzinin at gmail.com</b>&gt;</dt> 
<dd>Winetricks plugin developer  </dd> 
<dt>Dmitry Marakasov (amdmi3) &lt;<b>amdmi3 at amdmi3.ru</b>&gt;</dt> 
<dd>FreeBSD support fixes  </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Q4Wine can be distributed under the terms of the GPLv3 license. A copy of the license is in the file <b>LICENSE</b> in the top-level directory of the source distribution.</p>
 <h2>AVAILABILITY</h2>
<p>The most recent <b>public</b> version of wine can be downloaded from <i>https://q4wine.brezblock.org.ua/download/</i></p>
<p>The latest snapshot of the code may be obtained via <b>GIT</b> for information on how to do this, please see <i>https://q4wine.brezblock.org.ua/download/#git</i></p>
<p>Q4Wine, development headquarters, is at <i>https://q4wine.brezblock.org.ua</i> This website contains a great deal of information about Q4Wine.</p>
 <h2>BUGS</h2>
<p>If you find a bug in Q4Wine please report it to &lt;<b>brezerk at gmail.com</b>&gt; or directly to Q4Wine bug tracker <i>https://sourceforge.net/projects/q4wine/</i></p> <h2>SEE ALSO</h2>
<p><b>q4wine</b>(1), <b>q4wine-helper</b>(1), <b><a href="/docs/linux/man/1-wine/">wine</a></b>(1), <b><a href="/docs/linux/man/1-wineserver/">wineserver</a></b>(1)</p>
