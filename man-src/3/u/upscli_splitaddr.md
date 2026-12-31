---
title: "upscli_splitaddr(3)"
name: "upscli_splitaddr"
section: "3"
letter: "u"
url: "/docs/linux/man/3-upscli_splitaddr/"
description: "upscli_splitaddr – Split a listening address into its components"
---

<p>upscli_splitaddr – Split a listening address into its components</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;upsclient.h&gt;
        int upscli_splitaddr(const char *buf, char **hostname,
                int *port)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>upscli_splitaddr()</b> function takes a pointer to the listening address definition <i>buf</i> and returns the pointer to dynamically allocated memory in <i>hostname</i>. It also copies the port number into <i>port</i>.</p> <h2>FORMATTING</h2>
<p>A listening address definition is specified according to this format:</p>
 <pre>&lt;hostname&gt;[:&lt;port&gt;]</pre> <p>Definitions without an explicit port value receive the default value of <i>3493</i>.</p> <h2>MEMORY USAGE</h2>
<p>You must <b><a href="/docs/linux/man/3-free/">free</a></b>(3) the pointer <i>hostname</i> when you are done with it to avoid memory leaks.</p> <h2>RETURN VALUE</h2>
<p>The <b>upscli_splitaddr()</b> function returns <i>0</i> on success, or <i>-1</i> if an error occurs.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-upscli_fd/">upscli_fd</a></b>(3), <b><a href="/docs/linux/man/3-upscli_get/">upscli_get</a></b>(3), <b><a href="/docs/linux/man/3-upscli_readline/">upscli_readline</a></b>(3), <b><a href="/docs/linux/man/3-upscli_sendline/">upscli_sendline</a></b>(3), <b><a href="/docs/linux/man/3-upscli_splitname/">upscli_splitname</a></b>(3), <b><a href="/docs/linux/man/3-upscli_ssl/">upscli_ssl</a></b>(3), <b><a href="/docs/linux/man/3-upscli_strerror/">upscli_strerror</a></b>(3), <b><a href="/docs/linux/man/3-upscli_upserror/">upscli_upserror</a></b>(3)</p>
