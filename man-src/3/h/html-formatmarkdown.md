---
title: "HTML::FormatMarkdown(3)"
name: "html-formatmarkdown"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formatmarkdown/"
description: "HTML::FormatMarkdown – Format HTML as Markdown"
---

<p>HTML::FormatMarkdown – Format HTML as Markdown</p> <h2>VERSION</h2>
<p>version 2.16</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTML::FormatMarkdown;
    my $string = HTML::FormatMarkdown-&gt;format_file(
        'test.html'
    );
    open my $fh, "&gt;", "test.md" or die "$!\n";
    print $fh $string;
    close $fh;</code></pre><h2>DESCRIPTION</h2>
<p>HTML::FormatMarkdown is a formatter that outputs Markdown.</p>
<p>HTML::FormatMarkdown is built on HTML::Formatter and documentation for that module applies to this - especially &quot;new&quot; in HTML::Formatter, &quot;format_file&quot; in HTML::Formatter and &quot;format_string&quot; in HTML::Formatter.</p> <h2>AUTHORS</h2>
<ul> <li>Nigel Metheringham &lt;nigelm@cpan.org&gt;</li> <li>Sean M Burke &lt;sburke@cpan.org&gt;</li> <li>Gisle Aas &lt;gisle@ActiveState.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Nigel Metheringham, 2002-2005 Sean M Burke, 1999-2002 Gisle Aas.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
