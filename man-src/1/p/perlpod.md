---

title: "perlpod(1)"
name: "perlpod"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlpod/"
description: "perlpod – the Plain Old Documentation format"
---

<p>perlpod – the Plain Old Documentation format</p> <h2>DESCRIPTION</h2>
<p>Pod is a simple-to-use markup language used for writing documentation for Perl, Perl programs, and Perl modules.</p>
<p>Translators are available for converting Pod to various formats like plain text, HTML, man pages, and more.</p>
<p>Pod markup consists of three basic kinds of paragraphs: ordinary, verbatim, and command.</p> <h3>Ordinary Paragraph</h3>
<p>Most paragraphs in your documentation will be ordinary blocks of text, like this one. You can simply type in your text without any markup whatsoever, and with just a blank line before and after. When it gets formatted, it will undergo minimal formatting, like being rewrapped, probably put into a proportionally spaced font, and maybe even justified.</p>
<p>You can use formatting codes in ordinary paragraphs, for <b>bold</b>, <i>italic</i>, &quot;code-style&quot;, hyperlinks, and more. Such codes are explained in the &quot;Formatting Codes&quot; section, below.</p> <h3>Verbatim Paragraph</h3>
<p>Verbatim paragraphs are usually used for presenting a codeblock or other text which does not require any special parsing or formatting, and which shouldn't be wrapped.</p>
<p>A verbatim paragraph is distinguished by having its first character be a space or a tab. (And commonly, all its lines begin with spaces and/or tabs.) It should be reproduced exactly, with tabs assumed to be on 8-column boundaries. There are no special formatting codes, so you can't italicize or anything like that. A \ means \, and nothing else.</p> <h3>Command Paragraph</h3>
<p>A command paragraph is used for special treatment of whole chunks of text, usually as headings or parts of lists.</p>
<p>All command paragraphs (which are typically only one line long) start with &quot;=&quot;, followed by an identifier, followed by arbitrary text that the command can use however it pleases. Currently recognized commands are</p>

<pre>    =pod
    =head1 Heading Text
    =head2 Heading Text
    =head3 Heading Text
    =head4 Heading Text
    =head5 Heading Text
    =head6 Heading Text
    =over indentlevel
    =item stuff
    =back
    =begin format
    =end format
    =for format text...
    =encoding type
    =cut
</pre>
<p>To explain them each in detail:</p>
<dl> 
<dt>&quot;=head1 <i>Heading Text</i>&quot;</dt> 
 
<dt>&quot;=head2 <i>Heading Text</i>&quot;</dt> 
 
<dt>&quot;=head3 <i>Heading Text</i>&quot;</dt> 
 
<dt>&quot;=head4 <i>Heading Text</i>&quot;</dt> 
 
<dt>&quot;=head5 <i>Heading Text</i>&quot;</dt> 
 
<dt>&quot;=head6 <i>Heading Text</i>&quot;</dt> 
<dd>Head1 through head6 produce headings, head1 being the highest level. The text in the rest of this paragraph is the content of the heading. For example:  <pre>  =head2 Object Attributes
    </pre> <p>The text &quot;Object Attributes&quot; comprises the heading there. The text in these heading commands can use formatting codes, as seen here:</p>  <pre>  =head2 Possible Values for C&lt;$/&gt;
    </pre> <p>Such commands are explained in the &quot;Formatting Codes&quot; section, below.</p> <p>Note that &quot;head5&quot; and &quot;head6&quot; were introduced in 2020 and in Pod::Simple 3.41, released in October 2020, so they might not be supported on the Pod parser you use.</p> </dd> 
<dt>&quot;=over <i>indentlevel</i>&quot;</dt> 
 
<dt>&quot;=item <i>stuff...</i>&quot;</dt> 
 
