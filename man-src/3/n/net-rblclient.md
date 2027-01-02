---
title: "Net::RBLClient(3)"
name: "net-rblclient"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-rblclient/"
description: "Net::RBLClient – Queries multiple Realtime Blackhole Lists in parallel"
---

<p>Net::RBLClient – Queries multiple Realtime Blackhole Lists in parallel</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::RBLClient;
    my $rbl = Net::RBLClient-&gt;new;
    $rbl-&gt;lookup('211.101.236.160');
    my @listed_by = $rbl-&gt;listed_by;</code></pre><h2>DESCRIPTION</h2>
<p>This module is used to discover what RBL's are listing a particular IP address. It parallelizes requests for fast response.</p>
<p>An RBL, or Realtime Blackhole List, is a list of IP addresses meeting some criteria such as involvement in Unsolicited Bulk Email. Each RBL has its own criteria for addition and removal of addresses. If you want to block email or other traffic to/from your network based on one or more RBL's, you should carefully study the behavior of those RBL's before and during such blocking.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new( [ARGS] )</dt> 
<dd>Takes an optional hash of arguments:</dd>
</dl> <dl> 
<dt>lists</dt> 
<dd>An arraref of (sub)domains representing RBLs. In other words, each element in the array is a string similar to 'relays.somerbl.org'. Use this if you want to query a specific list of RBL's - if this argument is omitted, a large list of RBL's is queried.</dd> 
<dt>query_txt</dt> 
<dd>Set this to true if you want Net::RBLClient to also query for TXT records, in which many RBL's store additional information about the reason for including an IP address or links to pages that contain such information. You can then retrieve these information using the &quot;<b>txt_hash()</b>&quot; method.</dd> 
<dt>max_time</dt> 
<dd>The maximum time in seconds that the lookup function should take. In fact, the function can take up to &quot;max_time + timeout&quot; seconds. Max_time need not be integer. Of course, if the lookup returns due to max_time, some DNS replies will be missed. <p>Default: 8 seconds.</p> </dd> 
<dt>timeout</dt> 
<dd>The maximum time in seconds spent awaiting each DNS reply packet. The only reason to change this is if &quot;max_time&quot; is decreased to a small value. <p>Default: 1 second.</p> </dd> 
<dt>max_hits</dt> 
<dd>A hit is an affirmative response, stating that the IP address is on a certain list. If &quot;max_hits&quot; hits are received, &quot;lookup()&quot; returns immediately. This lets the calling program save time. <p>Default: 1000 (effectively out of the picture).</p> </dd> 
<dt>max_replies</dt> 
<dd>A reply from an RBL could be affirmative or negative. Either way, it counts towards &quot;max_replies&quot;. &quot;Lookup()&quot; returns when &quot;max_replies&quot; replies have been received.</dd> 
<dt>udp_maxlen</dt> 
<dd>The maximum number of bytes read from a DNS reply packet. There's probably no reason to change this. <p>Default: 4000</p> </dd> 
<dt>server</dt> 
<dd>The local nameserver to use for all queries. Should be either a resolvable hostname or a dotted quad IP address. <p>By default, the first nameserver in /etc/resolv.conf will be used.</p> </dd>
</dl>  <h2>METHODS</h2>
<dl> 
<dt>lookup( IPADDR )</dt> 
<dd>Lookup one IP address on all RBL's previously defined. The IP address must be expressed in dotted quad notation, like '1.2.3.4'. &quot;Lookup()&quot; returns 1.</dd> 
<dt><b>listed_by()</b></dt> 
<dd>Return an array of RBL's which block the specified IP. The RBL's are indicated via the (sub)domain used for DNS query. The calling program must first call &quot;lookup()&quot;.</dd> 
<dt><b>listed_hash()</b></dt> 
<dd>Return a hash whose keys are the RBL's which block the specified IP, represented as in &quot;listed_by()&quot;. If the RBL returned an A record, the value for that key will be the IP address in the A record - typically 127.0.0.1 - 127.0.0.4. If the RBL returned a CNAME, the value will be the hostname, typically used for a comment on why the IP address is listed.</dd> 
<dt><b>txt_hash()</b></dt> 
<dd>Return a hash (or a reference to that hash if called in a scalar context) whose keys are the RBL's which block the specified IP, represented as in &quot;listed_by()&quot;. If the RBL returned TXT records containing additional information, the value will contain this information (several TXT records from one RBL will be joined by semicolons, but this should not happen), if not, it will be undef.</dd>
</dl> <h2>AUTHOR</h2>
<p>Asher Blum &lt;<i>asher@wildspark.com</i>&gt;</p> <h2>CREDITS</h2>
<p>Martin H. Sluka &lt;<i>martin@sluka.de</i>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002 Asher Blum. All rights reserved. This code is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
