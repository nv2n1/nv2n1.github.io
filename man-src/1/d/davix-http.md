---

title: "davix-http(1)"
name: "davix-http"
section: "1"
letter: "d"
url: "/docs/linux/man/1-davix-http/"
description: "davix-http – HTTP query tool based on libdavix"
---

<p> davix-http &#8211; HTTP query tool based on libdavix</p>
<h2>SYNOPSIS</h2>
<p> <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt> davix-http [options]&#8230; url</p>
<p> <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt> </p>
<h2>DESCRIPTION</h2>
<p> <code>davix-http</code> is a tool using libdavix for HTTP query executions<br/>
 It can be used to interact with a RESTful webservices. </p>
<p> See <a href="/docs/linux/man/3-libdavix/">libdavix</a>(3) for details. </p>
<h2>OPTIONS</h2>
<p> <code>Request Options:</code> </p>
<dl>
<dd> <code>--data</code></dd></dl>
<dl>
<dd> Content of the request</dd></dl>
<dl>
<dd> <code>--request, -X</code></dd></dl>
<dl>
<dd> Request method to use (ex : GET, PUT, PROPFIND, etc..)</dd></dl>
<p>&nbsp;&nbsp; <code>Common Options:</code> </p>
<dl>
<dd> <code>--debug</code></dd></dl>
<dl>
<dd> Debug mode</dd></dl>
<dl>
<dd> <code>--header, -H</code></dd></dl>
<dl>
<dd> Add a header field to the request (eg: -H &quot;Depth: 1&quot; )</dd></dl>
<dl>
<dd> <code>--help, -h</code></dd></dl>
<dl>
<dd> Display this help message</dd></dl>
<dl>
<dd> <code>--metalink OPT </code></dd></dl>
<dl>
<dd> Metalink support. (OPT=failover[default]|no)</dd></dl>
<dl>
<dd> <code>--module, -P PLUGIN_NAME</code></dd></dl>
<dl>
<dd> Load a plugin or profile by name</dd></dl>
<dl>
<dd> <code>--redirection OPT </code></dd></dl>
<dl>
<dd> Transparent redirection support. (OPT=yes[default]|no)</dd></dl>
<dl>
<dd> <code>--proxy, -x URL</code></dd></dl>
<dl>
<dd> SOCKS5 proxy server URL. (ex: socks5://login:pass [at] socks.example.org)</dd></dl>
<dl>
<dd>
<p> <code>--trace</code></dd></dl>
<dl>
<dd> Traces specific scope(s), options include:</dd></dl>
<dl>
<dd> file &#8211; Davix file interface</dd></dl>
<dl>
<dd> posix &#8211; Davix POSIX interface</dd></dl>
<dl>
<dd> xml &#8211; XML parser output</dd></dl>
<dl>
<dd> ssl &#8211; SSL and certs details</dd></dl>
<dl>
<dd> header &#8211; HTTP queries headers</dd></dl>
<dl>
<dd> body &#8211; HTTP bodies</dd></dl>
<dl>
<dd> chain &#8211; IO chains info</dd></dl>
<dl>
<dd> core &#8211; Config and misc info</dd></dl>
<dl>
<dd> grid &#8211; Misc info from 3rd parties</dd></dl>
<dl>
<dd> socket &#8211; Socket info</dd></dl>
<dl>
<dd> locks &#8211; WebDAV locking info</dd></dl>
<dl>
<dd> all &#8211; Traces everything</dd></dl>
<dl>
<dd> <code>--version</code></dd></dl>
<dl>
<dd> Display version</dd></dl>
<p> <code>Security Options:</code> </p>
<dl>
<dd> <code>--capath CA_path</code></dd></dl>
<dl>
<dd> Add an additional certificate authority directory</dd></dl>
<dl>
<dd> <code>--cert, -E cred_path</code></dd></dl>
<dl>
<dd> Client Certificate in PEM format</dd></dl>
<dl>
<dd> <code>--key priv_path</code></dd></dl>
<dl>
<dd> Private key in PEM format</dd></dl>
<dl>
<dd> <code>--insecure, -k</code></dd></dl>
<dl>
<dd> Disable SSL credential checks</dd></dl>
<dl>
<dd> <code>--userlogin</code></dd></dl>
<dl>
<dd> User login for login/password authentication</dd></dl>
<dl>
<dd> <code>--userpass</code></dd></dl>
<dl>
<dd> User password for login/password authentication</dd></dl>
<p>&nbsp;</p>
<dl>
<dd> <code>--s3secretkey</code></dd></dl>
<dl>
<dd> AWS S3 authentication: secret key</dd></dl>
<dl>
<dd> <code>--s3accesskey</code></dd></dl>
<dl>
<dd> AWS S3 authentication: access key</dd></dl>
<dl>
<dd> <code>--s3region</code></dd></dl>
<dl>
<dd> AWS S3 authentication: region</dd></dl>
<dl>
<dd> <code>--s3token</code></dd></dl>
<dl>
<dd> AWS S3 security token &#8211; used along with STS temporary credentials</dd></dl>
<dl>
<dd> <code>--s3alternate</code></dd></dl>
<dl>
<dd> Specify this flag if you need to use a path-based S3 URL</dd></dl>
<dl>
<dd> <code>--azurekey</code></dd></dl>
<dl>
<dd> Azure authentication key</dd></dl>
<p> <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt> </p>
<h2>EXAMPLES</h2>
<p> <code> Execute a GET Query in HTTP<br/>
&nbsp;&nbsp;davix-http&nbsp;<a rel="nofollow" href="http://example.org/">http://example.org/</a> </p>
<p> Execute a HEAD Query in HTTP + TLS with User auth<br/>
&nbsp;&nbsp;davix-http -X HEAD&nbsp;<a rel="nofollow" href="https://login:password@example.org">https://login:password@example.org</a> </p>
<p> Execute a PUT Query with S3 over https and a basic content<br/>
&nbsp;&nbsp;davix-http -X PUT s3s://bucket.example.org/mifile -d&nbsp;&quot;Hello World&quot; </p>
<p> </code></p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/3-libdavix/">libdavix</a>(3),</code><a href="/docs/linux/man/1-davix-ls/">davix-ls</a>(1),<code><a href="/docs/linux/man/1-davix-get/">davix-get</a>(1),</code><a href="/docs/linux/man/1-davix-put/">davix-put</a>(1), </p>
<h2>LINKS</h2>
<p> <code><a rel="nofollow" href="http://dmc.web.cern.ch/projects/davix/home">http://dmc.web.cern.ch/projects/davix/home</a></code> </p>
<h2>AUTHORS</h2>
<p> Adrien Devresse &lt;adrien.devresse [at] cern.ch&gt;, IT-SDC-ID, CERN </p>
