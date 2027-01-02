---
title: "Pod::Simple::Wiki(3)"
name: "pod-simple-wiki"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-simple-wiki/"
description: "Pod::Simple::Wiki – A class for creating Pod to Wiki filters."
---

<p>Pod::Simple::Wiki – A class for creating Pod to Wiki filters.</p> <h2>SYNOPSIS</h2>
<p>To create a simple filter to convert from Pod to a wiki format:</p><pre><code>    #!/usr/bin/perl
    use strict;
    use warnings;
    use Pod::Simple::Wiki;
    my $parser = Pod::Simple::Wiki-&gt;new('kwiki');
    if ( defined $ARGV[0] ) {
        open IN, $ARGV[0] or die "Couldn't open $ARGV[0]: $!\n";
    }
    else {
        *IN = *STDIN;
    }
    if ( defined $ARGV[1] ) {
        open OUT, "&gt;$ARGV[1]" or die "Couldn't open $ARGV[1]: $!\n";
    }
    else {
        *OUT = *STDOUT;
    }
    $parser-&gt;output_fh( *OUT );
    $parser-&gt;parse_file( *IN );
    __END__</code></pre><p>To convert Pod to a wiki format using the installed "pod2wiki" utility:</p><pre><code>    pod2wiki --style mediawiki file.pod &gt; file.wiki</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Pod::Simple::Wiki&quot; module is used for converting Pod text to Wiki text.</p>
<p>Pod (Plain Old Documentation) is a simple markup language used for writing Perl documentation.</p>
<p>A Wiki is a user extensible web site. It uses very simple mark-up that is converted to Html. For an introduction to Wikis see: &lt;http://en.wikipedia.org/wiki/Wiki&gt;</p> <h2>METHODS</h2> <h3>new('wiki_format')</h3>
<p>The &quot;new&quot; method is used to create a new &quot;Pod::Simple::Wiki&quot; object. It is also used to set the output Wiki format.</p>

<pre>    my $parser1 = Pod::Simple::Wiki-&gt;new( 'wiki' );
    my $parser2 = Pod::Simple::Wiki-&gt;new( 'mediawiki' );
    my $parser3 = Pod::Simple::Wiki-&gt;new(); # Defaults to 'wiki'
</pre>
<p>The currently supported formats are:</p>

<pre>    wiki
    kwiki
    usemod
    twiki
    tiddlywiki
    textile
    wikipedia or mediawiki
    markdown
    moinmoin
    confluence
