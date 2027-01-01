---
title: "CGI::Pretty(3)"
name: "cgi-pretty"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-pretty/"
description: "CGI::Pretty – module to produce nicely formatted HTML code"
---

<p>CGI::Pretty – module to produce nicely formatted HTML code</p> <h2>CGI::Pretty IS DEPRECATED</h2>
<p>It will be removed from the CGI distribution in a future release, so you should no longer use it and remove it from any code that currently uses it.</p>
<p>For now it has been reduced to a shell to prevent your code breaking, but the &quot;pretty&quot; functions will no longer output &quot;pretty&quot; HTML.</p> <h2>Alternatives</h2>
<p>HTML::HTML5::Parser + HTML::HTML5::Writer + XML::LibXML::PrettyPrint:</p>

<pre>    print HTML::HTML5::Writer-&gt;new(
        start_tags =&gt; 'force',
        end_tags   =&gt; 'force',
    )-&gt;document(
        XML::LibXML::PrettyPrint-&gt;new_for_html( indent_string =&gt; &quot;\t&quot; )
        -&gt;pretty_print(
            HTML::HTML5::Parser-&gt;new-&gt;parse_string( $html_string )
        )
    );
</pre>
<p>Marpa::R2::HTML (see the html_fmt script for examples)</p>
<p>HTML::Tidy</p>
<p>HTML::Parser</p>
