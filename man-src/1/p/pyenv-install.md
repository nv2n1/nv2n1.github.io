---
title: "pyenv-install(1)"
name: "pyenv-install"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyenv-install/"
description: "pyenv-install – Install a Python version using python-build"
---

<p><b>pyenv-install</b> - Install a Python version using python-build</p>
 <h2>SYNOPSIS</h2>
<p>pyenv install [options] &lt;version&gt;...</p><p>pyenv install [options] &lt;definition-file&gt;</p><p>pyenv install -l | --list</p><p>pyenv install --version</p><h2>DESCRIPTION</h2>
<p>The <b>pyenv install</b> command allows you to install Python versions using <b>python-build</b>, a tool for compiling and installing Python versions from source.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>List all available versions that can be installed.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Install the version even if it is already installed.</dd> 
<dt><b>-s</b>, <b>--skip-existing</b></dt> 
<dd>Skip the installation if the version is already installed.</dd> 
<dt><b>-k</b>, <b>--keep</b></dt> 
<dd>Keep the source tree in the build root directory after installation.</dd> 
<dt><b>-p</b>, <b>--patch</b></dt> 
<dd>Apply a patch from standard input before building.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable verbose mode, printing detailed information during installation.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version of the python-build tool.</dd> 
<dt><b>-g</b>, <b>--debug</b></dt> 
<dd>Enable debug mode for detailed logging of the installation process.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To install a specific version of Python, such as Python 3.9.6:</p>

<pre><b>$ pyenv install 3.9.6</b>
</pre>
<p>To list all available Python versions:</p>

<pre><b>$ pyenv install --list</b>
</pre>
<p>To force the installation of a version even if it is already installed:</p>

<pre><b>$ pyenv install -f 3.8.10</b>
</pre>
<p>To install Python 3.7.9 and keep the source tree after installation:</p>

<pre><b>$ pyenv install -k 3.7.9</b>
</pre>
  <h2>AUTHORS</h2>
<p>Written by Yamashita, Yuu &lt;peek824545201@gmail.com&gt;, Sam Stephenson &lt;sam@sls.name&gt;.</p>
<p>This manual page was written by Josenison F. da Silva &lt;nilsonfsilva@hotmail.com&gt; for the Debian project (but may be used by others).</p>
