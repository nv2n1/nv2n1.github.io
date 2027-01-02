---
title: "MooseX::Types::Perl(3)"
name: "moosex-types-perl"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-types-perl/"
description: "MooseX::Types::Perl – Moose types that check against Perl syntax"
---

<p>MooseX::Types::Perl – Moose types that check against Perl syntax</p> <h2>VERSION</h2>
<p>version 0.101344</p> <h2>SYNOPSIS</h2>
<pre><code>  use MooseX::Types::Perl qw(
    DistName
    ModuleName
    PackageName
    Identifier
    SafeIdentifier
    LaxVersionStr
    StrictVersionStr
    VersionObject
  );</code></pre><h2>DESCRIPTION</h2>
<p>This library provides Moose types for checking things (mostly strings) against syntax that is, or is a reasonable subset of, Perl syntax.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>TYPES</h2> <h3>ModuleName</h3> <h3>PackageName</h3>
<p>These types are identical, and expect a string that could be a package or module name. That's basically a bunch of identifiers stuck together with double-colons. One key quirk is that parts of the package name after the first may begin with digits.</p>
<p>The use of an apostrophe as a package separator is not permitted.</p> <h3>DistName</h3>
<p>The DistName type checks for a string like &quot;MooseX-Types-Perl&quot;, the sort of thing used to name CPAN distributions. In general, it's like the more familiar ModuleName, but with hyphens instead of double-colons.</p>
<p>In reality, a few distribution names may not match this pattern -- most famously, &quot;CGI.pm&quot; is the name of the distribution that contains CGI. These exceptions are few and far between, and deciding what a &quot;LaxDistName&quot; type would look like has not seemed worth it, yet.</p> <h3>Identifier</h3>
<p>An Identifier is something that could be used as a symbol name or other identifier (filehandle, directory handle, subroutine name, format name, or label). It's what you put after the sigil (dollar sign, at sign, percent sign) in a variable name. Generally, it's a bunch of alphanumeric characters not starting with a digit.</p>
<p>Although Perl identifiers may contain non-ASCII characters in some circumstances, this type does not allow it. A &quot;UnicodeIdentifier&quot; type may be added in the future.</p> <h3>SafeIdentifier</h3>
<p>SafeIdentifiers are just like Identifiers, but omit the single-letter variables underscore, a, and b, as these have special significance.</p> <h3>LaxVersionStr</h3> <h3>StrictVersionStr</h3>
<p>Lax and strict version strings use the is_lax and is_strict methods from &quot;version&quot; to check if the given string would be a valid lax or strict version. version::Internals covers the details but basically: lax versions are everything you may do, and strict omit many of the usages best avoided.</p> <h3>VersionObject</h3>
<p>Just for good measure, this type is included to check if a value is a version object. Coercions from LaxVersionStr (and thus StrictVersionStr) are provided.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
