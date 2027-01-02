---
title: "Pegex::Module(3)"
name: "pegex-module"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pegex-module/"
description: "Pegex::Module – Base Class for Pegex Grammar Interface Modules"
---

<p>Pegex::Module – Base Class for Pegex Grammar Interface Modules</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyLanguage;
    use Pegex::Base;
    extends 'Pegex::Module';
    use Pegex::Parser;
    has parser_class =&gt; 'Pegex::Parser';
    has grammar_class =&gt; 'MyLanguage::Grammar';
    has receiver_class =&gt; 'MyLanguage::AST';
    1;</code></pre><h2>DESCRIPTION</h2>
<p>The module in the Synopsis above is a complete language parsing module. It just inherits from Pegex::Module, and then overrides the &quot;grammar_class&quot; and &quot;receiver_class&quot; attributes. Pegex::Module provides the &quot;parse()&quot; method.</p> <h2>XXX</h2>
<p>At this point you must specify the &quot;parser_class&quot; attribute as well. The inheritance of this default is not working.</p> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010-2020. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
