---
title: "Mail::SpamAssassin::DnsResolver(3)"
name: "mail-spamassassin-dnsresolver"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-dnsresolver/"
description: "Mail::SpamAssassin::DnsResolver – DNS resolution engine"
---

<p>Mail::SpamAssassin::DnsResolver – DNS resolution engine</p> <h2>DESCRIPTION</h2>
<p>This is a DNS resolution engine for SpamAssassin, implemented in order to reduce file descriptor usage by Net::DNS and avoid a response collision bug in that module.</p> <h2>METHODS</h2>
<dl> 
<dt>$res-&gt;<b>load_resolver()</b></dt> 
<dd>Load the &quot;Net::DNS::Resolver&quot; object. Returns 0 if Net::DNS cannot be used, 1 if it is available.</dd> 
<dt>$resolver = $res-&gt;<b>get_resolver()</b></dt> 
<dd>Return the &quot;Net::DNS::Resolver&quot; object.</dd> 
<dt>$res-&gt;<b>configured_nameservers()</b></dt> 
<dd>Get a list of nameservers as configured by dns_server directives or as provided by Net::DNS, typically from /etc/resolv.conf</dd> 
<dt>$res-&gt;<b>available_nameservers()</b></dt> 
<dd>Get or set a list of currently available nameservers, which is typically a known-to-be-good subset of configured nameservers</dd> 
<dt>$res-&gt;<b>connect_sock()</b></dt> 
<dd>Re-connect to the first nameserver listed in &quot;/etc/resolv.conf&quot; or similar platform-dependent source, as provided by &quot;Net::DNS&quot;.</dd> 
<dt>$res-&gt;<b>get_sock()</b></dt> 
<dd>Return the &quot;IO::Socket::INET&quot; object used to communicate with the nameserver.</dd> 
<dt>$packet = new_dns_packet ($domain, $type, $class)</dt> 
<dd>A wrapper for Net::DNS::Packet::new() which traps a die thrown by it. <p>To use this, change calls to &quot;Net::DNS::Resolver::bgsend&quot; from:</p>  <pre>    $res-&gt;bgsend($domain, $type);
    </pre> <p>to:</p>  <pre>    $res-&gt;bgsend(Mail::SpamAssassin::DnsResolver::new_dns_packet($domain, $type, $class));
    </pre> </dd> 
<dt>$id = $res-&gt;bgsend($domain, $type, $class, $cb)</dt> 
<dd>DIRECT USE DISCOURAGED, please use bgsend_and_start_lookup in plugins. <p>Quite similar to &quot;Net::DNS::Resolver::bgsend&quot;, except that when a reply packet eventually arrives, and &quot;poll_responses&quot; is called, the callback sub reference $cb will be called.</p> <p>Note that $type and $class may be &quot;undef&quot;, in which case they will default to &quot;A&quot; and &quot;IN&quot;, respectively.</p> <p>The callback sub will be called with three arguments -- the packet that was delivered, and an id string that fingerprints the query packet and the expected reply. The third argument is a timestamp (Unix time, floating point), captured at the time the packet was collected. It is expected that a closure callback be used, like so:</p>  <pre>  my $id = $self-&gt;{resolver}-&gt;bgsend($domain, $type, undef, sub {
        my ($reply, $reply_id, $timestamp) = @_;
        $self-&gt;got_a_reply($reply, $reply_id);
      });
    </pre> <p>The callback can ignore the reply as an invalid packet sent to the listening port if the reply id does not match the return value from bgsend.</p> </dd> 
<dt>$id = $res-&gt;<b>bgread()</b></dt> 
<dd>Similar to &quot;Net::DNS::Resolver::bgread&quot;. Reads a DNS packet from a supplied socket, decodes it, and returns a Net::DNS::Packet object if successful. Dies on error.</dd> 
<dt>$nfound = $res-&gt;<b>poll_responses()</b></dt> 
<dd>See if there are any &quot;bgsend&quot; reply packets ready, and return the number of such packets delivered to their callbacks.</dd> 
<dt>$res-&gt;<b>bgabort()</b></dt> 
<dd>Call this to release pending requests from memory, when aborting backgrounded requests, or when the scan is complete. &quot;Mail::SpamAssassin::PerMsgStatus::check&quot; calls this before returning.</dd> 
<dt>$packet = $res-&gt;send($name, $type, $class)</dt> 
<dd>Emulates Net::DNS::Resolver::send(). <p>This subroutine is a simple synchronous leftover from SpamAssassin version 3.3 and does not participate in packet query caching and callback grouping as implemented by <b>AsyncLoop::bgsend_and_start_lookup()</b>. As such it should be avoided for mainstream usage. Currently used through Mail::SPF::Server by the SPF plugin.</p> </dd> 
<dt>$res-&gt;<b>errorstring()</b></dt> 
<dd>Little more than a stub for callers expecting this from &quot;Net::DNS::Resolver&quot;. <p>If called immediately after a call to $res-&gt;send this will return &quot;query timed out&quot; if the $res-&gt;send DNS query timed out. Otherwise &quot;unknown error or no error&quot; will be returned.</p> <p>No other errors are reported.</p> </dd> 
<dt>$res-&gt;<b>finish_socket()</b></dt> 
<dd>Reset socket when done with it.</dd> 
<dt>$res-&gt;<b>finish()</b></dt> 
<dd>Clean up for destruction.</dd>
</dl>
