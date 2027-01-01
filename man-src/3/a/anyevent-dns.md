---
title: "AnyEvent::DNS(3)"
name: "anyevent-dns"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-dns/"
description: "AnyEvent::DNS – fully asynchronous DNS resolution"
---

<p>AnyEvent::DNS – fully asynchronous DNS resolution</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent::DNS;
   
   my $cv = AnyEvent-&gt;condvar;
   AnyEvent::DNS::a "www.google.de", $cv;
   # ... later
   my @addrs = $cv-&gt;recv;</code></pre><h2>DESCRIPTION</h2>
<p>This module offers both a number of DNS convenience functions as well as a fully asynchronous and high-performance pure-perl stub resolver.</p>
<p>The stub resolver supports DNS over IPv4 and IPv6, UDP and TCP, optional EDNS0 support for up to 4kiB datagrams and automatically falls back to virtual circuit mode for large responses.</p> <h3>CONVENIENCE FUNCTIONS</h3>
<dl> 
<dt>AnyEvent::DNS::a $domain, $cb-&gt;(@addrs)</dt> 
<dd>Tries to resolve the given domain to IPv4 address(es).</dd> 
<dt>AnyEvent::DNS::aaaa $domain, $cb-&gt;(@addrs)</dt> 
<dd>Tries to resolve the given domain to IPv6 address(es).</dd> 
<dt>AnyEvent::DNS::mx $domain, $cb-&gt;(@hostnames)</dt> 
<dd>Tries to resolve the given domain into a sorted (lower preference value first) list of domain names.</dd> 
<dt>AnyEvent::DNS::ns $domain, $cb-&gt;(@hostnames)</dt> 
<dd>Tries to resolve the given domain name into a list of name servers.</dd> 
<dt>AnyEvent::DNS::txt $domain, $cb-&gt;(@hostnames)</dt> 
<dd>Tries to resolve the given domain name into a list of text records. Only the first text string per record will be returned. If you want all strings, you need to call the resolver manually:  <pre>   resolver-&gt;resolve ($domain =&gt; &quot;txt&quot;, sub {
      for my $record (@_) {
         my (undef, undef, undef, @txt) = @$record;
         # strings now in @txt
      }
   });
    </pre> </dd> 
