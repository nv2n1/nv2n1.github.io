---
title: "pwd(3)"
name: "pwd"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pwd/"
description: "pwd – Return the absolute path of the current working directory"
---

<p>pwd – Return the absolute path of the current working directory</p> <h2>SYNOPSIS</h2>
<p>pwd</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Returns the absolute path name of the current working directory.</p> <h2>EXAMPLE</h2>
<p>Sometimes it is useful to change to a known directory when running some external command using <b>exec</b>, but it is important to keep the application usually running in the directory that it was started in (unless the user specifies otherwise) since that minimizes user confusion. The way to do this is to save the current directory while the external command is being run:</p>
 <pre>set tarFile [file normalize somefile.tar]
set savedDir [<b>pwd</b>]
cd /tmp
exec tar -xf $tarFile
cd $savedDir</pre> <h2>SEE ALSO</h2>
<p>file(3tcl), cd(3tcl), glob(3tcl), filename(3tcl)</p> <h2>KEYWORDS</h2>
<p>working directory</p>
