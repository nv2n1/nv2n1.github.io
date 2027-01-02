---
title: "Plucene::Analysis::PorterStemFilter(3)"
name: "plucene-analysis-porterstemfilter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-analysis-porterstemfilter/"
description: "Plucene::Analysis::PorterStemFilter – Porter stemming on the token stream"
---

<p>Plucene::Analysis::PorterStemFilter – Porter stemming on the token stream</p> <h2>SYNOPSIS</h2>
<pre><code>        # isa Plucene::Analysis:::TokenFilter
        
        my $token = $porter_stem_filter-&gt;next;</code></pre><h2>DESCRIPTION</h2>
<p>This class transforms the token stream as per the Porter stemming algorithm.</p>
<p>Note: the input to the stemming filter must already be in lower case, so you will need to use LowerCaseFilter or LowerCaseTokenizer farther down the Tokenizer chain in order for this to work properly!</p>
<p>The Porter Stemmer implements Porter Algorithm for normalization of English words by stripping their extensions and is used to generalize the searches. For example, the Porter algorithm maps both 'search' and 'searching' (as well as 'searchnessing') to 'search' such that a query for 'search' will also match documents that contains the word 'searching'.</p>
<p>Note that the Porter algorithm is specific to the English language and may give unpredictable results for other languages. Also, make sure to use the same analyzer during the indexing and the searching.</p>
<p>You can find more information on the Porter algorithm at www.tartarus.org/~martin/PorterStemmer.</p>
<p>A nice online demonstration of the Porter algorithm is available at www.scs.carleton.ca/~dquesnel/java/stuff/PorterApplet.html.</p> <h2>METHODS</h2> <h3>next</h3>
<pre>        my $token = $porter_stem_filter-&gt;next;
</pre>
<p>Returns the next input token, after being stemmed.</p>
