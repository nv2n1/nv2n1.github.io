---
title: "KinoSearch1::Analysis::Analyzer(3)"
name: "kinosearch1-analysis-analyzer"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-analysis-analyzer/"
description: "KinoSearch1::Analysis::Analyzer – base class for analyzers"
---

<p>KinoSearch1::Analysis::Analyzer – base class for analyzers</p> <h2>SYNOPSIS</h2>
<pre><code>    # abstract base class -- you probably want PolyAnalyzer, not this.</code></pre><h2>DESCRIPTION</h2>
<p>In KinoSearch1, an Analyzer is a filter which processes text, transforming it from one form into another. For instance, an analyzer might break up a long text into smaller pieces (Tokenizer), or it might convert text to lowercase (LCNormalizer).</p> <h2>METHODS</h2> <h3>analyze (EXPERIMENTAL)</h3>
<pre>    $token_batch = $analyzer-&gt;analyze($token_batch);
</pre>
<p>All Analyzer subclasses provide an &quot;analyze&quot; method. analyze() takes a single TokenBatch as input, and it returns a TokenBatch, either the same one (probably transformed in some way), or a new one.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
