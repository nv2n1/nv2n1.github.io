---
title: "Mason::PluginBundle::Default(3)"
name: "mason-pluginbundle-default"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-pluginbundle-default/"
description: "Mason::PluginBundle::Default – Default plugins"
---

<p>Mason::PluginBundle::Default – Default plugins</p> <h2>DESCRIPTION</h2>
<p>Plugins in this bundle are always added by default, regardless of whether you pass a plugins list to &quot;Mason-&gt;new&quot;. You can use the '-' prefix to remove individual plugins or the whole bundle. e.g.</p>

<pre>    # Will get just the default plugins
    Mason-&gt;new(...);
    Mason-&gt;new(plugins =&gt; [], ...);
    # Will get the default plugins plus the 'Foo' plugin
    Mason-&gt;new(plugins =&gt; ['Foo'], ...);
    # Will get the default plugins except for 'DollarDot'
    Mason-&gt;new(plugins =&gt; ['-DollarDot'], ...);
    # Will get no plugins
    Mason-&gt;new(plugins =&gt; ['-Default'], ...);
</pre> <h2>INCLUDED PLUGINS</h2>
<dl> 
<dt>Defer</dt> 
 
<dt>DollarDot</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
