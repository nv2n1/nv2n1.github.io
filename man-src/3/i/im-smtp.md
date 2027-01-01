---
title: "IM::Smtp(3)"
name: "im-smtp"
section: "3"
letter: "i"
url: "/docs/linux/man/3-im-smtp/"
description: "IM::Smtp – SMTP handler"
---

<p>IM::Smtp – SMTP handler</p> <h2>SYNOPSIS</h2>
<pre><code> use IM::Smtp;
 $return_code = &amp;smtp_open(current_server, server_list, log_flag);
 $return_code = &amp;smtp_close(socket, savehist_flag);
 $return_code = &amp;smtp_transaction(bcc_flag, part_current, part_total);
 $return_code = &amp;smtp_transaction_for_error_notify;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>IM::Smtp</i> module handles SMTP.</p>
<p>This modules is provided by IM (Internet Message).</p> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
