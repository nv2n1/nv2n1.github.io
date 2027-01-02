---
title: "firehol-protection(5)"
name: "firehol-protection"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-protection/"
description: "firehol-protection – add extra protections to a definition"
---

<p>firehol-protection – add extra protections to a definition</p> <h2>SYNOPSIS</h2>
<p>protection [reverse] strong [requests/period [burst]]</p><p>protection [reverse] flood-protection-type [requests/period [burst]]</p><p>protection [reverse] { bad-packets | packet-protection-type }</p><p>protection [reverse] connlimit connections [mask prefix]</p><p>protection [reverse] connrate rate [burst amount] [srcmask prefix] [htable-size buckets] [htable-max entries] [htable-expire msec] [htable-gcinterval msec]</p><h2>DESCRIPTION</h2>
<p>The protection subcommand sets protection rules on an interface or router.</p>
<p>Flood protections honour the values <i>requests/period</i> and <i>burst</i>. They are used to limit the rate of certain types of traffic.</p>
<p>The default rate FireHOL uses is 100 operations per second with a burst of 50. Run iptables -m limit --help for more information.</p>
<p>The protection type strong will switch on all protections (both packet and flood protections) except all-floods. It has aliases full and all.</p>
<p>The protection type bad-packets will switch on all packet protections but not flood protections.</p>
<p>You can specify multiple protection types by using multiple protection commands or by using a single command and enclosing the types in quotes.</p> <p><b>Note</b></p>
<p>On a router, protections are normally set up on inface.</p>
<p>The reverse option will set up the protections on outface. You must use it as the first keyword.</p> <h2>PACKET PROTECTION TYPES</h2>
<dl> 
<dt>bad-packets:</dt> 
<dd>Drops all the bad packets detected by these rules.</dd> 
<dt>invalid</dt> 
<dd>Drops all incoming invalid packets, as detected INVALID by the connection tracker.</dd>
</dl> <p>See also FIREHOL_DROP_INVALID in firehol-defaults.conf(5) which allows setting this function globally.</p> <dl> 
<dt>fragments</dt> 
<dd>Drops all packet fragments.</dd>
</dl> <p>This rule will probably never match anything since <a href="/docs/linux/man/8-iptables/">iptables</a>(8) reconstructs all packets automatically before the firewall rules are processed whenever connection tracking is running.</p> <dl> 
<dt>new-tcp-w/o-syn</dt> 
<dd>Drops all TCP packets that initiate a socket but have not got the SYN flag set.</dd> 
<dt>malformed-xmas</dt> 
<dd>Drops all TCP packets that have all TCP flags set.</dd> 
<dt>malformed-null</dt> 
<dd>Drops all TCP packets that have all TCP flags unset.</dd> 
<dt>malformed-bad</dt> 
<dd>Drops all TCP packets that have illegal combinations of TCP flags set.</dd>
</dl> <h3>EXAMPLES</h3>
<dl> 
 
<dd> <pre>protection bad-packets
    </pre> </dd>
</dl> <h2>FLOOD PROTECTION TYPES</h2>
<dl> 
<dt>icmp-floods [<i>requests/period</i> [<i>burst</i>]]</dt> 
<dd>Allows only a certain amount of ICMP echo requests.</dd> 
<dt>syn-floods [<i>requests/period</i> [<i>burst</i>]]</dt> 
<dd>Allows only a certain amount of new TCP connections.</dd>
</dl> <p>Be careful to not set the rate too low as the rule is applied to all connections regardless of their final result (rejected, dropped, established, etc).</p> <dl> 
<dt>all-floods [<i>requests/period</i> [<i>burst</i>]]</dt> 
<dd>Allows only a certain amount of new connections.</dd>
</dl> <p>Be careful to not set the rate too low as the rule is applied to all connections regardless of their final result (rejected, dropped, established, etc).</p> <h3>EXAMPLES</h3>
<dl> 
 
<dd> <pre>protection all-floods 90/sec 40
    </pre> </dd>
</dl> <h2>CLIENT LIMITING TYPES</h2>
<p>These protections were added in v3.</p>
<p>These protections are used to limit the connections client make, per interface or router.</p>
<p>They support appending optional rule parameters to limit their scope to certain clients only.</p>
<dl> 
<dt>protection [reverse] connlimit <i>connections</i> [mask <i>prefix</i>]</dt> 
<dd>Allow only a number of connections per client (implemented with connlimit with fixed type=<i>saddr</i>).</dd> 
<dt>protection [reverse] connrate <i>rate</i> [burst <i>amount</i>] [srcmask <i>prefix</i>] [htable-size <i>buckets</i>] [htable-max <i>entries</i>] [htable-expire <i>msec</i>] [htable-gcinterval <i>msec</i>]</dt> 
<dd>Allow up to a rate of new connections per client (implemented with hashlimit with fixed type=<i>upto</i> and mode=<i>srcip</i>).</dd>
</dl> <h3>EXAMPLES</h3>
<p>Limit the number of concurrent connections to 10 per client</p>
<dl> 
 
<dd> <pre>protection connlimit 10 mask 32
    </pre> </dd>
</dl>
<p>Limit the number of concurrent connections to 100 per client class-C and also limit it to 5 for 1.2.3.4</p>
<dl> 
 
<dd> <pre>protection connlimit 100 mask 24
protection connlimit 5 src 1.2.3.4
    </pre> </dd>
</dl>
<p>In the last example above, if you want to give client 1.2.3.4 more connections than all others, you should exclude it from the first connlimit statement, like this:</p>
<dl> 
 
<dd> <pre>protection connlimit 100 mask 24 src not 1.2.3.4
protection connlimit 200 src 1.2.3.4
    </pre> </dd>
</dl>
<p>Limit all clients to 10 concurrent connections and 60 connections/minute</p>
<dl> 
 
<dd> <pre>protection connlimit 10
protection connrate 60/minute
    </pre> </dd>
</dl> <h2>KNOWN ISSUES</h2>
<p>When using multiple types in a single command, if the quotes are forgotten, incorrect rules will be generated without warning.</p>
<p>When using multiple types in a single command, FireHOL will silently ignore any types that come after a group type (bad-packets, strong and its aliases). Only use group types on their own line.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/1-firehol/">firehol</a>(1) - FireHOL program</dd> 
<dt>•</dt> 
<dd>firehol.conf(5) - FireHOL configuration</dd> 
<dt>•</dt> 
<dd>firehol-interface(5) - interface definition</dd> 
<dt>•</dt> 
<dd>firehol-router(5) - router definition</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/firehol-manual.pdf">FireHOL Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireHOL Online Documentation</a></dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>
