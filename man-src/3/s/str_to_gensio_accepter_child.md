---
title: "str_to_gensio_accepter_child(3)"
name: "str_to_gensio_accepter_child"
section: "3"
letter: "s"
url: "/docs/linux/man/3-str_to_gensio_accepter_child/"
description: "str_to_gensio_accepter – Create a gensio accepter from a string"
---

<p>str_to_gensio_accepter – Create a gensio accepter from a string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gensio/gensio.h&gt;</code></pre><dl> 
<dt><b>int str_to_gensio_accepter(const char *str,</b></dt> 
<dd><b>struct gensio_os_funcs *o,</b> <br/> <b>gensio_accepter_event cb,</b> <br/> <b>void *user_data,</b> <br/> <b>struct gensio_accepter **acc);</b></dd> 
<dt><b>int str_to_gensio_accepter_child(struct gensio_accepter *child,</b></dt> 
<dd><b>const char *str,</b> <br/> <b>struct gensio_os_funcs *o,</b> <br/> <b>gensio_accepter_event cb,</b> <br/> <b>void *user_data,</b> <br/> <b>struct gensio_accepter **acc);</b></dd> 
<dt><b>int gensio_terminal_acc_alloc(const char *gensiotype,</b></dt> 
<dd><b>const void *gdata,</b> <br/> <b>const char * const args[],</b> <br/> <b>struct gensio_os_funcs *o,</b> <br/> <b>gensio_accepter_event cb, void *user_data,</b> <br/> <b>struct gensio_accepter **accepter);</b></dd> 
<dt><b>int gensio_filter_acc_alloc(const char *gensiotype,</b></dt> 
<dd><b>struct gensio_accepter *child,</b> <br/> <b>const char * const args[],</b> <br/> <b>struct gensio_os_funcs *o,</b> <br/> <b>gensio_accepter_event cb, void *user_data,</b> <br/> <b>struct gensio_accepter **accepter);</b></dd>
</dl><h2>DESCRIPTION</h2>
<p><b>str_to_gensio_accepter</b> allocates a new gensio accepter stack based upon the given string <b>str.</b></p>
<p><b>str_to_gensio_accepter_child</b> allocates a new gensio accepter stack based upon the given string <b>str</b> and stacks it on top of the given child accepter.</p>
<p>To allocate an accepter directly, use one of <b>gensio_terminal_acc_alloc</b> or <b>gensio_filter_acc_alloc.</b> A terminal accepter is one at the bottom of the stack. The <b>gdata</b> parameter depends on the particular gensio. For instance, for tcp it is a pointer to a gensio_addr structure. For stdio it is an argv array. See gensio.5 under &quot;Direct Allocation&quot; for the particular gensio for what gdata is.</p>
<p>A filter accepter is one that has a child. You can use these two functions to allocate an accepter stack directly, not using a string format.</p>
<p>The <b>cb</b> and <b>user_data</b> parameters set a function that will be called when events come in on the gensio accepter. <b>user_data</b> is unused by the gensio stack itself, it is there for the user and may be anything the user wishes.</p>
<p>The new gensio accepter is returned in <b>acc.</b> It will be in the shutdown state.</p> <h2>RETURN VALUES</h2>
<p>Zero is returned on success, or a gensio error on failure.</p> <h2>SEE ALSO</h2>
<p>gensio_acc_set_callback(3), gensio_err(3), gensio(5)</p>
