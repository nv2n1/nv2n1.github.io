---
title: "Qpsmtpd::DSN(3)"
name: "qpsmtpd-dsn"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qpsmtpd-dsn/"
description: "Qpsmtpd::DSN – Enhanced Mail System Status Codes - RFC 1893"
---

<p>Qpsmtpd::DSN – Enhanced Mail System Status Codes - RFC 1893</p> <h2>DESCRIPTION</h2>
<p>The <b>Qpsmtpd::DSN</b> implements the <i>Enhanced Mail System Status Codes</i> from RFC 1893.</p> <h2>USAGE</h2>
<p>Any <b>qpsmtpd</b> plugin can access these status codes. All sub routines are used the same way: <br/> use Qpsmtpd::DSN; <br/> ...; <br/> return Qpsmtpd::DSN-&gt;<b>relaying_denied()</b>;</p>
<p>or</p>

<pre> return Qpsmtpd::DSN-&gt;relaying_denied(&quot;Relaying from $ip denied&quot;);
</pre>
<p>or</p>

<pre> return Qpsmtpd::DSN-&gt;relaying_denied(DENY,&quot;Relaying from $ip denied&quot;);
</pre>
<p>If no status message was given, it will use the predefined one from the RFC. If the first argument is numeric, it will use this as a return code, else the default return code is used. See below which default return code is used in the different functions.</p>
<p>The first example will return <i>(DENY, &quot;Relaying denied&quot;);</i> the others <i>(DENY, &quot;Relaying from </i><i>$ip</i><i> denied&quot;);</i> which will be returned to qpsmtpd.</p>
<p>In those sub routines which don't start with <i>addr_, sys_, net_, proto_,</i> <i>media_, sec_</i> I've added a default message which describes the status better than the RFC message.</p> <h2>ADDRESS STATUS</h2>
<dl> 
<dt>addr_unspecified</dt> 
<dd>X.1.0 default: DENYSOFT</dd> 
<dt>no_such_user, addr_bad_dest_mbox</dt> 
<dd>X.1.1 default: DENY</dd> 
<dt>addr_bad_dest_system</dt> 
<dd>X.1.2 default: DENY</dd> 
<dt>addr_bad_dest_syntax</dt> 
<dd>X.1.3 default: DENY</dd> 
<dt>addr_dest_ambigous</dt> 
<dd>X.1.4 default: DENYSOFT</dd> 
<dt>addr_rcpt_ok</dt> 
<dd>X.1.5 default: OK</dd> 
<dt>addr_mbox_moved</dt> 
<dd>X.1.6 default: DENY</dd> 
<dt>addr_bad_from_syntax</dt> 
<dd>X.1.7 default: DENY</dd> 
<dt>addr_bad_from_system</dt> 
<dd>X.1.8 default: DENY</dd>
</dl> <h2>MAILBOX STATUS</h2>
<dl> 
<dt>mbox_unspecified</dt> 
<dd>X.2.0 default: DENYSOFT</dd> 
<dt>mbox_disabled</dt> 
<dd>X.2.1 default: DENY ...but RFC says: <br/> The mailbox exists, but is not accepting messages. This may <br/> be a permanent error if the mailbox will never be re-enabled <br/> or a transient error if the mailbox is only temporarily <br/> disabled.</dd> 
<dt>mbox_full</dt> 
<dd>X.2.2 default: DENYSOFT</dd> 
<dt>mbox_msg_too_long</dt> 
<dd>X.2.3 default: DENY</dd> 
<dt>mbox_list_expansion_problem</dt> 
<dd>X.2.4 default: DENYSOFT</dd>
</dl> <h2>MAIL SYSTEM STATUS</h2>
<dl> 
<dt>sys_unspecified</dt> 
<dd>X.3.0 default: DENYSOFT</dd> 
<dt>sys_disk_full</dt> 
<dd>X.3.1 default: DENYSOFT</dd> 
<dt>sys_not_accepting_mail</dt> 
<dd>X.3.2 default: DENYSOFT</dd> 
<dt>sys_not_supported</dt> 
<dd>X.3.3 default: DENYSOFT <br/> Selected features specified for the message are not <br/> supported by the destination system. This can occur in <br/> gateways when features from one domain cannot be mapped onto <br/> the supported feature in another.</dd> 
<dt>sys_msg_too_big</dt> 
<dd>X.3.4 default DENY</dd>
</dl> <h2>NETWORK AND ROUTING STATUS</h2>
<dl> 
<dt>net_unspecified</dt> 
<dd>X.4.0 default: DENYSOFT</dd> 
<dt>net_directory_server_failed, temp_resolver_failed</dt> 
<dd>X.4.3 default: DENYSOFT</dd> 
<dt>net_system_congested</dt> 
<dd>X.4.5 default: DENYSOFT</dd> 
<dt>net_routing_loop, too_many_hops</dt> 
<dd>X.4.6 default: DENY, but RFC says: <br/> A routing loop caused the message to be forwarded too many <br/> times, either because of incorrect routing tables or a user <br/> forwarding loop. This is useful only as a persistent <br/> transient error. <p>Why do we want to DENYSOFT something like this?</p> </dd>
</dl> <h2>MAIL DELIVERY PROTOCOL STATUS</h2>
<dl> 
<dt>proto_unspecified</dt> 
<dd>X.5.0 default: DENYSOFT</dd> 
<dt>proto_invalid_command</dt> 
<dd>X.5.1 default: DENY</dd> 
<dt>proto_syntax_error</dt> 
<dd>X.5.2 default: DENY</dd> 
<dt>proto_rcpt_list_too_long, too_many_rcpts</dt> 
<dd>X.5.3 default: DENYSOFT</dd> 
<dt>proto_invalid_cmd_args</dt> 
<dd>X.5.4 default: DENY</dd> 
<dt>proto_wrong_version</dt> 
<dd>X.5.5 default: DENYSOFT</dd>
</dl> <h2>MESSAGE CONTENT OR MESSAGE MEDIA STATUS</h2>
<dl> 
<dt>media_unspecified</dt> 
<dd>X.6.0 default: DENYSOFT</dd> 
<dt>media_unsupported</dt> 
<dd>X.6.1 default: DENY</dd> 
<dt>media_conv_prohibited</dt> 
<dd>X.6.2 default: DENY</dd> 
<dt>media_conv_unsupported</dt> 
<dd>X.6.3 default: DENYSOFT</dd> 
<dt>media_conv_lossy</dt> 
<dd>X.6.4 default: DENYSOFT</dd>
</dl> <h2>SECURITY OR POLICY STATUS</h2>
<dl> 
<dt>sec_unspecified</dt> 
<dd>X.7.0 default: DENYSOFT</dd> 
<dt>sec_sender_unauthorized, bad_sender_ip, relaying_denied</dt> 
<dd>X.7.1 default: DENY</dd> 
<dt>sec_list_dest_prohibited</dt> 
<dd>X.7.2 default: DENY</dd> 
<dt>sec_conv_failed</dt> 
<dd>X.7.3 default: DENY</dd> 
<dt>sec_feature_unsupported</dt> 
<dd>X.7.4 default: DENY</dd> 
<dt>sec_crypto_failure</dt> 
<dd>X.7.5 default: DENY</dd> 
<dt>sec_crypto_algorithm_unsupported</dt> 
<dd>X.7.6 default: DENYSOFT</dd> 
<dt>sec_msg_integrity_failure</dt> 
<dd>X.7.7 default: DENY</dd>
</dl>
