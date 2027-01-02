---
title: "App::Info::Handler::Prompt(3)"
name: "app-info-handler-prompt"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-info-handler-prompt/"
description: "App::Info::Handler::Prompt – Prompting App::Info event handler"
---

<p>App::Info::Handler::Prompt – Prompting App::Info event handler</p> <h2>SYNOPSIS</h2>
<pre><code>  use App::Info::Category::FooApp;
  use App::Info::Handler::Print;
  my $prompter = App::Info::Handler::Print-&gt;new;
  my $app = App::Info::Category::FooApp-&gt;new( on_unknown =&gt; $prompter );
  # Or...
  my $app = App::Info::Category::FooApp-&gt;new( on_confirm =&gt; 'prompt' );</code></pre><h2>DESCRIPTION</h2>
<p>App::Info::Handler::Prompt objects handle App::Info events by printing their messages to &quot;STDOUT&quot; and then accepting a new value from &quot;STDIN&quot;. The new value is validated by any callback supplied by the App::Info concrete subclass that triggered the event. If the value is valid, App::Info::Handler::Prompt assigns the new value to the event request. If it isn't it prints the error message associated with the event request, and then prompts for the data again.</p>
<p>Although designed with unknown and confirm events in mind, App::Info::Handler::Prompt handles info and error events as well. It will simply print info event messages to &quot;STDOUT&quot; and print error event messages to &quot;STDERR&quot;. For more interesting info and error event handling, see App::Info::Handler::Print and App::Info::Handler::Carp.</p>
<p>Upon loading, App::Info::Handler::Print registers itself with App::Info::Handler, setting up a single string, &quot;prompt&quot;, that can be passed to an App::Info concrete subclass constructor. This string is a shortcut that tells App::Info how to create an App::Info::Handler::Print object for handling events.</p> <h2>INTERFACE</h2> <h3>Constructor</h3>
<p><i>new</i></p>

<pre>  my $prompter = App::Info::Handler::Prompt-&gt;new;
</pre>
<p>Constructs a new App::Info::Handler::Prompt object and returns it. No special arguments are required.</p> <h2>SUPPORT</h2>
<p>This module is stored in an open GitHub repository &lt;http://github.com/theory/app-info/&gt;. Feel free to fork and contribute!</p>
<p>Please file bug reports via GitHub Issues &lt;http://github.com/theory/app-info/issues/&gt; or by sending mail to bug-App-Info@rt.cpan.org &lt;mailto:bug-App-Info@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>SEE ALSO</h2>
<p>App::Info documents the event handling interface.</p>
<p>App::Info::Handler::Carp handles events by passing their messages Carp module functions.</p>
<p>App::Info::Handler::Print handles events by printing their messages to a file handle.</p>
<p>App::Info::Handler describes how to implement custom App::Info event handlers.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2002-2011, David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
