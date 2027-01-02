---
title: "iscsi-swp(1)"
name: "iscsi-swp"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iscsi-swp/"
description: "iscsi-swp – Utility to get/set software write protect on an iSCSI LUN"
---

<p>iscsi-swp – Utility to get/set software write protect on an iSCSI LUN</p> <h2>SYNOPSIS</h2>
<p>iscsi-swp [ OPTIONS ] &lt;ISCSI-PORTAL&gt;</p><p>iscsi-ls [-i --initiator-name=&lt;IQN&gt;] [-s --swp {on|off}] [-d --debug=&lt;INTEGER&gt;] [-? --help] [--usage]</p><h2>DESCRIPTION</h2>
<p>iscsi-swp is a utility to get or set the software write protect on an iSCSI LUN.</p> <h2>ISCSI PORTAL URL FORMAT</h2>
<p>iSCSI portal format is 'iscsi://[&lt;username&gt;[%&lt;password&gt;]@]&lt;host&gt;[:&lt;port&gt;]'</p>
<p>Username and password are only required if the target requires CHAP authentication. Optionally you can specify the username and password via the environment variables LIBISCSI_CHAP_USERNAME and LIBISCSI_CHAP_PASSWORD.</p>
<p>Host can be specified either as a hostname, an IPv4 address or an IPv6 address. Examples:</p>
 <pre>	iscsi://192.0.2.1
	iscsi://[2001:DB8::1]:3261
	iscsi://ronnie%password@iscsi.example.com
      </pre> <p>Port is the TCP port on the target to connect to. Default is 3260.</p> <h2>OPTIONS</h2>
<p>-i --initiator-name=&lt;IQN&gt;</p>
<p>This specifies the initiator-name that iscsi-ls will use when logging in to the target.</p><p>The default name is 'iqn.2007-10.com.github:sahlberg:libiscsi:iscsi-ls' but you can use this argument to override this. This is mainly needed for cases where the target is configured with access-control to only allow discovery logins from known initiator-names.</p> <p>-s --swp {on|off}</p>
<p>By default iscsi-swp will only print the current setting of the software write protect bit. By using this argument iscsi-swp will also try to set/clear the flag on the target LUN.</p> <pre>iscsi-swp iscsi://127.0.0.1/iqn.ronnie.test/1
SWP:0
iscsi-swp iscsi://127.0.0.1/iqn.ronnie.test/1 --swp on
SWP:0
Turning SWP ON
iscsi-swp iscsi://127.0.0.1/iqn.ronnie.test/1 --swp off
SWP:0
Turning SWP OFF
	  </pre> <p>-d --debug=&lt;INTEGER&gt;</p>
<p>Debug level.</p>
<p>-? --help</p>
<p>Display basic help text.</p>
<p>--usage</p>
<p>Display basic usage text.</p> <h2>SEE ALSO</h2>
<p>iscsi-inq(1), iscsi-ls(1) <b>http://github.com/sahlberg/libiscsi</b></p>
