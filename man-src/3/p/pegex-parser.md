---
title: "Pegex::Parser(3)"
name: "pegex-parser"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pegex-parser/"
description: "Pegex::Parser – Pegex Parser Runtime"
---

<p>Pegex::Parser – Pegex Parser Runtime</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pegex::Parser;
    use SomeGrammarClass;
    use SomeReceiverClass;
    my $parser = Pegex::Parser-&gt;new(
        grammar =&gt; SomeGrammarClass-&gt;new,
        receiver =&gt; SomeReceiverClass-&gt;new,
    );
    my $result = $parser-&gt;parse($SomeInputText);</code></pre><h2>DESCRIPTION</h2>
<p>Pegex::Parser is the Pegex component that provides the parsing engine runtime. It requires a Grammar object and a Receiver object. It's &quot;parse()&quot; method takes an input that is expected to be matched by the grammar, and applies the grammar rules to the input. As the grammar is applied, the receiver is notified of matches. The receiver is free to do whatever it wishes, but often times it builds the data into a structure that is commonly known as a Parse Tree.</p>
<p>When the parse method is complete it returns whatever object the receiver has provided as the final result. If the grammar fails to match the input along the way, the parse method will throw an error with much information about the failure.</p> <h2>ATTRIBUTES</h2>
<p>The Pegex::Parser &quot;new&quot; object constructor takes these attributes:</p>
<dl> 
<dt>&quot;grammar&quot;</dt> 
<dd>A Pegex::Grammar object. Required.</dd> 
<dt>&quot;receiver&quot;</dt> 
<dd>A Pegex::Receiver object.</dd> 
<dt>&quot;debug&quot;</dt> 
<dd>Boolean. Turn on debugging. Default false.</dd> 
<dt>&quot;recursion_limit&quot;</dt> 
<dd>Integer. Recursion level to terminate on. Default 0 (off).</dd> 
<dt>&quot;recursion_warn_limit&quot;</dt> 
<dd>Integer. Recursion level to warn on. Default 0 (off).</dd> 
<dt>&quot;iteration_limit&quot;</dt> 
<dd>Integer. Number of matches to try before terminating. Default 0 (off).</dd>
</dl> <h2>DEBUGGING</h2>
<p>Pegex::Parser currently has 4 settings that are useful for debugging. These can be set as Pegex::Parser object attributes, global variables or environment variables:</p>
<dl> 
<dt>&quot;debug&quot; or $Pegex::Parser::Debug or $ENV{PERL_PEGEX_DEBUG}</dt> 
<dd>If set to a true value, it enables very useful trace messages for every internal match operation.</dd> 
<dt>&quot;recursion_limit&quot; or &quot;Pegex::Parser::RecursionLimit&quot; or $ENV{PERL_PEGEX_RECURSION_LIMIT}</dt> 
<dd>If set to a number greater than 0, Pegex::Parser will terminate after that recursion level number is reached.</dd> 
<dt>&quot;recursion_warn_limit&quot; or &quot;Pegex::Parser::RecursionWarnLimit&quot; or $ENV{PERL_PEGEX_RECURSION_WARN_LIMIT}</dt> 
<dd>If set to a number greater than 0, Pegex::Parser will issue a warning every time that recursion level number is reached.</dd> 
<dt>&quot;iteration_limit&quot; or &quot;Pegex::Parser::IterationLimit&quot; or $ENV{PERL_PEGEX_ITERATION_LIMIT}</dt> 
<dd>If set to a number greater than 0, Pegex::Parser will terminate after that number of matches has been attempted.</dd> 
<dt>&quot;debug_indent&quot; or $Pegex::Parser::DebugIndent or $ENV{PERL_PEGEX_DEBUG_INDENT}</dt> 
<dd>Tells the parser how many spaces should be used for indenting debugging output. Default is 1.</dd> 
<dt>&quot;debug_color&quot; or $Pegex::Parser::DebugColor or $ENV{PERL_PEGEX_DEBUG_COLOR}</dt> 
<dd>If enabled, it will color &quot;got&quot; and &quot;not&quot; events in the debugging output (&quot;bright_green&quot; and &quot;bright_red&quot; respectively). Color will be enabled by default for debugging. It requires Term::ANSIColor.</dd>
</dl> <dl> 
<dt>&quot;always&quot; or 1</dt> 
<dd>Color is enabled.</dd> 
<dt>&quot;auto&quot;</dt> 
<dd>Color is enabled when STDERR is a tty.</dd> 
<dt>&quot;never&quot; or 0</dt> 
<dd>Color is disabled.</dd>
</dl> <p>You can configure the specific colors used by appending them like this:</p>

<pre>    PERL_PEGEX_DEBUG_COLOR='always, cyan bold, black on_yellow'
</pre>
<p>For available colors, see Term::ANSIColor</p> <p>Note: Using these variables incurs a slight performance hit, but if you don't <br/> use them all the debugging code is optimized away.</p> <h2>SEE ALSO</h2>
<ul> <li>Pegex::Grammar</li> <li>Pegex::Receiver</li>
</ul> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010-2020. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
