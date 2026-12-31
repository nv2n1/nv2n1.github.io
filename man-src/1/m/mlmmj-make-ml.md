---

title: "mlmmj-make-ml(1)"
name: "mlmmj-make-ml"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mlmmj-make-ml/"
description: "mlmmj-make-ml – create a mailing list for mlmmj"
---

<p><code>mlmmj-make-ml</code> – create a mailing list for mlmmj</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mlmmj-make-ml</code></td> <td>[<code>-h</code>] [<code>-L</code> <var>listname</var>] [<code>-s</code> <var>spooldir</var>] [<code>-a</code>] [<code>-user</code>] [<code>-z</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>-h</code></dt> 
<dd>Display help</dd> 
<dt><code>-L</code> <var>listname</var></dt> 
<dd>The name of the mailing list</dd> 
<dt><code>-s</code> <var>spooldir</var></dt> 
<dd>Your spool directory (default /var/spool/mlmmj)</dd> 
<dt><code>-a</code></dt> 
<dd>Create the needed entries in your /etc/aliases file</dd> 
<dt><code>-c</code></dt> 
<dd>User to chown the spool directory to (default not to chown at all)</dd> 
<dt><code>-z</code></dt> 
<dd>Do nothing for now</dd>
</dl>
<p>This is an interactive script which creates the mailing list directory and thus the list itself for being run by mlmmj.</p> <h2>AUTHORS</h2>
<p>This manual page was written by the following persons: Søren Boll Overgaard &lt;<a href="mailto:boll@debian.org">boll@debian.org</a>&gt; (based on html2man output) <br/> Mads Martin Jørgensen &lt;<a href="mailto:mmj@mmj.dk">mmj@mmj.dk</a>&gt;</p> <h2>BUGS</h2>
<p>It's not possible to create a list entirely on the command line.</p>
