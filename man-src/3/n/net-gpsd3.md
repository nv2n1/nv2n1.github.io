---
title: "Net::GPSD3(3)"
name: "net-gpsd3"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-gpsd3/"
description: "Net::GPSD3 – Interface to the gpsd server daemon protocol versions 3 (JSON)."
---

<p>Net::GPSD3 – Interface to the gpsd server daemon protocol versions 3 (JSON).</p> <h2>SYNOPSIS</h2>
<h3>Watch Interface</h3><pre><code>  use Net::GPSD3;
  my $gpsd=Net::GPSD3-&gt;new;
  $gpsd-&gt;watch;</code></pre><p>One Liner</p><pre><code>  perl -MNet::GPSD3 -e 'Net::GPSD3-&gt;new-&gt;watch'</code></pre><h3>Poll Interface</h3><pre><code>  use Net::GPSD3;
  use Data::Dumper qw{Dumper};
  my $gpsd=Net::GPSD3-&gt;new;
  my $poll=$gpsd-&gt;poll;
  print Dumper($poll);</code></pre><p>One Liner</p><pre><code>  perl -MNet::GPSD3 -e 'printf "Protocol: %s\n", Net::GPSD3-&gt;new-&gt;poll-&gt;parent-&gt;cache-&gt;VERSION-&gt;protocol;'
  Protocol: 3.4</code></pre><h3>POE Interface</h3><p>See Net::GPSD3::POE</p><h2>DESCRIPTION</h2>
<p>Net::GPSD3 provides an object client interface to the gpsd server daemon utilizing the version 3 protocol. gpsd is an open source GPS daemon from http://www.catb.org/gpsd/ Support for Version 3 of the protocol (JSON) was added to the daemon in version 2.90. If your daemon is before 2.90 (protocol 2.X), please use the Net::GPSD package.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>Returns a new Net::GPSD3 object.</p>

<pre>  my $gpsd=Net::GPSD3-&gt;new;
  my $gpsd=Net::GPSD3-&gt;new(host=&gt;&quot;127.0.0.1&quot;, port=&gt;2947); #defaults
</pre> <h2>METHODS</h2> <h3>host</h3>
<p>Sets or returns the current gpsd host.</p>

<pre> my $host=$obj-&gt;host;
</pre> <h3>port</h3>
<p>Sets or returns the current gpsd TCP port.</p>

<pre> my $port=$obj-&gt;port;
</pre> <h3>poll</h3>
<p>Sends a Poll request to the gpsd server and returns a Net::GPSD3::Return::POLL object. The method also populates the cache object with the Net::GPSD3::Return::VERISON and Net::GPSD3::Return::DEVICES objects.</p>

<pre>  my $poll=$gpsd-&gt;poll; #isa Net::GPSD3::Return::POLL object
</pre>
<p>Note: In order to use the poll method consistently you should run the GPSD daemon as a service. You may also need to run the daemon with the &quot;-n&quot; option.</p> <h3>watch</h3>
<p>Calls all handlers that are registered in the handler method.</p>

<pre>  $gpsd-&gt;watch;  #will not return unless something goes wrong.
</pre> <h3>addHandler</h3>
<p>Adds handlers to the handler list.</p>

<pre>  $gpsd-&gt;addHandler(\&amp;myHandler);
  $gpsd-&gt;addHandler(\&amp;myHandler1, \&amp;myHandler2);
</pre>
<p>A handler is a sub reference where the first argument is a Net::GPSD3::Return::* object.</p> <h3>handlers</h3>
<p>List of handlers that are called in order to process objects from the gpsd wathcer stream.</p>

<pre>  my @handler=$gpsd-&gt;handlers; #()
  my $handler=$gpsd-&gt;handlers; #[]
</pre> <h3>cache</h3>
<p>Returns the Net::GPSD3::Cache caching object.</p> <h2>METHODS Internal</h2> <h3>default_handler</h3> <h3>socket</h3>
<p>Returns the cached IO::Socket::INET6 object</p>

<pre>  my $socket=$gpsd-&gt;socket;  #try to reconnect on failure
</pre> <h3>json</h3>
<p>Returns the cached JSON::XS object</p> <h3>decode</h3>
<p>Returns a perl data structure given a JSON formated string.</p>

<pre>  my %data=$gpsd-&gt;decode($string); #()
  my $data=$gpsd-&gt;decode($string); #{}
</pre> <h3>encode</h3>
<p>Returns a JSON string from a perl data structure</p> <h3>constructor</h3>
<p>Constructs a class object by lazy loading the classes.</p>

<pre>  my $obj=$gpsd-&gt;constructor(%$data);
  my $obj=$gpsd-&gt;constructor(class=&gt;&quot;DEVICE&quot;,
                             string=&gt;'{...}',
                             ...);
</pre>
<p>Returns and object in the Net::GPSD3::Return::* namespace.</p> <h2>BUGS</h2>
<p>Log on RT and Send to gpsd-dev email list</p>
<p>There are no two GPS devices that are alike. Each GPS device has a different GPSD signature as well. If your GPS device does not work out of the box with this package, please send me a log of your devices JSON sentences.</p>

<pre>  echo '?POLL;' | nc 127.0.0.1 2947
  echo '?WATCH={&quot;enable&quot;:true,&quot;json&quot;:true};' | socat -t10 stdin stdout | nc 127.0.0.1 2947
</pre> <h2>SUPPORT</h2>
<p>DavisNetworks.com supports all Perl applications including this package.</p>
<p>Try gpsd-dev email list</p> <h2>AUTHOR</h2>
<pre>  Michael R. Davis
  CPAN ID: MRDVT
  STOP, LLC
  domain=&gt;michaelrdavis,tld=&gt;com,account=&gt;perl
  http://www.stopllc.com/
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software licensed under the...</p>

<pre>  The BSD License
</pre>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Net::GPSD, Net::GPSD3::POE, GPS::Point, JSON::XS, IO::Socket::INET6, DateTime</p>
