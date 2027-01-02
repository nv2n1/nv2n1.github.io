---
title: "mnl_cb_run2(3)"
name: "mnl_cb_run2"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mnl_cb_run2/"
description: "callback – Callback helpers"
---

<p>callback – Callback helpers</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int mnl_cb_run2 (const void *buf, size_t numbytes, unsigned int seq, unsigned int portid, mnl_cb_t cb_data, void *data, const mnl_cb_t *cb_ctl_array, unsigned int cb_ctl_array_len)
int mnl_cb_run (const void *buf, size_t numbytes, unsigned int seq, unsigned int portid, mnl_cb_t cb_data, void *data)</code></pre> <h2>Function Documentation</h2> <h3>int mnl_cb_run (const void * buf, size_t numbytes, unsigned int seq, unsigned int portid, mnl_cb_t cb_data, void * data)</h3>
<p>mnl_cb_run - callback runqueue for netlink messages (simplified version)</p>
<p><b>Parameters</b></p>
<p><i>buf</i> buffer that contains the netlink messages
<br/>
<i>numbytes</i> number of bytes stored in the buffer
<br/>
<i>seq</i> sequence number that we expect to receive
<br/>
<i>portid</i> Netlink PortID that we expect to receive
<br/>
<i>cb_data</i> callback handler for data messages
<br/>
<i>data</i> pointer to data that will be passed to the data callback handler</p>
<p>This function is like <b>mnl_cb_run2()</b> but it does not allow you to set the control callback handlers.</p>

<p>Your callback may return three possible values:</p>
<ul> <li>MNL_CB_ERROR (&lt;=-1): an error has occurred. Stop callback runqueue.</li> <li>MNL_CB_STOP (=0): stop callback runqueue.</li> <li>MNL_CB_OK (&gt;=1): no problems has occurred.</li>
</ul>
<p>This function propagates the callback return value.</p>
<p>Definition at line <b>159</b> of file <b>callback.c</b>.</p> <h3>int mnl_cb_run2 (const void * buf, size_t numbytes, unsigned int seq, unsigned int portid, mnl_cb_t cb_data, void * data, const mnl_cb_t * cb_ctl_array, unsigned int cb_ctl_array_len)</h3>
<p>mnl_cb_run2 - callback runqueue for netlink messages</p>
<p><b>Parameters</b></p>
<p><i>buf</i> buffer that contains the netlink messages
<br/>
<i>numbytes</i> number of bytes stored in the buffer
<br/>
<i>seq</i> sequence number that we expect to receive
<br/>
<i>portid</i> Netlink PortID that we expect to receive
<br/>
<i>cb_data</i> callback handler for data messages
<br/>
<i>data</i> pointer to data that will be passed to the data callback handler
<br/>
<i>cb_ctl_array</i> array of custom callback handlers from control messages
<br/>
<i>cb_ctl_array_len</i> array length of custom control callback handlers</p>
<p>You can set the cb_ctl_array to NULL if you want to use the default control callback handlers, in that case, the parameter cb_ctl_array_len is not checked.</p>

<p>Your callback may return three possible values:</p>
<ul> <li>MNL_CB_ERROR (&lt;=-1): an error has occurred. Stop callback runqueue.</li> <li>MNL_CB_STOP (=0): stop callback runqueue.</li> <li>MNL_CB_OK (&gt;=1): no problem has occurred.</li>
</ul>
<p>This function propagates the callback return value. On error, it returns -1 and errno is explicitly set. If the portID is not the expected, errno is set to ESRCH. If the sequence number is not the expected, errno is set to EPROTO. If the dump was interrupted, errno is set to EINTR and you should request a new fresh dump again.</p>
<p>Definition at line <b>130</b> of file <b>callback.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libmnl from the source code.</p>
