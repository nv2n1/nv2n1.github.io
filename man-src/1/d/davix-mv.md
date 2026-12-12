---

title: "davix-mv(1)"
name: "davix-mv"
section: "1"
letter: "d"
url: "/docs/linux/man/1-davix-mv/"
description: "davix-mv – Rename tool based on libdavix"
---

<p> davix-mv &#8211; Rename tool based on libdavix</p>
<h2>SYNOPSIS</h2>
<p>&nbsp;davix-mv&nbsp;[options]&#8230; original-url new-url </p>
<h2>DESCRIPTION</h2>
<p> <code>davix-mv</code> is a tool to rename/move resources with HTTP, Webdav or REST compatible services.<br/>
 The commands can rename/move resources and resources containers. </p>
<p> davix-mv is powered by libdavix. See <a href="/docs/linux/man/3-libdavix/">libdavix</a>(3) for details. </p>
<h2>OPTIONS</h2>
<p> <code>Common Options:</code> </p>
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
<dd> <code>--trace</code></dd></dl>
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
<h2>EXAMPLES</h2>
<p> <code> Rename a resource over HTTP<br/>
&nbsp;&nbsp;davix-mv&nbsp;<a rel="nofollow" href="http://example.org/rename_me.txt">http://example.org/rename_me.txt</a>&nbsp;<a href="http://example.org/thanks.txt">http://example.org/thanks.txt</a> </p>
<p> Move a resource on a Grid Storage with VOMS authentication<br/>
&nbsp;&nbsp;davix-mv -P grid&nbsp;<a href="davs://grid-storage.example.org/dir1/dir2/move_me.txt">davs://grid-storage.example.org/dir1/dir2/move_me.txt</a>&nbsp;<a href="davs://grid-storage.example.org/dir1/move_me.txt">davs://grid-storage.example.org/dir1/move_me.txt</a> </p>
<p> </code></p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/3-libdavix/">libdavix</a>(3),</code><a href="/docs/linux/man/1-davix-ls/">davix-ls</a>(1),<code><a href="/docs/linux/man/1-davix-get/">davix-get</a>(1),</code><a href="/docs/linux/man/1-davix-put/">davix-put</a>(1), </p>
<h2>LINKS</h2>
<p> <code><a rel="nofollow" href="http://dmc.web.cern.ch/projects/davix/home">http://dmc.web.cern.ch/projects/davix/home</a></code> </p>
<h2>AUTHORS</h2>
<p> Adrien Devresse &lt;adrien.devresse [at] cern.ch&gt;, IT-SDC-ID, CERN </p>
