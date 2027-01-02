---
title: "IO::Async::Notifier(3)"
name: "io-async-notifier"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-notifier/"
description: "\"IO::Async::Notifier\" – base class for IO::Async event objects"
---

<p>&quot;IO::Async::Notifier&quot; – base class for IO::Async event objects</p> <h2>SYNOPSIS</h2>
<p>Usually not directly used by a program, but one valid use case may be:</p><pre><code>   use IO::Async::Notifier;
   use IO::Async::Stream;
   use IO::Async::Signal;
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new;
   my $notifier = IO::Async::Notifier-&gt;new;
   $notifier-&gt;add_child(
      IO::Async::Stream-&gt;new_for_stdin(
         on_read =&gt; sub {
            my $self = shift;
            my ( $buffref, $eof ) = @_;
            while( $$buffref =~ s/^(.*)\n// ) {
               print "You said $1\n";
            }
            return 0;
         },
      )
   );
   $notifier-&gt;add_child(
      IO::Async::Signal-&gt;new(
         name =&gt; 'INT',
         on_receipt =&gt; sub {
            print "Goodbye!\n";
            $loop-&gt;stop;
         },
      )
   );
   $loop-&gt;add( $notifier );
   $loop-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This object class forms the basis for all the other event objects that an IO::Async program uses. It provides the lowest level of integration with a IO::Async::Loop container, and a facility to collect Notifiers together, in a tree structure, where any Notifier can contain a collection of children.</p>
<p>Normally, objects in this class would not be directly used by an end program, as it performs no actual IO work, and generates no actual events. These are all left to the various subclasses, such as:</p>
<ul> <li>IO::Async::Handle - event callbacks for a non-blocking file descriptor</li> <li>IO::Async::Stream - event callbacks and write bufering for a stream filehandle</li> <li>IO::Async::Socket - event callbacks and send buffering for a socket filehandle</li> <li>IO::Async::Timer - base class for Notifiers that use timed delays</li> <li>IO::Async::Signal - event callback on receipt of a POSIX signal</li> <li>IO::Async::PID - event callback on exit of a child process</li> <li>IO::Async::Process - start and manage a child process</li>
</ul>
<p>For more detail, see the SYNOPSIS section in one of the above.</p>
<p>One case where this object class would be used, is when a library wishes to provide a sub-component which consists of multiple other &quot;Notifier&quot; subclasses, such as &quot;Handle&quot;s and &quot;Timers&quot;, but no particular object is suitable to be the root of a tree. In this case, a plain &quot;Notifier&quot; object can be used as the tree root, and all the other notifiers added as children of it.</p> <h2>AS A MIXIN</h2>
<p>Rather than being used as a subclass this package also supports being used as a non-principle superclass for an object, as a mix-in. It still provides methods and satisfies an &quot;isa&quot; test, even though the constructor is not directly called. This simply requires that the object be based on a normal blessed hash reference and include &quot;IO::Async::Notifier&quot; somewhere in its @ISA list.</p>
<p>The methods in this class all use only keys in the hash prefixed by &quot;IO_Async_Notifier__&quot; for namespace purposes.</p>
<p>This is intended mainly for defining a subclass of some other object that is also an &quot;IO::Async::Notifier&quot;, suitable to be added to an IO::Async::Loop.</p>

<pre>   package SomeEventSource::Async;
   use base qw( SomeEventSource IO::Async::Notifier );
   sub _add_to_loop
   {
      my $self = shift;
      my ( $loop ) = @_;
      # Code here to set up event handling on $loop that may be required
   }
   sub _remove_from_loop
   {
      my $self = shift;
      my ( $loop ) = @_;
      # Code here to undo the event handling set up above
   }
