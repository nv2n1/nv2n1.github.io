---
title: "App::Info::Handler::Print(3)"
name: "app-info-handler-print"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-info-handler-print/"
description: "App::Info::Handler::Print – Print App::Info event messages"
---

<p>App::Info::Handler::Print – Print App::Info event messages</p> <h2>SYNOPSIS</h2>
<pre><code>  use App::Info::Category::FooApp;
  use App::Info::Handler::Print;
  my $stdout = App::Info::Handler::Print-&gt;new( fh =&gt; 'stdout' );
  my $app = App::Info::Category::FooApp-&gt;new( on_info =&gt; $stdout );
  # Or...
  my $app = App::Info::Category::FooApp-&gt;new( on_error =&gt; 'stderr' );</code></pre><h2>DESCRIPTION</h2>
<p>App::Info::Handler::Print objects handle App::Info events by printing their messages to a filehandle. This means that if you want event messages to print to a file or to a system filehandle, you can easily do it with this class. You'll find, however, that App::Info::Handler::Print is most effective for info and error events; unknown and prompt events are better handled by event handlers that know how to prompt users for data. See App::Info::Handler::Prompt for an example of that functionality.</p>
<p>Upon loading, App::Info::Handler::Print registers itself with App::Info::Handler, setting up a couple of strings that can be passed to an App::Info concrete subclass constructor. These strings are shortcuts that tell App::Info how to create the proper App::Info::Handler::Print object for handling events. The registered strings are:</p>
<dl> 
<dt>stdout</dt> 
<dd>Prints event messages to &quot;STDOUT&quot;.</dd> 
<dt>stderr</dt> 
<dd>Prints event messages to &quot;STDERR&quot;.</dd>
</dl>
<p>See the &quot;new()&quot; constructor below for how to have App::Info::Handler::Print print event messages to different filehandle.</p> <h2>INTERFACE</h2> <h3>Constructor</h3>
<p><i>new</i></p>

<pre>  my $stderr_handler = App::Info::Handler::Print-&gt;new;
  $stderr_handler = App::Info::Handler::Print-&gt;new( fh =&gt; 'stderr' );
  my $stdout_handler = App::Info::Handler::Print-&gt;new( fh =&gt; 'stdout' );
  my $fh = FileHandle-&gt;new($file);
  my $fh_handler = App::Info::Handler::Print-&gt;new( fh =&gt; $fh );
</pre>
<p>Constructs a new App::Info::Handler::Print and returns it. It can take a single parameterized argument, &quot;fh&quot;, which can be any one of the following values:</p>
<dl> 
<dt>stderr</dt> 
<dd>Constructs a App::Info::Handler::Print object that prints App::Info event messages to &quot;STDERR&quot;.</dd> 
<dt>stdout</dt> 
<dd>Constructs a App::Info::Handler::Print object that prints App::Info event messages to &quot;STDOUT&quot;.</dd> 
<dt>FileHandle</dt> 
 
<dt>GLOB</dt> 
<dd>Pass in a reference and App::Info::Handler::Print will assume that it's a filehandle reference that it can print to. Note that passing in something that can't be printed to will trigger an exception when App::Info::Handler::Print tries to print to it.</dd>
</dl>
<p>If the &quot;fh&quot; parameter is not passed, &quot;new()&quot; will default to creating an App::Info::Handler::Print object that prints App::Info event messages to &quot;STDOUT&quot;.</p>
<p><i>handler</i></p>
<p>This method is called by App::Info to print out the message from events.</p> <h2>SUPPORT</h2>
<p>This module is stored in an open GitHub repository &lt;http://github.com/theory/app-info/&gt;. Feel free to fork and contribute!</p>
<p>Please file bug reports via GitHub Issues &lt;http://github.com/theory/app-info/issues/&gt; or by sending mail to bug-App-Info@rt.cpan.org &lt;mailto:bug-App-Info@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>SEE ALSO</h2>
<p>App::Info documents the event handling interface.</p>
<p>App::Info::Handler::Carp handles events by passing their messages Carp module functions.</p>
<p>App::Info::Handler::Prompt offers event handling more appropriate for unknown and confirm events.</p>
<p>App::Info::Handler describes how to implement custom App::Info event handlers.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2002-2011, David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
