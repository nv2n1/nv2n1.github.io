---

title: "net-snmp-create-v3-user(1)"
name: "net-snmp-create-v3-user"
section: "1"
letter: "n"
url: "/docs/linux/man/1-net-snmp-create-v3-user/"
description: "net-snmp-create-v3-user – create a SNMPv3 user in net-snmp configuration file"
---

<p>net-snmp-create-v3-user – create a SNMPv3 user in net-snmp configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>net-snmp-create-v3-user [-ro] [-A authpass] [-a MD5|SHA|SHA-512|SHA-384|SHA-256|SHA-224] [-X privpass] [-x DES|AES|AES128] [username]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>net-snmp-create-v3-user</i> shell script is designed to create a new user in the net-snmp configuration file (/var/net-snmp/snmpd.conf by default).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>displays the net-snmp version number</dd> 
<dt><b>-ro</b></dt> 
<dd>create a user with read-only permissions</dd> 
<dt><b>-A authpass</b></dt> 
<dd>specify authentication password</dd> 
<dt><b>-a MD5|SHA|SHA-512|SHA-384|SHA-256|SHA-224</b></dt> 
<dd>specify authentication algorithm</dd> 
<dt><b>-X privpass</b></dt> 
<dd>specify encryption password</dd> 
<dt><b>-x DES|AES|AES128</b></dt> 
<dd>specify encryption algorithm</dd>
</dl>
