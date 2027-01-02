---
title: "gnunet-conversation(1)"
name: "gnunet-conversation"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-conversation/"
description: "gnunet-conversation – have a conversation with your peers"
---

<p><code>gnunet-conversation</code> – have a conversation with your peers</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-conversation</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-e</code> <var>NAME</var> | <code>--ego=</code><var>NAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-p</code> <var>LINE</var> | <code>--phone=</code><var>LINE</var>] [<code>-v</code> | <code>--version</code>] ⟨<var>URI</var>⟩</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-conversation</code> can be used to have a conversation with other GNUnet users. You can make calls and receive incoming calls. You need to setup an ego using gnunet-identity first. For others to be able to call you, you must add a PHONE record to your zone in the GNU Name System (using gnunet-namestore). gnunet-conversation has an interactive help system via the /help command.</p>
<dl> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file FILENAME.</dd> 
<dt><code>-e</code> <var>NAME</var> | <code>--ego=</code><var>NAME</var></dt> 
<dd>Specifies the NAME of the ego to use (for caller ID).</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use LOGLEVEL for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
<dt><code>-p</code> <var>LINE</var> | <code>--phone=</code><var>LINE</var></dt> 
<dd>Optional argument that can be used to specify the phone LINE to be used with the conversation service. The default LINE is zero, which should be fine for most users.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print GNUnet version number.</dd>
</dl> <h2>SEE ALSO</h2>
<p>gnunet-gns(1), gnunet-identity(1), gnunet-namestore(1)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
