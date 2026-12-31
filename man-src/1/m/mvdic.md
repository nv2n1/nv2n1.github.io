---

title: "mvdic(1)"
name: "mvdic"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mvdic/"
description: "mvdic – Tool for renaming a user dictionary"
---

<p>mvdic – Tool for renaming a user dictionary</p> <h2>SYNOPSIS</h2>
<pre><code>mvdic [{-cs|-cannaserver} canna-server] from-dic to-dic</code></pre><h2>DESCRIPTION</h2>
<p>mvdic changes the name of the specified user dictionary from <i>from-dic</i> to <i>to-dic</i>. Dictionary directory file — dics.dir — is rewritten correspondingly to this.</p>
<p>After the changing, the old dictionary name of the customize file must be deleted.</p>
<p>The dictionary in use (i.e., the currently mounted dictionary) cannot be deleted.</p> <h2>OPTION</h2>
<dl> 
<dt>-cs <i>canna-server</i> (or -cannaserver <i>canna-server</i>)</dt> 
<dd>Specifies the name of the server machine that contains the dictionary to be renamed.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cpdic/">cpdic</a>(1), <a href="/docs/linux/man/1-lsdic/">lsdic</a>(1), <a href="/docs/linux/man/1-mkdic/">mkdic</a>(1), <a href="/docs/linux/man/1-rmdic/">rmdic</a>(1)</p>
