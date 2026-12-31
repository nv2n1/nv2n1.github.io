---

title: "davix-http(1)"
name: "davix-http"
section: "1"
letter: "d"
url: "/docs/linux/man/1-davix-http/"
description: "davix-http – HTTP query tool based on libdavix"
---

<p>davix-http – HTTP query tool based on libdavix</p> <h2>SYNOPSIS</h2>
<pre><code>davix-http [options]... url</code></pre><h2>DESCRIPTION</h2>
<p><b>davix-http</b> is a tool using libdavix for HTTP query executions <br/> It can be used to interact with a RESTful webservices. <br/>
</p>
<p>See <a href="/docs/linux/man/3-libdavix/">libdavix</a>(3) for details.</p>

 <h2>OPTIONS</h2>
<p><b>Request Options:</b></p>

<p><b>--data</b></p>
<p>Content of the request</p>
<p><b>--request, -X</b></p>
<p>Request method to use (ex : GET, PUT, PROPFIND, etc..)</p>
<p><b>Common Options:</b></p>

<p><b>--debug</b></p>
<p>Debug mode</p>
<p><b>--header, -H</b></p>
<p>Add a header field to the request (eg: -H &quot;Depth: 1&quot; )</p>
<p><b>--help, -h</b></p>
<p>Display this help message</p>

<p><b>--metalink OPT </b></p>
<p>Metalink support. (OPT=failover[default]|no)</p>
<p><b>--module, -P PLUGIN_NAME</b></p>
<p>Load a plugin or profile by name</p>

<p><b>--redirection OPT </b></p>
<p>Transparent redirection support. (OPT=yes[default]|no)</p>

<p><b>--proxy, -x URL</b></p>
<p>SOCKS5 proxy server URL. (ex: socks5://login:pass@socks.example.org)</p>

<p><b>--trace</b></p>
<p>Traces specific scope(s), options include:</p>
<p>file - Davix file interface</p>
<p>posix - Davix POSIX interface</p>
<p>xml - XML parser output</p>
<p>ssl - SSL and certs details</p>
<p>header - HTTP queries headers</p>
<p>body - HTTP bodies</p>
<p>chain - IO chains info</p>
<p>core - Config and misc info</p>
<p>grid - Misc info from 3rd parties</p>
<p>socket - Socket info</p>
<p>locks - WebDAV locking info</p>
<p>all - Traces everything</p>
<p><b>--version</b></p>
<p>Display version</p>

<p><b>Security Options:</b></p>
<p><b>--capath CA_path</b></p>
<p>Add an additional certificate authority directory</p>
<p><b>--cert, -E cred_path</b></p>
<p>Client Certificate in PEM format</p>
<p><b>--key priv_path</b></p>
<p>Private key in PEM format</p>
<p><b>--insecure, -k</b></p>
<p>Disable SSL credential checks</p>
<p><b>--userlogin</b></p>
<p>User login for login/password authentication</p>
<p><b>--userpass</b></p>
<p>User password for login/password authentication</p>
<p><b>--s3secretkey</b></p>
<p>AWS S3 authentication: secret key</p>
<p><b>--s3accesskey</b></p>
<p>AWS S3 authentication: access key</p>
<p><b>--s3region</b></p>
<p>AWS S3 authentication: region</p>
<p><b>--s3token</b></p>
<p>AWS S3 security token - used along with STS temporary credentials</p>
<p><b>--s3alternate</b></p>
<p>Specify this flag if you need to use a path-based S3 URL</p>
<p><b>--azurekey</b></p>
<p>Azure authentication key</p>

 <h2>EXAMPLES</h2>
<p><b> Execute a GET Query in HTTP</b> <br/> davix-http http://example.org/</p>
<p><b> Execute a HEAD Query in HTTP + TLS with User auth</b> <br/> davix-http -X HEAD https://login:password@example.org</p>
<p><b> Execute a PUT Query with S3 over https and a basic content</b> <br/> davix-http -X PUT s3s://bucket.example.org/mifile -d &quot;Hello World&quot;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libdavix/">libdavix</a>(3),</b><a href="/docs/linux/man/1-davix-ls/">davix-ls</a>(1),<b><a href="/docs/linux/man/1-davix-get/">davix-get</a>(1),</b><a href="/docs/linux/man/1-davix-put/">davix-put</a>(1),</p>
 <h2>LINKS</h2>
<p><b>http://dmc.web.cern.ch/projects/davix/home</b></p>

 <h2>AUTHORS</h2>
<p>Adrien Devresse &lt;adrien.devresse@cern.ch&gt;, IT-SDC-ID, CERN</p>
