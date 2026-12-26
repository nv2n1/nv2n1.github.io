---

title: "lookbib(1)"
name: "lookbib"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lookbib/"
description: "lookbib – search bibliographic databases interactively"
---

<p>lookbib - search bibliographic databases interactively</p> <h2>Synopsis</h2>
<table> <tr> <td><code>lookbib</code></td> <td>[<b>-i </b><i>string</i>] [<b>-t </b><i>n</i>] <i>file</i> ...</td> </tr>
</table><table> <tr> <td><code>lookbib</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>lookbib</code></td> <td><b>-v</b></td> </tr>
</table><table> <tr> <td><code>lookbib</code></td> <td><b>--version</b></td> </tr>
</table><h2>Description</h2>
<p><i>lookbib</i> writes a prompt to the standard error stream (unless the standard input stream is not a terminal), reads from the standard input a line containing a set of keywords, searches each bibliographic database <i>file</i> for references containing those keywords, writes any references found to the standard output stream, and repeats this process until the end of input. For each database <i>file</i> to be searched, if an index file<i>.i</i> created by <i><a href="/docs/linux/man/1-indxbib/">indxbib</a></i>(1) exists, then it will be searched instead; each index can cover multiple databases.</p> <h2>Options</h2>
<p><b>--help</b> displays a usage message, while <b>-v</b> and <b>--version</b> show version information; all exit afterward.</p>
<dl> 
<dt><b>-i </b><i>string</i></dt> 
<dd>When searching files for which no index exists, ignore the contents of fields whose names are in <i>string</i>.</dd> 
<dt><b>-t </b><i>n</i></dt> 
<dd>Require only the first <i>n</i> characters of keys to be given. The default is 6.</dd>
</dl> <h2>Exit status</h2>
<p><i>lookbib</i> exits with status <b>0</b> on successful operation, status <b>2</b> if the program cannot interpret its command-line arguments, and status <b>1</b> if it encounters an error during operation.</p> <h2>Files</h2>
<dl> 
<dt>file<i>.i</i></dt> 
<dd>Index files.</dd>
</dl> <h2>See also</h2>
<p>“Some Applications of Inverted Indexes on the Unix System”, by M. E. Lesk, 1978, AT&amp;T Bell Laboratories Computing Science Technical Report No. 69.</p>
<p><i><a href="/docs/linux/man/1-refer/">refer</a></i>(1), <i><a href="/docs/linux/man/1-lkbib/">lkbib</a></i>(1), <i><a href="/docs/linux/man/1-indxbib/">indxbib</a></i>(1)</p>
