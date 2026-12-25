---
title: "Net::DBus::Callback(3)"
name: "net-dbus-callback"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dbus-callback/"
description: "Net::DBus::Callback – a callback for receiving reactor events"
---

<p>Net::DBus::Callback – a callback for receiving reactor events</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::DBus::Callback;
  # Assume we have a 'terminal' object and its got a method
  # to be invoked every time there is input on its terminal.
  #
  # To create a callback to invoke this method one might use
  my $cb = Net::DBus::Callback-&gt;new(object =&gt; $terminal,
                                    method =&gt; "handle_stdio");
  # Whatever is monitoring the stdio channel, would then
  # invoke the callback, perhaps passing in a parameter with
  # some 'interesting' data, such as number of bytes available
  $cb-&gt;invoke($nbytes)
  #... which results in a call to
  #  $terminal-&gt;handle_stdio($nbytes)</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a simple container for storing details about a callback to be invoked at a later date. It is used when registering to receive events from the Net::DBus::Reactor class. NB use of this module in application code is no longer necessary and it remains purely for backwards compatibility. Instead you can simply pass a subroutine code reference in any place where a callback is desired.</p> <h2>METHODS</h2>
<dl> 
<dt>my $cb = Net::DBus::Callback-&gt;new(method =&gt; $name, [args =&gt; \@args])</dt> 
<dd>Creates a new callback object, for invoking a plain old function. The &quot;method&quot; parameter should be the fully qualified function name to invoke, including the package name. The optional &quot;args&quot; parameter is an array reference of parameters to be pass to the callback, in addition to those passed into the &quot;invoke&quot; method.</dd> 
<dt>my $cb = Net::DBus::Callback-&gt;new(object =&gt; $object, method =&gt; $name, [args =&gt; \@args])</dt> 
<dd>Creates a new callback object, for invoking a method on an object. The &quot;method&quot; parameter should be the name of the method to invoke, while the &quot;object&quot; parameter should be a blessed object on which the method will be invoked. The optional &quot;args&quot; parameter is an array reference of parameters to be pass to the callback, in addition to those passed into the &quot;invoke&quot; method.</dd> 
<dt>$cb-&gt;invoke(@args)</dt> 
<dd>Invokes the callback. The argument list passed to the callback is a combination of the arguments supplied in the callback constructor, followed by the arguments supplied in the &quot;invoke&quot; method.</dd>
</dl> <h2>AUTHOR</h2>
<p>Daniel P. Berrange.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2004-2011 Daniel P. Berrange</p> <h2>SEE ALSO</h2>
<p>Net::DBus::Reactor</p>
