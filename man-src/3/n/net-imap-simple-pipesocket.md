---
title: "Net::IMAP::Simple::PipeSocket(3)"
name: "net-imap-simple-pipesocket"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-imap-simple-pipesocket/"
description: "Net::IMAP::Simple::PipeSocket – a little wrapper around IPC-Open3 that feels like a socket"
---

<p>Net::IMAP::Simple::PipeSocket – a little wrapper around IPC-Open3 that feels like a socket</p> <h2>SYNOPSIS</h2>
<p>This module is really just a wrapper around IPC-Open3 that can be dropped in place of a socket handle. The Net::IMAP::Simple code assumes the socket is always a socket and is never a pipe and re-writing it all would be horrible.</p><p>This abstraction is used only for that purpose.</p>
