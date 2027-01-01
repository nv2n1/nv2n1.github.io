---
title: "Pod::Spell(3)"
name: "pod-spell"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-spell/"
description: "Pod::Spell – a formatter for spellchecking Pod"
---

<p>Pod::Spell – a formatter for spellchecking Pod</p> <h2>VERSION</h2>
<p>version 1.27</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pod::Spell;
    Pod::Spell-&gt;new-&gt;parse_from_file( 'File.pm' );
    Pod::Spell-&gt;new-&gt;parse_from_filehandle( $infile, $outfile );</code></pre><p>Also look at podspell</p><pre><code>    % perl -MPod::Spell -e "Pod::Spell-&gt;new-&gt;parse_from_file(shift)" Thing.pm |spell |fmt</code></pre><p>...or instead of piping to spell or "ispell", use "&gt;temp.txt", and open temp.txt in your word processor for spell-checking.</p><h2>DESCRIPTION</h2>
<p>Pod::Spell is a Pod formatter whose output is good for spellchecking. Pod::Spell is rather like Pod::Text, except that it doesn't put much effort into actual formatting, and it suppresses things that look like Perl symbols or Perl jargon (so that your spellchecking program won't complain about mystery words like &quot;$thing&quot; or &quot;&quot;Foo::Bar&quot;&quot; or &quot;hashref&quot;).</p>
<p>This class works by filtering out words that look like Perl or any form of computerese (like &quot;$thing&quot; or &quot;&quot;N&gt;7&quot;&quot; or &quot;&quot;@{$foo}{'bar','baz'}&quot;&quot;, anything in C&lt;...&gt; or F&lt;...&gt; codes, anything in verbatim paragraphs (code blocks), and anything in the stopword list. The default stopword list for a document starts out from the stopword list defined by Pod::Wordlist, and can be supplemented (on a per-document basis) by having &quot;=for stopwords&quot; / &quot;=for :stopwords&quot; region(s) in a document.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    Pod::Spell-&gt;new(%options)
</pre>
<p>Creates a new Pod::Spell instance. Accepts several options:</p>
<dl> 
<dt>debug</dt> 
<dd>When set to a true value, will output debugging messages about how the Pod is being processed. <p>Defaults to false.</p> </dd> 
<dt>stopwords</dt> 
<dd>Can be specified to use an alternate wordlist instance. <p>Defaults to a new Pod::Wordlist instance.</p> </dd> 
<dt>no_wide_chars</dt> 
<dd>Will be passed to Pod::Wordlist when creating a new instance. Causes all words with characters outside the Latin-1 range to be stripped from the output.</dd>
</dl> <h3>stopwords</h3>
<pre>    $self-&gt;stopwords-&gt;isa('Pod::WordList'); # true
</pre> <h3>parse_from_filehandle($in_fh,$out_fh)</h3>
<p>This method takes an input filehandle (which is assumed to already be opened for reading) and reads the entire input stream looking for blocks (paragraphs) of POD documentation to be processed. If no first argument is given the default input filehandle &quot;STDIN&quot; is used.</p>
<p>The $in_fh parameter may be any object that provides a <b>getline()</b> method to retrieve a single line of input text (hence, an appropriate wrapper object could be used to parse PODs from a single string or an array of strings).</p> <h3>parse_from_file($filename,$outfile)</h3>
<p>This method takes a filename and does the following:</p>
<ul> <li>opens the input and output files for reading (creating the appropriate filehandles)</li> <li>invokes the <b>parse_from_filehandle()</b> method passing it the corresponding input and output filehandles.</li> <li>closes the input and output files.</li>
</ul>
<p>If the special input filename &quot;&quot;, &quot;-&quot; or &quot;&lt;&amp;STDIN&quot; is given then the STDIN filehandle is used for input (and no open or close is performed). If no input filename is specified then &quot;-&quot; is implied. Filehandle references, or objects that support the regular IO operations (like &quot;&lt;$fh&gt;&quot; or &quot;$fh-&lt;Egt&quot;getline&gt;) are also accepted; the handles must already be opened.</p>
<p>If a second argument is given then it should be the name of the desired output file. If the special output filename &quot;-&quot; or &quot;&gt;&amp;STDOUT&quot; is given then the STDOUT filehandle is used for output (and no open or close is performed). If the special output filename &quot;&gt;&amp;STDERR&quot; is given then the STDERR filehandle is used for output (and no open or close is performed). If no output filehandle is currently in use and no output filename is specified, then &quot;-&quot; is implied. Alternatively, filehandle references or objects that support the regular IO operations (like &quot;print&quot;, e.g. IO::String) are also accepted; the object must already be opened.</p> <h2>ENCODINGS</h2>
<p>If your Pod is encoded in something other than Latin-1, it should declare an encoding using the &quot;&quot;=encoding <i>encodingname</i>&quot;&quot; in perlpod directive.</p> <h2>ADDING STOPWORDS</h2>
<p>You can add stopwords on a per-document basis with &quot;=for stopwords&quot; / &quot;=for :stopwords&quot; regions, like so:</p>

<pre>    =for stopwords  plok Pringe zorch   snik !qux
    foo bar baz quux quuux
</pre>
<p>This adds every word in that paragraph after &quot;stopwords&quot; to the stopword list, effective for the rest of the document. In such a list, words are whitespace-separated. (The amount of whitespace doesn't matter, as long as there's no blank lines in the middle of the paragraph.) Plural forms are added automatically using Lingua::EN::Inflect. Words beginning with &quot;!&quot; are <i>deleted</i> from the stopword list -- so &quot;!qux&quot; deletes &quot;qux&quot; from the stopword list, if it was in there in the first place. Note that if a stopword is all-lowercase, then it means that it's okay in <i>any</i> case; but if the word has any capital letters, then it means that it's okay <i>only</i> with <i>that</i> case. So a Wordlist entry of &quot;perl&quot; would permit &quot;perl&quot;, &quot;Perl&quot;, and (less interestingly) &quot;PERL&quot;, &quot;pERL&quot;, &quot;PerL&quot;, et cetera. However, a Wordlist entry of &quot;Perl&quot; catches only &quot;Perl&quot;, not &quot;perl&quot;. So if you wanted to make sure you said only &quot;Perl&quot;, never &quot;perl&quot;, you could add this to the top of your document:</p>

<pre>    =for stopwords !perl Perl
</pre>
<p>Then all instances of the word &quot;Perl&quot; would be weeded out of the Pod::Spell-formatted version of your document, but any instances of the word &quot;perl&quot; would be left in (unless they were in a C&lt;...&gt; or F&lt;...&gt; style).</p>
<p>You can have several &quot;=for stopwords&quot; regions in your document. You can even express them like so:</p>

<pre>    =begin stopwords
    plok Pringe zorch
    snik !qux
    foo bar
    baz quux quuux
    =end stopwords
</pre>
<p>If you want to use E&lt;...&gt; sequences in a &quot;stopwords&quot; region, you have to use &quot;:stopwords&quot;, as here:</p>

<pre>    =for :stopwords
    virtE&lt;ugrave&gt;
</pre>
<p>...meaning that you're adding a stopword of &quot;virtù&quot;. If you left the &quot;:&quot; out, that would mean you were adding a stopword of &quot;virtE&lt;ugrave&gt;&quot; (with a literal E, a literal &lt;, etc), which will have no effect, since any occurrences of virtE&lt;ugrave&gt; don't look like a normal human-language word anyway, and so would be screened out before the stopword list is consulted anyway.</p> <h2>CAVEATS</h2> <h3>finding stopwords defined with &quot;=for&quot;</h3>
<p>Pod::Spell makes a single pass over the POD. Stopwords must be added <b>before</b> they show up in the POD.</p> <h2>HINT</h2>
<p>If you feed output of Pod::Spell into your word processor and run a spell-check, make sure you're <i>not</i> also running a grammar-check -- because Pod::Spell drops words that it thinks are Perl symbols, jargon, or stopwords, this means you'll have ungrammatical sentences, what with words being missing and all. And you don't need a grammar checker to tell you that.</p> <h2>SEE ALSO</h2>
<ul> <li>Pod::Wordlist</li> <li>Pod::Simple</li> <li>podchecker also known as Pod::Checker</li> <li>perlpod, perlpodspec</li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Pod-Spell&gt; or by email to bug-Pod-Spell@rt.cpan.org &lt;mailto:bug-Pod-Spell@rt.cpan.org&gt;.</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHORS</h2>
<ul> <li>Sean M. Burke &lt;sburke@cpan.org&gt;</li> <li>Caleb Cushing &lt;xenoterracide@gmail.com&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Kent Fredric &lt;kentfredric@gmail.com&gt;</li> <li>Mohammad S Anwar &lt;mohammad.anwar@yahoo.com&gt;</li> <li>Olivier Mengué &lt;dolmen@cpan.org&gt;</li> <li>Paulo Custodio &lt;pauloscustodio@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Olivier Mengué.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
