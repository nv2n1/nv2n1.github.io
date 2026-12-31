---

title: "rmdic(1)"
name: "rmdic"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rmdic/"
description: "rmdic – Tool for deleting a user dictionary"
---

<p>rmdic – Tool for deleting a user dictionary</p> <h2>SYNOPSIS</h2>
<pre><code>rmdic [{-cs|-cannaserver} canna-server] dicname1 [dicname2 ...]</code></pre><h2>DESCRIPTION</h2>
<p>rmdic deletes the specified user dictionary (or dictionaries). Dictionary directory file — dics.dir — is rewritten correspondingly to this.</p>
<p>More than one user dictionary may be specified.</p>
<p>The dictionary in use (i.e., the currently mounted dictionary) cannot be deleted.</p> <h2>OPTION</h2>
<dl> 
<dt>-cs <i>canna-server</i> (or -cannaserver <i>canna-server</i>)</dt> 
<dd>Specifies the name of the server machine that contains the dictionary to be renamed.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cpdic/">cpdic</a>(1), <a href="/docs/linux/man/1-lsdic/">lsdic</a>(1), <a href="/docs/linux/man/1-mkdic/">mkdic</a>(1), <a href="/docs/linux/man/1-mvdic/">mvdic</a>(1)</p>
