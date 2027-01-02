---
title: "Text::Format(3)"
name: "text-format"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-format/"
description: "Text::Format – Various subroutines to format text."
---

<p>Text::Format – Various subroutines to format text.</p> <h2>VERSION</h2>
<p>version 0.63</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::Format;
    my $text = Text::Format-&gt;new (
        {
            text           =&gt;  [], # all
            columns        =&gt;  72, # format, paragraphs, center
            leftMargin     =&gt;   0, # format, paragraphs, center
            rightMargin    =&gt;   0, # format, paragraphs, center
            firstIndent    =&gt;   4, # format, paragraphs
            bodyIndent     =&gt;   0, # format, paragraphs
            rightFill      =&gt;   0, # format, paragraphs
            rightAlign     =&gt;   0, # format, paragraphs
            justify        =&gt;   0, # format, paragraphs
            extraSpace     =&gt;   0, # format, paragraphs
            abbrevs        =&gt;  {}, # format, paragraphs
            hangingIndent  =&gt;   0, # format, paragraphs
            hangingText    =&gt;  [], # format, paragraphs
            noBreak        =&gt;   0, # format, paragraphs
            noBreakRegex   =&gt;  {}, # format, paragraphs
            tabstop        =&gt;   8, # expand, unexpand,  center
        }
    ); # these are the default values
    my %abbr = (foo =&gt; 1, bar =&gt; 1);
    $text-&gt;abbrevs(\%abbr);
    $text-&gt;abbrevs();
    $text-&gt;abbrevs({foo =&gt; 1,bar =&gt; 1});
    $text-&gt;abbrevs(qw/foo bar/);
    $text-&gt;text(\@text);
    $text-&gt;columns(132);
    $text-&gt;tabstop(4);
    $text-&gt;extraSpace(1);
    $text-&gt;firstIndent(8);
    $text-&gt;bodyIndent(4);
    $text-&gt;config({tabstop =&gt; 4,firstIndent =&gt; 0});
    $text-&gt;rightFill(0);
    $text-&gt;rightAlign(0);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>format</b> routine will format under all circumstances even if the width isn't enough to contain the longest words. <i>Text::Wrap</i> will die under these circumstances, although I am told this is fixed. If columns is set to a small number and words are longer than that and the leading 'whitespace' than there will be a single word on each line. This will let you make a simple word list which could be indented or right aligned. There is a chance for croaking if you try to subvert the module. If you don't pass in text then the internal text is worked on, though not modified.</p>
<p><i>Text::Format</i> is meant for more powerful text formatting than what <i>Text::Wrap</i> allows. I also have a module called <i>Text::NWrap</i> that is meant as a direct replacement for <i>Text::Wrap</i>. <i>Text::NWrap</i> requires <i>Text::Format</i> since it uses <i>Text::Format-&gt;format</i> to do the actual wrapping but gives you the interface of <i>Text::Wrap</i>.</p>
<p>General setup should be explained with the below graph.</p>

<pre>                           columns
&lt;------------------------------------------------------------&gt;
&lt;----------&gt;&lt;------&gt;&lt;---------------------------&gt;&lt;-----------&gt;
 leftMargin  indent  text is formatted into here  rightMargin
