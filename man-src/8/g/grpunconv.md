---
title: "grpunconv(8)"
name: "grpunconv"
section: "8"
letter: "g"
url: "/docs/linux/man/8-grpunconv/"
description: "pwconv, pwunconv, grpconv, grpunconv – convert between the system's shadowed and plain account files"
---

<p>pwconv, pwunconv, grpconv, grpunconv – convert between the system's shadowed and plain account files</p> <h2>SYNOPSIS</h2>
<p>pwconv [options]</p><p>pwunconv [options]</p><p>grpconv [options]</p><p>grpunconv [options]</p><h2>DESCRIPTION</h2>
<p>The <b>pwconv</b> command creates shadow from passwd and an optionally existing shadow.</p>
<p>The <b>pwunconv</b> command creates a plain passwd from shadowed passwd and shadow and then removes shadow.</p>
<p>The <b>grpconv</b> command creates gshadow from group and an optionally existing gshadow.</p>
<p>The <b>grpunconv</b> command creates plain group from shadowed group and gshadow and then removes gshadow.</p>
<p>These four programs all operate on the normal and shadow password and group files: /etc/passwd, /etc/group, /etc/shadow, and /etc/gshadow.</p>
<p>Each program acquires the necessary locks before conversion. <b>pwconv</b> and <b>grpconv</b> are similar. First, entries in the shadowed file which don't exist in the plain file are removed. Then, entries in the shadowed file which don't have `x' as the password in plain file are updated. Any missing shadowed entries are added. Finally, passwords in the plain file are replaced with `x'. These programs can be used for initial conversion as well to update the shadowed file if the plain file has been edited by hand.</p>
<p><b>pwconv</b> will use the values of <i>PASS_MIN_DAYS</i>, <i>PASS_MAX_DAYS</i>, and <i>PASS_WARN_AGE</i> from /etc/login.defs when adding new entries to /etc/shadow.</p>
<p>Likewise <b>pwunconv</b> and <b>grpunconv</b> are similar. Passwords in the plain file are updated from the shadowed file. Entries which exist in the plain file but not in the shadowed file are left alone. Finally, the shadowed file is removed. Some password aging information is lost by <b>pwunconv</b>. It will convert what it can.</p> <h2>OPTIONS</h2>
<p>The options which apply to the <b>pwconv</b>, <b>pwunconv</b>, <b>grpconv</b>, and <b>grpunconv</b> commands are:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help message and exit.</p>
<p><b>-R</b>, <b>--root</b> <i>CHROOT_DIR</i></p>
<p>Apply changes in the <i>CHROOT_DIR</i> directory and use the configuration files from the <i>CHROOT_DIR</i> directory. Only absolute paths are supported. No SELINUX support.</p> <h2>BUGS</h2>
<p>Errors in the password or group files (such as invalid or duplicate entries) may cause these programs to loop forever or fail in other strange ways. Please run <b>pwck</b> and <b>grpck</b> to correct any such errors before converting to or from shadowed files.</p> <h2>CONFIGURATION</h2>
<p>The following configuration variable in /etc/login.defs changes the behavior of <b>grpconv</b> and <b>grpunconv</b>:</p>
<p><b>MAX_MEMBERS_PER_GROUP</b> (number)</p>
<p>Maximum members per group entry. When the maximum is reached, a new group entry (line) is started in /etc/group (with the same name, same password, and same GID).</p><p>The default value is 0, meaning that there are no limits in the number of members in a group.</p>
<p>This feature (split group) permits to limit the length of lines in the group file. This is useful to make sure that lines for NIS groups are not larger than 1024 characters.</p>
<p>If you need to enforce such limit, you can use 25.</p>
<p>Note: split groups may not be supported by all tools (even in the Shadow toolsuite). You should not use this variable unless you really need it.</p> <p>The following configuration variables in /etc/login.defs change the behavior of <b>pwconv</b>:</p>
<p><b>PASS_MAX_DAYS</b> (number)</p>
<p>The maximum number of days a password may be used. If the password is older than this, a password change will be forced. If not specified, -1 will be assumed (which disables the restriction).</p>
<p><b>PASS_MIN_DAYS</b> (number)</p>
<p>The minimum number of days allowed between password changes. Any password changes attempted sooner than this will be rejected. If not specified, 0 will be assumed (which disables the restriction).</p>
<p><b>PASS_WARN_AGE</b> (number)</p>
<p>The number of days warning given before a password expires. A zero means warning is given only upon the day of expiration, a value of -1 means no warning is given. If not specified, no warning will be provided.</p> <h2>FILES</h2>
<p>/etc/login.defs</p>
<p>Shadow password suite configuration.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-grpck/">grpck</a></b>(8), <b>login.defs</b>(5), <b><a href="/docs/linux/man/8-pwck/">pwck</a></b>(8).</p>
