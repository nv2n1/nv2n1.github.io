---
title: "auplugin_fgets(3)"
name: "auplugin_fgets"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auplugin_fgets/"
description: "auplugin_fgets, auplugin_fgets_more, auplugin_fgets_eof, auplugin_fgets_clear, auplugin_setvbuf, auplugin_setvbuf_r – buffered line reader helpers"
---

<p>auplugin_fgets, auplugin_fgets_more, auplugin_fgets_eof, auplugin_fgets_clear, auplugin_setvbuf, auplugin_setvbuf_r – buffered line reader helpers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;auplugin.h&gt;
int auplugin_fgets(char *buf, size_t blen, int fd);
int auplugin_fgets_more(size_t blen);
int auplugin_fgets_eof(void);
void auplugin_fgets_clear(void);
int auplugin_setvbuf(void *buf, size_t buff_size, enum auplugin_mem how);
int auplugin_setvbuf_r(auplugin_fgets_state_t *st, void *buf, size_t buff_size, enum auplugin_mem how);</code></pre><h2>DESCRIPTION</h2>
<p><b>auplugin_fgets</b> reads from <i>fd</i> into <i>buf</i> up to <i>blen</i> bytes or through the next newline. Text is accumulated across calls in an internal buffer so that complete lines can be returned. The string is NUL terminated.</p>
<p><b>auplugin_fgets_more</b> checks whether the buffer holds a newline or at least <i>blen - 1</i> bytes.</p>
<p><b>auplugin_fgets_eof</b> indicates whether end of file was reached on <i>fd</i></p>
<p><b>auplugin_fgets_clear</b> resets the internal buffer and EOF state, discarding any stored text. When the memory type is <b>MEM_MMAP_FILE</b> , the buffer is rewound to the beginning making the entire file available again.</p>
<p><b>auplugin_setvbuf</b> points the internal buffer at <i>buf</i> and sets how it will be released when <b>auplugin_fgets_destroy</b> is called. The <i>how</i> parameter should be one of <b>MEM_SELF_MANAGED,</b> <b>MEM_MALLOC,</b> <b>MEM_MMAP,</b> or <b>MEM_MMAP_FILE.</b> The default is <b>MEM_SELF_MANAGED</b> which means no action is taken on the memory block. When <b>MEM_MMAP_FILE</b> is used, the buffer is treated as a preloaded buffer (the entire file) and no reads will be performed on the descriptor provided to <b>auplugin_fgets_r</b>. The reentrant form <b>auplugin_setvbuf_r</b> operates on an explicit state handle.</p>
<p>These functions maintain static state and are therefore not thread safe.</p> <h2>RETURN VALUE</h2>
<p><b>auplugin_fgets</b> returns -1 on error, 0 when no data is available, or the number of characters copied otherwise.</p>
<p><b>auplugin_fgets_more</b> and <b>auplugin_fgets_eof</b> return 1 for true and 0 for false.</p>
<p><b>auplugin_fgets_clear</b> returns no value.</p>
<p><b>auplugin_setvbuf</b> returns 0 on success and 1 on failure.</p> <h2>BACKGROUND</h2><p> The reason that this family of functions was created is because in auditd plugins, the event stream is stdin, which is descriptor 0. A typical pattern is to call select, poll, or epoll to wait for a record to arrive. As soon as it does, you need to read it. If you use fgets, you will wind up with big problems because you cannot mix low level descriptors with high level constructs like struct FILE. This family of functions allows you to correctly work only using descriptors but with the convenience of fgets.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fgets/">fgets</a></b>(3)</p>
