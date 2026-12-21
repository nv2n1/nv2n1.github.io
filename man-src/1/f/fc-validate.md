---

title: "fc-validate(1)"
name: "fc-validate"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fc-validate/"
description: "fc-validate – validate font files"
---

<p>fc-validate – validate font files</p> <h2>SYNOPSIS</h2>
<pre><code>fc-validate [ -Vhv ]
  
   [ -i index | --index index ] [
    -l lang | --lang lang ] [
    --verbose ] [ --version ] [ --help ]
    font-file ...</code></pre><h2>DESCRIPTION</h2>
<p><b>fc-validate</b> validates <i>font-file</i>(s) if each fonts satisfies the language coverage according to the orthography files in fontconfig. If <b>--index</b> is given, only one face of each file is validated, otherwise all faces are validated.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-i --index </b><i>index</i><b> </b></dt> 
<dd>Only query face indexed <i>index</i> of each file.</dd> 
<dt><b>-l --lang </b><i>lang</i><b> </b></dt> 
<dd>Set <i>lang</i> as a language instead of current locale. this is used for <b>-m</b>.</dd> 
<dt><b>-v --verbose </b></dt> 
<dd>Show more detailed information.</dd> 
<dt><b>-V --version </b></dt> 
<dd>Show version of the program and exit.</dd> 
<dt><b>-h --help </b></dt> 
<dd>Show summary of options.</dd> 
<dt><b></b><i>font-file</i><b> </b></dt> 
<dd>Query <i>font-file</i> for font faces.</dd>
</dl> <h2>RETURN CODES</h2>
<p><b>fc-validate</b> returns error code 0 for successful parsing, or 1 if any errors occurred or if at least one font face could not be opened.</p> <h2>AUTHOR</h2>
<p>This manual page was updated by Akira TAGOH &lt;akira@tagoh.org&gt;.</p>
