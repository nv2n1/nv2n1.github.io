---
title: "App::Info::Request(3)"
name: "app-info-request"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-info-request/"
description: "App::Info::Request – App::Info event handler request object"
---

<p>App::Info::Request – App::Info event handler request object</p> <h2>SYNOPSIS</h2>
<pre><code>  # In an App::Info::Handler subclass:
  sub handler {
      my ($self, $req) = @_;
      print "Event Type:  ", $req-&gt;type;
      print "Message:     ", $req-&gt;message;
      print "Error:       ", $req-&gt;error;
      print "Value:       ", $req-&gt;value;
  }</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class are passed to the &quot;handler()&quot; method of App::Info event handlers. Generally, this class will be of most interest to App::Info::Handler subclass implementers.</p>
<p>The event triggering methods in App::Info each construct a new App::Info::Request object and initialize it with their arguments. The App::Info::Request object is then the sole argument passed to the &quot;handler()&quot; method of any and all App::Info::Handler objects in the event handling chain. Thus, if you'd like to create your own App::Info event handler, this is the object you need to be familiar with. Consult the App::Info::Handler documentation for details on creating custom event handlers.</p>
<p>Each of the App::Info event triggering methods constructs an App::Info::Request object with different attribute values. Be sure to consult the documentation for the event triggering methods in App::Info, where the values assigned to the App::Info::Request object are documented. Then, in your event handler subclass, check the value returned by the &quot;type()&quot; method to determine what type of event request you're handling to handle the request appropriately.</p> <h2>INTERFACE</h2>
<p>The following sections document the App::Info::Request interface.</p> <h3>Constructor</h3>
<p><i>new</i></p>

<pre>  my $req = App::Info::Request-&gt;new(%params);
</pre>
<p>This method is used internally by App::Info to construct new App::Info::Request objects to pass to event handler objects. Generally, you won't need to use it, other than perhaps for testing custom App::Info::Handler classes.</p>
<p>The parameters to &quot;new()&quot; are passed as a hash of named parameters that correspond to their like-named methods. The supported parameters are:</p>
<dl> 
<dt>type</dt> 
 
<dt>message</dt> 
 
<dt>error</dt> 
 
<dt>value</dt> 
 
<dt>callback</dt> 

</dl>
<p>See the object methods documentation below for details on these object attributes.</p> <h3>Object Methods</h3>
<p><i>key</i></p>

<pre>  my $key = $req-&gt;key;
</pre>
<p>Returns the key stored in the App::Info::Request object. The key is used by the App::Info subclass to uniquely identify the information it is harvesting, such as the path to an executable. It might be used by request handlers, for example, to see if an option was passed on the command-line.</p>
<p><i>message</i></p>

<pre>  my $message = $req-&gt;message;
</pre>
<p>Returns the message stored in the App::Info::Request object. The message is typically informational, or an error message, or a prompt message.</p>
<p><i>error</i></p>

<pre>  my $error = $req-&gt;error;
</pre>
<p>Returns any error message associated with the App::Info::Request object. The error message is typically there to display for users when &quot;callback()&quot; returns false.</p>
<p><i>type</i></p>

<pre>  my $type = $req-&gt;type;
</pre>
<p>Returns a string representing the type of event that triggered this request. The types are the same as the event triggering methods defined in App::Info. As of this writing, the supported types are:</p>
<dl> 
<dt>info</dt> 
 
<dt>error</dt> 
 
<dt>unknown</dt> 
 
<dt>confirm</dt> 

</dl>
<p>Be sure to consult the App::Info documentation for more details on the event types.</p>
<p><i>callback</i></p>

<pre>  if ($req-&gt;callback($value)) {
      print &quot;Value '$value' is valid.\n&quot;;
  } else {
      print &quot;Value '$value' is not valid.\n&quot;;
  }
</pre>
<p>Executes the callback anonymous subroutine supplied by the App::Info concrete base class that triggered the event. If the callback returns false, then $value is invalid. If the callback returns true, then $value is valid and can be assigned via the &quot;value()&quot; method.</p>
<p>Note that the &quot;value()&quot; method itself calls &quot;callback()&quot; if it was passed a value to assign. See its documentation below for more information.</p>
<p><i>value</i></p>

<pre>  my $value = $req-&gt;value;
  if ($req-&gt;value($value)) {
      print &quot;Value '$value' successfully assigned.\n&quot;;
  } else {
      print &quot;Value '$value' not successfully assigned.\n&quot;;
  }
</pre>
<p>When called without an argument, &quot;value()&quot; simply returns the value currently stored by the App::Info::Request object. Typically, the value is the default value for a confirm event, or a value assigned to an unknown event.</p>
<p>When passed an argument, &quot;value()&quot; attempts to store the the argument as a new value. However, &quot;value()&quot; calls &quot;callback()&quot; on the new value, and if &quot;callback()&quot; returns false, then &quot;value()&quot; returns false and does not store the new value. If &quot;callback()&quot; returns true, on the other hand, then &quot;value()&quot; goes ahead and stores the new value and returns true.</p> <h2>SUPPORT</h2>
<p>This module is stored in an open GitHub repository &lt;http://github.com/theory/app-info/&gt;. Feel free to fork and contribute!</p>
<p>Please file bug reports via GitHub Issues &lt;http://github.com/theory/app-info/issues/&gt; or by sending mail to bug-App-Info@rt.cpan.org &lt;mailto:bug-App-Info@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>SEE ALSO</h2>
<p>App::Info documents the event triggering methods and how they construct App::Info::Request objects to pass to event handlers.</p>
<p>App::Info::Handler: documents how to create custom event handlers, which must make use of the App::Info::Request object passed to their &quot;handler()&quot; object methods.</p>
<p>The following classes subclass App::Info::Handler, and thus offer good exemplars for using App::Info::Request objects when handling events.</p>
<dl> 
<dt>App::Info::Handler::Carp</dt> 
 
<dt>App::Info::Handler::Print</dt> 
 
<dt>App::Info::Handler::Prompt</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2002-2011, David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
