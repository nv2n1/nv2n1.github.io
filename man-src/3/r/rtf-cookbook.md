---
title: "RTF::Cookbook(3)"
name: "rtf-cookbook"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtf-cookbook/"
description: "The_RTF_Cookbook – RTF overview and quick reference"
---

<p>The_RTF_Cookbook -- RTF overview and quick reference</p> <h2>SYNOPSIS</h2>
<pre><code>  # Time-stamp: "2003-09-23 21:27:56 ADT"
  # This document is in Perl POD format, but you can read it
  # with just an ASCII text viewer, if you want.</code></pre><h2>DESCRIPTION</h2>
<p>RTF is a nearly ubiquitous text formatting language devised by Microsoft. Microsoft's <i>Rich Text Format Specification</i> is widely available, but it's usable mainly just as a reference for the language's entire command set.</p>
<p>This short document, however, is meant as a quick reference and overview. It is meant for people interested in writing programs that generate a minimal subset of RTF.</p>
<p><b></b><b><i>NOTE</i></b><b></b> : I've mostly superceded this document with my book <i>RTF Pocket Guide</i>, which is much longer and more comprehensive -- see &lt;http://www.oreilly.com/catalog/rtfpg/&gt;</p> <h2>INTRODUCTION</h2>
<p>RTF code consists of plaintext, commands, escapes, and groups:</p>
<p>Plaintext contains seven bit (US ASCII) characters except for \, {, and }. Returns and linefeeds can be present but are ignored, and are harmless (as long as they are not in the middle of an RTF command). Space (ASCII 0x20) characters <i>are</i> significant -- five spaces means five spaces. (The only exception is a space that ends an RTF command; such a space is ignored.) Example of plaintext: &quot;I like pie&quot;.</p>
<p>An RTF command consists of a backslash, then some characters a-z, and then an optional positive or negative integer argument. The command is then terminated either by a space, return, or linefeed (all of which are ignored), or by some character (like brace or backslash, etc.) that couldn't possibly be a continuation of this command. A simple rule of thumb for emitting RTF is that every command should be immediately followed either by a space, return, or linefeed, (as in &quot;\foo bar&quot;), or by another command (as in &quot;\foo\bar&quot;). Examples of RTF commands: &quot;\page&quot; (command &quot;page&quot; with no parameter), &quot;\f3&quot; (command &quot;f&quot; with parameter 3), &quot;\li-320&quot; (command &quot;li&quot; with parameter -320).</p>
<p>An RTF escape consists of a backslash followed by something other than a letter. There are few of these in the language, and the basic ones to know now are the two-byte long escape sequences: \{, \}, \\ (to convey a literal openbrace, closebrace, or backslash), and the only four-byte-long escape sequence, \'xx, where xx is two hexadecimal digits. This is used for expressing any byte value in a document. For example, \x'BB expresses character value BB (decimal 187), which for Latin-1/ANSI is close-angle-quote (which looks like a little &quot;&gt;&gt;&quot;).</p>
<p>An RTF group consists of an openbrace &quot;{&quot;, any amount of RTF code (possibly including other groups), and then a closebrace &quot;}&quot;. Roughly speaking, you can treat an RTF group as the conceptual equivalent of an SGML element. Effectively, a group limits the scope of commands in that group. So if you're in a group and you turn on italics, then that can apply only as far as the end of the group -- regardless of whether you do this at the start of the group, as in {\i I like pie}, or the middle, as in {I like \i pie}. Note that you must emit just as many openbraces as closebraces -- otherwise your document is syntactally invalid, and RTF readers will not tolerate that.</p>
<p>This is an example of a paragraph using plaintext, escapes, commands, and groups:</p>

<pre>  {\pard\fs32\b NOTES\par}
  {\pard\fs26 Recently I skimmed {\i Structure and Interpretation of
   Computer Programs}, by Sussman and Abelson, and I think there should
   have been more pictures.
  \line I like pictures.  Is that so na\'efve?
  \par}
