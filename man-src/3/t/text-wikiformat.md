---
title: "Text::WikiFormat(3)"
name: "text-wikiformat"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-wikiformat/"
description: "Text::WikiFormat – module for translating Wiki formatted text into other formats"
---

<p>Text::WikiFormat – module for translating Wiki formatted text into other formats</p> <h2>SYNOPSIS</h2>
<pre><code>        use Text::WikiFormat;
        my $html = Text::WikiFormat::format($raw);</code></pre><h2>DESCRIPTION</h2>
<p>The original Wiki web site had a very simple interface to edit and to add pages. Its formatting rules are simple and easy to use. They are also easy to translate into other, more complicated markup languages with this module. It creates HTML by default, but can produce valid POD, DocBook, XML, or any other format imaginable.</p>
<p>The most important function is format(). It is not exported by default.</p> <h3><b>format()</b></h3>
<p>format() takes one required argument, the text to convert, and returns the converted text. It allows two optional arguments. The first is a reference to a hash of tags. Anything passed in here will override the default tag behavior. The second argument is a hash reference of options. They are currently:</p>
<ul> <li>prefix <p>The prefix of any links. In HTML mode, this is the path to the Wiki. The actual linked item itself will be appended to the prefix. This is useful to create full URIs:</p>  <pre>        { prefix =&gt; 'http://example.com/wiki.pl?page=' }
    </pre> </li> <li>extended <p>A boolean flag, false by default, to use extended linking semantics. This comes from the Everything Engine (http://everydevel.com/), which marks links with square brackets. An optional title may occur after the link target, preceded by an open pipe. These are valid extended links:</p>  <pre>        [a valid link]
        [link|title]
    </pre> <p>Where the linking semantics of the destination format allow it, the result will display the title instead of the URI. In HTML terms, the title is the content of an &quot;A&quot; element (not the content of its &quot;HREF&quot; attribute).</p> <p>You can use delimiters other than single square brackets for marking extended links by passing a value for &quot;extended_link_delimiters&quot; in the %tags hash when calling &quot;format&quot;.</p> </li> <li>implicit_links <p>A boolean flag, true by default, to create links from StudlyCapsStringsNote that if you disable this flag, you should probably enable the &quot;extended&quot; one also, or there will be no way of creating links in your documents. To disable it, use the pair:</p>  <pre>        { implicit_links =&gt; 0 }
    </pre> </li> <li>absolute_links <p>A boolean flag, false by default, which treats any links that are absolute URIs (such as http://www.cpan.org/) specially. Any prefix will not apply and the URIs aren't quoted. Use this in conjunction with the &quot;extended&quot; option to detect the link.</p> <p>A link is any text that starts with a known schema followed by a colon and one or more non-whitespace characters. This is a distinct subset of what URI recognizes as a URI, but is a good first-order approximation. If you need to recognize more complex URIs, use the standard wiki formatting explained earlier.</p> <p>The recognized schemas are those defined in the &quot;schema&quot; value in the %tags hash. The defaults are &quot;http&quot;, &quot;https&quot;, &quot;ftp&quot;, &quot;mailto&quot;, and &quot;gopher&quot;.</p> </li> <li>nofollow_extended <p>When used with the &quot;extended&quot; flag, any extended links will be turned into HTML tags with the &quot;rel=&quot;nofollow&quot;&quot; attribute. By default, this option is off.</p> </li>
</ul> <h3>Wiki Format</h3>
<p>Wiki formatting is very simple. An item wrapped in three single quotes is <b>strong</b>. An item wrapped in two single quotes is <i>emphasized</i>. Any word with multiple CapitalLetters (e. g., StudlyCaps) will become a link. Four or more hyphen characters at the start of a line create a horizontal line. Newlines turn into the appropriate tags. Headers are matching equals signs around the header text -- the more signs, the lesser the header.</p>
<p>Lists are indented text, by one tab or four spaces by default. You may disable indentation. In unordered lists, where each item has its own bullet point, each item needs a leading asterisk and space. Ordered lists consist of items marked with combination of one or more alphanumeric characters followed by a period and an optional space. Any indented text without either marking is code, handled literally. You can nest lists.</p>
<p>The following is valid Wiki formatting, with an extended link as marked.</p>

<pre>        = my interesting text =
        ANormalLink
        [let the Sun shine|AnExtendedLink]
        == my interesting lists ==
            * unordered one
            * unordered two
            1. ordered one
            2. ordered two
                        a. nested one
                        b. nested two
            code one
            code two
        The first line of a normal paragraph.
        The second line of a normal paragraph.  Whee.
</pre> <h2>EXPORT</h2>
<p>If you'd like to make your life more convenient, you can optionally import a subroutine that already has default tags and options set up. This is especially handy if you use a prefix:</p>

<pre>        use Text::WikiFormat prefix =&gt; 'http://www.example.com/';
        wikiformat( 'some text' );
</pre>
<p>Tags are interpreted as, well, tags, except for five special keys:</p>
<ul> <li>&quot;prefix&quot;, interpreted as a link prefix</li> <li>&quot;extended&quot;, interpreted as the extended link flag</li> <li>&quot;implicit_links&quot;, interpreted as the flag to control implicit links</li> <li>&quot;absolute_links&quot;, interpreted as the flag to control absolute links</li> <li>&quot;as&quot;, interpreted as an alias for the imported function</li>
</ul>
<p>Use the &quot;as&quot; flag to control the name by which your code calls the imported functionFor example,</p>

<pre>        use Text::WikiFormat as =&gt; 'formatTextInWikiStyle';
        formatTextInWikiStyle( 'some text' );
</pre>
<p>You might choose a better name, though.</p>
<p>The calling semantics are effectively the same as those of the <b>format()</b> function. Any additional tags or options to the imported function will override the defaults. This code:</p>

<pre>        use Text::WikiFormat as =&gt; 'wf', extended =&gt; 0;
        wf( 'some text', {}, { extended =&gt; 1 });
</pre>
<p>enables extended links, though the default is to disable them.</p>
<p>Tony Bowden &lt;tony@kasei.com&gt; suggested this feature, but all implementation blame rests solely with me. Kate L Pugh (&lt;kake@earth.li&gt;) pointed out that it didn't work, with tests. It works now.</p> <h2>GORY DETAILS</h2> <h3>Tags</h3>
<p>There are two types of Wiki markup: line items and blocks. Blocks include lists, which are made up of lines and can also contain other lists.</p>
<p><i>Line items</i></p>
<p>There are two classes of line items: simple tags, and tags that contain data. The simple tags are &quot;newline&quot; and &quot;line&quot;. The module inserts a newline tag whenever it encounters a newline character (&quot;\n&quot;). It inserts a line tag whenever four or more dash characters (&quot;----&quot;) occur at the start of a line. No whitespace is allowed. These default to the &lt;br&gt; and &lt;hr&gt; HTML tags, respectively. To override either, simply pass tags such as:</p>

<pre>        my $html = format($text, { newline =&gt; &quot;\n&quot; });
</pre>
<p>The three line items are more complex, and require subroutine references. This category includes the &quot;strong&quot; and &quot;emphasized&quot; tags as well as &quot;link&quot;s. The first argument passed to the subref will be the data found in between the marks. The second argument is the $opts hash reference. The default action for a strong tag is equivalent to:</p>

<pre>        my $html = format($text, { strong =&gt; sub { &quot;&lt;b&gt;$_[0]&lt;/b&gt;&quot; } });
</pre>
<p>As of version 0.70, you can change the regular expressions used to find strong and emphasized tags:</p>

<pre>        %tags = (
                strong_tag     =&gt; qr/\*(.+?)\*/,
                emphasized_tag =&gt; qr|(?&lt;!&lt;)/(.+?)/|,
        );
        $wikitext = 'this is *strong*, /emphasized/, and */emphasized strong/*';
        $htmltext = Text::WikiFormat::format( $wikitext, \%tags, {} );
</pre>
<p>Be aware that using forward slashes to mark anything leads to the hairy regular expression -- use something else. <b>This interface is experimental</b> and may change if I find something better. It's nice to be able to override those tags, though.</p>
<p>Finally, there are &quot;extended_link_delimiters&quot;, which allow you to use delimiters other than single square brackets for marking extended links. Pass the tags as:</p>

<pre>        my $html = format( $text, { extended_link_delimiters =&gt; [ '[[', ']]' ] });
</pre>
<p>This allows you to use double square brackets as UseMod supports:</p>

<pre>        [[an extended link]]
        [[a titled extended link|title]]
</pre>
<p><i>Blocks</i></p>
<p>There are five default block types: &quot;paragraph&quot;, &quot;header&quot;, &quot;code&quot;, &quot;unordered&quot;, and &quot;ordered&quot;. The parser usually finds these by indentation, either one or more tabs or four or more whitespace characters. (This does not include newlines, however.) Any line that does not fall in any of these three categories is a &quot;paragraph&quot;.</p>
<p>Code, unordered, and ordered blocks do not <i>require</i> indentation, but the parser uses it to control nesting in lists. Be careful. To mark a block as requiring indentation, use the &quot;indented&quot; tag, which contains a reference to a hash:</p>

<pre>        my $html = format($text, { 
                indented    =&gt; { map { $_ =&gt; 1 } qw( ordered unordered code )}
        });
</pre>
<p>Block entries in the tag hashes must contain array references. The first two items are the tags used at the start and end of the block. The last items contain the tags used at the start and end of each line. Where there needs to be more processing of individual lines, use a subref as the third item. This is how the module numbers ordered lines in HTML lists:</p>

<pre>        my $html = format($text, { ordered =&gt; [ '&lt;ol&gt;', &quot;&lt;/ol&gt;\n&quot;,
                sub { qq|&lt;li value=&quot;$_[2]&quot;&gt;$_[0]&lt;/li&gt;\n| } ] });
</pre>
<p>The first argument to these subrefs is the post-processed text of the line itself. (Processing removes the indentation and tokens used to mark this as a list and checks the rest of the line for other line formattings.) The second argument is the indentation level. The subsequent arguments are captured variables in the regular expression used to find this list type. The regexp for ordered lists is:</p>

<pre>        qr/^([\dA-Za-z]+)\.\s*/;
</pre>
<p>The module processes indentation first, if applicable, and stores the indentation level (the length of the indentation removed). The line must contain one or more alphanumeric character followed by a single period and optional whitespace to be an ordered list item. The module saves the contents of this last group, the value of the list item, and passes it to the subref as the third argument.</p>
<p>Lists automatically start and end as necessary.</p>
<p>Because of the indentation issue, there is a specific blocks processing in a specific order. The &quot;blockorder&quot; tag governs this order. It contains a reference to an array of the names of the appropriate blocks to process. If you add a block type, be sure to add an entry for it in &quot;blockorder&quot;:</p>

<pre>        my $html = format($text, {
                escaped       =&gt; [ '', '', '', '' ],
                blocks        =&gt; {
                        invisible =&gt; qr!^--(.*?)--$!,
                },
                blockorder    =&gt;
                        [qw( header line ordered unordered code paragraph invisible )],
        });
</pre>
<p><i>Finding blocks</i></p>
<p>Text::WikiFormat uses regular expressions to find blocks. These are in the %tags hash under the &quot;blocks&quot; key. To change the regular expression to find code block items, use:</p>

<pre>        my $html     =  format($wikitext, {
                blocks   =&gt; { 
                        code =&gt; qr/^:\s+/,
                },
                indented =&gt; {
                        code =&gt; 1,
                },
        );
</pre>
<p>This will require indentation and a colon to mark code lines. A potential shortcut is to use the &quot;indent&quot; tag to match or to change the indentation marker.</p>
<p><b>Note</b>: if you want to mark a block type as non-indented, you <b>cannot</b> use an empty regex such as &quot;qr//&quot;. Use a mostly-empty, always-true regex such as &quot;qr/^/&quot; instead.</p>
<p><i>Finding Blocks in the Correct Order</i></p>
<p>As intrepid bug reporter Tom Hukins pointed out in CPAN RT bug #671, the order in which Text::WikiFormat searches for blocks varies by platform and version of Perl. Because some block-finding regular expressions are more specific than others, what you intend to be one type of block may turn into a different list type.</p>
<p>If you're adding new block types, be aware of this. The &quot;blockorder&quot; entry in %tags exists to force Text::WikiFormat to apply its regexes from most specific to least specific. It contains an array reference. By default, it looks for ordered lists first, unordered lists second, and code references at the end.</p> <h2>AUTHOR</h2>
<p>chromatic, &quot;chromatic@wgz.org&quot;, with much input from the Jellybean team (including Jonathan Paulett). Kate L Pugh has also provided several patches, many failing tests, and is usually the driving force behind new features and releases. If you think this module is worth buying me a beer, she deserves at least half of it.</p>
<p>Alex Vandiver added a nice patch and tests for extended links.</p>
<p>Tony Bowden, Tom Hukins, and Andy H. all suggested useful features that are now implemented.</p>
<p>Sam Vilain, Chris Winters, Paul Schmidt, and Art Henry have all found and reported silly bugs.</p>
<p>Blame me for the implementation.</p> <h2>BUGS</h2>
<p>The link checker in format_line() may fail to detect existing links that do not follow HTML, XML, or SGML style. They may die with some SGML styles too. <i>Sic transit gloria mundi</i>.</p> <h2>TODO</h2>
<ul> <li>Find a nicer way to mark list as having unformatted lines</li> <li>Optimize format_line() to work on a list of lines</li> <li>Handle nested &quot;strong&quot; and &quot;emphasized&quot; markings better</li>
</ul> <h2>OTHER MODULES</h2>
<p>Brian &quot;Ingy&quot; Ingerson's CGI::Kwiki has a fairly nice parser.</p>
<p>John McNamara's Pod::Simple::Wiki looks like a good project.</p>
<p>Matt Sergeant keeps threatening to write a nice SAX-throwing Wiki formatter.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002 - 2006, chromatic. All rights reserved. This module is distributed under the same terms as Perl itself.</p>
