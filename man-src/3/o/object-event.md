---
title: "Object::Event(3)"
name: "object-event"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-event/"
description: "Object::Event – A class that provides an event callback interface"
---

<p>Object::Event – A class that provides an event callback interface</p> <h2>VERSION</h2>
<p>Version 1.23</p> <h2>SYNOPSIS</h2>
<pre><code>   package foo;
   use Object::Event;
   our @ISA = qw/Object::Event/;
   package main;
   my $o = foo-&gt;new;
   my $regguard = $o-&gt;reg_cb (foo =&gt; sub {
      print "I got an event, with these args: $_[1], $_[2], $_[3]\n";
   });
   $o-&gt;event (foo =&gt; 1, 2, 3);
   $o-&gt;unreg_cb ($regguard);
   # or just:
   $regguard = undef;</code></pre><h2>DESCRIPTION</h2>
<p>This module was mainly written for AnyEvent::XMPP, AnyEvent::IRC, AnyEvent::HTTPD and BK to provide a consistent API for registering and emitting events. Even though I originally wrote it for those modules I released it separately in case anyone may find this module useful.</p>
<p>For more comprehensive event handling see also Glib and POE.</p>
<p>This class provides a simple way to extend a class, by inheriting from this class, with an event callback interface.</p>
<p>You will be able to register callbacks for events, identified by their names (a string) and call them later by invoking the &quot;event&quot; method with the event name and some arguments.</p>
<p>There is even a syntactic sugar which allows one to call methods on the instances of Object::Event-derived classes, to invoke events. For this feature see the &quot;EVENT METHODS&quot; section of this document.</p> <h2>PERFORMANCE</h2>
<p>In the first version as presented here no special performance optimisations have been applied. So take care that it is fast enough for your purposes. At least for modules like AnyEvent::XMPP the overhead is probably not noticeable, as other technologies like XML already waste a lot more CPU cycles. Also I/O usually introduces _much_ larger/longer overheads than this simple event interface.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>Object::Event::register_priority_alias ($alias, $priority)</dt> 
<dd>This package function will add a global priority alias. If $priority is undef the alias will be removed. <p>There are 4 predefined aliases:</p>  <pre>   before     =&gt;  1000
   ext_before =&gt;   500
   ext_after  =&gt;  -500
   after      =&gt; -1000
    </pre> <p>See also the &quot;reg_cb&quot; method for more information about aliases.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>Object::Event-&gt;new (%args)</dt> 
 
<dt>Your::Subclass::Of::Object::Event-&gt;new (%args)</dt> 
<dd>This is the constructor for Object::Event, it will create a blessed hash reference initialized with %args.</dd> 
<dt>$obj-&gt;init_object_events ()</dt> 
<dd>This method should only be called if you are not able to call the &quot;new&quot; constructor of this class. Then you need to call this method to initialize the event system.</dd> 
<dt>$obj-&gt;set_exception_cb ($cb-&gt;($exception, $eventname))</dt> 
<dd>This method installs a callback that will be called when some other event callback threw an exception. The first argument to $cb will be the exception and the second the event name.</dd> 
<dt>$guard = $obj-&gt;reg_cb ($eventname =&gt; $cb-&gt;($obj, @args), ...)</dt> 
 
