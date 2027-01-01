---
title: "condor_token_request_auto_approve(1)"
name: "condor_token_request_auto_approve"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_token_request_auto_approve/"
description: "condor_token_request_auto_approve – HTCondor Manual"
---

<p>condor_token_request_auto_approve – HTCondor Manual</p>
<p>generate a new rule to automatically approve token requests</p>
 <h2>SYNOPSIS</h2>
<p>condor_token_request_auto_approve -netblock network -lifetime val [-pool pool_name] [-name hostname] [-type type] [-debug]</p><p>condor_token_request_auto_approve [-help ]</p><h2>DESCRIPTION</h2>
<p><i>condor_token_request_auto_approve</i> will install a temporary auto-approval rule for token requests. Any token request matching the auto-approval rule will be immediately approved instead of requiring administrator approval</p>
<p>Automatic request approval is intended to help administrators initially setup their cluster. To install a new rule, you must specify both a network and a lifetime; requests are only approved if they come from that given source network, are within the rule lifetime, are limited to <b>ADVERTISE_SCHEDD</b> or <b>ADVERTISE_STARTD</b> permissions, and are for the <b>condor</b> identity. When a <i>condor_startd</i> or <i>condor_schedd</i> is started and cannot communicate with the collector, they will automatically generate token requests that meet the last two conditions.</p>
<p>It is not safe to enable auto-approval when users have access to any of the involved hosts or networks.</p>
<p>To remove auto-approval rules, run <b>condor_reconfig</b> against the remote daemon.:</p>
<p>By default, <i>condor_token_request_auto_approve</i> will install rules at the local <i>condor_collector</i>; by specifying a combination of <b>-pool</b>, <b>-name</b>, or <b>-type</b>, the tool can request tokens in other pools, on other hosts, or different daemon types.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-debug</b></dt> 
<dd>Causes debugging information to be sent to <b>stderr</b>, based on the value of the configuration variable TOOL_DEBUG &lt;href=&quot;../admin-manual/configuration/global.html#TOOL_DEBUG&quot;&gt;.</dd> 
<dt><b>-help</b></dt> 
<dd>Display brief usage information and exit.</dd> 
<dt><b>-lifetime</b> <i>value</i></dt> 
<dd>Specify the lifetime, in seconds, for the auto-request rule to be valid.</dd> 
<dt><b>-name</b> <i>hostname</i></dt> 
<dd>Request a token from the daemon named <i>hostname</i> in the pool. If not specified, the locally-running daemons will be used.</dd> 
<dt><b>-netblock</b> <i>network</i></dt> 
<dd>A netblock of the form <i>IP_ADDRESS / SUBNET_MASK</i> specifying the source of authorized requests. Examples may include <b>192.0.2.0/24</b> or <b>192.0.2.0/26</b>.</dd> 
<dt><b>-pool</b> <i>pool_name</i></dt> 
<dd>Request a token from a daemon in a non-default pool <i>pool_name</i>.</dd> 
<dt><b>-type</b> <i>type</i></dt> 
<dd>Request a token from a specific daemon type <i>type</i>. If not given, a <i>condor_collector</i> is used.</dd>
</dl>
<h2>EXAMPLES</h2>
<p>To automatically approve token requests to the default <i>condor_collector</i> coming from the <b>192.0.2.0/26</b> subnet for the next 10 minutes:</p> 
<pre>$ condor_token_request_auto_approve -lifetime 600 -netblock 192.0.2.0/26
Successfully installed auto-approval rule for netblock 192.0.2.0/26 with lifetime of 0.17 hours
Remote daemon reports no un-approved requests pending.
</pre>
<h2>EXIT STATUS</h2>
<p><i>condor_token_request_auto_approve</i> will exit with a non-zero status value if it fails to communicate with the remote daemon or has insufficient authorization. Otherwise, it will exit 0.</p> <h2>SEE ALSO</h2>
<p><b>condor_token_request(1)</b>, <b>condor_token_request_approve(1)</b></p> <h2>AUTHOR</h2>
<p>Center for High Throughput Computing, University of Wisconsin-Madison</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
