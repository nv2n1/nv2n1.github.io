---
title: "Lingua::EN::Fathom(3)"
name: "lingua-en-fathom"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-en-fathom/"
description: "Lingua::EN::Fathom – This module analyses English text in either a string or file."
---

<pre>    Lingua::EN::Fathom - Measure readability of English text
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Lingua::EN::Fathom;
    
    my $text = Lingua::EN::Fathom-&gt;new();
    
    $text-&gt;analyse_file("sample.txt"); # Analyse contents of a text file
    
    $accumulate = 1;
    my $text_string = q{
    Returns the number of words in the analysed text file or block. A word must
    consist of letters a-z with at least one vowel sound, and optionally an
    apostrophe or hyphen.
    
    ##########################################
    Items such as "&amp;, K108, NSW" are not counted as words.
    Common abbreviations such a U.S. or numbers like 1.23 will not denote the end of
    a sentence.
    };
    
    $text-&gt;analyse_block($text_string,$accumulate); # Analyse contents of a text string
    
    print($text-&gt;report);  # Create a formatted report  
       
        Number of characters       : 312
        Number of words            : 54
        Percent of complex words   : 7.41
        Average syllables per word : 1.4259
        Number of sentences        : 4
        Average words per sentence : 13.5000
        Number of text lines       : 6
        Number of non-text lines   : 1
        Number of blank lines      : 2
        Number of paragraphs       : 2   
    
        READABILITY INDICES
        
        Fog                        : 8.3630
        Flesch                     : 72.4992
        Flesch-Kincaid             : 6.5009    
    
    # Methods to return statistics on the analysed text
    $text-&gt;num_chars;
    $text-&gt;num_words;
    $text-&gt;percent_complex_words;
    $text-&gt;num_sentences;
    $text-&gt;num_text_lines;
    $text-&gt;num_non_text_lines;
    $text-&gt;num_blank_lines; # trailing EOLs are ignored
    $text-&gt;num_paragraphs;
    $text-&gt;syllables_per_word;
    $text-&gt;words_per_sentence;
    $text-&gt;unique_words;
    $text-&gt;fog;
    $text-&gt;flesch;
    $text-&gt;kincaid;
    
    # get a hash of unique words, keyed by word  and occurrence as the value
    $text-&gt;unique_words
    
    # Print a list of unique words
    %words = $text-&gt;unique_words;
    foreach $word ( sort keys %words )
    {
        print("$words{$word} :$word\n");
    }</code></pre><h2>REQUIRES</h2>
<p>Lingua::EN::Syllable, Lingua::EN::Sentence</p> <h2>DESCRIPTION</h2>
<p>This module analyses English text in either a string or file. Totals are then calculated for the number of characters, words, sentences, blank and non blank (text) lines and paragraphs.</p>
<p>Three common readability statistics are also derived, the Fog, Flesch and Kincaid indices.</p>
<p>All of these properties can be accessed through individual methods, or by generating a text report.</p>
<p>A hash of all unique words and the number of times they occur is generated.</p> <h2>METHODS</h2> <h3>new</h3>
<p>The &quot;new&quot; method creates an instance of an text object This must be called before any of the following methods are invoked. Note that the object only needs to be created once, and can be reused with new input data.</p>

<pre>   my $text = Lingua::EN::Fathom-&gt;new();
</pre> <h3>analyse_file</h3>
<p>The &quot;analyse_file&quot; method takes as input the name of a text file. Various text based statistics are calculated for the file. This method and &quot;analyse_block&quot; are prerequisites for all the following methods. An optional argument may be supplied to control accumulation of statistics. If set to a non zero value, all statistics are accumulated with each successive call.</p>

<pre>    $text-&gt;analyse_file(&quot;sample.txt&quot;);
</pre> <h3>analyse_block</h3>
<p>The &quot;analyse_block&quot; method takes as input a text string. Various text based statistics are calculated for the file. This method and &quot;analyse_file&quot; are prerequisites for all the following methods. An optional argument may be supplied to control accumulation of statistics. If set to a non zero value, all statistics are accumulated with each successive call.</p>

