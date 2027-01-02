---
title: "gensio_accepter_event(3)"
name: "gensio_accepter_event"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gensio_accepter_event/"
description: "gensio_accepter_event – Event handler for events from a gensio"
---

<p>gensio_accepter_event – Event handler for events from a gensio</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gensio/gensio.h&gt;</code></pre><dl> 
<dt><b>typedef int (*gensio_accepter_event)(struct gensio_accepter *acc,</b></dt> 
<dd><b>void *user_data,</b> <br/> <b>int event, void *data);</b></dd>
</dl><h2>DESCRIPTION</h2>
<p>When an event happens on a gensio accepter that is reported to the user, the gensio library calls the <i>gensio_accepter_event</i> type handler that was registered with the gensio accepter.</p>
<p>The use of the various parameters depends on the particular event. The parameters that don't vary are:</p>
<dl> 
<dt><b>acc</b></dt> 
<dd>- The gensio_accepter the event is being reported for.</dd> 
<dt><b>user_data</b></dt> 
<dd>- The user_data supplied when the event handler was registered.</dd> 
<dt><b>event</b></dt> 
<dd>- The particular event being reported.</dd> 
<dt><b>data</b></dt> 
<dd>- Data specific to the event (may not be used).</dd>
</dl>
<p>Events follow.</p> <h3>GENSIO_ACC_EVENT_NEW_CONNECTION</h3>
<p>Got a new connection on the accepter. <i>data</i> points to the new gensio.</p> <h3>GENSIO_ACC_EVENT_LOG</h3>
<dl> 
 
<dd>struct gensio_loginfo { <br/> enum gensio_log_levels level; <br/> char *str; <br/> va_list args; <br/> };</dd>
</dl>
<p>The gensio accepter had an issue that wouldn't otherwise be reported as an error return. <i>data</i> points to a <i>struct gensio_loginfo.</i></p> <h3>GENSIO_ACC_EVENT_PRECERT_VERIFY</h3>
<p>Called right before certificate verification on a new incoming connection. See <i>GENSIO_EVENT_PRECERT_VERIFY</i> in gensio_event(3) for details. <i>data</i> points to the new gensio object. Note that this gensio has <b>not</b> yet been reported in a new connection.</p> <h3>GENSIO_ACC_EVENT_AUTH_BEGIN</h3>
<p>Called at the start of an authorization process for a new connection. See <i>GENSIO_EVENT_AUTH_BEGIN</i> in gensio_event(3) for details. <i>data</i> points to the new gensio object. Note that this gensio has <b>not</b> yet been reported in a new connection.</p> <h3>GENSIO_ACC_EVENT_PASSWORD_VERIFY</h3>
<dl> 
 
<dd>struct gensio_acc_password_verify_data { <br/> struct gensio *io; <br/> char *password; <br/> gensiods password_len; <br/> };</dd>
</dl>
<p>A server gensio has received a password that requires verification. The gensio handlers do not actually verify the passwords, they transfer them and provide them for the user to verify. <i>data</i> points to a <i>struct gensio_acc_password_verify_data</i> that holds the new gensio and the password information. See <i>GENSIO_EVENT_PASSWORD_VERIFY</i> in gensio_event(3) for details.</p>
 <h3>GENSIO_ACC_EVENT_REQUEST_PASSWORD</h3>
<p>A remote server gensio has requested that a password be sent for verification <i>data</i> points to a <i>struct gensio_acc_password_verify_data</i> that holds the new gensio and the password information. See <i>GENSIO_EVENT_REQUEST_PASSWORD</i> in gensio_event(3) for details.</p> <h3>GENSIO_ACC_EVENT_POSTCERT_VERIFY</h3>
<dl> 
 
<dd>struct gensio_acc_postcert_verify_data { <br/> struct gensio *io; <br/> int err; <br/> const char *errstr; <br/> };</dd>
</dl>
<p>A server gensio has finished certificate verification (and has not done any password verification). <i>data</i> points to a <i>struct gensio_acc_postcert_verify_data</i> that holds the new gensio and error information. See <i>GENSIO_EVENT_POSTCERT_VERIFY</i> in gensio_event(3) for details.</p> <h2>OTHER EVENTS</h2>
<p>Other gensio accepters that are not part of the gensio library proper may have their own events, too.</p> <h2>RETURN VALUES</h2>
<p>See the individual events for the values you should return. If an event is not handled by the event handler, the handler must return GE_NOTSUP, except in the case of <b>GENSIO_ACC_EVENT_NEW_CONNECTION</b> which must be handled.</p> <h2>SEE ALSO</h2>
<p>gensio_err(3), gensio(5), gensio_event(3), gensio_acc_set_callback(3), str_to_gensio_accepter(3)</p>
