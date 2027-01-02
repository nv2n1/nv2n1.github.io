---
title: "KinoSearch1::Analysis::TokenBatch(3)"
name: "kinosearch1-analysis-tokenbatch"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-analysis-tokenbatch/"
description: "KinoSearch1::Analysis::TokenBatch – a collection of tokens"
---

<p><br/>
Add many tokens to the batch, by supplying the string to be tokenized, and arrays of token starts and token ends (specified in bytes).</p><h2>NAME</h2>
<p>KinoSearch1::Analysis::TokenBatch - a collection of tokens</p> <h2>SYNOPSIS</h2>
<pre><code>    while ( $batch-&gt;next ) {
        $batch-&gt;set_text( lc( $batch-&gt;get_text ) );
    }</code></pre><h2>EXPERIMENTAL API</h2>
<p>TokenBatch's API should be considered experimental and is likely to change.</p> <h2>DESCRIPTION</h2>
<p>A TokenBatch is a collection of Tokens which you can add to, then iterate over.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $batch = KinoSearch1::Analysis::TokenBatch-&gt;new;
</pre>
<p>Constructor.</p> <h3>append</h3>
<pre>    $batch-&gt;append( $text, $start_offset, $end_offset, $pos_inc );
</pre>
<p>Add a Token to the end of the batch. Accepts either three or four arguments: text, start_offset, end_offset, and an optional position increment which defaults to 1 if not supplied. For a description of what these arguments mean, see the docs for Token.</p> <h3>next</h3>
<pre>    while ( $batch-&gt;next ) {
        # ...
    }
</pre>
<p>Proceed to the next token in the TokenBatch. Returns true if the TokenBatch ends up located at valid token.</p> <h2>ACCESSOR METHODS</h2>
<p>All of TokenBatch's accessor methods affect the current Token. Calling any of these methods when the TokenBatch is not located at a valid Token will trigger an exception.</p> <h3>set_text get_text</h3>
<p>Set/get the text of the current Token.</p> <h3>set_start_offset get_start_offset</h3>
<p>Set/get the start_offset of the current Token.</p> <h3>set_end_offset get_end_offset</h3>
<p>Set/get the end_offset of the current Token.</p> <h3>set_pos_inc get_pos_inc</h3>
<p>Set/get the position increment of the current Token.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
