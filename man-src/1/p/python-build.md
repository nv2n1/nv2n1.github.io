---
title: "python-build(1)"
name: "python-build"
section: "1"
letter: "p"
url: "/docs/linux/man/1-python-build/"
description: "python-build – Build and install a Python version using pyenv"
---

<p><b>python-build</b> - Build and install a Python version using pyenv</p>
 <h2>SYNOPSIS</h2>
<pre><code>python-build [options] &lt;definition&gt; &lt;prefix&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>python-build</b> command builds and installs a specified version of Python using the <b>pyenv</b> tool. It provides a flexible and easy way to install different Python versions in the specified <b>prefix</b> directory.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-k</b>, <b>--keep</b></dt> 
<dd>Do not remove source tree after installation.</dd> 
<dt><b>-p</b>, <b>--patch</b></dt> 
<dd>Apply a patch from stdin before building.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose mode: print compilation status to stdout.</dd> 
<dt><b>-4</b>, <b>--ipv4</b></dt> 
<dd>Resolve names to IPv4 addresses only.</dd> 
<dt><b>-6</b>, <b>--ipv6</b></dt> 
<dd>Resolve names to IPv6 addresses only.</dd> 
<dt><b>--definitions</b></dt> 
<dd>List all built-in definitions.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version of python-build.</dd> 
<dt><b>-g</b>, <b>--debug</b></dt> 
<dd>Build a debug version.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To install a specific version of Python:</p>

<pre><b>$ python-build 3.8.5 /usr/local</b>
</pre>
<p>To install a Python version with verbose output:</p>

<pre><b>$ python-build --verbose 3.9.0 /usr/local</b>
</pre>
<p>To force the installation of a Python version:</p>

<pre><b>$ python-build --force 3.7.9 /usr/local</b>
</pre>
  <h2>AUTHORS</h2>
<p>Written by Yamashita, Yuu &lt;peek824545201@gmail.com&gt;, Sam Stephenson &lt;sam@sls.name&gt;.</p>
<p>This manual page was written by Josenison F. da Silva &lt;nilsonfsilva@hotmail.com&gt; for the Debian project (but may be used by others).</p>
