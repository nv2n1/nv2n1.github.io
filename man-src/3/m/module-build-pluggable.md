---
title: "Module::Build::Pluggable(3)"
name: "module-build-pluggable"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-build-pluggable/"
description: "Module::Build::Pluggable – Module::Build meets plugins"
---

<p>Module::Build::Pluggable – Module::Build meets plugins</p> <h2>SYNOPSIS</h2>
<pre><code>    use Module::Build::Pluggable (
        'Repository',
        'ReadmeMarkdownFromPod',
        'PPPort',
    );
    my $builder = Module::Build::Pluggable-&gt;new(
        ... # normal M::B args
    );
    $builder-&gt;create_build_script();</code></pre><h2>DESCRIPTION</h2>
<p>Module::Build::Pluggable adds pluggability for Module::Build.</p> <h2>HOW CAN I WRITE MY OWN PLUGIN?</h2>
<p>Module::Build::Pluggable call <b>HOOK_prepare</b> on preparing arguments for &quot;Module::Build-&gt;new&quot;, <b>HOOK_configure</b> on configuration step, and <b>HOOK_build</b> on build step.</p>
<p>That's all.</p>
<p>And if you want a help, you can use Module::Build::Pluggable::Base as base class.</p> <h2>AUTHOR</h2>
<p>Tokuhiro Matsuno &lt;tokuhirom AAJKLFJEF@ GMAIL COM&gt;</p> <h2>SEE ALSO</h2>
<p>This module built on Module::Build.</p> <h2>LICENSE</h2>
<p>Copyright (C) Tokuhiro Matsuno</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
