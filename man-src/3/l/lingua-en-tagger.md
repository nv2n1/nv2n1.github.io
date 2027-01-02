---
title: "Lingua::EN::Tagger(3)"
name: "lingua-en-tagger"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-en-tagger/"
description: "Lingua::EN::Tagger – Part-of-speech tagger for English natural language processing."
---

<p>Lingua::EN::Tagger – Part-of-speech tagger for English natural language processing.</p> <h2>SYNOPSIS</h2>
<pre><code>    # Create a parser object
    my $p = new Lingua::EN::Tagger;
    # Add part of speech tags to a text
    my $tagged_text = $p-&gt;add_tags($text);
    ...
    # Get a list of all nouns and noun phrases with occurrence counts
    my %word_list = $p-&gt;get_words($text);
    ...
    # Get a readable version of the tagged text
    my $readable_text = $p-&gt;get_readable($text);</code></pre><h2>DESCRIPTION</h2>
<p>The module is a probability based, corpus-trained tagger that assigns POS tags to English text based on a lookup dictionary and a set of probability values. The tagger assigns appropriate tags based on conditional probabilities - it examines the preceding tag to determine the appropriate tag for the current word. Unknown words are classified according to word morphology or can be set to be treated as nouns or other parts of speech.</p>
<p>The tagger also extracts as many nouns and noun phrases as it can, using a set of regular expressions.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new %PARAMS</dt> 
<dd>Class constructor. Takes a hash with the following parameters (shown with default values):</dd>
</dl> <dl> 
<dt>unknown_word_tag =&gt; ''</dt> 
<dd>Tag to assign to unknown words</dd> 
<dt>stem =&gt; 0</dt> 
<dd>Stem single words using Lingua::Stem::EN</dd> 
<dt>weight_noun_phrases =&gt; 0</dt> 
<dd>When returning occurrence counts for a noun phrase, multiply the value by the number of words in the NP.</dd> 
<dt>longest_noun_phrase =&gt; 5</dt> 
<dd>Will ignore noun phrases longer than this threshold. This affects only the <b>get_words()</b> and <b>get_nouns()</b> methods.</dd> 
<dt>relax =&gt; 0</dt> 
<dd>Relax the Hidden Markov Model: this may improve accuracy for uncommon words, particularly words used polysemously</dd>
</dl>  <h2>METHODS</h2>
<dl> 
<dt>add_tags TEXT</dt> 
<dd>Examine the string provided and return it fully tagged (XML style)</dd> 
<dt>add_tags_incrementally TEXT</dt> 
<dd>Examine the string provided and return it fully tagged (XML style) but do not reset the internal part-of-speech state between invocations.</dd> 
<dt>get_words TEXT</dt> 
<dd>Given a text string, return as many nouns and noun phrases as possible. Applies add_tags and involves three stages:</dd>
</dl> 
<pre>    * Tag the text
    * Extract all the maximal noun phrases
    * Recursively extract all noun phrases from the MNPs
</pre> 
<dl> 
<dt>get_readable TEXT</dt> 
<dd>Return an easy-on-the-eyes tagged version of a text string. Applies add_tags and reformats to be easier to read.</dd> 
<dt>get_sentences TEXT</dt> 
<dd>Returns an anonymous array of sentences (without POS tags) from a text.</dd> 
<dt>get_proper_nouns TAGGED_TEXT</dt> 
<dd>Given a POS-tagged text, this method returns a hash of all proper nouns and their occurrence frequencies. The method is greedy and will return multi-word phrases, if possible, so it would find ``Linguistic Data Consortium'' as a single unit, rather than as three individual proper nouns. This method does not stem the found words.</dd> 
<dt>get_nouns TAGGED_TEXT</dt> 
<dd>Given a POS-tagged text, this method returns all nouns and their occurrence frequencies.</dd> 
<dt>get_max_noun_phrases TAGGED_TEXT</dt> 
<dd>Given a POS-tagged text, this method returns only the maximal noun phrases. May be called directly, but is also used by get_noun_phrases</dd> 
<dt>get_noun_phrases TAGGED_TEXT</dt> 
<dd>Similar to get_words, but requires a POS-tagged text as an argument.</dd> 
<dt>install</dt> 
<dd>Reads some included corpus data and saves it in a stored hash on the local file system. This is called automatically if the tagger can't find the stored lexicon.</dd>
</dl> <h2>AUTHORS</h2>
<pre>    Aaron Coburn &lt;acoburn@apache.org&gt;
</pre> <h2>CONTRIBUTORS</h2>
<pre>    Maciej Ceglowski &lt;developer@ceglowski.com&gt;
    Eric Nichols, Nara Institute of Science and Technology
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<pre>    Copyright 2003-2010 Aaron Coburn &lt;acoburn@apache.org&gt;
    This program is free software; you can redistribute it and/or modify
    it under the terms of version 3 of the GNU General Public License as
    published by the Free Software Foundation.
</pre>
