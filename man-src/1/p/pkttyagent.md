---

title: "pkttyagent(1)"
name: "pkttyagent"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkttyagent/"
description: "pkttyagent – Textual authentication helper"
---

<p>pkttyagent – Textual authentication helper</p> <h2>SYNOPSIS</h2>
<p>pkttyagent [--version] [--help]</p><p>pkttyagent [--process { pid | pid,pid-start-time } | --system-bus-name busname] [--notify-fd fd] [--fallback]</p><h2>DESCRIPTION</h2>
<p><b>pkttyagent</b> is used to start a textual authentication agent for the subject specified by either <b>--process</b> or <b>--system-bus-name</b>. If neither of these options are given, the parent process is used.</p>
<p>To get notified when the authentication agent has been registered either listen to the Changed D-Bus signal or use <b>--notify-fd</b> to pass the number of a file descriptor that has been passed to the program. This file descriptor will then be closed when the authentication agent has been successfully registered.</p>
<p>If <b>--fallback</b> is used, the textual authentication agent will not replace an existing authentication agent.</p> <h2>RETURN VALUE</h2>
<p>If the authentication agent could not be registered, <b>pkttyagent</b> exits with an exit code of 127. Diagnostic messages are printed on standard error.</p>
<p>If one or more of the options passed are malformed, <b>pkttyagent</b> exits with an exit code of 126. If stdin is a tty, then this manual page is also shown.</p>
<p>If the authentication agent was successfully registered, <b>pkttyagent</b> will keep running, interacting with the user as needed. When its services are no longer needed, the process can be killed.</p> <h2>NOTES</h2>
<p>Since process identifiers can be recycled, the caller should always use <i>pid,pid-start-time</i> when using the <b>--process</b> option. The value of <i>pid-start-time</i> can be determined by consulting e.g. the <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5) file system depending on the operating system. If only <i>pid</i> is passed to the <b>--process</b> option, then <b>pkttyagent</b> will look up the start time itself but note that this may be racy.</p> <h2>AUTHOR</h2>
<p>Written by David Zeuthen &lt;davidz@redhat.com&gt; with a lot of help from many others.</p> <h2>BUGS</h2>
<p>Please send bug reports to either the distribution or the polkit-devel mailing list, see <b>https://github.com/polkit-org/polkit#bugs-and-development</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-polkit/">polkit</a></b>(8), <b><a href="/docs/linux/man/8-polkitd/">polkitd</a></b>(8), <b><a href="/docs/linux/man/1-pkaction/">pkaction</a></b>(1), <b><a href="/docs/linux/man/1-pkcheck/">pkcheck</a></b>(1), <b><a href="/docs/linux/man/1-pkexec/">pkexec</a></b>(1)</p>
