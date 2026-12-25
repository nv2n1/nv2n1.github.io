---

title: "w3mman(1)"
name: "w3mman"
section: "1"
letter: "w"
url: "/docs/linux/man/1-w3mman/"
description: "w3mman – an interface to the on-line reference manuals via w3m(1)"
---

<p>w3mman – an interface to the on-line reference manuals via <a href="/docs/linux/man/1-w3m/">w3m</a>(1)</p> <h2>SYNOPSIS</h2>
<pre><code>w3mman [ -M path ] [ [ section ]
    page ]
  
  w3mman [ -M path ] [ section ] -k
    keyword
  
  w3mman -l file</code></pre><h2>DESCRIPTION</h2>
<p><b>w3mman</b> is a Perl script that uses <b><a href="/docs/linux/man/1-w3m/">w3m</a></b>(1) to serve as a pager for on-line reference manuals.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-M</b><i> path</i></dt> 
<dd>Specify <i>path</i> as alternative MANPATH to use.</dd> 
<dt><b>-k</b><i> keyword</i></dt> 
<dd>Specify <i>keyword</i>.</dd> 
<dt><b>-l</b><i> file</i></dt> 
<dd>Specify a <i>file</i>.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Two variables are available for debugging.</p>
<dl> 
<dt><b>W3MMAN_W3M</b></dt> 
<dd>If W3MMAN_W3M is set, its value is used instead of w3m.</dd> 
<dt><b>W3MMAN_MAN</b></dt> 
<dd>If W3MMAN_MAN is set, its value is used instead of /usr/bin/man.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/w3m/cgi-bin/w3mman2html.cgi</i></dt> 
<dd>manual page to HTML converter.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-man/">man</a></b>(1), <b><a href="/docs/linux/man/1-w3m/">w3m</a></b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Fumitoshi UKAI &lt;ukai@debian.or.jp&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
