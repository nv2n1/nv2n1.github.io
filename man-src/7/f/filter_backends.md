---
title: "filter_backends(7)"
name: "filter_backends"
section: "7"
letter: "f"
url: "/docs/linux/man/7-filter_backends/"
description: "filter_backends – output drivers for the filtergen packet filter compiler"
---

<p>filter_backends – output drivers for the filtergen packet filter compiler</p>
 <h2>INTRODUCTION</h2>
<p>This document describes the status and feature-set of the currently available <b>filtergen</b> backends.</p>
 <h2>IPTABLES, IP6TABLES</h2>
<p>Most development is done first against the iptables driver. It supports reject, masquerading, transparent proxying, logging (with text) and sub-groups, all of which should work fine (though the latter has only recently been fixed).</p>
<p>The ip6tables driver is the IPv6 equivalent of the iptables driver.</p>
 <h2>IPTABLES-RESTORE, IP6TABLES-RESTORE</h2>
<p>The iptables-restore driver supports all of the features of the iptables driver. It emits a ruleset that is loaded atomically into Netfilter using iptables-restore.</p>
<p>The ip6tables-restore driver is the IPv6 equivalent of the iptables-restore driver.</p>
 <h2>IPCHAINS</h2>
<p>The ipchains driver supports all of the above features, too. Its state model is much weaker though, of course. The forwarding support should work OK, though it is not possible to support &quot;local&quot;-only packets.</p>
 <h2>IPFILTER</h2>
<p>The ipfilter backend is incomplete. It supports accept, drop, reject and logging, but not masq, transproxy or sub-groups. It should be easy for someone with knowledge of ipfilter to add support for the other features. Options for OpenBSD &quot;pf&quot; features and syntax would be nice, too. It has received no testing; I don't even know if the generated filters are syntactically correct.</p>
 <h2>CISCO</h2>
<p>The cisco driver is in roughly the same sort of state as the ipfilter one. Additionally, because of the limitations of IOS ACLs, it supports only a limited set of features. It cannot support reject or transparent proxying, and may not be able to support masquerading either. An option for reflexive (stateful) ACLs would be very useful.</p>
<p>I understand that Cisco PIX firewalls use a variant of this syntax -- it would be very nice to support them too.</p>
 <h2>SEE ALSO</h2>
<p><b>filtergen</b>(8), <b>filter_syntax</b>(5)</p>