<dt>&quot;=back&quot;</dt> 
<dd>Item, over, and back require a little more explanation: &quot;=over&quot; starts a region specifically for the generation of a list using &quot;=item&quot; commands, or for indenting (groups of) normal paragraphs. At the end of your list, use &quot;=back&quot; to end it. The <i>indentlevel</i> option to &quot;=over&quot; indicates how far over to indent, generally in ems (where one em is the width of an &quot;M&quot; in the document's base font) or roughly comparable units; if there is no <i>indentlevel</i> option, it defaults to four. (And some formatters may just ignore whatever <i>indentlevel</i> you provide.) In the <i>stuff</i> in &quot;=item <i>stuff...</i>&quot;, you may use formatting codes, as seen here:  <pre>  =item Using C&lt;$|&gt; to Control Buffering
    </pre> <p>Such commands are explained in the &quot;Formatting Codes&quot; section, below.</p> <p>Note also that there are some basic rules to using &quot;=over&quot; ... &quot;=back&quot; regions:</p> </dd>
</dl> <ul> <li>Don't use &quot;=item&quot;s outside of an &quot;=over&quot; ... &quot;=back&quot; region.</li> <li>The first thing after the &quot;=over&quot; command should be an &quot;=item&quot;, unless there aren't going to be any items at all in this &quot;=over&quot; ... &quot;=back&quot; region.</li> <li>Don't put &quot;=head<i>n</i>&quot; commands inside an &quot;=over&quot; ... &quot;=back&quot; region.</li> <li>And perhaps most importantly, keep the items consistent: either use &quot;=item *&quot; for all of them, to produce bullets; or use &quot;=item 1.&quot;, &quot;=item 2.&quot;, etc., to produce numbered lists; or use &quot;=item foo&quot;, &quot;=item bar&quot;, etc.--namely, things that look nothing like bullets or numbers. (If you have a list that contains both: 1) things that don't look like bullets nor numbers, plus 2) things that do, you should preface the bullet- or number-like items with &quot;Z&lt;&gt;&quot;. See Z&lt;&gt; below for an example.) <p>If you start with bullets or numbers, stick with them, as formatters use the first &quot;=item&quot; type to decide how to format the list.</p> </li>
</ul> 
<dl> 
<dt>&quot;=cut&quot;</dt> 
<dd>To end a Pod block, use a blank line, then a line beginning with &quot;=cut&quot;, and a blank line after it. This lets Perl (and the Pod formatter) know that this is where Perl code is resuming. (The blank line before the &quot;=cut&quot; is not technically necessary, but many older Pod processors require it.)</dd> 
<dt>&quot;=pod&quot;</dt> 
<dd>The &quot;=pod&quot; command by itself doesn't do much of anything, but it signals to Perl (and Pod formatters) that a Pod block starts here. A Pod block starts with <i>any</i> command paragraph, so a &quot;=pod&quot; command is usually used just when you want to start a Pod block with an ordinary paragraph or a verbatim paragraph. For example:  <pre>  =item stuff()
  This function does stuff.
  =cut
  sub stuff {
    ...
  }
  =pod
  Remember to check its return value, as in:
    stuff() || die &quot;Couldn't do stuff!&quot;;
  =cut
    </pre> </dd> 
<dt>&quot;=begin <i>formatname</i>&quot;</dt> 
 
<dt>&quot;=end <i>formatname</i>&quot;</dt> 
 
