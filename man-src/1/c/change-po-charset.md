---
title: "change-po-charset(1)"
name: "change-po-charset"
section: "1"
letter: "c"
url: "/docs/linux/man/1-change-po-charset/"
description: "change-po-charset – change the charset value in content-type header of a gettext po file"
---

<p>change-po-charset – change the charset value in content-type header of a gettext po file</p> <h2>SYNOPSIS</h2>
<pre><code>change-po-charset &lt;charset&gt; FILENAME1 [ FILENAME2 ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>change-po-charset</b> is a simple Perl script, which reads the specified file names, and prints them on standard output, making only the following modification. In the first msgstr string sequence it encounters, it changes the &quot;charset&quot; attribute of the Content-Type header to the charset specified as the first parameter.</p>
<p>Please note that it does not actually change any character encoding of the contents of the data. It is used by <b>potooledit</b>(1) to fix the content-type header after it recodes the file with <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b>potooledit</b>(1), <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1), <b><a href="/docs/linux/man/1-msgmerge/">msgmerge</a></b>(1), <b><a href="/docs/linux/man/1-msgfmt/">msgfmt</a></b>(1).</p> <h2>AUTHOR</h2>
<p>change-po-charset was written by Marcin Owsiany &lt;porridge@debian.org&gt;.</p>
