---
title: "LWP::Online(3)"
name: "lwp-online"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-online/"
description: "LWP::Online – Does your process have access to the web"
---

<p>LWP::Online – Does your process have access to the web</p> <h2>SYNOPSIS</h2>
<pre><code>  use LWP::Online 'online';
  
  # "Is the internet working?"
  die "NO INTARWWEB!!!" unless online();
  
  # The above means something like this
  unless ( online('http') ) {
      die "No basic http access to the web";
  }
  
  # Special syntax for use in test scripts that need
  # "real" access to the internet. Scripts will automatically
  # skip if connection fails.
  use LWP::Online ':skip_all';
  use Test::More tests =&gt; 4; #after LWP::Online</code></pre><h2>DESCRIPTION</h2>
<p>This module attempts to answer, as accurately as it can, one of the nastiest technical questions there is.</p>
<p><b>Am I on the internet?</b></p>
<p>The answer is useful in a wide range of decisions. For example...</p>
<p><i>Should my test scripts run the online portion of the tests or</i> <i>just skip them?</i></p>
<p><i>Do I try to fetch fresh data from the server?</i></p>
<p><i>If my request to the server breaks, is it because I'm offline, or</i> <i>because the server is offline?</i></p>
<p>And so on, and so forth.</p>
<p>But a host of networking and security issues make this problem very difficult. There are firewalls, proxies (both well behaved and badly behaved). We might not have DNS. We might not have a network card at all!</p>
<p>You might have network access, but only to a for-money wireless network that responds to ever HTTP request with a page asking you to enter your credit card details for paid access. Which means you don't &quot;REALLY&quot; have access.</p>
<p>The mere nature of the question makes it practically unsolvable.</p>
<p>But with the answer being so useful, and the only other alternative being to ask the user &quot;duh... are you online?&quot; (when you might not have a user at all) it's my gut feeling that it is worthwhile at least making an attempt to solve the problem, if only in a limited way.</p> <h3>Why LWP::Online? Why not Net::Online?</h3>
<p>The nice thing about LWP::Online is that LWP deals with a whole range of different transports, and is very commonly installed. HTTP, HTTPS, FTP, and so on and so forth.</p>
<p>Attempting to do a more generalised Net::Online that might also check for SSH and so on would end up most likely having to install a whole bunch of modules that you most likely will never use.</p>
<p>So LWP forms a nice base on which to write a module that covers most of the situations in which you might care, while keeping the dependency overhead down to a minimum.</p> <h3>Scope</h3>
<p>&quot;Am I online?&quot; is inherently an Open Problem.</p>
<p>That is, it's a problem that had no clean permanent solution, and for which you could just keep writing more and more functionality indefinitely, asymtotically approaching 100% correctness but never reaching it.</p>
<p>And so this module is intended to do as good a job as possible, without having to resort to asking any human questions (who may well get it wrong anyway), and limiting itself to a finite amount of programming work and a reasonable level of memory overhead to load the code.</p>
<p>It is thus understood the module will <b>never</b> be perfect, and that if any new functionality is desired, it needs to be able to implemented by the person that desires the new behaviour, and in a reasonably small amount of additional code.</p>
<p>This module is also <b>not</b> intended to compensate for malicious behaviour of any kind, it is quite possible that some malicious person might proxy fake versions of sites that pass our content checks and then proceed to show you other bad pages.</p> <h3>Test Mode</h3>
<pre>  use LWP::Online ':skip_all';
</pre>
<p>As a convenience when writing tests scripts base on Test::More, the special ':skip_all' param can be provided when loading <b>LWP::Online</b>.</p>
<p>This implements the functional equivalent of the following.</p>

<pre>  BEGIN {
    require Test::More;
    unless ( LWP::Online::online() ) {
      Test::More-&gt;import(
        skip_all =&gt; 'Test requires a working internet connection'
      );
    }
  }
</pre>
<p>The :skip_all special import flag can be mixed with regular imports.</p> <h2>FUNCTIONS</h2> <h3>online</h3>
<pre>  # Default check (uses http)
  online() or die &quot;No Internet&quot;;
  
  # The above is equivalent to
  online('http') or die &quot;No Internet&quot;;
</pre>
<p>The importable <b>online</b> function is the main functionality provided by <b>LWP::Online</b>. It takes a single optional transport name ('http' by default) and checks that LWP connectivity is available for that transport.</p>
<p>Because it is intended as a Do What You Mean function, it checks not only that a network connection is available, and http requests return content, but also that it returns the CORRECT content instead of unexpected content supplied by a man in the middle.</p>
<p>For example, many wireless connections require login or payment, and will return a service provider page for any URI that you attempt to fetch.</p>
<p>The set of websites used for the testing is the Google, Amazon, Yahoo and CNN websites. The check is for a copyright statement on their homepage, and the function returns true as soon as two of the website return correctly, making the method relatively redundant.</p>
<p>Returns true if the computer is &quot;online&quot; (has a working connection via LWP) or false if not.</p> <h3>offline</h3>
<p>The importable <b>offline</b> function is provided as a convenience.</p>
<p>It provides a simple pass-through (including any params) to the <b>online</b> function, but with a negated result.</p> <h2>TO DO</h2>
<p>- Add more transport types that can be checked, somehow keeping the code growth under control.</p> <h2>SUPPORT</h2>
<p>This module is stored in an Open Repository at the following address.</p>
<p>&lt;http://svn.ali.as/cpan/trunk/LWP-Online&gt;</p>
<p>Write access to the repository is made available automatically to any published CPAN author, and to most other volunteers on request.</p>
<p>If you are able to submit your bug report in the form of new (failing) unit tests (which for this module will be extremely difficult), or can apply your fix directly instead of submitting a patch, you are <b>strongly</b> encouraged to do so as the author currently maintains over 100 modules and it can take some time to deal with non-Critical bug reports or patches.</p>
<p>This will guarantee that your issue will be addressed in the next release of the module.</p>
<p>If you cannot provide a direct test or fix, or don't have time to do so, then regular bug reports are still accepted and appreciated via the CPAN bug tracker.</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=LWP-Online&gt;</p>
<p>For other issues, for commercial enhancement or support, or to have your write access enabled for the repository, contact the author at the email address above.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>LWP::Simple</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
