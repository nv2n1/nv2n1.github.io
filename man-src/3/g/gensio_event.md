---
title: "gensio_event(3)"
name: "gensio_event"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gensio_event/"
description: "gensio_event – Event handler for events from a gensio"
---

<p>gensio_event – Event handler for events from a gensio</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gensio/gensio.h&gt;</code></pre><dl> 
<dt><b>typedef int (*gensio_event)(struct gensio *io, void *user_data,</b></dt> 
<dd><b>int event, int err,</b> <br/> <b>unsigned char *buf, gensiods *buflen,</b> <br/> <b>const char *const *auxdata);</b></dd>
</dl><h2>DESCRIPTION</h2>
<p>When an event happens on a gensio that is reported to the user, the gensio library calls the <i>gensio_event</i> type handler that was registered with the gensio.</p>
<p>The use of the various parameters depends on the particular event. The parameters that don't vary are:</p>
<dl> 
<dt><b>io</b></dt> 
<dd>- The gensio the event is being reported for.</dd> 
<dt><b>user_data</b></dt> 
<dd>- The user_data supplied when the event handler was registered.</dd> 
<dt><b>event</b></dt> 
<dd>- The particular event being reported.</dd>
</dl>
<p>Events follow.</p> <h3>GENSIO_EVENT_READ</h3>
<p>Called when data is read from the I/O device.</p>
<p>If <b>err</b> is zero, buf points to a data buffer and buflen is the number of bytes available.</p>
<p>If <b>err</b> is set, buf and buflen are undefined and you should not use them or modify them. <b>err</b> is a standard gensio errno.</p>
<p>If err is non-zero, you must set the number of bytes consumed in <b>buflen.</b> Note that you must disable read if you don't consume all the bytes or in other situations where you don't want the read handler called. <b>auxdata,</b> if not NULL, may contain information about the message, like if it is out of band (oob) data. See information on the specific gensio for details.</p>
<p>Note that only one read callback is allowed to run at a time on a gensio.</p>
<p>If an error is reported in <b>err,</b> then the gensio will be closed. This is used to report that the other end closed the connection (GE_REMCLOSE), or that other internal errors occurred.</p>
<p>You should always return zero, it used to not matter, but it does now.</p> <h3>GENSIO_EVENT_WRITE_READY</h3>
<p>Called when data can be written to the I/O device.</p>
<p>Note that only one write callback is allowed to run at a time on a gensio.</p>
<p>Unlike Unix-like systems, a write handler will be called (if enabled) if the lower layer has an exception. This is necessary because we don't have a separate exception handler coming from the lower layer. But this lets the write operation return a failure if something has gone wrong.</p>
<p>You should always return zero, it used to not matter, but it does now.</p> <h3>GENSIO_EVENT_NEW_CHANNEL</h3>
<p>A new channel has been created by the remote end of the connection. The new channel gensio is in buf and must be cast. Information about the channel will be passed in <b>auxdata,</b> see documentation on the particular gensio for details. If this returns an error (non-zero) the channel is shut down, though in the future specific error returns may have different behavior. You must return GE_NOTSUP (like you should for all unhandled events) if you don't support this event. All other error returns besides zero and GE_NOTSUP are reserved.</p>
 <h3>GENSIO_EVENT_SEND_BREAK</h3>
