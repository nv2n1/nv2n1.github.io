---
title: "chfn(1)"
name: "chfn"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chfn/"
description: "chfn – change full user name and information"
---

<p>chfn – change full user name and information</p> <h2>SYNOPSIS</h2>
<pre><code>chfn [options] [LOGIN]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>chfn</b> command changes the user's full name, office room number, office phone number, and home phone number information for an account in the respective fields of /etc/passwd. This information is typically printed by <b><a href="/docs/linux/man/1-finger/">finger</a></b>(1) and similar programs. A normal user may only change the fields for her own account, subject to the restrictions in /etc/login.defs. (The default configuration is to prevent users from changing their fullname.) The superuser may change any field for any account. Additionally, only the superuser may use the <b>-o</b> option to change the undefined portions of the GECOS field.</p>
<p>These fields must not contain any colons. Except for the <i>other</i> field, they should not contain any comma or equal sign. It is also recommended to avoid non-US-ASCII characters, but this is only enforced for the phone numbers. The <i>other</i> field is used to store accounting information used by other applications.</p>
<p>If <i>LOGIN</i> is not specified, <b>chfn</b> acts on the current user, and prompts for the current user's password.</p> <h2>OPTIONS</h2>
<p>The options which apply to the <b>chfn</b> command are:</p>
<p><b>-f</b>, <b>--full-name</b> <i>FULL_NAME</i></p>
<p>Change the user's full name.</p>
<p><b>-h</b>, <b>--home-phone</b> <i>HOME_PHONE</i></p>
<p>Change the user's home phone number.</p>
<p><b>-o</b>, <b>--other</b> <i>OTHER</i></p>
<p>Change the user's other GECOS information. This field is used to store accounting information used by other applications, and can be changed only by a superuser.</p>
<p><b>-r</b>, <b>--room</b> <i>ROOM_NUMBER</i></p>
<p>Change the user's room number.</p>
<p><b>-R</b>, <b>--root</b> <i>CHROOT_DIR</i></p>
<p>Apply changes in the <i>CHROOT_DIR</i> directory and use the configuration files from the <i>CHROOT_DIR</i> directory. No SELINUX support.</p>
<p><b>-u</b>, <b>--help</b></p>
<p>Display help message and exit.</p>
<p><b>-w</b>, <b>--work-phone</b> <i>WORK_PHONE</i></p>
<p>Change the user's office phone number.</p>
<p>If none of the options is selected, <b>chfn</b> operates in an interactive fashion, prompting the user with the current values for all of the fields. Enter the new value to change the field, or leave the line blank to use the current value. The current value is displayed between a pair of <b> []</b> marks.</p> <h2>CONFIGURATION</h2>
<p>The following configuration variables in /etc/login.defs change the behavior of this tool:</p>
<p><b>CHFN_RESTRICT</b> (string)</p>
<p>This parameter specifies which values in the <i>gecos</i> field of the /etc/passwd file may be changed by regular users using the <b>chfn</b> program. It can be any combination of letters <i>f</i>, <i>r</i>, <i>w</i>, <i>h</i>, for Full name, Room number, Work phone, and Home phone, respectively. For backward compatibility, <i>yes</i> is equivalent to <i>rwh</i> and <i>no</i> is equivalent to <i>frwh</i>. If not specified, only the superuser can make any changes. The most restrictive setting is better achieved by not installing <b>chfn</b> SUID.</p> <h2>FILES</h2>
<p>/etc/login.defs</p>
<p>Shadow password suite configuration.</p>
<p>/etc/passwd</p>
<p>User account information.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chsh/">chsh</a></b>(1), <b>login.defs</b>(5), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5).</p>
