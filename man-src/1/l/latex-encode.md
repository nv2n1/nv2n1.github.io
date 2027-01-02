---
title: "latex-encode(1)"
name: "latex-encode"
section: "1"
letter: "l"
url: "/docs/linux/man/1-latex-encode/"
description: "latex-encode – LaTeX-encode data"
---

<p>latex-encode – LaTeX-encode data</p> <h2>USAGE</h2>
<pre>  latex-encode [options] &lt;utf8-file &gt;latex-file
</pre> <h2>OPTIONS</h2>
<dl> 
<dt>&quot;-packages|-p&quot;</dt> 
<dd>rather than output the LaTeX-encoded version of the input, &quot;latex-encode&quot; outputs a list of the LaTeX packages that are required to typeset the encoded version of the input, one package per line</dd> 
<dt>&quot;-help|?&quot;</dt> 
<dd>output a help string</dd> 
<dt>&quot;-man&quot;</dt> 
<dd>display the man page for latex-encode</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This script converts utf-8 characters in its input to their LaTeX encodings using the &quot;LaTeX::Encode&quot; module, unless the &quot;-packages&quot; option is given, in which case it outputs a list of the LaTeX packages required to typeset the encoded bersion of the input.</p>       <h2>AUTHOR</h2>
<p>Andrew Ford &lt;a.ford@ford-mason.co.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2012 Andrew Ford. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
