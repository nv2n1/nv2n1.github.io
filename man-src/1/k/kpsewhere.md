---

title: "kpsewhere(1)"
name: "kpsewhere"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kpsewhere/"
description: "kpsewhere – Expanding kpsewhich to separately iterate over each texmf tree listed in $TEXMF."
---

<p>kpsewhere – Expanding <b>kpsewhich</b> to separately iterate over each texmf tree listed in $TEXMF.</p> <h2>SYNOPSIS</h2>
<pre><code>kpsewhere [ kpsewhich-OPTIONS... ] COMMAND</code></pre><h2>DESCRIPTION</h2>
<p><b>kpsewhere</b> is an extension to <b>kpsewhich</b> (as <b>where</b> is for <b>which</b> in tcsh). The intention is to provide a way to check for conflicts/shadowed files. It will, however, only find <b>one</b> file per TEXMF tree.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h|--help</b></dt> 
<dd>show a short help message</dd> 
<dt><b>*</b></dt> 
<dd>all other options are directly handed to kpsewhich</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kpsewhich/">kpsewhich</a></b>(1)</p>
<p><i>Kpathsea: A library for path searching</i> (info or DVI file)</p>
<p>Web page: &lt;http://tug.org/teTeX/&gt;</p> <h2>BUGS</h2>
<p>None known, but report any bugs found to &lt;tetex@dbs.uni-hannover.de&gt; (mailing list).</p> <h2>AUTHOR</h2>
<p><b>kpsewhere</b> was written by Hans Fredrik Nordhaug &lt;hans.fredrik@nordhaug.no&gt;, additions by Thomas Esser &lt;te@dbs.uni-hannover.de&gt;, in 2003 and 2004. <b>kpsewhere</b> is in the public domain.</p>
<p>This manual page was written by Frank Küster &lt;frank@kuesterei.ch&gt;, for the Debian GNU/Linux system. It is also in the public domain and may be used and changed by others without contacting the author. Any mistakes or omissions in the manual page are my fault; inquiries about or corrections to this manual page should be directed to me (and not to the primary author).</p>
