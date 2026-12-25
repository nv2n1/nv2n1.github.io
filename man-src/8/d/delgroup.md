---
title: "delgroup(8)"
name: "delgroup"
section: "8"
letter: "d"
url: "/docs/linux/man/8-delgroup/"
description: "deluser, delgroup – remove a user or group from the system"
---

<p>deluser, delgroup – remove a user or group from the system</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>deluser</code></td> <td>[<b>--backup</b>] [<b>--backup-suffix</b> <i>str</i>] [<b>--backup-to</b> <i>dir</i>] [<b>--conf</b> <i>file</i>] [<b>--debug</b>] [<b>--remove-all-files</b>] [<b>--remove-home</b>] [<b>--quiet</b>] [<b>--verbose</b>] [<b>--stdoutmsglevel</b> <i>prio</i>] [<b>--stderrmsglevel</b> <i>prio</i>] [<b>--logmsglevel</b> <i>prio</i>] [<b>--lock</b>] <b>user</b></td> </tr>
</table><table> <tr> <td><code>deluser</code></td> <td>[<b>--system</b>] [<b>--backup</b>] [<b>--backup-suffix</b> <i>str</i>] [<b>--backup-to</b> <i>dir</i>] [<b>--conf</b> <i>file</i>] [<b>--debug</b>] [<b>--remove-all-files</b>] [<b>--remove-home</b>] [<b>--quiet</b>] [<b>--verbose</b>] [<b>--stdoutmsglevel</b> <i>prio</i>] [<b>--stderrmsglevel</b> <i>prio</i>] [<b>--logmsglevel</b> <i>prio</i>] [<b>--lock</b>] [<b>--force-delete</b>] <b>user</b></td> </tr>
</table><table> <tr> <td><code>deluser</code></td> <td><b>--group</b> [<b>--conf</b> <i>file</i>] [<b>--debug</b>] [<b>--only-if-empty</b>] [<b>--quiet</b>] [<b>--verbose</b>] [<b>--stdoutmsglevel</b> <i>prio</i>] [<b>--stderrmsglevel</b> <i>prio</i>] [<b>--logmsglevel</b> <i>prio</i>] <b>group</b></td> </tr>
</table><table> <tr> <td><code>delgroup</code></td> <td>[<b>--system</b>] [<b>--conf</b> <i>file</i>] [<b>--debug</b>] [<b>--only-if-empty</b>] [<b>--quiet</b>] [<b>--verbose</b>] [<b>--stdoutmsglevel</b> <i>prio</i>] [<b>--stderrmsglevel</b> <i>prio</i>] [<b>--logmsglevel</b> <i>prio</i>] <b>group</b></td> </tr>
</table><table> <tr> <td><code>deluser</code></td> <td>[<b>--conf</b> <i>file</i>] [<b>--debug</b>] [<b>--quiet</b>] [<b>--verbose</b>] [<b>--stdoutmsglevel</b> <i>prio</i>] [<b>--stderrmsglevel</b> <i>prio</i>] [<b>--logmsglevel</b> <i>prio</i>] <b>user</b> <b>group</b></td> </tr>
</table><table> <tr> <td><code>deluser</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>deluser</code></td> <td><b>--version</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>deluser</b> and <b>delgroup</b> remove users and groups from the system according to command line options and configuration information in <i>/etc/deluser.conf</i> and <i>/etc/adduser.conf</i>.</p>
<p>They are more Debian specific front ends to the <b>userdel</b> and <b>groupdel</b> programs, which are more distribution agnostic. <b>deluser</b> and <b>delgroup</b> can remove the home directory as option or even all files on the system owned by the user to be removed, run a custom script, and have other features.</p>
<p>For a full list and explanations of all options, see the OPTIONS section.</p>
<p><b>deluser</b> and <b>delgroup</b> can be run in one of three modes:</p>
 <h3>Remove a user</h3>
