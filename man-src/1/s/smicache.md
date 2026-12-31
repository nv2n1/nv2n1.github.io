---

title: "smicache(1)"
name: "smicache"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smicache/"
description: "smicache – caching method for use with libsmi"
---

<p>smicache – caching method for use with libsmi</p> <h2>SYNOPSIS</h2>
<pre><code>smicache [ -Vh ] [ -d dir ] [ -p prefix ] [ mib ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>smicache</b> program can be used by libsmi to fetch MIB modules that cannot be found in regular local MIB directories.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b></dt> 
<dd>Show the smicache version and exit.</dd> 
<dt><b>-h</b></dt> 
<dd>Show a help text and exit.</dd> 
<dt><b>-d </b><i>dir</i></dt> 
<dd>Write fetched module file(s) to directory <i>dir</i>.</dd> 
<dt><b>-p </b><i>prefix</i></dt> 
<dd>Use the URL prefix <i>prefix</i> for fetching modules.</dd> 
<dt><i>mib</i></dt> 
<dd>The MIB module to be fetched.</dd>
</dl>
<p>Note that <b>smicache</b> is just a very simple script that builds on the wget program to retrieve files from URLs. It does not handle the file attributes of retrieved modules in any special way, so that you have to care about permissions in multi-user environments.</p> <h2>EXAMPLE</h2>
<p><b>Smicache</b> can be used by putting the following line into the global configuration file:</p>
<pre>  cache /usr/local/share/mibs/cache \
    /usr/local/bin/smicache \
    -d /usr/local/share/mibs/cache \
    -p http://www.ibr.cs.tu-bs.de/projects/libsmi/smicache/
</pre>
<p>You might want to chmod 1777 /usr/local/share/mibs/cache.</p> <h2>SEE ALSO</h2>
<p>The <b>libsmi</b>(3) project is documented at <b>http://www.ibr.cs.tu-bs.de/projects/libsmi/</b>.</p>
<p><b><a href="/docs/linux/man/1-smilint/">smilint</a></b>(1)</p> <h2>AUTHOR</h2>
<p>(C) 2001-2004 Frank Strauss, TU Braunschweig, Germany &lt;strauss@ibr.cs.tu-bs.de&gt;</p>
