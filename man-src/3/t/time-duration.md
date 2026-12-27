---
title: "Time::Duration(3)"
name: "time-duration"
section: "3"
letter: "t"
url: "/docs/linux/man/3-time-duration/"
description: "Time::Duration – rounded or exact English expression of durations"
---

<p>Time::Duration – rounded or exact English expression of durations</p> <h2>SYNOPSIS</h2>
<p>Example use in a program that ends by noting its runtime:</p><pre><code>  my $start_time = time();
  use Time::Duration;
  
  # then things that take all that time, and then ends:
  print "Runtime ", duration(time() - $start_time), ".\n";</code></pre><p>Example use in a program that reports age of a file:</p><pre><code>  use Time::Duration;
  my $file = 'that_file';
  my $age = $^T - (stat($file))[9];  # 9 = modtime
  print "$file was modified ", ago($age);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions for expressing durations in rounded or exact terms.</p>
<p>In the first example in the Synopsis, using duration($interval_seconds):</p>
<p>If the &quot;time() - $start_time&quot; is 3 seconds, this prints &quot;Runtime: <b>3 seconds</b>.&quot;. If it's 0 seconds, it's &quot;Runtime: <b>0 seconds</b>.&quot;. If it's 1 second, it's &quot;Runtime: <b>1 second</b>.&quot;. If it's 125 seconds, you get &quot;Runtime: <b>2 minutes and 5 seconds</b>.&quot;. If it's 3820 seconds (which is exactly 1h, 3m, 40s), you get it rounded to fit within two expressed units: &quot;Runtime: <b>1 hour and 4 minutes</b>.&quot;. Using duration_exact instead would return &quot;Runtime: <b>1 hour, 3 minutes, and 40 seconds</b>&quot;.</p>
<p>In the second example in the Synopsis, using ago($interval_seconds):</p>
<p>If the $age is 3 seconds, this prints &quot;<i>file</i> was modified <b>3 seconds ago</b>&quot;. If it's 0 seconds, it's &quot;<i>file</i> was modified <b>just now</b>&quot;, as a special case. If it's 1 second, it's &quot;from <b>1 second ago</b>&quot;. If it's 125 seconds, you get &quot;<i>file</i> was modified <b>2 minutes and 5 seconds ago</b>&quot;. If it's 3820 seconds (which is exactly 1h, 3m, 40s), you get it rounded to fit within two expressed units: &quot;<i>file</i> was modified <b>1 hour and 4 minutes ago</b>&quot;. Using ago_exact instead would return &quot;<i>file</i> was modified <b>1 hour, 3 minutes, and 40 seconds</b> <b>ago</b>&quot;. And if the file's modtime is, surprisingly, three seconds into the future, $age is -3, and you'll get the equally and appropriately surprising &quot;<i>file</i> was modified <b>3 seconds from now</b>.&quot;</p> <h2>MILLISECOND MODE</h2>
<p>By default, this module assumes input is an integer representing number of seconds and only emits results based on the integer part of any floating-point values passed to it. However, if you set the variable $Time::Duration::MILLISECOND to any true value, then the methods will interpret inputs as floating-point numbers and will emit results containing information about the number of milliseconds in the value.</p>
<p>For example, &quot;duration(1.021)&quot; will return <b>1 second and 21 milliseconds</b> in this mode.</p>
<p>Millisecond mode is not enabled by default because this module sees heavy use and existing users of it may be relying on its implicit truncation of non-integer arguments.</p> <h2>FUNCTIONS</h2>
<p>This module provides all the following functions, which are all exported by default when you call &quot;use Time::Duration;&quot;.</p>
<dl> 
<dt>duration($seconds)</dt> 
 
<dt>duration($seconds, $precision)</dt> 
<dd>Returns English text expressing the approximate time duration of abs($seconds), with at most &quot;$precision || 2&quot; expressed units. (That is, duration($seconds) is the same as duration($seconds,2).) <p>For example, duration(120) or duration(-120) is &quot;2 minutes&quot;. And <b>duration</b>(0) is &quot;0 seconds&quot;.</p> <p>The precision figure means that no more than that many units will be used in expressing the time duration. For example, 31,629,659 seconds is a duration of <i>exactly</i> 1 year, 1 day, 2 hours, and 59 seconds (assuming 1 year = exactly 365 days, as we do assume in this module). However, if you wanted an approximation of this to at most two expressed (i.e., nonzero) units, it would round it and truncate it to &quot;1 year and 1 day&quot;. Max of 3 expressed units would get you &quot;1 year, 1 day, and 2 hours&quot;. Max of 4 expressed units would get you &quot;1 year, 1 day, 2 hours, and 59 seconds&quot;, which happens to be exactly true. Max of 5 (or more) expressed units would get you the same, since there are only four nonzero units possible in for that duration.</p> </dd> 
<dt>duration_exact($seconds)</dt> 
<dd>Same as duration($seconds), except that the returned value is an exact (unrounded) expression of $seconds. For example, duration_exact(31629659) returns &quot;1 year, 1 day, 2 hours, and 59 seconds later&quot;, which is <i>exactly</i> true.</dd> 
<dt>ago($seconds)</dt> 
 
