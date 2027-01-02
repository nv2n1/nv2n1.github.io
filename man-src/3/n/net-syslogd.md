---
title: "Net::Syslogd(3)"
name: "net-syslogd"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-syslogd/"
description: "Net::Syslogd – Perl implementation of Syslog Listener"
---

<p>Net::Syslogd – Perl implementation of Syslog Listener</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::Syslogd;
  my $syslogd = Net::Syslogd-&gt;new()
    or die "Error creating Syslogd listener: ", Net::Syslogd-&gt;error;
  while (1) {
      my $message = $syslogd-&gt;get_message();
      if (!defined($message)) {
          printf "$0: %s\n", Net::Syslogd-&gt;error;
          exit 1
      } elsif ($message == 0) {
          next
      }
      if (!defined($message-&gt;process_message())) {
          printf "$0: %s\n", Net::Syslogd-&gt;error
      } else {
          printf "%s\t%i\t%s\t%s\t%s\t%s\t%s\n",
                 $message-&gt;remoteaddr,
                 $message-&gt;remoteport,
                 $message-&gt;facility,
                 $message-&gt;severity,
                 $message-&gt;time,
                 $message-&gt;hostname,
                 $message-&gt;message
      }
  }</code></pre><h2>DESCRIPTION</h2>
<p>Net::Syslogd is a class implementing a simple Syslog listener in Perl. Net::Syslogd will accept messages on the default Syslog port (UDP 514) and attempt to decode them according to RFC 3164.</p> <h2>METHODS</h2> <h3><b>new()</b> - create a new Net::Syslogd object</h3>
<pre>  my $syslogd = Net::Syslogd-&gt;new([OPTIONS]);
</pre>
<p>Create a new Net::Syslogd object with OPTIONS as optional parameters. Valid options are:</p>

<pre>  Option     Description                            Default
  ------     -----------                            -------
  -Family    Address family IPv4/IPv6                  IPv4
               Valid values for IPv4:
                 4, v4, ip4, ipv4, AF_INET (constant)
               Valid values for IPv6:
                 6, v6, ip6, ipv6, AF_INET6 (constant)
  -LocalAddr Interface to bind to                       any
  -LocalPort Port to bind server to                     514
  -timeout   Timeout in seconds for socket               10
             operations and to wait for request
</pre>
<p><b>NOTE</b>: IPv6 requires IO::Socket::IP. Failback is IO::Socket::INET and only IPv4 support.</p>
<p>Allows the following accessors to be called.</p>
<p><i></i><b><i>server()</i></b><i> - return IO::Socket::IP object for server</i></p>

<pre>  $syslogd-&gt;server();
</pre>
<p>Return <b>IO::Socket::IP</b> object for the created server. All <b>IO::Socket::IP</b> accessors can then be called.</p> <h3><b>get_message()</b> - listen for Syslog message</h3>
<pre>  my $message = $syslogd-&gt;get_message([OPTIONS]);
</pre>
<p>Listen for Syslog messages. Timeout after default or user specified timeout set in &quot;new&quot; method and return '0'. If message is received before timeout, return is defined. Return is not defined if error encountered.</p>
<p>Valid options are:</p>

<pre>  Option     Description                            Default
  ------     -----------                            -------
  -maxsize   Max size in bytes of acceptable          65467
             message.
             Value can be integer 1 &lt;= # &lt;= 65467.
             Keywords: 'RFC'         = 1024
                       'recommended' = 2048
  -timeout   Timeout in seconds to wait for              10
             request.  Overrides value set with
             new().
</pre>
<p>Allows the following accessors to be called.</p>
<p><i></i><b><i>remoteaddr()</i></b><i> - return remote address from Syslog message</i></p>

<pre>  $message-&gt;remoteaddr();
</pre>
<p>Return remote address value from a received (&quot;get_message()&quot;) Syslog message. This is the address from the IP header on the UDP datagram.</p>
<p><i></i><b><i>remoteport()</i></b><i> - return remote port from Syslog message</i></p>

<pre>  $message-&gt;remoteport();
</pre>
<p>Return remote port value from a received (&quot;get_message()&quot;) Syslog message. This is the port from the IP header on the UDP datagram.</p>
<p><i></i><b><i>datagram()</i></b><i> - return datagram from Syslog message</i></p>

