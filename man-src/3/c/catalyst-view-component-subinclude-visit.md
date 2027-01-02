---
title: "Catalyst::View::Component::SubInclude::Visit(3)"
name: "catalyst-view-component-subinclude-visit"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-view-component-subinclude-visit/"
description: "Catalyst::View::Component::SubInclude::Visit – visit() plugin for C::V::Component::SubInclude"
---

<p>Catalyst::View::Component::SubInclude::Visit – visit() plugin for C::V::Component::SubInclude</p> <h2>VERSION</h2>
<p>Version 0.07_03</p> <h2>SYNOPSIS</h2>
<p>In your view class:</p><pre><code>  package MyApp::View::TT;
  use Moose;
  extends 'Catalyst::View::TT';
  with 'Catalyst::View::Component::SubInclude';
  __PACKAGE__-&gt;config( subinclude_plugin =&gt; 'Visit' );</code></pre><p>Then, somewhere in your templates:</p><pre><code>  [% subinclude('/my/widget') %]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Catalyst::View::Component::SubInclude::Visit&quot; uses &quot;$c-&gt;visit()&quot; to render subinclude contents.</p>
<p>This method is only supported when using Catalyst version 5.71000 or newer.</p>
<p><b>WARNING: As of Catalyst version 5.71000, this plugin doesn't work for chained</b> <b>actions with captured arguments</b>. Apparently, &quot;visit&quot; doesn't handle this type of actions yet.</p> <h2>METHODS</h2> <h3>&quot;generate_subinclude( $c, $path, @args )&quot;</h3>
<p>This is (roughly) equivalent to the following call:</p>

<pre>  $c-&gt;visit( $path, @args );
</pre>
<p>But it will handle all the nasty details such as localizing the stash, parameters and response body. This is necessary to keep behavior consistent with the other plugins.</p> <h2>SEE ALSO</h2>
<p>Catalyst::View::Component::SubInclude, Catalyst</p> <h2>AUTHOR</h2>
<p>Nilson Santos Figueiredo Junior, &quot;&lt;nilsonsfj at cpan.org&gt;&quot;</p> <h2>SPONSORSHIP</h2>
<p>Development sponsored by Ionzero LLC &lt;http://www.ionzero.com/&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2009 Nilson Santos Figueiredo Junior.</p>
<p>Copyright (C) 2009 Ionzero LLC.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
