---
title: "HTML::Tree(3)"
name: "html-tree"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-tree/"
description: "HTML::Tree – build and scan parse-trees of HTML"
---

<p>HTML::Tree – build and scan parse-trees of HTML</p> <h2>VERSION</h2>
<p>This document describes version 5.07 of HTML::Tree, released August 31, 2017 as part of HTML-Tree.</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTML::TreeBuilder;
    my $tree = HTML::TreeBuilder-&gt;new();
    $tree-&gt;parse_file($filename);
        # Then do something with the tree, using HTML::Element
        # methods -- for example:
    $tree-&gt;dump
        # Finally:
    $tree-&gt;delete;</code></pre><h2>DESCRIPTION</h2>
<p>HTML-Tree is a suite of Perl modules for making parse trees out of HTML source. It consists of mainly two modules, whose documentation you should refer to: HTML::TreeBuilder and HTML::Element.</p>
<p>HTML::TreeBuilder is the module that builds the parse trees. (It uses HTML::Parser to do the work of breaking the HTML up into tokens.)</p>
<p>The tree that TreeBuilder builds for you is made up of objects of the class HTML::Element.</p>
<p>If you find that you do not properly understand the documentation for HTML::TreeBuilder and HTML::Element, it may be because you are unfamiliar with tree-shaped data structures, or with object-oriented modules in general. Sean Burke has written some articles for <i>The Perl Journal</i> (&quot;www.tpj.com&quot;) that seek to provide that background. The full text of those articles is contained in this distribution, as:</p>
<dl> 
<dt>HTML::Tree::AboutObjects</dt> 
<dd>&quot;User's View of Object-Oriented Modules&quot; from TPJ17.</dd> 
<dt>HTML::Tree::AboutTrees</dt> 
<dd>&quot;Trees&quot; from TPJ18</dd> 
<dt>HTML::Tree::Scanning</dt> 
<dd>&quot;Scanning HTML&quot; from TPJ19</dd>
</dl>
<p>Readers already familiar with object-oriented modules and tree-shaped data structures should read just the last article. Readers without that background should read the first, then the second, and then the third.</p> <h2>METHODS</h2>
<p>All these methods simply redirect to the corresponding method in HTML::TreeBuilder. It's more efficient to use HTML::TreeBuilder directly, and skip loading HTML::Tree at all.</p> <h3>new</h3>
<p>Redirects to &quot;new&quot; in HTML::TreeBuilder.</p> <h3>new_from_file</h3>
<p>Redirects to &quot;new_from_file&quot; in HTML::TreeBuilder.</p> <h3>new_from_content</h3>
<p>Redirects to &quot;new_from_content&quot; in HTML::TreeBuilder.</p> <h3>new_from_url</h3>
<p>Redirects to &quot;new_from_url&quot; in HTML::TreeBuilder.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc HTML::Tree
    You can also look for information at:
</pre>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/HTML-Tree&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/HTML-Tree&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=HTML-Tree&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/HTML-Tree&gt;</p> </li> <li>Stack Overflow <p>&lt;http://stackoverflow.com/questions/tagged/html-tree&gt;</p> <p>If you have a question about how to use HTML-Tree, Stack Overflow is the place to ask it. Make sure you tag it both &quot;perl&quot; and &quot;html-tree&quot;.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>HTML::TreeBuilder, HTML::Element, HTML::Tagset, HTML::Parser, HTML::DOMbo</p>
<p>The book <i>Perl &amp; LWP</i> by Sean M. Burke published by O'Reilly and Associates, 2002. ISBN: 0-596-00178-9</p>
<p>It has several chapters to do with HTML processing in general, and HTML-Tree specifically. There's more info at:</p>

<pre>    http://www.oreilly.com/catalog/perllwp/
    http://www.amazon.com/exec/obidos/ASIN/0596001789
</pre> <h2>SOURCE REPOSITORY</h2>
<p>HTML-Tree is now maintained using Git. The main public repository is &lt;https://github.com/kentfredric/HTML-Tree&gt;.</p>
<p>The best way to send a patch is to make a pull request there.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Gisle Aas, Sean Burke and Andy Lester for their original work.</p>
<p>Thanks to Chicago Perl Mongers (http://chicago.pm.org) for their patches submitted to HTML::Tree as part of the Phalanx project (http://qa.perl.org/phalanx).</p>
<p>Thanks to the following people for additional patches and documentation: Terrence Brannon, Gordon Lack, Chris Madsen and Ricardo Signes.</p> <h2>AUTHOR</h2>
<p>Current maintainers:</p>
<ul> <li>Christopher J. Madsen &quot;&lt;perl AT cjmweb.net&gt;&quot;</li> <li>Jeff Fearn &quot;&lt;jfearn AT cpan.org&gt;&quot;</li>
</ul>
<p>Original HTML-Tree author:</p>
<dl> 
<dt>•</dt> 
<dd>Gisle Aas</dd>
</dl>
<p>Former maintainers:</p>
<ul> <li>Sean M. Burke</li> <li>Andy Lester</li> <li>Pete Krawczyk &quot;&lt;petek AT cpan.org&gt;&quot;</li>
</ul>
<p>You can follow or contribute to HTML-Tree's development at &lt;https://github.com/kentfredric/HTML-Tree&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 1995-1998 Gisle Aas, 1999-2004 Sean M. Burke, 2005 Andy Lester, 2006 Pete Krawczyk, 2010 Jeff Fearn, 2012 Christopher J. Madsen. (Except the articles contained in HTML::Tree::AboutObjects, HTML::Tree::AboutTrees, and HTML::Tree::Scanning, which are all copyright 2000 The Perl Journal.)</p>
<p>Except for those three TPJ articles, the whole HTML-Tree distribution, of which this file is a part, is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Those three TPJ articles may be distributed under the same terms as Perl itself.</p>
<p>The programs in this library are distributed in the hope that they will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
