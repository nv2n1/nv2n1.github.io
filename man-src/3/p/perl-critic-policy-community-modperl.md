---
title: "Perl::Critic::Policy::Community::ModPerl(3)"
name: "perl-critic-policy-community-modperl"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-modperl/"
description: "Perl::Critic::Policy::Community::ModPerl – Don't use mod_perl to write web applications"
---

<p>Perl::Critic::Policy::Community::ModPerl – Don't use mod_perl to write web applications</p> <h2>DESCRIPTION</h2>
<p>mod_perl &lt;http://perl.apache.org/&gt; is an embedded Perl interpreter for the Apache &lt;http://www.apache.org/&gt; web server. It allows you to dynamically configure and mod Apache. It is not a generally good solution for writing web applications. Frameworks using Plack (Web::Simple, Dancer2, Catalyst) and Mojolicious are much more flexible, powerful, and stable. A web application written in one of these frameworks can be deployed using a Perl HTTP server such as Starman or Mojo::Server::Hypnotoad; by proxy from Apache or nginx; or even run as if they were regular CGI scripts.</p> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>This policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic</p>
