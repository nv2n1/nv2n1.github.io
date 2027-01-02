---
title: "Pegex(3)"
name: "pegex"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pegex/"
description: "Pegex – Acmeist PEG Parser Framework"
---

<p>Pegex – Acmeist PEG Parser Framework</p> <h2>VERSION</h2>
<p>This document describes Pegex version <b>0.75</b>.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pegex;
    my $result = pegex($grammar)-&gt;parse($input);</code></pre><p>or with options:</p><pre><code>    use Pegex;
    use ReceiverClass;
    my $parser = pegex($grammar, 'ReceiverClass');
    my $result = $parser-&gt;parse($input);</code></pre><p>or more explicitly:</p><pre><code>    use Pegex::Parser;
    use Pegex::Grammar;
    my $pegex_grammar = Pegex::Grammar-&gt;new(
        text =&gt; $grammar,
    );
    my $parser = Pegex::Parser-&gt;new(
        grammar =&gt; $pegex_grammar,
    );
    my $result = $parser-&gt;parse($input);</code></pre><p>or customized explicitly:</p><pre><code>    {
        package MyGrammar;
        use Pegex::Base;
        extends 'Pegex::Grammar';
        has text =&gt; "your grammar definition text goes here";
        has receiver =&gt; "MyReceiver";
    }
    {
        package MyReceiver;
        use base 'Pegex::Receiver';
        got_some_rule { ... }
        got_other_rule { ... }
    }
    use Pegex::Parser;
    my $parser = Pegex::Parser-&gt;new(
        grammar =&gt; MyGrammar-&gt;new,
        receiver =&gt; MyReceiver-&gt;new,
    );
    $parser-&gt;parse($input);
    my $result = $parser-&gt;receiver-&gt;data;</code></pre><h2>DESCRIPTION</h2>
<p>Pegex is an Acmeist parser framework. It allows you to easily create parsers that will work equivalently in lots of programming languages! The inspiration for Pegex comes from the parsing engine upon which the postmodern programming language <b>Perl 6</b> is based on. Pegex brings this beauty to the other <i>just</i>modern languages that have a normal regular expression engine available.</p>
<p>Pegex gets it name by combining Parsing Expression Grammars (PEG), with Regular Expressions (Regex). That's actually what Pegex does.</p>
<p>PEG is the cool new way to elegantly specify recursive descent grammars. The Perl 6 language is defined in terms of a self modifying PEG language called <b>Perl 6 Rules</b>. Regexes are familiar to programmers of most modern programming languages. Pegex defines a simple PEG syntax, where all the terminals are regexes. This means that Pegex can be quite fast and powerful.</p>
<p>Pegex attempts to be the simplest way to define new (or old) Domain Specific Languages (DSLs) that need to be used in several programming languages and environments. Things like JSON, YAML, Markdown etc. It also great for writing parsers/compilers that only need to work in one language.</p> <h2>USAGE</h2>
<p>The &quot;Pegex.pm&quot; module itself (this module) is just a trivial way to use the Pegex framework. It is only intended for the simplest of uses.</p>
<p>This module exports a single function, &quot;pegex&quot;, which takes a Pegex grammar string as input. You may also pass a receiver class name after the grammar.</p>

<pre>    my $parser = pegex($grammar, 'MyReceiver');
</pre>
<p>The &quot;pegex&quot; function returns a Pegex::Parser object, on which you would typically call the &quot;parse()&quot; method, which (on success) will return a data structure of the parsed data.</p>
<p>See Pegex::API for more details.</p> <h2>PEGEX DEBUGGING</h2>
<p>Pegex (Pegex::Parser) has many easy to use methods of debugging. See the &quot;Debugging&quot; section of Pegex::Parser for details.</p> <h2>SEE ALSO</h2>
<ul> <li>Pegex::Overview</li> <li>Pegex::API</li> <li>Pegex::Syntax</li> <li>Pegex::Tutorial</li> <li>Pegex::Resources</li> <li>Pegex::Parser</li> <li>&lt;http://github.com/ingydotnet/pegex-pm&gt;</li> <li>&lt;irc://freenode.net#pegex&gt;</li>
</ul> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010-2020. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
