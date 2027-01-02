---
title: "Dist::Zilla::MetaProvides::ProvideRecord(3)"
name: "dist-zilla-metaprovides-providerecord"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-metaprovides-providerecord/"
description: "Dist::Zilla::MetaProvides::ProvideRecord – Data Management Record for MetaProvider::Provides Based Class"
---

<p>Dist::Zilla::MetaProvides::ProvideRecord – Data Management Record for MetaProvider::Provides Based Class</p> <h2>VERSION</h2>
<p>version 2.002004</p> <h2>PUBLIC METHODS</h2> <h3>copy_into &quot;( \%provides_list )&quot;</h3>
<p>Populate the referenced %provides_list with data from this Provide Record object.</p>
<p>This is called by the Dist::Zilla::Role::MetaProvider::Provider Role.</p>
<p>This is very convenient if you have an array full of these objects, for you can just do</p>

<pre>    my %discovered;
    for ( @array ) {
       $_-&gt;copy_into( \%discovered );
    }
</pre>
<p>and %discovered will be populated with relevant data.</p> <h2>ATTRIBUTES / PARAMETERS</h2> <h3>version</h3>
<p>See &quot;ModVersion&quot; in Dist::Zilla::MetaProvides::Types</p> <h3>module</h3>
<p>The String Name of a fully qualified module to be reported as included in the distribution.</p> <h3>file</h3>
<p>The String Name of the file as to be reported in the distribution.</p> <h3>parent</h3>
<p>A &quot;ProviderObject&quot; in Dist::Zilla::MetaProvides::Types, mostly to get Zilla information and accessors from Dist::Zilla::Role::MetaProvider::Provider</p> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
