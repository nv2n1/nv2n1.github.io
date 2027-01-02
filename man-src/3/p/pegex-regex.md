---
title: "Pegex::Regex(3)"
name: "pegex-regex"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pegex-regex/"
description: "Pegex::Regex – Use Pegex Like a Regex"
---

<p>Pegex::Regex – Use Pegex Like a Regex</p> <h2>SYNOPSIS</h2>
<pre><code>    {
        # Turn on Pegex regular expressions in lexical scope.
        use Pegex::Regex;
        my $grammar = qr{$grammar_text}x;
        $text =~ $grammar;
        my $result = \%/;
        # Turn off Pegex in this scope.
        no Pegex::Regex;
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is a trivial sugar module that lets you use Pegex parser grammars like regular expressions, if you're into that kind of thing.</p>
<p>This is basically a clone of Damian Conway's Regexp::Grammars module API. You put a grammar into a &quot;qr{...}x&quot; and apply it the input string you want to parse. If the parse is successful, you get a data structure of the content in &quot;%/&quot;.</p>
<p>IMHO, building a recursive descent parser entirely inside of a regular expression, is not the clearest way to code. But, of course, TMTOWTDI. :)</p> <h2>NOTE</h2>
<p>This module is just for experimental fun. See Pegex for the right way to use the Pegex parsing framework.</p> <h2>TMTOWTDI</h2>
<p>Here's a Pegex::Regex code snippet:</p>

<pre>    use Pegex::Regex;
    $text =~ qr{... Pegex grammar text ...};
    $data = \%/;
</pre>
<p>And the equivalent Pegex code:</p>

<pre>    use Pegex;
    my $data = pegex('... Pegex grammar text ...')-&gt;parse($text);
</pre> <h2>WARNING</h2>
<p>This gateway drug, er, module, technically should not even work.</p>
<p>It turns your &quot;grammar inside a regexp&quot; into a Pegex::Grammar using qr{} overloading, and then turns your regexp itself into a shim that calls the parse method for you. This is highly magical and technically makes a reentrant call to the regex engine, which is not supported yet. Use at your own risk.</p>
<p>Better yet, do yourself a favor and learn how to use the Pegex toolset without this ::Regex sugar. &quot;:-)&quot;</p> <h2>SEE ALSO</h2>
<ul> <li>Pegex</li> <li>Regexp::Grammars</li>
</ul> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010-2020. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
