---
title: "ipmilan(8)"
name: "ipmilan"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipmilan/"
description: "ipmilan – IPMI LAN to System Interface Converter"
---

<p>ipmilan – IPMI LAN to System Interface Converter</p>
 <h2>SYNOPSIS</h2>
<pre><code>ipmilan [-c configfile] [-i ipmidevice] [-d] [-n]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ipmilan</b> daemon allows an IPMI system interface using the OpenIPMI device driver to be accessed using the IPMI 1.5 or 2.0 LAN protocol.</p>
<p><b>ipmilan</b> supports the full authentication capabilities of the IPMI LAN protocol.</p>
<p><b>ipmilan</b> supports multiple IP addresses for fault-tolerance. Note that messages coming in on an address are always sent back out on the same address they came in.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c </b><i>config-file</i></dt> 
<dd>Set the configuration file to one other than the default of <i>/etc/ipmi_lan.conf</i></dd> 
<dt><b>-n</b></dt> 
<dd>Stops the daemon from forking and detaching from the controlling terminal. This is useful for running from init.</dd> 
<dt><b>-d</b></dt> 
<dd>Turns on debugging to standard output. You generally have to use <b>-n</b> with this.   </dd>
</dl> <h2>CONFIGURATION</h2>
<p>Configuration is accomplished through the file <i>/etc/ipmi_lan.conf</i>. A file with another name or path may be specified using the <b>-c</b> option. See the ipmi_lan config file man page for more details.</p>
 <h2>SECURITY</h2>
<p><b>ipmilan</b> implements normal IPMI security. The default is no access for anyone, so the default is pretty safe, but be careful what you add, because this is access to control your box. <b>straight</b> and <b>none</b> authorizations are not recommended, you should probably stick with <b>md2</b> or <b>md5</b>.</p>
 <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd><b>ipmilan</b> should handle SIGHUP and reread it's configuration files. However, it doesn't right now. It might in the future, for now you will have to kill it and restart it. Clients should handle reconnecting in this case. If they don't, they are broken.  </dd>
</dl> <h2>ERROR OUTPUT</h2>
<p>At startup, all error output goes to stderr. After that, all error output goes to syslog.</p>
 <h2>FILES</h2>
<p>/etc/ipmi_lan.conf</p>
 <h2>SEE ALSO</h2>
<p><b>ipmi_lan</b>(5),<b><a href="/docs/linux/man/1-ipmi_ui/">ipmi_ui</a></b>(1),<b><a href="/docs/linux/man/1-openipmish/">openipmish</a></b>(1)</p>
 <h2>KNOWN PROBLEMS</h2>
<p>Currently, <b>ipmilan</b> does not implement writing the config file. IPMI commands to change configuration options are accepted, but the permanent writing of the changes does not currently work.</p>
 <h2>AUTHOR</h2>
<p>Corey Minyard &lt;cminyard@mvista.com&gt;</p>
