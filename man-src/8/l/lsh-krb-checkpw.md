---
title: "lsh-krb-checkpw(8)"
name: "lsh-krb-checkpw"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lsh-krb-checkpw/"
description: "lsh-krb-checkpw – program to check a Kerberos username/password combination"
---

<p>lsh-krb-checkpw – program to check a Kerberos username/password combination</p> <h2>SYNOPSIS</h2>
<pre><code>lsh-krb-checkpw username-to-check</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>lsh-krb-checkpw</b> command. This manual page was written for the Debian distribution because the original program does not have a manual page. Instead, it has documentation in the GNU Info format; see below.</p>
<p><b>lsh-krb-checkpw</b> is a program that checks if a username and password combination is valid for login by doing a kerberos lookup. It is designed to be used as a password helper program for <b>lshd (8)</b>, (eg. <b>--password-helper=/usr/sbin/lsh-krb-checkpw</b>.</p>
<p><b>lsh-krb-checkpw</b> takes one required argument, which is the username, and reads the password from stdin, then returns 0 if the password is valid, or 1 otherwise. Note that the password must be supplied exactly, ie. there must be no newline after the password, so if invoking from a shell, just type &quot;&lt;your-password&gt;&lt;CTRL-D&gt;&quot;.</p> <h2>SEE ALSO</h2>
<p><b>lsh</b>(1), <b>lshd</b>(8). The programs are documented fully by <i>Lsh</i>, available via the Info system.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Timshel Knoll &lt;timshel@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