<p>Got a request from the other end to send a break. Telnet client or server.</p>
<p>Blocked if gensio read is disabled.</p> <h3>GENSIO_EVENT_AUTH_BEGIN</h3>
<p>Authorization has begun, the username and service is available but nothing else.</p>
<p>There are a few special return values from this event:</p>
<dl> 
<dt><b>GE_AUTHREJECT</b></dt> 
<dd>- Fail the connection, but continue to go through the motions. This should be called if the user was invalid or data wasn't properly provided.</dd> 
<dt><b>0</b></dt> 
<dd>- authorization has succeeded. No more authentication is required, but the protocol may still go through the motions of the protocol.</dd> 
<dt><b>GE_NOTSUP</b></dt> 
<dd>- Just continue with authentication.</dd>
</dl>
<p>Any other error will terminate the connection, these should generally be things like out of memory and such, <b>NOT</b> authentication failures of any kind.</p>
<p>certauth only</p> <h3>GENSIO_EVENT_PRECERT_VERIFY</h3>
<p>The connection has received a certificate but has not verified it yet. This lets the user modify the certificate authority based on certificate information.</p>
<p>Return values are the same as <b>GENSIO_EVENT_AUTH_BEGIN.</b></p>
<p>ssl and certauth</p> <h3>GENSIO_EVENT_POSTCERT_VERIFY</h3>
<p>The connection has received a certificate and has verified it. The verification may have failed. This lets the user handle their own verification override. err will be one of the following:</p>
<dl> 
<dt>0</dt> 
<dd>on verification success.</dd> 
<dt><b>GE_CERTNOTFOUND</b></dt> 
<dd>if no certificate was found</dd> 
<dt><b>GE_CERTREVOKED</b></dt> 
<dd>if the if the certificate was revoked</dd> 
<dt><b>GE_CERTEXPIRED</b></dt> 
<dd>if the certificate has expired</dd> 
<dt><b>GE_CERTINVALID</b></dt> 
<dd>for other errors.</dd>
</dl>
<p>Any other error will terminate the connection, these should generally be things like out of memory and such, <b>NOT</b> authentication failures of any kind.</p>
<p><b>auxdata[0]</b> will be an error string (or NULL if none available). Make sure to check if <b>auxdata</b> is NULL before indexing <b>auxdata[0].</b></p>
<p>Return values are:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>- Authentication successed (even if an error was reported).</dd> 
<dt><b>GE_NOTSUP</b></dt> 
<dd>- Continue with the authentication process. Password authentication may occur, for instance, if an error was reported.</dd> 
<dt><b>GE_AUTHREJECT</b></dt> 
<dd>- Fail the authentication. No more authentication will occur.</dd>
</dl>
<p>ssl and certauth</p> <h3>GENSIO_EVENT_PASSWORD_VERIFY</h3>
<p>A password has been received from the remote end, it is passed in <b>buf.</b> The callee should validate it. If doing 2-factor auth, you should also fetch the 2-factor data with the <i>GENSIO_CONTROL_2FA</i> control and handle that here, too. If this function is called, <i>GENSIO_EVENT_2FA_VERIFY</i> is not called. The length is passed in *buflen. Note that the buf is nil terminated one past the length. Return values are:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>- The password verification succeeds.</dd> 
<dt><b>GE_NOTSUP</b></dt> 
<dd>- Fail the validation, but the connection shutdown will depend on the setting of allow-authfail.</dd> 
<dt><b>GE_AUTHREJECT</b></dt> 
<dd>- Reject the authorization for some other reason besides failing validation.</dd>
</dl>
<p>Any other error will terminate the connection, these should generally be things like out of memory and such, <b>NOT</b> authentication failures of any kind.</p>
<p>certauth only</p> <h3>GENSIO_EVENT_REQUEST_PASSWORD</h3>
<p>On the client side of an authorization, the remote end has requested that a password be sent. <b>buf</b> points to a buffer of <b>*buflen</b> bytes to place the password in, the user should put the password there and update <b>*buflen</b> to the actual length.</p>
<p>Return 0 for success, or any other gensio error to fail the password fetch.</p> <h3>GENSIO_EVENT_REQUEST_2FA</h3>
<p>On the client side of an authorization, the remote end has requested two-factor authentication data, but it has not been supplied already. <b>buf</b> points to a pointer to a buffer (unsigned char **) that you should return. It should be allocated with the zalloc function of the os_functions in use. <b>*buflen</b> is where to put the size of the buffer. This buffer will be zeroed and freed when done.</p>
<p>Return 0 for success, or any other gensio error to fail the 2FA fetch.</p> <h3>GENSIO_EVENT_2FA_VERIFY</h3>
<p>A 2-factor auth has been received from the remote end and passed as part of the password transfer. This is only called if the login was validated with a certificate, this is called to handle 2-factor auth with a certificate. The 2fa data is passed in <b>buf.</b> The callee should validate it. The length is passed in *buflen. Note that the buf is nil terminated one past the length. Return values are:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>- The verification succeeds.</dd> 
<dt><b>GE_NOTSUP</b></dt> 
<dd>- Fail the validation, but the connection shutdown will depend on the setting of allow-authfail.</dd> 
<dt><b>GE_AUTHREJECT</b></dt> 
<dd>- Reject the authorization for some other reason besides failing validation.</dd>
</dl>
<p>Any other error will terminate the connection, these should generally be things like out of memory and such, <b>NOT</b> authentication failures of any kind.</p>
<p>certauth only</p> <h3>GENSIO_EVENT_PARMLOG</h3>
<p>When parsing a gensio string, this will be called if the gensio detects an error in the initial parsing or initial configuration. This is called only during the allocation ( <b>str_to_gensio()</b> or equivalent). Logging this information will make it easier for users to find out what's wrong with their gensio strings.</p>
<p>The <b>buf</b> parameter contains a pointer to the following structure:</p>
<p>struct gensio_parmlog_data { <br/> const char *log; <br/> va_list args; <br/> };</p>
<p>which can be printed with normal vprintf() and the like.</p> <h3>GENSIO_EVENT_WIN_SIZE</h3>
<p>The other end of the connection is reporting a window size change. Currently only on telnet with RFC1073 enabled.</p> <h3>GENSIO_EVENT_LOG</h3>
<p>Used to report general logs in gensios while processing. Can be called any time the gensio exists.</p>
<p>The <b>buf</b> parameter contains a pointer to the following structure:</p>
<p>struct gensio_log_data { <br/> const char *log; <br/> va_list args; <br/> };</p>
<p>which can be printed with normal vprintf() and the like.</p>
 <h3>SERIAL PORT CONTROLS</h3>
