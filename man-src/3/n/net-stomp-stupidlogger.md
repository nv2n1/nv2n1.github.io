---
title: "Net::Stomp::StupidLogger(3)"
name: "net-stomp-stupidlogger"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-stomp-stupidlogger/"
description: "Net::Stomp::StupidLogger – stub logger"
---

<p>Net::Stomp::StupidLogger – stub logger</p> <h2>DESCRIPTION</h2>
<p>This class implements a very simple logger-like object, that just delegates to carp.</p>
<p>By default, it logs at &quot;warn&quot; and above.</p>
<p>Net::Stomp used to use this, but now it just uses Log::Any, so this package is here just in case someone else was using it.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Constructor. You can pass a hashref with the log levels to enable / disable, like:</p>

<pre>  Net::Stomp::StupidLogger-&gt;new({debug=&gt;1}); # logs debug, warn,
                                             # error, fatal
  Net::Stomp::StupidLogger-&gt;new({warn=&gt;0}); # logs error, fatal
</pre> <h3>debug</h3> <h3>info</h3> <h3>warn</h3> <h3>error</h3> <h3>fatal</h3>
<pre>  $logger-&gt;warn('some',$message);
</pre>
<p>If the corresponding level is enabled, joins the arguments in a single string (no spaces added) and calls carp.</p> <h2>AUTHORS</h2>
<p>Gianni Ceccarelli &lt;dakkar@thenautilus.net&gt;</p> <h2>COPYRIGHT</h2>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>
