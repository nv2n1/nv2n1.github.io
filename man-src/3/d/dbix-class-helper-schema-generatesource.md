---
title: "DBIx::Class::Helper::Schema::GenerateSource(3)"
name: "dbix-class-helper-schema-generatesource"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-schema-generatesource/"
description: "DBIx::Class::Helper::Schema::GenerateSource – Generate sources directly from your Schema"
---

<p>DBIx::Class::Helper::Schema::GenerateSource – Generate sources directly from your Schema</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema;
 __PACKAGE__-&gt;load_components('Helper::Schema::GenerateSource');
 __PACKAGE__-&gt;generate_source(User =&gt; 'MyCompany::BaseResult::User');</code></pre><h2>DESCRIPTION</h2>
<p>This helper allows you to handily and correctly add new result sources to your schema based on existing result sources. Typically this would be done with something like:</p>

<pre> package MyApp::Schema::Result::MessegeQueue;
 use parent 'MyCo::Schema::Result::MessageQueue';
 __PACKAGE__-&gt;table(__PACKAGE__-&gt;table);
 1;
</pre>
<p>which clearly is in its own file. This should still be done when you need to add columns or really do <b>anything</b> other than just basic addition of the result source to your schema.</p>
<p><b>Note</b>: This component correctly generates an &quot;anonymous&quot; subclass of the given base class. Do not depend on the name of the subclass as it is currently considered unstable.</p> <h2>METHODS</h2> <h3>generate_source</h3>
<pre> $schema-&gt;generate_source(User =&gt; 'MyCompany::BaseResult::User')
</pre>
<p>The first argument to &quot;generate_source&quot; is the &quot;moniker&quot; to register the class as, the second argument is the base class for the new result source.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