<p>These are controls for serial port settings. These are received on the server side only. It should respond by setting the value (if possible and the value isn't zero) and responding with the current value with <i>gensio_acontrol().</i></p>
<p>If the server receives a zero value for any of this, it should just report the value and not change anything.</p>
<p>GENSIO_EVENT_SER_BAUD <br/> GENSIO_EVENT_SER_DATASIZE <br/> GENSIO_EVENT_SER_PARITY <br/> GENSIO_EVENT_SER_STOPBITS <br/> GENSIO_EVENT_SER_FLOWCONTROL <br/> GENSIO_EVENT_SER_IFLOWCONTROL <br/> GENSIO_EVENT_SER_SBREAK <br/> GENSIO_EVENT_SER_DTR <br/> GENSIO_EVENT_SER_RTS</p>
<p>For baud, databits, and stopbits, the value is an integer with the number.</p>
<p>Parity values can be: <br/> GENSIO_SER_PARITY_NONE <br/> GENSIO_SER_PARITY_ODD <br/> GENSIO_SER_PARITY_EVEN <br/> GENSIO_SER_PARITY_MARK <br/> GENSIO_SER_PARITY_SPACE</p>
<p>Flow control values can be: <br/> GENSIO_SER_FLOWCONTROL_NONE <br/> GENSIO_SER_FLOWCONTROL_XON_XOFF <br/> GENSIO_SER_FLOWCONTROL_RTS_CTS</p>
<p>Input flow control values can be: <br/> GENSIO_SER_FLOWCONTROL_DCD <br/> GENSIO_SER_FLOWCONTROL_DTR <br/> GENSIO_SER_FLOWCONTROL_DSR</p>
<p>For values that are on/off (the rest), use the following: <br/> GENSIO_SER_ON <br/> GENSIO_SER_OFF</p>
 <h3>SIGNATURE</h3>
<p><b>GENSIO_EVENT_SER_SIGNATURE</b> is received on the server side only and is a request for the signature. The server should respond by send the signature with <i>gensio_acontrol().</i> No value is passed in this case.</p> <h3>STATE FUNCTIONS</h3>
<p>GENSIO_EVENT_SER_MODEMSTATE_MASK <br/> GENSIO_EVENT_SER_LINESTATE_MASK <br/> These are received on the server side to request updating the mask of reported values. The server should respond by returning the current mask with the <b>gensio_acontrol()</b> function. The server need not handle all the bits requested by the user.</p>
<p>GENSIO_EVENT_SER_MODEMSTATE <br/> GENSIO_EVENT_SER_LINESTATE</p>
<p>On the client side, these are reporting current modemstate and linestate changes as an unsigned integer. See gensio_acontrol(3) for a meaning of the bits in the integer.</p> <h3>OTHER SERIAL PORT CONTROLS</h3>
<p>These are server-only, these are received requesting the various operations. The server should do them, but no response is required. You may notice that break is not here, break is handled through the GENSIO_EVENT_SEND_BREAK event.</p>
<p>GENSIO_EVENT_SER_FLOW_STATE <br/> GENSIO_EVENT_SER_FLUSH</p> <h3>SYNC</h3>
<p>GENSIO_EVENT_SER_SYNC is a special operation that comes in when a TCP sync event is received. It may be received on both sides. A server should send a break. The client can do whatever it wants with the information, that is not defined by the RFC2217 specification.</p> <h2>OTHER EVENTS</h2>
<p>Other gensio that are not part of the gensio library proper may have their own events.</p> <h2>RETURN VALUES</h2>
<p>See the individual events for the values you should return. If an event is not handled by the event handler, the handler must return GE_NOTSUP, except in the case of <b>GENSIO_EVENT_READ</b> and <b>GENSIO_EVENT_WRITE_READY</b> which must be handled.</p> <h2>SEE ALSO</h2>
<p>gensio_set_callback(3), str_to_gensio_child(3), gensio_open_channel(3), gensio_open_channel_s(3), gensio_acc_str_to_gensio(3), str_to_gensio(3) gensio_err(3), gensio_acontrol(3)</p>
