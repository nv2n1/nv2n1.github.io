---
title: "Log::Dispatch(3)"
name: "log-dispatch"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatch/"
description: "Log::Dispatch – Dispatches messages to one or more outputs"
---

<p>Log::Dispatch – Dispatches messages to one or more outputs</p> <h2>VERSION</h2>
<p>version 2.71</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Dispatch;
  # Simple API
  #
  my $log = Log::Dispatch-&gt;new(
      outputs =&gt; [
          [ 'File',   min_level =&gt; 'debug', filename =&gt; 'logfile' ],
          [ 'Screen', min_level =&gt; 'warning' ],
      ],
  );
  $log-&gt;info('Blah, blah');
  # More verbose API
  #
  my $log = Log::Dispatch-&gt;new();
  $log-&gt;add(
      Log::Dispatch::File-&gt;new(
          name      =&gt; 'file1',
          min_level =&gt; 'debug',
          filename  =&gt; 'logfile'
      )
  );
  $log-&gt;add(
      Log::Dispatch::Screen-&gt;new(
          name      =&gt; 'screen',
          min_level =&gt; 'warning',
      )
  );
  $log-&gt;log( level =&gt; 'info', message =&gt; 'Blah, blah' );
  my $sub = sub { my %p = @_; return reverse $p{message}; };
  my $reversing_dispatcher = Log::Dispatch-&gt;new( callbacks =&gt; $sub );</code></pre><h2>DESCRIPTION</h2>
<p>This module manages a set of Log::Dispatch::* output objects that can be logged to via a unified interface.</p>
<p>The idea is that you create a Log::Dispatch object and then add various logging objects to it (such as a file logger or screen logger). Then you call the &quot;log&quot; method of the dispatch object, which passes the message to each of the objects, which in turn decide whether or not to accept the message and what to do with it.</p>
<p>This makes it possible to call single method and send a message to a log file, via email, to the screen, and anywhere else, all with very little code needed on your part, once the dispatching object has been created.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>Log::Dispatch-&gt;new(...)</h3>
<p>This method takes the following parameters:</p>
<ul> <li>outputs( [ [ class, params, ... ], [ class, params, ... ], ... ] ) <p>This parameter is a reference to a list of lists. Each inner list consists of a class name and a set of constructor params. The class is automatically prefixed with 'Log::Dispatch::' unless it begins with '+', in which case the string following '+' is taken to be a full classname. e.g.</p>  <pre>    outputs =&gt; [ [ 'File',          min_level =&gt; 'debug', filename =&gt; 'logfile' ],
                 [ '+My::Dispatch', min_level =&gt; 'info' ] ]
    </pre> <p>For each inner list, a new output object is created and added to the dispatcher (via the &quot;add()&quot; method).</p> <p>See &quot;OUTPUT CLASSES&quot; for the parameters that can be used when creating an output object.</p> </li> <li>callbacks( \&amp; or [ \&amp;, \&amp;, ... ] ) <p>This parameter may be a single subroutine reference or an array reference of subroutine references. These callbacks will be called in the order they are given and passed a hash containing the following keys:</p>  <pre> ( message =&gt; $log_message, level =&gt; $log_level )
    </pre> <p>In addition, any key/value pairs passed to a logging method will be passed onto your callback.</p> <p>The callbacks are expected to modify the message and then return a single scalar containing that modified message. These callbacks will be called when either the &quot;log&quot; or &quot;log_to&quot; methods are called and will only be applied to a given message once. If they do not return the message then you will get no output. Make sure to return the message!</p> </li>
</ul> <h3>$dispatch-&gt;<b>clone()</b></h3>
<p>This returns a <i>shallow</i> clone of the original object. The underlying output objects and callbacks are shared between the two objects. However any changes made to the outputs or callbacks that the object contains are not shared.</p> <h3>$dispatch-&gt;log( level =&gt; $, message =&gt; $ or \&amp; )</h3>
<p>Sends the message (at the appropriate level) to all the output objects that the dispatcher contains (by calling the &quot;log_to&quot; method repeatedly).</p>
<p>The level can be specified by name or by an integer from 0 (debug) to 7 (emergency).</p>
<p>This method also accepts a subroutine reference as the message argument. This reference will be called only if there is an output that will accept a message of the specified level.</p> <h3>$dispatch-&gt;debug (message), info (message), ...</h3>
<p>You may call any valid log level (including valid abbreviations) as a method with a single argument that is the message to be logged. This is converted into a call to the &quot;log&quot; method with the appropriate level.</p>
<p>For example:</p>

<pre> $log-&gt;alert('Strange data in incoming request');
</pre>
<p>translates to:</p>

<pre> $log-&gt;log( level =&gt; 'alert', message =&gt; 'Strange data in incoming request' );
</pre>
<p>If you pass an array to these methods, it will be stringified as is:</p>

<pre> my @array = ('Something', 'bad', 'is', 'here');
 $log-&gt;alert(@array);
 # is equivalent to
 $log-&gt;alert(&quot;@array&quot;);
