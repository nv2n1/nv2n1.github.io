---
title: "IM::TcpTransaction(3)"
name: "im-tcptransaction"
section: "3"
letter: "i"
url: "/docs/linux/man/3-im-tcptransaction/"
description: "IM::TcpTransaction – TCP transaction processing interface for SMTP and NNTP"
---

<p>IM::TcpTransaction – TCP transaction processing interface for SMTP and NNTP</p> <h2>SYNOPSIS</h2>
<pre><code> use IM::TcpTransaction;
 $socket = &amp;connect_server(server_list, protocol, log_flag);
 $return_code = &amp;tcp_command(socket, command_string, log_flag);
 @response = &amp;command_response;
 &amp;set_command_response(response_string_list);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>IM::TcpTransaction</i> module handles TCP transaction for SMTP and NNTP.</p>
<p>This modules is provided by IM (Internet Message).</p> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
