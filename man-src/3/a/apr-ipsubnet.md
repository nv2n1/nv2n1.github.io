---
title: "APR::IpSubnet(3)"
name: "apr-ipsubnet"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-ipsubnet/"
description: "APR::IpSubnet – Perl API for accessing APRs ip_subnet structures"
---

<p>APR::IpSubnet – Perl API for accessing APRs ip_subnet structures</p> <h2>Synopsis</h2>
<pre><code>  use APR::IpSubnet ();
  
  my $ipsub = APR::IpSubnet-&gt;new($pool, "127.0.0.1");
  $ok = $ipsub-&gt;test($sock_addr);</code></pre><h2>Description</h2>
<p>&quot;APR::IpSubnet&quot; object represents a range of IP addresses (IPv4/IPv6). A socket connection can be matched against this range to test whether the IP it's coming from is inside or outside of this range.</p> <h2>API</h2>
<p>&quot;APR::IpSubnet&quot; provides the following functions and/or methods:</p> <h3>&quot;new&quot;</h3>
<p>Create an IP subnet represenation object</p>

<pre>  $ipsubnet = APR::IpSubnet-&gt;new($pool, $ip);
  $ipsubnet = APR::IpSubnet-&gt;new($pool, $ip, $mask_or_numbits);
</pre>
<dl> 
<dt>obj: &quot;APR::IpSubnet&quot; (class name)</dt> 
 
<dt>arg1: $pool ( &quot;APR::Pool object&quot; )</dt> 
 
<dt>arg2: $ip ( string )</dt> 
<dd>IP address in one of the two formats: IPv4 (e.g. <i>&quot;127.0.0.1&quot;</i>) or IPv6 (e.g. <i>&quot;::1&quot;</i>). IPv6 addresses are accepted only if APR has the IPv6 support enabled.</dd> 
<dt>opt arg3: $mask_or_numbits ( string )</dt> 
<dd>An optional IP mask (e.g. <i>&quot;255.0.0.0&quot;</i>) or number of bits (e.g. <i>&quot;15&quot;</i>). <p>If none provided, the default is not to mask off.</p> </dd> 
<dt>ret: $ret ( &quot;APR::IpSubnet object&quot; )</dt> 
<dd>The IP-subnet object</dd> 
<dt>excpt: &quot;APR::Error&quot;</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;test&quot;</h3>
<p>Test the IP address in the socket address object against a pre-built ip-subnet representation.</p>

<pre>  $ret = $ipsub-&gt;test($sockaddr);
</pre>
<dl> 
<dt>obj: $ipsub ( &quot;APR::IpSubnet object&quot; )</dt> 
<dd>The ip-subnet representation</dd> 
<dt>arg1: $sockaddr ( &quot;APR::SockAddr object&quot; )</dt> 
<dd>The socket address to test</dd> 
<dt>ret: $ret ( boolean )</dt> 
<dd>true if the socket address is within the subnet, false otherwise</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method is used for testing whether or not an address is within a subnet. It's used by module &quot;mod_access&quot; to check whether the client IP fits into the IP range, supplied by &quot;Allow&quot;/&quot;Deny&quot; directives.</p>
<p>Example:</p>
<p>Allow accesses only from the localhost (IPv4):</p>

<pre>  use APR::IpSubnet ();
  use Apache2::Connection ();
  use Apache2::RequestRec ();
  my $ipsub = APR::IpSubnet-&gt;new($r-&gt;pool, &quot;127.0.0.1&quot;);
  ok $ipsub-&gt;test($r-&gt;connection-&gt;remote_addr);
</pre> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
