---
title: "Catalyst::View::Component::SubInclude::SubRequest(3)"
name: "catalyst-view-component-subinclude-subrequest"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-view-component-subinclude-subrequest/"
description: "Catalyst::View::Component::SubInclude::SubRequest – Sub-requests plugin for C::V::Component::SubInclude"
---

<p>Catalyst::View::Component::SubInclude::SubRequest – Sub-requests plugin for C::V::Component::SubInclude</p> <h2>VERSION</h2>
<p>Version 0.07_03</p> <h2>SYNOPSIS</h2>
<p>In your application class:</p><pre><code>  package MyApp;
  use Catalyst qw/
    ConfigLoader
    Static::Simple
    ...
    SubRequest
  /;</code></pre><p>In your view class:</p><pre><code>  package MyApp::View::TT;
  use Moose;
  extends 'Catalyst::View::TT';
  with 'Catalyst::View::Component::SubInclude';
  __PACKAGE__-&gt;config( subinclude_plugin =&gt; 'SubRequest' );</code></pre><p>Then, somewhere in your templates:</p><pre><code>  [% subinclude('/my/widget') %]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Catalyst::View::Component::SubInclude::SubRequest&quot; uses Catalyst sub-requests to render the subinclude contents.</p>
<p>It requires Catalyst::Plugin::SubRequest.</p> <h2>METHODS</h2> <h3>&quot;generate_subinclude( $c, $path, @args )&quot;</h3>
<p>This will make a sub-request call to the action specified by $path. Note that $path should be the private action path - translation to the public path is handled internally.</p>
<p>So, after path translation, the call will be (roughly) equivalent to:</p>

<pre>  $c-&gt;sub_request( $translated_path, {}, @args );
</pre>
<p>Notice that the stash will always be empty. This behavior could be configurable in the future through an additional switch - for now, this behavior guarantees a common interface for all plugins.</p> <h2>SEE ALSO</h2>
<p>Catalyst::View::Component::SubInclude, Catalyst::Plugin::SubRequest</p> <h2>AUTHOR</h2>
<p>Nilson Santos Figueiredo Junior, &quot;&lt;nilsonsfj at cpan.org&gt;&quot;</p> <h2>SPONSORSHIP</h2>
<p>Development sponsored by Ionzero LLC &lt;http://www.ionzero.com/&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2009 Nilson Santos Figueiredo Junior.</p>
<p>Copyright (C) 2009 Ionzero LLC.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
