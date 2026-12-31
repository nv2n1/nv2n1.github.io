---

title: "cpu_vendor(3)"
name: "cpu_vendor"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpu_vendor/"
description: "cpu_vendor – Contains the CPU vendor name. Allegro game programming library."
---

<p>cpu_vendor – Contains the CPU vendor name. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern char cpu_vendor[];</code></pre><h2>DESCRIPTION</h2>
<p>On Intel PCs, contains the CPU vendor name if known. On Mac OSX systems this contains the PPC subtype name. On other platforms, this may be an empty string. You can read this variable after you have called check_cpu() (which is automatically called by allegro_init()).</p>
 <h2>SEE ALSO</h2>
<p><b>check_cpu</b>(3alleg4), <b>cpu_family</b>(3alleg4), <b>cpu_model</b>(3alleg4), <b>cpu_capabilities</b>(3alleg4), <b>allegro_init</b>(3alleg4)</p>
