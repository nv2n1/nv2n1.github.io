---
title: "Alien::Build::Plugin(3)"
name: "alien-build-plugin"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-plugin/"
description: "Alien::Build::Plugin – Plugin base class for Alien::Build"
---

<p>Alien::Build::Plugin – Plugin base class for Alien::Build</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<p>Create your plugin:</p><pre><code> package Alien::Build::Plugin::Type::MyPlugin;
 
 use Alien::Build::Plugin;
 use Carp ();
 
 has prop1 =&gt; 'default value';
 has prop2 =&gt; sub { 'default value' };
 has prop3 =&gt; sub { Carp::croak 'prop3 is a required property' };
 
 sub init
 {
   my($self, $meta) = @_;
 
   my $prop1 = $self-&gt;prop1;
   my $prop2 = $self-&gt;prop2;
   my $prop3 = $self-&gt;prop3;
 
   $meta-&gt;register_hook(sub {
     build =&gt; [ '%{make}', '%{make} install' ],
   });
 }</code></pre><p>From your alienfile</p><pre><code> use alienfile;
 plugin 'Type::MyPlugin' =&gt; (
   prop2 =&gt; 'different value',
   prop3 =&gt; 'need to provide since it is required',
 );</code></pre><h2>DESCRIPTION</h2>
<p>This document describes the Alien::Build plugin base class. For details on how to write a plugin, see Alien::Build::Manual::PluginAuthor.</p>
<p>Listed are some common types of plugins:</p>
<dl> 
<dt>Alien::Build::Plugin::Build</dt> 
<dd>Tools for building.</dd> 
<dt>Alien::Build::Plugin::Core</dt> 
<dd>Tools already included.</dd> 
<dt>Alien::Build::Plugin::Decode</dt> 
<dd>Normally use Download plugins which will pick the correct Decode plugins.</dd> 
<dt>Alien::Build::Plugin::Digest</dt> 
<dd>Tools for checking cryptographic signatures during a &quot;share&quot; install.</dd> 
<dt>Alien::Build::Plugin::Download</dt> 
<dd>Methods for retrieving from the internet.</dd> 
<dt>Alien::Build::Plugin::Extract</dt> 
<dd>Extract from archives that have been downloaded.</dd> 
<dt>Alien::Build::Plugin::Fetch</dt> 
<dd>Normally use Download plugins which will pick the correct Fetch plugins.</dd> 
<dt>Alien::Build::Plugin::Gather</dt> 
<dd>Plugins that modify or enhance the gather step.</dd> 
<dt>Alien::Build::Plugin::PkgConfig</dt> 
<dd>Plugins that work with &quot;pkg-config&quot; or libraries that provide the same functionality.</dd> 
<dt>Alien::Build::Plugin::Prefer</dt> 
<dd>Normally use Download plugins which will pick the correct Prefer plugins.</dd> 
<dt>Alien::Build::Plugin::Probe</dt> 
<dd>Look for packages already installed on the system.</dd> 
<dt>Alien::Build::Plugin::Probe</dt> 
<dd>Plugins useful for unit testing Alien::Build itself, or plugins for it.</dd>
</dl> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> my $plugin = Alien::Build::Plugin-&gt;new(%props);
</pre> <h3>PROPERTIES</h3> <h3>instance_id</h3>
<pre> my $id = $plugin-&gt;instance_id;
</pre>
<p>Returns an instance id for the plugin. This is computed from the class and arguments that are passed into the plugin constructor, so technically two instances with the exact same arguments will have the same instance id, but in practice you should never have two instances with the exact same arguments.</p> <h2>METHODS</h2> <h3>init</h3>
<pre> $plugin-&gt;init($ab_class-&gt;meta); # $ab is an Alien::Build class name
</pre>
<p>You provide the implementation for this. The intent is to register hooks and set meta properties on the Alien::Build class.</p> <h3>has</h3>
<pre> has $prop_name;
 has $prop_name =&gt; $default;
</pre>
<p>Specifies a property of the plugin. You may provide a default value as either a string scalar, or a code reference. The code reference will be called to compute the default value, and if you want the default to be a list or hash reference, this is how you want to do it:</p>

<pre> has foo =&gt; sub { [1,2,3] };
</pre> <h3>meta</h3>
<pre> my $meta = $plugin-&gt;meta;
</pre>
<p>Returns the plugin meta object.</p> <h2>SEE ALSO</h2>
<p>Alien::Build, alienfile, Alien::Build::Manual::PluginAuthor</p> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Diab Jerius (DJERIUS)</p>
<p>Roy Storey (KIWIROY)</p>
<p>Ilya Pavlov</p>
<p>David Mertens (run4flat)</p>
<p>Mark Nunberg (mordy, mnunberg)</p>
<p>Christian Walde (Mithaldu)</p>
<p>Brian Wightman (MidLifeXis)</p>
<p>Zaki Mughal (zmughal)</p>
<p>mohawk (mohawk2, ETJ)</p>
<p>Vikas N Kumar (vikasnkumar)</p>
<p>Flavio Poletti (polettix)</p>
<p>Salvador Fandiño (salva)</p>
<p>Gianni Ceccarelli (dakkar)</p>
<p>Pavel Shaydo (zwon, trinitum)</p>
<p>Kang-min Liu (劉康民, gugod)</p>
<p>Nicholas Shipp (nshp)</p>
<p>Juan Julián Merelo Guervós (JJ)</p>
<p>Joel Berger (JBERGER)</p>
<p>Petr Písař (ppisar)</p>
<p>Lance Wicks (LANCEW)</p>
<p>Ahmad Fatoum (a3f, ATHREEF)</p>
<p>José Joaquín Atria (JJATRIA)</p>
<p>Duke Leto (LETO)</p>
<p>Shoichi Kaji (SKAJI)</p>
<p>Shawn Laffan (SLAFFAN)</p>
<p>Paul Evans (leonerd, PEVANS)</p>
<p>Håkon Hægland (hakonhagland, HAKONH)</p>
<p>nick nauwelaerts (INPHOBIA)</p>
<p>Florian Weimer</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
