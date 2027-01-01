---
title: "bibcop(1)"
name: "bibcop"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bibcop/"
description: "bibcop – Style Checker and Fixer of BibTeX Files (.bib)"
---

<p>bibcop – Style Checker and Fixer of BibTeX Files (.bib)</p> <h2>SYNOPSIS</h2>
<pre><code>bibcop [&lt;options&gt;] &lt;.bib file path&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The bibcop tool is a Perl script for checking the quality of BibTeX bibliography files (.bib) and automatically fixing found inconsistencies. It is not only a command line tool, but a LaTeX package, which can check the quality of a .bib file during the rendering of a LaTeX document. All found issues are reported as LaTeX warnings.</p> <h2>OPTIONS</h2>
<p>Various options apply:</p>
<dl> 
<dt>--version</dt> 
<dd>Print the version of the tool</dd> 
<dt>--help</dt> 
<dd>Print the help screen</dd> 
<dt>--fix</dt> 
<dd>Auto-fix all issues and print new content to the console</dd> 
<dt>--in-place</dt> 
<dd>When used with --fix, modifies the file in place</dd> 
<dt>--latex</dt> 
<dd>Print everything in LaTeX format</dd> 
<dt>--verbose</dt> 
<dd>Print debugging information too</dd>
</dl> <h2>AUTHOR</h2>
<p>Yegor Bugayenko (yegor256@gmail.com)</p> <h2>BUGS</h2>
<p>Please log issues on the GitHub homepage: https://github.com/yegor256/bibcop/issues.</p> <h2>SEE ALSO</h2>
<p>See bibcop.pdf for more details.</p>