</pre>
<p>You can also pass a subroutine reference, just like passing one to the &quot;log()&quot; method.</p> <h3>$dispatch-&gt;log_and_die( level =&gt; $, message =&gt; $ or \&amp; )</h3>
<p>Has the same behavior as calling &quot;log()&quot; but calls &quot;_die_with_message()&quot; at the end.</p>
<p>You can throw exception objects by subclassing this method.</p>
<p>If the &quot;carp_level&quot; parameter is present its value will be added to the current value of $Carp::CarpLevel.</p> <h3>$dispatch-&gt;log_and_croak( level =&gt; $, message =&gt; $ or \&amp; )</h3>
<p>A synonym for &quot;$dispatch-&quot;<b>log_and_die()</b>&gt;.</p> <h3>$dispatch-&gt;log_to( name =&gt; $, level =&gt; $, message =&gt; $ )</h3>
<p>Sends the message only to the named object. Note: this will not properly handle a subroutine reference as the message.</p> <h3>$dispatch-&gt;add_callback( $code )</h3>
<p>Adds a callback (like those given during construction). It is added to the end of the list of callbacks. Note that this can also be called on individual output objects.</p> <h3>$dispatch-&gt;remove_callback( $code )</h3>
<p>Remove the given callback from the list of callbacks. Note that this can also be called on individual output objects.</p> <h3>$dispatch-&gt;<b>callbacks()</b></h3>
<p>Returns a list of the callbacks in a given output.</p> <h3>$dispatch-&gt;level_is_valid( $string )</h3>
<p>Returns true or false to indicate whether or not the given string is a valid log level. Can be called as either a class or object method.</p> <h3>$dispatch-&gt;would_log( $string )</h3>
<p>Given a log level, returns true or false to indicate whether or not anything would be logged for that log level.</p> <h3>$dispatch-&gt;is_$level</h3>
<p>There are methods for every log level: &quot;is_debug()&quot;, &quot;is_warning()&quot;, etc.</p>
<p>This returns true if the logger will log a message at the given level.</p> <h3>$dispatch-&gt;add( Log::Dispatch::* OBJECT )</h3>
<p>Adds a new output object to the dispatcher. If an object of the same name already exists, then that object is replaced, with a warning if $^W is true.</p> <h3>$dispatch-&gt;remove($)</h3>
<p>Removes the output object that matches the name given to the remove method. The return value is the object being removed or undef if no object matched this.</p> <h3>$dispatch-&gt;<b>outputs()</b></h3>
<p>Returns a list of output objects.</p> <h3>$dispatch-&gt;output( $name )</h3>
<p>Returns the output object of the given name. Returns undef or an empty list, depending on context, if the given output does not exist.</p> <h3>$dispatch-&gt;_die_with_message( message =&gt; $, carp_level =&gt; $ )</h3>
<p>This method is used by &quot;log_and_die&quot; and will either <b>die()</b> or <b>croak()</b> depending on the value of &quot;message&quot;: if it's a reference or it ends with a new line then a plain die will be used, otherwise it will croak.</p> <h2>OUTPUT CLASSES</h2>
<p>An output class - e.g. Log::Dispatch::File or Log::Dispatch::Screen - implements a particular way of dispatching logs. Many output classes come with this distribution, and others are available separately on CPAN.</p>
<p>The following common parameters can be used when creating an output class. All are optional. Most output classes will have additional parameters beyond these, see their documentation for details.</p>
<ul> <li>name ($) <p>A name for the object (not the filename!). This is useful if you want to refer to the object later, e.g. to log specifically to it or remove it.</p> <p>By default a unique name will be generated. You should not depend on the form of generated names, as they may change.</p> </li> <li>min_level ($) <p>The minimum logging level this object will accept. Required.</p> </li> <li>max_level ($) <p>The maximum logging level this object will accept. By default the maximum is the highest possible level (which means functionally that the object has no maximum).</p> </li> <li>callbacks( \&amp; or [ \&amp;, \&amp;, ... ] ) <p>This parameter may be a single subroutine reference or an array reference of subroutine references. These callbacks will be called in the order they are given and passed a hash containing the following keys:</p>  <pre> ( message =&gt; $log_message, level =&gt; $log_level )
    </pre> <p>The callbacks are expected to modify the message and then return a single scalar containing that modified message. These callbacks will be called when either the &quot;log&quot; or &quot;log_to&quot; methods are called and will only be applied to a given message once. If they do not return the message then you will get no output. Make sure to return the message!</p> </li> <li>newline (0|1) <p>If true, a callback will be added to the end of the callbacks list that adds a newline to the end of each message. Default is false, but some output classes may decide to make the default true.</p> </li>
</ul> <h2>LOG LEVELS</h2>
<p>The log levels that Log::Dispatch uses are taken directly from the syslog man pages (except that I expanded them to full words). Valid levels are:</p>
<dl> 
<dt>debug</dt> 
 
<dt>info</dt> 
 
<dt>notice</dt> 
 
<dt>warning</dt> 
 
<dt>error</dt> 
 
<dt>critical</dt> 
 
