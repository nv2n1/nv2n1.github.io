---

title: "pkaction(1)"
name: "pkaction"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkaction/"
description: "pkaction – Get details about a registered action"
---

<p>pkaction – Get details about a registered action</p> <h2>SYNOPSIS</h2>
<p>pkaction [--version] [--help]</p><p>pkaction [--verbose]</p><p>pkaction --action-id action [--verbose]</p><h2>DESCRIPTION</h2>
<p><b>pkaction</b> is used to obtain information about registered polkit actions. If called without <b>--action-id</b> then all actions are displayed. Otherwise the action <i>action</i>. If called without the <b>--verbose</b> option only the name of the action is shown. Otherwise details about the actions are shown.</p> <h2>RETURN VALUE</h2>
<p>On success <b>pkaction</b> returns 0. Otherwise a non-zero value is returned and a diagnostic message is printed on standard error.</p> <h2>AUTHOR</h2>
<p>Written by David Zeuthen &lt;davidz@redhat.com&gt; with a lot of help from many others.</p> <h2>BUGS</h2>
<p>Please send bug reports to either the distribution or the polkit-devel mailing list, see <b>https://github.com/polkit-org/polkit#bugs-and-development</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-polkit/">polkit</a></b>(8), <b><a href="/docs/linux/man/8-polkitd/">polkitd</a></b>(8), <b><a href="/docs/linux/man/1-pkcheck/">pkcheck</a></b>(1), <b><a href="/docs/linux/man/1-pkexec/">pkexec</a></b>(1), <b><a href="/docs/linux/man/1-pkttyagent/">pkttyagent</a></b>(1)</p>
