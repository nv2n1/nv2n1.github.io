---

title: "ldap-agent(1)"
name: "ldap-agent"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldap-agent/"
description: "ldap-agent – SNMP agent for Directory Server"
---

<p>ldap-agent – SNMP agent for Directory Server</p> <h2>SYNOPSIS</h2>
<pre><code>ldap-agent [-D]&lt;configuration-file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>ldap-agent is an SNMP subagent for Directory Server</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-D</b></dt> 
<dd>Enable debugging</dd> 
<dt><b>&lt;configfile&gt;</b></dt> 
<dd>Configuration file for the ldap agent</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-snmpd/">snmpd</a>(8)</b></p> <h2>USAGE</h2>
<p>Sample usage:</p>
<dl> 
<dt><b>ldap-agent /etc/dirsrv/config/ldap-agent.conf</b></dt> 
<dd></dd>
</dl> <h2>AUTHOR</h2>
<p>ldap-agent was written by the 389 Project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/389ds/389-ds-base/issues/new</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001 Sun Microsystems, Inc. Used by permission. <br/> Copyright © 2017 Red Hat, Inc. <br/> This manual page was written by Michele Baldessari &lt;michele@pupazzo.org&gt;, for the Debian project (but may be used by others). <br/> This is free software. You may redistribute copies of it under the terms of the Directory Server license found in the LICENSE file of this software distribution. This license is essentially the GNU General Public License version 2 with an exception for plug-in distribution.</p>
