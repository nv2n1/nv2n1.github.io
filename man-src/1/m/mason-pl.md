---
title: "mason.pl(1)"
name: "mason-pl"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mason-pl/"
description: "mason.pl – evaluate a mason template and output the result"
---

<p>mason.pl – evaluate a mason template and output the result</p> <h2>SYNOPSIS</h2>
<pre><code>   # Evaluate template from STDIN
   mason.pl [mason options] [--args json-string]
   # Evaluate template in string
   mason.pl [mason options] [--args json-string] -e "string"
   # Evaluate template in file
   mason.pl [mason options] [--args json-string] template-file</code></pre><h2>DESCRIPTION</h2>
<p>Reads a Mason template (component) from STDIN, a string, or a file. Runs the template and outputs the result to STDOUT.</p> <h2>MASON OPTIONS</h2>
<p>The following Mason options can be specified on the command line:</p>

<pre>    --data-dir /path/to/data_dir
    --plugins MyPlugin,MyOtherPlugin
</pre>
<p>The &quot;comp_root&quot; will be set to the directory of the template file or to a temporary directory if using STDIN. If not specified &quot;data_dir&quot; will be set to a temporary directory.</p> <h2>ADDITIONAL OPTIONS</h2>
<dl> 
<dt>--args json-string</dt> 
<dd>A hash of arguments to pass to the page component, in JSON form. e.g.  <pre>    --args '{&quot;count&quot;:5,&quot;names&quot;:[&quot;Alice&quot;,&quot;Bob&quot;]}'
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