<p>If called with one non-option argument and without the <b>--group</b> option, <b>deluser</b> will remove a non-system user.</p>
<p>Note: If <b>deluser</b> is called with the <b>--lock</b> option, the user account will be locked rather than removed as described here; see <b>--lock</b>, below.</p>
<p>By default, <b>deluser</b> will remove the user without removing the home directory, the mail spool or any other files on the system owned by the user. Removing the home directory and mail spool can be achieved using the <b>--remove-home</b> option.</p>
<p>The <b>--remove-all-files</b> option removes all files on the system owned by the user. Note that if you activate both options <b>--remove-home</b> will have no additional effect because all files including the home directory and mail spool are already covered by the <b>--remove-all-files</b> option.</p>
<p>If you want to backup all files before deleting them you can activate the <b>--backup</b> option which will create a file <i>username.tar(.gz|.bz2)</i> in the directory specified by the <b>--backup-to</b> option.</p>
<p>By default, the backup archive is compressed with <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1). To change this, the <b>--backup-suffix</b> option can be set to any suffix supported by <b>tar --auto-compress</b>.</p>
<p><b>deluser</b> will refuse to remove the root account.</p>
<p>If the <b>--system</b> option is given on the command line, the delete operation is actually executed only if the user is a system user. This avoids accidentally deleting non-system users. Additionally, if the user does not exist, no error value is returned. Debian package maintainer scripts may use this flag to remove system users or groups while ignoring the case where the removal already occurred.</p>
 <h3>Remove a group</h3>
<p>If <b>deluser</b> is called with the <b>--group</b> option, or <b>delgroup</b> is called, a group will be removed. The primary group of an existing user cannot be removed. If the option <b>--only-if-empty</b> is given, the group won't be removed if it has any members left.</p>
<p>The <b>--system</b> option adds the same functionality as for users, respectively.</p>
 <h3>Remove a user from a specific group</h3>
<p>If called with two non-option arguments, <b>deluser</b> will remove a user from a specific group.</p>
 <h2>OPTIONS</h2>
<p>Different modes of <b>deluser</b> allow different options. If no valid modes are listed for a option, it is accepted in all modes.</p>
<p>Short versions for certain options may exist for historical reasons. They are going to stay supported, but are removed from the documentation. Users are advised to migrate to the long version of options.</p>
<dl> 
<dt><b>--backup</b></dt> 
<dd>Backup all files contained in the userhome and the mailspool file to a file named <i>username.tar.bz2</i> or <i>username.tar.gz</i>. Valid modes: <b>deluser</b>, <b>deluser --system</b>.</dd> 
<dt><b>--backup-suffix </b>str</dt> 
<dd>Select compression algorithm for a home directory backup. Can be set to any suffix recognized by <b>tar --auto-compress</b>. Defaults to <i>.gz</i>. Valid modes: <b>deluser</b>, <b>deluser --system</b>.</dd> 
<dt><b>--backup-to </b><i>dir</i></dt> 
<dd>Place the backup files not in the current directory but in <i>dir</i>. This implicitly sets <b>--backup</b> also. Defaults to the current working directory. Valid modes: <b>deluser</b>, <b>deluser --system</b>.</dd> 
<dt><b>--conf</b><i> file</i></dt> 
<dd>Use <i>file</i> instead of the default files <i>/etc/deluser.conf</i> and <i>/etc/adduser.conf</i>. Multiple --conf options may be given.</dd> 
<dt><b>--debug</b></dt> 
<dd>Synonymous to <b>--stdoutmsglevel=debug</b>. Deprecated.</dd> 
<dt><b>--group</b></dt> 
<dd>Remove a group. This is the default action if the program is invoked as <i>delgroup</i>. Valid mode: <b>deluser</b>.</dd> 
<dt><b>--help</b></dt> 
<dd>Display brief instructions.</dd> 
<dt><b>--only-if-empty</b></dt> 
<dd>Only remove if no members are left. Valid modes: <b>deluser --group</b>, <b>delgroup</b>.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Synonymous to <b>--stdoutmsglevel=warn</b>. Deprecated.</dd> 
<dt><b>--remove-all-files</b></dt> 
<dd>Remove all files from the system owned by this user. Note: --remove-home does not have an effect any more. If <b>--backup</b> is specified, the files are deleted after having performed the backup. Valid modes: <b>deluser</b>, <b>deluser --system</b>.</dd> 
<dt><b>--remove-home</b></dt> 
<dd>Remove the home directory of the user and its mailspool. If <b>--backup</b> is specified, the files are deleted after having performed the backup. Valid modes: <b>deluser</b>, <b>deluser --system</b>.</dd> 
<dt><b>--system</b></dt> 
<dd>Only delete if user/group is a system user/group. If the user does not exist, no error value is returned. Valid modes: <b>deluser</b>, <b>deluser --system</b>.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Synonymous to <b>--stdoutmsglevel=info</b>. Deprecated.</dd> 
<dt><b>--stdoutmsglevel</b><i> prio</i></dt> 
 
