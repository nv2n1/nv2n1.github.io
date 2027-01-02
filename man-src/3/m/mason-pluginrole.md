---
title: "Mason::PluginRole(3)"
name: "mason-pluginrole"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-pluginrole/"
description: "Mason::PluginRole – Helper for defining Mason plugin roles"
---

<p>Mason::PluginRole – Helper for defining Mason plugin roles</p> <h2>SYNOPSIS</h2>
<pre><code>    # instead of use Moose::Role;
    use Mason::PluginRole;</code></pre><h2>DESCRIPTION</h2>
<p>A variant on Moose::Role that can be used in Mason plugin roles. Using this module is equivalent to</p>

<pre>    use Moose::Role;
    use Method::Signatures::Simple;
</pre> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
