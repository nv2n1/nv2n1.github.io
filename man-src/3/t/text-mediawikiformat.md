---
title: "Text::MediawikiFormat(3)"
name: "text-mediawikiformat"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-mediawikiformat/"
description: "Text::MediawikiFormat – Translate Wiki markup into other text formats"
---

<p>Text::MediawikiFormat – Translate Wiki markup into other text formats</p> <h2>VERSION</h2>
<p>Version 1.04</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::MediawikiFormat 'wikiformat';
    my $html = wikiformat ($raw);
    my $text = wikiformat ($raw, {}, {implicit_links =&gt; 1});</code></pre><h2>DESCRIPTION</h2>
<p>&lt;http://wikipedia.org&gt; and its sister projects use the PHP Mediawiki to format their pages. This module attempts to duplicate the Mediawiki formatting rules. Those formatting rules can be simple and easy to use, while providing more advanced options for the power user. They are also easy to translate into other, more complicated markup languages with this module. It creates HTML by default, but could produce valid POD, DocBook, XML, or any other format imaginable.</p>
<p>The most important function is &quot;Text::MediawikiFormat::format()&quot;. It is not exported by default, but will be exported as &quot;wikiformat()&quot; if any options at all are passed to the exporter, unless the name is overridden explicitly. See &quot;EXPORT&quot; for more information.</p>
<p>It should be noted that this module is written as a drop in replacement for Text::WikiMarkup that expands on that modules functionality and provides a default rule set that may be used to format text like the PHP Mediawiki. It is also well to note early that if you just want a Mediawiki clone (you don't need to customize it heavily and you want integration with a back end database), you should look at Wiki::Toolkit::Formatter::Mediawiki.</p> <h2>FUNCTIONS</h2> <h3>format</h3>
<p>&quot;format()&quot; takes one required argument, the text to convert, and returns the converted text. It allows two optional arguments. The first is a reference to a hash of tags used to override the function's default behavior. Anything passed in here will override the default tags. The second argument is a hash reference of options. The options are currently:</p>
<dl> 
<dt>prefix</dt> 
<dd>The prefix of any links to wiki pages. In HTML mode, this is the path to the Wiki. The actual linked item itself will be appended to the prefix. This is useful to create full URIs:  <pre>    {prefix =&gt; 'http://example.com/wiki.pl?page='}
    </pre> </dd> 
<dt>extended</dt> 
<dd>A boolean flag, true by default, to let square brackets mark links. An optional title may occur after the Wiki targets, preceded by an open pipe. URI titles are separated from their title with a space. These are valid extended links:  <pre>    [[A wiki page|and the title to display]]
    [http://ximbiot.com URI title]
    </pre> <p>Where the linking semantics of the destination format allow it, the result will display the title instead of the URI. In HTML terms, the title is the content of an &quot;A&quot; element (not the content of its &quot;HREF&quot; attribute).</p> <p>You can use delimiters other than single square brackets for marking extended links by passing a value for &quot;extended_link_delimiters&quot; in the %tags hash when calling &quot;format&quot;.</p> <p>Note that if you disable this flag, you should probably enable &quot;implicit_links&quot; or there will be no automated way to link to other pages in your wiki.</p> </dd> 
<dt>implicit_links</dt> 
<dd>A boolean flag, false by default, to create links from StudlyCapsStrings.</dd> 
<dt>absolute_links</dt> 
<dd>A boolean flag, true by default, which treats any links that are absolute URIs (such as &quot;http://www.cpan.org/&quot;) specially. Any prefix will not apply. This should maybe be called implicit_absolute_links since the &quot;extended&quot; option enables absolute links inside square brackets by default. <p>A link is any text that starts with a known schema followed by a colon and one or more non-whitespace characters. This is a distinct subset of what URI recognizes as a URI, but is a good first-order approximation. If you need to recognize more complex URIs, use the standard wiki formatting explained earlier.</p> <p>The recognized schemas are those defined in the &quot;schema&quot; value in the %tags hash. &quot;schema&quot; defaults to &quot;http&quot;, &quot;https&quot;, &quot;ftp&quot;, &quot;mailto&quot;, and &quot;gopher&quot;.</p> </dd> 
<dt>process_html</dt> 
<dd>This flag, true by default, causes the formatter to ignore block level wiki markup (code, ordered, unordered, etc...) when they occur on lines which also contain allowed block-level HTML tags (&lt;pre&gt;, &lt;ol&gt;, &lt;ul&gt;, &lt;/pre&gt;, etc...). Phrase level wiki markup (emphasis, strong, &amp; links) is unaffected by this flag.</dd>
</dl> <h3>format_line</h3>
<pre>        $formatted = format_line ($raw, $tags, $opts);
</pre>
<p>This function is never exported. It formats the phrase elements of a single line of text (emphasised, strong, and links).</p>
<p>This is only meant to be called from Text::MediawikiFormat::Block and so requires $tags and $opts to have all elements filled in. If you find a use for it, please let me know and maybe I will have it default the missing elements as &quot;format()&quot; does.</p> <h2>Wiki Format</h2>
<p>Refer to &lt;http://en.wikipedia.org/wiki/Help:Contents/Editing_Wikipedia&gt; for description of the default wiki format, as interpreted by this module. Any discrepencies will be considered bugs in this module, with a few exceptions.</p> <h3>Unimplemented Wiki Markup</h3>
<dl> 
<dt>Templates, Magic Words, and Wanted Links</dt> 
<dd>Templates, magic words, and the colorization of wanted links all require a back end data store that can be consulted on the existance and content of named pages. &quot;Text::MediawikiFormat&quot; has deliberately been constructed such that it operates independantly from such a back end. For an interface to &quot;Text::MediawikiFormat&quot; which implements these features, see Wiki::Toolkit::Formatter::Mediawiki.</dd> 
<dt>Tables</dt> 
<dd>This is on the TODO list.</dd>
</dl> <h2>EXPORT</h2>
<p>If you'd like to make your life more convenient, you can optionally import a subroutine that already has default tags and options set up. This is especially handy if you use a prefix:</p>

<pre>    use Text::MediawikiFormat prefix =&gt; 'http://www.example.com/';
    wikiformat ('some text');
</pre>
<p>Tags are interpreted as default members of the $tags hash normally passed to &quot;format&quot;, except for the five options (see above) and the &quot;as&quot; key, who's value is interpreted as an alternate name for the imported function.</p>
<p>To use the &quot;as&quot; flag to control the name by which your code calls the imported function, for example,</p>

<pre>    use Text::MediawikiFormat as =&gt; 'formatTextWithWikiStyle';
    formatTextWithWikiStyle ('some text');
</pre>
<p>You might choose a better name, though.</p>
<p>The calling semantics are effectively the same as those of the &quot;format()&quot; function. Any additional tags or options to the imported function will override the defaults. This code:</p>

<pre>    use Text::MediawikiFormat as =&gt; 'wf', extended =&gt; 0;
    wf ('some text', {}, {extended =&gt; 1});
</pre>
<p>enables extended links, after specifying that the default behavior should be to disable them.</p> <h2>GORY DETAILS</h2> <h3>Tags</h3>
<p>There are two types of Wiki markup: phrase markup and blocks. Blocks include lists, which are made up of lines and can also contain other lists.</p>
<p><i>Phrase Markup</i></p>
<p>The are currently three types of wiki phrase markup. These are the strong and emphasized markup and links. Links may additionally be of three subtypes, extended, implicit, or absolute.</p>
<p>You can change the regular expressions used to find strong and emphasized tags:</p>

<pre>    %tags = (
        strong_tag     =&gt; qr/\*([^*]+?)\*/,
        emphasized_tag =&gt; qr|/([^/]+?)/|,
    );
    $wikitext = 'this is *strong*, /emphasized/, and */em+strong/*';
    $htmltext = wikiformat ($wikitext, \%tags, {});
</pre>
<p>You can also change the regular expressions used to find links. The following just sets them to their default states (but enables parsing of implicit links, which is <i>not</i> the default):</p>

<pre>    my $html = wikiformat
    (
        $raw,
        {implicit_link_delimiters =&gt; qr!\b(?:[A-Z][a-z0-9]\w*){2,}!,
         extended_link_delimiters =&gt; qr!\[(?:\[[^][]*\]|[^][]*)\]!,
        },
        {implicit_links =&gt; 1}
    );
</pre>
<p>In addition, you may set the function references that format strong and emphasized text and links. The strong and emphasized functions receive only the text to be formatted as an argument and are expected to return the formatted text. The link formatter also recieves references to the $tags and $opts arrays. For example, the following sets the strong and emphasized formatters to their default state while replacing the link formatter with one which strips href information and returns only the title text:</p>

<pre>    my $html = wikiformat
    (
        $raw,
        {strong =&gt; sub {&quot;&lt;strong&gt;$_[0]&lt;/strong&gt;&quot;},
         emphasized =&gt; sub {&quot;&lt;em&gt;$_[0]&lt;/em&gt;&quot;},
         link =&gt; sub
         {
         my ($tag, $opts, $tags) = @_;
         if ($tag =~ s/^\[\[([^][]+)\]\]$/$1/)
         {
             my ($page, $title) = split qr/\|/, $tag, 2;
             return $title if $title;
             return $page;
         }
         elsif ($tag =~ s/^\[([^][]+)\]$/$1/)
         {
             my ($href, $title) = split qr/ /, $tag, 2;
             return $title if $title;
             return $href;
         }
         else
         {
             return $tag;
         }
         },
        },
    );
</pre>
<p><i>Blocks</i></p>
<p>The default block types are &quot;code&quot;, &quot;line&quot;, &quot;paragraph&quot;, &quot;paragraph_break&quot;, &quot;unordered&quot;, &quot;ordered&quot;, &quot;definition&quot;, and &quot;header&quot;.</p>
<p>Block entries in the tag hashes must contain array references. The first two items are the tags used at the start and end of the block. The third and fourth contain the tags used at the start and end of each line. Where there needs to be more processing of individual lines, use a subref as the third item. This is how the module processes ordered lines in HTML lists and headers:</p>

<pre>    my $html = wikiformat
    (
        $raw,
        {ordered =&gt; ['&lt;ol&gt;', &quot;&lt;/ol&gt;\n&quot;, '&lt;li&gt;', &quot;&lt;li&gt;\n&quot;],
         header =&gt; ['', &quot;\n&quot;, \&amp;_make_header],
        },
    );
</pre>
<p>The first argument to these subrefs is the post-processed text of the line itself. (Processing removes the indentation and tokens used to mark this as a list and checks the rest of the line for other line formattings.) The second argument is the indentation level (see below). The subsequent arguments are captured variables in the regular expression used to find this list type. The regexp for headers is:</p>

<pre>    $html = wikiformat
    (
        $raw,
        {blocks =&gt; {header =&gt; qr/^(=+)\s*(.+?)\s*\1$/}}
    );
</pre>
<p>The module processes indentation first, if applicable, and stores the indentation level (the length of the indentation removed).</p>
<p>Lists automatically start and end as necessary.</p>
<p>Because regular expressions could conceivably match more than one line, block level markup is processed in a specific order. The &quot;blockorder&quot; tag governs this order. It contains a reference to an array of the names of the appropriate blocks to process. If you add a block type, be sure to add an entry for it in &quot;blockorder&quot;:</p>

<pre>    my $html = wikiformat
    (
        $raw,
        {invisible =&gt; ['', '', '', ''],
         blocks =&gt; {invisible =&gt; qr!^--(.*?)--$!},
            blockorder =&gt; [qw(code header line ordered
                      unordered definition invisible
                      paragraph_break paragraph)]
               },
        },
);
</pre>
<p><i>Finding blocks</i></p>
<p>As has already been mentioned in passing, &quot;Text::MediawikiFormat&quot; uses regular expressions to find blocks. These are in the %tags hash under the &quot;blocks&quot; key. For example, to change the regular expression to find code block items, use:</p>

<pre>    my $html = wikiformat ($raw, {blocks =&gt; {code =&gt; qr/^:\s+/}});
</pre>
<p>This will require a leading colon to mark code lines (note that as writted here, this would interfere with the default processing of definition lists).</p>
<p><i>Finding Blocks in the Correct Order</i></p>
<p>As intrepid bug reporter Tom Hukins pointed out in CPAN RT bug #671, the order in which &quot;Text::MediawikiFormat&quot; searches for blocks varies by platform and version of Perl. Because some block-finding regular expressions are more specific than others, what you intend to be one type of block may turn into a different list type.</p>
<p>If you're adding new block types, be aware of this. The &quot;blockorder&quot; entry in %tags exists to force &quot;Text::MediawikiFormat&quot; to apply its regexes from most specific to least specific. It contains an array reference. By default, it looks for ordered lists first, unordered lists second, and code references at the end.</p> <h2>SEE ALSO</h2>
<p>Wiki::Toolkit::Formatter::Mediawiki</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Text::MediawikiFormat
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Text-MediawikiFormat&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Text-MediawikiFormat&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Text-MediawikiFormat&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Text-MediawkiFormat&gt;</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Derek Price &quot;derek at ximbiot.com&quot; is the author.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module is derived from Text::WikiFormat, written by chromatic. chromatic's original credits are below:</p>
<p>chromatic, &quot;chromatic at wgz.org&quot;, with much input from the Jellybean team (including Jonathan Paulett). Kate L Pugh has also provided several patches, many failing tests, and is usually the driving force behind new features and releases. If you think this module is worth buying me a beer, she deserves at least half of it.</p>
<p>Alex Vandiver added a nice patch and tests for extended links.</p>
<p>Tony Bowden, Tom Hukins, and Andy H. all suggested useful features that are now implemented.</p>
<p>Sam Vilain, Chris Winters, Paul Schmidt, and Art Henry have all found and reported silly bugs.</p>
<p>Blame me for the implementation.</p> <h2>BUGS</h2>
<p>The link checker in &quot;format_line()&quot; may fail to detect existing links that do not follow HTML, XML, or SGML style. They may die with some SGML styles too. <i>Sic transit gloria mundi</i>.</p> <h2>TODO</h2>
<dl> 
<dt>•</dt> 
<dd>Optimize &quot;format_line()&quot; to work on a list of lines</dd>
</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<pre> Copyright (c) 2006-2008 Derek R. Price, all rights reserved.
 Copyright (c) 2002 - 2006, chromatic, all rights reserved.
</pre>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
