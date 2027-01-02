---
title: "AnyEvent::FTP::Role::Event(3)"
name: "anyevent-ftp-role-event"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-ftp-role-event/"
description: "AnyEvent::FTP::Role::Event – Event interface for AnyEvent::FTP objects"
---

<p>AnyEvent::FTP::Role::Event – Event interface for AnyEvent::FTP objects</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<pre><code> package AnyEvent::FTP::Foo;
 
 use Moo;
 with 'AnyEvent::FTP::Role::Event';
 __PACKAGE__-&gt;define_events(qw( error good ));
 
 sub some_method
 {
   my($self) = @_;
 
   if($self-&gt;other_method)
   {
     $self-&gt;emit(good =&gt; 'paylod message');
   }
   else
   {
     $self-&gt;emit(error =&gt; 'something went wrong!');
   }
 }</code></pre><p>later on somewhere else</p><pre><code> use AnyEvent::FTP::Foo;
 
 my $foo = AnyEvent::FTP::Foo-&gt;new;
 $foo-&gt;on_good(sub {
   my($message) = @_;
   print "worked: $message";
 });
 $foo-&gt;on_error(sub {
   my($message) = @_;
   print "failed: $message";
 });
 
 $foo-&gt;some_method</code></pre><h2>DESCRIPTION</h2>
<p>This role provides a uniform even callback mechanism for classes in AnyEvent::FTP. You declare events by using the &quot;define_events&quot; method. Once declared you can use &quot;on_&quot;<i>event_name</i> to add a callback to a particular event and &quot;emit&quot; to trigger those callbacks.</p> <h2>METHODS</h2> <h3>define_events</h3>
<pre> __PACKAGE__-&gt;define_events( @list_of_event_names );
</pre>
<p>This is called within the class package to declare the event names for all events used by the class. It creates methods of the form &quot;on_&quot;<i>event_name</i> which can be used to add callbacks to events.</p> <h3>emit</h3>
<pre> $obj-&gt;emit($event_name, @arguments);
</pre>
<p>This calls the callbacks associated with the given $event_name. It will pass to that callback the given @arguments.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>AnyEvent::FTP</dd>
</dl> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
