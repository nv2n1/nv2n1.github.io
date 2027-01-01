---
title: "html2wiki(1)"
name: "html2wiki"
section: "1"
letter: "h"
url: "/docs/linux/man/1-html2wiki/"
description: "html2wiki – convert HTML into wiki markup"
---

<p>html2wiki – convert HTML into wiki markup</p> <h2>SYNOPSIS</h2>
<p>html2wiki [options] [file]</p><p>Commonly used options:</p><pre><code>    --dialect=dialect    Dialect name, e.g. "MediaWiki" (required unless
                         the WCDIALECT environment variable is used)
    --encoding=encoding  Source encoding (default is 'utf-8')
    --base-uri=uri       Base URI for relative links
    --wiki-uri=uri       URI fragment for wiki links
    --wrap-in-html       Wrap input in &lt;html&gt; and &lt;/html&gt; (enabled by default).
                         Use --no-wrap-in-html to disable.
    --escape-entities    Escape HTML entities within text elements (enabled by
                         default). Use --no-escape-entities to disable.
    --list               List installed dialects and exit
    --options            List all recognized options (except for negations
                         such as --no-wrap-in-html)
    --help               Show this message and exit
    Additional options, including those corresponding to dialect
    attributes, are also supported. Consult the html2wiki man page for
    details.</code></pre><p>Example:</p><pre><code>    html2wiki --dialect MediaWiki --encoding iso-8859-1 \
        --base-uri http://en.wikipedia.org/wiki/ \
        --wiki-uri http://en.wikipedia.org/wiki/ \
        input.html &gt; output.wiki</code></pre><h2>DESCRIPTION</h2>
<p>&quot;html2wiki&quot; is a command-line interface to HTML::WikiConverter, which it uses to convert HTML to wiki markup.</p> <h2>DIALECTS</h2>
<p>If the dialect you provide in &quot;--dialect&quot; is not installed on your system (e.g. if you specify &quot;MediaWiki&quot; but have not installed its dialect module, HTML::WikiConverter::MediaWiki) a fatal error will be issued. Use &quot;html2wiki --list&quot; to list all available dialects on your system. Additional dialects may be downloaded from the CPAN.</p> <h2>OPTIONS</h2> <h3>Correspondence of options and attributes</h3>
<p>Each of the options accepted by &quot;html2wiki&quot; corresponds to an HTML::WikiConverter attribute. Commonly used options described in &quot;html2wiki --help&quot; therefore correspond to attributes discussed in &quot;ATTRIBUTES&quot; in HTML::WikiConverter. That section also contains other attributes that may be used as &quot;html2wiki&quot; command-line options.</p> <h3>Mapping an attribute name to an option name</h3>
<p>While related, option names are not identical to their corresponding attribute names. The only difference is that attribute names use underscores to separate words while option names use hyphens. For example, the &quot;base_uri&quot; attribute corresponds to the &quot;--base-uri&quot; command-line option.</p> <h3>Additional options defined in dialect modules</h3>
<p>Individual dialects may define their own attributes, and therefore make available their own command-line options to &quot;html2wiki&quot;, in addition to the ones defined by &quot;HTML::WikiConverter&quot;. The same rules described above apply for converting between these attribute names and their corresponding command-line option names. For example, Markdown supports an &quot;unordered_list_style&quot; attribute that takes a string value. To use this attribute on the command line, one would use the &quot;--unordered-list-style&quot; option. Consult individual dialect man pages for a list of supported attributes.</p> <h3>Options that are enabled by default</h3>
<p>Attributes that take boolean values may be enabled by default. The &quot;wrap_in_html&quot; attribute is one such example. Because of this, &quot;html2wiki&quot; will effectively behave by default as if &quot;--wrap-in-html&quot; had been specified in every invocation. If this is not desired, the option name may be prefixed with &quot;no-&quot; to disable the option, as in &quot;--no-wrap-in-html&quot;.</p> <h3>Options that take multiple values</h3>
<p>Some attributes (eg, &quot;wiki_uri&quot; and &quot;strip_tags&quot;) accept an array of values. To accommodate this in &quot;html2wiki&quot;, such options can be specified more than once on the command line. For example, to specify that only comment and script elements should be stripped from HTML:</p>

<pre>  % html2wiki --strip-tags ~comment --strip-tags script ...
</pre> <h2>INPUT/OUTPUT</h2>
<p>Input is taken from STDIN, so you may pipe the output from another program into &quot;html2wiki&quot;. For example:</p>

<pre>  curl http://example.com/input.html | html2wiki --dialect MediaWiki
</pre>
<p>You may also specify a file to read HTML from:</p>

<pre>  html2wiki --dialect MediaWiki input.html
</pre>
<p>Output is sent to STDOUT, though you may redirect it on the command line:</p>

<pre>   html2wiki --dialect MediaWiki input.html &gt; output.wiki
</pre>
<p>Or you may pipe it into another program:</p>

<pre>   html2wiki --dialect MediaWiki input.html | less
</pre> <h2>AUTHOR</h2>
<p>David J. Iberri, &quot;&lt;diberri@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006 David J. Iberri, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>HTML::WikiConverter</p>
