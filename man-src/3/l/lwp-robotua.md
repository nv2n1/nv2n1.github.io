---
title: "LWP::RobotUA(3)"
name: "lwp-robotua"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-robotua/"
description: "LWP::RobotUA – a class for well-behaved Web robots"
---

<p>LWP::RobotUA – a class for well-behaved Web robots</p> <h2>SYNOPSIS</h2>
<pre><code>  use LWP::RobotUA;
  my $ua = LWP::RobotUA-&gt;new('my-robot/0.1', 'me@foo.com');
  $ua-&gt;delay(10);  # be very nice -- max one hit every ten minutes!
  ...
  # Then just use it just like a normal LWP::UserAgent:
  my $response = $ua-&gt;get('http://whatever.int/...');
  ...</code></pre><h2>DESCRIPTION</h2>
<p>This class implements a user agent that is suitable for robot applications. Robots should be nice to the servers they visit. They should consult the <i>/robots.txt</i> file to ensure that they are welcomed and they should not make requests too frequently.</p>
<p>But before you consider writing a robot, take a look at &lt;http://www.robotstxt.org/&gt;.</p>
<p>When you use an <i>LWP::RobotUA</i> object as your user agent, then you do not really have to think about these things yourself; &quot;robots.txt&quot; files are automatically consulted and obeyed, the server isn't queried too rapidly, and so on. Just send requests as you do when you are using a normal <i>LWP::UserAgent</i> object (using &quot;$ua-&gt;get(...)&quot;, &quot;$ua-&gt;head(...)&quot;, &quot;$ua-&gt;request(...)&quot;, etc.), and this special agent will make sure you are nice.</p> <h2>METHODS</h2>
<p>The LWP::RobotUA is a sub-class of LWP::UserAgent and implements the same methods. In addition the following methods are provided:</p> <h3>new</h3>
<pre>    my $ua = LWP::RobotUA-&gt;new( %options )
    my $ua = LWP::RobotUA-&gt;new( $agent, $from )
    my $ua = LWP::RobotUA-&gt;new( $agent, $from, $rules )
</pre>
<p>The LWP::UserAgent options &quot;agent&quot; and &quot;from&quot; are mandatory. The options &quot;delay&quot;, &quot;use_sleep&quot; and &quot;rules&quot; initialize attributes private to the RobotUA. If &quot;rules&quot; are not provided, then WWW::RobotRules is instantiated providing an internal database of <i>robots.txt</i>.</p>
<p>It is also possible to just pass the value of &quot;agent&quot;, &quot;from&quot; and optionally &quot;rules&quot; as plain positional arguments.</p> <h3>delay</h3>
<pre>    my $delay = $ua-&gt;delay;
    $ua-&gt;delay( $minutes );
</pre>
<p>Get/set the minimum delay between requests to the same server, in <i>minutes</i>. The default is 1 minute. Note that this number doesn't have to be an integer; for example, this sets the delay to 10 seconds:</p>

<pre>    $ua-&gt;delay(10/60);
</pre> <h3>use_sleep</h3>
<pre>    my $bool = $ua-&gt;use_sleep;
    $ua-&gt;use_sleep( $boolean );
</pre>
<p>Get/set a value indicating whether the UA should &quot;sleep&quot; in LWP::RobotUA if requests arrive too fast, defined as &quot;$ua-&gt;delay&quot; minutes not passed since last request to the given server. The default is true. If this value is false then an internal &quot;SERVICE_UNAVAILABLE&quot; response will be generated. It will have a &quot;Retry-After&quot; header that indicates when it is OK to send another request to this server.</p> <h3>rules</h3>
<pre>    my $rules = $ua-&gt;rules;
    $ua-&gt;rules( $rules );
</pre>
<p>Set/get which <i>WWW::RobotRules</i> object to use.</p> <h3>no_visits</h3>
<pre>    my $num = $ua-&gt;no_visits( $netloc )
</pre>
<p>Returns the number of documents fetched from this server host. Yeah I know, this method should probably have been named &quot;num_visits&quot; or something like that. :-(</p> <h3>host_wait</h3>
<pre>    my $num = $ua-&gt;host_wait( $netloc )
</pre>
<p>Returns the number of <i>seconds</i> (from now) you must wait before you can make a new request to this host.</p> <h3>as_string</h3>
<pre>    my $string = $ua-&gt;as_string;
</pre>
<p>Returns a string that describes the state of the UA. Mainly useful for debugging.</p> <h2>SEE ALSO</h2>
<p>LWP::UserAgent, WWW::RobotRules</p> <h2>COPYRIGHT</h2>
<p>Copyright 1996-2004 Gisle Aas.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
