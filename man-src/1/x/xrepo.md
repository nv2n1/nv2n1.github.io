---
title: "xrepo(1)"
name: "xrepo"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xrepo/"
description: "xrepo – cross-platform build utility based on Lua"
---

<p>xrepo – cross-platform build utility based on Lua</p>

 <h2>SYNOPSIS</h2>
<pre><code>xrepo [action] [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>xrepo</b> is a lightweight cross-platform build utility based on Lua. It uses <i>xrepo.lua</i> to maintain project builds. Compared with <i>makefile</i>/<i>CMakeLists.txt</i>, the configuration syntax is more concise and intuitive. It is very friendly to novices and can quickly get started in a short time. Let users focus more on actual project development.</p>

 <h2>ACTIONS</h2>
<dl> 
<dt><b>clean</b></dt> 
<dd>Clear all package caches and remove all not-referenced packages.  </dd> 
<dt><b>env</b></dt> 
<dd>Set environment and execute command, or print environment.  </dd> 
<dt><b>export</b></dt> 
<dd>Export the given packages.  </dd> 
<dt><b>fetch</b></dt> 
<dd>Fetch library information of the given installed packages.  </dd> 
<dt><b>import</b></dt> 
<dd>Import the given packages.  </dd> 
<dt><b>info</b></dt> 
<dd>Show information of the given packages.  </dd> 
<dt><b>install</b></dt> 
<dd>Install the given packages.  </dd> 
<dt><b>remove</b></dt> 
<dd>Remove the given packages.  </dd> 
<dt><b>scan</b></dt> 
<dd>Scan the given or all installed packages.  </dd> 
<dt><b>search</b></dt> 
<dd>Search the given packages.  </dd> 
<dt><b>add-repo</b></dt> 
<dd>Add the given remote repository url.  </dd> 
<dt><b>list-repo</b></dt> 
<dd>List all remote repositories.  </dd> 
<dt><b>rm-repo</b></dt> 
<dd>Remove the given remote repository.  </dd> 
<dt><b>update-repo</b></dt> 
<dd>Update all local repositories from remote.   </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Quiet operation.  </dd> 
<dt><b>-y, --yes</b></dt> 
<dd>Input yes by default if need user confirm.  </dd> 
<dt><b>--root</b></dt> 
<dd>Allow one to run xrepo as root.  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Print lots of verbose information for users.  </dd> 
<dt><b>-D, --diagnosis</b></dt> 
<dd>Print lots of diagnosis information.  </dd> 
<dt><b>--version</b></dt> 
<dd>Print the version number and exit.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print this help message and exit.   </dd>
</dl> <h2>AUTHOR</h2>
<p><b>xrepo</b> is written by <a href="mailto:waruqi@gmail.com">ruki</a>.</p>
<p>This manual page was written by <a href="mailto:mmyangfl@gmail.com">Yangfl</a> for the Debian Project (and may be used by others).</p>
