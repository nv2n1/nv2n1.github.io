---
title: "MojoX::MIME::Types(3)"
name: "mojox-mime-types"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojox-mime-types/"
description: "MojoX::MIME::Types – MIME Types for Mojolicious"
---

<p>MojoX::MIME::Types – MIME Types for Mojolicious</p> <h2>INHERITANCE</h2>
<pre> MojoX::MIME::Types
   is a Mojo::Base
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use MojoX::MIME::Types;
  # set in Mojolicious as default
  $app-&gt;types(MojoX::MIME::Types-&gt;new);
  app-&gt;types(MojoX::MIME::Types-&gt;new);   # ::Lite
  # basic interface translated into pure MIME::Types
  $types-&gt;type(foo =&gt; 'text/foo');
  say $types-&gt;type('foo');</code></pre><h2>DESCRIPTION</h2>
<p>[Added to MIME::Types 2.07] This module is a drop-in replacement for Mojolicious::Types, but with a more correct handling plus a complete list of types... a huge list of types.</p>
<p>Some methods ignore information they receive: those parameters are accepted for compatibility with the Mojolicious::Types interface, but should not contain useful information.</p>
<p>Read the &quot;DETAILS&quot; below, about how to connect this module into Mojolicious and the differences you get.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Create the 'type' handler for Mojolicious. When you do not specify your own MIME::Type object (&quot;mime_types&quot;), it will be instantanted for you. You create one yourself when you would like to pass some parameter to the object constructor.  <pre> -Option    --Default
  mime_types  &lt;created internally&gt;
  types       undef
    </pre> </dd>
</dl> <dl> 
<dt>mime_types =&gt; MIME::Types-object</dt> 
<dd>Pass your own prepared MIME::Types object, when you need some instantiation parameters different from the defaults.</dd> 
<dt>types =&gt; HASH</dt> 
<dd>Ignored.</dd>
</dl> <p>» example:</p>

<pre>  $app-&gt;types(MojoX::MIME::Types-&gt;new);
  # when you need to pass options to MIME::Types-&gt;new
  my $mt    = MIME::Types-&gt;new(%opts);
  my $types = MojoX::MIME::Types-&gt;new(mime_types =&gt; $mt);
  $app-&gt;types($types);
</pre> <h3>Attributes</h3>
<dl> 
<dt>$obj-&gt;<b>mapping</b>( [\%table] )</dt> 
<dd>In Mojolicious::Types, this attribute exposes the internal administration of types, offering to change it with using a clean abstract interface. That interface mistake bites now we have more complex internals. <p><b>Avoid this method!</b> The returned HASH is expensive to construct, changes passed via %table are ignored: MIME::Types is very complete!</p> </dd> 
<dt>$obj-&gt;<b>mimeTypes</b>()</dt> 
<dd>Returns the internal mime types object.</dd>
</dl> <h3>Actions</h3>
<dl> 
<dt>$obj-&gt;<b>content_type</b>($controller, \%options)</dt> 
<dd>Set a content type on the controller when not yet set. The %options contains &quot;ext&quot; or &quot;file&quot; specify an file extension or file name which is used to derive the content type. Added and marked EXPERIMENTAL in Mojo 7.94.</dd> 
<dt>$obj-&gt;<b>detect</b>( $accept, [$prio] )</dt> 
<dd>Returns a list of filename extensions. The $accept header in HTTP can contain multiple types, with a priority indication ('q' attributes). The returned list contains a list with extensions, the extensions related to the highest priority type first. The $prio-flag is ignored. See <b>MIME::Types::httpAccept()</b>. <p>This <b>detect()</b> function is not the correct approach for the Accept header: the &quot;Accept&quot; may contain wildcards ('*') in types for globbing, which does not produce extensions. Better use <b>MIME::Types::httpAcceptBest()</b> or <b>MIME::Types::httpAcceptSelect()</b>.</p> <p>» example:</p>  <pre>  my $exts = $types-&gt;detect('application/json;q=9');
  my $exts = $types-&gt;detect('text/html, application/json;q=9');
    </pre> </dd> 
<dt>$obj-&gt;<b>file_type</b>($filename)</dt> 
<dd>Return the mime type for a filename. Added and marked EXPERIMENTAL in Mojo 7.94.</dd> 
<dt>$obj-&gt;<b>type</b>( $ext, [$type|\@types] )</dt> 
<dd>Returns the first type name for an extension $ext, unless you specify type names. <p>When a single $type or an ARRAY of @types are specified, the current object is returned. Nothing is done with the provided info.</p> </dd>
</dl> <h2>DETAILS</h2> <h3>Why?</h3>
<p>The Mojolicious::Types module has only very little knowledge about what is really needed to treat types correctly, and only contains a tiny list of extensions. MIME::Types tries to follow the standards very closely and contains all types found in various lists on internet.</p> <h3>How to use with Mojolicious</h3>
<p>Start your Mojo application like this:</p>

<pre>  package MyApp;
  use Mojo::Base 'Mojolicious';
  sub startup {
     my $self = shift;
     ...
     $self-&gt;types(MojoX::MIME::Types-&gt;new);
  }
</pre>
<p>If you have special options for <b>MIME::Types::new()</b>, then create your own MIME::Types object first:</p>

<pre>  my $mt    = MIME::Types-&gt;new(%opts);
  my $types = MojoX::MIME::Types-&gt;new(mime_types =&gt; $mt);
  $self-&gt;types($types);
</pre>
<p>In any case, you can reach the smart MIME::Types object later as</p>

<pre>  my $mt    = $app-&gt;types-&gt;mimeTypes;
  my $mime  = $mt-&gt;mimeTypeOf($filename);
</pre> <h3>How to use with Mojolicious::Lite</h3>
<p>The use in Mojolicious::Lite applications is only slightly different from above:</p>

<pre>  app-&gt;types(MojoX::MIME::Types-&gt;new);
  my $types = app-&gt;types;
</pre> <h3>Differences with Mojolicious::Types</h3>
<p>There are a few major difference with Mojolicious::Types:</p>
<ul> <li>the tables maintained by MIME::Types are complete. So: there shouldn't be a need to add your own types, not via types(), not via type(). All attempts to add types are ignored; better remove them from your code.</li> <li>This plugin understands the experimental flag 'x-' in types and handles casing issues.</li> <li>Updates to the internal hash via <b>types()</b> are simply ignored, because it is expensive to implement (and won't add something new).</li> <li>The <b>detect()</b> is implemented in a compatible way, but does not understand wildcards ('*'). You should use <b>MIME::Types::httpAcceptBest()</b> or <b>MIME::Types::httpAcceptSelect()</b> to replace this broken function.</li>
</ul> <h2>SEE ALSO</h2>
<p>This module is part of MIME-Types version 2.30, built on December 08, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 1999-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
