---
title: "zipserver(1)"
name: "zipserver"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zipserver/"
description: "zipserver – Simple ZIP fileserver"
---

<p>zipserver - Simple ZIP fileserver</p> <h2>Synopsis</h2>
<pre><code>zipserver [--bind ADDRESS] [--directory DIRECTORY] &lt;port&gt;
zipserver (-h | --help)</code></pre><h2>Description</h2>
<p><b>zipserver</b> is a simple fileserver with support for downloading multiple files and folders as a single zip file.</p> <h2>Arguments</h2>
<pre><i>&lt;port&gt;</i>       Specify alternate port. Default: 8000</pre>
 <h2>Options</h2>
<pre><b>-h</b> <b>--help</b>  Shows the help message
<b>-b</b> <b>--bind</b>  Specify alternate bind address. Default: all interfaces
<b>--directory</b>    Specify alternative directory. Default: current directory</pre>
 <h2>Bugs</h2>
<p>Bugs can be reported to your distribution's bug tracker or upstream at &lt;https://github.com/pR0Ps/zipstream-ng/issues&gt;.</p> <h2>Author</h2>
<p>Manpage written by Louis-Philippe Véronneau</p>
