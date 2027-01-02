---
title: "SQL::Tokenizer(3)"
name: "sql-tokenizer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-tokenizer/"
description: "SQL::Tokenizer – A simple SQL tokenizer."
---

<p>SQL::Tokenizer – A simple SQL tokenizer.</p> <h2>VERSION</h2>
<p>0.20</p> <h2>SYNOPSIS</h2>
<pre><code> use SQL::Tokenizer qw(tokenize_sql);
 my $query= q{SELECT 1 + 1};
 my @tokens= SQL::Tokenizer-&gt;tokenize($query);
 # @tokens now contains ('SELECT', ' ', '1', ' ', '+', ' ', '1')
 @tokens= tokenize_sql($query); # procedural interface</code></pre><h2>DESCRIPTION</h2>
<p>SQL::Tokenizer is a simple tokenizer for SQL queries. It does not claim to be a parser or query verifier. It just creates sane tokens from a valid SQL query.</p>
<p>It supports SQL with comments like:</p>

<pre> -- This query is used to insert a message into
 -- logs table
 INSERT INTO log (application, message) VALUES (?, ?)
</pre>
<p>Also supports '', &quot;&quot; and &quot;\'&quot; escaping methods, so tokenizing queries like the one below should not be a problem:</p>

<pre> INSERT INTO log (application, message)
 VALUES ('myapp', 'Hey, this is a ''single quoted string''!')
</pre> <h2>API</h2>
<dl> 
<dt>tokenize_sql</dt> 
<dd> <pre> use SQL::Tokenizer qw(tokenize_sql);
 my @tokens= tokenize_sql($query);
 my $tokens= tokenize_sql($query);
 $tokens= tokenize_sql( $query, $remove_white_tokens );
    </pre> <p>&quot;tokenize_sql&quot; can be imported to current namespace on request. It receives a SQL query, and returns an array of tokens if called in list context, or an arrayref if called in scalar context.</p> </dd> 
<dt>tokenize</dt> 
<dd> <pre> my @tokens= SQL::Tokenizer-&gt;tokenize($query);
 my $tokens= SQL::Tokenizer-&gt;tokenize($query);
 $tokens= SQL::Tokenizer-&gt;tokenize( $query, $remove_white_tokens );
    </pre> <p>This is the only available class method. It receives a SQL query, and returns an array of tokens if called in list context, or an arrayref if called in scalar context.</p> <p>If $remove_white_tokens is true, white spaces only tokens will be removed from result.</p> </dd>
</dl> <h2>ACKNOWLEDGEMENTS</h2>
<ul> <li>Evan Harris, for implementing Shell comment style and SQL operators.</li> <li>Charlie Hills, for spotting a lot of important issues I haven't thought.</li> <li>Jonas Kramer, for fixing MySQL quoted strings and treating dot as punctuation character correctly.</li> <li>Emanuele Zeppieri, for asking to fix SQL::Tokenizer to support dollars as well.</li> <li>Nigel Metheringham, for extending the dollar signal support.</li> <li>Devin Withers, for making it not choke on CR+LF in comments.</li> <li>Luc Lanthier, for simplifying the regex and make it not choke on backslashes.</li>
</ul> <h2>AUTHOR</h2>
<p>Copyright (c) 2007, 2008, 2009, 2010, 2011 Igor Sutton Lopes &quot;&lt;IZUT@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
