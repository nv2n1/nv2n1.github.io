---
title: "gh-extension-install(1)"
name: "gh-extension-install"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-extension-install/"
description: "gh-extension-install – Install a gh extension from a repository"
---

<p>gh-extension-install – Install a gh extension from a repository</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh extension install &lt;repository&gt; [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Install a GitHub repository locally as a GitHub CLI extension.</p>

<p>The repository argument can be specified in <b>OWNER/REPO</b> format as well as a full URL. The URL format is useful when the repository is not hosted on github.com.</p>

<p>To install an extension in development from the current directory, use <b>.</b> as the value of the repository argument.</p>

<p>For the list of available extensions, see ⟨https://github.com/topics/gh-extension⟩.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--force</b></dt> 
<dd>force upgrade extension, or ignore if latest already installed  </dd> 
<dt><b>--pin</b> <b>&lt;string&gt;</b></dt> 
<dd>pin extension to a release tag or commit ref   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ gh extension install owner/gh-extension
$ gh extension install https://git.example.com/owner/gh-extension
$ gh extension install .
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-extension(1)</b></p>
