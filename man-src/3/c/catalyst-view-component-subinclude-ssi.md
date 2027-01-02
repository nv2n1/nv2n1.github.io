---
title: "Catalyst::View::Component::SubInclude::SSI(3)"
name: "catalyst-view-component-subinclude-ssi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-view-component-subinclude-ssi/"
description: "Catalyst::View::Component::SubInclude::SSI – Server Side Includes (SSI) plugin for C::V::Component::SubInclude"
---

<p>Catalyst::View::Component::SubInclude::SSI – Server Side Includes (SSI) plugin for C::V::Component::SubInclude</p> <h2>VERSION</h2>
<p>Version 0.10</p> <h2>SYNOPSIS</h2>
<p>In your view class:</p><pre><code>  package MyApp::View::TT;
  use Moose;
  extends 'Catalyst::View::TT';
  with 'Catalyst::View::Component::SubInclude';
  __PACKAGE__-&gt;config( subinclude_plugin =&gt; 'SSI' );</code></pre><p>Then, somewhere in your templates:</p><pre><code>  [% subinclude('/my/widget') %]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Catalyst::View::Component::SubInclude::SSI&quot; renders &quot;subinclude&quot; calls as Server Side Includes (SSI) include directives. This is a feature implemented by Apache (&lt;http://httpd.apache.org/&gt;), nginx (&lt;http://wiki.nginx.org/Main&gt;) and many other web servers which allows cache-efficient uses of includes.</p> <h2>METHODS</h2> <h3>&quot;generate_subinclude( $c, $path, @args )&quot;</h3>
<p>Note that $path should be the private action path - translation to the public path is handled internally. After translation, this will roughly translate to the following code:</p>

<pre>  my $url = $c-&gt;uri_for( $translated_path, @args )-&gt;path_query;
  return '&lt;!--#include virtual=&quot;$url&quot; --&gt;';
</pre>
<p>Notice that the stash will always be empty. This behavior could be configurable in the future through an additional switch - for now, this behavior guarantees a common interface for plugins.</p> <h2>SEE ALSO</h2>
<p>Catalyst::View::Component::SubInclude,</p> <h2>AUTHOR</h2>
<p>Vladimir Timofeev, &quot;&lt;vovkasm at gmail.com&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
