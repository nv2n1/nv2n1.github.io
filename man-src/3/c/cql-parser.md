---
title: "CQL::Parser(3)"
name: "cql-parser"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cql-parser/"
description: "CQL::Parser – compiles CQL strings into parse trees of Node subtypes."
---

<p>CQL::Parser – compiles CQL strings into parse trees of Node subtypes.</p> <h2>SYNOPSIS</h2>
<pre><code>    use CQL::Parser;
    my $parser = CQL::Parser-&gt;new();
    my $root = $parser-&gt;parse( $cql );</code></pre><h2>DESCRIPTION</h2>
<p>CQL::Parser provides a mechanism to parse Common Query Language (CQL) statements. The best description of CQL comes from the CQL homepage at the Library of Congress &lt;http://www.loc.gov/z3950/agency/zing/cql/&gt;</p>
<p>CQL is a formal language for representing queries to information retrieval systems such as web indexes, bibliographic catalogs and museum collection information. The CQL design objective is that queries be human readable and human writable, and that the language be intuitive while maintaining the expressiveness of more complex languages.</p>
<p>A CQL statement can be as simple as a single keyword, or as complicated as a set of compoenents indicating search indexes, relations, relational modifiers, proximity clauses and boolean logic. CQL::Parser will parse CQL statements and return the root node for a tree of nodes which describes the CQL statement. This data structure can then be used by a client application to analyze the statement, and possibly turn it into a query for a local repository.</p>
<p>Each CQL component in the tree inherits from CQL::Node and can be one of the following: CQL::AndNode, CQL::NotNode, CQL::OrNode, CQL::ProxNode, CQL::TermNode, CQL::PrefixNode. See the documentation for those modules for their respective APIs.</p>
<p>Here are some examples of CQL statements:</p>
<ul> <li>george</li> <li>dc.creator=george</li> <li>dc.creator=&quot;George Clinton&quot;</li> <li>clinton and funk</li> <li>clinton and parliament and funk</li> <li>(clinton or bootsy) and funk</li> <li>dc.creator=&quot;clinton&quot; and dc.date=&quot;1976&quot;</li>
</ul> <h2>METHODS</h2> <h3><b>new()</b></h3> <h3>parse( $query )</h3>
<p>Pass in a CQL query and you'll get back the root node for the CQL parse tree. If the CQL is invalid an exception will be thrown.</p> <h3>parseSafe( $query )</h3>
<p>Pass in a CQL query and you'll get back the root node for the CQL parse tree. If the CQL is invalid, an error code from the SRU Diagnostics List will be returned.</p> <h2>XCQL</h2>
<p>CQL has an XML representation which you can generate from a CQL parse tree. Just call the <b>toXCQL()</b> method on the root node you get back from a call to <b>parse()</b>.</p> <h2>ERRORS AND DIAGNOSTICS</h2>
<p>As mentioned above, a CQL syntax error will result in an exception being thrown. So if you have any doubts about the CQL that you are parsing you should wrap the call to <b>parse()</b> in an eval block, and check $@ afterwards to make sure everything went ok.</p>

<pre>    eval {
        my $node = $parser-&gt;parse( $cql );
    };
    if ( $@ ) {
        print &quot;uhoh, exception $@\n&quot;;
    }
</pre>
<p>If you'd like to see blow by blow details while your CQL is being parsed set $CQL::DEBUG equal to 1, and you will get details on STDERR. This is useful if the parse tree is incorrect and you want to locate where things are going wrong. Hopefully this won't happen, but if it does please notify the author.</p> <h2>TODO</h2>
<dl> 
<dt>•</dt> 
<dd><b>toYourEngineHere()</b> please feel free to add functionality and send in patches!</dd>
</dl> <h2>THANKYOUS</h2>
<p>CQL::Parser is essentially a Perl port of Mike Taylor's cql-java package http://zing.z3950.org/cql/java/. Mike and IndexData were kind enough to allow the author to write this port, and to make it available under the terms of the Artistic License. Thanks Mike!</p>
<p>The CQL::Lexer package relies heavily on Stevan Little's excellent String::Tokenizer. Thanks Stevan!</p>
<p>CQL::Parser was developed as a component of the Ockham project, which is funded by the National Science Foundation. See http://www.ockham.org for more information about Ockham.</p> <h2>AUTHOR</h2>
<ul> <li>Ed Summers - ehs at pobox dot com</li> <li>Brian Cassidy - bricas at cpan dot org</li> <li>Wilbert Hengst - W.Hengst at uva dot nl</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004-2009 by Ed Summers</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
