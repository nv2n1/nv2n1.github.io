---
title: "Perl::Critic::Policy::Community::DiscouragedModules(3)"
name: "perl-critic-policy-community-discouragedmodules"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-discouragedmodules/"
description: "Perl::Critic::Policy::Community::DiscouragedModules – Various modules discouraged from use"
---

<p>Perl::Critic::Policy::Community::DiscouragedModules – Various modules discouraged from use</p> <h2>DESCRIPTION</h2>
<p>Various modules are discouraged by some subsets of the community, for various reasons which may include: buggy behavior, cruft, performance problems, maintainer issues, or simply better modern replacements. This is a high severity complement to Perl::Critic::Policy::Community::PreferredAlternatives.</p> <h2>MODULES</h2> <h3>AnyEvent</h3>
<p>AnyEvent's author refuses to use public bugtracking and actively breaks interoperability. POE, IO::Async, and Mojo::IOLoop are widely used and interoperable async event loops.</p> <h3>Any::Moose</h3>
<p>Any::Moose is deprecated. Use Moo instead.</p> <h3>Class::DBI</h3>
<p>Class::DBI is an ancient database ORM &lt;https://en.wikipedia.org/wiki/Object-relational_mapping&gt; abstraction layer which is buggy and abandoned. See DBIx::Class for a more modern DBI-based ORM, or Mad::Mapper for a Mojolicious-style ORM.</p> <h3>CGI</h3>
<p>CGI.pm is an ancient module for communicating via the CGI protocol, with tons of bad practices and cruft. Use a modern framework such as those based on Plack (Web::Simple, Dancer2, Catalyst) or Mojolicious, they can still be served via CGI if you choose. Use CGI::Tiny if you are limited to the CGI protocol.</p> <h3>Coro</h3>
<p>Coro abuses Perl internals in an unsupported way. Consider Future and Future::AsyncAwait in combination with event loops for similar semantics.</p> <h3>Error</h3>
<p>Error.pm is overly magical and discouraged by its maintainers. Try Throwable for exception classes in Moo/Moose, or Exception::Class otherwise. Try::Tiny or Syntax::Keyword::Try are recommended for the &quot;try&quot;/&quot;catch&quot; syntax.</p> <h3>FindBin</h3>
<p>FindBin is often used to retrieve the absolute path to the directory containing the initially executed script, a mechanism which is not always logically clear. Additionally, it has serious bugs on old Perls and can't be updated from CPAN to fix them. The Path::This module provides similar variables and constants based on the absolute path to the current source file. The lib::relative module resolves passed relative paths to the current source file for the common case of adding local module include directories. Each of these documents examples of achieving the same behavior with core modules.</p> <h3>File::Slurp</h3>
<p>File::Slurp gets file encodings all wrong, line endings on win32 are messed up, and it was written before layers were properly added. Use File::Slurper, &quot;slurp&quot; in Path::Tiny, &quot;slurp&quot; in Data::Munge, or &quot;slurp&quot; in Mojo::File.</p> <h3>HTML::Template</h3>
<p>HTML::Template is an old and buggy module, try Template::Toolkit, Mojo::Template, or Text::Xslate instead, or HTML::Template::Pro if you must use the same syntax.</p> <h3>IO::Socket::INET6</h3>
<p>IO::Socket::INET6 is an old attempt at an IPv6 compatible version of IO::Socket::INET, but has numerous issues and is discouraged by the maintainer in favor of IO::Socket::IP, which transparently creates IPv4 and IPv6 sockets.</p> <h3>IP::World</h3>
<p>IP::World was built from two free publicly available databases. However, over the years one of them was discontinued, and the other is no longer being updated. Therefore the module's accuracy is ever-decreasing. Try GeoIP2 as an alternative. That code is <i>also</i> deprecated, but at least its database is still updated.</p> <h3>JSON::Any</h3>
<p>JSON::Any is deprecated. Use JSON::MaybeXS instead.</p> <h3>JSON::XS</h3>
<p>JSON::XS's author refuses to use public bugtracking and actively breaks interoperability. Cpanel::JSON::XS is a fork with several bugfixes and a more collaborative maintainer. See also JSON::MaybeXS. Note that JSON (the distribution) uses JSON::XS by default when installed.</p> <h3>Net::IRC</h3>
<p>Net::IRC is an ancient module implementing the IRC protocol. Use a modern event-loop-based module instead. Choices are POE::Component::IRC (used for Bot::BasicBot), Net::Async::IRC, and Mojo::IRC.</p> <h3>Switch</h3>
<p>Switch.pm is a buggy and outdated source filter which can cause any number of strange errors, in addition to the problems with smart-matching shared by its replacement, &quot;The 'switch' feature&quot; in feature (&quot;given&quot;/&quot;when&quot;). Try Switch::Plain or Syntax::Keyword::Match instead.</p> <h3>XML::Simple</h3>
<p>XML::Simple tries to coerce complex XML documents into perl data structures. This leads to overcomplicated structures and unexpected behavior. Use a proper DOM parser instead like XML::LibXML, XML::TreeBuilder, XML::Twig, or Mojo::DOM.</p> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>Occasionally you may find yourself needing to use one of these discouraged modules, and do not want the warnings. You can do so by putting something like the following in a <i>.perlcriticrc</i> file like this:</p>

<pre>    [Community::DiscouragedModules]
    allowed_modules = FindBin Any::Moose
</pre>
<p>The same option is offered for Perl::Critic::Policy::Community::PreferredAlternatives.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic</p>
