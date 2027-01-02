---
title: "Text::WordDiff(3)"
name: "text-worddiff"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-worddiff/"
description: "Text::WordDiff – Track changes between documents"
---

<p>Text::WordDiff - Track changes between documents</p> <h2>Synopsis</h2>
<pre><code>    use Text::WordDiff;
    my $diff = word_diff 'file1.txt', 'file2.txt', { STYLE =&gt; 'HTML' };
    my $diff = word_diff \$string1,   \$string2,   { STYLE =&gt; 'ANSIColor' };
    my $diff = word_diff \*FH1,       \*FH2;       \%options;
    my $diff = word_diff \&amp;reader1,   \&amp;reader2;
    my $diff = word_diff \@records1,  \@records2;
    # May also mix input types:
    my $diff = word_diff \@records1,  'file_B.txt';</code></pre><h2>Description</h2>
<p>This module is a variation on the lovely Text::Diff module. Rather than generating traditional line-oriented diffs, however, it generates word-oriented diffs. This can be useful for tracking changes in narrative documents or documents with very long lines. To diff source code, one is still best off using Text::Diff. But if you want to see how a short story changed from one version to the next, this module will do the job very nicely.</p> <h3>What is a Word?</h3>
<p>I'm glad you asked! Well, sort of. It's a really hard question to answer. I consulted a number of sources, but really just did my best to punt on the question by reformulating it as, &quot;How do I split text up into individual words?&quot; The short answer is to split on word boundaries. However, every word has two boundaries, one at the beginning and one at the end. So splitting on &quot;/\b/&quot; didn't work so well. What I really wanted to do was to split on the <i>beginning</i> of every word. Fortunately, _Mastering Regular Expressions_ has a recipe for that: &quot;/(?&lt;!\w)(?=\w)/&quot;. I've borrowed this regular expression for use in Perls before 5.6.x, but go for the Unicode variant in 5.6.0 and newer: &quot;/(?&lt;!\p{IsWord})(?=\p{IsWord})/&quot;. Adding some additional controls for punctuation and control characters, this sentence, for example, would be split up into the following tokens:</p>

<pre>  my @words = (
      &quot;Adding &quot;,
      &quot;some &quot;,
      &quot;additional &quot;,
      &quot;controls&quot;,
      &quot;\n&quot;,
      &quot;for &quot;,
      &quot;punctuation &quot;,
      &quot;and &quot;,
      &quot;control &quot;,
      &quot;characters&quot;,
      &quot;, &quot;,
      &quot;this &quot;,
      &quot;sentence&quot;,
      &quot;, &quot;,
      &quot;for &quot;,
      &quot;example&quot;,
      &quot;, &quot;,
      &quot;would &quot;,
      &quot;be&quot;,
      &quot;\n&quot;,
      &quot;split &quot;,
      &quot;up &quot;,
      &quot;into &quot;,
      &quot;the &quot;,
      &quot;following &quot;,
      &quot;tokens&quot;,
      &quot;:&quot;,
  );
</pre>
<p>So it's not just comparing words, but word-like tokens and control/punctuation tokens. This makes sense to me, at least, as the diff is between these tokens, and thus leads to a nice word-and-space-and-punctuation type diff. It's not unlike what a word processor might do (although a lot of them are character-based, but that seemed a bit extreme--feel free to dupe this module into Text::CharDiff!).</p>
<p>Now, I acknowledge that there are localization issues with this approach. In particular, it will fail with Chinese, Japanese, and Korean text, as these languages don't put non-word characters between words. Ideally, Test::WordDiff would then split on every character (since a single character often equals a word), but such is not the case when the &quot;utf8&quot; flag is set on a string. For example, This simple script:</p>

<pre>  use strict;
  use utf8;
  use Data::Dumper;
  my $string = 'XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX';
  my @tokens = split /(?&lt;!\p{IsWord})(?=\p{IsWord})/msx, $string;
  print Dumper \@tokens;
</pre>
<p>Outputs:</p>

<pre>  $VAR1 = [
            &quot;\x{bf08}\x{bf09}\x{bf18}\x{bf19}\x{bf1b}\x{bf1c}\x{bf1d}\x{bf40}\x{bf41}\x{bf44}\x{bf48}\x{bf50}\x{bf51}\x{bf55}\x{bf94}\x{bfb0}\x{bfc5}\x{bfcc}\x{bfcd}\x{bfd0}\x{bfd4}\x{bfdc}\x{bfdf}\x{bfe1}\x{c03c}\x{c051}\x{c058}\x{c05c}\x{c060}\x{c068}\x{c069}\x{c090}&quot;
          ];
</pre>
<p>Not so useful. It seems to be less of a problem if the &quot;use utf8;&quot; line is commented out, in which case we get:</p>

