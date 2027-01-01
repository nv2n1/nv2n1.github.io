---
title: "globash(1)"
name: "globash"
section: "1"
letter: "g"
url: "/docs/linux/man/1-globash/"
description: "globash – a special shell for Global using GNU bash"
---

<p>globash – a special shell for Global using GNU bash</p> <h2>SYNOPSIS</h2>
<pre><code>globash</code></pre><h2>DESCRIPTION</h2>
<p><b>Globash</b> is a special shell for Global using GNU bash. You can use a lot of functions to ease reading source code, like tag stack, tag mark and cookie. At first, you should make tag files using <b>gtags</b> and invoke this command in the project. Please refer to the help (type ´ghelp&lt;RET&gt;´) for detailed usage.</p> <h2>FILES</h2>
<dl> 
<dt>´GTAGS´</dt> 
<dd>Tag file for definitions.</dd> 
<dt>´GRTAGS´</dt> 
<dd>Tag file for references.</dd> 
<dt>´GPATH´</dt> 
<dd>Tag file for source files.</dd> 
<dt>´~/.globashrc´</dt> 
<dd>Start-up file.</dd> 
<dt>´~/.globash/´</dt> 
<dd>Session directory.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect the execution of <b>globash</b>:</p>
<dl> 
<dt><b>EDITOR</b></dt> 
<dd>The editor used by the show command.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gtags/">gtags</a></b>(1), <b><a href="/docs/linux/man/1-htags/">htags</a></b>(1), <b><a href="/docs/linux/man/1-less/">less</a></b>(1).</p>
<p>GNU Global source code tag system <br/> (http://www.gnu.org/software/global/).</p> <h2>AUTHOR</h2>
<p>Shigio YAMAGUCHI.</p> <h2>HISTORY</h2>
<p>The <b>globash</b> command appeared in Global-4.1 (2001).</p>
