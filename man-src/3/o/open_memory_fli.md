---
title: "open_memory_fli(3)"
name: "open_memory_fli"
section: "3"
letter: "o"
url: "/docs/linux/man/3-open_memory_fli/"
description: "open_fli, open_memory_fli – Makes a FLI file open and ready for playing. Allegro game programming library."
---

<p>open_fli, open_memory_fli – Makes a FLI file open and ready for playing. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int open_fli(const char *filename);
int open_memory_fli(const void *fli_data);</code></pre><h2>DESCRIPTION</h2>
<p>Open FLI files ready for playing, reading the data from disk or memory respectively. Information about the current FLI is held in the global variables fli_bitmap and fli_palette, which you can use if this function succeeds. However, you can only have one animation open at a time. Example:</p>

<pre>   if (open_fli(&quot;intro.fli&quot;) == FLI_ERROR)
      abort_on_error(&quot;Error playing intro&quot;);</pre> <h2>RETURN VALUE</h2>
<p>Returns FLI_OK on success, FLI_ERROR if something went wrong, like trying to open another FLI file without closing the previous one.</p>
 <h2>SEE ALSO</h2>
<p><b>close_fli</b>(3alleg4), <b>next_fli_frame</b>(3alleg4), <b>fli_bitmap</b>(3alleg4), <b>fli_palette</b>(3alleg4)</p>
