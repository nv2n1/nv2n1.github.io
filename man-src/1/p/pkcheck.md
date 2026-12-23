---

title: "pkcheck(1)"
name: "pkcheck"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkcheck/"
description: "pkcheck – Check whether a process is authorized"
---

<p>pkcheck – Check whether a process is authorized</p> <h2>SYNOPSIS</h2>
<p>pkcheck [--version] [--help|-h]</p><p>pkcheck [--list-temp]</p><p>pkcheck [--revoke-temp]</p><p>pkcheck --action-id|-a action {--process|-p { pid | pid,pid-start-time | pid,pid-start-time,uid } | --system-bus-name|-s busname} [--allow-user-interaction|-u] [--enable-internal-agent] [--detail|-d key value...]</p><h2>DESCRIPTION</h2>
<p><b>pkcheck</b> is used to check whether a process, specified by either <b>--process</b> (see below) or <b>--system-bus-name</b>, is authorized for <i>action</i>. The <b>--detail</b> option can be used zero or more times to pass details about <i>action</i>. If <b>--allow-user-interaction</b> is passed, <b>pkcheck</b> blocks while waiting for authentication.</p>
<p>The invocation <b>pkcheck --list-temp</b> will list all temporary authorizations for the current session and <b>pkcheck --revoke-temp</b> will revoke all temporary authorizations for the current session.</p>
<p>This command is a simple wrapper around the polkit D-Bus interface; see the D-Bus interface documentation for details.</p> <h2>RETURN VALUE</h2>
<p>If the specified process is authorized, <b>pkcheck</b> exits with a return value of 0. If the authorization result contains any details, these are printed on standard output as key/value pairs using environment style reporting, e.g. first the key followed by a an equal sign, then the value followed by a newline.</p>
 <pre>KEY1=VALUE1
KEY2=VALUE2
KEY3=VALUE3
...</pre> <p>Octets that are not in [a-zA-Z0-9_] are escaped using octal codes prefixed with <i>\</i>. For example, the UTF-8 string <i>føl,你好</i> will be printed as <i>f\303\270l\54\344\275\240\345\245\275</i>.</p>
<p>If the specified process is not authorized, <b>pkcheck</b> exits with a return value of 1 and a diagnostic message is printed on standard error. Details are printed on standard output.</p>
<p>If the specified process is not authorized because no suitable authentication agent is available or if the <b>--allow-user-interaction</b> wasn't passed, <b>pkcheck</b> exits with a return value of 2 and a diagnostic message is printed on standard error. Details are printed on standard output.</p>
<p>If the specified process is not authorized because the authentication dialog / request was dismissed by the user, <b>pkcheck</b> exits with a return value of 3 and a diagnostic message is printed on standard error. Details are printed on standard output.</p>
<p>If an error occurred while checking for authorization, <b>pkcheck</b> exits with a return value of 127 with a diagnostic message printed on standard error.</p>
<p>If one or more of the options passed are malformed, <b>pkcheck</b> exits with a return value of 126. If stdin is a tty, then this manual page is also shown.</p> <h2>NOTES</h2>
<p>Do not use either the bare <i>pid</i> or <i>pid,start-time</i> syntax forms for <b>--process</b>. There are race conditions in both. New code should always use <i>pid,pid-start-time,uid</i>. The value of <i>start-time</i> can be determined by consulting e.g. the <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5) file system depending on the operating system. If fewer than 3 arguments are passed, <b>pkcheck</b> will attempt to look up them up internally, but note that this may be racy.</p>
<p>If your program is a daemon with e.g. a custom Unix domain socket, you should determine the <i>uid</i> parameter via operating system mechanisms such as PEERCRED.</p> <h2>AUTHENTICATION AGENT</h2>
<p><b>pkcheck</b>, like any other polkit application, will use the authentication agent registered for the process in question. However, if no authentication agent is available, then <b>pkcheck</b> can register its own textual authentication agent if the option <b>--enable-internal-agent</b> is passed.</p> <h2>AUTHOR</h2>
<p>Written by David Zeuthen &lt;davidz@redhat.com&gt; with a lot of help from many others.</p> <h2>BUGS</h2>
<p>Please send bug reports to either the distribution or the polkit-devel mailing list, see <b>https://github.com/polkit-org/polkit#bugs-and-development</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-polkit/">polkit</a></b>(8), <b><a href="/docs/linux/man/8-polkitd/">polkitd</a></b>(8), <b><a href="/docs/linux/man/1-pkaction/">pkaction</a></b>(1), <b><a href="/docs/linux/man/1-pkexec/">pkexec</a></b>(1), <b><a href="/docs/linux/man/1-pkttyagent/">pkttyagent</a></b>(1)</p>
