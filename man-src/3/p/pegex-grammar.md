---
title: "Pegex::Grammar(3)"
name: "pegex-grammar"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pegex-grammar/"
description: "Pegex::Grammar – Pegex Grammar Base Class"
---

<p>Pegex::Grammar – Pegex Grammar Base Class</p> <h2>SYNOPSIS</h2>
<p>Define a Pegex grammar (for the Foo syntax):</p><pre><code>    package Pegex::Foo::Grammar;
    use base 'Pegex::Base';
    extends 'Pegex::Grammar';
    has text =&gt; q{
    foo: bar baz
    ... rest of Foo grammar ...
    };</code></pre><p>then use it to parse some Foo:</p><pre><code>    use Pegex::Parser;
    my $parse_tree = Pegex::Parser-&gt;new(
        grammar =&gt; 'Pegex::Foo::Grammar',
        receiver =&gt; 'Pegex::Tree',
    )-&gt;parse('my/file.foo');</code></pre><h2>DESCRIPTION</h2>
<p>Pegex::Grammar is a base class for defining your own Pegex grammar classes. You just need to provide the grammar view the &quot;text&quot; or the &quot;file&quot; attributes.</p>
<p>When Pegex::Parser uses your grammar, it will want it in the tree (compiled) form, so Pegex::Grammar provides automatic compilation support.</p> <h2>PROPERTIES AND METHODS</h2>
<dl> 
<dt>tree</dt> 
<dd>This is the data structure containing the compiled grammar for your syntax. It is usually produced by &quot;Pegex::Compiler&quot;. You can inline it in the &quot;tree&quot; method, or else the &quot;make_tree&quot; method will be called to produce it. <p>The &quot;make_tree&quot; method will call on Pegex::Compiler to compile the &quot;text&quot; property by default. You can define your own &quot;make_tree&quot; method to do override this behavior.</p> <p>Often times you will want to generate your own Pegex::Grammar subclasses in an automated fashion. The Pegex and TestML modules do this to be performant. This also allows you to keep your grammar text in a separate file, and often in a separate repository, so it can be shared by multiple programming language's module implementations.</p> <p>See &lt;https://github.com/ingydotnet/pegex-pgx&gt; and &lt;https://github.com/ingydotnet/pegex-pm/blob/master/lib/Pegex/Pegex/Grammar.pm&gt;.</p> </dd> 
<dt>text</dt> 
<dd>This is simply the text of your grammar, if you define this, you should (probably) not define the &quot;tree&quot; property. This grammar text will be automatically compiled when the &quot;tree&quot; is required.</dd> 
<dt>file</dt> 
<dd>This is the file where your Pegex grammar lives. It is usually used when you are making a Pegex module. The path is relative to your top level module directory.</dd> 
<dt>make_tree</dt> 
<dd>This method is called when the grammar needs the compiled version.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010-2020. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
