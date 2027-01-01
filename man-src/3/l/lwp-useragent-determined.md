---
title: "LWP::UserAgent::Determined(3)"
name: "lwp-useragent-determined"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-useragent-determined/"
description: "LWP::UserAgent::Determined – a virtual browser that retries errors"
---

<p>LWP::UserAgent::Determined – a virtual browser that retries errors</p> <h2>SYNOPSIS</h2>
<pre><code>  use strict;
  use LWP::UserAgent::Determined;
  my $browser = LWP::UserAgent::Determined-&gt;new;
  my $response = $browser-&gt;get($url, headers... );</code></pre><h2>DESCRIPTION</h2>
<p>This class works just like LWP::UserAgent (and is based on it, by being a subclass of it), except that when you use it to get a web page but run into a possibly-temporary error (like a DNS lookup timeout), it'll wait a few seconds and retry a few times.</p>
<p>It also adds some methods for controlling exactly what errors are considered retry-worthy and how many times to wait and for how many seconds, but normally you needn't bother about these, as the default settings are relatively sane.</p> <h2>METHODS</h2>
<p>This module inherits all of LWP::UserAgent's methods, and adds the following.</p>
<dl> 
<dt>$timing_string = $browser-&gt;<b>timing()</b>;</dt> 
 
<dt>$browser-&gt;timing( &quot;10,30,90&quot; )</dt> 
<dd>The &quot;timing&quot; method gets or sets the string that controls how many times it should retry, and how long the pauses should be. <p>If you specify empty-string, this means not to retry at all.</p> <p>If you specify a string consisting of a single number, like &quot;10&quot;, that means that if the first request doesn't succeed, then &quot;$browser-&gt;get(...)&quot; (or any other method based on &quot;request&quot; or &quot;simple_request&quot;) should wait 10 seconds and try again (and if that fails, then it's final).</p> <p>If you specify a string with several numbers in it (like &quot;10,30,90&quot;), then that means $browser can <i>re</i>try as that many times (i.e., one initial try, <i>plus</i> a maximum of the three retries, because three numbers there), and that it should wait first those numbers of seconds each time. So &quot;$browser-&gt;timing( &quot;10,30,90&quot; )&quot; basically means:</p>  <pre>  try the request; return it unless it's a temporary-looking error;
  sleep 10;
  retry the request; return it unless it's a temporary-looking error;
  sleep 30;
  retry the request; return it unless it's a temporary-looking error;
  sleep 90  the request;
  return it;
    </pre> <p>The default value is &quot;1,3,15&quot;.</p> </dd> 
<dt>$http_codes_hr = $browser-&gt;<b>codes_to_determinate()</b>;</dt> 
<dd>This returns the hash that is the set of HTTP codes that merit a retry (like 500 and 408, but unlike 404 or 200). You can delete or add entries like so;  <pre>  $http_codes_hr = $browser-&gt;codes_to_determinate();
  delete $http_codes_hr-&gt;{408};
  $http_codes_hr-&gt;{567} = 1;
    </pre> <p>(You can actually set a whole new hashset with &quot;$browser-&gt;codes_to_determinate($new_hr)&quot;, but there's usually no benefit to that as opposed to the above.)</p> <p>The current default is 408 (Timeout) plus some 5xx codes.</p> </dd> 
<dt>$browser-&gt;<b>before_determined_callback()</b></dt> 
 
<dt>$browser-&gt;before_determined_callback( \&amp;some_routine );</dt> 
 
<dt>$browser-&gt;<b>after_determined_callback()</b></dt> 
 
<dt>$browser-&gt;after_determined_callback( \&amp;some_routine );</dt> 
<dd>These read (first two) or set (second two) callbacks that are called before the actual HTTP/FTP/etc request is made. By default, these are set to undef, meaning nothing special is called. If you want to alter try requests, or inspect responses before any retrying is considered, you can set up these callbacks. <p>The arguments passed to these routines are:</p> </dd>
</dl> <dl> 
<dt>0: the current $browser object</dt> 
 
<dt>1: an arrayref to the list of timing pauses (based on $browser-&gt;timing)</dt> 
 
<dt>2: the duration of the number of seconds we'll pause if this request fails this time, or undef if this is the last chance.</dt> 
 
<dt>3: the value of $browser-&gt;codes_to_determinate</dt> 
 
<dt>4: an arrayref of the arguments we pass to LWP::UserAgent::simple_request (the first of which is the request object)</dt> 
 
<dt>(5): And, only for after_determined_callback, the response we just got.</dt> 

</dl> <p>Example use:</p>

<pre>  $browser-&gt;before_determined_callback( sub {
    print &quot;Trying &quot;, $_[4][0]-&gt;uri, &quot; ...\n&quot;;
  });
</pre> <h2>IMPLEMENTATION</h2>
<p>This class works by overriding LWP::UserAgent's &quot;simple_request&quot; method with its own around-method that just loops. See the source of this module; it's straightforward. Relatively.</p> <h2>SEE ALSO</h2>
<p>LWP, LWP::UserAgent</p> <h2>COPYRIGHT AND DISCLAIMER</h2>
<p>Copyright 2004, Sean M. Burke, all rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Originally created by Sean M. Burke, &quot;sburke@cpan.org&quot;</p>
<p>Currently maintained by Jesse Vincent &quot;jesse@fsck.com&quot;</p>
