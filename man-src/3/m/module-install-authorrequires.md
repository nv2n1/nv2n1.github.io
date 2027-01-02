---
title: "Module::Install::AuthorRequires(3)"
name: "module-install-authorrequires"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-authorrequires/"
description: "Module::Install::AuthorRequires – declare author-only dependencies"
---

<p>Module::Install::AuthorRequires – declare author-only dependencies</p> <h2>SYNOPSIS</h2>
<pre><code>    author_requires 'Some::Module';
    author_requires 'Another::Module' =&gt; '0.42';</code></pre><h2>DESCRIPTION</h2>
<p>Modules often have optional requirements, for example dependencies that are useful for (optional) tests, but not required for the module to work properly.</p>
<p>Usually you want all developers of a project to have these optional modules installed. However, simply telling everyone or printing diagnostic messages if optional dependencies are missing often isn't enough to make sure all authors have all optional modules installed.</p>
<p>&quot;Module::Install&quot; already has a way of detecting an author environment, so an easy way to achieve the above would be something like:</p>

<pre>    if ($Module::Install::AUTHOR) {
        requires 'Some::Module';
        requires 'Another::Module' =&gt; '0.42';
    }
</pre>
<p>Unfortunately, that'll also make the optional dependencies show up in the distributions &quot;META.yml&quot; file, which is obviously wrong, as they aren't actually hard requirements.</p>
<p>Working that around requires a considerable amount of non-trivial Makefile.PL hackery, or simply using this module's &quot;author_requires&quot; command.</p> <h2>COMMANDS</h2> <h3>author_requires</h3>
<pre>    author_requires $module;
    author_requires $module =&gt; $version;
</pre>
<p>This declares a hard dependency, that's only enforced in author environments and is not put in the generate &quot;META.yml&quot; file of the distribution.</p> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2009 Florian Ragwitz</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
