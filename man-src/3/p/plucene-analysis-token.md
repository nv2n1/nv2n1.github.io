---
title: "Plucene::Analysis::Token(3)"
name: "plucene-analysis-token"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-analysis-token/"
description: "Plucene::Analysis::Token – A term in a field"
---

<p>Plucene::Analysis::Token – A term in a field</p>  <h2>DESCRIPTION</h2>
<p>A Token is an occurence of a term from the text of a field. It consists of a term's text, the start and end offset of the term in the text of the field, and a type string.</p>
<p>The start and end offsets permit applications to re-associate a token with its source text, e.g., to display highlighted query terms in a document browser, or to show matching text fragments in a KWIC (KeyWord In Context) display, etc.</p>
<p>The type is an interned string, assigned by a lexical analyzer (a.k.a. tokenizer), naming the lexical or syntactic class that the token belongs to. For example an end of sentence marker token might be implemented with type &quot;eos&quot;. The default token type is &quot;word&quot;.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $token = Plucene::Analysis::Token-&gt;new({
                type  =&gt; $type,
                text  =&gt; $text,
                start =&gt; $start,
                end   =&gt; $end });
</pre>
<p>This will create a new Plucene::Analysis::Token object.</p>