</pre>
<p>Since all the methods documented here will be available, the implementation may wish to use the &quot;configure&quot; and &quot;make_event_cb&quot; or &quot;invoke_event&quot; methods to implement its own event callbacks.</p> <h2>EVENTS</h2>
<p>The following events are invoked, either using subclass methods or CODE references in parameters:</p> <h3>on_error $message, $name, @details</h3>
<p>Invoked by &quot;invoke_error&quot;.</p> <h2>PARAMETERS</h2>
<p>A specific subclass of &quot;IO::Async::Notifier&quot; defines named parameters that control its behaviour. These may be passed to the &quot;new&quot; constructor, or to the &quot;configure&quot; method. The documentation on each specific subclass will give details on the parameters that exist, and their uses. Some parameters may only support being set once at construction time, or only support being changed if the object is in a particular state.</p>
<p>The following parameters are supported by all Notifiers:</p>
<dl> 
<dt>on_error =&gt; CODE</dt> 
<dd>CODE reference for event handler.</dd> 
<dt>notifier_name =&gt; STRING</dt> 
<dd>Optional string used to identify this particular Notifier. This value will be returned by the &quot;notifier_name&quot; method.</dd>
</dl> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $notifier = IO::Async::Notifier-&gt;new( %params );
</pre>
<p>This function returns a new instance of a &quot;IO::Async::Notifier&quot; object with the given initial values of the named parameters.</p>
<p>Up until IO::Async version 0.19, this module used to implement the IO handle features now found in the IO::Async::Handle subclass. Code that needs to use any of &quot;handle&quot;, &quot;read_handle&quot;, &quot;write_handle&quot;, &quot;on_read_ready&quot; or &quot;on_write_ready&quot; should use IO::Async::Handle instead.</p> <h2>METHODS</h2> <h3>configure</h3>
<pre>   $notifier-&gt;configure( %params );
</pre>
<p>Adjust the named parameters of the &quot;Notifier&quot; as given by the %params hash.</p> <h3>loop</h3>
<pre>   $loop = $notifier-&gt;loop;
</pre>
<p>Returns the IO::Async::Loop that this Notifier is a member of.</p> <h3>notifier_name</h3>
<pre>   $name = $notifier-&gt;notifier_name;
</pre>
<p>Returns the name to identify this Notifier. If a has not been set, it will return the empty string. Subclasses may wish to override this behaviour to return some more useful information, perhaps from configured parameters.</p> <h3>adopt_future</h3>
<pre>   $f = $notifier-&gt;adopt_future( $f );
</pre>
<p>Stores a reference to the Future instance within the notifier itself, so the reference doesn't get lost. This reference will be dropped when the future becomes ready (either by success or failure). Additionally, if the future failed the notifier's &quot;invoke_error&quot; method will be informed.</p>
<p>This means that if the notifier does not provide an &quot;on_error&quot; handler, nor is there one anywhere in the parent chain, this will be fatal to the caller of &quot;$f-&gt;fail&quot;. To avoid this being fatal if the failure is handled elsewhere, use the &quot;else_done&quot; method on the future to obtain a sequence one that never fails.</p>

