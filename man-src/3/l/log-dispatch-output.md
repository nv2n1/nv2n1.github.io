---
title: "Log::Dispatch::Output(3)"
name: "log-dispatch-output"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatch-output/"
description: "Log::Dispatch::Output – Base class for all Log::Dispatch::* objects"
---

<p>Log::Dispatch::Output – Base class for all Log::Dispatch::* objects</p> <h2>VERSION</h2>
<p>version 2.71</p> <h2>SYNOPSIS</h2>
<pre><code>  package Log::Dispatch::MySubclass;
  use Log::Dispatch::Output;
  use base qw( Log::Dispatch::Output );
  sub new {
      my $proto = shift;
      my $class = ref $proto || $proto;
      my %p = @_;
      my $self = bless {}, $class;
      $self-&gt;_basic_init(%p);
      # Do more if you like
      return $self;
  }
  sub log_message {
      my $self = shift;
      my %p    = @_;
      # Do something with message in $p{message}
  }
  1;</code></pre><h2>DESCRIPTION</h2>
<p>This module is the base class from which all Log::Dispatch::* objects should be derived.</p> <h2>CONSTRUCTOR</h2>
<p>The constructor, &quot;new&quot;, must be overridden in a subclass. See Output Classes for a description of the common parameters accepted by this constructor.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>$output-&gt;_basic_init(%p)</h3>
<p>This should be called from a subclass's constructor. Make sure to pass the arguments in @_ to it. It sets the object's name and minimum level from the passed parameters It also sets up two other attributes which are used by other Log::Dispatch::Output methods, level_names and level_numbers. Subclasses will perform parameter validation in this method, and must also call the superclass's method.</p> <h3>$output-&gt;name</h3>
<p>Returns the object's name.</p> <h3>$output-&gt;min_level</h3>
<p>Returns the object's minimum log level.</p> <h3>$output-&gt;max_level</h3>
<p>Returns the object's maximum log level.</p> <h3>$output-&gt;accepted_levels</h3>
<p>Returns a list of the object's accepted levels (by name) from minimum to maximum.</p> <h3>$output-&gt;log( level =&gt; $, message =&gt; $ )</h3>
<p>Sends a message if the level is greater than or equal to the object's minimum level. This method applies any message formatting callbacks that the object may have.</p> <h3>$output-&gt;_should_log ($)</h3>
<p>This method is called from the &quot;log()&quot; method with the log level of the message to be logged as an argument. It returns a boolean value indicating whether or not the message should be logged by this particular object. The &quot;log()&quot; method will not process the message if the return value is false.</p> <h3>$output-&gt;_level_as_number ($)</h3>
<p>This method will take a log level as a string (or a number) and return the number of that log level. If not given an argument, it returns the calling object's log level instead. If it cannot determine the level then it will croak.</p> <h3>$output-&gt;add_callback( $code )</h3>
<p>Adds a callback (like those given during construction). It is added to the end of the list of callbacks.</p> <h3>$dispatch-&gt;remove_callback( $code )</h3>
<p>Remove the given callback from the list of callbacks.</p> <h2>SUBCLASSING</h2>
<p>This class should be used as the base class for all logging objects you create that you would like to work under the Log::Dispatch architecture. Subclassing is fairly trivial. For most subclasses, if you simply copy the code in the SYNOPSIS and then put some functionality into the &quot;log_message&quot; method then you should be all set. Please make sure to use the &quot;_basic_init&quot; method as described above.</p>
<p>The actual logging implementation should be done in a &quot;log_message&quot; method that you write. <b>Do not override </b><b>&quot;log&quot;</b><b>!</b>.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Log-Dispatch/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Log-Dispatch can be found at &lt;https://github.com/houseabsolute/Log-Dispatch&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2023 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
