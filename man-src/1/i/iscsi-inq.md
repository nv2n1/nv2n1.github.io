---
title: "iscsi-inq(1)"
name: "iscsi-inq"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iscsi-inq/"
description: "iscsi-inq – Utility to request INQUIRY data from an iSCSI LUN"
---

<p>iscsi-inq – Utility to request INQUIRY data from an iSCSI LUN</p> <h2>SYNOPSIS</h2>
<p>iscsi-inq [ OPTIONS ] &lt;ISCSI-URL&gt;</p><p>iscsi-inq [-i --initiator-name=&lt;IQN&gt;] [-e --evpd=&lt;INTEGER&gt;] [-c --pagecode=&lt;INTEGER&gt;] [-d --debug=&lt;INTEGER&gt;] [-? --help] [--usage] [&lt;ISCSI-URL&gt;]</p><h2>DESCRIPTION</h2>
<p>iscsi-inq is a utility to request INQUIRY data from an iSCSI LUN.</p> <h2>ISCSI URL FORMAT</h2>
<p>iSCSI URL format is 'iscsi://[&lt;username&gt;[%&lt;password&gt;]@]&lt;host&gt;[:&lt;port&gt;]/&lt;target-iqn-name&gt;/&lt;lun&gt;'</p>
<p>Username and password are only required if the target requires CHAP authentication. Optionally you can specify the username and password via the environment variables LIBISCSI_CHAP_USERNAME and LIBISCSI_CHAP_PASSWORD.</p>
<p>Host can be specified either as a hostname, an IPv4 address or an IPv6 address. Examples:</p>
 <pre>	iscsi://192.0.2.1/iqn.ronnie.test/1
	iscsi://[2001:DB8::1]:3261/iqn.ronnie.test/1
	iscsi://ronnie%password@iscsi.example.com/iqn.ronnie.test/1
      </pre> <p>Port is the TCP port on the target to connect to. Default is 3260.</p>
<p>Target-iqn-name is the iqn name of the target. An iSCSI portal can have multiple targets defined. Use iscsi-ls to list all targets available on one specific portal.</p>
<p>LUN is the LUN number to report the INQUIRY data for.</p> <h2>OPTIONS</h2>
<p>-i --initiator-name=&lt;IQN&gt;</p>
<p>This specifies the initiator-name that iscsi-inq will use when logging in to the target.</p><p>The default name is 'iqn.2007-10.com.github:sahlberg:libiscsi:iscsi-inq' but you can use this argument to override this. This is mainly needed for cases where the target is configured with access-control to only allow discovery logins from known initiator-names.</p> <p>-e --evpd=&lt;INTEGER&gt;</p>
<p>By default iscsi-inq will display the standard inquiry data. Specify evpd as 1 to display extended VPD pages.</p>
<p>-c --pagecode=&lt;INTEGER&gt;</p>
<p>This argument specifies which VPD page to display when evpd is requested. Default is 0x00 which represents SUPPORTED VPD PAGES.</p><p>This argument can only be used when evpd is set to 1.</p> <p>-d --debug=&lt;INTEGER&gt;</p>
<p>Debug level.</p>
<p>-? --help</p>
<p>Display basic help text.</p>
<p>--usage</p>
<p>Display basic usage text.</p> <h2>EXAMPLES</h2>
<p>To print the standard INQUIRY page:</p>
 <pre>	iscsi-inq iscsi://192.0.2.1/iqn.ronnie.test/1
      </pre> <p>To list available pages:</p>
 <pre>	iscsi-inq -e 1 iscsi://192.0.2.1/iqn.ronnie.test/1
      </pre> <p>To show a specific page:</p>
 <pre>	iscsi-inq -e 1 -c 0x80 iscsi://192.0.2.1/iqn.ronnie.test/1
      </pre>  <h2>SEE ALSO</h2>
<p>iscsi-ls(1) <b>http://github.com/sahlberg/libiscsi</b></p>
