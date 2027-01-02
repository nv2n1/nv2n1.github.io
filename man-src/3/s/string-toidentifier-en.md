---
title: "String::ToIdentifier::EN(3)"
name: "string-toidentifier-en"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-toidentifier-en/"
description: "String::ToIdentifier::EN – Convert Strings to English Program Identifiers"
---

<p>String::ToIdentifier::EN – Convert Strings to English Program Identifiers</p> <h2>SYNOPSIS</h2>
<pre><code>    use utf8;
    use String::ToIdentifier::EN 'to_identifier';
    to_identifier 'foo-bar';             # fooDashBar
    to_identifier 'foo-bar', '_';        # foo_dash_bar
    to_identifier 'foo.bar', '_';        # foo_dot_bar
    to_identifier "foo\x{4EB0}bar";      # fooJingBar
    to_identifier "foo\x00bar";          # fooNullCharBar
    to_identifier "foo\x00\x00bar";      # foo2NullCharsBar
    to_identifier "foo\x00\x00bar", '_'; # foo_2_null_chars_bar
    {
        no utf8;
        to_identifier "foo\xFF\xFFbar.baz";      # foo_2_0xFF_BarDotBaz
        to_identifier "foo\xFF\xFFbar.baz", '_'; # foo_2_0xFF_bar_dot_baz
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a utility method, &quot;to_identifier&quot; for converting an arbitrary string into a readable representation using the ASCII subset of &quot;\w&quot; for use as an identifier in a computer program. The intent is to make unique identifier names from which the content of the original string can be easily inferred by a human just by reading the identifier.</p>
<p>If you need the full set of &quot;\w&quot; including Unicode, see the subclass String::ToIdentifier::EN::Unicode.</p>
<p>Currently, this process is one way only, and will likely remain this way.</p>
<p>The default is to create camelCase identifiers, or you may pass in a separator char of your choice such as &quot;_&quot;.</p>
<p>Binary char groups will be separated by &quot;_&quot; even in camelCase identifiers to make them easier to read, e.g.: &quot;foo_2_0xFF_Bar&quot;.</p> <h2>EXPORT</h2>
<p>Optionally exports the &quot;to_identifier&quot; function.</p> <h2>SUBROUTINES</h2> <h3>to_identifier</h3>
<p>Takes the string to be converted to an identifier, and optionally a separator char such as &quot;_&quot;. If a separator char is not provided, a camelCase identifier will be returned.</p> <h2>METHODS</h2> <h3>string_to_identifier</h3>
<p>The class method version of &quot;to_identifier&quot;, if you want to use the object oriented interface.</p> <h2>SEE ALSO</h2>
<p>String::ToIdentifier::EN::Unicode, Text::Unidecode, Lingua::EN::Inflect::Phrase</p> <h2>AUTHOR</h2>
<p>Rafael Kitover, &quot;&lt;rkitover@gmail.com&gt;&quot;</p> <h2>REPOSITORY</h2>
<p>&lt;http://github.com/rkitover/string-toidentifier-en&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2018 Rafael Kitover &lt;rkitover@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
