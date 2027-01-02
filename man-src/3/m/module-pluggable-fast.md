---
title: "Module::Pluggable::Fast(3)"
name: "module-pluggable-fast"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-pluggable-fast/"
description: "Module::Pluggable::Fast – Fast plugins with instantiation"
---

<p>Module::Pluggable::Fast – Fast plugins with instantiation</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyClass;
    use Module::Pluggable::Fast
      name   =&gt; 'components',
      search =&gt; [ qw/MyClass::Model MyClass::View MyClass::Controller/ ];
    package MyOtherClass;
    use MyClass;
    my @components = MyClass-&gt;components;</code></pre><h2>DESCRIPTION</h2>
<p>Similar to &quot;Module::Pluggable&quot; but instantiates plugins as soon as they're found, useful for code generators like &quot;Class::DBI::Loader&quot;.</p> <h3>OPTIONS</h3>
<p><i>name</i></p>
<p>Name for the exported method. Defaults to plugins.</p>
<p><i>require</i></p>
<p>If true, only require plugins.</p>
<p><i>callback</i></p>
<p>Codref to be called instead of the default instantiate callback.</p>
<p><i>search</i></p>
<p>Arrayref containing a list of namespaces to search for plugins. Defaults to the ::Plugin:: namespace of the calling class.</p> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Module::Pluggable</p>
