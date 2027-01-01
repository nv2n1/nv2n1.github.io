---
title: "gh-codespace-cp(1)"
name: "gh-codespace-cp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-codespace-cp/"
description: "gh-codespace-cp – Copy files between local and remote file systems"
---

<p>gh-codespace-cp – Copy files between local and remote file systems</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh codespace cp [-e] [-r] [-- [&lt;scp flags&gt;...]] &lt;sources&gt;... &lt;dest&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cp</b> command copies files between the local and remote file systems.</p>

<p>As with the UNIX <b>cp</b> command, the first argument specifies the source and the last specifies the destination; additional sources may be specified after the first, if the destination is a directory.</p>

<p>The <b>--recursive</b> flag is required if any source is a directory.</p>

<p>A <b>remote:</b> prefix on any file name argument indicates that it refers to the file system of the remote (Codespace) machine. It is resolved relative to the home directory of the remote user.</p>

<p>By default, remote file names are interpreted literally. With the <b>--expand</b> flag, each such argument is treated in the manner of <b>scp</b>, as a Bash expression to be evaluated on the remote machine, subject to expansion of tildes, braces, globs, environment variables, and backticks. For security, do not use this flag with arguments provided by untrusted users; see ⟨https://lwn.net/Articles/835962/⟩ for discussion.</p>

<p>By default, the <b>cp</b> command will create a public/private ssh key pair to authenticate with the codespace inside the <b>~/.ssh directory</b>.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--codespace</b> <b>&lt;string&gt;</b></dt> 
<dd>Name of the codespace  </dd> 
<dt><b>-e</b>, <b>--expand</b></dt> 
<dd>Expand remote file names on remote shell  </dd> 
<dt><b>-p</b>, <b>--profile</b> <b>&lt;string&gt;</b></dt> 
<dd>Name of the SSH profile to use  </dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>Recursively copy directories  </dd> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter codespace selection by repository name (user/repo)  </dd> 
<dt><b>--repo-owner</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter codespace selection by repository owner (username or org)   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ gh codespace cp -e README.md 'remote:/workspaces/$RepositoryName/'
$ gh codespace cp -e 'remote:~/*.go' ./gofiles/
$ gh codespace cp -e 'remote:/workspaces/myproj/go.{mod,sum}' ./gofiles/
$ gh codespace cp -e -- -F ~/.ssh/codespaces_config 'remote:~/*.go' ./gofiles/
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-codespace(1)</b></p>
