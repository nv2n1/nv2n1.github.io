---
title: "Module::Starter::Plugin::ModuleStore(3)"
name: "module-starter-plugin-modulestore"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-starter-plugin-modulestore/"
description: "Module::Starter::Plugin::ModuleStore – store inline templates in modules"
---

<p>Module::Starter::Plugin::ModuleStore -- store inline templates in modules</p> <h2>VERSION</h2>
<p>version 0.144</p> <h2>SYNOPSIS</h2>
<pre><code> use Module::Starter qw(
   Module::Starter::Simple
   Module::Starter::Plugin::Template
   Module::Starter::Plugin::ModuleStore
   ...
 );
 Module::Starter-&gt;create_distro( ... );</code></pre><h2>DESCRIPTION</h2>
<p>This Module::Starter plugin is intended to be loaded after Module::Starter::Plugin::Template. It implements the &quot;templates&quot; method, required by the Template plugin. It works like InlineStore, but instead of loading a physical file, loads the DATA section of a Perl module.</p> <h2>METHODS</h2> <h3>&quot;templates&quot;</h3>
<p>This method reads in the template module (described above) and populates the object's &quot;templates&quot; attribute. The module template module is found by checking the MODULE_TEMPLATE_MODULE environment variable and then the &quot;template_module&quot; config option.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES, &quot;&lt;rjbs@cpan.org&gt;&quot;</p> <h2>Bugs</h2>
<p>Please report any bugs or feature requests to &quot;bug-module-starter-plugin-inlinestore@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004 Ricardo SIGNES, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
