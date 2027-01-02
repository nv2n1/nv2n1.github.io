---
title: "Class::Adapter::Builder(3)"
name: "class-adapter-builder"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-adapter-builder/"
description: "Class::Adapter::Builder – Generate Class::Adapter classes"
---

<p>Class::Adapter::Builder – Generate Class::Adapter classes</p> <h2>VERSION</h2>
<p>version 1.09</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Adapter;
  
  use strict;
  use Class::Adapter::Builder
      ISA     =&gt; 'Specific::API',
      METHODS =&gt; [ qw{foo bar baz} ],
      method  =&gt; 'different_method';
  
  1;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Class::Adapter::Builder&quot; is another mechanism for letting you create <i>Adapter</i> classes of your own.</p>
<p>It is intended to act as a toolkit for generating the guts of many varied and different types of <i>Adapter</i> classes.</p>
<p>For a simple base class you can inherit from and change a specific method, see Class::Adapter::Clear.</p> <h3>The Pragma Interface</h3>
<p>The most common method for defining <i>Adapter</i> classes, as shown in the synopsis, is the pragma interface.</p>
<p>This consists of a set of key/value pairs provided when you load the module.</p>

<pre>  # The format for building Adapter classes
  use Class::Adapter::Builder PARAM =&gt; VALUE, ...
</pre>
<dl> 
<dt>ISA</dt> 
<dd>The &quot;ISA&quot; param is provided as either a single value, or a reference to an &quot;ARRAY&quot; containing is list of classes. <p>Normally this is just a straight list of classes. However, if the value for &quot;ISA&quot; is set to '_OBJECT_' the object will identify itself as whatever is contained in it when the &quot;-&gt;isa&quot; and &quot;-&gt;can&quot; method are called on it.</p> </dd> 
<dt>NEW</dt> 
<dd>Normally, you need to create your &quot;Class::Adapter&quot; objects separately:  <pre>  # Create the object
  my $query = CGI-&gt;new( 'param1', 'param2' );
  
  # Create the Decorator
  my $object = My::Adapter-&gt;new( $query );
    </pre> <p>If you provide a class name as the &quot;NEW&quot; param, the Decorator will do this for you, passing on any constructor arguments.</p>  <pre>  # Assume we provided the following
  # NEW =&gt; 'CGI',
  
  # We can now do the above in one step
  my $object = My::Adapter-&gt;new( 'param1', 'param2' );
    </pre> </dd> 
<dt>AUTOLOAD</dt> 
<dd>By default, a &quot;Class::Adapter&quot; does not pass on any methods, with the methods to be passed on specified explicitly with the 'METHODS' param. <p>By setting &quot;AUTOLOAD&quot; to true, the &quot;Adapter&quot; will be given the standard &quot;AUTOLOAD&quot; function to to pass through all unspecified methods to the parent object.</p> <p>By default the AUTOLOAD will pass through any and all calls, including calls to private methods.</p> <p>If the AUTOLOAD is specifically set to 'PUBLIC', the AUTOLOAD setting will ONLY apply to public methods, and any private methods will not be passed through.</p> </dd> 
<dt>METHODS</dt> 
<dd>The &quot;METHODS&quot; param is provided as a reference to an array of all the methods that are to be passed through to the parent object as is.</dd>
</dl>
<p>Any params other than the ones specified above are taken as translated methods.</p>

<pre>  # If you provide the following
  # foo =&gt; bar
  
  # It the following are equivalent
  $decorator-&gt;foo;
  $decorator-&gt;_OBJECT_-&gt;bar;
</pre>
<p>This capability is provided primarily because in Perl one of the main situations in which you hit the limits of Perl's inheritance model is when your class needs to inherit from multiple different classes that containing clashing methods.</p>
<p>For example:</p>

<pre>  # If your class is like this
  package Foo;
  
  use base 'This', 'That';
  
  1;
</pre>
<p>If both &quot;This-&gt;method&quot; exists and &quot;That-&gt;method&quot; exists, and both mean different things, then &quot;Foo-&gt;method&quot; becomes ambiguous.</p>
<p>A &quot;Class::Adapter&quot; could be used to wrap your &quot;Foo&quot; object, with the &quot;Class::Adapter&quot; becoming the &quot;That&quot; sub-class, and passing &quot;$decorator-&gt;method&quot; through to &quot;$object-&gt;that_method&quot;.</p> <h2>METHODS</h2>
<p>Yes, &quot;Class::Adapter::Builder&quot; has public methods and later on you will be able to access them directly, but for now they are remaining undocumented, so that I can shuffle things around for another few versions.</p>
<p>Just stick to the pragma interface for now.</p> <h2>SEE ALSO</h2>
<p>Class::Adapter, Class::Adapter::Clear</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Class-Adapter&gt; (or bug-Class-Adapter@rt.cpan.org &lt;mailto:bug-Class-Adapter@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2005 by Adam Kennedy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
