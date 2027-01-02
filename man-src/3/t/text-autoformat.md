---
title: "Text::Autoformat(3)"
name: "text-autoformat"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-autoformat/"
description: "Text::Autoformat – Automatic text wrapping and reformatting"
---

<p>Text::Autoformat – Automatic text wrapping and reformatting</p> <h2>VERSION</h2>
<p>This document describes version 1.72 of Text::Autoformat</p> <h2>SYNOPSIS</h2>
<pre><code> # Minimal use: read from STDIN, format to STDOUT...
    use Text::Autoformat;
    autoformat;
 # In-memory formatting...
    $formatted = autoformat $rawtext;
 # Configuration...
    $formatted = autoformat $rawtext, { %options };
 # Margins (1..72 by default)...
    $formatted = autoformat $rawtext, { left=&gt;8, right=&gt;70 };
 # Justification (left by default)...
    $formatted = autoformat $rawtext, { justify =&gt; 'left' };
    $formatted = autoformat $rawtext, { justify =&gt; 'right' };
    $formatted = autoformat $rawtext, { justify =&gt; 'full' };
    $formatted = autoformat $rawtext, { justify =&gt; 'centre' };
 # Filling (does so by default)...
    $formatted = autoformat $rawtext, { fill=&gt;0 };
 # Squeezing whitespace (does so by default)...
    $formatted = autoformat $rawtext, { squeeze=&gt;0 };
 # Select appropriate tabspacing (default is 8 spaces per tab):
    $formatted = autoformat $rawtext, { tabspace=&gt;4 };
 # Case conversions...
    $formatted = autoformat $rawtext, { case =&gt; 'lower' };
    $formatted = autoformat $rawtext, { case =&gt; 'upper' };
    $formatted = autoformat $rawtext, { case =&gt; 'sentence' };
    $formatted = autoformat $rawtext, { case =&gt; 'title' };
    $formatted = autoformat $rawtext, { case =&gt; 'highlight' };
    $formatted = autoformat $rawtext, { case =&gt; \&amp;my_case_func };
 # Selective reformatting
    $formatted = autoformat $rawtext, { ignore=&gt;qr/^\t/ };</code></pre><h2>BACKGROUND</h2> <h3>The problem</h3>
<p>Perl plaintext formatters just aren't smart enough. Given a typical piece of plaintext in need of formatting:</p>

<pre>        In comp.lang.perl.misc you wrote:
        : &gt; &lt;CN = Clooless Noobie&gt; writes:
        : &gt; CN&gt; PERL sux because:
        : &gt; CN&gt;    * It doesn't have a switch statement and you have to put $
        : &gt; CN&gt;signs in front of everything
        : &gt; CN&gt;    * There are too many OR operators: having |, || and 'or'
        : &gt; CN&gt;operators is confusing
        : &gt; CN&gt;    * VB rools, yeah!!!!!!!!!
        : &gt; CN&gt; So anyway, how can I stop reloads on a web page?
        : &gt; CN&gt; Email replies only, thanks - I don't read this newsgroup.
        : &gt;
        : &gt; Begone, sirrah! You are a pathetic, Bill-loving, microcephalic
        : &gt; script-infant.
        : Sheesh, what's with this group - ask a question, get toasted! And how
        : *dare* you accuse me of Ianuphilia!
</pre>
<p>both the venerable Unix fmt tool and Perl's standard Text::Wrap module produce:</p>

<pre>        In comp.lang.perl.misc you wrote:  : &gt; &lt;CN = Clooless Noobie&gt;
        writes:  : &gt; CN&gt; PERL sux because:  : &gt; CN&gt;    * It doesn't
        have a switch statement and you have to put $ : &gt; CN&gt;signs in
        front of everything : &gt; CN&gt;    * There are too many OR
        operators: having |, || and 'or' : &gt; CN&gt;operators is confusing
        : &gt; CN&gt;    * VB rools, yeah!!!!!!!!!  : &gt; CN&gt; So anyway, how
        can I stop reloads on a web page?  : &gt; CN&gt; Email replies only,
        thanks - I don't read this newsgroup.  : &gt; : &gt; Begone, sirrah!
        You are a pathetic, Bill-loving, microcephalic : &gt;
        script-infant.  : Sheesh, what's with this group - ask a
        question, get toasted! And how : *dare* you accuse me of
        Ianuphilia!
