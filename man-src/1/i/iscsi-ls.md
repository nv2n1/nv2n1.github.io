---
title: "iscsi-ls(1)"
name: "iscsi-ls"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iscsi-ls/"
description: "iscsi-ls – Utility to list iSCSI targets and LUNs"
---

<p>iscsi-ls – Utility to list iSCSI targets and LUNs</p> <h2>SYNOPSIS</h2>
<p>iscsi-ls [ OPTIONS ] &lt;ISCSI-PORTAL&gt;</p><p>iscsi-ls [-i --initiator-name=&lt;IQN&gt;] [-s --show-luns] [-d --debug] [-? --help] [--usage]</p><h2>DESCRIPTION</h2>
<p>iscsi-ls is a utility to list all targets and LUNs for an iSCSI portal.</p> <h2>ISCSI PORTAL URL FORMAT</h2>
<p>iSCSI portal format is 'iscsi://[&lt;username&gt;[%&lt;password&gt;]@]&lt;host&gt;[:&lt;port&gt;]'</p>
<p>Username and password are only required if the target requires CHAP authentication. Optionally you can specify the username and password via the environment variables LIBISCSI_CHAP_USERNAME and LIBISCSI_CHAP_PASSWORD.</p>
<p>Host can be specified either as a hostname, an IPv4 address or an IPv6 address. Examples:</p>
 <pre>	iscsi://192.0.2.1
	iscsi://[2001:DB8::1]:3261
	iscsi://ronnie%password@iscsi.example.com
      </pre> <p>Port is the TCP port on the target to connect to. Default is 3260.</p> <h2>OPTIONS</h2>
<p>-i --initiator-name=&lt;IQN&gt;</p>
<p>This specifies the initiator-name that iscsi-ls will use when logging in to the target.</p><p>The default name is 'iqn.2007-10.com.github:sahlberg:libiscsi:iscsi-ls' but you can use this argument to override this. This is mainly needed for cases where the target is configured with access-control to only allow discovery logins from known initiator-names.</p> <p>-s --show-luns</p>
<p>In addition to listing all the targets at the specified portal also list all the LUNs and their types on each discovered target.</p><p>In order to display the type of LUN iscsi-ls need to be able to perform a normal login on the targets. If the target is using access-control you will need to specify an initiator-name that allows normal logins to the target.</p> <p>-d --debug</p>
<p>Print debug information.</p>
<p>-? --help</p>
<p>Display basic help text.</p>
<p>--usage</p>
<p>Display basic usage text.</p> <h2>SEE ALSO</h2>
<p>iscsi-inq(1) <b>http://github.com/sahlberg/libiscsi</b></p>
