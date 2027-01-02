---
title: "Catalyst::View::Component::SubInclude(3)"
name: "catalyst-view-component-subinclude"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-view-component-subinclude/"
description: "Catalyst::View::Component::SubInclude – Use subincludes in your Catalyst views"
---

<p>Catalyst::View::Component::SubInclude – Use subincludes in your Catalyst views</p> <h2>VERSION</h2>
<p>Version 0.10</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::View::TT;
  use Moose;
  extends 'Catalyst::View::TT';
  with 'Catalyst::View::Component::SubInclude';
  __PACKAGE__-&gt;config( subinclude_plugin =&gt; 'SubRequest' );</code></pre><p>Then, somewhere in your templates:</p><pre><code>  [% subinclude('/my/widget') %]
  [% subinclude_using('SubRequest', '/page/footer') %]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Catalyst::View::Component::SubInclude&quot; allows you to include content in your templates (or, more generally, somewhere in your view's &quot;render&quot; processing) which comes from another action in your application. It's implemented as a Moose::Role, so using Moose in your view is required.</p>
<p>Simply put, it's a way to include the output of a Catalyst sub-request somewhere in your page.</p>
<p>It's built in an extensible way so that you're free to use sub-requests, Varnish ESI (&lt;http://www.catalystframework.org/calendar/2008/17&gt;) or any other sub-include plugin you might want to implement.</p> <h2>STASH FUNCTIONS</h2>
<p>This component does its magic by exporting a &quot;subinclude&quot; coderef entry to the stash. This way, it's easily accessible by the templates (which is the most common use-case).</p> <h3>&quot;subinclude( $path, @args )&quot;</h3>
<p>This will render and return the body of the included resource (as specified by $path) using the default subinclude plugin.</p> <h3>&quot;subinclude_using( $plugin, $path, @args )&quot;</h3>
<p>This will render and return the body of the included resource (as specified by $path) using the specified subinclude plugin.</p>
<p>The &quot;subinclude&quot; function above is implemented basically as a shortcut which calls this function using the default plugin as the first parameter.</p> <h2>SUBINCLUDE PLUGINS</h2>
<p>The module comes with two subinclude plugins: SubRequest, Visit and ESI.</p>
<p>By default, the &quot;SubRequest&quot; plugin will be used. This can be changed in the view's configuration options (either in the config file or in the view module itself).</p>
<p>Configuration file example:</p>

<pre>  &lt;View::TT&gt;
      subinclude_plugin   ESI
  &lt;/View::TT&gt;
</pre> <h3>&quot;set_subinclude_plugin( $plugin )&quot;</h3>
<p>This method changes the current active subinclude plugin in runtime. It expects the plugin suffix (e.g. &quot;ESI&quot; or &quot;SubRequest&quot;) or a fully-qualified class name in the &quot;Catalyst::View::Component::SubInclude&quot; namespace.</p> <h3>Writing plugins</h3>
<p>If writing your own plugin, keep in kind plugins are required to implement a class method &quot;generate_subinclude&quot; with the following signature:</p>

<pre>  sub generate_subinclude {
      my ($class, $c, @args) = @_;
  }
</pre>
<p>The default plugin is stored in the &quot;subinclude_plugin&quot; which can be changed in runtime. It expects a fully qualified class name.</p> <h2>SEE ALSO</h2>
<p>Catalyst::Plugin::SubRequest, Moose::Role, Moose, &lt;http://www.catalystframework.org/calendar/2008/17&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-catalyst-view-component-subinclude at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Catalyst-View-Component-SubInclude&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>AUTHOR</h2>
<p>Nilson Santos Figueiredo Junior, &quot;&lt;nilsonsfj at cpan.org&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<p>Tomas Doran (t0m) &quot;&lt;bobtfish@bobtfish.net&quot;.</p>
<p>Vladimir Timofeev, &quot;&lt;vovkasm at gmail.com&gt;&quot;.</p>
<p>Wallace Reis (wreis) &quot;&lt;wreis@cpan.org&gt;&quot;.</p> <h2>SPONSORSHIP</h2>
<p>Development sponsored by Ionzero LLC &lt;http://www.ionzero.com/&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2010 Nilson Santos Figueiredo Junior and the above contributors.</p>
<p>Copyright (C) 2009 Nilson Santos Figueiredo Junior.</p>
<p>Copyright (C) 2009 Ionzero LLC.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