<dt>&quot;=for <i>formatname</i> <i>text...</i>&quot;</dt> 
<dd>For, begin, and end will let you have regions of text/code/data that are not generally interpreted as normal Pod text, but are passed directly to particular formatters, or are otherwise special. A formatter that can use that format will use the region, otherwise it will be completely ignored. <p>A command &quot;=begin <i>formatname</i>&quot;, some paragraphs, and a command &quot;=end <i>formatname</i>&quot;, mean that the text/data in between is meant for formatters that understand the special format called <i>formatname</i>. For example,</p>  <pre>  =begin html
  &lt;hr&gt; &lt;img src=&quot;thang.png&quot;&gt;
  &lt;p&gt; This is a raw HTML paragraph &lt;/p&gt;
  =end html
    </pre> <p>The command &quot;=for <i>formatname</i> <i>text...</i>&quot; specifies that the remainder of just this paragraph (starting right after <i>formatname</i>) is in that special format.</p>  <pre>  =for html &lt;hr&gt; &lt;img src=&quot;thang.png&quot;&gt;
  &lt;p&gt; This is a raw HTML paragraph &lt;/p&gt;
    </pre> <p>This means the same thing as the above &quot;=begin html&quot; ... &quot;=end html&quot; region.</p> <p>That is, with &quot;=for&quot;, you can have only one paragraph's worth of text (i.e., the text in &quot;=foo targetname text...&quot;), but with &quot;=begin targetname&quot; ... &quot;=end targetname&quot;, you can have any amount of stuff in between. (Note that there still must be a blank line after the &quot;=begin&quot; command and a blank line before the &quot;=end&quot; command.)</p> <p>Here are some examples of how to use these:</p>  <pre>  =begin html
  &lt;br&gt;Figure 1.&lt;br&gt;&lt;IMG SRC=&quot;figure1.png&quot;&gt;&lt;br&gt;
  =end html
  =begin text
    ---------------
    |  foo        |
    |        bar  |
    ---------------
  ^^^^ Figure 1. ^^^^
  =end text
    </pre> <p>Some format names that formatters currently are known to accept include &quot;roff&quot;, &quot;man&quot;, &quot;latex&quot;, &quot;tex&quot;, &quot;text&quot;, and &quot;html&quot;. (Some formatters will treat some of these as synonyms.)</p> <p>A format name of &quot;comment&quot; is common for just making notes (presumably to yourself) that won't appear in any formatted version of the Pod document:</p>  <pre>  =for comment
  Make sure that all the available options are documented!
    </pre> <p>Some <i>formatnames</i> will require a leading colon (as in &quot;=for :formatname&quot;, or &quot;=begin :formatname&quot; ... &quot;=end :formatname&quot;), to signal that the text is not raw data, but instead <i>is</i> Pod text (i.e., possibly containing formatting codes) that's just not for normal formatting (e.g., may not be a normal-use paragraph, but might be for formatting as a footnote).</p> </dd> 
<dt>&quot;=encoding <i>encodingname</i>&quot;</dt> 
<dd>This command is used for declaring the encoding of a document. Most users won't need this; but if your encoding isn't US-ASCII, then put a &quot;=encoding <i>encodingname</i>&quot; command very early in the document so that pod formatters will know how to decode the document. For <i>encodingname</i>, use a name recognized by the Encode::Supported module. Some pod formatters may try to guess between a Latin-1 or CP-1252 versus UTF-8 encoding, but they may guess wrong. It's best to be explicit if you use anything besides strict ASCII. Examples:  <pre>  =encoding latin1
  =encoding utf8
  =encoding koi8-r
  =encoding ShiftJIS
  =encoding big5
    </pre> <p>&quot;=encoding&quot; affects the whole document, and must occur only once.</p> </dd>
</dl>
<p>And don't forget, all commands but &quot;=encoding&quot; last up until the end of its <i>paragraph</i>, not its line. So in the examples below, you can see that every command needs the blank line after it, to end its paragraph. (And some older Pod translators may require the &quot;=encoding&quot; line to have a following blank line as well, even though it should be legal to omit.)</p>
<p>Some examples of lists include:</p>

<pre>  =over
  =item *
  First item
  =item *
  Second item
  =back
  =over
  =item Foo()
  Description of Foo function
  =item Bar()
  Description of Bar function
  =back
