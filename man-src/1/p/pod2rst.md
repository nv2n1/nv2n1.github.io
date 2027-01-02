---
title: "pod2rst(1)"
name: "pod2rst"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pod2rst/"
description: "pod2rst – convert .pod files to .rst files"
---

<p>pod2rst – convert .pod files to .rst files</p> <h2>SYNOPSIS</h2>
<pre><code>pod2rst --infile=&lt;name&gt; --outfile=&lt;name&gt; --title=&lt;name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Converts files containing POD to reStructuredText format for input to Sphinx.</p> <h2>ARGUMENTS</h2>
<p>&quot;pod2rst&quot; takes the following arguments:</p>
<dl> 
<dt>infile</dt> 
<dd> <pre> --infile=&lt;name&gt;
    </pre> <p>Specifies the pod file to convert. Input is taken from stdin by default.</p> </dd> 
<dt>outfile</dt> 
<dd> <pre> --outfile=&lt;name&gt;
    </pre> <p>Specifies the reStructuredText file to create. Output goes to stdout by default.</p> </dd> 
<dt>title</dt> 
<dd> <pre> --title=&lt;title&gt;
    </pre> <p>Specifies the section title for the file.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Pod::POM::View::Restructured, pod2html</p>
<p>Sphinx: &lt;https://www.sphinx-doc.org/&gt;</p> <h2>AUTHOR</h2>
<p>Don Owens &lt;don@regexguy.com&gt;</p> <h2>COPYRIGHT</h2>
<p>This software is copyright (c) 2010 by Don Owens &lt;don@regexguy.com&gt;.</p>
<p>This software is available under the same terms as the perl 5 programming language system itself.</p> <h2>VERSION</h2>
<p>1.000004</p>