<pre>   $notifier-&gt;adopt_future( $f-&gt;else_done() );
</pre>
<p>The future itself is returned.</p> <h3>adopted_futures</h3>
<pre>   @f = $notifier-&gt;adopted_futures;
</pre>
<p><i>Since version 0.73.</i></p>
<p>Returns a list of all the adopted and still-pending futures, in no particular order.</p> <h2>CHILD NOTIFIERS</h2>
<p>During the execution of a program, it may be the case that certain IO handles cause other handles to be created; for example, new sockets that have been accept()ed from a listening socket. To facilitate these, a notifier may contain child notifier objects, that are automatically added to or removed from the IO::Async::Loop that manages their parent.</p> <h3>parent</h3>
<pre>   $parent = $notifier-&gt;parent;
</pre>
<p>Returns the parent of the notifier, or &quot;undef&quot; if does not have one.</p> <h3>children</h3>
<pre>   @children = $notifier-&gt;children;
</pre>
<p>Returns a list of the child notifiers contained within this one.</p> <h3>add_child</h3>
<pre>   $notifier-&gt;add_child( $child );
</pre>
<p>Adds a child notifier. This notifier will be added to the containing loop, if the parent has one. Only a notifier that does not currently have a parent and is not currently a member of any loop may be added as a child. If the child itself has grandchildren, these will be recursively added to the containing loop.</p> <h3>remove_child</h3>
<pre>   $notifier-&gt;remove_child( $child );
</pre>
<p>Removes a child notifier. The child will be removed from the containing loop, if the parent has one. If the child itself has grandchildren, these will be recurively removed from the loop.</p> <h3>remove_from_parent</h3>
<pre>   $notifier-&gt;remove_from_parent;
</pre>
<p>Removes this notifier object from its parent (either another notifier object or the containing loop) if it has one. If the notifier is not a child of another notifier nor a member of a loop, this method does nothing.</p> <h2>SUBCLASS METHODS</h2>
<p>&quot;IO::Async::Notifier&quot; is a base class provided so that specific subclasses of it provide more specific behaviour. The base class provides a number of methods that subclasses may wish to override.</p>
<p>If a subclass implements any of these, be sure to invoke the superclass method at some point within the code.</p> <h3>_init</h3>
<pre>   $notifier-&gt;_init( $paramsref );
</pre>
<p>This method is called by the constructor just before calling &quot;configure&quot;. It is passed a reference to the HASH storing the constructor arguments.</p>
<p>This method may initialise internal details of the Notifier as required, possibly by using parameters from the HASH. If any parameters are construction-only they should be &quot;delete&quot;d from the hash.</p> <h3>configure</h3>
<pre>   $notifier-&gt;configure( %params );
</pre>
<p>This method is called by the constructor to set the initial values of named parameters, and by users of the object to adjust the values once constructed.</p>
<p>This method should &quot;delete&quot; from the %params hash any keys it has dealt with, then pass the remaining ones to the &quot;SUPER::configure&quot;. The base class implementation will throw an exception if there are any unrecognised keys remaining.</p> <h3>configure_unknown</h3>
<pre>   $notifier-&gt;configure_unknown( %params );
</pre>
<p>This method is called by the base class &quot;configure&quot; method, for any remaining parameters that are not recognised. The default implementation throws an exception using &quot;Carp&quot; that lists the unrecognised keys. This method is provided to allow subclasses to override the behaviour, perhaps to store unrecognised keys, or to otherwise inspect the left-over arguments for some other purpose.</p> <h3>_add_to_loop</h3>
<pre>   $notifier-&gt;_add_to_loop( $loop );
</pre>
<p>This method is called when the Notifier has been added to a Loop; either directly, or indirectly through being a child of a Notifer already in a loop.</p>
<p>This method may be used to perform any initial startup activity required for the Notifier to be fully functional but which requires a Loop to do so.</p> <h3>_remove_from_loop</h3>
<pre>   $notifier-&gt;_remove_from_loop( $loop );
</pre>
<p>This method is called when the Notifier has been removed from a Loop; either directly, or indirectly through being a child of a Notifier removed from the loop.</p>
<p>This method may be used to undo the effects of any setup that the &quot;_add_to_loop&quot; method had originally done.</p> <h2>UTILITY METHODS</h2> <h3>_capture_weakself</h3>
<pre>   $mref = $notifier-&gt;_capture_weakself( $code );
</pre>
<p>Returns a new CODE ref which, when invoked, will invoke the originally-passed ref, with additionally a reference to the Notifier as its first argument. The Notifier reference is stored weakly in $mref, so this CODE ref may be stored in the Notifier itself without creating a cycle.</p>
<p>For example,</p>

<pre>   my $mref = $notifier-&gt;_capture_weakself( sub {
      my ( $notifier, $arg ) = @_;
      print &quot;Notifier $notifier got argument $arg\n&quot;;
   } );
   $mref-&gt;( 123 );
</pre>
<p>This is provided as a utility for Notifier subclasses to use to build a callback CODEref to pass to a Loop method, but which may also want to store the CODE ref internally for efficiency.</p>
<p>The $code argument may also be a plain string, which will be used as a method name; the returned CODE ref will then invoke that method on the object. In this case the method name is stored symbolically in the returned CODE reference, and dynamically dispatched each time the reference is invoked. This allows it to follow code reloading, dynamic replacement of class methods, or other similar techniques.</p>
<p>If the $mref CODE reference is being stored in some object other than the one it refers to, remember that since the Notifier is only weakly captured, it is possible that it has been destroyed by the time the code runs, and so the reference will be passed as &quot;undef&quot;. This should be protected against by the code body.</p>

<pre>   $other_object-&gt;{on_event} = $notifier-&gt;_capture_weakself( sub {
      my $notifier = shift or return;
      my ( @event_args ) = @_;
      ...
   } );
</pre>
<p>For stand-alone generic implementation of this behaviour, see also curry and &quot;curry::weak&quot;.</p> <h3>_replace_weakself</h3>
<pre>   $mref = $notifier-&gt;_replace_weakself( $code );
</pre>
<p>Returns a new CODE ref which, when invoked, will invoke the originally-passed ref, with a reference to the Notifier replacing its first argument. The Notifier reference is stored weakly in $mref, so this CODE ref may be stored in the Notifier itself without creating a cycle.</p>
<p>For example,</p>

<pre>   my $mref = $notifier-&gt;_replace_weakself( sub {
      my ( $notifier, $arg ) = @_;
      print &quot;Notifier $notifier got argument $arg\n&quot;;
   } );
   $mref-&gt;( $object, 123 );
