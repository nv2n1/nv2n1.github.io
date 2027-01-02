---
title: "gensio_acc_str_to_gensio(3)"
name: "gensio_acc_str_to_gensio"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gensio_acc_str_to_gensio/"
description: "str_to_gensio, str_to_gensio_child, gensio_acc_str_to_gensio – Create a gensio from a string"
---

<p>str_to_gensio, str_to_gensio_child, gensio_acc_str_to_gensio – Create a gensio from a string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gensio/gensio.h&gt;</code></pre><dl> 
<dt><b>int str_to_gensio(const char *str,</b></dt> 
<dd><b>struct gensio_os_funcs *o,</b> <br/> <b>gensio_event cb, void *user_data,</b> <br/> <b>struct gensio **io);</b></dd> 
<dt><b>int str_to_gensio_child(struct gensio *child, const char *str,</b></dt> 
<dd><b>struct gensio_os_funcs *o,</b> <br/> <b>gensio_event cb, void *user_data,</b> <br/> <b>struct gensio **io);</b></dd> 
<dt><b>int gensio_acc_str_to_gensio(struct gensio_accepter *accepter,</b></dt> 
<dd><b>const char *str, struct gensio_os_funcs *o,</b> <br/> <b>gensio_event cb, void *user_data,</b> <br/> <b>struct gensio **io);</b></dd> 
<dt><b>int gensio_terminal_alloc(const char *gensiotype,</b></dt> 
<dd><b>const void *gdata,</b> <br/> <b>const char * const args[],</b> <br/> <b>struct gensio_os_funcs *o,</b> <br/> <b>gensio_event cb, void *user_data,</b> <br/> <b>struct gensio **new_gensio);</b></dd> 
<dt><b>int gensio_filter_alloc(const char *gensiotype,</b></dt> 
<dd><b>struct gensio *child,</b> <br/> <b>const char * const args[],</b> <br/> <b>struct gensio_os_funcs *o,</b> <br/> <b>gensio_event cb, void *user_data,</b> <br/> <b>struct gensio **new_gensio);</b></dd>
</dl><h2>DESCRIPTION</h2>
<p><b>str_to_gensio</b> allocates a new gensio stack based upon the given string <b>str.</b></p>
<p><b>str_to_gensio_child</b> allocates a partial gensio stack and stacks it on top of the given <b>child.</b> Note that if the child is already open, you should use <b>gesnio_open_nochild()</b> to open just this gensio. This can only be used to allocate filter gensios.</p>
<p><b>gensio_acc_str_to_gensio</b> allocates a gensio based upon the given accepter. The availability and use of this varies from gensio to gensio, but it can be used on UDP to create a gensio that uses the UDP ports that the accepter owns. This will come from the first address/port that the accepter is on for TCP and UDP. It will bind to all the address/ports for SCTP. To use this, you must specify a string that exactly matches the layers of the accepter. So, for instance, if the accepter is &quot;telnet,ssl(CA=x1,key=x2,cert=x3),sctp,3095&quot;, then the string must be in the form &quot;telnet,ssl(CA=x2),sctp,otherserver,3820&quot; The layers are exactly the same, but you can vary the options to the layers.</p>
<p>To directly allocation gensios, you can use <b>gensio_terminal_alloc</b> and <b>gensio_filter_alloc.</b> A terminal gensio is one at the bottom of the stack. The <b>gdata</b> parameter depends on the particular gensio. For instance, for serialdev it is a string specifying the device and serial parameters. For stdio it is an argv array. See gensio.5 under &quot;Direct Allocation&quot; for the particular gensio for what gdata is.</p>
<p>A filter gensio is one that has a child. You can use these two functions to allocate a gensio stack directly, not using a string format.</p>
<p>The <b>cb</b> and <b>user_data</b> parameters set a function that will be called when events come in on the gensio. <b>user_data</b> is unused by the gensio stack itself, it is there for the user and may be anything the user wishes. <b>cb</b> may be NULL before the gensio is opened, but must be set before it is opened. In particular, the <b>cb</b> does not need to be set if other gensios will be stacked on top of it in the future, as the gensios stacked on top will set the <b>cb</b> and <b>user_data</b> values.</p>
<p>The new gensio is returned in <b>io.</b> It will be in the closed state.</p> <h2>RETURN VALUES</h2>
<p>Zero is returned on success, or a gensio error on failure.</p> <h2>SEE ALSO</h2>
<p>gensio_set_callback(3), gensio_err(3), gensio(5)</p>
