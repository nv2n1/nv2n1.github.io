---

title: "lkbib(1)"
name: "lkbib"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lkbib/"
description: "lkbib – search bibliographic databases"
---

<p>lkbib - search bibliographic databases</p> <h2>Synopsis</h2>
<table> <tr> <td><code>lkbib</code></td> <td>[<b>-n</b>] [<b>-i </b><i>fields</i>] [<b>-p </b><i>file</i>] ... [<b>-t </b><i>n</i>] <i>key</i> ...</td> </tr>
</table><table> <tr> <td><code>lkbib</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>lkbib</code></td> <td><b>-v</b></td> </tr>
</table><table> <tr> <td><code>lkbib</code></td> <td><b>--version</b></td> </tr>
</table><h2>Description</h2>
<p><i>lkbib</i> searches bibliographic databases for references matching all keywords <i>key</i> and writes any references found to the standard output stream. It reads databases given by <b>-p</b> options and then (unless <b>-n</b> is given) a default database. The default database is taken from the <i>REFER</i> environment variable if it is set, otherwise it is <i>/usr/dict/papers/Ind</i>. For each database <i>file</i> to be searched, if an index file<i>.i</i> created by <i><a href="/docs/linux/man/1-indxbib/">indxbib</a></i>(1) exists, then it will be searched instead; each index can cover multiple databases.</p> <h2>Options</h2>
<p><b>--help</b> displays a usage message, while <b>-v</b> and <b>--version</b> show version information; all exit afterward.</p>
<dl> 
<dt><b>-i </b><i>string</i></dt> 
<dd>When searching files for which no index exists, ignore the contents of fields whose names are in <i>string</i>.</dd> 
<dt><b>-n</b></dt> 
<dd>Suppress search of default database.</dd> 
<dt><b>-p </b><i>file</i></dt> 
<dd>Search <i>file</i>. Multiple <b>-p</b> options can be used.</dd> 
<dt><b>-t </b><i>n</i></dt> 
<dd>Require only the first <i>n</i> characters of keys to be given. The default is 6.</dd>
</dl> <h2>Exit status</h2>
<p><i>lkbib</i> exits with status <b>0</b> on successful operation, status <b>2</b> if the program cannot interpret its command-line arguments, and status <b>1</b> if it encounters an error during operation.</p> <h2>Environment</h2>
<dl> 
<dt><i>REFER</i></dt> 
<dd>Assign this variable a file name to override the default database.</dd>
</dl> <h2>Files</h2>
<dl> 
<dt><i>/usr/dict/papers/Ind</i></dt> 
<dd>Default database to be used if the <i>REFER</i> environment variable is not set.</dd> 
<dt>file<i>.i</i></dt> 
<dd>Index files.</dd>
</dl> <h2>See also</h2>
<p>“Some Applications of Inverted Indexes on the Unix System”, by M. E. Lesk, 1978, AT&amp;T Bell Laboratories Computing Science Technical Report No. 69.</p>
<p><i><a href="/docs/linux/man/1-refer/">refer</a></i>(1), <i><a href="/docs/linux/man/1-lookbib/">lookbib</a></i>(1), <i><a href="/docs/linux/man/1-indxbib/">indxbib</a></i>(1)</p>
