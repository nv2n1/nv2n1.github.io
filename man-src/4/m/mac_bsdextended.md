---
title: "mac_bsdextended(4)"
name: "mac_bsdextended"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mac_bsdextended/"
description: "mac_bsdextended – file system firewall policy"
---

<p><code>mac_bsdextended</code> – file system firewall policy</p> <h2>SYNOPSIS</h2>
<p>To compile the file system firewall policy into your kernel, place the following lines in your kernel configuration file:</p><p>options MAC options MAC_BSDEXTENDED</p><p>Alternately, to load the file system firewall policy module at boot time, place the following line in your kernel configuration file:</p><p>options MAC</p><p>and in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>mac_bsdextended_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mac_bsdextended</code> security policy module provides an interface for the system administrator to impose mandatory rules regarding users and some system objects. Rules are uploaded to the module (typically using ugidfw(8), or some other tool utilizing libugidfw(3)) where they are stored internally and used to determine whether to allow or deny specific accesses (see ugidfw(8)).</p> <h2>IMPLEMENTATION NOTES</h2>
<p>While the traditional mac(9) entry points are implemented, policy labels are not used; instead, access control decisions are made by iterating through the internal list of rules until a rule which denies the particular access is found, or the end of the list is reached. The <code>mac_bsdextended</code> policy works similar to ipfw(8) or by using a <i>first match semantic</i>. This means that not all rules are applied, only the first matched rule; thus if Rule A allows access and Rule B blocks access, Rule B will never be applied.</p> <h3>Sysctls</h3>
<p>The following sysctls may be used to tweak the behavior of <code>mac_bsdextended</code>:</p>
<dl> 
<dt><var>security.mac.bsdextended.enabled</var></dt> 
<dd>Set to zero or one to toggle the policy off or on.</dd> 
<dt><var>security.mac.bsdextended.rule_count</var></dt> 
<dd>List the number of defined rules, the maximum rule count is current set at 256.</dd> 
<dt><var>security.mac.bsdextended.rule_slots</var></dt> 
<dd>List the number of rule slots currently being used.</dd> 
<dt><var>security.mac.bsdextended.firstmatch_enabled</var></dt> 
<dd>Toggle between the old all rules match functionality and the new first rule matches functionality. This is enabled by default.</dd> 
<dt><var>security.mac.bsdextended.logging</var></dt> 
<dd>Log all access violations via the <code>AUTHPRIV</code> <a href="/docs/linux/man/3-syslog/">syslog</a>(3) facility.</dd> 
<dt><var>security.mac.bsdextended.rules</var></dt> 
<dd>Currently does nothing interesting.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libugidfw(3), <a href="/docs/linux/man/3-syslog/">syslog</a>(3), mac(4), mac_biba(4), mac_ifoff(4), mac_lomac(4), mac_mls(4), mac_none(4), mac_partition(4), mac_portacl(4), mac_seeotheruids(4), mac_test(4), ipfw(8), ugidfw(8), mac(9)</p> <h2>HISTORY</h2>
<p>The <code>mac_bsdextended</code> policy module first appeared in FreeBSD 5.0 and was developed by the TrustedBSD Project.</p>
<p>The &quot;match first case&quot; and logging capabilities were later added by Tom Rhodes &lt;<a href="mailto:trhodes@FreeBSD.org">trhodes@FreeBSD.org</a>&gt;.</p> <h2>AUTHORS</h2>
<p>This software was contributed to the FreeBSD Project by NAI Labs, the Security Research Division of Network Associates Inc. under DARPA/SPAWAR contract N66001-01-C-8035 (“CBOSS”), as part of the DARPA CHATS research program.</p>
