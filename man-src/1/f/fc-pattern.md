---

title: "fc-pattern(1)"
name: "fc-pattern"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fc-pattern/"
description: "fc-pattern – parse and show pattern"
---

<p>fc-pattern – parse and show pattern</p> <h2>SYNOPSIS</h2>
<pre><code>fc-pattern [ -cdVh ] [ --config ] [
    --default ] [ -f format | --format
    format ] [ --version ] [ --help ]
  
   [ pattern [ element ... ] 
  ]</code></pre><h2>DESCRIPTION</h2>
<p><b>fc-pattern</b> parses <i>pattern</i> (empty pattern by default) and shows the parsed result. If <b>--config</b> is given, config substitution is performed on the pattern before being displayed. If <b>--default</b> is given, default substitution is performed on the pattern before being displayed.</p>
<p>If any elements are specified, only those are printed.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-c --config </b></dt> 
<dd>Perform config substitution on pattern.</dd> 
<dt><b>-d --default </b></dt> 
<dd>Perform default substitution on pattern.</dd> 
<dt><b>-f --format </b><i>format</i><b> </b></dt> 
<dd>Format output according to the format specifier <i>format</i>.</dd> 
<dt><b>-V --version </b></dt> 
<dd>Show version of the program and exit.</dd> 
<dt><b>-h --help </b></dt> 
<dd>Show summary of options.</dd> 
<dt><b></b><i>pattern</i><b> </b></dt> 
<dd>Parses and displays <i>pattern</i> (uses empty pattern by default).</dd> 
<dt><b></b><i>element</i><b> </b></dt> 
<dd>If set, the <i>element</i> property is displayed for parsed pattern.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fcnameparse/">FcNameParse</a></b>(3) <b><a href="/docs/linux/man/3-fcconfigsubstitute/">FcConfigSubstitute</a></b>(3) <b><a href="/docs/linux/man/3-fcdefaultsubstitute/">FcDefaultSubstitute</a></b>(3) <b><a href="/docs/linux/man/3-fcpatternprint/">FcPatternPrint</a></b>(3) <b><a href="/docs/linux/man/3-fcpatternformat/">FcPatternFormat</a></b>(3) <b><a href="/docs/linux/man/1-fc-cat/">fc-cat</a></b>(1) <b><a href="/docs/linux/man/1-fc-cache/">fc-cache</a></b>(1) <b><a href="/docs/linux/man/1-fc-list/">fc-list</a></b>(1) <b><a href="/docs/linux/man/1-fc-match/">fc-match</a></b>(1) <b><a href="/docs/linux/man/1-fc-query/">fc-query</a></b>(1) <b><a href="/docs/linux/man/1-fc-scan/">fc-scan</a></b>(1)</p>
<p>The fontconfig user's guide &lt;URL:https://fontconfig.pages.freedesktop.org/fontconfig/fontconfig-user.html&gt;</p> <h2>AUTHOR</h2>
<p>This manual page was updated by Behdad Esfahbod &lt;behdad@behdad.org&gt;.</p>
