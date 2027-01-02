---
title: "q4wine-helper(1)"
name: "q4wine-helper"
section: "1"
letter: "q"
url: "/docs/linux/man/1-q4wine-helper/"
description: "q4wine-helper – run Windows program in Q4Wine helper environment."
---

<p>q4wine-helper – run Windows program in Q4Wine helper environment.</p> <h2>SYNOPSIS</h2>
<pre><code>q4wine-helper [KEYs] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>q4wine-helper</b> is a console utility for Q4Wine which helps to handle Wine application exit status and its stdout\stderr output logging.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>--prefix</b></dt> 
<dd>sets current prefix name</dd> 
<dt><b>--wine-debug</b></dt> 
<dd>sets WINEDEBUG variable</dd> 
<dt><b>--console</b></dt> 
<dd>run with output in console</dd> 
<dt><b>--display</b></dt> 
<dd>sets DISPLAY variable</dd> 
<dt><b>--nice</b></dt> 
<dd>sets program niceness. See <b>man <a href="/docs/linux/man/1-nice/">nice</a>(1)</b> for details</dd> 
<dt><b>--desktop</b></dt> 
<dd>sets program virtual desktop resolution</dd> 
<dt><b>--program-bin</b></dt> 
<dd>sets program binary</dd> 
<dt><b>--program-args</b></dt> 
<dd>sets program args</dd> 
<dt><b>--wrkdir</b></dt> 
<dd>sets program working directory</dd> 
<dt><b>--program-lang</b></dt> 
<dd>sets program LANG variable</dd> 
<dt><b>--override</b></dt> 
<dd>sets WINEDLLOVERRIDES variable</dd>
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
<p>Q4Wine is available thanks to the work of many to all people, who were involved in development process, testing, bugreporting, packaging or translation creation. For a full listing of the authors, please see the file <b>AUTHORS</b> in the top-level directory of the source distribution.</p>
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
<p><b>q4wine</b>(1), <b>q4wine-cli</b>(1), <b><a href="/docs/linux/man/1-wine/">wine</a></b>(1), <b><a href="/docs/linux/man/1-wineserver/">wineserver</a></b>(1)</p>
