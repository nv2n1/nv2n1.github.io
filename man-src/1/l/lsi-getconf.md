---
title: "lsi-getconf(1)"
name: "lsi-getconf"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsi-getconf/"
description: "lsi-getconf – Read the browser database to try to find the cookie and token that are necessary to set up localslackirc."
---

<p>lsi-getconf – Read the browser database to try to find the cookie and token that are necessary to set up localslackirc.</p>
 <h2>SYNOPSIS</h2>
<pre><code>lsi-getconf [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This command reads the browser database to try to find token and cookie that are necessary to localslackirc. <br/> For now it only supports Firefox. <br/> This is experimental. It might not work on your machine. In which case you should fall back to extracting the data directly from the browser.</p> <h3>Options:</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show the help message and exit.  </dd> 
<dt><b>--mozilla-dir DIRECTORY</b></dt> 
<dd>Alternative search path for the mozilla directory. It defaults to ~/.mozilla.  </dd>
</dl> <h2>Known errors</h2>
<dl> 
<dt><b>database is locked</b></dt> 
<dd>Close the browser to solve this issue.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>localslackirc</b>(1)</p>

 <h2>WEB</h2>
<p><b>https://codeberg.org/ltworf/localslackirc</b></p>
 <h2>AUTHOR</h2>
<pre>Salvo &quot;LtWorf&quot; Tomaselli &lt;tiposchi@tiscali.it&gt;</pre>
