---

title: "fc-query(1)"
name: "fc-query"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fc-query/"
description: "fc-query – query font files"
---

<p>fc-query – query font files</p> <h2>SYNOPSIS</h2>
<pre><code>fc-query [ -Vh ]
  
   [ -b | --ignore-blanks ] [ -i index |
    --index index ] [ -f format |
    --format format ] [ --version ] [ --help
    ] font-file ...</code></pre><h2>DESCRIPTION</h2>
<p><b>fc-query</b> queries <i>font-file</i>(s) using the normal fontconfig rules and prints out font pattern for each face found. If <b>--index</b> is given, only one face of each file is queried, otherwise all faces are queried.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-b --ignore-blanks </b></dt> 
<dd>Ignore blanks to compute languages</dd> 
<dt><b>-i --index </b><i>index</i><b> </b></dt> 
<dd>Only query face indexed <i>index</i> of each file.</dd> 
<dt><b>-f --format </b><i>format</i><b> </b></dt> 
<dd>Format output according to the format specifier <i>format</i>.</dd> 
<dt><b>-V --version </b></dt> 
<dd>Show version of the program and exit.</dd> 
<dt><b>-h --help </b></dt> 
<dd>Show summary of options.</dd> 
<dt><b></b><i>font-file</i><b> </b></dt> 
<dd>Query <i>font-file</i> for font faces.</dd>
</dl> <h2>RETURN CODES</h2>
<p><b>fc-query</b> returns error code 0 for successful parsing, or 1 if any errors occurred or if at least one font face could not be opened.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fc-scan/">fc-scan</a></b>(1) <b><a href="/docs/linux/man/3-fcfreetypequery/">FcFreeTypeQuery</a></b>(3) <b><a href="/docs/linux/man/3-fcpatternformat/">FcPatternFormat</a></b>(3) <b><a href="/docs/linux/man/1-fc-cat/">fc-cat</a></b>(1) <b><a href="/docs/linux/man/1-fc-cache/">fc-cache</a></b>(1) <b><a href="/docs/linux/man/1-fc-list/">fc-list</a></b>(1) <b><a href="/docs/linux/man/1-fc-match/">fc-match</a></b>(1) <b><a href="/docs/linux/man/1-fc-pattern/">fc-pattern</a></b>(1)</p>
<p>The fontconfig user's guide &lt;URL:https://fontconfig.pages.freedesktop.org/fontconfig/fontconfig-user.html&gt;</p> <h2>AUTHOR</h2>
<p>This manual page was updated by Behdad Esfahbod &lt;behdad@behdad.org&gt;.</p>
