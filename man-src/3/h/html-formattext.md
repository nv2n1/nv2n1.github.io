---
title: "HTML::FormatText(3)"
name: "html-formattext"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formattext/"
description: "HTML::FormatText – Format HTML as plaintext"
---

<p>HTML::FormatText – Format HTML as plaintext</p> <h2>VERSION</h2>
<p>version 2.16</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTML::TreeBuilder;
    $tree = HTML::TreeBuilder-&gt;new-&gt;parse_file("test.html");
    use HTML::FormatText;
    $formatter = HTML::FormatText-&gt;new(leftmargin =&gt; 0, rightmargin =&gt; 50);
    print $formatter-&gt;format($tree);</code></pre><p>or, more simply:</p><pre><code>    use HTML::FormatText;
    my $string = HTML::FormatText-&gt;format_file(
        'test.html',
        leftmargin =&gt; 0, rightmargin =&gt; 50
        );</code></pre><h2>DESCRIPTION</h2>
<p>HTML::FormatText is a formatter that outputs plain text. All character attributes (bold/italic/underline) are ignored. Formatting of HTML tables and forms is not implemented.</p>
<p>HTML::FormatText is built on HTML::Formatter and documentation for that module applies to this - especially &quot;new&quot; in HTML::Formatter, &quot;format_file&quot; in HTML::Formatter and &quot;format_string&quot; in HTML::Formatter.</p>
<p>You might specify the following parameters when constructing the formatter:</p>
<dl> 
<dt><i>leftmargin</i> (alias <i>lm</i>)</dt> 
<dd>The column of the left margin. The default is 3.</dd> 
<dt><i>rightmargin</i> (alias <i>rm</i>)</dt> 
<dd>The column of the right margin. The default is 72.</dd>
</dl> <h2>SEE ALSO</h2>
<p>HTML::Formatter</p> <h2>AUTHORS</h2>
<ul> <li>Nigel Metheringham &lt;nigelm@cpan.org&gt;</li> <li>Sean M Burke &lt;sburke@cpan.org&gt;</li> <li>Gisle Aas &lt;gisle@ActiveState.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Nigel Metheringham, 2002-2005 Sean M Burke, 1999-2002 Gisle Aas.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
