---

title: "lrztar(1)"
name: "lrztar"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lrztar/"
description: "lrztar – Directory wrapper for lrzip"
---

<p>lrztar – Directory wrapper for lrzip</p> <h2>SYNOPSIS</h2>
<pre><code>  lrztar [options] DIRECTORY
  lrztar -d [options] DIRECTORY.tar.lrz
  lrzuntar [options] DIRECTORY.tar.lrz</code></pre><h2>DESCRIPTION</h2>
<p>lrztar is a wrapper for compressing and decompressing whole directories with <b><a href="/docs/linux/man/1-lrzip/">lrzip</a></b>(1) to corresponding file &quot;DIRECTORY.tar.lrz&quot;. lrzuntar is identical to &quot;lrztar -d&quot;. lrztar takes the same options as lrzip.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-lrzip/">lrzip</a></b>(1).</p> <h2>ENVIRONMENT</h2>
<p>None.</p> <h2>FILES</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-lrzip-conf/">lrzip.conf</a></b>(5), <b><a href="/docs/linux/man/1-lrzuntar/">lrzuntar</a></b>(1), <b><a href="/docs/linux/man/1-lrzip/">lrzip</a></b>(1), <b><a href="/docs/linux/man/1-lrunzip/">lrunzip</a></b>(1), <b><a href="/docs/linux/man/1-lrzcat/">lrzcat</a></b>(1), <b>lrz</b>(1), <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1), <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-lzop/">lzop</a></b>(1), <b>rzip</b>(1), <b><a href="/docs/linux/man/1-zip/">zip</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Program was written by Con Kolivas.</p>
<p>This manual page was written by Jari Aalto &lt;jari.aalto@cante.net&gt; (but may be used by others). Released under license GNU GPL version 2 or (at your option) any later version. For more information about license, visit &lt;http://www.gnu.org/copyleft/gpl.html&gt;.</p>
