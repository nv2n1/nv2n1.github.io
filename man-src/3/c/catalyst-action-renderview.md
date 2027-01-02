---
title: "Catalyst::Action::RenderView(3)"
name: "catalyst-action-renderview"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-action-renderview/"
description: "Catalyst::Action::RenderView – Sensible default end action."
---

<p>Catalyst::Action::RenderView – Sensible default end action.</p> <h2>SYNOPSIS</h2>
<pre><code>    sub end : ActionClass('RenderView') {}</code></pre><h2>DESCRIPTION</h2>
<p>This action implements a sensible default end action, which will forward to the first available view, unless &quot;$c-&gt;res-&gt;status&quot; is a 3xx code (redirection, not modified, etc.), 204 (no content), or &quot;$c-&gt;res-&gt;body&quot; has already been set. It also allows you to pass &quot;dump_info=1&quot; to the url in order to force a debug screen, while in debug mode.</p>
<p>If you have more than one view, you can specify which one to use with the &quot;default_view&quot; config setting and the &quot;current_view&quot; and &quot;current_view_instance&quot; stash keys (see Catalyst's &quot;$c-&gt;view($name)&quot; method -- this module simply calls &quot;$c-&gt;view&quot; with no argument).</p> <h2>METHODS</h2> <h3>end</h3>
<p>The default &quot;end&quot; action. You can override this as required in your application class; normal inheritance applies.</p> <h2>INTERNAL METHODS</h2> <h3>execute</h3>
<p>Dispatches control to superclasses, then forwards to the default View.</p>
<p>See &quot;METHODS/action&quot; in Catalyst::Action.</p> <h2>SCRUBBING OUTPUT</h2>
<p>When you force debug with dump_info=1, RenderView is capable of removing classes from the objects in your stash. By default it will replace any DBIx::Class ResultSource objects with the class name, which cleans up the debug output considerably, but you can change what gets scrubbed by setting a list of classes in $c-&gt;config-&gt;{'Action::RenderView'}-&gt;{ignore_classes}. For instance:</p>

<pre>    $c-&gt;config-&gt;{'Action::RenderView'}-&gt;{ignore_classes} = [];
</pre>
<p>To disable the functionality. You can also set config-&gt;{'Action::RenderView'}-&gt;{scrubber_func} to change what it does with the classes. For instance, this will undef it instead of putting in the class name:</p>

<pre>    $c-&gt;config-&gt;{'Action::RenderView'}-&gt;{scrubber_func} = sub { undef $_ };
</pre> <h3>Deprecation notice</h3>
<p>This plugin used to be configured by setting &quot;$c-&gt;config-&gt;{debug}&quot;. That configuration key is still supported in this release, but is deprecated, please use the  'Action::RenderView'  namespace as shown above for configuration in new code.</p> <h2>EXTENDING</h2>
<p>To add something to an &quot;end&quot; action that is called before rendering, simply place it in the &quot;end&quot; method:</p>

<pre>    sub end : ActionClass('RenderView') {
        my ( $self, $c ) = @_;
        # do stuff here; the RenderView action is called afterwards
    }
</pre>
<p>To add things to an &quot;end&quot; action that are called <i>after</i> rendering, you can set it up like this:</p>

<pre>    sub render : ActionClass('RenderView') { }
    sub end : Private {
        my ( $self, $c ) = @_;
        $c-&gt;forward('render');
        # do stuff here
    }
</pre> <h2>AUTHORS</h2>
<ul> <li>Marcus Ramberg &lt;marcus@thefeed.no&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>CONTRIBUTOR</h2>
<p>Graham Knop &lt;haarg@haarg.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 - 2009 by Marcus Ramberg and Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
