---
title: "xgettext-txt(1)"
name: "xgettext-txt"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xgettext-txt/"
description: "xgettext-txt – Create PO files from text files"
---

<p>xgettext-txt – Create PO files from text files</p> <h2>USAGE</h2>
<pre>    xgettext-txt [OPTIONS] TEXTFILE[, TEXTFILE]
    xgettext-txt [OPTIONS] --files-from=&quot;filelist&quot;
    xgettext-txt --help
</pre> <h2>DESCRIPTION</h2>
<p>Reads one or more text files and turns every paragraph into a translatable string in a PO, resp. .pot file.</p>
<p>See the online documentation for Locale::XGettext &lt;http://search.cpan.org/~guido/Locale-XGettext/lib/Locale/XGettext.pm&gt; or the command output &quot;perldoc Locale::XGettext&quot; for a complete list of options.</p> <h2>BUGS</h2>
<p>It should be possible to specify alternative delimiters and not just paragraphs.</p> <h2>AUTHOR</h2>
<p>Written by Guido Flohr (http://www.guido-flohr.net/).</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016-2017 Guido Flohr (http://www.guido-flohr.net/). License LGPLv1.1+: GNU General Public License version 2.1 or later &lt;http://gnu.org/licenses/lgpl.html&gt; This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>Locale::XGettext, perl, <b><a href="/docs/linux/man/1-xgettext/">xgettext</a></b>(1)</p>