</pre> <h3>Formatting Codes</h3>
<p>In ordinary paragraphs and in some command paragraphs, various formatting codes (a.k.a. &quot;interior sequences&quot;) can be used:</p>
<dl> 
<dt>&quot;I&lt;text&gt;&quot; -- italic text</dt> 
<dd>Used for emphasis (&quot;&quot;be I&lt;careful!&gt;&quot;&quot;) and parameters (&quot;&quot;redo I&lt;LABEL&gt;&quot;&quot;)</dd> 
<dt>&quot;B&lt;text&gt;&quot; -- bold text</dt> 
<dd>Used for switches (&quot;&quot;perl's B&lt;-n&gt; switch&quot;&quot;), programs (&quot;&quot;some systems provide a B&lt;chfn&gt; for that&quot;&quot;), emphasis (&quot;&quot;be B&lt;careful!&gt;&quot;&quot;), and so on (&quot;&quot;and that feature is known as B&lt;autovivification&gt;&quot;&quot;).</dd> 
<dt>&quot;U&lt;text&gt;&quot; -- underline text</dt> 
<dd>This is a new addition in 2024 and may not be available in all processors or output formats. Note further that some output formats cannot produce both italic and underline formatting and therefore even if both are recognised, they may not be visually distinct from each other.</dd> 
<dt>&quot;C&lt;code&gt;&quot; -- code text</dt> 
<dd>Renders code in a typewriter font, or gives some other indication that this represents program text (&quot;&quot;C&lt;gmtime($^T)&gt;&quot;&quot;) or some other form of computerese (&quot;&quot;C&lt;drwxr-xr-x&gt;&quot;&quot;).</dd> 
<dt>&quot;L&lt;name&gt;&quot; -- a hyperlink</dt> 
<dd>There are various syntaxes, listed below. In the syntaxes given, &quot;text&quot;, &quot;name&quot;, and &quot;section&quot; cannot contain the characters '/' and '|'; and any '&lt;' or '&gt;' should be matched.</dd>
</dl> <ul> <li>&quot;L&lt;name&gt;&quot; <p>Link to a Perl manual page (e.g., &quot;L&lt;Net::Ping&gt;&quot;). Note that &quot;name&quot; should not contain spaces. This syntax is also occasionally used for references to Unix man pages, as in &quot;L&lt;<a href="/docs/linux/man/5-crontab/">crontab</a>(5)&gt;&quot;.</p> </li> <li>&quot;L&lt;name/&quot;sec&quot;&gt;&quot; or &quot;L&lt;name/sec&gt;&quot; <p>Link to a section in other manual page. E.g., &quot;L&lt;perlsyn/&quot;For Loops&quot;&gt;&quot;</p> </li> <li>&quot;L&lt;/&quot;sec&quot;&gt;&quot; or &quot;L&lt;/sec&gt;&quot; <p>Link to a section in this manual page. E.g., &quot;L&lt;/&quot;Object Methods&quot;&gt;&quot;</p> </li>
</ul> <p>A section is started by the named heading or item. For example, &quot;L&lt;perlvar/$.&gt;&quot; or &quot;L&lt;perlvar/&quot;$.&quot;&gt;&quot; both link to the section started by &quot;&quot;=item $.&quot;&quot; in perlvar. And &quot;L&lt;perlsyn/For Loops&gt;&quot; or &quot;L&lt;perlsyn/&quot;For Loops&quot;&gt;&quot; both link to the section started by &quot;&quot;=head2 For Loops&quot;&quot; in perlsyn.</p>
<p>To control what text is used for display, you use &quot;&quot;L&lt;text|...&gt;&quot;&quot;, as in:</p>
<ul> <li>&quot;L&lt;text|name&gt;&quot; <p>Link this text to that manual page. E.g., &quot;L&lt;Perl Error Messages|perldiag&gt;&quot;</p> </li> <li>&quot;L&lt;text|name/&quot;sec&quot;&gt;&quot; or &quot;L&lt;text|name/sec&gt;&quot; <p>Link this text to that section in that manual page. E.g., &quot;L&lt;postfix &quot;if&quot;|perlsyn/&quot;Statement Modifiers&quot;&gt;&quot;</p> </li> <li>&quot;L&lt;text|/&quot;sec&quot;&gt;&quot; or &quot;L&lt;text|/sec&gt;&quot; or &quot;L&lt;text|&quot;sec&quot;&gt;&quot; <p>Link this text to that section in this manual page. E.g., &quot;L&lt;the various attributes|/&quot;Member Data&quot;&gt;&quot;</p> </li>
</ul> <p>Or you can link to a web page:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;L&lt;scheme:...&gt;&quot; <p>&quot;L&lt;text|scheme:...&gt;&quot;</p> <p>Links to an absolute URL. For example, &quot;L&lt;http://www.perl.org/&gt;&quot; or &quot;L&lt;The Perl Home Page|http://www.perl.org/&gt;&quot;.</p> </dd>
</dl> 
<dl> 
<dt>&quot;E&lt;escape&gt;&quot; -- a character escape</dt> 
<dd>Very similar to HTML/XML &quot;&amp;<i>foo</i>;&quot; &quot;entity references&quot;:</dd>
</dl> <ul> <li>&quot;E&lt;lt&gt;&quot; -- a literal &lt; (less than)</li> <li>&quot;E&lt;gt&gt;&quot; -- a literal &gt; (greater than)</li> <li>&quot;E&lt;verbar&gt;&quot; -- a literal | (<i>ver</i>tical <i>bar</i>)</li> <li>&quot;E&lt;sol&gt;&quot; -- a literal / (<i>sol</i>idus) <p>The above four are optional except in other formatting codes, notably &quot;L&lt;...&gt;&quot;, and when preceded by a capital letter.</p> </li> <li>&quot;E&lt;htmlname&gt;&quot; <p>Some non-numeric HTML entity name, such as &quot;E&lt;eacute&gt;&quot;, meaning the same thing as &quot;&amp;eacute;&quot; in HTML -- i.e., a lowercase e with an acute (/-shaped) accent.</p> </li> <li>&quot;E&lt;number&gt;&quot; <p>The ASCII/Latin-1/Unicode character with that number. A leading &quot;0x&quot; means that <i>number</i> is hex, as in &quot;E&lt;0x201E&gt;&quot;. A leading &quot;0&quot; means that <i>number</i> is octal, as in &quot;E&lt;075&gt;&quot;. Otherwise <i>number</i> is interpreted as being in decimal, as in &quot;E&lt;181&gt;&quot;.</p> <p>Note that older Pod formatters might not recognize octal or hex numeric escapes, and that many formatters cannot reliably render characters above 255. (Some formatters may even have to use compromised renderings of Latin-1/CP-1252 characters, like rendering &quot;E&lt;eacute&gt;&quot; as just a plain &quot;e&quot;.)</p> </li>
</ul> 
<dl> 
<dt>&quot;F&lt;filename&gt;&quot; -- used for filenames</dt> 
<dd>Typically displayed in italics. Example: &quot;&quot;F&lt;.cshrc&gt;&quot;&quot;</dd> 
<dt>&quot;S&lt;text&gt;&quot; -- text contains non-breaking spaces</dt> 
<dd>This means that the words in <i>text</i> should not be broken across lines. Example: &quot;S&lt;$x ? $y : $z&gt;&quot;.</dd> 
<dt>&quot;X&lt;topic name&gt;&quot; -- an index entry</dt> 
<dd>This is ignored by most formatters, but some may use it for building indexes. It always renders as empty-string. Example: &quot;X&lt;absolutizing relative URLs&gt;&quot;</dd> 
<dt>&quot;Z&lt;&gt;&quot; -- a null (zero-effect) formatting code</dt> 
<dd>This is rarely used. It's one way to get around using an E&lt;...&gt; code sometimes. For example, instead of &quot;&quot;NE&lt;lt&gt;3&quot;&quot; (for &quot;N&lt;3&quot;) you could write &quot;&quot;NZ&lt;&gt;&lt;3&quot;&quot; (the &quot;Z&lt;&gt;&quot; breaks up the &quot;N&quot; and the &quot;&lt;&quot; so they can't be considered the part of a (fictitious) &quot;N&lt;...&gt;&quot; code). <p>Another use is to indicate that <i>stuff</i> in &quot;=item Z&lt;&gt;<i>stuff...</i>&quot; is not to be considered to be a bullet or number. For example, without the &quot;Z&lt;&gt;&quot;, the line</p>  <pre> =item Z&lt;&gt;500 Server error
    </pre> <p>could possibly be parsed as an item in a numbered list when it isn't meant to be.</p> <p>Still another use is to maintain visual space between &quot;=item&quot; lines. If you specify</p>  <pre> =item foo
 =item bar
    </pre> <p>it will typically get rendered as</p>  <pre> foo
 bar
    </pre> <p>That may be what you want, but if what you really want is</p>  <pre> foo
 bar
    </pre> <p>you can use &quot;Z&lt;&gt;&quot; to accomplish that</p>  <pre> =item foo
 Z&lt;&gt;
 =item bar
    </pre> </dd>