<dt>AnyEvent::DNS::srv $service, $proto, $domain, $cb-&gt;(@srv_rr)</dt> 
<dd>Tries to resolve the given service, protocol and domain name into a list of service records. <p>Each $srv_rr is an array reference with the following contents: &quot;[$priority, $weight, $transport, $target]&quot;.</p> <p>They will be sorted with lowest priority first, then randomly distributed by weight as per RFC 2782.</p> <p>Example:</p>  <pre>   AnyEvent::DNS::srv &quot;sip&quot;, &quot;udp&quot;, &quot;schmorp.de&quot;, sub { ...
   # @_ = ( [10, 10, 5060, &quot;sip1.schmorp.de&quot; ] )
    </pre> </dd> 
<dt>AnyEvent::DNS::any $domain, $cb-&gt;(@rrs)</dt> 
<dd>Tries to resolve the given domain and passes all resource records found to the callback. Note that this uses a DNS &quot;ANY&quot; query, which, as of RFC 8482, are officially deprecated.</dd> 
<dt>AnyEvent::DNS::ptr $domain, $cb-&gt;(@hostnames)</dt> 
<dd>Tries to make a PTR lookup on the given domain. See &quot;reverse_lookup&quot; and &quot;reverse_verify&quot; if you want to resolve an IP address to a hostname instead.</dd> 
<dt>AnyEvent::DNS::reverse_lookup $ipv4_or_6, $cb-&gt;(@hostnames)</dt> 
<dd>Tries to reverse-resolve the given IPv4 or IPv6 address (in textual form) into its hostname(s). Handles V4MAPPED and V4COMPAT IPv6 addresses transparently.</dd> 
<dt>AnyEvent::DNS::reverse_verify $ipv4_or_6, $cb-&gt;(@hostnames)</dt> 
<dd>The same as &quot;reverse_lookup&quot;, but does forward-lookups to verify that the resolved hostnames indeed point to the address, which makes spoofing harder. <p>If you want to resolve an address into a hostname, this is the preferred method: The DNS records could still change, but at least this function verified that the hostname, at one point in the past, pointed at the IP address you originally resolved.</p> <p>Example:</p>  <pre>   AnyEvent::DNS::reverse_verify &quot;2001:500:2f::f&quot;, sub { print shift };
   # =&gt; f.root-servers.net
    </pre> </dd>
</dl> <h3>LOW-LEVEL DNS EN-/DECODING FUNCTIONS</h3>
<dl> 
<dt>$AnyEvent::DNS::EDNS0</dt> 
<dd>This variable decides whether dns_pack automatically enables EDNS0 support. By default, this is disabled (0), unless overridden by $ENV{PERL_ANYEVENT_EDNS0}, but when set to 1, AnyEvent::DNS will use EDNS0 in all requests.</dd> 
<dt>$pkt = AnyEvent::DNS::dns_pack $dns</dt> 
<dd>Packs a perl data structure into a DNS packet. Reading RFC 1035 is strongly recommended, then everything will be totally clear. Or maybe not. <p>Resource records are not yet encodable.</p> <p>Examples:</p>  <pre>   # very simple request, using lots of default values:
   { rd =&gt; 1, qd =&gt; [ [ &quot;host.domain&quot;, &quot;a&quot;] ] }
  
   # more complex example, showing how flags etc. are named:
  
   {
      id =&gt; 10000,
      op =&gt; &quot;query&quot;,
      rc =&gt; &quot;nxdomain&quot;,
  
      # flags
      qr =&gt; 1,
      aa =&gt; 0,
      tc =&gt; 0,
      rd =&gt; 0,
      ra =&gt; 0,
      ad =&gt; 0,
      cd =&gt; 0,
  
      qd =&gt; [@rr], # query section
      an =&gt; [@rr], # answer section
      ns =&gt; [@rr], # authority section
      ar =&gt; [@rr], # additional records section
   }
    </pre> </dd> 
<dt>$dns = AnyEvent::DNS::dns_unpack $pkt</dt> 
<dd>Unpacks a DNS packet into a perl data structure. <p>Examples:</p>  <pre>   # an unsuccessful reply
   {
     'qd' =&gt; [
               [ 'ruth.plan9.de.mach.uni-karlsruhe.de', '*', 'in' ]
             ],
     'rc' =&gt; 'nxdomain',
     'ar' =&gt; [],
     'ns' =&gt; [
               [
                 'uni-karlsruhe.de',
                 'soa',
                 'in',
                 600,
                 'netserv.rz.uni-karlsruhe.de',
                 'hostmaster.rz.uni-karlsruhe.de',
                 2008052201, 10800, 1800, 2592000, 86400
               ]
             ],
     'tc' =&gt; '',
     'ra' =&gt; 1,
     'qr' =&gt; 1,
     'id' =&gt; 45915,
     'aa' =&gt; '',
     'an' =&gt; [],
     'rd' =&gt; 1,
     'op' =&gt; 'query',
     '__' =&gt; '&lt;original dns packet&gt;',
   }
   
   # a successful reply
   
   {
     'qd' =&gt; [ [ 'www.google.de', 'a', 'in' ] ],
     'rc' =&gt; 0,
     'ar' =&gt; [
               [ 'a.l.google.com', 'a', 'in', 3600, '209.85.139.9' ],
               [ 'b.l.google.com', 'a', 'in', 3600, '64.233.179.9' ],
               [ 'c.l.google.com', 'a', 'in', 3600, '64.233.161.9' ],
             ],
     'ns' =&gt; [
               [ 'l.google.com', 'ns', 'in', 3600, 'a.l.google.com' ],
               [ 'l.google.com', 'ns', 'in', 3600, 'b.l.google.com' ],
             ],
     'tc' =&gt; '',
     'ra' =&gt; 1,
     'qr' =&gt; 1,
     'id' =&gt; 64265,
     'aa' =&gt; '',
     'an' =&gt; [
               [ 'www.google.de', 'cname', 'in', 3600, 'www.google.com' ],
               [ 'www.google.com', 'cname', 'in', 3600, 'www.l.google.com' ],
               [ 'www.l.google.com', 'a', 'in', 3600, '66.249.93.104' ],
               [ 'www.l.google.com', 'a', 'in', 3600, '66.249.93.147' ],
             ],
     'rd' =&gt; 1,
     'op' =&gt; 0,
     '__' =&gt; '&lt;original dns packet&gt;',
   }
    </pre> </dd>
</dl>
<p><i>Extending DNS Encoder and Decoder</i></p>
<p>This section describes an <i>experimental</i> method to extend the DNS encoder and decoder with new opcode, rcode, class and type strings, as well as resource record decoders.</p>
<p>Since this is experimental, it can change, as anything can change, but this interface is expe ctedc to be relatively stable and was stable during the whole existence of &quot;AnyEvent::DNS&quot; so far.</p>
<p>Note that, since changing the decoder or encoder might break existing code, you should either be sure to control for this, or only temporarily change these values, e.g. like so:</p>

<pre>   my $decoded = do {
      local $AnyEvent::DNS::opcode_str{7} = &quot;yxrrset&quot;;
      AnyEvent::DNS::dns_unpack $mypkt
   };
</pre>
<dl> 
<dt>%AnyEvent::DNS::opcode_id, %AnyEvent::DNS::opcode_str</dt> 
<dd>Two hashes that map lowercase opcode strings to numerical id's (For the encoder), or vice versa (for the decoder). Example: add a new opcode string &quot;notzone&quot;.  <pre>   $AnyEvent::DNS::opcode_id{notzone} = 10;
   $AnyEvent::DNS::opcode_str{10} = 'notzone';
    </pre> </dd> 
<dt>%AnyEvent::DNS::rcode_id, %AnyEvent::DNS::rcode_str</dt> 
<dd>Same as above, for for rcode values.</dd> 
<dt>%AnyEvent::DNS::class_id, %AnyEvent::DNS::class_str</dt> 
<dd>Same as above, but for resource record class names/values.</dd> 
<dt>%AnyEvent::DNS::type_id, %AnyEvent::DNS::type_str</dt> 
<dd>Same as above, but for resource record type names/values.</dd> 
<dt>%AnyEvent::DNS::dec_rr</dt> 
<dd>This hash maps resource record type values to code references. When decoding, they are called with $_ set to the undecoded data portion and $ofs being the current byte offset. of the record. You should have a look at the existing implementations to understand how it works in detail, but here are two examples: <p>Decode an A record. A records are simply four bytes with one byte per address component, so the decoder simply unpacks them and joins them with dots in between:</p>  <pre>   $AnyEvent::DNS::dec_rr{1} = sub { join &quot;.&quot;, unpack &quot;C4&quot;, $_ };
    </pre> <p>Decode a CNAME record, which contains a potentially compressed domain name.</p>  <pre>   package AnyEvent::DNS; # for %dec_rr, $ofsd and &amp;_dec_name
   $dec_rr{5} = sub { local $ofs = $ofs - length; _dec_name };
    </pre> </dd>
</dl> <h3>THE AnyEvent::DNS RESOLVER CLASS</h3>
<p>This is the class which does the actual protocol work.</p>
<dl> 
<dt>AnyEvent::DNS::resolver</dt> 
<dd>This function creates and returns a resolver that is ready to use and should mimic the default resolver for your system as good as possible. It is used by AnyEvent itself as well. <p>It only ever creates one resolver and returns this one on subsequent calls - see $AnyEvent::DNS::RESOLVER, below, for details.</p> <p>Unless you have special needs, prefer this function over creating your own resolver object.</p> <p>The resolver is created with the following parameters:</p>  <pre>   untaint          enabled
   max_outstanding  $ENV{PERL_ANYEVENT_MAX_OUTSTANDING_DNS} (default 10)
    </pre> <p>&quot;os_config&quot; will be used for OS-specific configuration, unless $ENV{PERL_ANYEVENT_RESOLV_CONF} is specified, in which case that file gets parsed.</p> </dd> 
<dt>$AnyEvent::DNS::RESOLVER</dt> 
<dd>This variable stores the default resolver returned by &quot;AnyEvent::DNS::resolver&quot;, or &quot;undef&quot; when the default resolver hasn't been instantiated yet. <p>One can provide a custom resolver (e.g. one with caching functionality) by storing it in this variable, causing all subsequent resolves done via &quot;AnyEvent::DNS::resolver&quot; to be done via the custom one.</p> </dd> 
<dt>$resolver = new AnyEvent::DNS key =&gt; value...</dt> 
<dd>Creates and returns a new resolver. <p>The following options are supported:</p> </dd>
</dl> <dl> 
<dt>server =&gt; [...]</dt> 
<dd>A list of server addresses (default: &quot;v127.0.0.1&quot; or &quot;::1&quot;) in network format (i.e. as returned by &quot;AnyEvent::Socket::parse_address&quot; - both IPv4 and IPv6 are supported).</dd> 
<dt>timeout =&gt; [...]</dt> 
<dd>A list of timeouts to use (also determines the number of retries). To make three retries with individual time-outs of 2, 5 and 5 seconds, use &quot;[2, 5, 5]&quot;, which is also the default.</dd> 
<dt>search =&gt; [...]</dt> 
<dd>The default search list of suffixes to append to a domain name (default: none).</dd> 
<dt>ndots =&gt; $integer</dt> 
<dd>The number of dots (default: 1) that a name must have so that the resolver tries to resolve the name without any suffixes first.</dd> 
<dt>max_outstanding =&gt; $integer</dt> 
<dd>Most name servers do not handle many parallel requests very well. This option limits the number of outstanding requests to $integer (default: 10), that means if you request more than this many requests, then the additional requests will be queued until some other requests have been resolved.</dd> 
<dt>reuse =&gt; $seconds</dt> 
<dd>The number of seconds (default: 300) that a query id cannot be re-used after a timeout. If there was no time-out then query ids can be reused immediately.</dd> 
<dt>untaint =&gt; $boolean</dt> 
<dd>When true, then the resolver will automatically untaint results, and might also ignore certain environment variables.</dd>
</dl> 
<dl> 
<dt>$resolver-&gt;parse_resolv_conf ($string)</dt> 
<dd>Parses the given string as if it were a <i>resolv.conf</i> file. The following directives are supported (but not necessarily implemented). <p>&quot;#&quot;- and &quot;;&quot;-style comments, &quot;nameserver&quot;, &quot;domain&quot;, &quot;search&quot;, &quot;sortlist&quot;, &quot;options&quot; (&quot;timeout&quot;, &quot;attempts&quot;, &quot;ndots&quot;).</p> <p>Everything else is silently ignored.</p> </dd> 
<dt>$resolver-&gt;os_config</dt> 
<dd>Tries so load and parse <i>/etc/resolv.conf</i> on portable operating systems. Tries various egregious hacks on windows to force the DNS servers and searchlist out of the system. <p>This method must be called at most once before trying to resolve anything.</p> </dd> 
<dt>$resolver-&gt;timeout ($timeout, ...)</dt> 
<dd>Sets the timeout values. See the &quot;timeout&quot; constructor argument (and note that this method expects the timeout values themselves, not an array-reference).</dd> 
<dt>$resolver-&gt;max_outstanding ($nrequests)</dt> 
<dd>Sets the maximum number of outstanding requests to $nrequests. See the &quot;max_outstanding&quot; constructor argument.</dd> 
<dt>$resolver-&gt;request ($req, $cb-&gt;($res))</dt> 
<dd>This is the main low-level workhorse for sending DNS requests. <p>This function sends a single request (a hash-ref formatted as specified for &quot;dns_pack&quot;) to the configured nameservers in turn until it gets a response. It handles timeouts, retries and automatically falls back to virtual circuit mode (TCP) when it receives a truncated reply. It does not handle anything else, such as the domain searchlist or relative names - use &quot;-&gt;resolve&quot; for that.</p> <p>Calls the callback with the decoded response packet if a reply was received, or no arguments in case none of the servers answered.</p> </dd> 
<dt>$resolver-&gt;resolve ($qname, $qtype, %options, $cb-&gt;(@rr))</dt> 
<dd>Queries the DNS for the given domain name $qname of type $qtype. <p>A $qtype is either a numerical query type (e.g. 1 for A records) or a lowercase name (you have to look at the source to see which aliases are supported, but all types from RFC 1035, &quot;aaaa&quot;, &quot;srv&quot;, &quot;spf&quot; and a few more are known to this module). A $qtype of &quot;*&quot; is supported and means &quot;any&quot; record type.</p> <p>The callback will be invoked with a list of matching result records or none on any error or if the name could not be found.</p> <p>CNAME chains (although illegal) are followed up to a length of 10.</p> <p>The callback will be invoked with arraryefs of the form &quot;[$name, $type, $class, $ttl, @data&quot;], where $name is the domain name, $type a type string or number, $class a class name, $ttl is the remaining time-to-live and @data is resource-record-dependent data, in seconds. For &quot;a&quot; records, this will be the textual IPv4 addresses, for &quot;ns&quot; or &quot;cname&quot; records this will be a domain name, for &quot;txt&quot; records these are all the strings and so on.</p> <p>All types mentioned in RFC 1035, &quot;aaaa&quot;, &quot;srv&quot;, &quot;naptr&quot; and &quot;spf&quot; are decoded. All resource records not known to this module will have the raw &quot;rdata&quot; field as fifth array element.</p> <p>Note that this resolver is just a stub resolver: it requires a name server supporting recursive queries, will not do any recursive queries itself and is not secure when used against an untrusted name server.</p> <p>The following options are supported:</p> </dd>
</dl> <dl> 
<dt>search =&gt; [$suffix...]</dt> 
<dd>Use the given search list (which might be empty), by appending each one in turn to the $qname. If this option is missing then the configured &quot;ndots&quot; and &quot;search&quot; values define its value (depending on &quot;ndots&quot;, the empty suffix will be prepended or appended to that &quot;search&quot; value). If the $qname ends in a dot, then the searchlist will be ignored.</dd> 
<dt>accept =&gt; [$type...]</dt> 
<dd>Lists the acceptable result types: only result types in this set will be accepted and returned. The default includes the $qtype and nothing else. If this list includes &quot;cname&quot;, then CNAME-chains will not be followed (because you asked for the CNAME record).</dd> 
<dt>class =&gt; &quot;class&quot;</dt> 
<dd>Specify the query class (&quot;in&quot; for internet, &quot;ch&quot; for chaosnet and &quot;hs&quot; for hesiod are the only ones making sense). The default is &quot;in&quot;, of course.</dd>
</dl> <p>Examples:</p>

<pre>   # full example, you can paste this into perl:
   use Data::Dumper;
   use AnyEvent::DNS;
   AnyEvent::DNS::resolver-&gt;resolve (
      &quot;google.com&quot;, &quot;*&quot;, my $cv = AnyEvent-&gt;condvar);
   warn Dumper [$cv-&gt;recv];
   # shortened result:
   # [
   #   [ 'google.com', 'soa', 'in', 3600, 'ns1.google.com', 'dns-admin.google.com',
   #     2008052701, 7200, 1800, 1209600, 300 ],
   #   [
   #     'google.com', 'txt', 'in', 3600,
   #     'v=spf1 include:_netblocks.google.com ~all'
   #   ],
   #   [ 'google.com', 'a', 'in', 3600, '64.233.187.99' ],
   #   [ 'google.com', 'mx', 'in', 3600, 10, 'smtp2.google.com' ],
   #   [ 'google.com', 'ns', 'in', 3600, 'ns2.google.com' ],
   # ]
   # resolve a records:
   $res-&gt;resolve (&quot;ruth.plan9.de&quot;, &quot;a&quot;, sub { warn Dumper [@_] });
   # result:
   # [
   #   [ 'ruth.schmorp.de', 'a', 'in', 86400, '129.13.162.95' ]
   # ]
   # resolve any records, but return only a and aaaa records:
   $res-&gt;resolve (&quot;test1.laendle&quot;, &quot;*&quot;,
      accept =&gt; [&quot;a&quot;, &quot;aaaa&quot;],
      sub {
         warn Dumper [@_];
      }
   );
   # result:
   # [
   #   [ 'test1.laendle', 'a', 'in', 86400, '10.0.0.255' ],
   #   [ 'test1.laendle', 'aaaa', 'in', 60, '3ffe:1900:4545:0002:0240:0000:0000:f7e1' ]
   # ]
</pre> <dl> 
<dt>$resolver-&gt;wait_for_slot ($cb-&gt;($resolver))</dt> 
<dd>Wait until a free request slot is available and call the callback with the resolver object. <p>A request slot is used each time a request is actually sent to the nameservers: There are never more than &quot;max_outstanding&quot; of them.</p> <p>Although you can submit more requests (they will simply be queued until a request slot becomes available), sometimes, usually for rate-limiting purposes, it is useful to instead wait for a slot before generating the request (or simply to know when the request load is low enough so one can submit requests again).</p> <p>This is what this method does: The callback will be called when submitting a DNS request will not result in that request being queued. The callback may or may not generate any requests in response.</p> <p>Note that the callback will only be invoked when the request queue is empty, so this does not play well if somebody else keeps the request queue full at all times.</p> </dd>
</dl> <h2>AUTHOR</h2>
<pre>   Marc Lehmann &lt;schmorp@schmorp.de&gt;
   http://anyevent.schmorp.de
</pre>
