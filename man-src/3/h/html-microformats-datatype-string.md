---
title: "HTML::Microformats::Datatype::String(3)"
name: "html-microformats-datatype-string"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-datatype-string/"
description: "HTML::Microformats::Datatype::String – text in a particular language"
---

<p>HTML::Microformats::Datatype::String – text in a particular language</p> <h2>SYNOPSIS</h2>
<pre><code> my $string = HTML::Microformats::Datatype::String
                -&gt;new('Bonjour', 'fr');
 print "$string\n";</code></pre><h2>DESCRIPTION</h2> <h3>Constructor</h3>
<dl> 
<dt>&quot;$str = HTML::Microformats::Datatype::String-&gt;new($text, [$lang])&quot;</dt> 
<dd>Creates a new HTML::Microformats::Datatype::String object.</dd>
</dl> <h3>Public Methods</h3>
<dl> 
<dt>&quot;$str-&gt;lang&quot;</dt> 
<dd>Return the language code.</dd> 
<dt>&quot;$str-&gt;to_string&quot;</dt> 
<dd>Return a plain (scalar) string.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt>&quot;$str = ms($text, [$element])&quot;</dt> 
<dd>Construct a new HTML::Microformats::Datatype::String object from a scalar, plus XML::LibXML::Element. If $element is undef, then returns the plain (scalar) string itself. <p>This function is exported by default.</p> <p>(Note: the name 'ms' originally stood for 'Magic String'.)</p> </dd> 
<dt>&quot;isms($str)&quot;</dt> 
<dd>Returns true iff $str is blessed as a HTML::Microformats::Datatype::String object. <p>This function is exported by default.</p> </dd> 
<dt>&quot;$c = concat($a, $b, [$reverse])&quot;</dt> 
<dd>Concatenates two strings. <p>If the language of string $b is null or the same as $a, then the resultant string has the same language as $a. Otherwise the result has no language.</p> <p>If $reverse is true, then the strings are concatenated with $b preceding $a.</p> <p>This function is not exported by default.</p> <p>Can also be used as a method:</p>  <pre> $c = $a-&gt;concat($b);
    </pre> </dd> 
<dt>&quot;compare($a, $b)&quot;</dt> 
<dd>Compares two strings alphabetically. Language is ignored. <p>Return values are as per 'cmp' (see perlfunc).</p> <p>This function is not exported by default.</p> <p>Can also be used as a method:</p>  <pre> $a-&gt;compare($b);
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats, HTML::Microformats::Datatype.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
