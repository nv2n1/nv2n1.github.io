---
title: "mrep(1)"
name: "mrep"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrep/"
description: "mcom, mfwd, mbnc, mrep – compose, reply, forward, bounce, send messages"
---

<p><code>mcom</code>, <code>mfwd</code>, <code>mbnc</code>, <code>mrep</code> – compose, reply, forward, bounce, send messages</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mcom</code></td> <td>[<code>-</code><var>header</var> <var>values ...</var>] [<var>recipients ...</var>]</td> </tr>
</table><table> <tr> <td><code>mcom</code></td> <td><code>-r</code> [draft]</td> </tr>
</table><table> <tr> <td><code>mrep</code></td> <td>[<code>-noquote</code>] [<code>-</code><var>header</var> <var>values ...</var> <code>--</code>] [<var>msg</var>]</td> </tr>
</table><table> <tr> <td><code>mfwd</code></td> <td>[<code>-r</code>] [<code>-</code><var>header</var> <var>values ...</var> <code>--</code>] [<var>msgs ...</var>]</td> </tr>
</table><table> <tr> <td><code>mbnc</code></td> <td>[<code>-</code><var>header</var> <var>values ...</var> <code>--</code>] [<var>msg</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mcom</code> creates a new draft message and opens it in an editor. After editing, a loop is started where the user can send, re-edit or cancel the message. Use ‘<code>mcom</code> <code>-r</code>’ to resume the editing of a draft; by default, the last modified draft will be edited.</p>
<p><code>mrep</code> creates the draft such that the message will be a reply to <var>msg</var> (or the current message). Unless <code>-noquote</code> is passed, it will contain the original mail quoted.</p>
<p><code>mfwd</code> creates the draft with a subject and body appropriate for forwarding the message. By default, messages are forwarded verbatim as MIME ‘<code>message/rfc822</code>’ attachments. Use <code>-r</code> to forward as mshow(1) rendered plain text, using RFC 934 message encapsulation.</p>
<p><code>mbnc</code> creates the draft from the original <var>msg</var> (or the current message) including headers, and adds a Resent-To header, to which the message will be bounced directly. (See mmsg(7) for the message argument syntax.)</p>
<p>All commands can take optional <var>header</var> flags (which consist of two or more characters) to prefill header fields, e.g. you can use ‘<code>mcom</code> <code>-to</code> merrilyn <code>-cc</code> elea becci <code>-subject</code> 'Party invite'’ to create a draft with the To, Cc and Subject fields already set. The flag <code>-body</code> <var>file</var> can be used to prepopulate the draft for <code>mcom</code> and <code>mrep</code> with the contents of <var>file</var>.</p>
<p>Note that these flags apply to <i>all</i> arguments after them (e.g. ‘mcom <code>-attach</code> *.c’ works), so you need to use ‘<code>--</code>’ when you want to use this feature together with <code>mrep</code>, <code>mfwd</code>, or <code>mbnc</code>.</p>
<p>If the flag <code>-send</code> is passed, the message will be sent directly using the data on the command line, and no editor or edit loop will be run.</p> <h2>MENU COMMANDS</h2>
<dl> 
<dt><code>s</code></dt> 
<dd>Send the message. The MIME version will be used when one has been created.</dd> 
<dt><code>c</code></dt> 
<dd>Cancel sending and quit, after displaying the filename of the saved draft.</dd> 
<dt><code>m</code></dt> 
<dd>Run mmime(1) on the draft, and print the result of <code>mshow -t</code>.</dd> 
<dt><code>e</code></dt> 
<dd>Re-edit the draft.</dd> 
<dt><code>d</code></dt> 
<dd>Delete the draft and quit.</dd> 
<dt><code>p</code></dt> 
<dd>Preview the draft, using mshow(1).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>EDITOR</code></dt> 
<dd>Editor used to compose messages.</dd> 
<dt><code>MBLAZE</code></dt> 
<dd>Directory containing mblaze configuration files. (Default: $HOME/.mblaze)</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>snd.*</dt> 
<dd>Draft messages, kept in current directory. This can be configured in mblaze-profile(5).</dd> 
<dt>${MBLAZE:-$HOME/.mblaze}/headers</dt> 
<dd>Default headers for each message.</dd> 
<dt>${MBLAZE:-$HOME/.mblaze}/signature or ~/.signature</dt> 
<dd>Default signature.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>mcom</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>mmime(1), mblaze-profile(5), mmsg(7)</p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>LICENSE</h2>
<p><code>mcom</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
