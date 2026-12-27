---
title: "corepack(1)"
name: "corepack"
section: "1"
letter: "c"
url: "/docs/linux/man/1-corepack/"
description: "corepack – Access npm, Yarn and pnpm without having to install them"
---

<p>corepack – Access npm, Yarn and pnpm without having to install them</p> <h2>DESCRIPTION</h2>
<p>Corepack - 0.35.0</p>
<dl> 
 
<dd>$ corepack &lt;command&gt;</dd>
</dl>
<p>General commands</p>
<dl> 
 
<dd>corepack &lt;binary name&gt;[@&lt;version&gt;] [... args]</dd> 
 
<dd>Runs the specified package manager in the local folder</dd> 
 
<dd>corepack cache clean</dd> 
 
<dd>Cleans Corepack cache</dd> 
 
<dd>corepack disable [--install-directory #0] ...</dd> 
 
<dd>Remove the Corepack shims from the install directory</dd> 
 
<dd>corepack enable [--install-directory #0] ...</dd> 
 
<dd>Add the Corepack shims to the install directory</dd> 
 
<dd>corepack install</dd> 
 
<dd>Install the package manager configured in the local project</dd> 
 
<dd>corepack install &lt;-g,--global&gt; [--cache-only] ...</dd> 
 
<dd>Install package managers on the system</dd> 
 
<dd>corepack pack [--json] [-o,--output #0] ...</dd> 
 
<dd>Store package managers in a tarball</dd> 
 
<dd>corepack up</dd> 
 
<dd>Update the package manager used in the current project</dd> 
 
<dd>corepack use &lt;pattern&gt;</dd> 
 
<dd>Define the package manager to use for the current project</dd>
</dl>
<p>You can also print more details about any of these commands by calling them with the `-h,--help` flag right after the command name.</p>
