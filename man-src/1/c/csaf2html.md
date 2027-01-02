---
title: "csaf2html(1)"
name: "csaf2html"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csaf2html/"
description: "csaf2html – Convert CSAF documents in HTML"
---

<p>csaf2html – Convert CSAF documents in HTML</p> <h2>SYNOPSIS</h2>
<pre><code>    csaf2html --file FILE
    csaf2html [--help|--man|--version]
    Options:
      -f, --file=FILE               Input CSAF document
      -o, --output=FILE             Output filename
      -t, --template=NAME,PATH      Template name or path
      -v, --verbose                 Verbose
          --help                    Brief help message
          --man                     Full documentation
          --version                 Print version</code></pre><h2>DESCRIPTION</h2>
<p>&quot;csaf2html&quot; Convert CSAF documents in HTML</p> <h2>EXAMPLES</h2>
<p>Converts the CSAF document and writes the rendered HTML content to STDOUT:</p>

<pre>    $ csaf2html -f csaf-document.json
</pre>
<p>Converts the CSAF document and writes the rendered HTML content to a file:</p>

<pre>    $ csaf2html -f csaf-document.json -o csaf-document.html
</pre>
<p>Use a custom template file (See &quot;Template Toolkit Documentation&quot;):</p>

<pre>    $ csaf2html -f csaf-document.json -t my-cool-template.tt2
</pre> <h2>SEE ALSO</h2>
<p>csaf-validator</p> <h2>AUTHOR</h2>
<p>Giuseppe Di Terlizzi &lt;https://metacpan.org/author/gdt&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2023-2025 Giuseppe Di Terlizzi &lt;https://metacpan.org/author/gdt&gt;</p>
<p>You may use and distribute this module according to the same terms that Perl is distributed under.</p>
