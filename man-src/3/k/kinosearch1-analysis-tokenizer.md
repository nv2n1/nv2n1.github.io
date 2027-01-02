---
title: "KinoSearch1::Analysis::Tokenizer(3)"
name: "kinosearch1-analysis-tokenizer"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-analysis-tokenizer/"
description: "KinoSearch1::Analysis::Tokenizer – customizable tokenizing"
---

<p>KinoSearch1::Analysis::Tokenizer – customizable tokenizing</p> <h2>SYNOPSIS</h2>
<pre><code>    my $whitespace_tokenizer
        = KinoSearch1::Analysis::Tokenizer-&gt;new( token_re =&gt; qr/\S+/, );
    # or...
    my $word_char_tokenizer
        = KinoSearch1::Analysis::Tokenizer-&gt;new( token_re =&gt; qr/\w+/, );
    # or...
    my $apostrophising_tokenizer = KinoSearch1::Analysis::Tokenizer-&gt;new;
    # then... once you have a tokenizer, put it into a PolyAnalyzer
    my $polyanalyzer = KinoSearch1::Analysis::PolyAnalyzer-&gt;new(
        analyzers =&gt; [ $lc_normalizer, $word_char_tokenizer, $stemmer ], );</code></pre><h2>DESCRIPTION</h2>
<p>Generically, &quot;tokenizing&quot; is a process of breaking up a string into an array of &quot;tokens&quot;.</p>

<pre>    # before:
    my $string = &quot;three blind mice&quot;;
    # after:
    @tokens = qw( three blind mice );
</pre>
<p>KinoSearch1::Analysis::Tokenizer decides where it should break up the text based on the value of &quot;token_re&quot;.</p>

<pre>    # before:
    my $string = &quot;Eats, Shoots and Leaves.&quot;;
    # tokenized by $whitespace_tokenizer
    @tokens = qw( Eats, Shoots and Leaves. );
    # tokenized by $word_char_tokenizer
    @tokens = qw( Eats Shoots and Leaves   );
</pre> <h2>METHODS</h2> <h3>new</h3>
<pre>    # match &quot;O'Henry&quot; as well as &quot;Henry&quot; and &quot;it's&quot; as well as &quot;it&quot;
    my $token_re = qr/
            \b        # start with a word boundary
            \w+       # Match word chars.
            (?:       # Group, but don't capture...
               '\w+   # ... an apostrophe plus word chars.
            )?        # Matching the apostrophe group is optional.
            \b        # end with a word boundary
        /xsm;
    my $tokenizer = KinoSearch1::Analysis::Tokenizer-&gt;new(
        token_re =&gt; $token_re, # default: what you see above
    );
</pre>
<p>Constructor. Takes one hash style parameter.</p>
<dl> 
<dt>•</dt> 
<dd><b>token_re</b> - must be a pre-compiled regular expression matching one token.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
