---
title: "Mojolicious::Plugin::TemplateToolkit(3)"
name: "mojolicious-plugin-templatetoolkit"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-templatetoolkit/"
description: "Mojolicious::Plugin::TemplateToolkit – Template Toolkit renderer plugin for Mojolicious"
---

<p>Mojolicious::Plugin::TemplateToolkit – Template Toolkit renderer plugin for Mojolicious</p> <h2>SYNOPSIS</h2>
<pre><code> # Mojolicious
 $app-&gt;plugin('TemplateToolkit');
 $app-&gt;plugin(TemplateToolkit =&gt; {name =&gt; 'foo'});
 $app-&gt;plugin(TemplateToolkit =&gt; {template =&gt; {INTERPOLATE =&gt; 1}});
 
 # Mojolicious::Lite
 plugin 'TemplateToolkit';
 plugin TemplateToolkit =&gt; {name =&gt; 'foo'};
 plugin TemplateToolkit =&gt; {template =&gt; {INTERPOLATE =&gt; 1}});
 
 # Set as default handler
 $app-&gt;renderer-&gt;default_handler('tt2');
 
 # Render without setting as default handler
 $c-&gt;render(template =&gt; 'bar', handler =&gt; 'tt2');</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::TemplateToolkit is a renderer for &quot;tt2&quot; or &quot;Template Toolkit&quot; templates. See Template and Template::Manual for details on the &quot;Template Toolkit&quot; format, and Mojolicious::Guides::Rendering for general information on rendering in Mojolicious.</p>
<p>Along with template files, inline and data section templates can be rendered in the standard Mojolicious fashion. Template files and data sections will be retrieved using Mojolicious::Renderer via Template::Provider::Mojo for both direct rendering and directives such as &quot;INCLUDE&quot;. This means that instead of specifying INCLUDE_PATH, you should set &quot;paths&quot; in Mojolicious::Renderer to the appropriate paths.</p>

<pre> $app-&gt;renderer-&gt;paths(['/path/to/templates']);
 push @{$app-&gt;renderer-&gt;paths}, '/path/to/more/templates';
</pre>
<p>Mojolicious stash values will be exposed directly as variables in the templates, and the current controller object will be available as &quot;c&quot; or &quot;self&quot;, similar to Mojolicious::Plugin::EPRenderer.</p>
<p>Helper methods can be called on the controller object as normal, as well as on a proxy object available as &quot;h&quot;. The proxy object was previously needed for efficiency as the controller object used &quot;AUTOLOAD&quot; to call helper methods, but since Mojolicious 8.04 the controller object uses a more efficient mechanism and the proxy object is no longer needed. See Mojolicious::Plugin::DefaultHelpers and Mojolicious::Plugin::TagHelpers for a list of all built-in helper methods.</p>
<p>Accessing helper methods directly as variables, rather than via the controller or proxy object, is deprecated and may be removed in a future release.</p>

<pre> $c-&gt;stash(description =&gt; 'template engine');
 $c-&gt;stash(engines =&gt; [qw(Template::Toolkit Text::Template)]);
 
 [% FOREACH engine IN engines %]
   [% engine %] is a [% description %].
 [% END %]
 
 [% c.link_to('Template Toolkit', 'http://www.template-toolkit.org') %]
 
 [% c.param('foo') %]
</pre> <h2>OPTIONS</h2>
<p>Mojolicious::Plugin::TemplateToolkit supports the following options.</p> <h3>name</h3>
<pre> # Mojolicious::Lite
 plugin TemplateToolkit =&gt; {name =&gt; 'foo'};
</pre>
<p>Handler name, defaults to &quot;tt2&quot;.</p> <h3>template</h3>
<pre> # Mojolicious::Lite
 plugin TemplateToolkit =&gt; {template =&gt; {INTERPOLATE =&gt; 1}};
</pre>
<p>Configuration values passed to Template object used to render templates. Note that Template::Provider::Mojo will use &quot;paths&quot; in Mojolicious::Renderer to find templates, not INCLUDE_PATH specified here.</p> <h2>METHODS</h2>
<p>Mojolicious::Plugin::TemplateToolkit inherits all methods from Mojolicious::Plugin and implements the following new ones.</p> <h3>register</h3>
<pre> $plugin-&gt;register(Mojolicious-&gt;new);
 $plugin-&gt;register(Mojolicious-&gt;new, {name =&gt; 'foo'});
</pre>
<p>Register renderer in Mojolicious application.</p> <h2>BUGS</h2>
<p>Report any issues on the public bugtracker.</p> <h2>AUTHOR</h2>
<p>Dan Book &lt;dbook@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by Dan Book.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious::Renderer, Template, Template::Provider::Mojo</p>
