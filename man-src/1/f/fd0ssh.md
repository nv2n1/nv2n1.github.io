---

title: "fd0ssh(1)"
name: "fd0ssh"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fd0ssh/"
description: "fd0ssh – pipe for password-over-stdin support to ssh"
---

<p>fd0ssh – pipe for password-over-stdin support to ssh</p> <h2>Syntax</h2>
<p><b>fd0ssh</b> <i>mount_command</i></p> <h2>Description</h2>
<p>This is a wrapper for ssh which reads the password from stdin and sets things up so that ssh will recall the wrapper to get the password, which will be read from the parent process using a pipe.</p>
<p>It is used by <b><a href="/docs/linux/man/8-pam_mount/">pam_mount</a></b>(8) to mount SSH-based filesystems, such as ccgfs and sshfs.</p> <h2>See also</h2>
<p><b>hxtools</b>(7)</p>
<p>Idea by John S. Skogtvedt, http://www.debian-administration.org/articles/587</p>
