---
title: "q4wine(1)"
name: "q4wine"
section: "1"
letter: "q"
url: "/docs/linux/man/1-q4wine/"
description: "q4wine – runs GUI utility for Wine applications and prefixes management."
---

<p>q4wine – runs GUI utility for Wine applications and prefixes management.</p> <h2>SYNOPSIS</h2>
<pre><code>q4wine [KEY] ...</code></pre><h2>DESCRIPTION</h2>
<p>Q4Wine is a Qt <i>https://www.qt.io/</i> GUI for W.I.N.E. <i>http://winehq.org/</i> It will help you manage wine prefixes and installed applications.</p> <h3>General features:</h3>
<p>- Can export Qt color theme into wine colors settings. <br/> - Can easy work with different wine versions at same time; <br/> - Integrated Wine AppDB browser; <br/> - Easy creating, deleting and managing prefixes (WINEPREFIX); <br/> - Easy controlling for wine process; <br/> - autostart icons support; <br/> - Easy cd-image use; <br/> - FuseISO\Embedded FuseISO mount profiles; <br/> - You can extract icons from PE files (.exe .dll); <br/> - Easy backup and restore for managed prefixes. <br/> - Winetricks support. <br/> - and more...</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-m, --minimize</b></dt> 
<dd>minimize Q4Wine main window on startup</dd> 
<dt><b>-h, --help</b></dt> 
<dd>display help and exit</dd> 
<dt><b>-v, --version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-b, --binary</b></dt> 
<dd>open run dialog for wine binary to execute wine binary</dd>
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
<p>Q4Wine is available thanks to the work of many to all people, who was involved in development process, testing, bugreporting, packaging or translation creation. For a full listing of the authors, please see the file <b>AUTHORS</b> in the top-level directory of the source distribution.</p>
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
<p>The most recent <b>public</b> version of Wine can be downloaded from <i>https://q4wine.brezblock.org.ua/download/</i></p>
<p>The latest snapshot of the code may be obtained via <b>GIT</b> for information on how to do this, please see <i>https://q4wine.brezblock.org.ua/download/#git</i></p>
<p>Q4Wine, development headquarters, is at <i>https://q4wine.brezblock.org.ua</i> This website contains a great deal of information about Q4Wine.</p>
 <h2>BUGS</h2>
<p>If you find a bug in Q4Wine please report it to &lt;<b>brezerk at gmail.com</b>&gt; or directly to Q4Wine bug tracker <i>https://sourceforge.net/projects/q4wine/</i></p> <h2>SEE ALSO</h2>
<p><b>q4wine-cli</b>(1), <b>q4wine-helper</b>(1), <b><a href="/docs/linux/man/1-wine/">wine</a></b>(1), <b><a href="/docs/linux/man/1-wineserver/">wineserver</a></b>(1)</p>