</dl>
<p>Most of the time, you will need only a single set of angle brackets to delimit the beginning and end of formatting codes. However, sometimes you will want to put a real right angle bracket (a greater-than sign, '&gt;') inside of a formatting code. This is particularly common when using a formatting code to provide a different font-type for a snippet of code. As with all things in Perl, there is more than one way to do it. One way is to simply escape the closing bracket using an &quot;E&quot; code:</p>

<pre>    C&lt;$a E&lt;lt&gt;=E&lt;gt&gt; $b&gt;
</pre>
<p>This will produce: &quot;&quot;$a &lt;=&gt; $b&quot;&quot;</p>
<p>A more readable, and perhaps more &quot;plain&quot; way is to use an alternate set of delimiters that doesn't require a single &quot;&gt;&quot; to be escaped. Doubled angle brackets (&quot;&lt;&lt;&quot; and &quot;&gt;&gt;&quot;) may be used <i>if and only if there is</i> <i>whitespace right after the opening delimiter and whitespace right</i> <i>before the closing delimiter!</i> For example, the following will do the trick:</p>

<pre>    C&lt;&lt; $a &lt;=&gt; $b &gt;&gt;
</pre>
<p>In fact, you can use as many repeated angle-brackets as you like so long as you have the same number of them in the opening and closing delimiters, and make sure that whitespace immediately follows the last '&lt;' of the opening delimiter, and immediately precedes the first '&gt;' of the closing delimiter. (The whitespace is ignored.) So the following will also work:</p>

