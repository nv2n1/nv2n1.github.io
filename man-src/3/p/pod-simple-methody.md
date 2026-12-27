---
title: "Pod::Simple::Methody(3)"
name: "pod-simple-methody"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-simple-methody/"
description: "Pod::Simple::Methody – turn Pod::Simple events into method calls"
---

<p>Pod::Simple::Methody -- turn Pod::Simple events into method calls</p> <h2>SYNOPSIS</h2>
<pre><code> require 5;
 use strict;
 package SomePodFormatter;
 use base qw(Pod::Simple::Methody);
 sub handle_text {
   my($self, $text) = @_;
   ...
 }
 sub start_head1 {
   my($self, $attrs) = @_;
   ...
 }
 sub end_head1 {
   my($self) = @_;
   ...
 }</code></pre><p>...and start_/end_ methods for whatever other events you want to catch.</p><h2>DESCRIPTION</h2>
<p>This class is of interest to people writing Pod formatters based on Pod::Simple.</p>
<p>This class (which is very small -- read the source) overrides Pod::Simple's _handle_element_start, _handle_text, and _handle_element_end methods so that parser events are turned into method calls. (Otherwise, this is a subclass of Pod::Simple and inherits all its methods.)</p>
<p>You can use this class as the base class for a Pod formatter/processor.</p> <h2>METHOD CALLING</h2>
<p>When Pod::Simple sees a &quot;=head1 Hi there&quot;, for example, it basically does this:</p>

<pre>  $parser-&gt;_handle_element_start( &quot;head1&quot;, \%attributes );
  $parser-&gt;_handle_text( &quot;Hi there&quot; );
  $parser-&gt;_handle_element_end( &quot;head1&quot; );
</pre>
<p>But if you subclass Pod::Simple::Methody, it will instead do this when it sees a &quot;=head1 Hi there&quot;:</p>

<pre>  $parser-&gt;start_head1( \%attributes ) if $parser-&gt;can('start_head1');
  $parser-&gt;handle_text( &quot;Hi there&quot; )   if $parser-&gt;can('handle_text');
  $parser-&gt;end_head1()                 if $parser-&gt;can('end_head1');
</pre>
<p>If Pod::Simple sends an event where the element name has a dash, period, or colon, the corresponding method name will have a underscore in its place. For example, &quot;foo.bar:baz&quot; becomes start_foo_bar_baz and end_foo_bar_baz.</p>
<p>See the source for Pod::Simple::Text for an example of using this class.</p> <h2>SEE ALSO</h2>
<p>Pod::Simple, Pod::Simple::Subclassing</p> <h2>SUPPORT</h2>
<p>Questions or discussion about POD and Pod::Simple should be sent to the pod-people@perl.org mail list. Send an empty email to pod-people-subscribe@perl.org to subscribe.</p>
<p>This module is managed in an open GitHub repository, &lt;https://github.com/perl-pod/pod-simple/&gt;. Feel free to fork and contribute, or to clone &lt;https://github.com/perl-pod/pod-simple.git&gt; and send patches!</p>
<p>Patches against Pod::Simple are welcome. Please send bug reports to &lt;bug-pod-simple@rt.cpan.org&gt;.</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2002 Sean M. Burke.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Pod::Simple was created by Sean M. Burke &lt;sburke@cpan.org&gt;. But don't bother him, he's retired.</p>
<p>Pod::Simple is maintained by:</p>
<ul> <li>Allison Randal &quot;allison@perl.org&quot;</li> <li>Hans Dieter Pearcey &quot;hdp@cpan.org&quot;</li> <li>David E. Wheeler &quot;dwheeler@cpan.org&quot;</li>
</ul>
