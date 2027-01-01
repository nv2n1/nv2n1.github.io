---
title: "Devel::StackTrace(3)"
name: "devel-stacktrace"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-stacktrace/"
description: "Devel::StackTrace – An object representing a stack trace"
---

<p>Devel::StackTrace – An object representing a stack trace</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>SYNOPSIS</h2>
<pre><code>  use Devel::StackTrace;
  my $trace = Devel::StackTrace-&gt;new;
  print $trace-&gt;as_string; # like carp
  # from top (most recent) of stack to bottom.
  while ( my $frame = $trace-&gt;next_frame ) {
      print "Has args\n" if $frame-&gt;hasargs;
  }
  # from bottom (least recent) of stack to top.
  while ( my $frame = $trace-&gt;prev_frame ) {
      print "Sub: ", $frame-&gt;subroutine, "\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Devel::StackTrace&quot; module contains two classes, &quot;Devel::StackTrace&quot; and Devel::StackTrace::Frame. These objects encapsulate the information that can retrieved via Perl's &quot;caller&quot; function, as well as providing a simple interface to this data.</p>
<p>The &quot;Devel::StackTrace&quot; object contains a set of &quot;Devel::StackTrace::Frame&quot; objects, one for each level of the stack. The frames contain all the data available from &quot;caller&quot;.</p>
<p>This code was created to support my Exception::Class::Base class (part of Exception::Class) but may be useful in other contexts.</p> <h2>'TOP' AND 'BOTTOM' OF THE STACK</h2>
<p>When describing the methods of the trace object, I use the words 'top' and 'bottom'. In this context, the 'top' frame on the stack is the most recent frame and the 'bottom' is the least recent.</p>
<p>Here's an example:</p>

<pre>  foo();  # bottom frame is here
  sub foo {
     bar();
  }
  sub bar {
     Devel::StackTrace-&gt;new;  # top frame is here.
  }
</pre> <h2>METHODS</h2>
<p>This class provide the following methods:</p> <h3>Devel::StackTrace-&gt;new(%named_params)</h3>
<p>Returns a new Devel::StackTrace object.</p>
<p>Takes the following parameters:</p>
<ul> <li>frame_filter =&gt; $sub <p>By default, Devel::StackTrace will include all stack frames before the call to its constructor.</p> <p>However, you may want to filter out some frames with more granularity than 'ignore_package' or 'ignore_class' allow.</p> <p>You can provide a subroutine which is called with the raw frame data for each frame. This is a hash reference with two keys, &quot;caller&quot;, and &quot;args&quot;, both of which are array references. The &quot;caller&quot; key is the raw data as returned by Perl's &quot;caller&quot; function, and the &quot;args&quot; key are the subroutine arguments found in @DB::args.</p> <p>The filter should return true if the frame should be included, or false if it should be skipped.</p> </li> <li>filter_frames_early =&gt; $boolean <p>If this parameter is true, &quot;frame_filter&quot; will be called as soon as the stacktrace is created, and before refs are stringified (if &quot;unsafe_ref_capture&quot; is not set), rather than being filtered lazily when Devel::StackTrace::Frame objects are first needed.</p> <p>This is useful if you want to filter based on the frame's arguments and want to be able to examine object properties, for example.</p> </li> <li>ignore_package =&gt; $package_name OR \@package_names <p>Any frames where the package is one of these packages will not be on the stack.</p> </li> <li>ignore_class =&gt; $package_name OR \@package_names <p>Any frames where the package is a subclass of one of these packages (or is the same package) will not be on the stack.</p> <p>Devel::StackTrace internally adds itself to the 'ignore_package' parameter, meaning that the Devel::StackTrace package is <b>ALWAYS</b> ignored. However, if you create a subclass of Devel::StackTrace it will not be ignored.</p> </li> <li>skip_frames =&gt; $integer <p>This will cause this number of stack frames to be excluded from top of the stack trace. This prevents the frames from being captured at all, and applies before the &quot;frame_filter&quot;, &quot;ignore_package&quot;, or &quot;ignore_class&quot; options, even with &quot;filter_frames_early&quot;.</p> </li> <li>unsafe_ref_capture =&gt; $boolean <p>If this parameter is true, then Devel::StackTrace will store references internally when generating stacktrace frames.</p> <p><b>This option is very dangerous, and should never be used with exception</b> <b>objects</b>. Using this option will keep any objects or references alive past their normal lifetime, until the stack trace object goes out of scope. It can keep objects alive even after their &quot;DESTROY&quot; sub is called, resulting it it being called multiple times on the same object.</p> <p>If not set, Devel::StackTrace replaces any references with their stringified representation.</p> </li> <li>no_args =&gt; $boolean <p>If this parameter is true, then Devel::StackTrace will not store caller arguments in stack trace frames at all.</p> </li> <li>respect_overload =&gt; $boolean <p>By default, Devel::StackTrace will call &quot;overload::AddrRef&quot; to get the underlying string representation of an object, instead of respecting the object's stringification overloading. If you would prefer to see the overloaded representation of objects in stack traces, then set this parameter to true.</p> </li> <li>max_arg_length =&gt; $integer <p>By default, Devel::StackTrace will display the entire argument for each subroutine call. Setting this parameter causes truncates each subroutine argument's string representation if it is longer than this number of characters.</p> </li> <li>message =&gt; $string <p>By default, Devel::StackTrace will use 'Trace begun' as the message for the first stack frame when you call &quot;as_string&quot;. You can supply an alternative message using this option.</p> </li> <li>indent =&gt; $boolean <p>If this parameter is true, each stack frame after the first will start with a tab character, just like &quot;Carp::confess&quot;.</p> </li>
</ul> <h3>$trace-&gt;next_frame</h3>
<p>Returns the next Devel::StackTrace::Frame object on the stack, going down. If this method hasn't been called before it returns the first frame. It returns &quot;undef&quot; when it reaches the bottom of the stack and then resets its pointer so the next call to &quot;$trace-&gt;next_frame&quot; or &quot;$trace-&gt;prev_frame&quot; will work properly.</p> <h3>$trace-&gt;prev_frame</h3>
<p>Returns the next Devel::StackTrace::Frame object on the stack, going up. If this method hasn't been called before it returns the last frame. It returns undef when it reaches the top of the stack and then resets its pointer so the next call to &quot;$trace-&gt;next_frame&quot; or &quot;$trace-&gt;prev_frame&quot; will work properly.</p> <h3>$trace-&gt;reset_pointer</h3>
<p>Resets the pointer so that the next call to &quot;$trace-&gt;next_frame&quot; or &quot;$trace-&gt;prev_frame&quot; will start at the top or bottom of the stack, as appropriate.</p> <h3>$trace-&gt;frames</h3>
<p>When this method is called with no arguments, it returns a list of Devel::StackTrace::Frame objects. They are returned in order from top (most recent) to bottom.</p>
<p>This method can also be used to set the object's frames if you pass it a list of Devel::StackTrace::Frame objects.</p>
<p>This is useful if you want to filter the list of frames in ways that are more complex than can be handled by the &quot;$trace-&gt;filter_frames&quot; method:</p>

<pre>  $stacktrace-&gt;frames( my_filter( $stacktrace-&gt;frames ) );
</pre> <h3>$trace-&gt;frame($index)</h3>
<p>Given an index, this method returns the relevant frame, or undef if there is no frame at that index. The index is exactly like a Perl array. The first frame is 0 and negative indexes are allowed.</p> <h3>$trace-&gt;frame_count</h3>
<p>Returns the number of frames in the trace object.</p> <h3>$trace-&gt;as_string(\%p)</h3>
<p>Calls &quot;$frame-&gt;as_string&quot; on each frame from top to bottom, producing output quite similar to the Carp module's cluck/confess methods.</p>
<p>The optional &quot;\%p&quot; parameter only has one option. The &quot;max_arg_length&quot; parameter truncates each subroutine argument's string representation if it is longer than this number of characters.</p>
<p>If all the frames in a trace are skipped then this just returns the &quot;message&quot; passed to the constructor or the string &quot;Trace begun&quot;.</p> <h3>$trace-&gt;message</h3>
<p>Returns the message passed to the constructor. If this wasn't passed then this method returns &quot;undef&quot;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Devel-StackTrace/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Devel-StackTrace can be found at &lt;https://github.com/houseabsolute/Devel-StackTrace&gt;.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time (let's all have a chuckle at that together).</p>
<p>To donate, log into PayPal and send money to autarch@urth.org, or use the button at &lt;https://houseabsolute.com/foss-donations/&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Dagfinn Ilmari Mannsåker &lt;ilmari@ilmari.org&gt;</li> <li>David Cantrell &lt;david@cantrell.org.uk&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Ivan Bessarabov &lt;ivan@bessarabov.ru&gt;</li> <li>Mark Fowler &lt;mark@twoshortplanks.com&gt;</li> <li>Pali &lt;pali@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2000 - 2024 by David Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
