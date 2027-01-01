---
title: "IM::Nntp(3)"
name: "im-nntp"
section: "3"
letter: "i"
url: "/docs/linux/man/3-im-nntp/"
description: "IM::Nntp – NNTP hanlder"
---

<p>IM::Nntp – NNTP hanlder</p> <h2>SYNOPSIS</h2>
<pre><code> use IM::Nntp;
 $return_code = &amp;nntp_transaction(server_list, newsgroups,
     part_current, part_total, authuser);
 $return_code = &amp;nntp_close;</code></pre><p>Other subroutines: nntp_open nntp_article nntp_list nntp_command nntp_command_response nntp_next_response nntp_get_message nntp_get_msg nntp_head_as_string nntp_spec</p><h2>DESCRIPTION</h2>
<p>The <i>IM::Nntp</i> module handles NNTP.</p>
<p>This modules is provided by IM (Internet Message).</p> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