<dt>ago($seconds, $precision)</dt> 
<dd>For a positive value of seconds, this prints the same as &quot;duration($seconds, [$precision]) . ' ago'&quot;. For example, ago(120) is &quot;2 minutes ago&quot;. For a negative value of seconds, this prints the same as &quot;duration($seconds, [$precision]) . ' from now'&quot;. For example, ago(-120) is &quot;2 minutes from now&quot;. As a special case, <b>ago</b>(0) returns &quot;right now&quot;.</dd> 
<dt>ago_exact($seconds)</dt> 
<dd>Same as ago($seconds), except that the returned value is an exact (unrounded) expression of $seconds.</dd> 
<dt>from_now($seconds)</dt> 
 
<dt>from_now($seconds, $precision)</dt> 
 
<dt>from_now_exact($seconds)</dt> 
<dd>The same as ago(-$seconds), ago(-$seconds, $precision), ago_exact(-$seconds). For example, from_now(120) is &quot;2 minutes from now&quot;.</dd> 
<dt>later($seconds)</dt> 
 
<dt>later($seconds, $precision)</dt> 
<dd>For a positive value of seconds, this prints the same as &quot;duration($seconds, [$precision]) . ' later'&quot;. For example, ago(120) is &quot;2 minutes later&quot;. For a negative value of seconds, this prints the same as &quot;duration($seconds, [$precision]) . ' earlier'&quot;. For example, later(-120) is &quot;2 minutes earlier&quot;. As a special case, <b>later</b>(0) returns &quot;right then&quot;.</dd> 
<dt>later_exact($seconds)</dt> 
<dd>Same as later($seconds), except that the returned value is an exact (unrounded) expression of $seconds.</dd> 
<dt>earlier($seconds)</dt> 
 
<dt>earlier($seconds, $precision)</dt> 
 
<dt>earlier_exact($seconds)</dt> 
<dd>The same as later(-$seconds), later(-$seconds, $precision), later_exact(-$seconds). For example, earlier(120) is &quot;2 minutes earlier&quot;.</dd> 
<dt>concise( <i>function(</i> ... ) )</dt> 
<dd>Concise takes the string output of one of the above functions and makes it more concise. For example, &quot;ago(4567)&quot; returns &quot;1 hour and 16 minutes ago&quot;, but &quot;concise(ago(4567))&quot; returns &quot;1h16m ago&quot;.</dd>
</dl> <h2>I18N/L10N NOTES</h2>
<p>Little of the internals of this module are English-specific. See source and/or contact me if you're interested in making a localized version for some other language than English.</p> <h2>BACKSTORY</h2>
<p>I wrote the basic &quot;ago()&quot; function for use in Infobot (&quot;http://www.infobot.org&quot;), because I was tired of this sort of response from the Purl Infobot:</p>

<pre>  me&gt; Purl, seen Woozle?
  &lt;Purl&gt; Woozle was last seen on #perl 20 days, 7 hours, 32 minutes
  and 40 seconds ago, saying: Wuzzle!
</pre>
<p>I figured if it was 20 days ago, I don't care about the seconds. So once I had written &quot;ago()&quot;, I abstracted the code a bit and got all the other functions.</p> <h2>CAVEAT</h2>
<p>This module calls a durational &quot;year&quot; an interval of exactly 365 days of exactly 24 hours each, with no provision for leap years or monkey business with 23/25 hour days (much less leap seconds!). But since the main work of this module is approximation, that shouldn't be a great problem for most purposes.</p> <h2>SEE ALSO</h2>
<p>Time::Elapsed - similarly converts durations to natural language, but in addition to English also supports Danish, German, French, and Turkish.</p>
<p>Date::Interval, which is similarly named, but does something rather different.</p>
<p><i>Star Trek: The Next Generation</i> (1987-1994), where the character Data would express time durations like &quot;1 year, 20 days, 22 hours, 59 minutes, and 35 seconds&quot; instead of rounding to &quot;1 year and 21 days&quot;. This is because no-one ever told him to use Time::Duration.</p> <h2>COPYRIGHT AND DISCLAIMER</h2>
<p>Copyright 2013, Sean M. Burke &quot;sburke@cpan.org&quot;; Avi Finkel, &quot;avi@finkel.org&quot;, all rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Original author Sean M. Burke, &quot;sburke@cpan.org&quot;.</p>
<p>Then maintained by Avi Finkel, &quot;avi@finkel.org&quot;.</p>
<p>Currently maintained by Neil Bowers, &quot;neilb@cpan.org&quot;.</p>
