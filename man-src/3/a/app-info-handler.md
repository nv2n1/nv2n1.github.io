---
title: "App::Info::Handler(3)"
name: "app-info-handler"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-info-handler/"
description: "App::Info::Handler – App::Info event handler base class"
---

<p>App::Info::Handler – App::Info event handler base class</p> <h2>SYNOPSIS</h2>
<pre><code>  use App::Info::Category::FooApp;
  use App::Info::Handler;
  my $app = App::Info::Category::FooApp-&gt;new( on_info =&gt; ['default'] );</code></pre><h2>DESCRIPTION</h2>
<p>This class defines the interface for subclasses that wish to handle events triggered by App::Info concrete subclasses. The different types of events triggered by App::Info can all be handled by App::Info::Handler (indeed, by default they're all handled by a single App::Info::Handler object), and App::Info::Handler subclasses may be designed to handle whatever events they wish.</p>
<p>If you're interested in <i>using</i> an App::Info event handler, this is probably not the class you should look at, since all it does is define a simple handler that does nothing with an event. Look to the App::Info::Handler subclasses included in this distribution to do more interesting things with App::Info events.</p>
<p>If, on the other hand, you're interested in implementing your own event handlers, read on!</p> <h2>INTERFACE</h2>
<p>This section documents the public interface of App::Info::Handler.</p> <h3>Class Method</h3>
<p><i>register_handler</i></p>

<pre>  App::Info::Handler-&gt;register_handler( $key =&gt; $code_ref );
</pre>
<p>This class method may be used by App::Info::Handler subclasses to register themselves with App::Info::Handler. Multiple registrations are supported. The idea is that a subclass can define different functionality by specifying different strings that represent different modes of constructing an App::Info::Handler subclass object. The keys are case-sensitive, and should be unique across App::Info::Handler subclasses so that many subclasses can be loaded and used separately. If the $key is already registered, &quot;register_handler()&quot; will throw an exception. The values are code references that, when executed, return the appropriate App::Info::Handler subclass object.</p> <h3>Constructor</h3>
<p><i>new</i></p>

<pre>  my $handler = App::Info::Handler-&gt;new;
  $handler =  App::Info::Handler-&gt;new( key =&gt; $key);
</pre>
<p>Constructs an App::Info::Handler object and returns it. If the key parameter is provided and has been registered by an App::Info::Handler subclass via the &quot;register_handler()&quot; class method, then the relevant code reference will be executed and the resulting App::Info::Handler subclass object returned. This approach provides a handy shortcut for having &quot;new()&quot; behave as an abstract factory method, returning an object of the subclass appropriate to the key parameter.</p> <h3>Instance Method</h3>
<p><i>handler</i></p>

<pre>  $handler-&gt;handler($req);
</pre>
<p>App::Info::Handler defines a single instance method that must be defined by its subclasses, &quot;handler()&quot;. This is the method that will be executed by an event triggered by an App::Info concrete subclass. It takes as its single argument an App::Info::Request object, and returns a true value if it has handled the event request. Returning a false value declines the request, and App::Info will then move on to the next handler in the chain.</p>
<p>The &quot;handler()&quot; method implemented in App::Info::Handler itself does nothing more than return a true value. It thus acts as a very simple default event handler. See the App::Info::Handler subclasses for more interesting handling of events, or create your own!</p> <h2>SUBCLASSING</h2>
<p>I hatched the idea of the App::Info event model with its subclassable handlers as a way of separating the aggregation of application meta data from writing a user interface for handling certain conditions. I felt it a better idea to allow people to create their own user interfaces, and instead to provide only a few examples. The App::Info::Handler class defines the API interface for handling these conditions, which App::Info refers to as &quot;events&quot;.</p>
<p>There are various types of events defined by App::Info (&quot;info&quot;, &quot;error&quot;, &quot;unknown&quot;, and &quot;confirm&quot;), but the App::Info::Handler interface is designed to be flexible enough to handle any and all of them. If you're interested in creating your own App::Info event handler, this is the place to learn how.</p> <h3>The Interface</h3>
<p>To create an App::Info event handler, all one need do is subclass App::Info::Handler and then implement the &quot;new()&quot; constructor and the &quot;handler()&quot; method. The &quot;new()&quot; constructor can do anything you like, and take any arguments you like. However, I do recommend that the first thing you do in your implementation is to call the super constructor:</p>

<pre>  sub new {
      my $pkg = shift;
      my $self = $pkg-&gt;SUPER::new(@_);
      # ... other stuff.
      return $self;
  }
</pre>
<p>Although the default &quot;new()&quot; constructor currently doesn't do much, that may change in the future, so this call will keep you covered. What it does do is take the parameterized arguments and assign them to the App::Info::Handler object. Thus if you've specified a &quot;mode&quot; argument, where clients can construct objects of you class like this:</p>

<pre>  my $handler = FooHandler-&gt;new( mode =&gt; 'foo' );
</pre>
<p>You can access the mode parameter directly from the object, like so:</p>

<pre>  sub new {
      my $pkg = shift;
      my $self = $pkg-&gt;SUPER::new(@_);
      if ($self-&gt;{mode} eq 'foo') {
          # ...
      }
      return $self;
  }
</pre>
<p>Just be sure not to use a parameter key name required by App::Info::Handler itself. At the moment, the only parameter accepted by App::Info::Handler is &quot;key&quot;, so in general you'll be pretty safe.</p>
<p>Next, I recommend that you take advantage of the &quot;register_handler()&quot; method to create some shortcuts for creating handlers of your class. For example, say we're creating a handler subclass FooHandler. It has two modes, a default &quot;foo&quot; mode and an advanced &quot;bar&quot; mode. To allow both to be constructed by stringified shortcuts, the FooHandler class implementation might start like this:</p>

<pre>  package FooHandler;
  use strict;
  use App::Info::Handler;
  use vars qw(@ISA);
  @ISA = qw(App::Info::Handler);
  foreach my $c (qw(foo bar)) {
      App::Info::Handler-&gt;register_handler
        ( $c =&gt; sub { __PACKAGE__-&gt;new( mode =&gt; $c) } );
  }
</pre>
<p>The strings &quot;foo&quot; and &quot;bar&quot; can then be used by clients as shortcuts to have App::Info objects automatically create and use handlers for certain events. For example, if a client wanted to use a &quot;bar&quot; event handler for its info events, it might do this:</p>

<pre>  use App::Info::Category::FooApp;
  use FooHandler;
  my $app = App::Info::Category::FooApp-&gt;new(on_info =&gt; ['bar']);
</pre>
<p>Take a look at App::Info::Handler::Print and App::Info::Handler::Carp to see concrete examples of &quot;register_handler()&quot; usage.</p>
<p>The final step in creating a new App::Info event handler is to implement the &quot;handler()&quot; method itself. This method takes a single argument, an App::Info::Request object, and is expected to return true if it handled the request, and false if it did not. The App::Info::Request object contains all the meta data relevant to a request, including the type of event that triggered it; see App::Info::Request for its documentation.</p>
<p>Use the App::Info::Request object however you like to handle the request however you like. You are, however, expected to abide by a a few guidelines:</p>
<ul> <li>For error and info events, you are expected (but not required) to somehow display the info or error message for the user. How your handler chooses to do so is up to you and the handler.</li> <li>For unknown and confirm events, you are expected to prompt the user for a value. If it's a confirm event, offer the known value (found in &quot;$req-&gt;value&quot;) as a default.</li> <li>For unknown and confirm events, you are expected to call &quot;$req-&gt;callback&quot; and pass in the new value. If &quot;$req-&gt;callback&quot; returns a false value, you are expected to display the error message in &quot;$req-&gt;error&quot; and prompt the user again. Note that &quot;$req-&gt;value&quot; calls &quot;$req-&gt;callback&quot; internally, and thus assigns the value and returns true if &quot;$req-&gt;callback&quot; returns true, and does not assign the value and returns false if &quot;$req-&gt;callback&quot; returns false.</li> <li>For unknown and confirm events, if you've collected a new value and &quot;$req-&gt;callback&quot; returns true for that value, you are expected to assign the value by passing it to &quot;$req-&gt;value&quot;. This allows App::Info to give the value back to the calling App::Info concrete subclass.</li>
</ul>
<p>Probably the easiest way to get started creating new App::Info event handlers is to check out the simple handlers provided with the distribution and follow their logical examples. Consult the App::Info documentation of the event methods for details on how App::Info constructs the App::Info::Request object for each event type.</p> <h2>SUPPORT</h2>
<p>This module is stored in an open GitHub repository &lt;http://github.com/theory/app-info/&gt;. Feel free to fork and contribute!</p>
<p>Please file bug reports via GitHub Issues &lt;http://github.com/theory/app-info/issues/&gt; or by sending mail to bug-App-Info@rt.cpan.org &lt;mailto:bug-App-Info@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>SEE ALSO</h2>
<p>App::Info thoroughly documents the client interface for setting event handlers, as well as the event triggering interface for App::Info concrete subclasses.</p>
<p>App::Info::Request documents the interface for the request objects passed to App::Info::Handler &quot;handler()&quot; methods.</p>
<p>The following App::Info::Handler subclasses offer examples for event handler authors, and, of course, provide actual event handling functionality for App::Info clients.</p>
<dl> 
<dt>App::Info::Handler::Carp</dt> 
 
<dt>App::Info::Handler::Print</dt> 
 
<dt>App::Info::Handler::Prompt</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2002-2011, David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
