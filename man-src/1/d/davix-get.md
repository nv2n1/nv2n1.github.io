---

title: "davix-get(1)"
name: "davix-get"
section: "1"
letter: "d"
url: "/docs/linux/man/1-davix-get/"
description: "davix-get – Download tool based on libdavix"
---

<p> davix-get &#8211; Download tool based on libdavix</p>
<h2>SYNOPSIS</h2>
<p> <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt> davix-get [options]&#8230; url<br/>
 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt> davix-get [options]&#8230; url local_file</p>
<p> <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt> </p>
<h2>DESCRIPTION</h2>
<p> <code>davix-get</code> is a tool to download resources from HTTP, Webdav or REST compatible services.<br/>
 The command supports the protocol Http (http(s)://), WebDav (dav(s)://) and S3 (s3(s)://). </p>
<p> Target resources can either be a single file or a collection.<br/>
 In the case of collection, all sub-collections will also be downloaded. </p>
<p> davix-get is powered by libdavix. See <a href="/docs/linux/man/3-libdavix/">libdavix</a>(3) for details. </p>
<h2>OPTIONS</h2>
<p> <code>Common Options:</code> </p>
<dl>
<dd>
<p> <code>--debug</code></dd></dl>
<dl>
<dd> Debug mode</dd></dl>
<dl>
<dd>
<p> <code>--header, -H</code></dd></dl>
<dl>
<dd> Add a header field to the request (eg: -H &quot;Depth: 1&quot; )</dd></dl>
<dl>
<dd>
<p> <code>--help, -h</code></dd></dl>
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
<dd> core &#8211; Config and Davix command line tools info</dd></dl>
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
<p>&nbsp;&nbsp;&nbsp;&nbsp; <code>Security Options:</code> </p>
<dl>
<dd> <code>--capath CA_PATH</code></dd></dl>
<dl>
<dd> Add an additional certificate authority directory</dd></dl>
<dl>
<dd> <code>--cert, -E CRED_PATH</code></dd></dl>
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
<p>&nbsp;&nbsp; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt> </p>
<h2>EXAMPLES</h2>
<p> <code>Download content and print it on stdout<br/>
&nbsp;&nbsp;davix-get&nbsp;<a rel="nofollow" href="http://example.org/dir1/dir2/file1">http://example.org/dir1/dir2/file1</a> </p>
<p> Download content to a local file<br/>
&nbsp;&nbsp;davix-get s3://bucket.example.org/collection/file2&nbsp;/tmp/file2 </p>
<p> Download content to a local file with VOMS authentication in a Grid environment<br/>
&nbsp;&nbsp;davix-get -P grid&nbsp;<a href="davs://grid-storage.example.org/dir1/file1">davs://grid-storage.example.org/dir1/file1</a>&nbsp;/tmp/file1 </p>
<p> Download content and print it to stdout, using a OAuth token<br/>
&nbsp;&nbsp;davix-get&nbsp;<a rel="nofollow" href="https://example.org/dir1/tmpfile">https://example.org/dir1/tmpfile</a>&nbsp;-H&nbsp;&quot;Authorization: Bearer mytoken&quot; </p>
<p> Download collection to a local directory<br/>
&nbsp;&nbsp;davix-get&nbsp;<a href="dav://example.org/dir">dav://example.org/dir</a>&nbsp;./mydir </p>
<p> </code></p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/3-libdavix/">libdavix</a>(3),</code><a href="/docs/linux/man/1-davix-get/">davix-get</a>(1),<code><a href="/docs/linux/man/1-davix-put/">davix-put</a>(1),</code> </p>
<h2>LINKS</h2>
<p> <code><a rel="nofollow" href="http://dmc.web.cern.ch/projects/davix/home">http://dmc.web.cern.ch/projects/davix/home</a></code> </p>
<h2>AUTHORS</h2>
<p> Adrien Devresse &lt;adrien.devresse [at] cern.ch&gt;, IT-SDC-ID, CERN </p>