<pre>  $VAR1 = [
            'X',
            'X',
            'X',
            'X',
            'X',
            'X',
            'X',
            'X',
            'X',
            'X',
            'X',
            'X',
            'X',
            'X',
            'X',
            'X',
            'X',
            'X',
            'X',
            'X',
            'X',
            'X',
            'X',
            'X',
            '?',
            '?X',
            'X',
            'X',
            'X',
            'X',
            'X',
            'X'
          ];
</pre>
<p>Someone whose more familiar with non-space-using languages will have to explain to me how I might be able to duplicate this pattern within the scope of &quot;use utf8;&quot;, seing as it may very well be important to have it on in order to ensure proper character semantics.</p>
<p>However, if my word tokenization approach is just too naive, and you decide that you need to take a different approach (maybe use Lingua::ZH::Toke or similar module), you can still use this module; you'll just have to tokenize your strings into words yourself, and pass them to <b>word_diff()</b> as array references:</p>

<pre>  word_diff \@my_words1, \@my_words2;
</pre> <h2>Options</h2>
<p><b>word_diff()</b> takes two arguments from which to draw input and an optional hash reference of options to control its output. The first two arguments contain the data to be diffed, and each may be in the form of any of the following (that is, they can be in two different formats):</p>
<ul> <li>String <p>A bare scalar will be assumed to be a file name. The file will be opened and split up into words. <b>word_diff()</b> will also &quot;stat&quot; the file to get the last modified time for use in the header, unless the relevant option (&quot;MTIME_A&quot; or &quot;MTIME_B&quot;) has been specified explicitly.</p> </li> <li>Scalar Reference <p>A scalar reference will be assumed to refer to a string. That string will be split up into words.</p> </li> <li>Array Reference <p>An array reference will be assumed to be a list of words.</p> </li> <li>File Handle <p>A glob or IO::Handle-derived object will be read from and split up into its constituent words.</p> </li>
</ul>
<p>The optional hash reference may contain the following options. Additional options may be specified by the formattting class; see the specific class for details.</p>
<ul> <li>STYLE <p>&quot;ANSIColor&quot;, &quot;HTML&quot; or an object or class name for a class providing &quot;file_header()&quot;, &quot;hunk_header()&quot;, &quot;same_items()&quot;, &quot;delete_items()&quot;, &quot;insert_items()&quot;, &quot;hunk_footer()&quot; and &quot;file_footer()&quot; methods. Defaults to &quot;ANSIColor&quot; for nice display of diffs in an ANSI Color-supporting terminal.</p> <p>If the package indicated by the &quot;STYLE&quot; has no &quot;new()&quot; method, &quot;word_diff()&quot; will load it automatically (lazy loading). It will then instantiate an object of that class, passing in the options hash reference with which the formatting class can initialize the object.</p> <p>Styles may be specified as class names (&quot;STYLE =&gt; &quot;My::Foo&quot;&quot;), in which case they will be instantiated by calling the &quot;new()&quot; construcctor and passing in the options hash reference, or as objects (&quot;STYLE =&gt; My::Foo-&gt;new&quot;).</p> <p>The simplest way to implement your own formatting style is to create a new class that inherits from Text::WordDiff::Base, wherein the &quot;new()&quot; method is already provided, and the &quot;file_header()&quot; returns a Unified diff-style header. All of the other formatting methods simply return empty strings, and are therefore ripe for overriding.</p> </li> <li>FILENAME_A, MTIME_A, FILENAME_B, MTIME_B <p>The name of the file and the modification time &quot;files&quot; in epoch seconds. Unless a defined value is specified for these options, they will be filled in for each file when <b>word_diff()</b> is passed a filename. If a filename is not passed in and &quot;FILENAME_A&quot; and &quot;FILENAME_B&quot; are not defined, the header will not be printed by the base formatting base class.</p> </li> <li>OUTPUT <p>The method by which diff output should be, well, <i>output</i>. Examples and their equivalent subroutines:</p>  <pre>    OUTPUT =&gt; \*FOOHANDLE,   # like: sub { print FOOHANDLE shift() }
    OUTPUT =&gt; \$output,      # like: sub { $output .= shift }
    OUTPUT =&gt; \@output,      # like: sub { push @output, shift }
    OUTPUT =&gt; sub { $output .= shift },
    </pre> <p>If &quot;OUTPUT&quot; is not defined, <b>word_diff()</b> will simply return the diff as a string. If &quot;OUTPUT&quot; is a code reference, it will be called once with the file header, once for each hunk body, and once for each piece of content. If &quot;OUTPUT&quot; is an IO::Handle-derived object, output will be sent to that handle.</p> </li> <li>FILENAME_PREFIX_A, FILENAME_PREFIX_B <p>The string to print before the filename in the header. Defaults are &quot;---&quot;, &quot;+++&quot;.</p> </li> <li>DIFF_OPTS <p>A hash reference to be passed as the options to &quot;Algorithm::Diff-&gt;new&quot;. See Algorithm::Diff for details on available options.</p> </li>
