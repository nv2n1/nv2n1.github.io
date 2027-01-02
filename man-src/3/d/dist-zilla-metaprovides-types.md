---
title: "Dist::Zilla::MetaProvides::Types(3)"
name: "dist-zilla-metaprovides-types"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-metaprovides-types/"
description: "Dist::Zilla::MetaProvides::Types – Utility Types for the MetaProvides Plugin"
---

<p>Dist::Zilla::MetaProvides::Types – Utility Types for the MetaProvides Plugin</p> <h2>VERSION</h2>
<p>version 2.002004</p> <h2>SUBTYPES</h2> <h3>ModVersion</h3>
<p>Module Versions can be either a string, or an undef.</p>
<p>In Dist::Zilla::MetaProvides::ProvideRecord and Dist::Zilla::Role::MetaProvider::Provider, versions that have a value of undef will be trimmed from output.</p> <h3>ProviderObject</h3>
<p>Just an easy to use Check that assures a given object performs a role.</p> <h2>SEE ALSO</h2>
<ul> <li>MooseX::Types::Moose</li> <li>Moose::Util::TypeConstraints</li> <li>Dist::Zilla::MetaProvides::ProvideRecord</li> <li>Dist::Zilla::Role::MetaProvider::Provider</li>
</ul> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
