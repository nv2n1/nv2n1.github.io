---
title: "Template::Provider::Mojo(3)"
name: "template-provider-mojo"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-provider-mojo/"
description: "Template::Provider::Mojo – Use Mojolicious to provide templates"
---

<p>Template::Provider::Mojo – Use Mojolicious to provide templates</p> <h2>SYNOPSIS</h2>
<pre><code> my $app = Mojolicious-&gt;new;
 $provider = Template::Provider::Mojo-&gt;new({MOJO_RENDERER =&gt; $app-&gt;renderer});
 
 ($template, $error) = $provider-&gt;fetch($name);</code></pre><h2>DESCRIPTION</h2>
<p>Template::Provider::Mojo is a Template::Provider subclass that uses a Mojolicious::Renderer instance to resolve template names. This means that &quot;paths&quot; in Mojolicious::Renderer will be searched for file-based templates, and &quot;classes&quot; in Mojolicious::Renderer will be searched for DATA templates. The &quot;ENCODING&quot; configuration setting will be initialized to &quot;encoding&quot; in Mojolicious::Renderer if unset.</p> <h2>METHODS</h2>
<p>Template::Provider::Mojo inherits all methods from Template::Provider and implements the following new ones.</p> <h3>fetch</h3>
<p>Returns a compiled template for the name specified. See &quot;fetch($name)&quot; in Template::Provider for usage details.</p> <h3>load</h3>
<p>Loads a template without parsing or compiling it. This is used by the INSERT directive.</p> <h2>BUGS</h2>
<p>Report any issues on the public bugtracker.</p> <h2>AUTHOR</h2>
<p>Dan Book &lt;dbook@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by Dan Book.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre> <h2>SEE ALSO</h2>
<p>Template, Mojolicious::Renderer, Mojolicious::Plugin::TemplateToolkit</p>
