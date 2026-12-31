---

title: "davix-get(1)"
name: "davix-get"
section: "1"
letter: "d"
url: "/docs/linux/man/1-davix-get/"
description: "davix-get – Download tool based on libdavix"
---

<p>davix-get – Download tool based on libdavix</p> <h2>SYNOPSIS</h2>
<pre><code>davix-get [options]... url davix-get [options]... url local_file</code></pre><h2>DESCRIPTION</h2>
<p><b>davix-get</b> is a tool to download resources from HTTP, Webdav or REST compatible services. <br/> The command supports the protocol Http (http(s)://), WebDav (dav(s)://) and S3 (s3(s)://). <br/>
</p>
<p>Target resources can either be a single file or a collection. <br/> In the case of collection, all sub-collections will also be downloaded. <br/>
</p>
<p>davix-get is powered by libdavix. See <a href="/docs/linux/man/3-libdavix/">libdavix</a>(3) for details.</p>

 <h2>OPTIONS</h2>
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
<p>core - Config and Davix command line tools info</p>
<p>grid - Misc info from 3rd parties</p>
<p>socket - Socket info</p>
<p>locks - WebDAV locking info</p>
<p>all - Traces everything</p>

<p><b>--version</b></p>
<p>Display version</p>

<p><b>Security Options:</b></p>
<p><b>--capath CA_PATH</b></p>
<p>Add an additional certificate authority directory</p>
<p><b>--cert, -E CRED_PATH</b></p>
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
<p><b>Download content and print it on stdout</b> <br/> davix-get http://example.org/dir1/dir2/file1</p>
<p><b>Download content to a local file</b> <br/> davix-get s3://bucket.example.org/collection/file2 /tmp/file2</p>
<p><b>Download content to a local file with VOMS authentication in a Grid environment</b> <br/> davix-get -P grid davs://grid-storage.example.org/dir1/file1 /tmp/file1</p>
<p><b>Download content and print it to stdout, using a OAuth token</b> <br/> davix-get https://example.org/dir1/tmpfile -H &quot;Authorization: Bearer mytoken&quot;</p>
<p><b>Download collection to a local directory</b> <br/> davix-get dav://example.org/dir ./mydir</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libdavix/">libdavix</a>(3),</b><a href="/docs/linux/man/1-davix-get/">davix-get</a>(1),<b><a href="/docs/linux/man/1-davix-put/">davix-put</a>(1),</b></p>
 <h2>LINKS</h2>
<p><b>http://dmc.web.cern.ch/projects/davix/home</b></p>

 <h2>AUTHORS</h2>
<p>Adrien Devresse &lt;adrien.devresse@cern.ch&gt;, IT-SDC-ID, CERN</p>