<dt>alert</dt> 
 
<dt>emergency</dt> 

</dl>
<p>Alternately, the numbers 0 through 7 may be used (debug is 0 and emergency is 7). The syslog standard of 'err', 'crit', and 'emerg' is also acceptable. We also allow 'warn' as a synonym for 'warning'.</p> <h2>SUBCLASSING</h2>
<p>This module was designed to be easy to subclass. If you want to handle messaging in a way not implemented in this package, you should be able to add this with minimal effort. It is generally as simple as subclassing Log::Dispatch::Output and overriding the &quot;new&quot; and &quot;log_message&quot; methods. See the Log::Dispatch::Output docs for more details.</p>
<p>If you would like to create your own subclass for sending email then it is even simpler. Simply subclass Log::Dispatch::Email and override the &quot;send_email&quot; method. See the Log::Dispatch::Email docs for more details.</p>
<p>The logging levels that Log::Dispatch uses are borrowed from the standard UNIX syslog levels, except that where syslog uses partial words (&quot;err&quot;) Log::Dispatch also allows the use of the full word as well (&quot;error&quot;).</p> <h2>RELATED MODULES</h2> <h3>Log::Dispatch::DBI</h3>
<p>Written by Tatsuhiko Miyagawa. Log output to a database table.</p> <h3>Log::Dispatch::FileRotate</h3>
<p>Written by Mark Pfeiffer. Rotates log files periodically as part of its usage.</p> <h3>Log::Dispatch::File::Stamped</h3>
<p>Written by Eric Cholet. Stamps log files with date and time information.</p> <h3>Log::Dispatch::Jabber</h3>
<p>Written by Aaron Straup Cope. Logs messages via Jabber.</p> <h3>Log::Dispatch::Tk</h3>
<p>Written by Dominique Dumont. Logs messages to a Tk window.</p> <h3>Log::Dispatch::Win32EventLog</h3>
<p>Written by Arthur Bergman. Logs messages to the Windows event log.</p> <h3>Log::Log4perl</h3>
<p>An implementation of Java's log4j API in Perl. Log messages can be limited by fine-grained controls, and if they end up being logged, both native Log4perl and Log::Dispatch appenders can be used to perform the actual logging job. Created by Mike Schilli and Kevin Goess.</p> <h3>Log::Dispatch::Config</h3>
<p>Written by Tatsuhiko Miyagawa. Allows configuration of logging via a text file similar (or so I'm told) to how it is done with log4j. Simpler than Log::Log4perl.</p> <h3>Log::Agent</h3>
<p>A very different API for doing many of the same things that Log::Dispatch does. Originally written by Raphael Manfredi.</p> <h2>SEE ALSO</h2>
<p>Log::Dispatch::ApacheLog, Log::Dispatch::Email, Log::Dispatch::Email::MailSend, Log::Dispatch::Email::MailSender, Log::Dispatch::Email::MailSendmail, Log::Dispatch::Email::MIMELite, Log::Dispatch::File, Log::Dispatch::File::Locked, Log::Dispatch::Handle, Log::Dispatch::Output, Log::Dispatch::Screen, Log::Dispatch::Syslog</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Log-Dispatch/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Log-Dispatch can be found at &lt;https://github.com/houseabsolute/Log-Dispatch&gt;.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time (let's all have a chuckle at that together).</p>
<p>To donate, log into PayPal and send money to autarch@urth.org, or use the button at &lt;https://houseabsolute.com/foss-donations/&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Anirvan Chatterjee &lt;anirvan@users.noreply.github.com&gt;</li> <li>Carsten Grohmann &lt;mail@carstengrohmann.de&gt;</li> <li>Doug Bell &lt;doug@preaction.me&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Graham Ollis &lt;plicease@cpan.org&gt;</li> <li>Gregory Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>hartzell &lt;hartzell@alerce.com&gt;</li> <li>Joelle Maslak &lt;jmaslak@antelope.net&gt;</li> <li>Johann Rolschewski &lt;jorol@cpan.org&gt;</li> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Kerin Millar &lt;kfm@plushkava.net&gt;</li> <li>Kivanc Yazan &lt;kivancyazan@gmail.com&gt;</li> <li>Konrad Bucheli &lt;kb@open.ch&gt;</li> <li>Michael Schout &lt;mschout@gkg.net&gt;</li> <li>Olaf Alders &lt;olaf@wundersolutions.com&gt;</li> <li>Olivier Mengué &lt;dolmen@cpan.org&gt;</li> <li>Rohan Carly &lt;se456@rohan.id.au&gt;</li> <li>Ross Attrill &lt;ross.attrill@gmail.com&gt;</li> <li>Salvador Fandiño &lt;sfandino@yahoo.com&gt;</li> <li>Sergey Leschenko &lt;sergle.ua@gmail.com&gt;</li> <li>Slaven Rezic &lt;srezic@cpan.org&gt;</li> <li>Steve Bertrand &lt;steveb@cpan.org&gt;</li> <li>Whitney Jackson &lt;whitney.jackson@baml.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2023 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