</pre>
<p>This is provided as a utility for Notifier subclasses to use for event callbacks on other objects, where the delegated object is passed in the function's arguments.</p>
<p>The $code argument may also be a plain string, which will be used as a method name; the returned CODE ref will then invoke that method on the object. As with &quot;_capture_weakself&quot; this is stored symbolically.</p>
<p>As with &quot;_capture_weakself&quot;, care should be taken against Notifier destruction if the $mref CODE reference is stored in some other object.</p> <h3>can_event</h3>
<pre>   $code = $notifier-&gt;can_event( $event_name );
</pre>
<p>Returns a &quot;CODE&quot; reference if the object can perform the given event name, either by a configured &quot;CODE&quot; reference parameter, or by implementing a method. If the object is unable to handle this event, &quot;undef&quot; is returned.</p> <h3>make_event_cb</h3>
<pre>   $callback = $notifier-&gt;make_event_cb( $event_name );
</pre>
<p>Returns a &quot;CODE&quot; reference which, when invoked, will execute the given event handler. Event handlers may either be subclass methods, or parameters given to the &quot;new&quot; or &quot;configure&quot; method.</p>
<p>The event handler can be passed extra arguments by giving them to the &quot;CODE&quot; reference; the first parameter received will be a reference to the notifier itself. This is stored weakly in the closure, so it is safe to store the resulting &quot;CODE&quot; reference in the object itself without causing a reference cycle.</p> <h3>maybe_make_event_cb</h3>
<pre>   $callback = $notifier-&gt;maybe_make_event_cb( $event_name );
</pre>
<p>Similar to &quot;make_event_cb&quot; but will return &quot;undef&quot; if the object cannot handle the named event, rather than throwing an exception.</p> <h3>invoke_event</h3>
<pre>   @ret = $notifier-&gt;invoke_event( $event_name, @args );
</pre>
<p>Invokes the given event handler, passing in the given arguments. Event handlers may either be subclass methods, or parameters given to the &quot;new&quot; or &quot;configure&quot; method. Returns whatever the underlying method or CODE reference returned.</p> <h3>maybe_invoke_event</h3>
<pre>   $retref = $notifier-&gt;maybe_invoke_event( $event_name, @args );
</pre>
<p>Similar to &quot;invoke_event&quot; but will return &quot;undef&quot; if the object cannot handle the name event, rather than throwing an exception. In order to distinguish this from an event-handling function that simply returned &quot;undef&quot;, if the object does handle the event, the list that it returns will be returned in an ARRAY reference.</p> <h2>DEBUGGING SUPPORT</h2> <h3>debug_printf</h3>
<pre>   $notifier-&gt;debug_printf( $format, @args );
</pre>
<p>Conditionally print a debugging message to &quot;STDERR&quot; if debugging is enabled. If such a message is printed, it will be printed using &quot;printf&quot; using the given format and arguments. The message will be prefixed with a string, in square brackets, to help identify the $notifier instance. This string will be the class name of the notifier, and any parent notifiers it is contained by, joined by an arrow &quot;&lt;-&quot;. To ensure this string does not grow too long, certain prefixes are abbreviated:</p>

<pre>   IO::Async::Protocol::  =&gt;  IaP:
   IO::Async::            =&gt;  Ia:
   Net::Async::           =&gt;  Na:
</pre>
<p>Finally, each notifier that has a name defined using the &quot;notifier_name&quot; parameter has that name appended in braces.</p>
<p>For example, invoking</p>

<pre>   $stream-&gt;debug_printf( &quot;EVENT on_read&quot; );
</pre>
<p>On an IO::Async::Stream instance reading and writing a file descriptor whose &quot;fileno&quot; is 4, which is a child of an IO::Async::Protocol::Stream, will produce a line of output:</p>

<pre>   [Ia:Stream{rw=4}&lt;-IaP:Stream] EVENT on_read
</pre> <h3>invoke_error</h3>
<pre>   $notifier-&gt;invoke_error( $message, $name, @details );
</pre>
<p>Invokes the stored &quot;on_error&quot; event handler, passing in the given arguments. If no handler is defined, it will be passed up to the containing parent notifier, if one exists. If no parent exists, the error message will be thrown as an exception by using die() and this method will not return.</p>
<p>If a handler is found to handle this error, the method will return as normal. However, as the expected use-case is to handle &quot;fatal&quot; errors that now render the notifier unsuitable to continue, code should be careful not to perform any further work after invoking it. Specifically, sockets may become disconnected, or the entire notifier may now be removed from its containing loop.</p>
<p>The $name and @details list should follow similar semantics to Future failures. That is, the $name should be a string giving a category of failure, and the @details list should contain additional arguments that relate to that kind of failure.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