<pre>    C&lt;&lt;&lt; $a &lt;=&gt; $b &gt;&gt;&gt;
    C&lt;&lt;&lt;&lt;  $a &lt;=&gt; $b     &gt;&gt;&gt;&gt;
</pre>
<p>And they all mean exactly the same as this:</p>

<pre>    C&lt;$a E&lt;lt&gt;=E&lt;gt&gt; $b&gt;
</pre>
<p>The multiple-bracket form does not affect the interpretation of the contents of the formatting code, only how it must end. That means that the examples above are also exactly the same as this:</p>

<pre>    C&lt;&lt; $a E&lt;lt&gt;=E&lt;gt&gt; $b &gt;&gt;
</pre>
<p>As a further example, this means that if you wanted to put these bits of code in &quot;C&quot; (code) style:</p>

<pre>    open(X, &quot;&gt;&gt;thing.dat&quot;) || die $!
    $foo-&gt;bar();
</pre>
<p>you could do it like so:</p>

<pre>    C&lt;&lt;&lt; open(X, &quot;&gt;&gt;thing.dat&quot;) || die $! &gt;&gt;&gt;
    C&lt;&lt; $foo-&gt;bar(); &gt;&gt;
</pre>
<p>which is presumably easier to read than the old way:</p>

<pre>    C&lt;open(X, &quot;E&lt;gt&gt;E&lt;gt&gt;thing.dat&quot;) || die $!&gt;
    C&lt;$foo-E&lt;gt&gt;bar();&gt;
