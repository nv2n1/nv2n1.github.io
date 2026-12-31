---
title: "eurephiadm-lastlog(7)"
name: "eurephiadm-lastlog"
section: "7"
letter: "e"
url: "/docs/linux/man/7-eurephiadm-lastlog/"
description: "eurephiadm-lastlog – View the eurephia lastlog"
---

<p>eurephiadm-lastlog – View the eurephia lastlog</p> <h2>SYNOPSIS</h2>
<pre><code>eurephiadm lastlog [-v|--verbose] [-S|--sortkeys &lt;sort keys&gt;] [&lt;FILTER arguments&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This command will query the lastlog records, which contains information about all logins done with the eurephia-auth plug-in.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-S</b> | <b>--sortkeys</b> &lt;sort key&gt;[,&lt;sort key&gt;[,&lt;sort key&gt;]...]</dt> 
<dd>Sorting order of the report. More sort keys can be given, separated by comma. The available sort keys are:</dd>
<dd><b>uid</b> : User ID</dd> 
 
<dd><b>certid</b> : Certificate ID</dd> 
 
<dd><b>ip</b> : IP address where the client connects from</dd> 
 
<dd><b>vpnip</b> : Assigned IP address on the VPN client</dd> 
 
<dd><b>status</b> : eurephia connection status</dd> 
 
<dd><b>login</b> : When the client logged in</dd> 
 
<dd><b>logout</b> : When the client logged out</dd> 
 
<dd><b>username</b> : eurephia username</dd> 
 
<dd><b>macaddr</b> : MAC address of the TUN/TAP interface on the VPN client</dd> 
 
<dd><b>uicid</b> : User ID/Certificate ID link ID. Related to the IDs provided by <b>eurephiadm usercerts</b></dd></dl>
<dl> 
<dt><b>-v</b> | <b>--verbose</b></dt> 
<dd>View detailed lastlog</dd>
</dl> <h2>FILTERS</h2>
<p>The filters can help reducing the amount of data being reported. Multiple filters may be added, but they will only work as additional &quot;AND&quot; arguments in the query.</p>
<dl> 
<dt><b>-c</b> | <b>--certid</b> &lt;Certificate ID&gt;</dt> 
<dd>Certificate ID</dd> 
<dt><b>-i</b> | <b>--uid</b> &lt;User ID&gt;</dt> 
<dd>Numeric user ID</dd> 
<dt><b>-u</b> | <b>--username</b> &lt;User name&gt;</dt> 
<dd>User name</dd> 
<dt><b>-I</b> | <b>--ip-addr</b> &lt;IP address&gt;</dt> 
<dd>IP address of remote host</dd> 
<dt><b>-s</b> | <b>--login</b> &lt;YYYY-MM-DD&gt;</dt> 
<dd>Login time</dd> 
<dt><b>-e</b> | <b>--logout</b> &lt;YYYY-MM-DD&gt;</dt> 
<dd>Logout time</dd> 
<dt><b>-m</b> | <b>--mac-addr</b> &lt;TUN/TAP MAC address&gt;</dt> 
<dd>MAC address of remote VPN interface of the client</dd> 
<dt><b>-a</b> | <b>--uicid</b> &lt;Access ID&gt;</dt> 
<dd>User ID/Certificate ID link ID. Related to the IDs provided by <b>eurephiadm usercerts</b></dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-eurephiadm/">eurephiadm</a></b>(7), <b><a href="/docs/linux/man/7-eurephiadm-certs/">eurephiadm-certs</a></b>(7), <b><a href="/docs/linux/man/7-eurephiadm-users/">eurephiadm-users</a></b>(7), <b><a href="/docs/linux/man/7-eurephiadm-usercerts/">eurephiadm-usercerts</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2008-2012 David Sommerseth &lt;dazo@users.sourceforge.net&gt;</p>