<dt>$guard = $obj-&gt;reg_cb ($eventname =&gt; $prio, $cb-&gt;($obj, @args), ...)</dt> 
<dd>This method registers a callback $cb1 for the event with the name $eventname1. You can also pass multiple of these eventname =&gt; callback pairs. <p>The return value $guard will be a guard that represents the set of callbacks you have installed. You can either just &quot;forget&quot; the contents of $guard to unregister the callbacks or call &quot;unreg_cb&quot; with that ID to remove those callbacks again. If &quot;reg_cb&quot; is called in a void context no guard is returned and you have no chance to unregister the registered callbacks.</p> <p>The first argument for callbacks registered with the &quot;reg_cb&quot; function will always be the master object $obj.</p> <p>The return value of the callbacks are ignored. If you need to pass any information from a handler to the caller of the event you have to establish your own &quot;protocol&quot; to do this. I recommend to pass an array reference to the handlers:</p>  <pre>   $obj-&gt;reg_cb (event_foobar =&gt; sub {
      my ($self, $results) = @_;
      push @$results, time / 30;
   });
   my @results;
   $obj-&gt;event (event_foobar =&gt; \@results);
   for (@results) {
      # ...
   }
    </pre> <p>The order of the callbacks in the call chain of the event depends on their priority. If you didn't specify any priority (see below) they get the default priority of 0, and are appended to the other priority 0 callbacks. The higher the priority number, the earlier the callbacks gets called in the chain.</p> <p>If $eventname1 starts with 'before_' the callback gets a priority of 1000, and if it starts with 'ext_before_' it gets the priority 500. 'after_' is mapped to the priority -1000 and 'ext_after_' to -500.</p> <p>If you want more fine grained control you can pass an array reference instead of the event name:</p>  <pre>   ($eventname1, $prio) = ('test_abc', 100);
   $obj-&gt;reg_cb ([$eventname1, $prio] =&gt; sub {
      ...
   });
    </pre> </dd> 
<dt>$obj-&gt;unreg_cb ($cb)</dt> 
<dd>Removes the callback $cb from the set of registered callbacks.</dd> 
<dt>my $handled = $obj-&gt;event ($eventname, @args)</dt> 
<dd>Emits the event $eventname and passes the arguments @args to the callbacks. The return value $handled is a true value in case some handler was found and run. It returns false if no handler was found (see also the &quot;handles&quot; method below). Basically: It returns the same value as the &quot;handles&quot; method. <p>Please note that an event can be stopped and reinvoked while it is being handled.</p> <p>See also the specification of the before and after events in &quot;reg_cb&quot; above.</p> <p>NOTE: Whenever an event is emitted the current set of callbacks registered to that event will be used. So, if you register another event callback for the same event that is executed at the moment, it will be called the <b>next</b> time when the event is emitted. Example:</p>  <pre>   $obj-&gt;reg_cb (event_test =&gt; sub {
      my ($obj) = @_;
      print &quot;Test1\n&quot;;
      $obj-&gt;unreg_me;
      $obj-&gt;reg_cb (event_test =&gt; sub {
         my ($obj) = @_;
         print &quot;Test2\n&quot;;
         $obj-&gt;unreg_me;
      });
   });
   $obj-&gt;event ('event_test'); # prints &quot;Test1&quot;
   $obj-&gt;event ('event_test'); # prints &quot;Test2&quot;
    </pre> </dd> 
<dt>my $bool = $obj-&gt;handles ($eventname)</dt> 
<dd>This method returns true if any event handler has been setup for the event $eventname. <p>It returns false if that is not the case.</p> </dd> 
<dt>$obj-&gt;event_name</dt> 
<dd>Returns the name of the currently executed event.</dd> 
<dt>$obj-&gt;unreg_me</dt> 
<dd>Unregisters the currently executed callback.</dd> 
<dt>$continue_cb = $obj-&gt;stop_event</dt> 
<dd>This method stops the execution of callbacks of the current event, and returns (in non-void context) a callback that will let you continue the execution.</dd> 
<dt>$obj-&gt;add_forward ($obj, $cb)</dt> 
<dd><b>DEPRECATED: Don't use it!</b> Just for backward compatibility for AnyEvent::XMPP version 0.4.</dd> 
<dt>$obj-&gt;remove_forward ($obj)</dt> 
<dd><b>DEPRECATED: Don't use it!</b> Just for backward compatibility for AnyEvent::XMPP version 0.4.</dd> 
<dt>$obj-&gt;remove_all_callbacks ()</dt> 
<dd>This method removes all registered event callbacks from this object.</dd> 
<dt>$obj-&gt;events_as_string_dump ()</dt> 
<dd>This method returns a string dump of all registered event callbacks. This method is only for debugging purposes.</dd>
</dl> <h2>EVENT METHODS</h2>
<p>You can define static methods in a package that act as event handler. This is done by using Perl's attributes functionality. To make a method act as event handler you need to add the &quot;event_cb&quot; attribute to it.</p>
<p><b>NOTE:</b> Please note that for this to work the methods need to be defined at compile time. This means that you are not able to add event handles using &quot;AUTOLOAD&quot;!</p>
<p><b>NOTE:</b> Perl's attributes have a very basic syntax, you have to take care to not insert any whitespace, the attribute must be a single string that contains no whitespace. That means: &quot;event_cb (1)&quot; is not the same as event_cb(1)!</p>
<p>Here is an example:</p>

