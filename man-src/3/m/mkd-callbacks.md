---
title: "mkd-callbacks(3)"
name: "mkd-callbacks"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mkd-callbacks/"
description: "mkd_callbacks – functions that modify link targets"
---

<p><code>mkd_callbacks</code> – functions that modify link targets</p> <h2>LIBRARY</h2>
<p>Markdown (libmarkdown, -lmarkdown)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mkdio.h&gt;
char*
(*mkd_callback_t)(const char*, const int, void*);
void
(*mkd_free_t)(char *, void*);
void
mkd_e_url(MMIOT *document, mkd_callback_t edit);
void
mkd_e_flags(MMIOT *document, mkd_callback_t edit);
void
mkd_e_free(MMIOT *document, mkd_free_t dealloc);
void
mkd_e_data(MMIOT *document, void *data);</code></pre><h2>DESCRIPTION</h2>
<p><code>Discount</code> provides a small set of data access functions to let a library user modify the targets given in a `[]' link, and to add additional flags to the generated link.</p>
<p>The data access functions are passed a character pointer to the url being generated, the size of the url, and a data pointer pointing to a user data area (set by the <code>mkd_e_data</code>() function.) After the callback function is called (either <code>mkd_e_url</code>() or <code>mkd_e_flags</code>()) the data freeing function (if supplied) is called and passed the character pointer and user data pointer.</p> <h2>EXAMPLE</h2>
<p>The <code>mkd_basename</code>() function (in the module basename.c) is implemented by means of mkd callbacks; it modifies urls that start with a `/' so that they begin with a user-supplied url base by allocating a new string and filling it with the base + the url. Discount plugs that url in in place of the original, then calls the basename free function (it only does this when <code>mkd_e_url</code>() or <code>mkd_e_flags</code>() returns nonzero) to deallocate this memory.</p>
<p>Note that only one level of callbacks are supported; if you wish to do multiple callbacks, you need to write your own code to handle them all.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-markdown/">markdown</a>(1), markdown(3), mkd-line(3), <a href="/docs/linux/man/7-markdown/">markdown</a>(7), <a href="/docs/linux/man/7-mkd-extensions/">mkd-extensions</a>(7), <a href="/docs/linux/man/2-mmap/">mmap</a>(2).</p>
<p>basename.c</p>
<p>http://daringfireball.net/projects/markdown/syntax</p> <h2>BUGS</h2>
<p>Error handling is minimal at best.</p>