</pre>
<p>(\'ef makes an i-dieresis, in the Latin-1/ANSI character set.)</p>
<p>Note that &quot;foo[newline]bar&quot; isn't the same as &quot;foo bar&quot;, it's the same as &quot;foobar&quot;, because the newline is <i>ignored</i>. So if you mean &quot;foo bar&quot;, and want to work in a newline, you should consider &quot;foo[newline] bar&quot;, or &quot;foo [newline]bar&quot;, or even things like &quot;fo[newline]o bar&quot;.</p>
<p>Note that newlines aren't needed in your output file at all, and there's no reason to get your RTF code to be wrapped at 72 columns or anywhere else; but it's very useful to be able to open a RTF file in a plaintext editor and see something other than a giant sea of unbroken text. So at the very least, I emit a newline before every paragraph.</p>
<p>(Note that if you <i>are</i> ambitiously trying to wrap your RTF code by inserting newlines, consider that just about the only really <i>harmful</i> places to insert a newline are in the middle of a command or an escape -- because &quot;\pa[newline]ge&quot; doesn't mean the same as &quot;\page&quot;, it means the same as &quot;\pa ge&quot; (i.e., a \pa command, and then two text characters &quot;ge&quot;); and &quot;\'f[newline]8&quot; is not good RTF. So I suggest making wrapping algorithms insert a newline only after a space character -- a guaranteed safe spot.)</p> <h2>Twips</h2>
<p>Measurements in RTF are generally in twips. A twip is a twentieth of a point, i.e., a 1440th of an inch. That leads to some large numbers sometimes (like \li2160, to set the left indent to an inch and a half), but this table should be useful for conversions:</p>

<pre> inches    twips     points   centimeters
 ------  -------     ------   -----------
           20 tw     1 pt
           40 tw     2 pt
          ~57 tw                .1cm
           60 tw     3 pt
           80 tw     4 pt
 1/16&quot;     90 tw     4.5 pts
          100 tw     5 pts
         ~113 tw                .2cm
 1/9&quot;     160 tw     8 pts
         ~170 tw                .3cm
 1/8&quot;     180 tw     9 pts
 1/7&quot;    ~206 tw     ~10.3 pts
         ~227 tw                .4cm
 1/6&quot;     240 tw     12 pts
 3/16&quot;    270 tw     13.5 pts
         ~283 tw                .5cm
 1/5&quot;     288 tw     14.4 pts
         ~340 tw                .6cm
 1/4&quot;     360 tw     18 pts
         ~397 tw                .7cm
         ~454 tw                .8cm
 1/3&quot;     480 tw     24 pts
         ~510 tw                .9cm
         ~567 tw                 1cm
 1/2&quot;     720 tw     36 pts
         ~850 tw               1.5cm
 3/4     1080 tw     54 pts
        ~1134 tw                 2cm
  1&quot;     1440 tw     72 pts
        ~1701 tw                 3cm
  1.5&quot;   2160 tw    108 pts
        ~2268 tw                 4cm
        ~2835 tw                 5cm
  2&quot;     2880 tw    144 pts
        ~3402 tw                 6cm
  2.5&quot;   3600 tw    180 pts
  3&quot;     4320 tw    216 pts
        ~5669 tw                10cm 
  4&quot;     5760 tw    288 pts
  5&quot;     7200 tw    360 pts
</pre>
<p>(Conversions between centimeters and anything else are approximate, so figures with a preceding &quot;~&quot; have been rounded.)</p> <h2>RTF Document Structure</h2>
<p>An RTF document consists of:</p>
<ul> <li>a prolog, which starts with a &quot;{&quot;, and then has essential information for the document</li> <li>then some optional document-formatting commands</li> <li>then any amount of commands, groups, plaintext, and escapes</li> <li>then a closing &quot;}&quot; (which closes the group opened by the start of the prolog).</li>
</ul> <h3>RTF Prolog</h3>
<p>A minimal RTF prolog looks like this:</p>

<pre>  {\rtf1\ansi\deff0{\fonttbl{\f0 Times New Roman;}}
</pre>
<p>This declares this file as being in RTF version 1 (the only version there is at time of writing), that the charset in use in ANSI (Latin-1), the default font is the 0th entry in the font table (to follow). And then this declares a font table consisting only of one entry, number 0, for Times New Roman.</p>
<p>A font table with three fonts might look like:</p>

<pre>  {\rtf1\ansi\deff0{\fonttbl
  {\f0 Georgia;}
  {\f1 Braille Kiama;}
  {\f2 Courier New;}
  }
</pre>
<p>Note that each font-name has to be followed by a semicolon. Recall that the newlines here ignored, and so are useful here only for readability. But unlike most computer languages, you can't indent this (or any other part of an RTF document) with space characters or tabs -- those would <i>not</i> be ignored!</p>
<p>A generally optional but sometimes necessary part of the prolog is a color table. This is a color table:</p>

<pre>  {\colortbl;\red255\green0\blue0;\red0\green0\blue255;}
</pre>
<p>That declares three colors: a 0th entry, with null (default) color (expressed by the zero-length string between &quot;\colortbl&quot; and &quot;;&quot;), then a 1st entry, which is 100% red, and then a 2nd entry, which is 100% blue. (Note that each entry, whether null or \redN\greenN\blueN, must be followed by a semicolon.) A color table is necessary only if you need to change text foreground or background colors -- in that case, you need to refer to entries in the color table. For more information, see the RTF spec. If you aren't changing text color in the document, you needn't bother with a color table. (Some graphics options might involve the color table, but graphics is not discussed in this document.)</p> <h3>RTF Document Formatting Commands</h3>
<p>Then following the prolog, there are document-formatting codes -- i.e., codes that apply to the document as a whole. This section is often left empty, but a commonly useful string is:</p>

<pre>  \deflang1033\widowctrl
</pre>
<p>That declares that the default language in the document is US English (for purposes of spellchecking and possibly hyphenation), and also turns on widow-and-orphan control.</p>
<p>A useful bit of code that's worth emitting right after the document-formatting commands, is this:</p>

<pre>  {\header\pard\qr\plain\f0\chpgn\par}
</pre>
<p>That turns on page numbering. Strictly speaking, it is not a document-formatting command, but a section-formatting command. However, as &quot;section&quot; is not a concept addressed in this document, you can just think of that code as just something to be emitted before you start your document content, and after any real document-formatting commands.</p> <h3>RTF Document Content</h3>
<p>Document content is basically text (plaintext, commands, and escapes) in paragraphs (in the broad sense of &quot;paragraph&quot;, including things like headers). Although it's not necessary to put braces (&quot;{...}&quot;) around each paragraph, it is often useful to do so, to keep character formatting codes from bleeding into the next paragraph. Taking that approach, a basic paragraph looks like this:</p>

<pre>  {\pard
  ...stuff...
  \par}
</pre>
<p>Here, \pard signals that this paragraph shouldn't inherit paragraph-formatting attributes from the previous paragraph. (You're free to try experimenting with leaving out the \pard in order to inherit attributes, but I advise against it, as I find it leads to abstruse RTF and hard-to-find bugs.) And \par signals the end of this paragraph.</p>
<p>Paragraph-formatting attributes include justification (like \qj for full justification), \liN, \riN, and \fiN for (respectively) paragraph indenting on the left, paragraph indenting on the right, and left indenting for just the first line.</p>
<p>For example:</p>

<pre>  {\pard
  \li1440\ri1440\fi480\qj
  A resource can be anything that has identity.  Familiar
   examples include an electronic document, an image, a service
   (e.g., &quot;today's weather report for Los Angeles&quot;), and a
   collection of other resources.  Not all resources are network
   &quot;retrievable&quot;; e.g., human beings, corporations, and bound
   books in a library can also be considered resources.
  \par}
</pre>
<p>This sets left and right margins of 1 inch, and an additional first-line indenting of a third of an inch (480 twips), and full justification. Formatted, it'll look like this:</p>

<pre>          A resource can be anything that has identity.   Familiar
      examples include an electronic document, an image, a service
      (e.g.,  &quot;today's  weather report for  Los Angeles&quot;),  and  a
      collection of other resources. Not all resources are network
      &quot;retrievable&quot;;  e.g.,  human beings, corporations, and bound
</pre>
<p>You can have a negative figure for first-line indenting, to give the effect of a &quot;hanging paragraph&quot;:</p>

<pre>  {\pard
  \li500\fi-300\ri200\ql
  {\b\f2\fs30 resource:} [jargon] {\i n.}  anything that has identity.
   Familiar examples include an electronic document, an image, a
   service (e.g., &quot;today's  weather report for Los Angeles&quot;), and a
   collection of other resources.
  \par
  }
</pre>
<p>This says that the paragraph's left margin is 500 twips; the first line indent is -300 twips -- meaning 300 twips <i>back</i> from the paragraph's left end (i.e., 200 twips from the page's left margin!); the right indent is 200 twips; and the paragraph is to be left-justified (i.e., with a ragged right edge).</p>
<p>Formatted, it'll look like this:</p>

<pre>    resource: [jargon] n.  anything that has anything that has
        identity.  Familiar examples include an electronic
        document, an image, a service (e.g., &quot;today's weather
        report for Los Angeles&quot;), and a collection of other
        resources.
</pre>
<p>If you want a newline in the middle of a paragraph (like a &quot;&lt;br&gt;&quot; in HTML), use the \line command:</p>

<pre>  {\par\pard\sb300\sa300
    my $x = &quot;&lt;&lt;&lt;&gt;&lt;&lt;&lt;&gt;&gt;&lt;&gt;&gt;&lt;&lt;&gt;&gt;&lt;&gt;&gt;&gt;&quot;;\line
    print &quot;[$x] initially\'5cn&quot;;\line
    print &quot;[$x]\'5cn&quot;\line
      while $x =~ s/&lt;&gt;//;\line
    print &quot;[$x] finally\'5cn&quot;;\line
  \par}
</pre>
<p>That paragraph expresses a block of Perl code, with 300 twips of vertical space before it all, and 300 twips of vertical space after it all.</p>
<p>Even headings are typically expressed as paragraphs:</p>

<pre>  {\pard
  \qc
  \b\f3\fs40 Section 1: The Larch
  \par}
</pre>
<p>This uses the \qc code, for paragraph-centering, which is useful generally only in headings. The character-formatting codes used here are: \b for bold, \f3 to change to whatever is entry 3 in the font table, and \fs40 to change the current point size to 20-point. The integer parameter for the \fsN command is in half-points, so that's why 40 means 20-point type. \fsN is is one of the few commands in RTF (and the only one that I mention here) that expresses size/distance in units other than twips.</p>
<p>Character formatting codes are given further below, and they are relatively straightforward.</p> <h3>RTF Conclusion</h3>
<p>To conclude your document, you should emit a &quot;}&quot;, and then close the file. That closebrace closes the group that the first character of the file opened. Presumably that's all the groups you have to close.</p> <h2>FORMATTING CODES</h2>
<p>The following are references for: 1) Character Formatting, 2) Paragraph and Block-Level Formatting, 3) Document Formatting, and 4) Characters, Escapes, and Character Commands</p> <h3>Character Formatting</h3>
<pre>  \plain -- turn off all formatting
  \ul -- underline
  \b  -- bold
  \i  -- italic
  \sub   -- subscript
  \super -- superscript
  \fN -- change to font #N (where that's the number of a font declared
           in the fonttable in the prolog)
  \fsN -- set current font size to N half-points
         e.g., \fs30 = 15 point
  \scaps -- smallcaps
  \strike -- strikethru
  \v -- hidden text (For comments?)
  \langN -- language N
              US English: 1033    MX Spanish: 2058     French: 1036
              Turkish: 1055       No language: 1024
  \noproof -- disable spellchecking here  (not known to older RTF readers)
  
  {\super\chftn}{\footnote\pard\plain\chftn. Foo!}
    -- set an autonumbered footnote of &quot;Foo!&quot; hanging off of the current
       point in the text
  
  {\field{\*\fldinst{HYPERLINK &quot;http://www.suck.com/&quot;}}{\fldrslt{\ul
  stuff
  }}}
    -- make &quot;stuff&quot; a link to http://www.suck.com/
  
  \cfN -- select foreground color #N (from color table)
  \cbN -- select background color #N (from color table)
</pre> <h3>Paragraph and Block-Level Formatting</h3>
<pre>  \page -- pagebreak
  \line -- newline (not a real paragraph break)
  \tab  -- tab (better than using a literal tab character)
  \par  -- End this paragraph, and start a new one, inheriting paragraph
           properties from the previous one.
           (Note that \par means END-paragraph, but if you treat it as it
            if means start-paragraph, you won't break too many things.)
  \par\pard -- End previous paragraph, and start a new one that doesn't
               inherit paragraph properties from the previous one.
           (The \par ends the previous paragraph, the \pard resets
            the new paragraph's formatting attributes.)
  
  \ql -- left (i.e., no) justification
  \qr -- right-justify (i.e., align right)
  \qj -- full-justify (i.e., smooth margins on both sides)
  \qc -- center
  
  \liN -- left-indent this whole paragraph by N twips (default: 0)
  \riN -- right-indent this whole paragraph by N twips (default: 0)
  \fiN -- first-line left-indent this paragraph by N twips (default: 0)
    (Note that this indenting is relative to the margin set by \liN!)
    (Note also that the above can have negative values.
     E.g., \fi-120 backdents (to the left!) the first line by
     120 twips from the paragraph's left margin.)
  
  \sbN -- N twips of extra (vertical) space before this paragraph (default: 0)
  \saN -- N twips of extra (vertical) space after this paragraph (default: 0)
  
  \pagebb -- pagebreak before this paragraph
  \keep -- don't split up this paragraph (i.e., across pages)
  \keepn -- don't split up this paragraph from the next one
  \widctlpar -- widow-and-orphans control for this paragraph
               (antonym: \nowidctlpar)
  
  {\header\pard\qr\plain\f0\chpgn\par}
    -- turn on page numbering.  Lasts until next \sect\sectd.
  
  \colsN -- N newspaper-columns per page.  Lasts until next \sect\sectd.
  \linebetcol -- show lines between columns.
  
  \sect\sectd -- new section.  (Resets header and columnation.)
</pre> <h3>Document Formatting</h3>
<p>If you emit these, do it right after the prolog:</p>

<pre>  \ftnbj\ftnrestart -- initialize footnote numbering
  \deflangN -- set the document's default language to N.
                   (See \languageN, above)
  \widowctrl -- turn on widows-and-orphans control for the document
  \hyphcaps  -- allow hyphenation of capitalized words (\hyphcaps0 turns off)
  \hyphauto  -- automatic hyphenation (\hyphauto0 turns off)
  \pgnstartN -- for page numbering, set first page to N
  \marglN -- set left page-margin to N twips (default: 1800)
  \margrN -- set right page-margin to N twips (default: 1800)
  \margtN -- set top page-margin to N twips (default: 1440)
  \margbN -- set top page-margin to N twips (default: 1440)
  \landscape -- document is in landscape format
     (i.e., it's sideways on the page)
</pre> <h3>Characters, Escapes, and Character Commands</h3>
<pre>  [return] -- ignored (unless preceded by an escaping backslash)
  [linefeed] -- ignored (unless preceded by an escaping backslash)
  [space] -- a space (yes, space and tabs ARE significant whitespace)
  [tab] -- a tab to the next tab stop.  Use the command \tab instead, or
            consider expanding tabs to spaces.
            (Setting tab stops is not covered in this document.)
  \'XX  -- character with hex code XX (e.g., \'BB is character 187)
  \\ -- a backslash   (same as \'5c)
  \{ -- an open-brace (same as \'7b)
  \} -- a close-brace (same as \'7d)
  \~ -- non-breaking space
  \- -- optional hyphen (!)
  \_ -- non-breaking hyphen
</pre>
<p>Remember that all of the following, unlike the above, are commands; and so you can't say, for example, &quot;\bulleta&quot; to get a bullet and then an &quot;a&quot;. Instead, you'd need to have: &quot;\bullet a&quot;. Or &quot;\bullet&quot;, a newline, and &quot;a&quot;.</p>

<pre>  \bullet -- bullet character (same as Latin-1 character 149)
  \endash -- n-width dash
  \emdash -- m-width dash
  \enspace -- n-width non-breaking space
  \emspace -- m-width non-breaking space
  \lquote -- single openquote (6)
  \rquote -- single closequote (9)
  \ldblquote -- double openquote (66)
  \rdblquote -- double closequote (66)
</pre> <h2>SAMPLE COMPLETE RTF DOCUMENT</h2>
<pre>  {\rtf1\ansi\deff0
  {\fonttbl
  {\f0 Times New Roman;}
  }
  \deflang1033\widowctrl
  {\header\pard\qr\plain\f0{\noproof\i La dame} p.\chpgn\par}
  \lang1036\fs36
  {\pard\qc\f1\fs60\b\i La dame\par}
  {\pard\sb300\li900
  Toc toc Il a ferm\'e9 la porte\line
  Les lys du jardin sont fl\'e9tris\line
  Quel est donc ce mort qu'on emporte
  \par}
  {\pard\sb300\li900
  Tu viens de toquer \'e0 sa porte\line
     Et trotte trotte\line
     Trotte la petite souris
  \par}
  {\pard\sb900\li900\scaps\fs44
  \endash  Guillaume Apollinaire, {\i Alcools}\par}
  \page\lang1033\fs32
  {\pard\b\ul\fs40 Vocabulary\par}
  {\pard\li300\fi-150{\noproof\b toc }{\i(n.m.)} \endash  tap; knock\par}
  {\pard\li300\fi-150{\noproof\b lys }{\i(n.m.)} \endash  lily\par}
  {\pard\li300\fi-150{\noproof\b fl\'e9trir }
  {\i(v.itr.)} \endash  to wilt; for a flower or beauty to fade;
   for a plant to wither\par}
  {\pard\li300\fi-150{\noproof\b mort }
  {\i(adj., here used as a masc. noun)} \endash  dead\par}
  {\pard\li300\fi-150{\noproof\b emporter }
  {\i(v.tr.)} \endash  to take a person or thing [somewhere];
   to take\~[out/away/etc.] or carry\~[away] a thing\par}
  {\pard\li300\fi-150{\noproof\b toquer }
  {\i(v.itr.)} \endash  to tap; to knock\par}
  {\pard\li300\fi-150{\noproof\b trotter }
  {\i(v.itr.)} \endash  to trot; to scurry\par}
  {\pard\li300\fi-150{\noproof\b souris }{\i(n.f.)} \endash  mouse\par}
  {\pard\sb200\b\ul\fs40 Free Translation\par}
  {\pard
  Click click He closed the door / Garden lilies faded / Which body is today
   // You just tapped on the door / And tip toe / Taps the little mouse
  \line  \_Translation Sean M. Burke, 2001
  \par}
  }
</pre> <h2>NOTES</h2>
<p>* This document does not discuss the RTF commands specific to the MSWin .HLP compiler.</p>
<p>* There may be slight differences in how the same RTF is interpreted by different word processors. For example, wordpad understands only a subset of RTF. Also, the last version of WordPerfect that I dealt with (8.0) would occasionally apply margin-changing codes to more paragraphs than the RTF actually said to. The most &quot;reliable&quot; rendering of RTF is generally what you get from MSWord, since RTF is after all (as far as I can tell), a direct recapitulation of the MSWord's internal representation of documents.</p>
<p>* In this document, I don't cover embedding graphics in RTF, because it's a big old mess.</p>
<p>* A hint: if you're writing a program that generates RTF, and it runs happily, but the generated document crashes your word processor, then make sure you've got as many {'s as }'s. If you represent literal openbrace and closebrace as \'7b and \'7d, then all &quot;{&quot;s in your RTF code will be group-openers, all &quot;}&quot;s in RTF code will be group-closers, and there should be equal numbers of them. (They should also nest properly, but most errors are detectable thru unequal numbers of braces.)</p>
<p>This bit of Perl code can be used to check a given file for matching {'s and }'s:</p>

<pre>  # Assuming all that literal {'s are encoded as \'7b
  #  that all literal }'s are encoded as \'7d
  $/ = '}';
  use strict;
  my $stack = '';
  my $open_count = my $close_count = 0;
  while(&lt;&gt;) {
    tr/{}//cd;
    $open_count  += tr/{//;
    $close_count += tr/}//;
    while( s/{}//g ) {1};
    $stack .= $_;
  }
  while( $stack =~ s/{}//g ) {1}
  print &quot;$open_count x {\n$close_count x }\n&quot;,
    length($stack) ? &quot;Unbalanced.\n&quot; : &quot;Balanced.\n&quot;;
</pre>
<p>Altho note that this fails to trap the case where you close the document's top-level group and then open another (which you shouldn't do).</p>
<p>* I don't cover making tables here, because they're rather hard to do; because they're not really isomorphic with HTML tables or TeX tables (just to name two models of tables that people know, and that are rather more sane than RTF); and also because messing up the code for tables (as you are prone to do while experimenting with a writer-program) sometimes crashes MSWord! However, if you need to make tables, you can mull over this code while referring to the murky explanation of tables in the RTF Spec:</p>

<pre>  {\pard Hmmm \par}
  {\pard
  \trowd\trgaph300\trleft400\cellx1500\cellx3000\cellx4500
  \pard\intbl Wun. Doo wah ditty ditty dum ditty do \cell
  \pard\intbl Too. Doo wah ditty ditty dum ditty do \cell
  \pard\intbl Chree. Doo wah ditty ditty dum ditty do \cell
  \row
  \trowd\trgaph300\trleft400\cellx1500\cellx3000\cellx4500
  \pard\intbl Foh. Doo wah ditty ditty dum ditty do \cell
  \pard\intbl Fahv. Doo wah ditty ditty dum ditty do \cell
  \pard\intbl Saxe. Doo wah ditty ditty dum ditty do \cell
  \row
  \trowd\trgaph300\trleft400\cellx1500\cellx3500
  \pard\intbl Saven. Doo wah ditty ditty dum ditty do \cell
  \pard\intbl Ight. Doo wah ditty ditty dum ditty do \cell
  \row
  }
  {\pard I LIKE PIE}
</pre> <h2>COPYRIGHT AND DISCLAIMER</h2>
<p>Copyright 2001,2,3 Sean M. Burke.</p>
<p>This document is not in the public domain, but you can redistribute this document and/or modify it under the same terms as Perl itself, as explained in the Perl Artistic License.</p>
<p>This document is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of accuracy, merchantability, or fitness for a particular purpose.</p>
<p>The author of this document is not affiliated with the Microsoft corporation.</p>
<p>Product and company names mentioned in this document may be the trademarks or service marks of their respective owners. Trademarks and service marks are not identified, although this must not be construed as the author's expression of validity or invalidity of each trademark or service mark.</p> <h2>AUTHOR</h2>
<p>Sean M. Burke, sburke@cpan.org</p>
