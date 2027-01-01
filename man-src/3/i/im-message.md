---
title: "IM::Message(3)"
name: "im-message"
section: "3"
letter: "i"
url: "/docs/linux/man/3-im-message/"
description: "IM::Message – mail/news message handler"
---

<p>IM::Message – mail/news message handler</p> <h2>SYNOPSIS</h2>
<pre><code> use IM::Message;</code></pre><p>Subroutines: read_header message_size put_header read_body put_body rewrite_header rewrite_resend_header body_qp_encode body_base64_encode put_mimed_bcc put_mimed_partial put_mimed_error_notify set_crlf crlf gen_message_id gen_date header_value add_header kill_header kill_empty_header sort_header</p><h2>DESCRIPTION</h2>
<p>The <i>IM::Message</i> module handles mail/news messages.</p>
<p>This modules is provided by IM (Internet Message).</p> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
