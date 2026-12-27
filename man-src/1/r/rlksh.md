---
title: "rlksh(1)"
name: "rlksh"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rlksh/"
description: "lksh – Legacy Korn shell built on mksh"
---

<p><code>lksh</code> – Legacy Korn shell built on mksh</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lksh</code></td> <td>[<code>-+abCefhiklmnprUuvXx</code>] [<code>-+o</code> <var>opt</var>] [<code>-c</code> <var>string</var> | <code>-s</code> | <var>file</var> [<var>args ...</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>lksh</code> is a command interpreter intended exclusively for running legacy shell scripts. It is built on <code>mksh</code>; refer to its manual page for details on the scripting language. It is recommended to port scripts to <code>mksh</code> instead of relying on legacy or objectionable POSIX-mandated behaviour, since the MirBSD Korn Shell scripting language is much more consistent.</p>
<p>Do not use <code>lksh</code> as an interactive or login shell; use <code>mksh</code> instead.</p>
<p>Note that it's strongly recommended to invoke <code>lksh</code> with <code>-o</code> <code>posix</code> to fully enjoy better compatibility to the POSIX standard (which is probably why you use <code>lksh</code> over <code>mksh</code> in the first place); <code>-o</code> <code>sh</code> (possibly additionally to the above) may be needed for some legacy scripts.</p> <h2>LEGACY MODE</h2>
<p><code>lksh</code> currently has the following differences from <code>mksh</code>:</p>
<ul> <li>The <code>KSH_VERSION</code> string identifies <code>lksh</code> as “<code>LEGACY KSH</code>” instead of “<code>MIRBSD KSH</code>”. Note that the rest of the version string is identical between the two shell flavours, and the behaviour and differences can change between versions; see the accompanying manual page <a href="/docs/linux/man/1-mksh/">mksh</a>(1) for the versions this document applies to.</li> <li><code>lksh</code> uses POSIX arithmetic, which has quite a few implications: The data type for arithmetic operations is the host ISO C <var>long</var> data type. Signed integer wraparound is Undefined Behaviour; this means that... <pre>$ echo $((2147483647 + 1))</pre> <p>... is permitted to, e.g. delete all files on your system (the figure differs for non-32-bit systems, the rule doesn't). The sign of the result of a modulo operation with at least one negative operand is unspecified. Shift operations on negative numbers are unspecified. Division of the largest negative number by -1 is Undefined Behaviour. The compiler is permitted to delete all data and crash the system if Undefined Behaviour occurs (see above for an example).</p> </li> <li>The rotation arithmetic operators are not available.</li> <li>The shift arithmetic operators take all bits of the second operand into account; if they exceed permitted precision, the result is unspecified.</li> <li>Unless <code>set -o posix</code> is active, <code>lksh</code> always uses traditional mode for constructs like: <pre>$ set -- $(getopt ab:c &quot;$@&quot;)
$ echo $?</pre> <p>POSIX mandates this to show 0, but traditional mode passes through the errorlevel from the <a href="/docs/linux/man/1-getopt/">getopt</a>(1) command.</p> </li> <li>Functions defined with the <code>function</code> reserved word share the shell options (<code>set -o</code>) instead of locally scoping them.</li>
</ul> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mksh/">mksh</a>(1)</p>
<p>http://www.mirbsd.org/mksh.htm</p>
<p>http://www.mirbsd.org/ksh-chan.htm</p> <h2>CAVEATS</h2>
<p>To use <code>lksh</code> as /bin/sh, compilation to enable <code>set -o posix</code> by default if called as <code>sh</code> (adding <code>-DMKSH_BINSHPOSIX to</code> <code>CPPFLAGS</code>) is highly recommended for better standards compliance.</p>
<p>For better compatibility with legacy scripts, such as many Debian maintainer scripts, Upstart and SYSV init scripts, and other unfixed scripts, also adding the <code>-DMKSH_BINSHREDUCED</code> compile-time option to enable <i>both</i> <code>set -o posix -o sh</code> when the shell is run as <code>sh</code>, as well as integrating the optional disrecommended <a href="/docs/linux/man/1-printf/">printf</a>(1) builtin, might be necessary.</p>
<p><code>lksh</code> tries to make a cross between a legacy bourne/posix compatibl-ish shell and a legacy pdksh-alike but “legacy” is not exactly specified.</p>
<p>Talk to the MirBSD development team and users in the <code>#!/bin/mksh</code> IRC channel; mind the infos from http://www.mirbsd.org/mksh-faq.htm#contact for either. Consider migrating your legacy scripts to work with <code>mksh</code> instead of requiring <code>lksh</code>.</p>
