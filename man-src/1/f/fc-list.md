---

title: "fc-list(1)"
name: "fc-list"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fc-list/"
description: "fc-list – list available fonts"
---

<p>fc-list – list available fonts</p> <h2>SYNOPSIS</h2>
<pre><code>fc-list [ -vVh ] [ --verbose ] [ -f
    format | --format format ] [
    -q | --quiet ] [ --version ] [ --help ]
  
   [ pattern [ element ... ] 
  ]</code></pre><h2>DESCRIPTION</h2>
<p><b>fc-list</b> lists fonts and styles available on the system for applications using fontconfig. If any elements are specified, only those are printed. Otherwise family and style are printed, unless verbose output is requested.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-v --verbose </b></dt> 
<dd>Print verbose output of the whole font pattern for each match, or <i>element</i>s if any is provided.</dd> 
<dt><b>-f --format </b><i>format</i><b> </b></dt> 
<dd>Format output according to the format specifier <i>format</i>.</dd> 
<dt><b>-q --quiet </b></dt> 
<dd>Suppress all normal output. returns 1 as the error code if no fonts matched.</dd> 
<dt><b>-V --version </b></dt> 
<dd>Show version of the program and exit.</dd> 
<dt><b>-h --help </b></dt> 
<dd>Show summary of options.</dd> 
<dt><b></b><i>pattern</i><b> </b></dt> 
<dd>If this argument is set, only fonts matching <i>pattern</i> are displayed.</dd> 
<dt><b></b><i>element</i><b> </b></dt> 
<dd>If set, the <i>element</i> property is displayed for matching fonts.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>fc-list</b></dt> 
<dd>Lists all font faces.</dd> 
<dt><b>fc-list :lang=hi</b></dt> 
<dd>Lists font faces that cover Hindi.</dd> 
<dt><b>fc-list : family style file spacing </b></dt> 
<dd>Lists the filename and spacing value for each font face. ``:'' is an empty pattern that matches all fonts.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fc-match/">fc-match</a></b>(1) <b><a href="/docs/linux/man/3-fcfontlist/">FcFontList</a></b>(3) <b><a href="/docs/linux/man/3-fcpatternformat/">FcPatternFormat</a></b>(3) <b><a href="/docs/linux/man/1-fc-cat/">fc-cat</a></b>(1) <b><a href="/docs/linux/man/1-fc-cache/">fc-cache</a></b>(1) <b><a href="/docs/linux/man/1-fc-pattern/">fc-pattern</a></b>(1) <b><a href="/docs/linux/man/1-fc-query/">fc-query</a></b>(1) <b><a href="/docs/linux/man/1-fc-scan/">fc-scan</a></b>(1)</p>
<p>The fontconfig user's guide &lt;URL:https://fontconfig.pages.freedesktop.org/fontconfig/fontconfig-user.html&gt;</p> <h2>AUTHOR</h2>
<p>This manual page was written by Keith Packard &lt;keithp@keithp.com&gt; and Josselin Mouette &lt;joss@debian.org&gt;.</p>