</ul> <h2>Formatting Classes</h2>
<p>Text::WordDiff comes with two formatting classes:</p>
<dl> 
<dt>Text::WordDiff::ANSIColor</dt> 
<dd>This is the default formatting class. It emits a header and then the diff content, with deleted text in bodfaced red and inserted text in boldfaced green.</dd> 
<dt>Text::WordDiff::HTML</dt> 
<dd>Specify &quot;STYLE =&gt; 'HTML'&quot; to take advantage of this formatting class. It outputs the diff content as XHTML, with deleted text in &quot;&lt;del&gt;&quot; elements and inserted text in &quot;&lt;ins&gt;&quot; elements.</dd>
</dl>
<p>To implement your own formatting class, simply inherit from Text::WordDiff::Base and override its methods as necssary. By default, only the &quot;file_header()&quot; formatting method returns a value. All others simply return empty strings, and are therefore ripe for overriding:</p>

<pre>  package My::WordDiff::Format;
  use base 'Text::WordDiff::Base';
  sub file_footer { return &quot;End of diff\n&quot;; }
</pre>
<p>The methods supplied by the base class are:</p>
<dl> 
<dt>&quot;new()&quot;</dt> 
<dd>Constructs and returns a new formatting object. It takes a single hash reference as its argument, and uses it to construct the object. The nice thing about this is that if you want to support other options in your formatting class, you can just use them in the formatting object constructed by the Text::WordDiff::Base class and document that they can be passed as part of the options hash refernce to <b>word_diff()</b>.</dd> 
<dt>&quot;file_header()&quot;</dt> 
<dd>Called once for a single call to &quot;word_diff()&quot;, this method outputs the header for the whole diff. This is the only formatting method in the base class that returns anything other than an empty string. It collects the filenames from &quot;filname_a()&quot; and &quot;filename_b()&quot; and, if they're defined, uses the relevant prefixes and modification times to return a unified diff-style header.</dd> 
<dt>&quot;hunk_header()&quot;</dt> 
<dd>This method is called for each diff hunk. It should output any necessary header for the hunk.</dd> 
<dt>&quot;same_items()&quot;</dt> 
<dd>This method is called for items that have not changed between the two sequnces being compared. The unchanged items will be passed as a list to the method.</dd> 
<dt>&quot;delete_items&quot;</dt> 
<dd>This method is called for items in the first sequence that are not present in the second sequcne. The deleted items will be passed as a list to the method.</dd> 
<dt>&quot;insert_items&quot;</dt> 
<dd>This method is called for items in the second sequence that are not present in the first sequcne. The inserted items will be passed as a list to the method.</dd> 
<dt>&quot;hunk_footer&quot;</dt> 
<dd>This method is called at the end of a hunk. It should output any necessary content to close out the hunk.</dd> 
<dt>&quot;file_footer()&quot;</dt> 
<dd>This method is called once when the whole diff has been procssed. It should output any necessary content to close out the diff file.</dd> 
<dt>&quot;filename_a&quot;</dt> 
<dd>This accessor returns the value specified for the &quot;FILENAME_A&quot; option to <b>word_diff()</b>.</dd> 
<dt>&quot;filename_b&quot;</dt> 
<dd>This accessor returns the value specified for the &quot;FILENAME_B&quot; option to <b>word_diff()</b>.</dd> 
<dt>&quot;mtime_a&quot;</dt> 
<dd>This accessor returns the value specified for the &quot;MTIME_A&quot; option to <b>word_diff()</b>.</dd> 
<dt>&quot;mtime_b&quot;</dt> 
<dd>This accessor returns the value specified for the &quot;MTIME_B&quot; option to <b>word_diff()</b>.</dd> 
<dt>&quot;filename_prefix_a&quot;</dt> 
<dd>This accessor returns the value specified for the &quot;FILENAME_PREFIX_A&quot; option to <b>word_diff()</b>.</dd> 
<dt>&quot;filename_prefix_b&quot;</dt> 
<dd>This accessor returns the value specified for the &quot;FILENAME_PREFIX_B&quot; option to <b>word_diff()</b>.</dd>
</dl> <h2>See Also</h2>
<dl> 
<dt>Text::Diff</dt> 
<dd>Inspired the interface and implementation of this module. Thanks Barry!</dd> 
<dt>Text::ParagraphDiff</dt> 
<dd>A module that attempts to diff paragraphs and the words in them.</dd> 
<dt>Algorithm::Diff</dt> 
<dd>The module that makes this all possible.</dd>
</dl> <h2>Support</h2>
<p>This module is stored in an open GitHub repository &lt;http://github.com/theory/text-worddiff/&gt;. Feel free to fork and contribute!</p>
<p>Please file bug reports via GitHub Issues &lt;http://github.com/theory/text-worddiff/issues/&gt; or by sending mail to bug-Text-WordDiff@rt.cpan.org &lt;mailto:bug-Text-WordDiff@rt.cpan.org&gt;.</p> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p>
<p>Currently maintained by the developers of The Perl Shop &lt;tps@cpan.org&gt;.</p> <h2>Copyright and License</h2>
<p>Copyright (c) 2005-2011 David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
