---
title: "Mail::SpamAssassin::AsyncLoop(3)"
name: "mail-spamassassin-asyncloop"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-asyncloop/"
description: "Mail::SpamAssassin::AsyncLoop – scanner asynchronous event loop"
---

<p>Mail::SpamAssassin::AsyncLoop – scanner asynchronous event loop</p> <h2>DESCRIPTION</h2>
<p>An asynchronous event loop used for long-running operations, performed &quot;in the background&quot; during the <b>Mail::SpamAssassin::check()</b> scan operation, such as DNS blocklist lookups.</p> <h2>METHODS</h2>
<dl> 
<dt>$ent = $async-&gt;bgsend_and_start_lookup($name, $type, $class, $ent, $cb, %options)</dt> 
<dd>Launch async DNS lookups. This is the only official method supported for plugins since version 4.0.0. Do not use bgsend and start_lookup separately. <p>Merges duplicate queries automatically, only launches one and calls all related callbacks on answer.</p> </dd>
</dl> <dl> 
<dt>$name (required)</dt> 
<dd>Name to query.</dd> 
<dt>$type (required)</dt> 
<dd>Type to query, A, TXT, NS, etc.</dd> 
<dt>$class (required/deprecated)</dt> 
<dd>Deprecated, ignored, set as undef.</dd> 
<dt>$ent is a required hash reference containing the following items:</dt> 

</dl> <dl> 
<dt>$ent-&gt;{rulename} (required)</dt> 
<dd>The rulename that started and/or depends on this query. Required for rule dependencies to work correctly. Can be a single rulename, or array of multiple rulenames.</dd> 
<dt>$ent-&gt;{type} (optional)</dt> 
<dd>A string, typically one word, used to describe the type of lookup in log messages, such as &quot;DNSBL&quot;, &quot;URIBL-A&quot;. If not defined, default is value of $type.</dd> 
<dt>$ent-&gt;{zone} (optional)</dt> 
<dd>A zone specification (typically a DNS zone name - e.g. host, domain, or RBL) which may be used as a key to look up per-zone settings. No semantics on this parameter is imposed by this module. Currently used to fetch by-zone timeouts (from rbl_timeout setting). Defaults to $name.</dd> 
<dt>$ent-&gt;{timeout_initial} (optional)</dt> 
<dd>An initial value of elapsed time for which we are willing to wait for a response (time in seconds, floating point value is allowed). When elapsed time since a query started exceeds the timeout value and there are no other queries to wait for, the query is aborted. The actual timeout value ranges from timeout_initial and gradually approaches timeout_min (see next parameter) as the number of already completed queries approaches the number of all queries started. <p>If a caller does not explicitly provide this parameter or its value is undefined, a default initial timeout value is settable by a configuration variable rbl_timeout.</p> <p>If a value of the timeout_initial parameter is below timeout_min, the initial timeout is set to timeout_min.</p> </dd> 
<dt>$ent-&gt;{timeout_min} (optional)</dt> 
<dd>A lower bound (in seconds) to which the actual timeout approaches as the number of queries completed approaches the number of all queries started. Defaults to 0.2 * timeout_initial.</dd> 
<dt>$ent-&gt;{key}, $ent-&gt;{id} (deprecated)</dt> 
<dd>Deprecated, ignored, automatically generated since 4.0.0.</dd> 
<dt>$ent-&gt;{YOUR_OWN_ITEM}</dt> 
<dd>Any other custom values/objects that you want to pass on to the answer callback.</dd>
</dl> 
<dl> 
<dt>$cb (required)</dt> 
<dd>Callback function for answer, called as $cb-&gt;($ent, $pkt). $ent is the same object that bgsend_and_start_lookup was called with. $pkt is the packet object for the response, Net::DNS:RR objects can be found from $pkt-&gt;answer.</dd> 
<dt>%options (required)</dt> 
<dd>Hash of options. Only supported and required option is master_deadline:  <pre>  master_deadline =&gt; $pms-&gt;{master_deadline}
    </pre> </dd>
</dl> 
<dl> 
<dt>$ent = $async-&gt;start_lookup($ent, $master_deadline)</dt> 
<dd>DIRECT USE DEPRECATED since 4.0.0, please use bgsend_and_start_lookup.</dd> 
<dt>$ent = $async-&gt;get_lookup($key)</dt> 
<dd>DEPRECATED since 4.0.0. Do not use.</dd> 
<dt>$async-&gt;<b>log_lookups_timing()</b></dt> 
<dd>Log sorted timing for all completed lookups.</dd> 
<dt>$alldone = $async-&gt;<b>complete_lookups()</b></dt> 
<dd>Perform a poll of the pending lookups, to see if any are completed. Callbacks on completed queries will be called from <b>poll_responses()</b>. <p>If there are no lookups remaining, or if too much time has elapsed since any results were returned, 1 is returned, otherwise 0.</p> </dd> 
<dt>$async-&gt;<b>abort_remaining_lookups()</b></dt> 
<dd>Abort any remaining lookups.</dd> 
<dt>$async-&gt;set_response_packet($id, $pkt, $key, $timestamp)</dt> 
<dd>For internal use, do not call from plugins. <p>Register a &quot;response packet&quot; for a given query. $id is the ID for the query, and must match the &quot;id&quot; supplied in start_lookup(). $pkt is the packet object for the response. A parameter $key identifies an entry in a hash %{$self-&gt;{pending_lookups}} where the object which spawned this query can be found, and through which further information about the query is accessible.</p> <p>$pkt may be undef, indicating that no response packet is available, but a query has completed (e.g. was aborted or dismissed) and is no longer &quot;pending&quot;.</p> <p>The DNS resolver's response packet $pkt will be made available to a callback subroutine through its argument as well as in &quot;$ent-&gt;{response_packet}&quot;.</p> </dd> 
<dt>$async-&gt;report_id_complete($id,$key,$key,$timestamp)</dt> 
<dd>DEPRECATED since 4.0.0. Do not use. <p>Legacy. Equivalent to $self-&gt;set_response_packet($id,undef,$key,$timestamp), i.e. providing undef as a response packet. Register that a query has completed and is no longer &quot;pending&quot;. $id is the ID for the query, and must match the &quot;id&quot; supplied in start_lookup().</p> <p>One or the other of set_response_packet() or report_id_complete() should be called, but not both.</p> </dd> 
<dt>$time = $async-&gt;<b>last_poll_responses_time()</b></dt> 
<dd>Get the time of the last call to poll_responses() (which is called from complete_lookups(). If poll_responses() was never called or abort_remaining_lookups() has been called last_poll_responses_time() will return undef.</dd>
</dl>