</pre>
<p>indent is firstIndent or bodyIndent depending on where we are in the paragraph.</p>
<dl> 
<dt><b>format</b> @ARRAY || \@ARRAY || [&lt;FILEHANDLE&gt;] || NOTHING</dt> 
<dd>Allows one to do some advanced formatting of text into a paragraph, with indent for first line and body set separately. Can specify total width of text, right fill with spaces or right align or justify (align to both margins), right margin and left margin, non-breaking space, two spaces at end of sentence, hanging indents (tagged paragraphs). Strips all leading and trailing whitespace before proceeding. Text is first split into words and then reassembled. If no text is passed in then the internal text in the object is formatted.</dd> 
<dt><b>paragraphs</b> @ARRAY || \@ARRAY || [&lt;FILEHANDLE&gt;] || NOTHING</dt> 
<dd>Considers each element of text as a paragraph and if the indents are the same for first line and the body then the paragraphs are separated by a single empty line otherwise they follow one under the other. If hanging indent is set then a single empty line will separate each paragraph as well. Calls <i>format</i> to do the actual formatting. If no text is passed in then the internal text in the object is formatted, though not changed.</dd> 
<dt><b>center</b> @ARRAY || NOTHING</dt> 
<dd>Centers a list of strings in @ARRAY or internal text. Empty lines appear as, you guessed it, empty lines. Center strips all leading and trailing whitespace before proceeding. Left margin and right margin can be set. If no text is passed in then the internal text in the object is formatted.</dd> 
<dt><b>expand</b> @ARRAY || NOTHING</dt> 
<dd>Expand tabs in the list of text to tabstop number of spaces in @ARRAY or internal text. Doesn't modify the internal text just passes back the modified text. If no text is passed in then the internal text in the object is formatted.</dd> 
<dt><b>unexpand</b> @ARRAY || NOTHING</dt> 
<dd>Tabstop number of spaces are turned into tabs in @ARRAY or internal text. Doesn't modify the internal text just passes back the modified text. If no text is passed in then the internal text in the object is formatted.</dd> 
<dt><b>new</b> \%HASH || NOTHING</dt> 
<dd>Instantiates the object. If you pass a reference to a hash, or an anonymous hash then it is used in setting attributes.</dd> 
<dt><b>config</b> \%HASH</dt> 
<dd>Allows the configuration of all object attributes at once. Returns the object prior to configuration. You can use it to make a clone of your object before you change attributes.</dd> 
<dt><b>columns</b> NUMBER || NOTHING</dt> 
<dd>Set width of text or retrieve width. This is total width and includes indentation and the right and left margins.</dd> 
<dt><b>tabstop</b> NUMBER || NOTHING</dt> 
<dd>Set tabstop size or retrieve tabstop size, only used by expand, unexpand and center.</dd> 
<dt><b>firstIndent</b> NUMBER || NOTHING</dt> 
<dd>Set or get indent for the first line of paragraph. This is the number of spaces to indent.</dd> 
<dt><b>bodyIndent</b> NUMBER || NOTHING</dt> 
<dd>Set or get indent for the body of paragraph. This is the number of spaces to indent.</dd> 
<dt><b>leftMargin</b> NUMBER || NOTHING</dt> 
<dd>Set or get width of left margin. This is the number of spaces used for the margin.</dd> 
<dt><b>rightMargin</b> NUMBER || NOTHING</dt> 
<dd>Set or get width of right margin. This is the number of spaces used for the margin.</dd> 
<dt><b>rightFill</b> 0 || 1 || NOTHING</dt> 
<dd>Set right fill or retrieve its value. The filling is done with spaces. Keep in mind that if <i>rightAlign</i> is also set then both <i>rightFill</i> and <i>rightAlign</i> are ignored.</dd> 
<dt><b>rightAlign</b> 0 || 1 || NOTHING</dt> 
<dd>Set right align or retrieve its value. Text is aligned with the right side of the margin. Keep in mind that if <i>rightFill</i> is also set then both <i>rightFill</i> and <i>rightAlign</i> are ignored.</dd> 
<dt><b>justify</b> 0 || 1 || NOTHING</dt> 
<dd>Set justify or retrieve its value. Text is aligned with both margins, adding extra spaces as necessary to align text with left and right margins. Keep in mind that if either of <i>rightAlign</i> or <i>rightFill</i> are set then <i>justify</i> is ignored, even if both are set in which case they are all ignored.</dd> 
<dt><b>text</b> \@ARRAY || NOTHING</dt> 
<dd>Pass in a reference to your text, or an anonymous array of text that you want the routines to manipulate. Returns the text held in the object.</dd> 
<dt><b>hangingIndent</b> 0 || 1 || NOTHING</dt> 
<dd>Use hanging indents in front of a paragraph, returns current value of attribute. This is also called a tagged paragraph.</dd> 
<dt><b>hangingText</b> \@ARRAY || NOTHING</dt> 
<dd>The text that will be displayed in front of each paragraph, if you call <i>format</i> then only the first element is used, if you call <i>paragraphs</i> then <i>paragraphs</i> cycles through all of them. If you have more paragraphs than elements in your array than the remainder of the paragraphs will not have a hanging indented text. Pass a reference to your array. This is also called a tagged paragraph.</dd> 
<dt><b>noBreak</b> 0 || 1 || NOTHING</dt> 
<dd>Set whether you want to use the non-breaking space feature (see <b>noBreakRegex</b> below).</dd> 
<dt><b>noBreakRegex</b> \%HASH || NOTHING</dt> 
<dd>Pass in a reference to a hash that would hold the regexes on which not to break. In order for this to happen, it requires <b>noBreak</b> to be set to <b>true</b> - see above. Without any arguments, it returns the hash. E.g:  <pre>    {'^Mrs?\.$' =&gt; '^\S+$','^\S+$' =&gt; '^(?:S|J)r\.$'}
    </pre> <p>don't break names such as Mr. Jones, Mrs. Jones, Jones Jr.</p> <p>The breaking algorithm is simple. If there should not be a break at the current end of sentence, then a backtrack is done till there are two words on which breaking is allowed. If no two such words are found then the end of sentence is broken anyhow. If there is a single word on current line then no backtrack is done and the word is stuck on the end. This is so you can make a list of names for example.</p> <p><b>Note</b>: this feature requires <b>noBreak</b> to be set to true.</p> </dd> 
