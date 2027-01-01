---
title: "SOAP::Trace(3)"
name: "soap-trace"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-trace/"
description: "SOAP::Trace – used only to manage and manipulate the runtime tracing of execution within the toolkit"
---

<p>SOAP::Trace – used only to manage and manipulate the runtime tracing of execution within the toolkit</p> <h2>DESCRIPTION</h2>
<p>This class has no methods or objects. It is used only to manage and manipulate the runtime tracing of execution within the toolkit. In absence of methods, this section reviews the events that may be configured and the ways of configuring them.</p> <h2>SYNOPSIS</h2>
<p>Tracing is enabled by the SOAP::Lite import method. This is usually done at compile-time, though it may be done explicitly by calling import directly. The commands for setting up tracing start with the keyword +trace. Alternately, +debug may be used; the two are interchangeable. After the initial keyword, one or more of the signals detailed here may be specified, optionally with a callback to handle them. When specifying multiple signals to be handled by a single callback, it is sufficient to list all of them first, followed finally by the callback, as in:</p><pre><code>   use SOAP::Lite +trace =&gt;
     method =&gt; fault =&gt; \&amp;message_level,
     trace =&gt; objects =&gt; \&amp;lower_level;</code></pre><p>In the fragment, the reference to message_level is installed as the callback for both method and fault signals, while lower_level is installed for trace and object events. If callbacks aren't explicitly provided, the default tracing action is to log a message to Perl's STDOUT file descriptor. Callbacks should expect a one or more arguments passed in, though the nature of the arguments varies based on the signal.</p><p>Any signal can be disabled by prefacing the name with a hyphen, such as -result. This is useful with the pseudosignal "all," which is shorthand for the full list of signals. The following fragment disables only the two signals, while still enabling the rest:</p><pre><code>    SOAP::Lite-&gt;import(+trace =&gt; all =&gt; -result =&gt; -parameters);</code></pre><p>If the keyword +trace (or +debug) is used without any signals specified, it enables all signals (as if all were implied).</p><p>The signals and their meaning follow. Each also bears a note as to whether the signal is relevant to a server application, client application, or both.</p><h2>TRACE SIGNALS</h2>
<dl> 
<dt>transport <i>Client only</i></dt> 
<dd>Triggered in the transport layer just before a request is sent and immediately after a response is received. Each time the signal is sent, the sole argument to the callback is the relevant object. On requests, this is a HTTP::Request object; for responses, it's a HTTP::Response object.</dd> 
<dt>dispatch <i>Server only</i></dt> 
<dd>Triggered with the full name of the method being dispatched, just before execution is passed to it. It is currently disabled in SOAP::Lite 0.55.</dd> 
<dt>result <i>Server only</i></dt> 
<dd>Triggered after the method has been dispatched and is passed the results returned from the method as a list. The result values have not yet been serialized when this signal is sent.</dd> 
<dt>parameters <i>Server only</i></dt> 
<dd>Triggered before a method call is actually dispatched, with the data that is intended for the call itself. The parameters for the method call are passed in as a list, after having been deserialized into Perl data.</dd> 
<dt>headers <i>Server only</i></dt> 
<dd>This signal should be for triggering on the headers of an incoming message, but it isn't implemented as of SOAP::Lite 0.55.</dd> 
<dt>objects <i>Client or server</i></dt> 
<dd>Highlights when an object is instantiated or destroyed. It is triggered in the new and DESTROY methods of the various SOAP::Lite classes.</dd> 
<dt>method <i>Client or server</i></dt> 
<dd>Triggered with the list of arguments whenever the envelope method of SOAP::Serializer is invoked with an initial argument of method. The initial string itself isn't passed to the callback.</dd> 
<dt>fault <i>Client or server</i></dt> 
<dd>As with the method signal earlier, except that this signal is triggered when SOAP::Serializer::envelope is called with an initial argument of fault.</dd> 
<dt>freeform <i>Client or server</i></dt> 
<dd>Like the two previous, this signal is triggered when the method SOAP::Serializer::envelope is called with an initial parameter of freeform. This syntax is used when the method is creating SOAP::Data objects from free-form input data.</dd> 
<dt>trace <i>Client or server</i></dt> 
<dd>Triggered at the entry-point of many of the more-significant functions. Not all the functions within the SOAP::Lite classes trigger this signal. Those that do are primarily the highly visible functions described in the interface descriptions for the various classes.</dd> 
<dt>debug <i>Client or server</i></dt> 
<dd>Used in the various transport modules to track the contents of requests and responses (as ordinary strings, not as objects) at different points along the way.</dd>
</dl> <h2>EXAMPLES</h2> <h3>SELECTING SIGNALS TO TRACE</h3>
<p>The following code snippet will enable tracing for all signals:</p>

<pre>  use SOAP::Lite +trace =&gt; 'all';
</pre>
<p>You can disable tracing for a set of signals by prefixing the signal name with a hyphen. Therefore, if you wish to enable tracing for every signal EXCEPT transport signals, then you would use the code below:</p>

<pre>  use SOAP::Lite +trace =&gt; [ qw(all -transport) ];
</pre> <h3>LOGGING SIGNALS TO A FILE</h3>
<p>You can optionally provide a subroutine or callback to each signal trace you declare. Each time a signal is received, it is passed to the corresponding subroutine. For example, the following code effectively logs all fault signals to a file called fault.log:</p>

<pre>  use SOAP::Lite +trace =&gt; [ fault =&gt; \&amp;log_faults ];
  sub log_faults {
    open LOGFILE,&quot;&gt;fault.log&quot;;
    print LOGFILE, $_[0] . &quot;\n&quot;;
    close LOGFILE;
  }
</pre>
<p>You can also use a single callback for multiple signals using the code below:</p>

<pre>  use SOAP::Lite +trace =&gt; [ method, fault =&gt; \&amp;log ];
</pre> <h3>LOGGING MESSAGE CONTENTS</h3>
<p>The transport signal is unique in the that the signal is not a text string, but the actually HTTP::Request being sent (just prior to be sent), or HTTP::Response object (immediately after it was received). The following code sample shows how to make use of this:</p>

<pre>  use SOAP::Lite +trace =&gt; [ transport =&gt; \&amp;log_message ];
  sub log_message {
    my ($in) = @_;
    if (class($in) eq &quot;HTTP::Request&quot;) {
      # do something...
      print $in-&gt;contents; # ...for example
    } elsif (class($in) eq &quot;HTTP::Response&quot;) {
      # do something
    }
  }
</pre> <h3>ON_DEBUG</h3>
<p>The &quot;on_debug&quot; method is available, as in:</p>

<pre>  use SOAP::Lite;
  my $client = SOAP::Lite
    -&gt;uri($NS)
    -&gt;proxy($HOST)
    -&gt;on_debug( sub { print @_; } );
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<p>Special thanks to O'Reilly publishing which has graciously allowed SOAP::Lite to republish and redistribute large excerpts from <i>Programming Web Services with Perl</i>, mainly the SOAP::Lite reference found in Appendix B.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2004 Paul Kulchenko. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHORS</h2>
<p>Paul Kulchenko (paulclinger@yahoo.com)</p>
<p>Randy J. Ray (rjray@blackperl.com)</p>
<p>Byrne Reese (byrne@majordojo.com)</p>
