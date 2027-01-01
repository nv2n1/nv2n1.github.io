---
title: "Schedule::RateLimiter(3)"
name: "schedule-ratelimiter"
section: "3"
letter: "s"
url: "/docs/linux/man/3-schedule-ratelimiter/"
description: "Schedule::RateLimiter – prevent events from happening too quickly."
---

<p>Schedule::RateLimiter – prevent events from happening too quickly.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Schedule::RateLimiter;
  # Don't let this event happen more than 5 times in a 60 second period.
  my $throttle = Schedule::RateLimiter-&gt;new ( iterations =&gt; 5,
                                      seconds    =&gt; 60 );
  # Cycle forever, but not too fast.
  while ( 1 ) {
      $throttle-&gt;event();
      &amp;do_something;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a way to voluntarily restrict how many times a given action may take place within a specified time frame. Such a tool may be useful if you have written something which periodically polls some public resource and want to ensure that you do not overburden that resource with too many requests.</p>
<p>Initially, one might think that solving this problem would be as simple as sleeping for the number of seconds divided by the number of iterations in between each event. However, that would only be correct if the event took no time at all.</p>
<p>If you know exactly how much time each event is going to take then you could build an even more complicated one-liner such as this:</p>

<pre>  sleep( (seconds / iterations) - single_event_time )
</pre>
<p>This module is intended to address the other cases when the exact run-time of each event is unknown and variable. This module will try very hard to allow an event to happen as many times as possible without exceeding the specified bounds.</p>
<p>For example, suppose you want to write something that checks an 'incoming' directory once a minute for files and then does something with those files if it finds any. If it takes you two seconds to process those files, then you want to wait 58 seconds before polling the directory again. If it takes 30 seconds to process those files, then you only want to wait 30 seconds. And if it takes 3 minutes, then you want to poll the directory again immediately as soon as you are done.</p>

<pre>  my $throttle = Schedule::RateLimiter-&gt;new ( seconds =&gt; 60 );
  &amp;poll_and_process while ( $throttle-&gt;event );
</pre> <h2>METHODS</h2> <h3>&quot; new() &quot;</h3>
<p>Creates and returns a new Schedule::RateLimiter object.</p>
<p>The constructor takes up to three parameters:</p>
<ul> <li>block (default: true) <p>This parameter accepts a true or false value to set the default &quot;block&quot; behavior on future calls to <b>event()</b>. It makes it more convenient to turn blocking off for an entire object at a time.</p> </li> <li>iterations (default: 1) <p>This specifies the number of times an event may take place within the given time period. This must be a positive, non-zero integer.</p> </li> <li>seconds (required) <p>This specifies the minimum number of seconds that must transpire before we will allow (iterations + 1) events to happen. A value of 0 disables throttling. You may specify fractional time periods.</p> </li>
</ul>
<p><b>example</b>:</p>

<pre>  my $throttle = Schedule::RateLimiter-&gt;new ( iterations =&gt; 2,
                                      seconds    =&gt; 10 );
  # Event 1
  $throttle-&gt;event();
  # Event 2
  $throttle-&gt;event();
  # Event 3
  $throttle-&gt;event(); 
  # 10 seconds will have transpired since event 1 at this point.
  # Event 4
  $throttle-&gt;event(); 
  # 10 seconds will have transpired since event 2 at this point.
</pre> <h3>&quot; event() &quot;</h3>
<p>Called to signal the beginning of an event. This method will return true or false to indicate if it is ok to proceed with the event. This method uses Time::HiRes to do its calculations and sleeping, so the precision of this method will be the same as the precision of Time::HiRes on your platform.</p>
<p>Takes one (optional) parameter:</p>
<dl> 
<dt>•</dt> 
<dd>block (default: true) <p>If set to a false value, this method will do a non-blocking check to see if it is ok for the event to occur. If it is not ok, this method will return a false value and assume that the event did not take place. Otherwise, this method will return a true value and assume that the event did take place.</p> </dd>
</dl>
<p><b>example</b>:</p>

<pre>  # Stop when the code moves too fast.
  while ( 1 ) {
      if ($throttle-&gt;event( block =&gt; 0 )) {
          &amp;do_something;
      } else {
          die 'I went too fast!';
      }
  }
</pre> <h2>BUGS</h2>
<p>This module needs to keep a record of when every iteration took place, so if you are allowing a large number of iterations to happen in the given time period, this could potentially use a lot of memory.</p> <h2>KNOWN ISSUES</h2>
<p>If you have multiple iterations that typically happen very quickly, and you want to limit them in a long period of time, they will &quot;clump&quot; together. That is, they all happen at just about the same time, and then the system waits for a long period before doing the same &quot;clump&quot; again. That's just the nature of the best-fit algorithm. Anything that is done to try to separate single events with longer waits than necessary will potentially create a sub-optimal situation if an event in the future takes longer than expected. If you really want all of your events to start at even time periods apart from each other, then set the number of iterations to 1 and adjust the number of seconds accordingly.</p> <h2>AUTHOR</h2>
<p>Daniel J. Wright, &lt;wright@pair.com&gt;</p> <h2>SEE ALSO</h2>
<p>The POE module provides a more heavyweight solution to this problem as well.</p>
<p>perl.</p>