<dt><b>--stderrmsglevel</b><i> prio</i></dt> 
 
<dt><b>--logmsglevel</b><i> prio</i></dt> 
<dd>Minimum priority for messages logged to syslog/journal and the console, respectively. Values are <i>trace</i>, <i>debug</i>, <i>info</i>, <i>warn</i>, <i>err</i>, and <i>fatal</i>. Messages with the priority set here or higher get printed to the respective medium. Messages printed to stderr are not repeated on stdout. That allows the local admin to control <b>adduser</b>'s chattiness on the console and in the log independently, keeping probably confusing information to itself while still leaving helpful information in the log.</dd> 
<dt><b>--lock</b></dt> 
<dd>If <b>deluser</b> is called with the <b>--lock</b> option, the user account will be locked rather than removed. In this case, the user's password is invalidated and the account is set to expired; no other action is taken. A locked account may be subsequently unlocked using <b>adduser</b> <b>--unlock</b>. <p>System users may be set to lock upon delete by default by setting <b>SYS_DELETE_ACTION</b>=<b>lock</b> in <b>/etc/deluser.conf</b>. <b>--force-delete</b> If deleting a system user, and the default <b>SYS_DELETE_ACTION</b> would lock the account, instead delete it normally.</p> </dd> 
<dt><b>--version</b></dt> 
<dd>Display version and copyright information.  </dd>
</dl> <h2>LOGGING</h2>
<p><b>deluser</b> uses extensive and configurable logging to tailor its verbosity to the needs and wishes of the system administrator.</p>
<p>This works similar to <b>adduser</b>. See <b><a href="/docs/linux/man/8-adduser/">adduser</a></b>(8) for all the details.</p>
 <h2>EXIT VALUES</h2>
<p>The exit values documented in <a href="/docs/linux/man/8-adduser/">adduser</a>(8) also apply for <b>deluser</b>.</p>
 <h2>SECURITY</h2>
<p><b>deluser</b> needs root privileges and offers, via the <b>--conf</b> command line option to use different configuration files. Do not use <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8) or similar tools to give partial privileges to <b>deluser</b> with restricted command line parameters. This is easy to circumvent and might allow users to obtain privileges they are not supposed to have. If you want this, consider writing your own wrapper script and giving privileges to execute that script.</p>
 <h2>FILES</h2>
<p><i>/etc/deluser.conf</i> Default configuration file for <b><a href="/docs/linux/man/8-deluser/">deluser</a></b>(8) and <b><a href="/docs/linux/man/8-delgroup/">delgroup</a></b>(8)</p>
<dl> 
<dt><i>/usr/local/sbin/deluser.local</i></dt> 
<dd>Optional custom add-ons, see <b>deluser.local</b>(8)  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-adduser/">adduser</a></b>(8), <b>deluser.conf</b>(5), <b>deluser.local.conf</b>(8), <b><a href="/docs/linux/man/8-groupdel/">groupdel</a></b>(8), <b><a href="/docs/linux/man/8-userdel/">userdel</a></b>(8)</p>
