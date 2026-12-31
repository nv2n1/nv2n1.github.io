---

title: "run-mailcap(1)"
name: "run-mailcap"
section: "1"
letter: "r"
url: "/docs/linux/man/1-run-mailcap/"
description: "run-mailcap, view, see, edit, compose, print – execute programs via entries in the mailcap file"
---

<p>run-mailcap, view, see, edit, compose, print – execute programs via entries in the <i>mailcap</i> file</p> <h2>SYNOPSIS</h2>
<p>run-mailcap --action=ACTION [--option[=value]] [MIME-TYPE:[ENCODING:]]FILE [...]</p><p>The see, edit, compose and print versions are just aliases that default to the view, edit, compose, and print actions (respectively).</p><h2>DESCRIPTION</h2>
<p><b>run-mailcap</b> (or any of its aliases) will use the given action to process each mime-type/file in turn. Each file is specified as its mime-type, its encoding (e.g. compression), and filename together, separated by colons. If the mime-type is omitted, an attempt to determine the type is made by trying to match the file's extension with those in the <i>mime.types</i> files. If no mime-type is found, a last attempt will be done by running the <b>file</b> command, if available. If the encoding is omitted, it will also be determined from the file's extensions. Currently supported encodings are <b>gzip</b> (.gz), <b>bzip2</b> (.bz2), <b>xz</b> (.xz), <b>zstd</b> (.zst[d]), and <b>compress</b> (.Z). A filename of &quot;-&quot; can be used to mean &quot;standard input&quot;, but then a mime-type <b>must</b> be specified.</p>
<p>Both the user's files (~/.mailcap; ~/.mime.types) and the system files (/etc/mailcap; /etc/mime.types) are searched in turn for information.</p> <h3>EXAMPLES</h3><p> see picture.jpg <br/> print output.ps.gz <br/> compose text/html:index.htm <br/> extract-mail-attachment msg.txt | see image/tiff:gzip:-</p> <h3>OPTIONS</h3>
<p>All options are in the form --&lt;opt&gt;=&lt;value&gt;.</p>
<dl> 
<dt><b>--action=</b><i>&lt;action&gt;</i></dt> 
<dd>Performs the specified action on the files. Valid actions are <i>view</i>, <i>cat</i> (uses only &quot;copiousoutput&quot; rules and sends output to STDOUT), <i>compose</i>, <i>composetyped</i>, <i>edit</i> and <i>print</i>. If no action is specified, the action will be determined by how the program was called.</dd> 
<dt><b>--debug</b></dt> 
<dd>Turns on extra information to find out what is happening.</dd> 
<dt><b>--nopager</b></dt> 
<dd>Ignores any &quot;copiousoutput&quot; directive and sends output to STDOUT.</dd> 
<dt><b>--norun</b></dt> 
<dd>Displays the found command without actually executing it.</dd>
</dl> <h2>SECURITY</h2>
<p>A temporary symbolic link to the file is opened if the file name matches the Perl regular expression &quot;[^[:alnum:],.:/@%^+=_-]&quot;, in order to protect from the injection of shell commands, and to make sure that the name can always be displayed in the current locale. In addition, the file is opened using its absolute path to prevent the injection of command-line arguments, for instance using file names starting with dashes.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-file/">file</a></b>(1) <b><a href="/docs/linux/man/5-mailcap/">mailcap</a></b>(5) <b><a href="/docs/linux/man/5-mailcap-order/">mailcap.order</a></b>(5) <b><a href="/docs/linux/man/8-update-mime/">update-mime</a></b>(8)</p> <h2>AUTHOR</h2>
<p><b>run-mailcap</b> (and its aliases) was written by Brian White &lt;bcwhite@pobox.com&gt;.</p> <h2>COPYRIGHT</h2>
<p><b>run-mailcap</b> (and its aliases) is in the public domain (the only true &quot;free&quot;).</p>
