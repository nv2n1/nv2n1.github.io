---
title: "CellAlias(5)"
name: "cellalias"
section: "5"
letter: "c"
url: "/docs/linux/man/5-cellalias/"
description: "CellAlias – Maps cell names to aliases in /afs"
---

<p>CellAlias – Maps cell names to aliases in /afs</p> <h2>DESCRIPTION</h2>
<p>The <i>CellAlias</i> file is used by the Unix cache manager when it is using Dynamic Root (<b>-dynroot</b>) mode. It creates symbolic links in the dynamic root (/afs) that link an alias for a cell (usually a short name) to the full name for the cell.</p>
<p>The most common use of this configuration file is to allow short names for frequently used cell names. Traditionally, such short names would be created by the local AFS administrator by creating symbolic links in the &quot;root.afs&quot; volume. Such symlinks do not appear when Dynamic Root is enabled because, with Dynamic Root, the Cache Manager does not mount or look at the &quot;root.afs&quot; volume. <i>CellAlias</i> is a replacement that allows such short names to be created under the client control.</p>
<p>If you configure a short name mapping such as &quot;ir&quot; for &quot;ir.example.org&quot;, the mapping of &quot;.ir&quot; to &quot;.ir.example.org&quot; for the read/write version of the &quot;root.cell&quot; volume for that cell will be created automatically. There is no need to list that alias separately. <b>afsd</b> will report an error on startup if the dotted entry is listed separately.</p>
<p>The contents of the <i>CellAlias</i> file should consist of one line of two whitespace-separated columns per alias. The first column is the real name of the cell, and the second column is the alias that should be created.</p> <h2>EXAMPLES</h2>
<p>The following <i>CellAlias</i> file:</p>

<pre>   prod.example.com prod
   test.example.org testcell
</pre>
<p>results in the following symbolic links:</p>

<pre>   /afs/.prod      -&gt;  /afs/.prod.example.com
   /afs/prod       -&gt;  /afs/prod.example.com
   /afs/.testcell  -&gt;  /afs/.testcell.example.org
   /afs/testcell   -&gt;  /afs/testcell.example.org
</pre> <h2>SEE ALSO</h2>
<p><b>fs_newalias</b>(1), <b>fs_listaliases</b>(1), <b>afsd</b>(8)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007 Jason Edgecombe &lt;jason@rampaginggeek.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Jason Edgecombe for OpenAFS.</p>
