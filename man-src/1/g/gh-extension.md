---
title: "gh-extension(1)"
name: "gh-extension"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-extension/"
description: "gh-extension – Manage gh extensions"
---

<p>gh-extension – Manage gh extensions</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh extension [flags]</code></pre><h2>DESCRIPTION</h2>
<p>GitHub CLI extensions are repositories that provide additional gh commands.</p>

<p>The name of the extension repository must start with <b>gh-</b> and it must contain an executable of the same name. All arguments passed to the <b>gh &lt;extname&gt;</b> invocation will be forwarded to the <b>gh-&lt;extname&gt;</b> executable of the extension.</p>

<p>An extension cannot override any of the core gh commands. If an extension name conflicts with a core gh command, you can use <b>gh extension exec &lt;extname&gt;</b>.</p>

<p>For the list of available extensions, see ⟨https://github.com/topics/gh-extension⟩.</p>

 <h2>AVAILABLE COMMANDS</h2>
<dl> 
<dt><b>gh-extension-browse(1)</b></dt> 
<dd>Enter a UI for browsing, adding, and removing extensions  </dd> 
<dt><b>gh-extension-create(1)</b></dt> 
<dd>Create a new extension  </dd> 
<dt><b>gh-extension-exec(1)</b></dt> 
<dd>Execute an installed extension  </dd> 
<dt><b>gh-extension-install(1)</b></dt> 
<dd>Install a gh extension from a repository  </dd> 
<dt><b>gh-extension-list(1)</b></dt> 
<dd>List installed extension commands  </dd> 
<dt><b>gh-extension-remove(1)</b></dt> 
<dd>Remove an installed extension  </dd> 
<dt><b>gh-extension-search(1)</b></dt> 
<dd>Search extensions to the GitHub CLI  </dd> 
<dt><b>gh-extension-upgrade(1)</b></dt> 
<dd>Upgrade installed extensions   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh(1)</b></p>
