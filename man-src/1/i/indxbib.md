---

title: "indxbib(1)"
name: "indxbib"
section: "1"
letter: "i"
url: "/docs/linux/man/1-indxbib/"
description: "indxbib – make inverted index of bibliographic databases"
---

<p>indxbib - make inverted index of bibliographic databases</p> <h2>Synopsis</h2>
<table> <tr> <td><code>indxbib</code></td> <td>[<b>-w</b>] [<b>-c </b><i>common-words-file</i>] [<b>-d </b><i>dir</i>] [<b>-f </b><i>list-file</i>] [<b>-h </b><i>min-hash-table-size</i>] [<b>-i </b><i>excluded-fields</i>] [<b>-k </b><i>max-keys-per-record</i>] [<b>-l </b><i>min-key-length</i>] [<b>-n </b><i>threshold</i>] [<b>-o </b><i>file</i>] [<b>-t </b><i>max-key-length</i>] [<i>file </i>...]</td> </tr>
</table><table> <tr> <td><code>indxbib</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>indxbib</code></td> <td><b>-v</b></td> </tr>
</table><table> <tr> <td><code>indxbib</code></td> <td><b>--version</b></td> </tr>
</table><h2>Description</h2>
<p><i>indxbib</i> makes an inverted index of the bibliographic databases in each <i>file</i> to speed their access by <i><a href="/docs/linux/man/1-refer/">refer</a></i>(1), <i><a href="/docs/linux/man/1-lookbib/">lookbib</a></i>(1), and <i><a href="/docs/linux/man/1-lkbib/">lkbib</a></i>(1). The program writes to a temporary file that it later renames to file<i>.i</i>. If no <i>file</i> operands are present and no <b>-o</b> option is given, <i>indxbib</i> names the index <i>Ind.i</i>.</p>
<p>Bibliographic databases are divided into records by blank lines. Within a record, each field starts with a <b>%</b> character at the beginning of a line. Fields have a one-letter name that follows the <b>%</b> character.</p>
<p><i>indxbib</i> stores the values set by the <b>-c</b>, <b>-l</b>, <b>-n</b>, and <b>-t</b> options in the index: programs that search the index interpret them, discarding and truncating keys appropriately, and using the original keys to verify that any record found using the index actually contains the keys. This means that a user of an index need not know whether these options were used in the creation of the index, provided that not all the keys to be searched for would have been discarded during indexing and that the user supplies at least the part of each key that would have remained after being truncated during indexing. <i>indxbib</i> also stores the value set by the <b>-i</b> option in the index for use in verifying records found using it.</p> <h2>Options</h2>
<p><b>--help</b> displays a usage message, while <b>-v</b> and <b>--version</b> show version information; all exit afterward.</p>
<dl> 
<dt><b>-c </b><i>common-words-file</i></dt> 
<dd>Read the list of common words from <i>common-words-file</i> instead of <i>/usr/share/groff/1.24.1/eign</i>.</dd> 
<dt><b>-d </b><i>dir</i></dt> 
<dd>Use <i>dir</i> as the name of the directory to store in the index, instead of that returned by <i><a href="/docs/linux/man/2-getcwd/">getcwd</a></i>(2). Typically, <i>dir</i> will be a symbolic link whose target is the current working directory.</dd> 
<dt><b>-f </b><i>list-file</i></dt> 
<dd>Read the files to be indexed from <i>list-file</i>. If <i>list-file</i> is <b>-</b>, files will be read from the standard input stream. The <b>-f</b> option can be given at most once.</dd> 
<dt><b>-h </b><i>min-hash-table-size</i></dt> 
<dd>Use the first prime number greater than or equal to the argument for the size of the hash table. Larger values will usually make searching faster, but will make the index file larger and cause <i>indxbib</i> to use more memory. The default hash table size is 997.</dd> 
<dt><b>-i </b><i>excluded-fields</i></dt> 
<dd>Don't index the contents of fields whose names are in <i>excluded-fields</i>. Field names are one character each. If this option is not present, <i>indxbib</i> excludes fields <b>X</b>, <b>Y</b>, and <b>Z</b>.</dd> 
<dt><b>-k </b><i>max-keys-per-record</i></dt> 
<dd>Use no more keys per input record than specified in the argument. If this option is not present, the maximum is 100.</dd> 
<dt><b>-l </b><i>min-key-length</i></dt> 
<dd>Discard any key whose length in characters is shorter than the value of the argument. If this option is not present, the minimum key length is 3.</dd> 
<dt><b>-n </b><i>threshold</i></dt> 
<dd>Discard the <i>threshold</i> most common words from the common words file. If this option is not present, the 100 most common words are discarded.</dd> 
<dt><b>-o </b><i>basename</i></dt> 
<dd>Name the index basename<i>.i</i>.</dd> 
<dt><b>-t </b><i>max-key-length</i></dt> 
<dd>Truncate keys to <i>max-key-length</i> in characters. If this option is not present, keys are truncated to 6 characters.</dd> 
<dt><b>-w</b></dt> 
<dd>Index whole files. Each file is a separate record.</dd>
</dl> <h2>Exit status</h2>
<p><i>indxbib</i> exits with status <b>0</b> on successful operation, status <b>2</b> if the program cannot interpret its command-line arguments, and status <b>1</b> if it encounters an error during operation.</p> <h2>Files</h2>
<dl> 
<dt>file<i>.i</i></dt> 
<dd>index for <i>file</i></dd> 
<dt><i>Ind.i</i></dt> 
<dd>default index name</dd> 
<dt><i>/usr/share/groff/1.24.1/eign</i></dt> 
<dd>contains the list of common words. The traditional name, “<i>eign</i>”, is an abbreviation of “English ignored [word list]”.</dd> 
<dt><i>indxbib</i>XXXXXX</dt> 
<dd>temporary file</dd>
</dl> <h2>See also</h2>
<p>“Some Applications of Inverted Indexes on the Unix System”, by M. E. Lesk, 1978, AT&amp;T Bell Laboratories Computing Science Technical Report No. 69.</p>
<p><i><a href="/docs/linux/man/1-refer/">refer</a></i>(1), <i><a href="/docs/linux/man/1-lkbib/">lkbib</a></i>(1), <i><a href="/docs/linux/man/1-lookbib/">lookbib</a></i>(1)</p>
