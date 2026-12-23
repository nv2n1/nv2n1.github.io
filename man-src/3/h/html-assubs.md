---
title: "HTML::AsSubs(3)"
name: "html-assubs"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-assubs/"
description: "HTML::AsSubs – functions that construct a HTML syntax tree"
---

<p>HTML::AsSubs – functions that construct a HTML syntax tree</p> <h2>VERSION</h2>
<p>This document describes version 5.07 of HTML::AsSubs, released August 31, 2017 as part of HTML-Tree.</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::AsSubs;
 $h = body(
           h1("This is the heading"),
           p("This is the first paragraph which contains a ",
             a({href=&gt;'link.html'}, "link"),
             " and an ",
             img({src=&gt;'img.gif', alt=&gt;'image'}),
             "."
            ),
          );
 print $h-&gt;as_HTML;</code></pre><h2>DESCRIPTION</h2>
<p>This module exports functions that can be used to construct various HTML elements. The functions are named after the tags of the corresponding HTML element and are all written in lower case. If the first argument is a hash reference then it will be used to initialize the attributes of this element. The remaining arguments are regarded as content.</p>
<p>For a similar idea (i.e., it's another case where the syntax tree of the Perl source mirrors the syntax tree of the HTML produced), see HTML::Element's &quot;new_from_lol&quot; method.</p>
<p>For what I now think is a cleaner implementation of this same idea, see the excellent module &quot;XML::Generator&quot;, which is what I suggest for actual real-life use. (I suggest this over &quot;HTML::AsSubs&quot; and over &quot;CGI.pm&quot;'s HTML-making functions.)</p> <h2>ACKNOWLEDGEMENT</h2>
<p>This module was inspired by the following message:</p>

<pre> Date: Tue, 4 Oct 1994 16:11:30 +0100
 Subject: Wow! I have a large lightbulb above my head!
 Take a moment to consider these lines:
 %OVERLOAD=( '&quot;&quot;' =&gt; sub { join(&quot;&quot;, @{$_[0]}) } );
 sub html { my($type)=shift; bless [&quot;&lt;$type&gt;&quot;, @_, &quot;&lt;/$type&gt;&quot;]; }
 :-)  I *love* Perl 5!  Thankyou Larry and Ilya.
 Regards,
 Tim Bunce.
 p.s. If you didn't get it, think about recursive data types: html(html())
 p.p.s. I'll turn this into a much more practical example in a day or two.
 p.p.p.s. It's a pity that overloads are not inherited. Is this a bug?
</pre> <h2>BUGS</h2>
<p>The exported <b>link()</b> function overrides the builtin <b>link()</b> function. The exported <b>tr()</b> function must be called using &amp;tr(...) syntax because it clashes with the builtin tr/../../ operator.</p> <h2>SEE ALSO</h2>
<p>HTML::Element, XML::Generator</p> <h3>html head title base link meta isindex nextid script style body h1 h2 h3 h4 h5 h6 p pre div blockquote a img br hr ol ul dir menu li dl dt dd dfn cite code em kbd samp strong var address span b i u tt center font big small strike sub sup table tr td th caption form input select option textarea object applet param map area frame frameset noframe</h3>
<p>A bunch of methods for creating tags.</p> <h2>Private Functions</h2> <h3><b>_elem()</b></h3>
<p>The <b>_elem()</b> function is wrapped by all the html 'tag' functions. It takes a tag-name, optional hashref of attributes and a list of content as parameters.</p> <h2>AUTHOR</h2>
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
<p>Copyright 1995-1998 Gisle Aas, 1999-2004 Sean M. Burke, 2005 Andy Lester, 2006 Pete Krawczyk, 2010 Jeff Fearn, 2012 Christopher J. Madsen.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The programs in this library are distributed in the hope that they will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
