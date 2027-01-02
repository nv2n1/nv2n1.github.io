---
title: "pod2wiki(1)"
name: "pod2wiki"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pod2wiki/"
description: "pod2wiki – A utility to convert Pod documents to Wiki format."
---

<p>pod2wiki – A utility to convert Pod documents to Wiki format.</p> <h2>SYNOPSIS</h2>
<p>pod2wiki [--style --noerrata --help --man] podfile [outfile]</p><pre><code>    Options:
        --style      wiki style (defaults to wiki. See --help)
        --noerrata   don't generate a "POD ERRORS" section
        --help       brief help message
        --man        full documentation</code></pre><h2>DESCRIPTION</h2>
<p>This program is used for converting Pod text to Wiki text.</p>
<p>Pod is Perl's <i>Plain Old Documentation</i> format. See &quot;man perlpod&quot; or &quot;perldoc perlpod&quot;.</p>
<p>A Wiki is a user extensible web site. It uses very simple mark-up that is converted to Html. For an introduction to Wikis see: &lt;http://en.wikipedia.org/wiki/Wiki&gt;</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>podfile</b></dt> 
<dd>The input file that contains the Pod file to be converted. It can also be stdin.</dd> 
<dt><b>outfile</b></dt> 
<dd>The converted output file in wiki format. Defaults to stdout if not specified.</dd> 
<dt><b>--style or -s</b></dt> 
<dd>Sets the wiki style of the output. If no &quot;style&quot; is specified the program defaults to &quot;wiki&quot;. The available options are:</dd>
</dl> <dl> 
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
<dl> 
<dt><b>--encoding</b></dt> 
<dd>Specify the encoding for the output filehandle:  <pre>    --encoding=&quot;:utf8&quot;
    </pre> <p>Refer to &quot;binmode&quot; in perlfunc for more details. This option is only available in Perl 5.8 and later.</p> </dd> 
<dt><b>--noerrata or -noe</b></dt> 
<dd>Don't generate a &quot;POD ERRORS&quot; section at the end of the document. Equivalent to the &quot;Pod::Simple::no_errata_section()&quot; method.</dd> 
<dt><b>--help or -h</b></dt> 
<dd>Print a brief help message and exits.</dd> 
<dt><b>--man or -m</b></dt> 
<dd>Prints the manual page and exits.</dd>
</dl> <h2>DISCLAIMER OF WARRANTY</h2>
<p>Please refer to the DISCLAIMER OF WARRANTY in Pod::Simple::Wiki.</p> <h2>AUTHOR</h2>
<p>John McNamara jmcnamara@cpan.org</p> <h2>COPYRIGHT</h2>
<p>(c) MMIII-MMX1V John McNamara.</p>
<p>All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
