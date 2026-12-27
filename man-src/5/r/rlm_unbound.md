---
title: "rlm_unbound(5)"
name: "rlm_unbound"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rlm_unbound/"
description: "rlm_unbound – FreeRADIUS Module"
---

<p>rlm_unbound – FreeRADIUS Module</p> <h2>DESCRIPTION</h2>
<p>Each instance of <i>rlm_unbound</i> provides an embedded DNS client for performing DNS lookups. Each instance may be configured separately to query different DNS horizons, change DNSSEC options, etc.</p>
<p>The module is primarily intended for use by other modules through internal APIs, and so, instances should be initialized earlier than those modules which use them. Each instance does also provide some xlat functionalities for general use and for troubleshooting.</p>
<p>Each instance of rlm_unbound may take the following parameters:</p>
<dl> 
<dt>filename</dt> 
<dd>This file must exist and must point to a valid libunbound configuration file. The default is ${raddbdir}/mods-config/unbound/default.conf.</dd> 
<dt>timeout</dt> 
<dd>While libunbound provides an asyncronous API for internal use, using any xlat is done syncronously from the perspective of unlang. This value limits the amount of time a request will wait for DNS to respond, after which the xlat will fail. The default is 3000 milliseconds. This setting is independent of any libunbound configuration values.</dd> 
<dt>resolvconf</dt> 
<dd>Full path of a resolv.conf file to load resolver details from. If this is not set then libunbound will query root DNS servers.</dd> 
<dt>hosts</dt> 
<dd>Full path of a hosts file to load. This provides a mechanism for local overrides to names which would otherwise not resolve or need different results to those which a DNS resolution would provide.</dd>
</dl>
<p>An instance named, for example, &quot;dns&quot; will provide the following xlat functionalities:</p>
<dl> 
<dt>%{dns-a:&lt;owner&gt;}</dt> 
<dd>Performs an A lookup for the owner name, returning a stringified IPv4 address. Only the first A record in the RRSET will be returned.</dd> 
<dt>%{dns-aaaa:&lt;owner&gt;}</dt> 
<dd>Performs an AAAA lookup for the owner name, returning a stringified IPv6 address. Only the first AAAA record in the RRSET will be returned.</dd> 
<dt>%{dns-ptr:&lt;owner&gt;}</dt> 
<dd>Performs a PTR lookup for the owner.</dd>
</dl> <h2>CAVEATS</h2>
<p>Logging from rlm_unbound can be problematic, especialy if more than one instantiation of the module is used. This is due to the need for additional features in the underlying libunbound which hopefully will be enhanced over time.</p>
<p>There is a potential for a FreeRADIUS server using rlm_unbound to either fail to terminate cleanly (leaving zombie processes, failing to clean up other modules, and hanging after a SIGTERM until a SIGKILL is sent) or to fail valgrind checks during termination when run with -m. Likewise this problem will rely on upstream enhancements before it can be fixed, and the exact behavior may change in interim releases until then.</p>
<p>The logging behavior of rlm_unbound may vary depending on whether FreeRADIUS is compiled with support for threads.</p> <h2>FILES</h2>
<p><i>/etc/freeradius/3.0/modules-available/rlm_unbound</i> <i>/etc/freeradius/3.0/modules-config/unbound/</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-radiusd/">radiusd</a></b>(8), <b><a href="/docs/linux/man/5-radiusd-conf/">radiusd.conf</a></b>(5) <b><a href="/docs/linux/man/3-libunbound/">libunbound</a></b>(3) <b><a href="/docs/linux/man/5-unbound-conf/">unbound.conf</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Brian S. Julin, bjulin@clarku.edu</p>
