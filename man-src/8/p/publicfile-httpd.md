---
title: "publicfile-httpd(8)"
name: "publicfile-httpd"
section: "8"
letter: "p"
url: "/docs/linux/man/8-publicfile-httpd/"
description: "httpd – handle an HTTP connection"
---

<p>httpd – handle an HTTP connection</p> <h2>SYNOPSIS</h2>
<pre><code>httpd root</code></pre><h2>DESCRIPTION</h2>
<p><b>httpd</b> prints requested public files from the <i>root</i> directory hierarchy. Normally <i>root</i> is <i>/public/file</i>.</p>
<p><b>httpd</b> accepts GET and HEAD requests on standard input in HTTP/0.9, HTTP/1.0, and HTTP/1.1 formats, and responds on standard output:</p>
<dl> 
<dt>HTTP/0.9:</dt> 
<dd><b>httpd</b> prints the requested file and exits.</dd> 
<dt>HTTP/1.0:</dt> 
<dd><b>httpd</b> prints an HTTP/1.0 header and the requested file. Then it exits.</dd> 
<dt>HTTP/1.1:</dt> 
<dd><b>httpd</b> prints an HTTP/1.1 header and the requested file in chunked format. Then it waits for further requests.</dd>
</dl>
<p>If the file is unopenable or if <b>httpd</b> does not like the request, <b>httpd</b> prints an error message and exits. If <b>httpd</b> runs out of memory, encounters an I/O error, or does not receive an input packet within 60 seconds, it exits silently.</p>
<p><b>httpd</b> also prints local log information on standard error.</p>
<p><b>httpd</b> has exact-prefix support for If-Modified-Since: it uses code 304 if the Last-Modified contents are an exact prefix of the If-Modified-Since contents.</p>
<p>Normally <b>httpd</b> is run under tcpserver to handle HTTP connections from hosts around the Internet.</p> <h2>FILE HANDLING</h2>
<p>A request for http://<i>v</i>/<i>f</i> refers to the file named ./<i>v</i>/<i>f</i> inside the root directory hierarchy, if <i>f</i> does not end with a slash. A request for http://<i>v</i>/<i>f</i>/ refers to the file named ./<i>v</i>/<i>f</i>/index.html.</p>
<p><b>httpd</b> always converts the host name <i>v</i> to lowercase. HTTP/0.9 requests and old HTTP/1.0 requests do not specify a host name; in this case <b>httpd</b> uses the host name 0.</p>
<p>If it successfully opens the file, <b>httpd</b> uses the file name to select a file type for HTTP/1.0 and HTTP/1.1.</p> <h2>SECURITY</h2>
<p><b>httpd</b> chroots to root when it starts. It then sets its group id and user id to the numbers given in environment variables $GID and $UID, as set by envuidgid.</p>
<p><b>httpd</b> does not allow dots immediately after slashes in file names. It changes these dots to colons before attempting to open the file.</p>
<p><b>httpd</b> will refuse to read a file if the file</p>
<p>• is unreadable to user;</p>
<p>• is unreadable to group;</p>
<p>• is unreadable to world;</p>
<p>• is world-executable without being user-executable; or</p>
<p>• is anything other than a regular file: a directory, socket, device, etc.</p> <h2>UNSUPPORTED FEATURES</h2>
<p><b>httpd</b> does not support file modification requests such as POST.</p>
<p><b>httpd</b> does not support SSI or CGI.</p>
<p><b>httpd</b> rejects requests specifying Content-Length, Transfer-Encoding, Expect, If-Match, If-None-Match, or If-Unmodified-Since.</p>
<p><b>httpd</b> does not generate its own directory listings, even if index.html does not exist. httpd rejects requests for directory names without terminating slashes; it does not redirect the requests.</p> <h2>AUTHOR</h2>
<p>The content of this manpage is taken verbatim from Daniel J Bernstein's work at <br/> ⟨URL: https://cr.yp.to/publicfile/httpd.html ⟩ and converted to roff by Joost van Baal-Ilić.</p> <h2>SEE ALSO</h2>
<p>The original website ⟨URL: https://cr.yp.to/publicfile/httpd.html ⟩.</p>