<pre>  $message-&gt;datagram();
</pre>
<p>Return the raw datagram from a received (&quot;get_message()&quot;) Syslog message.</p> <h3><b>process_message()</b> - process received Syslog message</h3>
<pre>  $message-&gt;process_message([OPTIONS]);
</pre>
<p>Process a received Syslog message according to RFC 3164 - or as close as possible. RFC 3164 format is as follows:</p>

<pre>  &lt;###&gt;Mmm dd hh:mm:ss hostname tag content
  |___||_____________| |______| |_________|
    |     Timestamp    Hostname   Message
    |
   Priority -&gt; (facility and severity)
</pre>
<p><b>NOTE:</b> This module parses the tag and content as a single field.</p>
<p>Called with one argument, interpreted as the datagram to process. Valid options are:</p>

<pre>  Option     Description                            Default
  ------     -----------                            -------
  -datagram  Datagram to process                    -Provided by
                                                     get_message()-
  -regex     Regular expression to parse received   -Provided in
             syslog message.                         this method-
             Keywords: 'RFC' = Strict RFC 3164
             Must include ()-matching:
               $1 = priority
               $2 = time
               $3 = hostname
               $4 = message
</pre>
<p><b>NOTE:</b> This uses a regex that parses RFC 3164 compliant syslog messages. It will also recoginize Cisco syslog messages (not fully RFC 3164 compliant) sent with 'timestamp' rather than 'uptime'.</p>
<p>This can also be called as a procedure if one is inclined to write their own UDP listener instead of using &quot;get_message()&quot;. For example:</p>

<pre>  $sock = IO::Socket::IP-&gt;new( blah blah blah );
  $sock-&gt;recv($datagram, 1500);
  # process datagram in $datagram variable
  $message = Net::Syslogd-&gt;process_message($datagram);
</pre>
<p>In either instantiation, allows the following accessors to be called.</p>
<p><i></i><b><i>priority()</i></b><i> - return priority from Syslog message</i></p>

<pre>  $message-&gt;priority();
</pre>
<p>Return priority value from a received and processed (&quot;process_message()&quot;) Syslog message. This is the raw priority number not decoded into facility and severity.</p>
<p><i></i><b><i>facility()</i></b><i> - return facility from Syslog message</i></p>

<pre>  $message-&gt;facility([1]);
</pre>
<p>Return facility value from a received and processed (&quot;process_message()&quot;) Syslog message. This is the text representation of the facility. For the raw number, use the optional boolean argument.</p>
<p><i></i><b><i>severity()</i></b><i> - return severity from Syslog message</i></p>

<pre>  $message-&gt;severity([1]);
</pre>
<p>Return severity value from a received and processed (&quot;process_message()&quot;) Syslog message. This is the text representation of the severity. For the raw number, use the optional boolean argument.</p>
<p><i></i><b><i>time()</i></b><i> - return time from Syslog message</i></p>

<pre>  $message-&gt;time();
</pre>
<p>Return time value from a received and processed (&quot;process_message()&quot;) Syslog message.</p>
<p><i></i><b><i>hostname()</i></b><i> - return hostname from Syslog message</i></p>

<pre>  $message-&gt;hostname();
</pre>
<p>Return hostname value from a received and processed (&quot;process_message()&quot;) Syslog message.</p>
<p><i></i><b><i>message()</i></b><i> - return message from Syslog message</i></p>

<pre>  $message-&gt;message();
</pre>
<p>Return message value from a received and processed (&quot;process_message()&quot;) Syslog message. Note this is the tag <b>and</b> msg field from a properly formatted RFC 3164 Syslog message.</p> <h3><b>error()</b> - return last error</h3>
<pre>  printf &quot;Error: %s\n&quot;, Net::Syslogd-&gt;error;
</pre>
<p>Return last error.</p> <h2>EXPORT</h2>
<p>None by default.</p> <h2>EXAMPLES</h2>
<p>This distribution comes with several scripts (installed to the default &quot;bin&quot; install directory) that not only demonstrate example uses but also provide functional execution.</p> <h2>LICENSE</h2>
<p>This software is released under the same terms as Perl itself. If you don't know what that means visit &lt;http://perl.com/&gt;.</p> <h2>AUTHOR</h2>
<p>Copyright (C) Michael Vincent 2010</p>
<p>&lt;http://www.VinsWorld.com&gt;</p>
<p>All rights reserved</p>
