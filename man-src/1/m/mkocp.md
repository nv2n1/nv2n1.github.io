---

title: "mkocp(1)"
name: "mkocp"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkocp/"
description: "mkocp – frontend to otp2ocp(1)"
---

<p>mkocp – frontend to <b><a href="/docs/linux/man/1-otp2ocp/">otp2ocp</a></b>(1)</p> <h2>SYNOPSIS</h2>
<pre><code>mkocp OTPFILE</code></pre><h2>DESCRIPTION</h2>
<p><b>mkocp</b> is used to create or recreate Omega Compiled Process files (binary) from Omega Translation Process (text) files.</p>
<p>Omega Translation Processes are used to translate one character set to another and to choose between characters with one or more context-sensitive variants. OTPs could also be used to change the case or hyphenation of text.</p>
<p>OTPs are defined in text files, and compiled into binary code (OCPs) using <b>mkocp</b> (this script) or directly with <b><a href="/docs/linux/man/1-otp2ocp/">otp2ocp</a></b>(1).</p> <h2>FILES</h2>
<dl> 
<dt><i>OTPFILE</i></dt> 
<dd>An Omega Typesetting Process filter file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-omega/">omega</a></b>(1), <b><a href="/docs/linux/man/1-otp2ocp/">otp2ocp</a></b>(1).</p>
<p>&lt;https://ctan.org/pkg/omega&gt;</p> <h2>BUGS</h2>
<p>Email bug reports to &lt;https://lists.tug.org/tex-k&gt; (public mailing list).</p> <h2>AUTHOR</h2>
<p><b>mkocp</b> is part of Omega. The primary authors of Omega are John Plaice and Yannis Haralambous.</p>
<p>This manual page was written by C.M. Connelly for the Debian GNU/Linux system. It is now maintained as part of TeX Live.</p>
