---
title: "iscsi-md5sum(1)"
name: "iscsi-md5sum"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iscsi-md5sum/"
description: "iscsi-md5sum – Utility to calculate MD5 value of an iSCSI LUN at range [LBAm, LBAn)"
---

<p>iscsi-md5sum – Utility to calculate MD5 value of an iSCSI LUN at range [LBAm, LBAn)</p> <h2>SYNOPSIS</h2>
<p>iscsi-md5sum [ OPTIONS ] &lt;ISCSI-PORTAL&gt;</p><p>iscsi-md5sum [-i --initiator-name=&lt;IQN&gt;] [-o --offset] [-l --length] [-d --debug] [-? --help] [--usage]</p><h2>DESCRIPTION</h2>
<p>iscsi-md5sum is a utility to calculate MD5 value of an iSCSI LUN at range [LBAm, LBAn).</p> <h2>ISCSI PORTAL URL FORMAT</h2>
<p>iSCSI portal format is 'iscsi://[&lt;username&gt;[%&lt;password&gt;]@]&lt;host&gt;[:&lt;port&gt;]'</p>
<p>Username and password are only required if the target requires CHAP authentication. Optionally you can specify the username and password via the environment variables LIBISCSI_CHAP_USERNAME and LIBISCSI_CHAP_PASSWORD.</p>
<p>Host can be specified either as a hostname, an IPv4 address or an IPv6 address. Examples:</p>
 <pre>	iscsi://192.0.2.1
	iscsi://[2001:DB8::1]:3261
	iscsi://ronnie%password@iscsi.example.com
      </pre> <p>Port is the TCP port on the target to connect to. Default is 3260.</p> <h2>OPTIONS</h2>
<p>-i --initiator-name=&lt;IQN&gt;</p>
<p>This specifies the initiator-name that iscsi-md5sum will use when logging in to the target.</p><p>The default name is 'iqn.2007-10.com.github:sahlberg:libiscsi:iscsi-md5sum' but you can use this argument to override this. This is mainly needed for cases where the target is configured with access-control to only allow discovery logins from known initiator-names.</p> <p>-o --offset</p>
<p>Byte offset into the target from which to start calculating. The provided value must be aligned to the target sector size. The default value is zero.</p>
<p>-l --length</p>
<p>The number of bytes to calculate (counting from the starting point). The provided value must be aligned to the target sector size. If the specified value extends past the end of the device, iscsi-md5sum will stop at the device size boundary. The default value extends to the end of the device.</p>
<p>-d --debug</p>
<p>Print debug information.</p>
<p>-? --help</p>
<p>Display basic help text.</p>
<p>--usage</p>
<p>Display basic usage text.</p> <h2>AUTHOR</h2>
<p>zhenwei pi &lt;pizhenwei@bytedance.com&gt;</p> <h2>SEE ALSO</h2>
<p>iscsi-inq(1) <b>http://github.com/sahlberg/libiscsi</b></p>
