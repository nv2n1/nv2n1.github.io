---
title: "texfindpkg(1)"
name: "texfindpkg"
section: "1"
letter: "t"
url: "/docs/linux/man/1-texfindpkg/"
description: "TexFindPkg – Query or install TeX packages and their dependencies"
---

<p>TexFindPkg – Query or install TeX packages and their dependencies</p> <h2>SYNOPSIS</h2>
<pre><code>texfindpkg &lt;action&gt; [&lt;option&gt;] [&lt;name&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>TeXFindPkg tool makes it easy to query or install some TeX packages and their dependencies by file names, command names or environment names.</p>
<p>The most commonly used TeXFindPkg actions are:</p>
<dl> 
<dt>query, --query</dt> 
<dd>Query dependencies for some package</dd> 
<dt>install, --install</dt> 
<dd>Install some package and its dependencies</dd> 
<dt>help, --help</dt> 
<dd>Print a help message and exit</dd> 
<dt>version, --version</dt> 
<dd>Print version information and exit</dd>
</dl> <h2>OPTIONS</h2>
<p>Various options apply</p>
<dl> 
<dt>-c</dt> 
<dd>Query or install packages by command name</dd> 
<dt>-e</dt> 
<dd>Query or install packages by environment name</dd> 
<dt>-f</dt> 
<dd>Query or install packages by file name</dd> 
<dt>-p</dt> 
<dd>Query or install packages by package name</dd>
</dl> <h2>BUGS</h2>
<p>Please log issues on https://github.com/lvjr/texfindpkg/issues</p>