<dt><b>extraSpace</b> 0 || 1 || NOTHING</dt> 
<dd>Add extra space after end of sentence, normally <i>format</i> would add 1 space after end of sentence, if this is set to 1 then 2 spaces are used. Abbreviations are not followed by two spaces. There are a few internal abbreviations and you can add your own to the object with <i>abbrevs</i></dd> 
<dt><b>abbrevs</b> \%HASH || @ARRAY || NOTHING</dt> 
<dd>Add to the current abbreviations, takes a reference to your hash or an array of abbreviations, if called a second time the original reference is removed and replaced by the new one. Returns the current INTERNAL abbreviations.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>    use Text::Format;
    my $text = Text::Format-&gt;new;
    $text-&gt;rightFill(1);
    $text-&gt;columns(65);
    $text-&gt;tabstop(4);
    print $text-&gt;format(&quot;a line to format to an indented regular
            paragraph using 65 character wide display&quot;);
    print $text-&gt;paragraphs(&quot;paragraph one&quot;,&quot;paragraph two&quot;);
    print $text-&gt;center(&quot;hello world&quot;,&quot;nifty line 2&quot;);
    print $text-&gt;expand(&quot;\t\thello world\n&quot;,&quot;hmm,\twell\n&quot;);
    print $text-&gt;unexpand(&quot;    hello world\n&quot;,&quot;    hmm&quot;);
    $text-&gt;config({columns =&gt; 132, tabstop =&gt; 4});
    $text = Text::Format-&gt;new();
    print $text-&gt;format(@text);
    print $text-&gt;paragraphs(@text);
    print $text-&gt;center(@text);
    print $text-&gt;format([&lt;FILEHANDLE&gt;]);
    print $text-&gt;format([$fh-&gt;getlines()]);
    print $text-&gt;paragraphs([&lt;FILEHANDLE&gt;]);
    print $text-&gt;expand(@text);
    print $text-&gt;unexpand(@text);
    $text = Text::Format-&gt;new
        ({tabstop =&gt; 4,bodyIndent =&gt; 4,text =&gt; \@text});
    print $text-&gt;format();
    print $text-&gt;paragraphs();
    print $text-&gt;center();
    print $text-&gt;expand();
    print $text-&gt;unexpand();
    print Text::Format-&gt;new({columns =&gt; 95})-&gt;format(@text);
</pre> <h2>BUGS</h2>
<p>Line length can exceed the number of specified columns if columns is set to a small number and long words plus leading whitespace exceed the specified column length. Actually I see this as a feature since it can be used to make up a nice word list.</p> <h2>LICENSE</h2>
<p>Copyright (c) 1998 Gabor Egressy. All rights reserved.</p>
<p>This program is free software; you can redistribute and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Gabor Egressy <b>gabor@vmunix.com</b></p>
<p>Copyright (c) 1998 Gabor Egressy. All rights reserved. All wrongs reversed. This program is free software; you can redistribute and/or modify it under the same terms as Perl itself.</p>
<p>Adopted and modified by Shlomi Fish, &lt;http://www.shlomifish.org/&gt; - all rights disclaimed.</p> <h2>ACKNOWLEDGMENTS</h2>
<p><b>Tom Phoenix</b></p>
<p>Found a bug with code for two spaces at the end of the sentence and provided a code fragment for a better solution. Also some preliminary suggestions on the design.</p>
<p><b>Brad Appleton</b></p>
<p>Suggestion and explanation of hanging indents, suggestion for non-breaking whitespace, general suggestions with regard to interface design.</p>
<p><b>Byron Brummer</b></p>
<p>Suggestion for better interface design and object design, code for better implementation of getting abbreviations.</p>
<p><b>H. Merijn Brand</b></p>
<p>Suggestion for a justify feature and original code for doing the justification. I changed the code to take into account the extra space at end of sentence feature.</p>
<p><b>Anne Wainwright</b></p>
<p>Inspired a documentation clarification about <b>noBreak</b> required by <b>noBreakRegex</b> , thanks to a report with a problem.</p>  <h2>SUPPORT</h2> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;https://metacpan.org/release/Text-Format&gt;</p> </li> <li>RT: CPAN's Bug Tracker <p>The RT ( Request Tracker ) website is the default bug/issue tracking system for CPAN.</p> <p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Text-Format&gt;</p> </li> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/Text-Format&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/T/Text-Format&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=Text-Format&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=Text::Format&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-text-format at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=Text-Format&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;https://github.com/shlomif/perl-Module-Format&gt;</p>

<pre>  git clone https://github.com/shlomif/perl-Module-Format
</pre> <h2>AUTHOR</h2>
<p>Shlomi Fish &lt;shlomif@cpan.org&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/shlomif/perl-Module-Format/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Gabor Egressy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
