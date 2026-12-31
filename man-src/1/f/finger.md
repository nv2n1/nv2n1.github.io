---

title: "finger(1)"
name: "finger"
section: "1"
letter: "f"
url: "/docs/linux/man/1-finger/"
description: "finger – user information lookup program"
---

<p><code>finger</code> – user information lookup program</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>finger</code></td> <td>[<code>-lmsp</code>] [<var>user ...</var>] [<var>user@host ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>finger</code> displays information about the system users.</p>
<p>Options are:</p>
<dl> 
<dt><code>-s</code></dt> 
<dd><code>Finger</code> displays the user's login name, real name, terminal name and write status (as a ``*'' after the terminal name if write permission is denied), idle time, login time, office location and office phone number. <p>Login time is displayed as month, day, hours and minutes, unless more than six months ago, in which case the year is displayed rather than the hours and minutes.</p> <p>Unknown devices as well as nonexistent idle and login times are displayed as single asterisks.</p> </dd> 
<dt><code>-l</code></dt> 
<dd>Produces a multi-line format displaying all of the information described for the <code>-s</code> option as well as the user's home directory, home phone number, login shell, mail status, and the contents of the files “.plan”, “.project”, “.pgpkey” and “.forward” from the user's home directory. <p>Phone numbers specified as eleven digits are printed as ``+N-NNN-NNN-NNNN''. Numbers specified as ten or seven digits are printed as the appropriate subset of that string. Numbers specified as five digits are printed as ``xN-NNNN''. Numbers specified as four digits are printed as ``xNNNN''.</p> <p>If write permission is denied to the device, the phrase ``(messages off)'' is appended to the line containing the device name. One entry per user is displayed with the <code>-l</code> option; if a user is logged on multiple times, terminal information is repeated once per login.</p> <p>Mail status is shown as ``No Mail.'' if there is no mail at all, ``Mail last read DDD MMM ## HH:MM YYYY (TZ)'' if the person has looked at their mailbox since new mail arriving, or ``New mail received ...'', `` Unread since ...'' if they have new mail.</p> </dd> 
<dt><code>-p</code></dt> 
<dd>Prevents the <code>-l</code> option of <code>finger</code> from displaying the contents of the “.plan”, “.project” and “.pgpkey” files.</dd> 
<dt><code>-m</code></dt> 
<dd>Prevent matching of <var>user</var> names. <var>User</var> is usually a login name; however, matching will also be done on the users' real names, unless the <code>-m</code> option is supplied. All name matching performed by <code>finger</code> is case insensitive.</dd>
</dl>
<p>If no options are specified, <code>finger</code> defaults to the <code>-l</code> style output if operands are provided, otherwise to the <code>-s</code> style. Note that some fields may be missing, in either format, if information is not available for them.</p>
<p>If no arguments are specified, <code>finger</code> will print an entry for each user currently logged into the system.</p>
<p><code>Finger</code> may be used to look up users on a remote machine. The format is to specify a <var>user</var> as “<code>user@host</code>”, or “<code>@host</code>”, where the default output format for the former is the <code>-l</code> style, and the default output format for the latter is the <code>-s</code> style. The <code>-l</code> option is the only option that may be passed to a remote machine.</p>
<p>If standard output is a socket, <code>finger</code> will emit a carriage return (^M) before every linefeed (^J). This is for processing remote finger requests when invoked by fingerd(8).</p> <h2>FILES</h2>
<dl> 
<dt>~/.nofinger</dt> 
<dd>If finger finds this file in a user's home directory, it will, for finger requests originating outside the local host, firmly deny the existence of that user. For this to work, the finger program, as started by fingerd(8), must be able to see the .nofinger file. This generally means that the home directory containing the file must have the other-users-execute bit set (o+x). See <a href="/docs/linux/man/1-chmod/">chmod</a>(1). If you use this feature for privacy, please test it with ``finger @localhost'' before relying on it, just in case.</dd> 
<dt>~/.plan</dt> <dd style="width: auto;"> </dd> 
<dt>~/.project</dt> <dd style="width: auto;"> </dd> 
<dt>~/.pgpkey</dt> 
<dd>These files are printed as part of a long-format request. The .plan file may be arbitrarily long.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-chfn/">chfn</a>(1), <a href="/docs/linux/man/1-passwd/">passwd</a>(1), <a href="/docs/linux/man/1-w/">w</a>(1), <a href="/docs/linux/man/1-who/">who</a>(1)</p> <h2>HISTORY</h2>
<p>The <code>finger</code> command appeared in 3.0BSD.</p>