</pre>
<p>Other formatting modules -- such as Text::Correct and Text::Format -- provide more control over their output, but produce equally poor results when applied to arbitrary input. They simply don't understand the structural conventions of the text they're reformatting.</p> <h3>The solution</h3>
<p>The Text::Autoformat module provides a subroutine named &quot;autoformat&quot; that wraps text to specified margins. However, &quot;autoformat&quot; reformats its input by analysing the text's structure, so it wraps the above example like so:</p>

<pre>        In comp.lang.perl.misc you wrote:
        : &gt; &lt;CN = Clooless Noobie&gt; writes:
        : &gt; CN&gt; PERL sux because:
        : &gt; CN&gt;    * It doesn't have a switch statement and you
        : &gt; CN&gt;      have to put $ signs in front of everything
        : &gt; CN&gt;    * There are too many OR operators: having |, ||
        : &gt; CN&gt;      and 'or' operators is confusing
        : &gt; CN&gt;    * VB rools, yeah!!!!!!!!! So anyway, how can I
        : &gt; CN&gt;      stop reloads on a web page? Email replies
        : &gt; CN&gt;      only, thanks - I don't read this newsgroup.
        : &gt;
        : &gt; Begone, sirrah! You are a pathetic, Bill-loving,
        : &gt; microcephalic script-infant.
        : Sheesh, what's with this group - ask a question, get toasted!
        : And how *dare* you accuse me of Ianuphilia!
</pre>
<p>Note that the various quoting conventions have been observed. In fact, their structure has been used to determine where some paragraphs begin. Furthermore &quot;autoformat&quot; correctly distinguished between the leading '*' bullets of the nested list (which were outdented) and the leading emphatic '*' of &quot;*dare*&quot; (which was inlined).</p> <h2>DESCRIPTION</h2> <h3>Paragraphs</h3>
<p>The fundamental task of the &quot;autoformat&quot; subroutine is to identify and rearrange independent paragraphs in a text. Paragraphs typically consist of a series of lines containing at least one non-whitespace character, followed by one or more lines containing only optional whitespace. This is a more liberal definition than many other formatters use: most require an empty line to terminate a paragraph. Paragraphs may also be denoted by bulleting, numbering, or quoting (see the following sections).</p>
<p>Once a paragraph has been isolated, &quot;autoformat&quot; fills and re-wraps its lines according to the margins that are specified in its argument list. These are placed after the text to be formatted, in a hash reference:</p>

<pre>        $tidied = autoformat($messy, {left=&gt;20, right=&gt;60});
</pre>
<p>By default, &quot;autoformat&quot; uses a left margin of 1 (first column) and a right margin of 72.</p>
<p>You can also control whether (and how) &quot;autoformat&quot; breaks words at the end of a line, using the 'break' option:</p>

<pre>    # Turn off all hyphenation
    use Text::Autoformat qw(autoformat break_wrap);
        $tidied = autoformat($messy, {break=&gt;break_wrap});
    # Default hyphenation
    use Text::Autoformat qw(autoformat break_at);
        $tidied = autoformat($messy, {break=&gt;break_at('-')});
    # Use TeX::Hyphen module's hyphenation (module must be installed)
    use Text::Autoformat qw(autoformat break_TeX);
        $tidied = autoformat($messy, {break=&gt;break_TeX});
</pre>
<p>Normally, &quot;autoformat&quot; only reformats the first paragraph it encounters, and leaves the remainder of the text unaltered. This behaviour is useful because it allows a one-liner invoking the subroutine to be mapped onto a convenient keystroke in a text editor, to provide one-paragraph-at-a-time reformatting:</p>

<pre>        % cat .exrc
        map f !Gperl -MText::Autoformat -e'autoformat'
</pre>
<p>(Note that to facilitate such one-liners, if &quot;autoformat&quot; is called in a void context without any text data, it takes its text from &quot;STDIN&quot; and writes its result to &quot;STDOUT&quot;).</p>
<p>To enable &quot;autoformat&quot; to rearrange the entire input text at once, the &quot;all&quot; argument is used:</p>

<pre>        $tidied_all = autoformat($messy, {left=&gt;20, right=&gt;60, all=&gt;1});
</pre>
<p>&quot;autoformat&quot; can also be directed to selectively reformat paragraphs, using the &quot;ignore&quot; argument:</p>

