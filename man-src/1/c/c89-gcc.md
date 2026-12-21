---

title: "c89-gcc(1)"
name: "c89-gcc"
section: "1"
letter: "c"
url: "/docs/linux/man/1-c89-gcc/"
description: "c89 – ANSI (1989) C compiler"
---

<p>c89 – ANSI (1989) C compiler</p> <h2>SYNOPSIS</h2>
<pre><code>c89 [-pedantic] [-pedantic-errors]
    [-D_ANSI_SOURCE] options ...</code></pre><h2>DESCRIPTION</h2>
<p>Calls the C compiler (cc) with the given <b>options ,</b> using a C language environment compatible with the -ansiC specification.</p>
<p>This includes proper handling of trigraphs, disabling non-ANSI compiler features (such as <b>asm</b>, <b>inline</b>, <b>typeof</b>, and the $ character in identifiers), and definition of the preprocessor symbol __STRICT_ANSI__ .</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cc/">cc</a></b>(1) for a description of all options.</p> <h2>HISTORY</h2>
<p>Appeared in NetBSD 1.4 .</p> <h2>BUGS</h2>
<p>Since <b>c89</b> is a shell wrapper script to <b>cc ,</b> compile errors are prefixed by &quot;cc:&quot;.</p>
