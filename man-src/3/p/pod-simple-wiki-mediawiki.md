---
title: "Pod::Simple::Wiki::Mediawiki(3)"
name: "pod-simple-wiki-mediawiki"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-simple-wiki-mediawiki/"
description: "Pod::Simple::Wiki::Mediawiki – A class for creating Pod to Mediawiki wiki filters."
---

<p>Pod::Simple::Wiki::Mediawiki – A class for creating Pod to Mediawiki wiki filters.</p> <h2>SYNOPSIS</h2>
<p>This module isn't used directly. Instead it is called via "Pod::Simple::Wiki":</p><pre><code>    #!/usr/bin/perl -w
    use strict;
    use Pod::Simple::Wiki;
    my $parser = Pod::Simple::Wiki-&gt;new('mediawiki', \%opts);
    ...</code></pre><p>Convert Pod to a Mediawiki wiki format using the installed "pod2wiki" utility:</p><pre><code>    pod2wiki --style mediawiki file.pod &gt; file.wiki</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Pod::Simple::Wiki::Mediawiki&quot; module is used for converting Pod text to Wiki text.</p>
<p>Pod (Plain Old Documentation) is a simple markup language used for writing Perl documentation.</p>
<p>For an introduction to Mediawiki see: http://www.mediawiki.org/wiki/MediaWiki</p>
<p>This module isn't generally invoked directly. Instead it is called via &quot;Pod::Simple::Wiki&quot;. See the Pod::Simple::Wiki and pod2wiki documentation for more information.</p> <h2>METHODS</h2>
<p>Pod::Simple::Wiki::Mediawiki inherits all of the methods of &quot;Pod::Simple&quot; and &quot;Pod::Simple::Wiki&quot;. See Pod::Simple and Pod::Simple::Wiki for more details.</p> <h3>new</h3>
<p>The following options are supported by the &quot;Pod::Simple::Wiki::Mediawiki&quot; constructor:</p>
<dl> 
<dt><b>custom_tags</b></dt> 
<dd>This option accepts a hashref containing the HTML tag to MediaWiki mappings. <p>For example, if your MediaWiki installation has the SyntaxHighlight GeSHi &lt;http://www.mediawiki.org/wiki/Extension:SyntaxHighlight_GeSHi&gt; extension installed, you could pass the following custom tags to enable your verbatim paragraphs to be syntax highlighted:</p>  <pre>    {
        custom_tags =&gt; {
            '&lt;pre&gt;'     =&gt; &quot;&lt;syntaxhighlight lang=\&quot;perl\&quot;&gt;\n&quot;,
            '&lt;/pre&gt;'    =&gt; &quot;\n&lt;/syntaxhighlight&gt;\n&quot;,
        }
    }
    </pre> <p>Any custom tags you define will override the classes' default tags as defined in the $tags variable.</p> <p>Defaults to &quot;{}&quot;.</p> </dd> 
<dt><b>transformer_lists</b></dt> 
<dd>If enabled, modify the item list output to better support the Pod::Elemental::Transformer::List style of lists (as used by many Dist::Zilla based distros via Pod::Weaver). <p>For example, the output of the following list definition:</p>  <pre>    =for :list
    * Point one
    This is pointy
    * Point two
    That hurts
    </pre> <p>will be transformed into:</p>  <pre>    * Point one&lt;p&gt;This is pointy&lt;/p&gt;
    * Point two&lt;p&gt;That hurts&lt;/p&gt;
    </pre> <p>This will be rendered as a bulleted with list headings that have correctly indented paragraph blocks immediately beneath.</p> <p>Defaults to 0.</p> </dd> 
<dt><b>link_prefix</b></dt> 
<dd>If set, all links without any extra qualifier text are prefixed with the given URL. A useful URL to set this option to is: &quot;http://search.cpan.org/perldoc?&quot;, which will enable the links to be correctly resolved to the external links when used within your internal MediaWiki site. <p>Defaults to 0.</p> </dd> 
<dt><b>sentence_case_headers</b></dt> 
<dd>This option will modify any &quot;=head1&quot; header by lower-casing it and then upper-casing the first character. <p>For example, this header:</p>  <pre>    =head1 DESCRIPTION
    </pre> <p>becomes:</p>  <pre>    =head1 Description
    </pre> <p>This option is inspired from &lt;http://en.wikipedia.org/wiki/Wikipedia:Manual_of_Style#Article_titles&gt; in the Wikipedia &quot;Manual of Style&quot;.</p> <p>Defaults to 0.</p> </dd> 
<dt><b>remove_name_section</b></dt> 
<dd>If enabled, modify the resultant wiki output text to remove the &quot;NAME&quot; (or &quot;Name&quot;) section, but first parse out the embedded abstract text and place that at the top of the wiki page, as a brief introduction. <p>Defaults to 0.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>This module also installs a &quot;pod2wiki&quot; command line utility. See &quot;pod2wiki --help&quot; for details.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks Tony Sidaway for initial Wikipedia/MediaWiki support. Christopher J. Madsen for several major additions and tests. Peter Hallam added several MediaWiki enhancements.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>Please refer to the DISCLAIMER OF WARRANTY in Pod::Simple::Wiki.</p> <h2>AUTHORS</h2>
<p>John McNamara jmcnamara@cpan.org</p>
<p>Christopher J. Madsen perl@cjmweb.net</p> <h2>COPYRIGHT</h2>
<p>MMIII-MMXV, John McNamara.</p>
<p>All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
