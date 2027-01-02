---
title: "Badger::Logic(3)"
name: "badger-logic"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-logic/"
description: "Badger::Logic – parse and evaluate simple logical expressions"
---

<p>Badger::Logic – parse and evaluate simple logical expressions</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Logic 'Logic';
    my $logic  = Logic('animal and (eats_nuts or eats_berries)');
    my $values = {
        animal    =&gt; 1,
        eats_nuts =&gt; 1,
    }
    if ($logic-&gt;test($values)) {
        print "This is an animal that eats nuts or berries\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a simple parser and evaluator for boolean logic expressions. It evolved from a piece of code that I originally wrote to handle role-based authentication in web applications.</p> <h2>EXPORTABLE SUBROUTINES</h2> <h3>LOGIC</h3>
<p>This is a shortcut alias to &quot;Badger::Logic&quot;.</p>

<pre>    use Badger::Logic 'LOGIC';
    my $logic = LOGIC-&gt;new($expr);      # same as Badger::Logic-&gt;new($expr);
</pre> <h3><b>Logic()</b></h3>
<p>This subroutine returns the name of the &quot;Badger::Logic&quot; class when called without arguments. Thus it can be used as an alias for &quot;Badger::Logic&quot; as per LOGIC.</p>

<pre>    use Badger::Logic 'Logic';
    my $logic = Logic-&gt;new($expr);      # same as Badger::Logic-&gt;new($expr);
</pre>
<p>When called with arguments, it creates a new &quot;Badger::Logic&quot; object.</p>

<pre>    my $logic = Logic($expr);           # same as Badger::Logic-&gt;new($expr);
</pre> <h2>METHODS</h2> <h3>new($expr)</h3>
<p>Constructor method to create a new &quot;Badger::Logic&quot; object from an expression.</p>

<pre>    my $logic = Badger::Logic-&gt;new('animal and (cat or dog)');
</pre> <h3>evaluate($values) / test($values)</h3>
<p>Method to evaluate the expression. A reference to a hash array should be passed containing the values that the expression can test.</p>

<pre>    my $values = {
        animal =&gt; 1,
        cat    =&gt; 1,
    };
    if ($logic-&gt;evaluate($values)) {
        print &quot;This animal is a cat or a dog\n&quot;;
    }
</pre> <h3><b>tree()</b></h3>
<p>Returns a reference to the root of a tree of &quot;Badger::Logic::Node&quot; objects that represent the parsed expression.</p> <h3><b>text()</b></h3>
<p>Returns a text representation of the logic expression.</p> <h2>INTERNAL METHODS</h2> <h3>parse($text)</h3>
<p>Main method to parse a logical expression. This calls <b>parse_expr()</b> and then checks that all of the text has been successfully parsed. It returns a reference to a &quot;Badger::Logic::Node&quot; object.</p> <h3>parse_expr($text)</h3>
<p>Method to parse a binary expression.</p> <h3>parse_unary($text)</h3>
<p>Method to parse a unary expression.</p> <h3>parse_term($text)</h3>
<p>Method to parse a single term in a logical expression.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2009 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
