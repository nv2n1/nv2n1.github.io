---
title: "Mason(3)"
name: "mason"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason/"
description: "Mason – Powerful, high-performance templating for the web and beyond"
---

<p>Mason – Powerful, high-performance templating for the web and beyond</p> <h2>SYNOPSIS</h2>
<pre><code>  foo.mc:
    % my $name = "Mason";
    Hello world! Welcome to &lt;% $name %&gt;.
  #!/usr/local/bin/perl
  use Mason;
  my $mason = Mason-&gt;new(comp_root =&gt; '...');
  print $mason-&gt;run('/foo')-&gt;output;</code></pre><h2>DESCRIPTION</h2>
<p>Mason is a powerful Perl-based templating system, designed to generate dynamic content of all kinds.</p>
<p>Unlike many templating systems, Mason does not attempt to invent an alternate, &quot;easier&quot; syntax for templates. It provides a set of syntax and features specific to template creation, but underneath it is still clearly and proudly recognizable as Perl.</p>
<p>Mason is most often used for generating web pages. It has a companion web framework, Poet, designed to take maximum advantage of its routing and content generation features. It can also be used as the templating layer for web frameworks such as Catalyst and Dancer.</p>
<p>All documentation is indexed at Mason::Manual.</p>
<p>The previous major version of Mason (1.x) is available under the name HTML::Mason.</p> <h2>SUPPORT</h2>
<p>The mailing list is &quot;mason-users@lists.sourceforge.net&quot;. You must be subscribed to send a message. To subscribe, visit &lt;https://lists.sourceforge.net/lists/listinfo/mason-users&gt;.</p>
<p>You can also visit us at &quot;#mason&quot; on &lt;irc://irc.perl.org/#mason&gt;.</p>
<p>Bugs and feature requests will be tracked at RT:</p>

<pre>    http://rt.cpan.org/NoAuth/Bugs.html?Dist=Mason
    bug-mason@rt.cpan.org
</pre>
<p>The latest source code can be browsed and fetched at:</p>

<pre>    http://github.com/jonswar/perl-mason
    git clone git://github.com/jonswar/perl-mason.git
</pre>
<p>The official Mason website is &lt;http://www.masonhq.com/&gt;, however it contains mostly information about Mason 1. We're not sure what the future of the website will be wrt Mason 2.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Stevan Little and the Moose team for the awesomeness of Moose, which motivated me to create a second version of Mason years after I thought I was done.</p>
<p>Thanks to Tatsuhiko Miyagawa and the PSGI/Plack &lt;http://plackperl.org/&gt; team, who freed me from ever worrying about server backends again.</p> <h2>SEE ALSO</h2>
<p>HTML::Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
