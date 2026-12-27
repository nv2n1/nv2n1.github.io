---
title: "iscsi_discovery(8)"
name: "iscsi_discovery"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iscsi_discovery/"
description: "iscsi_discovery – discover iSCSI targets"
---

<p>iscsi_discovery – discover iSCSI targets</p> <h2>SYNOPSIS</h2>
<pre><code>iscsi_discovery &lt;IP&gt; [-p &lt;port&gt;] [-d] [ -t &lt;tcp|iser&gt; [-f] ] [-m] [-l]</code></pre><h2>DESCRIPTION</h2>
<p>Perform send-targets discovery to the specified IP. If a discovery record is generated, try to login to the portal using the preferred transport (-t flag specifies the requested transport type, TCP is the default). If login using a certain transport succeeds, mark the portal for automatic login (unless -m flag is used), and disconnect (unless -l flag is used).</p>
<p>For iSCSI discovery to work, open-iscsi services must be running. i.e. iscsid should be up, and the iSCSI modules loaded. This is best accomplished by the init.d startup script.</p>

<dl> 
<dt><b>[-p=]<i>port-number</i></b></dt> 
<dd>set the port number (default is 3260).</dd> 
<dt><b>[-d]</b></dt> 
<dd>print debugging information.</dd> 
<dt><b>[-t=]<i>transport-type</i></b></dt> 
<dd>set transport (default is tcp).</dd> 
<dt><b>[-f]</b></dt> 
<dd>force specific transport - disable the fallback to tcp (default is fallback enabled). force the transport specified by the argument of the -t flag.  </dd> 
<dt><b>[-m]</b></dt> 
<dd>manual startup - will set manual startup (default is automatic startup).</dd> 
<dt><b>[-l]</b></dt> 
<dd>login - login to the new discovered nodes (default is false).  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Dan Bar Dov</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;erezzi.list@gmail.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © Voltaire Ltd. 2006.</p>
