---
title: "Lingua::Identify(3)"
name: "lingua-identify"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-identify/"
description: "Lingua::Identify – Language identification"
---

<p>Lingua::Identify – Language identification</p> <h2>SYNOPSIS</h2>
<pre><code>  use Lingua::Identify qw(:language_identification);
  $a = langof($textstring); # gives the most probable language</code></pre><p>or the complete way:</p><pre><code>  @a = langof($textstring); # gives pairs of languages / probabilities
                            # sorted from most to least probable
  %a = langof($textstring); # gives a hash of language / probability
or the expert way (see section OPTIONS, under HOW TO PERFORM IDENTIFICATION)
  $a = langof( { method =&gt; [qw/smallwords prefix2 suffix2/] }, $text);
  $a = langof( { 'max-size' =&gt; 3_000_000 }, $text);
  $a = langof( { 'extract_from' =&gt; ( 'head' =&gt; 1, 'tail' =&gt; 2)}, $text);</code></pre><h2>DESCRIPTION</h2>
<p><b>STARTING WITH VERSION 0.25, Lingua::Identify IS UNICODE BY DEFAULT!</b></p>
<p>&quot;Lingua::Identify&quot; identifies the language a given string or file is written in.</p>
<p>See section WHY LINGUA::IDENTIFY for a list of &quot;Lingua::Identify&quot;'s strong points.</p>
<p>See section KNOWN LANGUAGES for a list of available languages and HOW TO PERFORM IDENTIFICATION to know how to really use this module.</p>
<p>If you're in a hurry, jump to section EXAMPLES, way down below.</p>
<p>Also, don't forget to read the following section, IMPORTANT WARNING.</p> <h2>A WARNING ON THE ACCURACY OF LANGUAGE IDENTIFICATION METHODS</h2>
<p>Take a word that exists in two different languages, take a good look at it and answer this question: &quot;What language does this word belong to?&quot;.</p>
<p>You can't give an answer like &quot;Language X&quot;, right? You can only say it looks like any of a set of languages.</p>
<p>Similarly, it isn't always easy to identify the language of a text if the only two active languages are very similar.</p>
<p>Now that we've taken out of the way the warning that language identification is not 100% accurate, please keep reading the documentation.</p> <h2>WHY LINGUA::IDENTIFY</h2>
<p>You might be wondering why you should use Lingua::Identify instead of any other tool for language identification.</p>
<p>Here's a list of Lingua::Identify's strong points:</p>
<ul> <li>it's free and it's open-source;</li> <li>it's portable (it's Perl, which means it will work in lots of different platforms);</li> <li>unicode support;</li> <li>4 different methods of language identification and growing (see METHODS OF LANGUAGE IDENTIFICATION for more details on this one);</li> <li>it's a module, which means you can easily write your own application (be it CGI, TK, whatever) around it;</li> <li>it comes with <i>langident</i>, which means you don't actually need to write your own application around it;</li> <li>it's flexible (at the moment, you can actually choose the methods to use and their relevance, the max size of input to analyze each time and which part(s) of the input to analyze)</li> <li>it supports big inputs (through the 'max-size' and 'extract_from' options)</li> <li>it's easy to deal with languages (you can activate and deactivate the ones you choose whenever you want to, which can improve your times and accuracy);</li> <li>it's maintained.</li>
</ul> <h2>HOW TO PERFORM IDENTIFICATION</h2> <h3>langof</h3>
<p>To identify the language a given text is written in, use the <i>langof</i> function. To get a single value, do:</p>

<pre>  $language = langof($text);
</pre>
<p>To get the most probable language and also the percentage of its probability, do:</p>

<pre>  ($language, $probability) = langof($text);
</pre>
<p>If you want a hash where each active language is mapped into its percentage, use this:</p>

<pre>  %languages = langof($text);
</pre>
<p><i>OPTIONS</i></p>
<p><i>langof</i> can also be given some configuration parameters, in this way:</p>

