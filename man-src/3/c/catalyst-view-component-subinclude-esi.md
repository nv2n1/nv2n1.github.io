---
title: "Catalyst::View::Component::SubInclude::ESI(3)"
name: "catalyst-view-component-subinclude-esi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-view-component-subinclude-esi/"
description: "Catalyst::View::Component::SubInclude::ESI – Edge Side Includes (ESI) plugin for C::V::Component::SubInclude"
---

<p>Catalyst::View::Component::SubInclude::ESI – Edge Side Includes (ESI) plugin for C::V::Component::SubInclude</p> <h2>VERSION</h2>
<p>Version 0.07_03</p> <h2>SYNOPSIS</h2>
<p>In your view class:</p><pre><code>  package MyApp::View::TT;
  use Moose;
  extends 'Catalyst::View::TT';
  with 'Catalyst::View::Component::SubInclude';
  __PACKAGE__-&gt;config( subinclude_plugin =&gt; 'ESI' );</code></pre><p>Then, somewhere in your templates:</p><pre><code>  [% subinclude('/my/widget') %]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Catalyst::View::Component::SubInclude::ESI&quot; renders &quot;subinclude&quot; calls as Edge Side Includes (ESI) include directives. This is a feature implemented by Varnish (&lt;http://varnish.projects.linpro.no/&gt;) which allows cache-efficient uses of includes.</p> <h2>METHODS</h2> <h3>&quot;generate_subinclude( $c, $path, @args )&quot;</h3>
<p>Note that $path should be the private action path - translation to the public path is handled internally. After translation, this will roughly translate to the following code:</p>

<pre>  my $url = $c-&gt;uri_for( $translated_path, @args )-&gt;path_query;
  return '&lt;!--esi &lt;esi:include src=&quot;$url&quot; /&gt; --&gt;';
</pre>
<p>Notice that the stash will always be empty. This behavior could be configurable in the future through an additional switch - for now, this behavior guarantees a common interface for plugins.</p> <h2>SEE ALSO</h2>
<p>Catalyst::View::Component::SubInclude, &lt;http://www.catalystframework.org/calendar/2008/17&gt;, &lt;http://varnish.projects.linpro.no/&gt;</p> <h2>AUTHOR</h2>
<p>Nilson Santos Figueiredo Junior, &quot;&lt;nilsonsfj at cpan.org&gt;&quot;</p> <h2>SPONSORSHIP</h2>
<p>Development sponsored by Ionzero LLC &lt;http://www.ionzero.com/&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2009 Nilson Santos Figueiredo Junior.</p>
<p>Copyright (C) 2009 Ionzero LLC.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
