---
title: "Text::Markdown::Discount(3)"
name: "text-markdown-discount"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-markdown-discount/"
description: "Text::Markdown::Discount – fast function for converting markdown to HTML (requires C compiler)"
---

<p>Text::Markdown::Discount – fast function for converting markdown to HTML (requires C compiler)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::Markdown::Discount;
  my $html = markdown($text)</code></pre><h2>DESCRIPTION</h2>
<p>Text::Markdown::Discount is a perl interface to the &quot;Discount&quot; library, a C implementation of John Gruber's &quot;markdown&quot;.</p>
<p>It is the fastest of the Perl modules available for converting markdown: see the list in &quot;SEE ALSO&quot;. It passes Gruber's Markdown testsuite.</p>
<p>Given that the performance of Discount, Text::Markdown::Discount processes markdown formatted text quickly and passes the Markdown test suite at &lt;http://daringfireball.net/projects/downloads/MarkdownTest_1.0.zip&gt;</p>
<p>The interface of the markdown() function in this module is not compatible with the markdown() function in Text::Markdown.</p> <h3>EXPORT</h3>
<p><i>markdown</i> is exported by default.</p> <h3>FUNCTION</h3>
<dl> 
<dt>Text::Markdown::Discount::with_html5_tags()</dt> 
<dd>This function enables html5 block-level elements support. Text::Markdown::Discount::markdown() will handle these html5 tags as block elements: aside, footer, header, hgroup, nav, section, article. <p><b>NOTE</b>: There is no way to disable/re-enable this feature in one process right now.</p>  <pre>  use Text::Markdown::Discount;
  Text::Markdown::Discount::with_html5_tags();
  my $html = markdown('&lt;article&gt;content&lt;/article&gt;');
  #
  # In $html, &lt;article&gt; tag won't be wrapped with &lt;p&gt; tag
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>There are other modules on CPAN for converting Markdown:</p>
<ul> <li>Text::Markdown is a pure-perl markdown converter.</li> <li>Markdent is a toolkit for parsing markdown, which can also be used to convert markdown to HTML.</li> <li>Text::Markup is a converter than can handle a number of input formats, including markdown.</li> <li>Text::MultiMarkdown converts MultiMarkdown (a superset of the original markdown format) to HTML.</li>
</ul>
<p>Additional markdown resources:</p>
<ul> <li>Discount &lt;http://www.pell.portland.or.us/~orc/Code/markdown/&gt; - David Loren Parsons's library for converting markdown, written in C.</li> <li>Markdown definition &lt;http://daringfireball.net/projects/markdown/&gt; - John Gruber's original definition of the markdown format.</li> <li>Markdown testsuite &lt;http://daringfireball.net/projects/downloads/MarkdownTest_1.0.zip&gt; - John Gruber's testsuite for markdown.</li> <li>Markdown modules &lt;http://neilb.org/reviews/markdown.html&gt; - a review of all Perl modules for handling markdown, written by Neil Bowers.</li>
</ul> <h2>AUTHOR</h2>
<p>Masayoshi Sekimura, &lt;sekimura@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2013 by Masayoshi Sekimura</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p>
<p>This product includes software developed by David Loren Parsons &lt;http://www.pell.portland.or.us/~orc&gt;</p>
