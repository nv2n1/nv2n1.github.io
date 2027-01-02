---
title: "Lingua::GA::Gramadoir(3)"
name: "lingua-ga-gramadoir"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-ga-gramadoir/"
description: "Lingua::GA::Gramadoir – Check the grammar of Irish language text"
---

<p>Lingua::GA::Gramadoir – Check the grammar of Irish language text</p> <h2>SYNOPSIS</h2>
<pre><code>  use Lingua::GA::Gramadoir;
  my $gr = new Lingua::GA::Gramadoir;
  my $errors = $gr-&gt;grammatical_errors( $text );
  foreach my $error (@$errors) {
        # process $error appropriately
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module contains the code for segmentation, spell checking, part-of-speech tagging, and grammar checking used by &quot;An Gramadóir&quot;, an open-source grammar and style checker that can be used with vim, emacs, OpenOffice, or through a command-line interface. An Gramadóir is intended as a platform for the development of sophisticated natural language processing tools for languages with limited computational resources.</p>
<p>The Perl code contained in this module is generated automatically from a higher-level representation of the grammatical rules and should not be edited directly. Anyone interested in helping improve the lexicon or the rule sets should download the developers' pack from the An Gramadóir web site: &lt;http://borel.slu.edu/gramadoir/&gt;.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new %PARAMS</dt> 
<dd>Constructs an instance of the grammar checker and loads the lexicon into memory. It should only be called once. Options may be specified by passing a hash containing any of the following keys: <p>fix_spelling =&gt; 0</p> <p>Suggest replacements for misspelled or unknown words.</p> <p>use_ignore_file =&gt; 0</p> <p>Read a file containing words to be ignored when checking spelling and grammar.</p> <p>unigram_tagging =&gt; 1</p> <p>Resolve ambiguous part of speech according to frequency. This should be set to false only for debugging purposes because the pattern matching for grammatical errors relies on complete disambiguation.</p> <p>interface_language =&gt; &quot;&quot;</p> <p>Specify the language of output messages (<b>not</b> necessarily the language of the text to be checked). With the default value, Locale::Maketext attempts to determine the correct language to use based on things like your environment variables.</p> <p>input_encoding =&gt; 'ISO-8859-1'</p> <p>Specify the encoding for all texts passed to one of the module's exported functions. There is no currently no way to change the encoding of the data returned by the exported functions (always encoded as perl strings).</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>get_sentences TEXT</dt> 
<dd>Splits the input TEXT up into sentences and returns a reference to an array containing the sentences.</dd> 
<dt>tokenize TEXT</dt> 
<dd>Splits the input TEXT up into orthographic words and returns a reference to an array containing the words.</dd> 
<dt>spell_check TEXT</dt> 
<dd>Returns a reference to an array containing the misspelled words appearing in the input text.</dd> 
<dt>all_possible_tags WORD</dt> 
<dd>Takes the input WORD and returns it with (XML-style) markup indicating all of its possible parts of speech.</dd> 
<dt>add_tags TEXT</dt> 
<dd>Takes the input TEXT and returns a reference to an array of sentences with (XML-style) *disambiguated* part-of-speech tags. Does not do any grammatical rule checking.</dd> 
<dt>xml_stream TEXT</dt> 
<dd>Takes the input TEXT and returns it as well-formed XML (encoded as perl strings, not utf-8) with full grammatical markup. Error messages are not localized. This function should only be exported for debugging/development purposes. Use &quot;grammatical_errors&quot; (which is basically &quot;xml_stream&quot; plus some whittling down) as an interface with other programs.</dd> 
<dt>grammatical_errors TEXT</dt> 
<dd>Returns the grammatical errors in the input TEXT as a reference to an array, one error per element of the array, with each error given in a simple XML format usable by other applications. Error messages are localized according to locale settings as determined by Locale::Maketext.</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>&lt;http://borel.slu.edu/gramadoir/&gt;</li> <li>Locale::Maketext</li> <li><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</li>
</ul> <h2>BUGS</h2>
<p>The grammar checker does not attempt a full parse of the input sentences nor does it attempt to exploit any semantic information. There are, therefore, certain constructs that cannot be dealt with correctly. See &lt;http://borel.slu.edu/gramadoir/bugs.html&gt; for a detailed discussion and specific examples.</p> <h2>AUTHOR</h2>
<p>Kevin P. Scannell, &lt;kscanne@gmail.com&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2004, 2005, 2007 Kevin P. Scannell</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.2 or, at your option, any later version of Perl 5 you may have available.</p>
