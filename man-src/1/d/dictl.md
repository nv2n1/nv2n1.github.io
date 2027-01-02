---
title: "dictl(1)"
name: "dictl"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dictl/"
description: "dictl – wrapper script for dict that permits using utf-8 encoded dictionaries on a terminal that is not utf-8 aware."
---

<p>dictl – wrapper script for <i>dict</i> that permits using <b>utf-8</b> encoded dictionaries on a terminal that is not <b>utf-8</b> aware.</p> <h2>SYNOPSIS</h2>
<pre><code>dictl [OPTIONS] [word]</code></pre><h2>Description</h2>
<p><b>dictl</b> calls <i>dict</i> with the arguments given on the command line. <b>dictl</b> takes the value of the environment variable <b>DICTL_CHARSET</b> as the user's preferred character set. If this variable is empty, dictl attempts to determine the character set to be used from the output of the locale command.</p>
<p>Arguments passed to dictl including <i>word</i> are converted from the user's preferred character set to server's character set specified by <b>DICTL_SERVER_CHARSET</b> variable (utf-8 if it is unset), and passed to <i>dict</i>. The server's output from <i>dict</i> is converted to the user's preferred character set.</p>
<p><b>NOTE:</b> Because <b>iconv</b> omits characters from output that are invalid, <br/> <b>recode -f</b> is used for character set conversions by default. If you prefer <b>iconv,</b> set <b>DICTL_USE_ICONV</b> variable to non-empty string. If you want to use <b>konwert,</b> set <b>DICTL_USE_KONWERT</b> to non-empty string.</p>
<p>Because <i>recode, iconv</i> and <i>konwert</i> do not support conversion to or from the &quot;C&quot; or &quot;POSIX&quot; locales, it is recommended that all users whose locale is &quot;C&quot; or &quot;POSIX&quot;, set <b>DICTL_CHARSET</b> to &quot;latin1&quot; (ISO_8859-1).</p> <h2>OPTIONS</h2>
<p>dictl accepts all dict options as described in dict(1).</p> <h2>AUTHOR</h2>
<p><b>dictl</b> was written by Aleksey Cheusov &lt;vle@gmx.net&gt; <br/> This manual page was written by Robert D. Hilliard &lt;hilliard@debian.org&gt; and Aleksey Cheusov &lt;vle@gmx.net&gt;</p> <h2>SEE ALSO</h2>
<p><b>dict</b>(1), <b><a href="/docs/linux/man/1-recode/">recode</a></b>(1), <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1), <b>konwert</b>(1)</p>
