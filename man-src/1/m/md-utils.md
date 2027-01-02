---
title: "md-utils(1)"
name: "md-utils"
section: "1"
letter: "m"
url: "/docs/linux/man/1-md-utils/"
description: "md-utils – Render markdown as HTML"
---

<p>md-utils – Render markdown as HTML</p> <h2>USAGE</h2>
<pre> md-utils.pl options [markdown-file]
</pre>
<p>Utility to add a table of contents and other goodies to your GitHub flavored markdown.</p>
<ul> <li>@TOC@ where you want to see your TOC.</li> <li>@TOC_BACK@ to insert an internal link to TOC</li> <li>@DATE(format-str)@ where you want to see a formatted date</li> <li>@GIT_USER@ where you want to see your git user name</li> <li>@GIT_EMAIL@ where you want to see your git email address</li> <li>the --render option to render the HTML for the markdown</li>
</ul> <h3>Examples</h3>
<pre> md-utils.pl README.md.in &gt; README.md
 md-utils.pl -r README.md.in
</pre> <h3>Options</h3>
<pre> -B, --body     default is to add body tag, use --nobody to prevent    
 -b, --both     interpolates intermediate file and renders HTML
 -c, --css      css file
 -e, --engine   github, text_markdown (default: text_markdown)
 -h             help
 -i, --infile   input file, default: STDIN
 -m, --mode     for GitHub API mode is 'gfm' or 'markdown' (default: markdown)
 -n, --no-titl  do not print a title for the TOC
 -o, --outfile  outfile, default: STDOUT
 -r, --render   render only, does NOT interpolate keywords
 -R, --raw      return raw HTML from engine
 -t, --title    string to use for a custom title, default: &quot;Table of Contents&quot;
 -v, --version  version
 -N, --nocss    do not add any CSS link
</pre> <h3>Tips</h3>
<ul> <li>Use !# to prevent a header from being include in the table of contents. <p>Add your own custom back to TOC message @TOC_BACK(Back to Index)@</p> </li> <li>Date format strings are based on format strings supported by the Perl module 'Date::Format'. <p>The default format is %Y-%m-%d if not format is given.</p> </li> <li>use the --nobody tag to return the HTML without the &lt;html&gt;&lt;body&gt;&lt;/body&gt;&lt;/html&gt; <br/> wrapper. <p>&quot;--raw&quot; mode will also return HTML without wrapper.</p> </li>
</ul>
