---
title: "jekyll-server(1)"
name: "jekyll-server"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jekyll-server/"
description: "jekyll_serve- blog-aware, static site generator"
---

<p>jekyll_serve- blog-aware, static site generator</p>
 <h2>USAGE</h2>
<p><b>jekyll { s | serve | server } [</b><i>options...</i><b>]</b></p>
 <h2>OPTIONS</h2>
<p>The <b>serve</b> command supports all the options of the <b>build</b> command together with these additional options:</p>
<dl> 
<dt><b>-H, --host [</b><i>HOST</i><b>]</b></dt> 
<dd>Local server hostname to listen to. The default is <i>127.0.0.1</i> or localhost.</dd> 
<dt><b>-P, --port [</b><i>PORT</i><b>]</b></dt> 
<dd>Local server port to bind to. The default is <i>4000</i>.</dd> 
<dt><b>--ssl-cert [</b><i>CERT</i><b>]</b></dt> 
<dd>X.509 (SSL) certificate.</dd> 
<dt><b>--ssl-key [</b><i>KEY</i><b>]</b></dt> 
<dd>X.509 (SSL) private key.</dd> 
<dt><b>-B, --detach</b></dt> 
<dd>Run the server in the background.</dd> 
<dt><b>--skip-initial-build</b></dt> 
<dd>Skip initial site build which occurs before the server is started.</dd> 
<dt><b>-o, --open-url</b></dt> 
<dd>Launch the site in a browser.</dd> 
<dt><b>--show-dir-listing</b></dt> 
<dd>Show a directory listing instead of loading the index file.</dd> 
<dt><b>-l, --livereload</b></dt> 
<dd>Use LiveReload to automatically refresh the browser.</dd> 
<dt><b>--livereload-ignore ignore </b><i>GLOB1</i><b>[,</b><i>GLOB2</i><b>[,...]]</b></dt> 
<dd>Files for LiveReload to ignore. The values must be quoted so the shell won't expand them.</dd> 
<dt><b>--livereload-min-delay [</b><i>SECONDS</i><b>]</b></dt> 
<dd>Minimum reload delay.</dd> 
<dt><b>--livereload-max-delay [</b><i>SECONDS</i><b>]</b></dt> 
<dd>Maximum reload delay.</dd> 
<dt><b>--livereload-port [</b><i>PORT</i><b>]</b></dt> 
<dd>Port for LiveReload to listen on.</dd>
</dl>
<p>For a list of general options please read the <b>jekyll</b>(1) manual page.</p>
 <h2>SEE ALSO</h2>
<p><b>jekyll-build</b>(1), <b>jekyll</b>(1)</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by <b>Daniel Leidert</b> &lt;dleidert@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
