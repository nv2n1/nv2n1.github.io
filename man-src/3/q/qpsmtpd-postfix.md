---
title: "Qpsmtpd::Postfix(3)"
name: "qpsmtpd-postfix"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qpsmtpd-postfix/"
description: "Qpsmtpd::Postfix – postfix queueing support for qpsmtpd"
---

<p>Qpsmtpd::Postfix – postfix queueing support for qpsmtpd</p> <h3>DESCRIPTION</h3>
<p>This package implements the protocol Postfix servers use to communicate with each other. See src/global/rec_type.h in the postfix source for details.</p> <h3>print_msg_line($line)</h3>
<p>print one line of a message to cleanup.</p>
<p>This removes any linefeed characters from the end of the line and splits the line across several records if it is longer than 1024 chars.</p> <h3>inject_mail($transaction)</h3>
<p>(class method) inject mail in $transaction into postfix queue via cleanup. $transaction is supposed to be a Qpsmtpd::Transaction object.</p>
