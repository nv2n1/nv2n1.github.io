---
title: "HTML::FormatText::WithLinks::AndTables(3)"
name: "html-formattext-withlinks-andtables"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formattext-withlinks-andtables/"
description: "HTML::FormatText::WithLinks::AndTables – Converts HTML to Text with tables intact"
---

<p>HTML::FormatText::WithLinks::AndTables – Converts HTML to Text with tables intact</p> <h2>VERSION</h2>
<p>version 0.07</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTML::FormatText::WithLinks::AndTables;
    my $text = HTML::FormatText::WithLinks::AndTables-&gt;convert($html);</code></pre><p>Or optionally...</p><pre><code>    my $conf = { # same as HTML::FormatText excepting below
        cellpadding   =&gt; 2,  # defaults to 1
        no_rowspacing =&gt; 1,  # bool, suppress vertical space between table rows
    };
    my $text = HTML::FormatText::WithLinks::AndTables-&gt;convert($html, $conf);</code></pre><h2>DESCRIPTION</h2>
<p>This module was inspired by HTML::FormatText::WithLinks which has proven to be a useful `lynx -dump` work-alike. However one frustration was that no other HTML converters I came across had the ability to deal affectively with HTML &lt;TABLE&gt;s. This module can in a rudimentary sense do so. The aim was to provide facility to take a simple HTML based email template, and to also convert it to text with the &lt;TABLE&gt; structure intact for inclusion as &quot;multipart/alternative&quot; content. Further, it will preserve both the formatting specified by the &lt;TD&gt; tag's &quot;align&quot; attribute, and will also preserve multiline text inside of a &lt;TD&gt; element provided it is broken using &lt;BR/&gt; tags.</p> <h3>EXPORT</h3>
<p>None by default.</p> <h2>METHODS</h2> <h3>convert</h3> <h2>EXAMPLE</h2>
<p>Given the HTML below ...</p>

<pre>    &lt;HTML&gt;&lt;BODY&gt;
    &lt;TABLE&gt;
        &lt;TR&gt;
            &lt;TD ALIGN=&quot;right&quot;&gt;Name:&lt;/TD&gt;
            &lt;TD&gt;Mr. Foo Bar&lt;/TD&gt;
        &lt;/TR&gt;
        &lt;TR&gt;
            &lt;TD ALIGN=&quot;right&quot;&gt;Address:&lt;/TD&gt;
            &lt;TD&gt;
                #1-276 Quux Lane,     &lt;BR/&gt;
                Schenectady, NY, USA, &lt;BR/&gt;
                12345
            &lt;/TD&gt;
        &lt;/TR&gt;
        &lt;TR&gt;
            &lt;TD ALIGN=&quot;right&quot;&gt;Email:&lt;/TD&gt;
            &lt;TD&gt;&lt;a href=&quot;mailto:foo@bar.baz&quot;&gt;foo@bar.baz&lt;/a&gt;&lt;/TD&gt;
        &lt;/TR&gt;
    &lt;/TABLE&gt;
    &lt;/BODY&gt;&lt;/HTML&gt;
</pre>
<p>... the (default) return value of <b>convert()</b> will be as follows.</p>

<pre>       Name:  Mr. Foo Bar
    Address:  #1-276 Quux Lane,
              Schenectady, NY, USA,
              12345
      Email:  [1]foo@bar.baz
              1. mailto:foo@bar.baz
</pre> <h2>SEE ALSO</h2>
<pre>    HTML::FormatText::WithLinks
    HTML::TreeBuilder
</pre> <h2>CAVEATS</h2>
<pre>    * &lt;TH&gt; elements are treated identically to &lt;TD&gt; elements
    * It assumes a fixed width font for display of resulting text.
    * It doesn't work well on nested &lt;TABLE&gt;s or other nested blocks within &lt;TABLE&gt;s.
</pre> <h2>AUTHOR</h2>
<p>Shaun Fryer, &quot;&lt;pause.cpan.org at sourcery.ca&gt;&quot; (author emeritus)</p>
<p>Dale Evans, &quot;&lt;daleevans at cpan.org&gt;&quot; (current maintainer)</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-html-formattext-withlinks-andtables at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=HTML-FormatText-WithLinks-AndTables&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc HTML::FormatText::WithLinks::AndTables
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=HTML-FormatText-WithLinks-AndTables&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/HTML-FormatText-WithLinks-AndTables&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/HTML-FormatText-WithLinks-AndTables&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/HTML-FormatText-WithLinks-AndTables&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Everybody. :) &lt;http://en.wikipedia.org/wiki/Standing_on_the_shoulders_of_giants&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 Shaun Fryer, all rights reserved.</p>
<p>Copyright 2015 Dale Evans, all rights reserved</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
