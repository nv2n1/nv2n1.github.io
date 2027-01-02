---
title: "approx(8)"
name: "approx"
section: "8"
letter: "a"
url: "/docs/linux/man/8-approx/"
description: "approx – proxy server for Debian archive files"
---

<p>approx – proxy server for Debian archive files</p>
 <h2>SYNOPSIS</h2>
<pre><code>approx [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><b>approx</b> responds to HTTP requests made by <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8). It maintains a cache of Debian archive files that have been previously downloaded, so that it can respond with a local copy when possible. If a file not in the cache is requested, <b>approx</b> will download it from a remote Debian repository and deliver the contents to the client, simultaneously caching it for future use.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> file, <b>--config</b> file</dt> 
<dd>Specify an additional configuration file. May be used multiple times.  </dd>
</dl> <h2>USAGE</h2>
<p><b>approx</b> is invoked by <b><a href="/docs/linux/man/8-inetd/">inetd</a></b>(8).</p>
 <h2>EXAMPLES</h2>
<p>Suppose that a client machine's <i>/etc/apt/sources.list</i> file contains the following lines:</p>
<dl> 
 
<dd>deb http://apt:9999/debian testing main <br/> deb http://apt:9999/debian-security testing-security main <br/> deb-src http://apt:9999/debian unstable main</dd>
</dl>
<p>In this example, <i>apt</i> is the hostname of the <b>approx</b> server machine on the local network. Each distribution, such as &quot;debian&quot; or &quot;debian-security&quot;, is mapped to a remote repository in the <b>approx</b> server's configuration file.</p>
<p>For example, the <i>approx.conf</i> file on the <b>approx</b> server might contain the lines</p>
<dl> 
 
<dd>debian http://ftp.debian.org/debian <br/> debian-security http://security.debian.org/debian-security</dd>
</dl>
<p>The mapping scheme is very simple. If the <i>approx.conf</i> file contains the line</p>
<dl> 
 
<dd>repository	http://remote-host/initial/path</dd>
</dl>
<p>then any request to the <b>approx</b> server of the form</p>
<dl> 
 
<dd>http://approx-server/repository/rest/of/URL</dd>
</dl>
<p>is rewritten to</p>
<dl> 
 
<dd>http://remote-host/initial/path/rest/of/URL</dd>
</dl>
<p>when there is a &quot;cache miss&quot;, and that file is cached as</p>
<dl> 
 
<dd>/var/cache/approx/repository/rest/of/URL</dd>
</dl>
<p>(Note that the repository name on the left-hand side is not included in the rewritten URL unless it is explicitly mentioned in the right-hand side's initial path.)</p>
 <h2>FILES</h2>
<dl> 
<dt><i>/etc/approx/approx.conf</i></dt> 
<dd>Configuration file for <b>approx</b> and related programs.</dd> 
<dt><i>/var/cache/approx</i></dt> 
<dd>Default cache directory for archive files.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><i>approx.conf</i>(5), <b><a href="/docs/linux/man/8-inetd/">inetd</a></b>(8), <b>approx-import</b>(8), <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8), <i><a href="/docs/linux/man/5-sources-list/">sources.list</a></i>(5)</p>
 <h2>AUTHOR</h2>
<p>Eric Cooper &lt;ecc@cmu.edu&gt;</p>
