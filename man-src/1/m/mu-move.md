---
title: "mu-move(1)"
name: "mu-move"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mu-move/"
description: "mu-move – move a message file or change its flags"
---

<p>mu-move – move a message file or change its flags</p> <h2>SYNOPSIS</h2>
<pre><code>mu [COMMON-OPTIONS] move [OPTIONS] SRC [--flags=FLAGS] [TARGET]</code></pre><h2>DESCRIPTION</h2>
<p><b>mu move</b> is the command for moving messages in a Maildir or changing their flags.</p>

<p>For any change, both the message file in the file system as well as its representation in the database are updated accordingly.</p>

<p>The source message file and target-maildir must reside under the root-maildir for <b>mu</b>'s database (see <b>mu info store</b>).</p> <h2>MOVE OPTIONS</h2> <h3>--flags <i>flags</i></h3>
<p>Specify the new message flags. See <b>FLAGS</b> for details.</p> <h3>--change-name</h3>
<p>Change the basename of the message file when moving; this can be useful when using some external tools such as <b><a href="/docs/linux/man/1-mbsync/">mbsync</a></b>(1) which otherwise get confused</p> <h3>--update-dups</h3>
<p>Update the flags of duplicate messages too, where &quot;duplicate messages&quot; are defined as all message that share the same message-id. Note that the Draft/Flagged/Trashed flags are deliberately <i>not</i> changed if you change those on the source message.</p> <h3>-n, --dry-run</h3>
<p>Print the target filename(s), but don't change anything.</p>

<p>Note that with the <b>--change-name</b>, the target name is not constant, so you cannot use a dry-run to predict the exact name when doing a `real' run.</p> <h2>COMMON OPTIONS</h2> <h3>-d, --debug</h3>
<p>Makes <b>mu</b> generate extra debug information, useful for debugging the program itself. Debug information goes to the standard logging location; see <b>mu</b>(1).</p> <h3>-q, --quiet</h3>
<p>Causes <b>mu</b> not to output informational messages and progress information to standard output, but only to the log file. Error messages will still be sent to standard error. Note that <b>mu index</b> is much faster with <b>--quiet</b>, so it is recommended you use this option when using <b>mu</b> from scripts etc.</p> <h3>--log-stderr</h3>
<p>Causes <b>mu</b> to not output log messages to standard error, in addition to sending them to the standard logging location.</p> <h3>--nocolor</h3>
<p>Do not use ANSI colors. The environment variable <b>NO_COLOR</b> can be used as an alternative to <b>--nocolor</b>.</p> <h3>-V, --version</h3>
<p>Prints <b>mu</b> version and copyright information.</p> <h3>-h, --help</h3>
<p>Lists the various command line options.</p> <h2>FLAGS</h2>
<p>(Note: if you are not familiar with Maildirs, please refer to the <b><a href="/docs/linux/man/5-maildir/">maildir</a></b>(5) man-page, or see <i>http://cr.yp.to/proto/maildir.html</i>)</p>

<p>The message flags specify the Maildir-metadata for a message and are represented by uppercase letters at the end of the message file name for all `non-new' messages, i.e. messages that live in the <i>cur/</i> sub-directory of a Maildir.</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td>Flag</td> <td>Meaning</td> </tr> <tr> <td>D</td> <td>Draft message</td> </tr> <tr> <td>F</td> <td>Flagged message</td> </tr> <tr> <td>P</td> <td>Passed message (i.e., `forwarded')</td> </tr> <tr> <td>R</td> <td>Replied message</td> </tr> <tr> <td>S</td> <td>Seen message</td> </tr> <tr> <td>T</td> <td>Trashed; to be deleted later</td> </tr>
</table>

<p>New messages (in the <i>new/</i> sub-directory) do not have flags encoded in their file-name; but <b>mu</b> uses `N' in the <b>--flags</b> to represent that:</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td>Flag</td> <td>Meaning</td> </tr> <tr> <td>N</td> <td>New</td> </tr>
</table>

<p>Thus, changing flags means changing the letters at the end of the message file-name, except when setting or removing the `N' (new) flag. Setting or un-setting the New flag causes the message is to be moved from <i>cur/</i> to <i>new/</i> or vice-versa, respectively. When marking a message as New, it looses the other flags.</p> <h2>ABSOLUTE AND RELATIVE FLAGS</h2>
<p>You can specify the flags with the <b>--flags</b> parameter, and do either with either <b>absolute</b> or <b>relative</b> flags.</p>

<p>Absolute flags just specify the new flags by their letters; e.g. to specify a <i>Trashed</i>, <i>Seen</i>, <i>Replied</i> message, you'd use <b>--flags STR</b>.</p>

<p>Relative flags are relative to the current flags for some message, and each of the flags is prefixed with either <b>+</b> (&quot;add this flag&quot;) or <b>-</b> (&quot;remove this flag&quot;).</p>

<p>So to add the <i>Seen</i> flag and remove the <i>Draft</i> flag from whatever the message already has, <b>--flags +S-D</b>.</p>

<p>You cannot combine absolute and relative flags.</p> <h2>EXAMPLES</h2> <h3>change some flags</h3> <pre>$ mu move /home/user/Maildir/inbox/cur/1695559560.a73985881f4611ac2.hostname!2,S --flags +F
/home/user/Maildir/inbox/cur/1695559560.a73985881f4611ac2.hostname!2,FS
</pre> <h3>move to a different maildir</h3> <pre>$ mu move /home/user/Maildir/project1/cur/1695559560.a73985881f4611ac2.hostname!2,S /project2
/home/user/Maildir/project2/cur/1695559560.a73985881f4611ac2.hostname!2,S
</pre> <h2>REPORTING BUGS</h2>
<p>Please report bugs at <i>https://github.com/djcb/mu/issues</i>.</p> <h2>AUTHOR</h2>
<p>Dirk-Jan C. Binnema &lt;djcb@djcbsoftware.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>This manpage is part of <b>mu</b> 1.14.2.</p>

<p>Copyright © 2008-2026 Dirk-Jan C. Binnema. License GPLv3+: GNU GPL version 3 or later <i>https://gnu.org/licenses/gpl.html</i>. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-maildir/">maildir</a></b>(5)</p>
