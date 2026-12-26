---
title: "groff_trace(7)"
name: "groff_trace"
section: "7"
letter: "g"
url: "/docs/linux/man/7-groff_trace/"
description: "groff_trace – macros for debugging GNU roff documents"
---

<p>groff_trace - macros for debugging GNU <i>roff</i> documents</p> <h2>Synopsis</h2>
<table> <tr> <td><code>groff -m trace</code></td> <td>[<i>option </i>...] [<i>file </i>...]</td> </tr>
</table><h2>Description</h2>
<p><i>trace</i> is a macro package for the <i><a href="/docs/linux/man/7-groff/">groff</a></i>(7) document formatting system, designed as an aid for debugging documents written in its language. It issues a message to the standard error stream upon entry to and exit from each macro call. This can ease the process of isolating errors in macro definitions.</p>
<p>Activate the package by specifying the command-line option “<b>-m trace</b>” to the formatter program (often <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1)). You can achieve finer control by including the macro file within the document; invoke the <b>mso</b> request, as in “<b>.mso trace.tmac</b>”. Only macros that are defined after this invocation are traced. If the <b>trace-full</b> register is set to a true value, as with the command-line option “<b>-r trace-full=1</b>”, register and string assignments, along with some other requests, are traced also. If another macro package should be traced as well, specify it after “<b>-m trace</b>” on the command line.</p>
<p>The macro file <i>trace.tmac</i> is unusual because it does not contain any macros to be called by a user. Instead, <i>groff</i>'s macro definition and alteration facilities are wrapped such that they display diagnostic messages.</p> <h3>Limitations</h3>
<p>Because <i>trace.tmac</i> wraps the <b>de</b> request (and its cousins), macro arguments are expanded one level more. This causes problems if an argument uses four or more backslashes to delay interpretation of an escape sequence. For example, the macro call</p> <pre>.foo \\\\n[bar]
</pre><p>normally passes “\\n[bar]” to macro “foo”, but with <b>de</b> redefined, it passes “\n[bar]” instead.</p><p>The solution to this problem is to use <i>groff</i>'s <b>\E</b> escape sequence, an escape character that is not interpreted in copy mode.</p> <pre>.foo \En[bar]
</pre> <h2>Files</h2>
<dl> 
<dt><i>/usr/share/groff/1.24.1/tmac/trace.tmac</i></dt> 
<dd>implements the package.</dd>
</dl> <h2>Examples</h2>
<p>We will illustrate <i>trace.tmac</i> using the shell's “here document” feature to supply <i>groff</i> with a document on the standard input stream. Since we are interested only in diagnostic messages appearing on the standard error stream, we discard the formatted output by redirecting the standard output stream to <i>/dev/null</i>.</p> <h3>Observing nested macro calls</h3>
<p>Macro calls can be nested, even with themselves. Tracing recurses along with them; this feature can help to detangle complex call stacks.</p> 
<pre>$ <b>cat &lt;&lt;EOF | groff -m trace &gt; /dev/null</b>
<b>.de countdown</b>
<b>. nop \\$1</b>
<b>. nr count (\\$1 - 1)</b>
<b>. if \\n[count] .countdown \\n[count]</b>
<b>..</b>
<b>.countdown 3</b>
<b>blastoff</b>
<b>EOF</b>
 *** .de countdown
 *** de trace enter: .countdown &quot;3&quot;
  *** de trace enter: .countdown &quot;2&quot;
   *** de trace enter: .countdown &quot;1&quot;
   *** trace exit: .countdown &quot;1&quot;
  *** trace exit: .countdown &quot;2&quot;
 *** trace exit: .countdown &quot;3&quot;
</pre> <h3>Tracing with the mso request</h3>
<p>Now let us activate tracing within the document, not with a command-line option. We might do so when employing a macro package like <i>ms</i> or <i>mom</i>, to avoid distraction by traces of macros we didn't write.</p> 
<pre>$ <b>cat &lt;&lt;EOF | groff -ms &gt; /dev/null</b>
<b>.LP</b>
<b>This is my introductory paragraph.</b>
<b>.mso trace.tmac</b>
<b>.de Mymac</b>
<b>..</b>
<b>.Mymac</b>
<b>.PP</b>
<b>Let us review the existing literature.</b>
<b>EOF</b>
 *** .de Mymac
 *** de trace enter: .Mymac
 *** trace exit: .Mymac
</pre> <p>As tracing was not yet active when the macros “LP” and “PP” were defined (by <i>s.tmac</i>), their calls were not traced; contrast with the macro “Mymac”.</p> <h2>Authors</h2>
<p><i>trace.tmac</i> was written by James Clark. This document was written by <a href="mailto:groff-bernd.warken-72@web.de">Bernd Warken</a> and <a href="mailto:g.branden.robinson@gmail.com">G. Branden Robinson</a>.</p> <h2>See also</h2>
<p><i>Groff: The GNU Implementation of troff</i>, by Trent A. Fisher and Werner Lemberg, is the primary <i>groff</i> manual. You can browse it interactively with “info groff”.</p>
<dl> 
<dt><i><a href="/docs/linux/man/1-groff/">groff</a></i>(1)</dt> 
<dd>gives an overview of the <i>groff</i> document formatting system.</dd> 
<dt><i><a href="/docs/linux/man/1-troff/">troff</a></i>(1)</dt> 
<dd>supplies details of the <b>-m</b> command-line option.</dd> 
<dt><i><a href="/docs/linux/man/5-groff_tmac/">groff_tmac</a></i>(5)</dt> 
<dd>offers a survey of <i>groff</i> macro packages.</dd> 
<dt><i><a href="/docs/linux/man/7-groff/">groff</a></i>(7)</dt> 
<dd>is a reference manual for the <i>groff</i> language.</dd>
</dl>
