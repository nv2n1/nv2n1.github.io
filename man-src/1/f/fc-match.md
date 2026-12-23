---

title: "fc-match(1)"
name: "fc-match"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fc-match/"
description: "fc-match – match available fonts"
---

<p>fc-match – match available fonts</p> <h2>SYNOPSIS</h2>
<pre><code>fc-match [ -asvVh ] [ --all ] [ --sort
    ] [ --verbose ] [ -f format | --format
    format ] [ --version ] [ --help ]
  
   [ pattern [ element ... ] 
  ]</code></pre><h2>DESCRIPTION</h2>
<p><b>fc-match</b> matches <i>pattern</i> (empty pattern by default) using the normal fontconfig matching rules to find the best font available. If <b>--sort</b> is given, the sorted list of best matching fonts is displayed. The <b>--all</b> option works like <b>--sort</b> except that no pruning is done on the list of fonts.</p>
<p>If any elements are specified, only those are printed. Otherwise short file name, family, and style are printed, unless verbose output is requested.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-a --all </b></dt> 
<dd>Displays sorted list of best matching fonts, but do not do any pruning on the list.</dd> 
<dt><b>-s --sort </b></dt> 
<dd>Displays sorted list of best matching fonts.</dd> 
<dt><b>-v --verbose </b></dt> 
<dd>Print verbose output of the whole font pattern for each match, or <i>element</i>s if any is provided.</dd> 
<dt><b>-f --format </b><i>format</i><b> </b></dt> 
<dd>Format output according to the format specifier <i>format</i>.</dd> 
<dt><b>-V --version </b></dt> 
<dd>Show version of the program and exit.</dd> 
<dt><b>-h --help </b></dt> 
<dd>Show summary of options.</dd> 
<dt><b></b><i>pattern</i><b> </b></dt> 
<dd>Displays fonts matching <i>pattern</i> (uses empty pattern by default).</dd> 
<dt><b></b><i>element</i><b> </b></dt> 
<dd>If set, the <i>element</i> property is displayed for matching fonts.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>fc-match sans</b></dt> 
<dd>Display the best matching font categorized into sans-serif generic family, filtered by current locale</dd> 
<dt><b>fc-match sans:lang=en</b></dt> 
<dd>Display the best matching font categorized into sans-serif generic family, filtered by English language</dd> 
<dt><b>fc-match sans:lang=en:weight=bold</b></dt> 
<dd>Display the best matching font categorized into sans-serif generic family, filtered by English language and weight is bold.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fc-list/">fc-list</a></b>(1) <b><a href="/docs/linux/man/3-fcfontmatch/">FcFontMatch</a></b>(3) <b><a href="/docs/linux/man/3-fcfontsort/">FcFontSort</a></b>(3) <b><a href="/docs/linux/man/3-fcpatternformat/">FcPatternFormat</a></b>(3) <b><a href="/docs/linux/man/1-fc-cat/">fc-cat</a></b>(1) <b><a href="/docs/linux/man/1-fc-cache/">fc-cache</a></b>(1) <b><a href="/docs/linux/man/1-fc-pattern/">fc-pattern</a></b>(1) <b><a href="/docs/linux/man/1-fc-query/">fc-query</a></b>(1) <b><a href="/docs/linux/man/1-fc-scan/">fc-scan</a></b>(1)</p>
<p>The fontconfig user's guide &lt;URL:https://fontconfig.pages.freedesktop.org/fontconfig/fontconfig-user.html&gt;</p> <h2>AUTHOR</h2>
<p>This manual page was updated by Patrick Lam &lt;plam@csail.mit.edu&gt;.</p>
