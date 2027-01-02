---
title: "genders_strerror(3)"
name: "genders_strerror"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genders_strerror/"
description: "genders_errnum, genders_strerror, genders_errormsg, genders_perror – genders error routines"
---

<p>genders_errnum, genders_strerror, genders_errormsg, genders_perror – genders error routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;genders.h&gt;
int genders_errnum(genders_t handle);
char *genders_strerror(int errnum);
char *genders_errormsg(genders_t handle);
void genders_perror(genders_t handle, const char *msg);</code></pre><h2>DESCRIPTION</h2>
<p><b>genders_errnum()</b> returns the error code stored in <i>handle</i>.</p>
<p><b>genders_strerror()</b> returns a pointer to a string describing the error code <i>errnum</i>.</p>
<p>Generally, an error code is retrieved by <b>genders_errnum()</b> and then passed to <b>genders_strerror()</b>.</p>
<p><b>genders_errormsg()</b> returns a pointer to a string describing the error stored in <i>handle</i>. It is logically equivalent to:</p>
<p>char *genders_strerror(genders_errnum(genders_t handle));</p>
<p><b>genders_perror()</b> is similar to <b><a href="/docs/linux/man/3-perror/">perror</a></b>(3). It produces a message on standard error output, describing the error stored in <i>handle</i>. If <i>msg</i> is not NULL, the string pointed to by <i>msg</i>, a colon, and a blank are printed before the error message.</p> <h2>FILES</h2>
<p>/usr/include/genders.h</p>