<pre>        $tidied_some = autoformat($messy, {ignore=&gt;qr/^[ \t]/});
</pre>
<p>The value for &quot;ignore&quot; may be a &quot;qr&quot;'d regex, a subroutine reference, or the special string 'indented'.</p>
<p>If a regex is specified, any paragraph whose original text matches that regex will not be reformatted (i.e. it will be printed verbatim).</p>
<p>If a subroutine is specified, that subroutine will be called once for each paragraph (with $_ set to the paragraph's text). The subroutine is expected to return a true or false value. If it returns true, the paragraph will not be reformatted.</p>
<p>If the value of the &quot;ignore&quot; option is the string 'indented', &quot;autoformat&quot; will ignore any paragraph in which <i>every</i> line begins with a whitespace.</p>
<p>You may also specify multiple &quot;ignore&quot; options by including them in an array-ref:</p>

<pre>        $tidied_mesg = autoformat($messy, {ignore=&gt;[qr/1/,'indented']});
</pre>
<p>One other special case of ignorance is ignoring mail headers and signature. This option is specified using the &quot;mail&quot; argument:</p>

<pre>        $tidied_mesg = autoformat($messy_mesg, {mail=&gt;1});
</pre>
<p>Note that the &quot;ignore&quot; or &quot;mail&quot; options automatically imply &quot;all&quot;.</p> <h3>Bulleting and (re-)numbering</h3>
<p>Often plaintext will include lists that are either:</p>

<pre>        * bulleted,
        * simply numbered (i.e. 1., 2., 3., etc.), or
        * hierarchically numbered (1, 1.1, 1.2, 1.3, 2, 2.1. and so forth).
</pre>
<p>In such lists, each bulleted item is implicitly a separate paragraph, and is formatted individually, with the appropriate indentation:</p>

<pre>        * bulleted,
        * simply numbered (i.e. 1., 2., 3.,
          etc.), or
        * hierarchically numbered (1, 1.1,
          1.2, 1.3, 2, 2.1. and so forth).
</pre>
<p>More importantly, if the points are numbered, the numbering is checked and reordered. For example, a list whose points have been rearranged:</p>

<pre>        1. Analyze problem
        3. Design algorithm
        1. Code solution
        5. Test
        4. Ship
</pre>
<p>would be renumbered automatically by &quot;autoformat&quot;:</p>

<pre>        1. Analyze problem
        2. Design algorithm
        3. Code solution
        4. Test
        5. Ship
</pre>
<p>The same reordering would be performed if the &quot;numbering&quot; was by letters (&quot;a.&quot; &quot;b.&quot; &quot;c.&quot; etc.) or Roman numerals (&quot;i.&quot; &quot;ii.&quot; &quot;iii.)&quot; or by some combination of these (&quot;1a.&quot; &quot;1b.&quot; &quot;2a.&quot; &quot;2b.&quot; etc.) Handling disordered lists of letters and Roman numerals presents an interesting challenge. A list such as:</p>

<pre>        A. Put cat in box.
        D. Close lid.
        E. Activate Geiger counter.
</pre>
<p>should be reordered as &quot;A.&quot; &quot;B.&quot; &quot;C.,&quot; whereas:</p>

<pre>        I. Put cat in box.
        D. Close lid.
        XLI. Activate Geiger counter.
</pre>
<p>should be reordered &quot;I.&quot; &quot;II.&quot; &quot;III.&quot;</p>
<p>The &quot;autoformat&quot; subroutine solves this problem by always interpreting alphabetic bullets as being letters, unless the full list consists only of valid Roman numerals, at least one of which is two or more characters long.</p>
<p>Note that renumbering starts at the first number actually given, rather than restarting at the first possible number. To renumber from 1 (or A.) you must change the first numbered bullet to that.</p>
<p>If automatic renumbering isn't wanted, just specify the 'renumber' option with a false value.</p>
<p>Note that normal numbers above 1000 at the start of a line are no longer considered to be paragraph numbering. Numbered paragraphs running that high are exceptionally rare, and much rarer than paragraphs that look like these:</p>

<pre>        Although it has long been popular (especially in the year
        2001) to point out that we now live in the Future, many
        of the promised miracles of Future Life have failed to
        eventuate. This is a new phenomenon (it didn't happen in
        1001) because the idea that the future might be different
        is a new phenomenon.
</pre>
<p>which the former numbering rules caused to be formatted like this:</p>

<pre>        Although it has long been popular (especially in the year
        2001) to point out that we now live in the Future, many of the
              promised miracles of Future Life have failed to eventuate.
              This is a new phenomenon (it didn't happen in
        2002) because the idea that the future might be different is a
              new phenomenon.
</pre>
<p>but which are now formatted:</p>

<pre>        Although it has long been popular (especially in the year 2001)
        to point out that we now live in the Future, many of the
        promised miracles of Future Life have failed to eventuate. This
        is a new phenomenon (it didn't happen in 1001) because the idea
        that the future might be different is a new phenomenon.
</pre>
<p>If you want numbers less than 1000 (or other characters strings currently treated as bullets) to be ignored in this way, you can turn of list formatting entirely by setting the 'lists' option to a false value.</p>
<p>You can also select which kinds of lists are recognized, by using a string as the value of lists:</p>

<pre>    # Don't recognize Roman numerals or alphabetics as list markers...
    autoformat { lists =&gt; 'number, bullet' }, $text;
    # Don't recognize bullets or numbers as list markers...
    autoformat { lists =&gt; 'roman, alpha' }, $text;
    # Recognize everything except Roman numerals as list markers...
    autoformat { lists =&gt; 'number, bullet, alpha' }, $text;
</pre>
<p>The string should contain one or more of the following words: &quot;number&quot;, &quot;bullet&quot;, &quot;alpha&quot;, &quot;roman&quot;. &quot;autoformat()&quot; will ignore any list type that doesn't appear in the 'lists' string.</p> <h3>Quoting</h3>
<p>Another case in which contiguous lines may be interpreted as belonging to different paragraphs, is where they are quoted with distinct quoters. For example:</p>

<pre>        : &gt; CN&gt; So anyway, how can I stop reloads on a web page? Email
        : &gt; CN&gt; replies only, thanks - I don't read this newsgroup.
        : &gt; Begone, sirrah! You are a pathetic, Bill-loving,
        : &gt; microcephalic script-infant.
        : Sheesh, what's with this group - ask a question, get toasted!
        : And how *dare* you accuse me of Ianuphilia!
</pre>
<p>&quot;autoformat&quot; recognizes the various quoting conventions used in this example and treats it as three paragraphs to be independently reformatted.</p>
<p>You may also override the default set of recognized quoters by specifying a 'quoter' argument when calling &quot;autoformat()&quot;. For example, to format lines such as:</p>

<pre>        // This is a comment
        // in the standard C(++)
        // comment-to-EOL
        // format
</pre>
<p>specify:</p>

<pre>    autoformat($text, { quoter =E&lt;gt&gt; qr{//} })
</pre>
<p>Instead of completely replacing the existing set of quoters, you can <i>extend</i> them by specifying a pattern that includes the metasequence &quot;&lt;QUOTER&gt;&quot;, which is then replaced by the module's standard pattern for quoters. So, for example, to add &quot;//&quot; to the set of existing quoters:</p>

<pre>    autoformat($text, { quoter =E&lt;gt&gt; qr{//|&lt;QUOTER&gt;} })
</pre>
<p>Block quotations present a different challenge. A typical formatter would render the following quotation:</p>

<pre>        &quot;We are all of us in the gutter, but some of us are looking at
         the stars&quot;
                                -- Oscar Wilde
</pre>
<p>like so:</p>

<pre>        &quot;We are all of us in the gutter, but some of us are looking at
        the stars&quot; -- Oscar Wilde
</pre>
<p>&quot;autoformat&quot; recognizes the quotation structure by matching the following regular expression against the text component of each paragraph:</p>

<pre>        / \A(\s*) # leading whitespace for quotation ([&quot;']|``) # opening
        quotemark (.*) # quotation (''|\2) # closing quotemark \s*?\n #
        trailing whitespace after quotation (\1[ ]+) # leading
        whitespace for attribution
                                #   (must be indented more than
                                #   quotation)
          (--|-) # attribution introducer ([^\n]*?\n) # first
          attribution line ((\5[^\n]*?$)*) # other attribution lines
                                #   (indented no less than first line)
          \s*\Z # optional whitespace to end of paragraph /xsm
</pre>
<p>When reformatted (see below), the indentation and the attribution structure will be preserved:</p>

<pre>        &quot;We are all of us in the gutter, but some of us are looking
         at the stars&quot;
                                -- Oscar Wilde
</pre> <h3>Widow control</h3>
<p>Note that in the last example, &quot;autoformat&quot; broke the line at column 68, four characters earlier than it should have. It did so because, if the full margin width had been used, the formatting would have left the last two words by themselves on an oddly short last line:</p>

<pre>        &quot;We are all of us in the gutter, but some of us are looking at
        the stars&quot;
</pre>
<p>This phenomenon is known as &quot;widowing&quot; and is heavily frowned upon in typesetting circles. It looks ugly in plaintext too, so &quot;autoformat&quot; avoids it by stealing extra words from earlier lines in a paragraph, so as to leave enough for a reasonable last line. The heuristic used is that final lines must be at least 10 characters long (though this number may be adjusted by passing a &quot;widow =&gt; <i>minlength</i>&quot; argument to &quot;autoformat&quot;).</p>
<p>If the last line is too short, the paragraph's right margin is reduced by one column, and the paragraph is reformatted. This process iterates until either the last line exceeds nine characters or the margins have been narrowed by 10% of their original separation. In the latter case, the reformatter gives up and uses its original formatting.</p> <h3>Justification</h3>
<p>The &quot;autoformat&quot; subroutine also takes a named argument: &quot;{justify =&gt; <i>type</i>}&quot;, which specifies how each paragraph is to be justified. The options are: 'left' (the default), &quot;'right',&quot; 'centre' (or 'center'), and 'full'. These act on the complete paragraph text (but <i>not</i> on any quoters before that text). For example, with 'right' justification:</p>

<pre>        R3&gt;     Now is the Winter of our discontent made
        R3&gt; glorious Summer by this son of York. And all
        R3&gt; the clouds that lour'd upon our house In the
        R3&gt;              deep bosom of the ocean buried.
</pre>
<p>Full justification is interesting in a fixed-width medium like plaintext because it usually results in uneven spacing between words. Typically, formatters provide this by distributing the extra spaces into the first available gaps of each line:</p>

<pre>        R3&gt; Now  is  the  Winter  of our discontent made
        R3&gt; glorious Summer by this son of York. And all
        R3&gt; the  clouds  that  lour'd  upon our house In
        R3&gt; the deep bosom of the ocean buried.
</pre>
<p>This produces a rather jarring visual effect, so &quot;autoformat&quot; reverses the strategy and inserts extra spaces at the end of lines:</p>

<pre>        R3&gt; Now is the  Winter of  our  discontent  made
        R3&gt; glorious Summer by this son of York. And all
        R3&gt; the clouds that lour'd  upon  our  house  In
        R3&gt; the deep bosom of the ocean buried.
</pre>
<p>Most readers find this less disconcerting.</p> <h3>Implicit centring</h3>
<p>Even if explicit centring is not specified, &quot;autoformat&quot; will attempt to automatically detect centred paragraphs and preserve their justification. It does this by examining each line of the paragraph and asking: &quot;if this line were part of a centred paragraph, where would the centre line have been?&quot;</p>
<p>The answer can be determined by adding the length of leading whitespace before the first word, plus half the length of the full set of words on the line. That is, for a single line:</p>

<pre>        $line =~ /^(\s*)(.*?)(\s*)$/ $centre =
        length($1)+0.5*length($2);
</pre>
<p>By making the same estimate for every line, and then comparing the estimates, it is possible to deduce whether all the lines are centred with respect to the same axis of symmetry (with an allowance of ±1 to cater for the inevitable rounding when the centre positions of even-length rows were originally computed). If a common axis of symmetry is detected, &quot;autoformat&quot; assumes that the lines are supposed to be centred, and switches to centre-justification mode for that paragraph.</p>
<p>Note that this behaviour can to switched off entirely by setting the &quot;autocentre&quot; argument false.</p> <h3>Case transformations</h3>
<p>The &quot;autoformat&quot; subroutine can also optionally perform case conversions on the text it processes. The &quot;{case =&gt; <i>type</i>}&quot; argument allows the user to specify six different conversions:</p>
<dl> 
<dt>'upper'</dt> 
<dd>This mode unconditionally converts every letter in the reformatted text to upper-case;</dd> 
<dt>'lower'</dt> 
<dd>This mode unconditionally converts every letter in the reformatted text to lower-case;</dd> 
<dt>'sentence'</dt> 
<dd>This mode attempts to generate correctly-cased sentences from the input text. That is, the first letter after a sentence-terminating punctuator is converted to upper-case. Then, each subsequent word in the sentence is converted to lower-case, unless that word is originally mixed-case or contains punctuation. For example, under &quot;{case =&gt; 'sentence'}&quot;:  <pre>        'POVERTY, MISERY, ETC. are the lot of the PhD candidate. alas!'
    </pre> <p>becomes:</p>  <pre>        'Poverty, misery, etc. are the lot of the PhD candidate. Alas!'
    </pre> <p>Note that &quot;autoformat&quot; is clever enough to recognize that the period after abbreviations such as &quot;etc.&quot; is not a sentence terminator.</p> <p>If the argument is specified as 'sentence ' (with one or more trailing whitespace characters) those characters are used to replace the single space that appears at the end of the sentence. For example, &quot;autoformat($text, {case=&gt;'sentence '}&quot;) would produce:</p>  <pre>        'Poverty, misery, etc. are the lot of the PhD candidate. Alas!'
    </pre> </dd> 
<dt>'title'</dt> 
<dd>This mode behaves like 'sentence' except that the first letter of <i>every</i> word is capitalized:  <pre>        'What I Did On My Summer Vacation In Monterey'
    </pre> </dd> 
<dt>'highlight'</dt> 
<dd>This mode behaves like 'title' except that trivial words are not capitalized:  <pre>        'What I Did on my Summer Vacation in Monterey'
    </pre> </dd> 
<dt>&quot;sub{...}&quot;</dt> 
<dd>If the argument for 'case' is a subroutine reference, that subroutine is applied to each word and the result replaces the word in the text. <p>For example, to convert a string to hostage-case:</p>  <pre>    my $ransom_note = sub {
        return join &quot;&quot;,                    # ^  Reconcatenate
               map {/[aeiou]/i ? lc : uc}  # |  uPPeR aND LoWeR each
               split //,                   # |  Break into chars
               shift;                      # |  Take argument
    };
    $text = autoformat($text, {case =&gt; $ransom_note });
    # &quot;FoR eXaMPLe, To CoNVeRT a STRiNG To HoSTaGe-CaSe:&quot;
    </pre> <p>Or to highlight particular words:</p>  <pre>    my @SPECIAL = qw( perl camel wall );
    sub highlight_specials {
        my ($word) = @_;
        return $word ~~ @SPECIAL ? uc($word) : $word;
    }
    $text = autoformat($text, {case =&gt; \&amp;highlight_specials});
    # &quot;It is easier for a CAMEL to pass through a WALL of PERL...&quot;
    </pre> </dd>
</dl> <h3>Selective reformatting</h3>
<p>You can select which paragraphs &quot;autoformat&quot; actually reformats (or, rather, those it <i>doesn't</i> reformat) using the &quot;ignore&quot; flag.</p>
<p>For example:</p>

<pre>        # Reformat all paras except those containing &quot;verbatim&quot;...
        print autoformat { all =&gt; 1, ignore =&gt; qr/verbatim/i }, $text;
        # Reformat all paras except those less that 3 lines long...
        print autoformat { all =&gt; 1, ignore =&gt; sub { tr/\n/\n/ &lt; 3
        } }, $text;
        # Reformat all paras except those that are indented...
        print autoformat { all =&gt; 1, ignore =&gt; qr/^\s/m }, $text;
        # Reformat all paras except those that are indented (easier)...
        print autoformat { all =&gt; 1, ignore =&gt; 'indented' }, $text;
</pre> <h3>Handling tabs</h3>
<p>Text::Autoformat replaces any tabs in the text it's formatting with the appropriate number of spaces (using Text::Tabs to do its dirty work). It normally assumes that each tab is equivalent to 8 space characters, but you can change that default using the 'tabspace' option:</p>

<pre>        print autoformat { tabspace =&gt; 4 }, $text;
</pre> <h2>SEE ALSO</h2>
<p>Text::Reform - provides functions for manual text wrapping and reformatting.</p>
<p>Text::Aligner - provides a single function for justifying strings according to various styles.</p>
<p>Text::Format - a class that provides methods for formatting text in various ways.</p>
<p>Data::Formatter::Text - format various Perl data structures as text, in different ways according to the type of data.</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/Text-Autoformat&gt;</p> <h2>AUTHOR</h2>
<p>Damian Conway (damian@conway.org)</p> <h2>BUGS</h2>
<p>There are undoubtedly serious bugs lurking somewhere in code this funky :-) Bug reports and other feedback are most welcome.</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 1997-2007, Damian Conway &quot;&lt;DCONWAY@CPAN.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
