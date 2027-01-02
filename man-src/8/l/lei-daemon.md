---
title: "lei-daemon(8)"
name: "lei-daemon"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lei-daemon/"
description: "lei-daemon – technical information for local email interface daemon"
---

<p>lei-daemon – technical information for local email interface daemon</p> <h2>DESCRIPTION</h2>
<p>This documentation is a high-level overview for developers and administrators interested in how lei works.</p>
<p>lei-daemon is a background daemon which powers the <b>lei</b>(1) command-line tool. It may support virtual users and read-write IMAP+JMAP APIs in the future. It is designed to optimize shell completion by avoiding module loading costs, monitor Maildirs (and in the near future, IMAP folders) for changes.</p> <h3>worker processes</h3>
<p>Most commands cause lei-daemon to <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) new worker processes to isolate and parallelize work. lei-daemon is significantly more aggressive than read-only <b>public-inbox-daemon</b>(8) processes with regards to resource use since it's not designed to support C10K/C100K scenarios.</p> <h3>file descriptor passing</h3>
<p>FD passing is used to reduce IPC costs for bulk I/O when importing large mboxes from stdin and dumping large mboxes to stdout.</p> <h3>SOCK_SEQPACKET</h3>
<p>SOCK_SEQPACKET sockets are used for both communicating with <b>lei</b>(1) and to internal workers. SOCK_SEQPACKET guarantees reliability (unlike SOCK_DGRAM), allows easy load distribution, and saves developers the trouble of maintaining stream parsers.</p> <h3>file monitoring</h3>
<p>Inotify or EVFILT_VNODE is used depending on the platform to monitor Maildirs for changes and track keyword changes.</p>
<p>The listen socket (default: &quot;$XDG_RUNTIME_DIR/lei/5.seq.sock&quot;) is also monitored, and the daemon will automatically shutdown if it is unlinked.</p> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-overview</b>(7), <b>lei-daemon-kill</b>(1), <b>lei-daemon-pid</b>(1)</p>
