---
title: "HTML::Mason(3)"
name: "html-mason"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason/"
description: "HTML::Mason – High-performance, dynamic web site authoring system"
---

<p>HTML::Mason – High-performance, dynamic web site authoring system</p> <h2>VERSION</h2>
<p>version 1.60</p> <h2>SYNOPSIS</h2>
<pre><code>    PerlModule HTML::Mason::ApacheHandler
    &lt;Location /&gt;
        SetHandler perl-script
        PerlHandler HTML::Mason::ApacheHandler
    &lt;/Location&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Mason is a tool for building, serving and managing large web sites. Its features make it an ideal backend for high load sites serving dynamic content, such as online newspapers or database driven e-commerce sites.</p>
<p>Actually, Mason can be used to generate any sort of text, whether for a web site or not. But it was originally built for web sites and since that's why most people are interested in it, that is the focus of this documentation.</p>
<p>Mason's various pieces revolve around the notion of &quot;components''. A component is a mix of HTML, Perl, and special Mason commands, one component per file. So-called &quot;top-level&quot; components represent entire web-pages, while smaller components typically return HTML snippets for embedding in top-level components. This object-like architecture greatly simplifies site maintenance: change a shared component, and you instantly changed all dependent pages that refer to it across a site (or across many virtual sites).</p>
<p>Mason's component syntax lets designers separate a web page into programmatic and design elements. This means the esoteric Perl bits can be hidden near the bottom of a component, preloading simple variables for use above in the HTML. In our own experience, this frees content managers (i.e., non-programmers) to work on the layout without getting mired in programming details. Techies, however, still enjoy the full power of Perl.</p>
<p>Mason works by intercepting innocent-looking requests (say, http://www.yoursite.com/index.html) and mapping them to requests for Mason components. Mason then compiles the component, runs it, and feeds the output back to the client.</p>
<p>Consider this simple Mason component:</p>

<pre>    % my $noun = 'World';
    Hello &lt;% $noun %&gt;!
    How are ya?
</pre>
<p>The output of this component is:</p>

<pre>    Hello World!
    How are ya?
</pre>
<p>In this component you see a mix of standard HTML and Mason elements. The bare '%' prefixing the first line tells Mason that this is a line of Perl code. One line below, the embedded &lt;% ... %&gt; tag gets replaced with the return value of its contents, evaluated as a Perl expression.</p>
<p>Beyond this trivial example, components can also embed serious chunks of Perl code (say, to pull records from a database). They can also call other components, cache results for later reuse, and perform all the tricks you expect from a regular Perl program.</p> <h2>MAINTENANCE HELP NEEDED</h2>
<p>I (Dave Rolsky) am no longer using HTML::Mason and I would love to find some co-maintainers to help. Specifically, I'd like people to review issues and PRs, create new PRs, and ultimately take on the task of uploading new releases to CPAN. If you're interested the best way to start is to fix one or more of the issues in the issue tracker &lt;https://github.com/houseabsolute/HTML-Mason/issues?q=is%3Aissue+is%3Aopen+sort%3Aupdated-desc&gt;.</p> <h2>WAIT - HAVE YOU SEEN MASON 2?</h2>
<p>Version 1 of Mason (this distribution) -- has been around since 1998, is in wide use, and is very stable. However it has not changed much in years and is no longer actively developed.</p>
<p>Version 2 of Mason -- Mason -- was released in February of 2011. It offers a new syntax as well as a number of other features. See &lt;https://metacpan.org/pod/distribution/Mason/lib/Mason/Manual/UpgradingFromMason1.pod&gt; for details of the differences between the two.</p> <h2>INSTALLATION</h2>
<p>Mason has been tested under Linux, FreeBSD, Solaris, HPUX, and Win32. As an all-Perl solution, it should work on any machine that has working versions of Perl 5.00503+, mod_perl, and the required CPAN modules.</p>
<p>Mason has a standard MakeMaker-driven installation. See the README file for details.</p> <h2>CONFIGURING MASON</h2>
<p>This section assumes that you are able to install and configure a mod_perl server. Relevant documentation is available at http://www.apache.org (Apache) and http://perl.apache.org (mod_perl). The mod_perl mailing list, archive, and guide are also great resources.</p>
<p>The simplest configuration of Mason requires a few lines in your httpd.conf:</p>

<pre>    PerlModule HTML::Mason::ApacheHandler
    &lt;Location /&gt;
        SetHandler perl-script
        PerlHandler HTML::Mason::ApacheHandler
    &lt;/Location&gt;
</pre>
<p>The PerlModule directive simply ensures that the Mason code is loaded in the parent process before forking, which can save some memory when running mod_perl.</p>
<p>The &lt;Location&gt; section routes all requests to the Mason handler, which is a simple way to try out Mason. A more refined setup is discussed in the Controlling Access via Filename Extension section of the administrator's manual.</p>
<p>Once you have added the configuration directives, restart the server. First, go to a standard URL on your site to make sure you haven't broken anything. If all goes well you should see the same page as before. If not, recheck your Apache config files and also tail your server's error log.</p>
<p>If you are getting &quot;404 Not Found&quot; errors even when the files clearly exist, Mason may be having trouble with your document root. One situation that will unfortunately confuse Mason is if your document root goes through a symbolic link. Try expressing your document root in terms of the true filesystem path.</p>
<p>Next, try adding the tag &lt;% 2+2 %&gt; at the top of some HTML file. If you reload this page and see a &quot;4&quot;, Mason is working!</p> <h2>DOCUMENTATION ROADMAP</h2>
<p>Once Mason is on its feet, the next step is to write a component or two. The Mason Developer's Manual is a complete tutorial for writing, using, and debugging components. A reference companion to the Developer's Manual is the Request API documentation, HTML::Mason::Request.</p>
<p>Whoever is responsible for setting up and tuning Mason should read the Administrator's Manual, though developers will also benefit from reading it as well. This document covers more advanced configuration scenarios and performance optimization. The reference companion to the Administrator's manual is the Parameters Reference, which describes all the parameters you can use to configure Mason.</p>
<p>Most of this documentation assumes that you're running Mason on top of mod_perl, since that is the most common configuration. If you would like to run Mason via a CGI script, refer to the HTML::Mason::CGIHandler documentation. If you are using Mason from a standalone program, refer to the Using Mason from a Standalone Script section of the administrator's manual.</p>
<p>There is also a book about Mason, <i>Embedding Perl in HTML with</i> <i>Mason</i>, by Dave Rolsky and Ken Williams, published by O'Reilly and Associates. The book's website is at http://www.masonbook.com/. This book goes into detail on a number of topics, and includes a chapter of recipes as well as a sample Mason-based website.</p> <h2>GETTING HELP AND SOURCES</h2>
<p>Questions and feedback are welcome, and should be directed to the Mason mailing list. You must be subscribed to post.</p>

<pre>    https://lists.sourceforge.net/lists/listinfo/mason-users
</pre>
<p>You can also visit us at &quot;#mason&quot; on &lt;irc://irc.perl.org/#mason&gt;.</p>
<p>Bugs and feature requests will be tracked at RT:</p>

<pre>    http://rt.cpan.org/NoAuth/Bugs.html?Dist=HTML-Mason
    bug-html-mason@rt.cpan.org
</pre> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/HTML-Mason/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for HTML-Mason can be found at &lt;https://github.com/houseabsolute/HTML-Mason&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Ken Williams &lt;ken@mathforum.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Ævar Arnfjörð Bjarmason &lt;avarab@gmail.com&gt;</li> <li>Alex Balhatchet &lt;kaoru@slackwise.net&gt;</li> <li>Alex Vandiver &lt;alex@chmrr.net&gt;</li> <li>Florian Schlichting &lt;fsfs@debian.org&gt;</li> <li>John Williams &lt;jwilliams@cpan.org&gt;</li> <li>Kent Fredric &lt;kentnl@gentoo.org&gt;</li> <li>Kevin Falcone &lt;falcone@bestpractical.com&gt;</li> <li>Patrick Kane &lt;modus-cpan@pr.es.to&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Shlomi Fish &lt;shlomif@shlomifish.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1998 - 2023 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