</pre> <h3>Other methods</h3>
<p>Pod::Simple::Wiki inherits all of the methods of &quot;Pod::Simple&quot;. See Pod::Simple for more details.</p> <h2>Supported Formats</h2>
<p>The following wiki formats are supported by &quot;Pod::Simple::Wiki&quot;:</p>
<dl> 
<dt>wiki</dt> 
<dd>This is the original Wiki format as used on Ward Cunningham's Portland repository of Patterns. See &lt;http://c2.com/cgi/wiki&gt;.</dd> 
<dt>kwiki</dt> 
<dd>This is the format as used by Brian Ingerson's Kwiki: &lt;http://www.kwiki.org&gt;.</dd> 
<dt>usemod</dt> 
<dd>This is the format used by the Usemod wikis. See: &lt;http://www.usemod.com/cgi-bin/wiki.pl&gt;.</dd> 
<dt>twiki</dt> 
<dd>This is the format used by TWiki wikis. See: &lt;http://twiki.org/&gt;.</dd> 
<dt>tiddlywiki</dt> 
<dd>This is the format used by the TiddlyWiki. See: &lt;http://www.tiddlywiki.com/&gt;.</dd> 
<dt>textile</dt> 
<dd>The Textile markup format as used on GitHub. See: &lt;http://textile.thresholdstate.com/&gt;.</dd> 
<dt>wikipedia or mediawiki</dt> 
<dd>This is the format used by Wikipedia and MediaWiki wikis. See: &lt;http://www.mediawiki.org/&gt;.</dd> 
<dt>markdown</dt> 
<dd>This is the format used by GitHub and other sites. See: &lt;http://daringfireball.net/projects/markdown/syntax&gt;.</dd> 
<dt>moinmoin</dt> 
<dd>This is the format used by MoinMoin wikis. See: &lt;http://moinmo.in/MoinMoinWiki&gt;.</dd> 
<dt>muse</dt> 
<dd>Emacs Muse (also known as &quot;Muse&quot; or &quot;Emacs-Muse&quot;) is an authoring and publishing environment for Emacs.</dd> 
<dt>confluence</dt> 
<dd>This is the format used by Confluence. See: &lt;http://www.atlassian.com/software/confluence/&gt;.</dd>
</dl>
<p>If no format is specified the parser defaults to &quot;wiki&quot;.</p>
<p>Any other parameters in &quot;new&quot; will be passed on to the parent &quot;Pod::Simple&quot; object. See Pod::Simple for more details.</p> <h2>Porting New Wiki Formats</h2>
<p>If you are interested in porting a new wiki format have a look at Pod::Simple::Wiki::Template.</p>
<p>The &quot;Pod::Simple::Wiki&quot; git repository is: &lt;http://github.com/jmcnamara/pod-simple-wiki/&gt;.</p> <h2>SEE ALSO</h2>
<p>This module also installs a &quot;pod2wiki&quot; command line utility. See &quot;pod2wiki --help&quot; for details.</p> <h2>TODO</h2>
<dl> 
<dt>•</dt> 
<dd>Fix some of the &quot;=over&quot; edge cases. See the TODOs in the test programs.</dd>
</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Sean M. Burke for &quot;Pod::Simple&quot;. It may not be simple but sub-classing it is. &quot;:-)&quot;</p>
<p>Thanks to Zoffix Znet for various pull requests and fixes.</p>
<p>Thanks to Sam Tregar for TWiki support.</p>
<p>Thanks Tony Sidaway for Wikipedia/MediaWiki support.</p>
<p>Thanks to Daniel T. Staal for Markdown support.</p>
<p>Thanks to Michael Matthews for MoinMoin support.</p>
<p>Thanks to Christopher J. Madsen for several MediaWiki additions and tests.</p>
<p>Thanks Tim Bunce for the TiddlyWiki prod and Ron Savage for the port.</p>
<p>Thanks to Olivier 'dolmen' Mengué for various TiddlyWiki patches.</p>
<p>Thanks to David Bartle, Andrew Hobbs and Jim Renwick for confluence patches.</p>
<p>Thanks to Peter Hallam for MediaWiki enhancements.</p>
<p>Thanks to Marco Pessotto for the Muse format.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>Because this software is licensed free of charge, there is no warranty for the software, to the extent permitted by applicable law. Except when otherwise stated in writing the copyright holders and/or other parties provide the software &quot;as is&quot; without warranty of any kind, either expressed or implied, including, but not limited to, the implied warranties of merchantability and fitness for a particular purpose. The entire risk as to the quality and performance of the software is with you. Should the software prove defective, you assume the cost of all necessary servicing, repair, or correction.</p>
<p>In no event unless required by applicable law or agreed to in writing will any copyright holder, or any other party who may modify and/or redistribute the software as permitted by the above licence, be liable to you for damages, including any general, special, incidental, or consequential damages arising out of the use or inability to use the software (including but not limited to loss of data or data being rendered inaccurate or losses sustained by you or third parties or a failure of the software to operate with any other software), even if such holder or other party has been advised of the possibility of such damages.</p> <h2>LICENSE</h2>
<p>Either the Perl Artistic Licence &lt;http://dev.perl.org/licenses/artistic.html&gt; or the GPL &lt;http://www.opensource.org/licenses/gpl-license.php&gt;.</p> <h2>AUTHOR</h2>
<p>John McNamara jmcnamara@cpan.org</p> <h2>COPYRIGHT</h2>
<p>MMIII-MMIV, John McNamara.</p>
<p>All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
