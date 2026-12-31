---

title: "ares_destroy_options(3)"
name: "ares_destroy_options"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_destroy_options/"
description: "ares_destroy_options – Destroy options initialized with ares_save_options"
---

<p>ares_destroy_options – Destroy options initialized with ares_save_options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
void ares_destroy_options(struct ares_options *options)</code></pre><h2>DESCRIPTION</h2>
<p>The <b><a href="/docs/linux/man/3-ares_destroy_options/">ares_destroy_options</a>(3)</b> function destroys the options struct identified by Ioptions<b>, freeing all memory allocated by</b> <b></b><b><a href="/docs/linux/man/3-ares_save_options/">ares_save_options</a>(3)</b><b>.</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_save_options/">ares_save_options</a></b>(3), <b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a></b>(3)</p>
