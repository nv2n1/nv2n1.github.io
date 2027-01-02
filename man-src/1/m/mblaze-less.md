---
title: "mblaze-less(1)"
name: "mblaze-less"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mblaze-less/"
description: "mless – conveniently read messages in less(1)"
---

<p><code>mless</code> – conveniently read messages in <a href="/docs/linux/man/1-less/">less</a>(1)</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mless</code></td> <td>[<var>msg</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mless</code> runs <a href="/docs/linux/man/1-less/">less</a>(1) on the output of mshow(1) for the current sequence. Display starts with the current message, or <var>msg</var> if passed. (See mmsg(7) for the message argument syntax.)</p>
<p>When no messages are passed and the standard input is from a pipe, ‘<code>mseq -S</code>’ is called to set the current sequence; <code>mless</code> is then run on the resulting sequence. The first &quot;file&quot; of the less instance will be the output of mscan(1). This makes <code>mless</code> convenient for use at the end of a pipeline.</p>
<p><code>mless</code> will start <a href="/docs/linux/man/1-less/">less</a>(1) and display the current message, if possible. Use ‘<code>:n</code>’ and ‘<code>:p</code>’ to read the next (resp. previous) message.</p> <h2>EXIT STATUS</h2>
<p>The <code>mless</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-less/">less</a>(1), mscan(1), mseq(1), mshow(1), mmsg(7)</p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>LICENSE</h2>
<p><code>mless</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