<pre>   package foo;
   use base qw/Object::Event/;
   sub test : event_cb { print &quot;test event handler!\n&quot; }
   package main;
   my $o = foo-&gt;new;
   $o-&gt;test ();        # prints 'test event handler!'
   $o-&gt;event ('test'); # also prints 'test event handler!'!
</pre>
<p>In case you want to set a priority use this syntax:</p>

<pre>   sub test : event_cb(-1000) { ... }
</pre>
<p>Or:</p>

<pre>   sub test : event_cb(after) { ... }
</pre>
<p>You may want to have a look at the tests of the Object::Event distribution for more examples.</p> <h3>ALIASES</h3>
<p>If you want to define multiple event handlers as package method you can use the &quot;event_cb&quot; attribute with an additional argument:</p>

<pre>   package foo;
   use base qw/Object::Event/;
   sub test : event_cb { # default prio is always 0
      print &quot;middle\n&quot;;
   }
   sub test_last : event_cb(-1,test) {
      print &quot;after\n&quot;;
   }
   sub test_first : event_cb(1,test) {
      print &quot;before\n&quot;;
   }
   package main;
   my $o = foo-&gt;new;
   $o-&gt;test ();        # prints &quot;after\n&quot; &quot;middle\n&quot; &quot;before\n&quot;
   $o-&gt;event ('test'); # prints the same
   $o-&gt;test_first ();  # also prints the same
</pre>
<p><b>NOTE:</b> Please note that if you don't provide any order the methods are sorted <i>alphabetically</i>:</p>

<pre>   package foo;
   use base qw/Object::Event/;
   sub test : event_cb { # default prio is always 0
      print &quot;middle\n&quot;;
   }
   sub x : event_cb(, test) { # please note the empty element before the ','! 
      print &quot;after\n&quot;;
   }
   sub a : event_cb(, test) {
      print &quot;before\n&quot;;
   }
   package main;
   my $o = foo-&gt;new;
   $o-&gt;test ();        # prints &quot;after\n&quot; &quot;middle\n&quot; &quot;before\n&quot;
   $o-&gt;event ('test'); # prints the same
   $o-&gt;x ();           # also prints the same
</pre> <h3>ALIAS ORDERING</h3>
<p>The ordering of how the methods event handlers are called if they are all defined for the same event is strictly defined:</p>
<dl> 
<dt>1.</dt> 
<dd>Ordering of the methods for the same event in the inheritance hierarchy is always dominated by the priority of the event callback.</dd> 
<dt>2.</dt> 
<dd>Then if there are multiple methods with the same priority the place in the inheritance hierarchy defines in which order the methods are executed. The higher up in the hierarchy the class is, the earlier it will be called.</dd> 
<dt>3.</dt> 
<dd>Inside a class the name of the method for the event decides which event is executed first. (All if the priorities are the same)</dd>
</dl> <h2>DEBUGGING</h2>
<p>There exists a package global variable called $DEBUG that control debugging capabilities.</p>
<p>Set it to 1 to produce a slightly extended &quot;events_as_string_dump&quot; output.</p>
<p>Set it to 2 and all events will be dumped in a tree of event invocations.</p>
<p>You can set the variable either in your main program:</p>

<pre>   $Object::Event::DEBUG = 2;
</pre>
<p>Or use the environment variable &quot;PERL_OBJECT_EVENT_DEBUG&quot;:</p>

<pre>   export PERL_OBJECT_EVENT_DEBUG=2
</pre> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Object::Event
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Object-Event&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Object-Event&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Object-Event&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Object-Event&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks go to:</p>

<pre>  - Mons Anderson for suggesting the 'handles' method and
    the return value of the 'event' method and reporting bugs.
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009-2011 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
