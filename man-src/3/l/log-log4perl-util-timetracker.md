---
title: "Log::Log4perl::Util::TimeTracker(3)"
name: "log-log4perl-util-timetracker"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-util-timetracker/"
description: "Log::Log4perl::Util::TimeTracker – Track time elapsed"
---

<p>Log::Log4perl::Util::TimeTracker – Track time elapsed</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Log4perl::Util::TimeTracker;
  my $timer = Log::Log4perl::Util::TimeTracker-&gt;new();
    # equivalent to Time::HiRes::gettimeofday(), regardless
    # if Time::HiRes is present or not. 
  my($seconds, $microseconds) = $timer-&gt;gettimeofday();
    # reset internal timer
  $timer-&gt;reset();
    # return milliseconds since last reset
  $msecs = $timer-&gt;milliseconds();
    # return milliseconds since last call
  $msecs = $timer-&gt;delta_milliseconds();</code></pre><h2>DESCRIPTION</h2>
<p>This utility module helps tracking time elapsed for PatternLayout's date and time placeholders. Its accuracy depends on the availability of the Time::HiRes module. If it's available, its granularity is milliseconds, if not, seconds.</p>
<p>The most common use of this module is calling the <b>gettimeofday()</b> method:</p>

<pre>  my($seconds, $microseconds) = $timer-&gt;gettimeofday();
</pre>
<p>It returns seconds and microseconds of the current epoch time. If Time::HiRes is installed, it will simply defer to its <b>gettimeofday()</b> function, if it's missing, <b>time()</b> will be called instead and $microseconds will always be 0.</p>
<p>To measure time elapsed in milliseconds, use the <b>reset()</b> method to reset the timer to the current time, followed by one or more calls to the <b>milliseconds()</b> method:</p>

<pre>    # reset internal timer
  $timer-&gt;reset();
    # return milliseconds since last reset
  $msecs = $timer-&gt;milliseconds();
</pre>
<p>On top of the time span between the last reset and the current time, the module keeps track of the time between calls to <b>delta_milliseconds()</b>:</p>

<pre>  $msecs = $timer-&gt;delta_milliseconds();
</pre>
<p>On the first call, this will return the number of milliseconds since the last <b>reset()</b>, on subsequent calls, it will return the time elapsed in milliseconds since the last call to <b>delta_milliseconds()</b> instead. Note that <b>reset()</b> also resets the time of the last call.</p>
<p>The internal timer of this module gets its time input from the POSIX <b>time()</b> function, or, if the Time::HiRes module is available, from its <b>gettimeofday()</b> function. To figure out which one it is, use</p>

<pre>    if( $timer-&gt;hires_available() ) {
        print &quot;Hooray, we get real milliseconds!\n&quot;;
    } else {
        print &quot;Milliseconds are just bogus\n&quot;;
    }
</pre>
<p>For testing purposes, a different time source can be provided, so test suites can simulate time passing by without actually having to wait:</p>

<pre>  my $start_time = time();
  my $timer = Log::Log4perl::Util::TimeTracker-&gt;new(
          time_function =&gt; sub {
              return $start_time++;
          },
  );
</pre>
<p>Every call to $timer-&gt;<b>epoch()</b> will then return a time value that is one second ahead of the value returned on the previous call. This also means that every call to <b>delta_milliseconds()</b> will return a value that exceeds the value returned on the previous call by 1000.</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
