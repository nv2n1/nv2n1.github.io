---

title: "ssh-import-id-lp(1)"
name: "ssh-import-id-lp"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssh-import-id-lp/"
description: "ssh-import-id – retrieve one or more public keys from a public keyserver and append them to the current user's authorized_keys file (or some other specified file)"
---

<p><b>ssh-import-id</b> - retrieve one or more public keys from a public keyserver and append them to the current user's authorized_keys file (or some other specified file)</p>
 <h2>SYNOPSIS</h2>
<p>ssh-import-id [options] USER_ID_1 [gh:USER_ID_2] ... [lp:USER_ID_n]</p><p>ssh-import-id-lp USER_ID_1 [USER_ID_2] ... [USER_ID_n]</p><p>ssh-import-id-gh USER_ID_1 [USER_ID_2] ... [USER_ID_n]</p><h2>OPTIONS</h2><p> -h | --help		usage <br/> -o | --output F	write output to file 'F' (default ~/.ssh/authorized_keys, use &quot;-&quot; for standard out) <br/> -r | --remove 	remove keys from authorized keys file 'F' <br/> -u | --useragent U	append U to the user agent string <br/> PROTO:USER_ID		Protocol can be 'lp' for Launchpad.net, or 'gh' for Github.com</p>
 <h2>DESCRIPTION</h2>
<p>This utility will securely contact a public keyserver and retrieve one or more user's public keys, and append these to the current user's <i>~/.ssh/authorized_keys</i> file, standard output or any other specified output file.</p>
<p>User IDs can be prepended by a protocol:</p>
<p> <br/> - <b>lp:</b> to use <i>https://launchpad.net/~%s/+sshkeys</i> <br/> - <b>gh:</b> to use <i>https://api.github.com/users/%s/keys</i></p>
<p>If the protocol is not explicitly specified, then <b>ssh-import-id</b> will read a URL variable string from <i>/etc/ssh/ssh_import_id</i> as installed by your package manager and configured by your system administrator. You can override this locally by exporting the string you want in a URL environment variable. If all of these are empty, then the protocol is assumed to be &quot;lp:&quot;, which was the original target implementation of this tool.</p>
<p>Any keys added will be &quot;labled&quot; with a trailing comment, &quot;# ssh-import-id PROTO:USER_ID&quot;. Revoking keys will first look for lines in the authorized keys file ending with that label.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-ssh/">ssh</a></i>(1)</p>
 <h2>FILES</h2>
<p><i>/etc/ssh/ssh_import_id</i></p>
 <h2>AUTHOR</h2>
<p>This manpage and the utility was written by Dustin Kirkland &lt;dustin.kirkland@gmail.com&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
