---
title: "Perlbal::Manual::WebServer(3)"
name: "perlbal-manual-webserver"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlbal-manual-webserver/"
description: "Perlbal::Manual::WebServer – Configuring Perlbal as a Web Server"
---

<p>Perlbal::Manual::WebServer – Configuring Perlbal as a Web Server</p> <h3>VERSION</h3>
<p>Perlbal 1.78.</p> <h3>DESCRIPTION</h3>
<p>How to configure a Perlbal Web Server service.</p> <h3>READ ME FIRST</h3>
<p>Please read Perlbal::Manual::Configuration first for a better explanation on how to configure Perlbal. This document will make much more sense after reading that.</p> <h3>Configuring Perlbal as a Web Server</h3>
<p>By default, perlbal looks for a configuration file at <i>/etc/perlbal/perlbal.conf</i>.</p>
<p>You can also point perlbal at a different configuration file with the <b>-c</b> flag.</p>

<pre>    $ perlbal -c /home/user/perlbal.conf
</pre>
<p>Here's a very simple example where we configure a simple web server that serves an index file under /tmp</p>

<pre>    CREATE SERVICE perlbal_test
        SET role           = web_server
        SET listen         = 0.0.0.0:80
        SET docroot        = /tmp
    ENABLE perlbal_test
</pre>
<p>The first line creates a service called &quot;perlbal_test&quot;. The last line enables that service.</p>
<p>The three parameters state - in order - that the service is a web server, that it listens on all addresses on port 80, and that its document root is &quot;/tmp&quot;.</p> <h3>Parameters</h3>
<p>You can set parameters via commands of either forms:</p>

<pre>    SET &lt;service-name&gt; &lt;param&gt; = &lt;value&gt;
    SET &lt;param&gt; = &lt;value&gt;
</pre>
<dl> 
<dt><b>dirindexing</b> = bool</dt> 
<dd>Show directory indexes when an HTTP request is for a directory. Warning: this is not an async operation, so will slow down Perlbal on heavily loaded sites. <p>Default if false.</p> </dd> 
<dt><b>docroot</b> = directory/root</dt> 
<dd>Directory root for web server.</dd> 
<dt><b>enable_concatenate_get</b> = bool</dt> 
<dd>Enable Perlbal's multiple-files-in-one-request mode, where a client have use a comma-separated list of files to return, always in text/plain. <p>Useful for web apps which have dozens/hundreds of tiny css/js files, and don't trust browsers/etc to do pipelining.</p> <p>Decreases overall round-trip latency a bunch, but requires app to be modified to support it. See t/17-concat.t test for details.</p> <p>Default is false.</p> </dd> 
<dt><b>enable_md5</b> = bool</dt> 
<dd>Enable verification of the Content-MD5 header in HTTP PUT requests. <p>Default is true.</p> </dd> 
<dt><b>enable_delete</b> = bool</dt> 
<dd>Enable HTTP DELETE requests. <p>Default is false.</p> </dd> 
<dt><b>enable_put</b> = bool</dt> 
<dd>Enable HTTP PUT requests. <p>Default is false.</p> </dd> 
<dt><b>index_files</b> = comma-separated list of filenames</dt> 
<dd>Comma-separated list of filenames to load when a user visits a directory URL, listed in order of preference. <p>Default is index.html.</p> </dd> 
<dt><b>max_put_size</b> = size</dt> 
<dd>The maximum content-length that will be accepted for a PUT request, if enable_put is on. <p>Default is 0, which means there is no limit.</p> </dd> 
<dt><b>min_put_directory</b> = int</dt> 
<dd>If PUT requests are enabled, require this many levels of directories to already exist. If not, fail. <p>Default is 0.</p> </dd> 
<dt><b>server_tokens</b> = bool</dt> 
<dd>Whether to provide a &quot;Server&quot; header. <p>Perlbal by default adds a header to all replies (such as the web_server role). By setting this default to &quot;off&quot;, you can prevent Perlbal from identifying itself.</p> <p>Default is &quot;on&quot;.</p> </dd>
</dl> <h3>SEE ALSO</h3>
<p>Perlbal::Manual::Configuration, Perlbal::Manual::Management.</p>
