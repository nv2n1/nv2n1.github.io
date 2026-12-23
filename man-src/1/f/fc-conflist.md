---

title: "fc-conflist(1)"
name: "fc-conflist"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fc-conflist/"
description: "fc-conflist – list the configuration files processed by Fontconfig"
---

<p>fc-conflist – list the configuration files processed by Fontconfig</p> <h2>SYNOPSIS</h2>
<pre><code>fc-conflist [ -Vh ]
  
   [ --version ] [ --help ]</code></pre><h2>DESCRIPTION</h2>
<p><b>fc-conflist</b> prints an annotated list of all the configuration files processed by Fontconfig.</p>
<p>The output is a `-' or `+' depending on whether the file is ignored or processed, a space, the file's path, a colon and space, and the description from the file or `No description' if none is present.</p>
<p>The order of files looks like how fontconfig actually processes them except one contains &lt;include&gt; element. In that case, it will be shown after processing all the sub directories where is targeted by &lt;include&gt;.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-V --version </b></dt> 
<dd>Show version of the program and exit.</dd> 
<dt><b>-h --help </b></dt> 
<dd>Show summary of options.</dd>
</dl> <h2>RETURN CODES</h2>
<p><b>fc-conflist</b> returns error code 0 for successful parsing, or 1 if any errors occurred or if at least one font face could not be opened.</p> <h2>AUTHOR</h2>
<p>This manual page was updated by Akira TAGOH &lt;akira@tagoh.org&gt;.</p>
