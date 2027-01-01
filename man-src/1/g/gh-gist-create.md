---
title: "gh-gist-create(1)"
name: "gh-gist-create"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-gist-create/"
description: "gh-gist-create – Create a new gist"
---

<p>gh-gist-create – Create a new gist</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh gist create [&lt;filename&gt;... | -] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Create a new GitHub gist with given contents.</p>

<p>Gists can be created from one or multiple files. Alternatively, pass <b>-</b> as file name to read from standard input.</p>

<p>By default, gists are secret; use <b>--public</b> to make publicly listed ones.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--desc</b> <b>&lt;string&gt;</b></dt> 
<dd>A description for this gist  </dd> 
<dt><b>-f</b>, <b>--filename</b> <b>&lt;string&gt;</b></dt> 
<dd>Provide a filename to be used when reading from standard input  </dd> 
<dt><b>-p</b>, <b>--public</b></dt> 
<dd>List the gist publicly (default &quot;secret&quot;)  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>Open the web browser with created gist   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># publish file 'hello.py' as a public gist
$ gh gist create --public hello.py
# create a gist with a description
$ gh gist create hello.py -d &quot;my Hello-World program in Python&quot;
# create a gist containing several files
$ gh gist create hello.py world.py cool.txt
# read from standard input to create a gist
$ gh gist create -
# create a gist from output piped from another command
$ cat cool.txt | gh gist create
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-gist(1)</b></p>
