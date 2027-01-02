---
title: "Dist::Zilla::Role::Plugin(3)"
name: "dist-zilla-role-plugin"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-role-plugin/"
description: "Dist::Zilla::Role::Plugin – something that gets plugged in to Dist::Zilla"
---

<p>Dist::Zilla::Role::Plugin – something that gets plugged in to Dist::Zilla</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>The Plugin role should be applied to all plugin classes. It provides a few key methods and attributes that all plugins will need.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>plugin_name</h3>
<p>The plugin name is generally determined when configuration is read.</p> <h3>zilla</h3>
<p>This attribute contains the Dist::Zilla object into which the plugin was plugged.</p> <h2>METHODS</h2> <h3>log</h3>
<p>The plugin's &quot;log&quot; method delegates to the Dist::Zilla object's &quot;log&quot; in Dist::Zilla method after including a bit of argument-munging.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
