---
title: "setproctitle(3)"
name: "setproctitle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setproctitle/"
description: "setproctitle – set process title"
---

<p><code>setproctitle</code> – set process title</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;unistd.h&gt; (See libbsd(7)
    for include usage.)
  
  void
  
  setproctitle_init(int
    argc, char *argv[],
    char *envp[]);
void
  
  setproctitle(const
    char *fmt,
  ...);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>setproctitle</code>() library routine sets the process title that appears on the <a href="/docs/linux/man/1-ps/">ps</a>(1) command.</p>
<p>The <code>setproctitle_init</code>() library routine only needs to be called (before any call to <code>setproctitle</code>() and with <code>main</code>() arguments), if the automatic constructor support has not been linked in through the libbsd-ctor pkgconf file.</p>
<p>The title is set from the executable's name, followed by the result of a <a href="/docs/linux/man/3-printf/">printf</a>(3) style expansion of the arguments as specified by the <var>fmt</var> argument. If the <var>fmt</var> argument begins with a “-” character, the executable's name is skipped.</p>
<p>If <var>fmt</var> is NULL, the process title is restored.</p> <h2>EXAMPLES</h2>
<p>To set the title on a daemon to indicate its activity:</p> <pre>setproctitle(&quot;talking to %s&quot;, inet_ntoa(addr));</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ps/">ps</a>(1), <a href="/docs/linux/man/1-w/">w</a>(1), kvm(3), kvm_getargv(3), <a href="/docs/linux/man/3-printf/">printf</a>(3)</p> <h2>STANDARDS</h2>
<p>The <code>setproctitle</code>() function is implicitly non-standard. Other methods of causing the <a href="/docs/linux/man/1-ps/">ps</a>(1) command line to change, including copying over the argv[0] string are also implicitly non-portable. It is preferable to use an operating system supplied <code>setproctitle</code>() if present.</p>
<p>Unfortunately, it is possible that there are other calling conventions to other versions of <code>setproctitle</code>(), although none have been found by the author as yet. This is believed to be the predominant convention.</p>
<p>It is thought that the implementation is compatible with other systems, including NetBSD and BSD/OS.</p> <h2>HISTORY</h2>
<p>The <code>setproctitle</code>() function first appeared in NetBSD 1.0 and FreeBSD 2.2. Other operating systems have similar functions.</p>
<p>The <code>setproctitle_init</code>() function is a libbsd extension not present on the BSDs; avoid using it in portable code.</p> <h2>AUTHORS</h2>
<p>Peter Wemm ⟨peter@FreeBSD.org⟩ stole the idea from the <b>Sendmail 8.7.3</b> source code by Eric Allman ⟨eric@sendmail.org⟩.</p> <h2>BUGS</h2>
<p>Never pass a string with user-supplied data as a format without using ‘<code>%s</code>’. An attacker can put format specifiers in the string to mangle your stack, leading to a possible security hole. This holds true even if the string was built using a function like <code>snprintf</code>(), as the resulting string may still contain user-supplied conversion specifiers for later interpolation by <code>setproctitle</code>().</p>
<p>Always use the proper secure idiom:</p>

<p><code>setproctitle(&quot;%s&quot;, string);</code></p>
