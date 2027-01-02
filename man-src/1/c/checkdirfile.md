---
title: "checkdirfile(1)"
name: "checkdirfile"
section: "1"
letter: "c"
url: "/docs/linux/man/1-checkdirfile/"
description: "checkdirfile – verify Dirfile database metadata"
---

<p>checkdirfile – verify Dirfile database metadata</p> <h2>SYNOPSIS</h2>
<p>checkdirfile DIRFILE</p><p>checkdirfile [ --help | --version ]</p><h2>DESCRIPTION</h2>
<p>Report errors in metadata of the <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>DIRFILE</i>.</p>
<p>Three separate checks are performed. First, the format specification metadata is scanned for syntax errors (see <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)) and Dirfile Standards compliance. Second, fields defined in the database are checked for self-consistency. Finally, the database is queried for its length.</p>
<p><b>--help</b></p>
<dl> 
<dt><b>--version</b></dt> 
<dd>Show usage and version information and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>checkdirfile was written by D. V. Wiebe.</p>
 <h2>REPORTING BUGS</h2>
<p>Please send reports of bugs to getdata-devel@lists.sourceforge.net</p>
<p>The GetData home page: &lt;http://getdata.sourceforge.net/&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2010 D. V. Wiebe</p>
<p>checkdirfile is licenced under the GNU LPGL version 2.1 or later.</p>
<p>This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-dirfile/">dirfile</a></b>(5), <b><a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a></b>(5)</p>
