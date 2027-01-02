---
title: "Dancer2::Core::Role::HasConfig(3)"
name: "dancer2-core-role-hasconfig"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-role-hasconfig/"
description: "Dancer2::Core::Role::HasConfig – Role that represents the config of Dancer2 App"
---

<p>Dancer2::Core::Role::HasConfig – Role that represents the config of Dancer2 App</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>This role provides a &quot;config&quot; attribute that is used to read the configuration. When accessing the first time, it calls method _build_config() which must be implemented by the using class. This method should return the whole config which has been created by executing one or more <b>ConfigReader</b> packages.</p>
<p>Also provides a setting() method which is supposed to be used by externals to read/write config entries.</p> <h2>ATTRIBUTES</h2> <h3>config</h3>
<p>Returns the whole configuration.</p> <h2>METHODS</h2> <h3>settings</h3>
<p>Alias for config. Equivalent to &lt;&lt;$object-&gt;config&gt;&gt;.</p> <h3>setting</h3>
<p>Get or set an element from the configuration.</p> <h3>has_setting</h3>
<p>Verifies that a key exists in the configuration.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