<pre>  $language = langof(\%config, $text);
</pre>
<p>These parameters are detailed here:</p>
<ul> <li><b>extract-from</b> <p>When the size of the input exceeds the C'max-size', &quot;langof&quot; analyzes only the beginning of the file. You can specify which part of the file is analyzed with the 'extract-from' option:</p>  <pre>  langof( { 'extract_from' =&gt; 'tail' } , $text );
    </pre> <p>Possible values are 'head' and 'tail' (for now).</p> <p>You can also specify more than one part of the file, so that text is extracted from those parts:</p>  <pre>  langof( { 'extract_from' =&gt; [ 'head', 'tail' ] } , $text );
    </pre> <p>(this will be useful when more than two possibilities exist)</p> <p>You can also specify different values for each part of the file (not necessarily for all of them:</p>  <pre> langof( { 'extract_from' =&gt; { head =&gt; 40, tail =&gt; 60 } } , $text);
    </pre> <p>The line above, for instance, retrieves 40% of the text from the beginning and 60% from the end. Note, however, that those values are not percentages. You'd get the same behavior with:</p>  <pre> langof( { 'extract_from' =&gt; { head =&gt; 80, tail =&gt; 120 } } , $text);
    </pre> <p>The percentages would be the same.</p> </li> <li><b>max-size</b> <p>By default, &quot;langof&quot; analyzes only 1,000,000 bytes. You can specify how many bytes (at the most) can be analyzed (if not enough exist, the whole input is still analyzed).</p>  <pre>  langof( { 'max-size' =&gt; 2000 }, $text);
    </pre> <p>If you want all the text to be analyzed, set max-size to 0:</p>  <pre>  langof( { 'max-size' =&gt; 0 }, $text);
    </pre> <p>See also &quot;set_max_size&quot;.</p> </li> <li><b>method</b> <p>You can choose which method or methods to use, and also the relevance of each of them.</p> <p>To choose a single method to use:</p>  <pre>  langof( {method =&gt; 'smallwords' }, $text);
    </pre> <p>To choose several methods:</p>  <pre>  langof( {method =&gt; [qw/prefixes2 suffixes2/]}, $text);
    </pre> <p>To choose several methods and give them different weight:</p>  <pre>  langof( {method =&gt; {smallwords =&gt; 0.5, ngrams3 =&gt; 1.5} }, $text);
    </pre> <p>To see the list of available methods, see section METHODS OF LANGUAGE IDENTIFICATION.</p> <p>If no method is specified, the configuration for this parameter is the following (this might change in the future):</p>  <pre>  method =&gt; {
    smallwords =&gt; 0.5,
    prefixes2  =&gt; 1,
    suffixes3  =&gt; 1,
    ngrams3    =&gt; 1.3
  };
    </pre> </li> <li><b>mode</b> <p>By default, &quot;Lingua::Identify&quot; assumes &quot;normal&quot; mode, but others are available.</p> <p>In &quot;dummy&quot; mode, instead of actually calculating anything, &quot;Lingua::Identify&quot; only does the preparation it has to and then returns a bunch of information, including the list of the active languages, the selected methods, etc. It also returns the text meant to be analised.</p> <p>Do be warned that, with <i>langof_file</i>, the dummy mode still reads the files, it simply doesn't calculate language.</p>  <pre>  langof( { 'mode' =&gt; 'dummy' }, $text);
    </pre> <p>This returns something like this:</p>  <pre>  { 'methods'          =&gt; {   'smallwords' =&gt; '0.5',
                              'prefixes2'  =&gt; '1',
                          },
    'config'           =&gt; {   'mode' =&gt; 'dummy' },
    'max-size'         =&gt; 1000000,
    'active-languages' =&gt; [ 'es', 'pt' ],
    'text'             =&gt; $text,
    'mode'             =&gt; 'dummy',
  }
    </pre> </li>
</ul> <h3>langof_file</h3>
<p><i>langof_file</i> works just like <i>langof</i>, with the exception that it reveives filenames instead of text. It reads these texts (if existing and readable, of course) and parses its content.</p>
<p>Currently, <i>langof_file</i> assumes the files are regular text. This may change in the future and the files might be scanned to check their filetype and then parsed to extract only their textual content (which should be pretty useful so that you can perform language identification, say, in HTML files, or PDFs).</p>
<p>To identify the language a file is written in:</p>

<pre>  $language = langof_file($path);
</pre>
<p>To get the most probable language and also the percentage of its probability, do:</p>

<pre>  ($language, $probability) = langof_file($path);
</pre>
<p>If you want a hash where each active language is mapped into its percentage, use this:</p>

<pre>  %languages = langof_file($path);
</pre>
<p>If you pass more than one file to <i>langof_file</i>, they will all be read and their content merged and then parsed for language identification.</p>
<p><i>OPTIONS</i></p>
<p><i>langof_file</i> accepts all the options <i>langof</i> does, so refer to those first (up in this document).</p>

<pre>  $language = langof_file(\%config, $path);
</pre>
<p><i>langof_file</i> currently only reads the first 10,000 bytes of each file.</p>
<p>You can force an input encoding with &quot;{ encoding =&gt; 'ISO-8859-1' }&quot; in the configuration hash.</p> <h3>confidence</h3>
<p>After getting the results into an array, its first element is the most probable language. That doesn't mean it is very probable or not.</p>
<p>You can find more about the likeliness of the results to be accurate by computing its confidence level.</p>

<pre>  use Lingua::Identify qw/:language_identification/;
  my @results = langof($text);
  my $confidence_level = confidence(@results);
  # $confidence_level now holds a value between 0.5 and 1; the higher that
  # value, the more accurate the results seem to be
</pre>
<p>The formula used is pretty simple: p1 / (p1 + p2) , where p1 is the probability of the most likely language and p2 is the probability of the language which came in second. A couple of examples to illustrate this:</p>
<p>English 50% Portuguese 10% ...</p>
<p>confidence level: 50 / (50 + 10) = 0.83</p>
<p>Another example:</p>
<p>Spanish 30% Portuguese 10% ...</p>
<p>confidence level: 30 / (25 + 30) = 0.55</p>
<p>French 10% German 5% ...</p>
<p>confidence level: 10 / (10 + 5) = 0.67</p>
<p>As you can see, the first example is probably the most accurate one. Are there any doubts? The English language has five times the probability of the second language.</p>
<p>The second example is a bit more tricky. 55% confidence. The confidence level is always above 50%, for obvious reasons. 55% doesn't make anyone confident in the results, and one shouldn't be, with results such as these.</p>
<p>Notice the third example. The confidence level goes up to 67%, but the probability of French is of mere 10%. So what? It's twice as much as the second language. The low probability may well be caused by a great number of languages in play.</p> <h3>get_all_methods</h3>
<p>Returns a list comprised of all the available methods for language identification.</p> <h2>LANGUAGE IDENTIFICATION IN GENERAL</h2>
<p>Language identification is based in patterns.</p>
<p>In order to identify the language a given text is written in, we repeat a given process for each active language (see section LANGUAGES MANIPULATION); in that process, we look for common patterns of that language. Those patterns can be prefixes, suffixes, common words, ngrams or even sequences of words.</p>
<p>After repeating the process for each language, the total score for each of them is then used to compute the probability (in percentage) for each language to be the one of that text.</p> <h2>METHODS OF LANGUAGE IDENTIFICATION</h2>
<p>&quot;Lingua::Identify&quot; currently comprises four different ways for language identification, in a total of thirteen variations of those.</p>
<p>The available methods are the following: <b>smallwords</b>, <b>prefixes1</b>, <b>prefixes2</b>, <b>prefixes3</b>, <b>prefixes4</b>, <b>suffixes1</b>, <b>suffixes2</b>, <b>suffixes3</b>, <b>suffixes4</b>, <b>ngrams1</b>, <b>ngrams2</b>, <b>ngrams3</b> and <b>ngrams4</b>.</p>
<p>Here's a more detailed explanation of each of those ways and those methods</p> <h3>Small Word Technique - <b>smallwords</b></h3>
<p>The &quot;Small Word Technique&quot; searches the text for the most common words of each active language. These words are usually articles, pronouns, etc, which happen to be (usually) the shortest words of the language; hence, the method name.</p>
<p>This is usually a good method for big texts, especially if you happen to have few languages active.</p> <h3>Prefix Analysis - <b>prefixes1</b>, <b>prefixes2</b>, <b>prefixes3</b>, <b>prefixes4</b></h3>
<p>This method analyses text for the common prefixes of each active language.</p>
<p>The methods are, respectively, for prefixes of size 1, 2, 3 and 4.</p> <h3>Suffix Analysis - <b>suffixes1</b>, <b>suffixes2</b>, <b>suffixes3</b>, <b>suffixes4</b></h3>
<p>Similar to the Prefix Analysis (see above), but instead analysing common suffixes.</p>
<p>The methods are, respectively, for suffixes of size 1, 2, 3 and 4.</p> <h3>Ngram Categorization - <b>ngrams1</b>, <b>ngrams2</b>, <b>ngrams3</b>, <b>ngrams4</b></h3>
<p>Ngrams are sequences of tokens. You can think of them as syllables, but they are also more than that, as they are not only comprised by characters, but also by spaces (delimiting or separating words).</p>
<p>Ngrams are a very good way for identifying languages, given that the most common ones of each language are not generally very common in others.</p>
<p>This is usually the best method for small amounts of text or too many active languages.</p>
<p>The methods are, respectively, for ngrams of size 1, 2, 3 and 4.</p> <h2>LANGUAGE MANIPULATION</h2>
<p>When trying to perform language identification, &quot;Lingua::Identify&quot; works not with all available languages, but instead with the ones that are active.</p>
<p>By default, all available languages are active, but that can be changed by the user.</p>
<p>For your convenience, several methods regarding language manipulation were created. In order to use them, load the module with the tag :language_manipulation.</p>
<p>These methods work with the two letters code for languages.</p>
<dl> 
<dt><b>activate_language</b></dt> 
<dd>Activate a language  <pre>  activate_language('en');
  # or
  activate_language($_) for get_all_languages();
    </pre> </dd> 
<dt><b>activate_all_languages</b></dt> 
<dd>Activates all languages  <pre>  activate_all_languages();
    </pre> </dd> 
<dt><b>deactivate_language</b></dt> 
<dd>Deactivates a language  <pre>  deactivate_language('en');
    </pre> </dd> 
<dt><b>deactivate_all_languages</b></dt> 
<dd>Deactivates all languages  <pre>  deactivate_all_languages();
    </pre> </dd> 
<dt><b>get_all_languages</b></dt> 
<dd>Returns the names of all available languages  <pre>  my @all_languages = get_all_languages();
    </pre> </dd> 
<dt><b>get_active_languages</b></dt> 
<dd>Returns the names of all active languages  <pre>  my @active_languages = get_active_languages();
    </pre> </dd> 
<dt><b>get_inactive_languages</b></dt> 
<dd>Returns the names of all inactive languages  <pre>  my @active_languages = get_inactive_languages();
    </pre> </dd> 
<dt><b>is_active</b></dt> 
<dd>Returns the name of the language if it is active, an empty list otherwise  <pre>  if (is_active('en')) {
    # YOUR CODE HERE
  }
    </pre> </dd> 
<dt><b>is_valid_language</b></dt> 
<dd>Returns the name of the language if it exists, an empty list otherwise  <pre>  if (is_valid_language('en')) {
    # YOUR CODE HERE
  }
    </pre> </dd> 
<dt><b>set_active_languages</b></dt> 
<dd>Sets the active languages  <pre>  set_active_languages('en', 'pt');
  # or
  set_active_languages(get_all_languages());
    </pre> </dd> 
<dt><b>name_of</b></dt> 
<dd>Given the two letter tag of a language, returns its name  <pre>  my $language_name = name_of('pt');
    </pre> </dd>
</dl> <h2>KNOWN LANGUAGES</h2>
<p>Currently, &quot;Lingua::Identify&quot; knows the following languages (33 total):</p>
<dl> 
<dt>AF - Afrikaans</dt> 
 
<dt>BG - Bulgarian</dt> 
 
<dt>BR - Breton</dt> 
 
<dt>BS - Bosnian</dt> 
 
<dt>CY - Welsh</dt> 
 
<dt>DA - Danish</dt> 
 
<dt>DE - German</dt> 
 
<dt>EN - English</dt> 
 
<dt>EO - Esperanto</dt> 
 
<dt>ES - Spanish</dt> 
 
<dt>FI - Finnish</dt> 
 
<dt>FR - French</dt> 
 
<dt>FY - Frisian</dt> 
 
<dt>GA - Irish</dt> 
 
<dt>HR - Croatian</dt> 
 
<dt>HU - Hungarian</dt> 
 
<dt>ID - Indonesian</dt> 
 
<dt>IS - Icelandic</dt> 
 
<dt>IT - Italian</dt> 
 
<dt>LA - Latin</dt> 
 
<dt>MS - Malay</dt> 
 
<dt>NL - Dutch</dt> 
 
<dt>NO - Norwegian</dt> 
 
<dt>PL - Polish</dt> 
 
<dt>PT - Portuguese</dt> 
 
<dt>RO - Romanian</dt> 
 
<dt>RU - Russian</dt> 
 
<dt>SL - Slovene</dt> 
 
<dt>SO - Somali</dt> 
 
<dt>SQ - Albanian</dt> 
 
<dt>SV - Swedish</dt> 
 
<dt>SW - Swahili</dt> 
 
<dt>TR - Turkish</dt> 

</dl> <h2>CONTRIBUTING WITH NEW LANGUAGES</h2>
<p>Please do not contribute with modules you made yourself. It's easier to contribute with unprocessed text, because that allows for new versions of Lingua::Identify not having to drop languages down in case I can't contact you by that time.</p>
<p>Use <i>make-lingua-identify-language</i> to create a new module for your own personal use, if you must, but try to contribute with unprocessed text rather than those modules.</p> <h2>EXAMPLES</h2> <h3>THE BASIC EXAMPLE</h3>
<p>Check the language a given text file is written in:</p>

<pre>  use Lingua::Identify qw/langof/;
  my $text = join &quot;\n&quot;, &lt;&gt;;
  # identify the language by letting the module decide on the best way
  # to do so
  my $language = langof($text);
</pre> <h3>IDENTIFYING BETWEEN TWO LANGUAGES</h3>
<p>Check the language a given text file is written in, supposing you happen to know it's either Portuguese or English:</p>

<pre>  use Lingua::Identify qw/langof set_active_languages/;
  set_active_languages(qw/pt en/);
  my $text = join &quot;\n&quot;, &lt;&gt;;
  # identify the language by letting the module decide on the best way
  # to do so
  my $language = langof($text);
</pre> <h2>TO DO</h2>
<ul> <li>WordNgrams based methods;</li> <li>More languages (always);</li> <li>File recognition and treatment;</li> <li>Deal with different encodings;</li> <li>Create sets of languages and allow their activation/deactivation;</li> <li>There should be a way of knowing the default configuration (other than using the dummy mode, of course, or than accessing the variables directly);</li> <li>Add a section about other similar tools.</li>
</ul> <h2>ACKNOWLEDGMENTS</h2>
<p>The following people and/or projects helped during this tool development:</p>

<pre>   * EuroParl v5 corpus was used to train Dutch, German, English,
     Spanish, Finish, French, Italian, Portuguese, Danish and Swedish.
</pre> <h2>SEE ALSO</h2>
<p><b>langident</b>(1), <b>Text::ExtractWords</b>(3), <b>Text::Ngram</b>(3), <b>Text::Affixes</b>(3).</p>
<p>ISO 639 Language Codes, at http://www.w3.org/WAI/ER/IG/ert/iso639.htm</p> <h2>AUTHOR</h2>
<p>Alberto Simoes, &quot;&lt;ambs@cpan.org&gt;&quot;</p>
<p>Jose Castro, &quot;&lt;cog@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2010 Alberto Simoes, All Rights Reserved. Copyright 2004-2008 Jose Castro, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
