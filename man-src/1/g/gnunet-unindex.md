---
title: "gnunet-unindex(1)"
name: "gnunet-unindex"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-unindex/"
description: "gnunet-unindex – a command line interface for deleting indexed files from GNUnet"
---

<p><code>gnunet-unindex</code> – a command line interface for deleting indexed files from GNUnet</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-unindex</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-v</code> | <code>--version</code>] [<code>-V</code> | <code>--verbose</code>] FILENAME</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-unindex</code> is used for deleting indexed files from GNUnet.</p>
<dl> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use config file FILENAME as config (default: ~/.config/gnunet.conf).</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print the help page.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Change the loglevel. Possible values for LOGLEVEL are NOTHING, ERROR, WARNING, INFO and DEBUG.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print the version number.</dd> 
<dt><code>-V</code> | <code>--verbose</code></dt> 
<dd>Be verbose.</dd>
</dl> <h2>NOTES</h2>
<p>You can only unindex files that you indexed and that you still have available locally in full. You should use gnunet-unindex on files that you indexed (not inserted) and that you are going to delete or move locally.</p> <h2>FILES</h2>
<p>~/.config/gnunet.conf GNUnet configuration file</p> <h2>SEE ALSO</h2>
<p>gnunet-download(1), gnunet-fs-gtk(1), gnunet-publish(1), gnunet-search(1), gnunet.conf(5)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