</pre>
<p>This is currently supported by pod2text (Pod::Text), pod2man (Pod::Man), and any other pod2xxx or Pod::Xxxx translators that use Pod::Parser 1.093 or later, or Pod::Tree 1.02 or later.</p> <h3>The Intent</h3>
<p>The intent is simplicity of use, not power of expression. Paragraphs look like paragraphs (block format), so that they stand out visually, and so that I could run them through &quot;fmt&quot; easily to reformat them (that's F7 in my version of <b>vi</b>, or Esc Q in my version of <b>emacs</b>). I wanted the translator to always leave the &quot;'&quot; and &quot;`&quot; and &quot;&quot;&quot; quotes alone, in verbatim mode, so I could slurp in a working program, shift it over four spaces, and have it print out, er, verbatim. And presumably in a monospace font.</p>
<p>The Pod format is not necessarily sufficient for writing a book. Pod is just meant to be an idiot-proof common source for nroff, HTML, TeX, and other markup languages, as used for online documentation. Translators exist for <b>pod2text</b>, <b>pod2html</b>, <b>pod2man</b> (that's for <b><a href="/docs/linux/man/1-nroff/">nroff</a></b>(1) and <b><a href="/docs/linux/man/1-troff/">troff</a></b>(1)), <b>pod2latex</b>, and <b>pod2fm</b>. Various others are available in CPAN.</p> <h3>Embedding Pods in Perl Modules</h3>
<p>You can embed Pod documentation in your Perl modules and scripts. Start your documentation with an empty line, a &quot;=head1&quot; command at the beginning, and end it with a &quot;=cut&quot; command and an empty line. The <b>perl</b> executable will ignore the Pod text. You can place a Pod statement where <b>perl</b> expects the beginning of a new statement, but not within a statement, as that would result in an error. See any of the supplied library modules for examples.</p>
<p>If you're going to put your Pod at the end of the file, and you're using an &quot;__END__&quot; or &quot;__DATA__&quot; cut mark, make sure to put an empty line there before the first Pod command.</p>

<pre>  __END__
  =head1 NAME
  Time::Local - efficiently compute time from local and GMT time
</pre>
<p>Without that empty line before the &quot;=head1&quot;, many translators wouldn't have recognized the &quot;=head1&quot; as starting a Pod block.</p> <h3>Hints for Writing Pod</h3>
<ul> <li>  <p>The <b>podchecker</b> command is provided for checking Pod syntax for errors and warnings. For example, it checks for completely blank lines in Pod blocks and for unknown commands and formatting codes. You should still also pass your document through one or more translators and proofread the result, or print out the result and proofread that. Some of the problems found may be bugs in the translators, which you may or may not wish to work around.</p> </li> <li>If you're more familiar with writing in HTML than with writing in Pod, you can try your hand at writing documentation in simple HTML, and converting it to Pod with the experimental Pod::HTML2Pod module, (available in CPAN), and looking at the resulting code. The experimental Pod::PXML module in CPAN might also be useful.</li> <li>Many older Pod translators require the lines before every Pod command and after every Pod command (including &quot;=cut&quot;!) to be a blank line. Having something like this:  <pre> # - - - - - - - - - - - -
 =item $firecracker-&gt;boom()
 This noisily detonates the firecracker object.
 =cut
 sub boom {
 ...
    </pre> <p>...will make such Pod translators completely fail to see the Pod block at all.</p> <p>Instead, have it like this:</p>  <pre> # - - - - - - - - - - - -
 =item $firecracker-&gt;boom()
 This noisily detonates the firecracker object.
 =cut
 sub boom {
 ...
    </pre> </li> <li>Some older Pod translators require paragraphs (including command paragraphs like &quot;=head2 Functions&quot;) to be separated by <i>completely</i> empty lines. If you have an apparently empty line with some spaces on it, this might not count as a separator for those translators, and that could cause odd formatting.</li> <li>Older translators might add wording around an L&lt;&gt; link, so that &quot;L&lt;Foo::Bar&gt;&quot; may become &quot;the Foo::Bar manpage&quot;, for example. So you shouldn't write things like &quot;the L&lt;foo&gt; documentation&quot;, if you want the translated document to read sensibly. Instead, write &quot;the L&lt;Foo::Bar|Foo::Bar&gt; documentation&quot; or &quot;L&lt;the Foo::Bar documentation|Foo::Bar&gt;&quot;, to control how the link comes out.</li> <li>Going past the 70th column in a verbatim block might be ungracefully wrapped by some formatters.</li>
</ul> <h2>SEE ALSO</h2>
<p>perlpodspec, &quot;PODs: Embedded Documentation&quot; in perlsyn, perlnewmod, perldoc, pod2html, pod2man, podchecker.</p> <h2>AUTHOR</h2>
<p>Larry Wall, Sean M. Burke</p>
