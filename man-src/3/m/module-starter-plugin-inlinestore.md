---
title: "Module::Starter::Plugin::InlineStore(3)"
name: "module-starter-plugin-inlinestore"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-starter-plugin-inlinestore/"
description: "Module::Starter::Plugin::InlineStore – inline module template files"
---

<p>Module::Starter::Plugin::InlineStore -- inline module template files</p> <h2>VERSION</h2>
<p>version 0.144</p> <h2>SYNOPSIS</h2>
<pre><code> use Module::Starter qw(
   Module::Starter::Simple
   Module::Starter::Plugin::Template
   Module::Starter::Plugin::InlineStore
   ...
 );
 Module::Starter-&gt;create_distro( ... );</code></pre><h2>DESCRIPTION</h2>
<p>This Module::Starter plugin is intended to be loaded after Module::Starter::Plugin::Template. It implements the &quot;templates&quot; method, required by the Template plugin. The &quot;InlineStore&quot; plugin stores all the required templates in a single file, delimited with filenames between triple-underscores. In other words, a very simple template file might look like this:</p>

<pre> ___Module.pm___
 package {modulename};
 1;
 ___Makefile.PL___
 die &quot;lousy template&quot;
</pre>
<p>Originally, this module was to use Inline::Files, or at least standard double-underscore indication of file names, but it's just simpler this way. Patches welcome.</p> <h2>METHODS</h2> <h3>&quot;templates&quot;</h3>
<p>This method reads in the template file (described above) and populates the object's &quot;templates&quot; attribute. The module template file is found by checking the MODULE_TEMPLATE_FILE environment variable and then the &quot;template_file&quot; config option.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES, &quot;&lt;rjbs@cpan.org&gt;&quot;</p> <h2>Bugs</h2>
<p>Please report any bugs or feature requests to &quot;bug-module-starter-plugin-inlinestore@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004 Ricardo SIGNES, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