<pre>    $text-&gt;analyse_block($text_str,$accumulate);
</pre> <h3>num_chars</h3>
<p>Returns the number of characters in the analysed text file or block. This includes characters such as spaces, and punctuation marks.</p> <h3>num_words</h3>
<p>Returns the number of words in the analysed text file or block. A word must consist of letters a-z with at least one vowel sound, and optionally an apostrophe or hyphen. Items such as &quot;&amp;, K108, NW&quot; are not counted as words.</p> <h3>percent_complex_words</h3>
<p>Returns the percentage of complex words in the analysed text file or block. A complex word must consist of three or more syllables. This statistic is used to calculate the fog index.</p> <h3>num_sentences</h3>
<p>Returns the number of sentences in the analysed text file or block. A sentence is any group of words and non words terminated with a single full stop. Spaces may occur before and after the full stop.</p> <h3>num_text_lines</h3>
<p>Returns the number of lines containing some text in the analysed text file or block.</p> <h3>num_non_text_lines</h3>
<p>Returns the number of lines containing no text in the analysed text file or block.</p> <h3>num_blank_lines</h3>
<p>Returns the number of empty lines in the analysed text file or block.</p> <h3>num_paragraphs</h3>
<p>Returns the number of paragraphs in the analysed text file or block.</p> <h3>syllables_per_word</h3>
<p>Returns the average number of syllables per word in the analysed text file or block.</p> <h3>words_per_sentence</h3>
<p>Returns the average number of words per sentence in the analysed text file or block.</p> <h3>READABILITY</h3>
<p>Three indices of text readability are calculated. They all measure complexity as a function of syllables per word and words per sentence. They assume the text is well formed and logical. You could analyse a passage of nonsensical English and find the readability is quite good, provided the words are not too complex and the sentences not too long.</p>
<p>For more information see: &lt;http://www.plainlanguage.com/Resources/readability.html&gt;</p> <h3>fog</h3>
<p>Returns the Fog index for the analysed text file or block.</p>

<pre>  ( words_per_sentence + percent_complex_words ) * 0.4
</pre>
<p>The Fog index, developed by Robert Gunning, is a well known and simple formula for measuring readability. The index indicates the number of years of formal education a reader of average intelligence would need to read the text once and understand that piece of writing with its word sentence workload.</p>

<pre>   18 unreadable
   14 difficult
   12 ideal
   10 acceptable
    8 childish
</pre> <h3>flesch</h3>
<p>Returns the Flesch reading ease score for the analysed text file or block.</p>

<pre>   206.835 - (1.015 * words_per_sentence) - (84.6 * syllables_per_word)
</pre>
<p>This score rates text on a 100 point scale. The higher the score, the easier it is to understand the text. A score of 60 to 70 is considered to be optimal.</p> <h3>kincaid</h3>
<p>Returns the Flesch-Kincaid grade level score for the analysed text file or block.</p>

<pre>   (11.8 * syllables_per_word) +  (0.39 * words_per_sentence) - 15.59;
</pre>
<p>This score rates text on U.S. grade school level. So a score of 8.0 means that the document can be understood by an eighth grader. A score of 7.0 to 8.0 is considered to be optimal.</p> <h3>unique_words</h3>
<p>Returns a hash of unique words. The words (in lower case) are held in the hash keys while the number of occurrences are held in the hash values.</p> <h3>report</h3>
<pre>    print($text-&gt;report);
</pre>
<p>Produces a text based report containing all Fathom statistics for the currently analysed text block or file. For example:</p>
<p>Number of characters : 813 Number of words : 135 Percent of complex words : 20.00 Average syllables per word : 1.7704 Number of sentences : 12 Average words per sentence : 11.2500 Number of text lines : 13 Number of non text lines : 0 Number of blank lines : 8 Number of paragraphs : 4</p>
<p>READABILITY INDICES</p>
<p>Fog : 12.5000 Flesch : 45.6429 Flesch-Kincaid : 9.6879</p>
<p>The return value is a string containing the report contents</p> <h2>SEE ALSO</h2>
<p>Lingua::EN::Syllable,Lingua::EN::Sentence,B::Fathom</p> <h2>POSSIBLE EXTENSIONS</h2>
<p>Count white space and punctuation characters Allow user control over what strictly defines a word</p> <h2>LIMITATIONS</h2>
<p>The syllable count provided in Lingua::EN::Syllable is about 90% accurate Acronyms that contain vowels, like GPO, will be counted as words. The fog index should exclude proper names</p> <h2>AUTHOR</h2>
<p>Lingua::EN::Fathom was written by Kim Ryan &lt;kimryan at cpan dot org&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2023 Kim Ryan. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
