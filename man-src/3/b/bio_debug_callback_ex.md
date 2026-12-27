---
title: "BIO_debug_callback_ex(3)"
name: "bio_debug_callback_ex"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_debug_callback_ex/"
description: "BIO_set_callback_ex, BIO_get_callback_ex, BIO_set_callback, BIO_get_callback, BIO_set_callback_arg, BIO_get_callback_arg, BIO_debug_callback, BIO_debug_callback_ex, BIO_callback_fn_ex, BIO_callback_fn – BIO callback functions"
---

<p>BIO_set_callback_ex, BIO_get_callback_ex, BIO_set_callback, BIO_get_callback, BIO_set_callback_arg, BIO_get_callback_arg, BIO_debug_callback, BIO_debug_callback_ex, BIO_callback_fn_ex, BIO_callback_fn – BIO callback functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 typedef long (*BIO_callback_fn_ex)(BIO *b, int oper, const char *argp,
                                    size_t len, int argi,
                                    long argl, int ret, size_t *processed);
 void BIO_set_callback_ex(BIO *b, BIO_callback_fn_ex callback);
 BIO_callback_fn_ex BIO_get_callback_ex(const BIO *b);
 void BIO_set_callback_arg(BIO *b, char *arg);
 char *BIO_get_callback_arg(const BIO *b);
 long BIO_debug_callback_ex(BIO *bio, int oper, const char *argp, size_t len,
                            int argi, long argl, int ret, size_t *processed);</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> typedef long (*BIO_callback_fn)(BIO *b, int oper, const char *argp, int argi,
                                 long argl, long ret);
 void BIO_set_callback(BIO *b, BIO_callback_fn cb);
 BIO_callback_fn BIO_get_callback(const BIO *b);
 long BIO_debug_callback(BIO *bio, int cmd, const char *argp, int argi,
                         long argl, long ret);
 typedef struct bio_mmsg_cb_args_st {
     BIO_MSG    *msg;
     size_t      stride, num_msg;
     uint64_t    flags;
     size_t     *msgs_processed;
 } BIO_MMSG_CB_ARGS;</code></pre><h2>DESCRIPTION</h2>
<p><b>BIO_set_callback_ex()</b> and <b>BIO_get_callback_ex()</b> set and retrieve the BIO callback. The callback is called during most high-level BIO operations. It can be used for debugging purposes to trace operations on a BIO or to modify its operation.</p>
<p><b>BIO_set_callback()</b> and <b>BIO_get_callback()</b> set and retrieve the old format BIO callback. New code should not use these functions, but they are retained for backwards compatibility. Any callback set via <b>BIO_set_callback_ex()</b> will get called in preference to any set by <b>BIO_set_callback()</b>.</p>
<p><b>BIO_set_callback_arg()</b> and <b>BIO_get_callback_arg()</b> are macros which can be used to set and retrieve an argument for use in the callback.</p>
<p><b>BIO_debug_callback_ex()</b> is a standard debugging callback which prints out information relating to each BIO operation. If the callback argument is set it is interpreted as a BIO to send the information to, otherwise stderr is used. The <b>BIO_debug_callback()</b> function is the deprecated version of the same callback for use with the old callback format <b>BIO_set_callback()</b> function.</p>
<p>BIO_callback_fn_ex is the type of the callback function and BIO_callback_fn is the type of the old format callback function. The meaning of each argument is described below:</p>
<dl> 
<dt><b>b</b></dt> 
<dd>The BIO the callback is attached to is passed in <b>b</b>.</dd> 
<dt><b>oper</b></dt> 
<dd><b>oper</b> is set to the operation being performed. For some operations the callback is called twice, once before and once after the actual operation, the latter case has <b>oper</b> or'ed with BIO_CB_RETURN.</dd> 
<dt><b>len</b></dt> 
<dd>The length of the data requested to be read or written. This is only useful if <b>oper</b> is BIO_CB_READ, BIO_CB_WRITE or BIO_CB_GETS.</dd> 
<dt><b>argp</b> <b>argi</b> <b>argl</b></dt> 
<dd>The meaning of the arguments <b>argp</b>, <b>argi</b> and <b>argl</b> depends on the value of <b>oper</b>, that is the operation being performed.</dd> 
<dt><b>processed</b></dt> 
<dd><b>processed</b> is a pointer to a location which will be updated with the amount of data that was actually read or written. Only used for BIO_CB_READ, BIO_CB_WRITE, BIO_CB_GETS and BIO_CB_PUTS.</dd> 
<dt><b>ret</b></dt> 
<dd><b>ret</b> is the return value that would be returned to the application if no callback were present. The actual value returned is the return value of the callback itself. In the case of callbacks called before the actual BIO operation 1 is placed in <b>ret</b>, if the return value is not positive it will be immediately returned to the application and the BIO operation will not be performed.</dd>
</dl>
<p>The callback should normally simply return <b>ret</b> when it has finished processing, unless it specifically wishes to modify the value returned to the application.</p> <h2>CALLBACK OPERATIONS</h2>
<p>In the notes below, <b>callback</b> defers to the actual callback function that is called.</p>
<dl> 
<dt><b>BIO_free(b)</b></dt> 
<dd> <pre> callback_ex(b, BIO_CB_FREE, NULL, 0, 0, 0L, 1L, NULL)
    </pre> <p>or</p>  <pre> callback(b, BIO_CB_FREE, NULL, 0L, 0L, 1L)
    </pre> <p>is called before the free operation.</p> </dd> 
<dt><b>BIO_read_ex(b, data, dlen, readbytes)</b></dt> 
<dd> <pre> callback_ex(b, BIO_CB_READ, data, dlen, 0, 0L, 1L, NULL)
    </pre> <p>or</p>  <pre> callback(b, BIO_CB_READ, data, dlen, 0L, 1L)
    </pre> <p>is called before the read and</p>  <pre> callback_ex(b, BIO_CB_READ | BIO_CB_RETURN, data, dlen, 0, 0L, retvalue,
             &amp;readbytes)
    </pre> <p>or</p>  <pre> callback(b, BIO_CB_READ|BIO_CB_RETURN, data, dlen, 0L, retvalue)
    </pre> <p>after.</p> </dd> 
<dt><b>BIO_write(b, data, dlen, written)</b></dt> 
<dd> <pre> callback_ex(b, BIO_CB_WRITE, data, dlen, 0, 0L, 1L, NULL)
    </pre> <p>or</p>  <pre> callback(b, BIO_CB_WRITE, datat, dlen, 0L, 1L)
    </pre> <p>is called before the write and</p>  <pre> callback_ex(b, BIO_CB_WRITE | BIO_CB_RETURN, data, dlen, 0, 0L, retvalue,
             &amp;written)
    </pre> <p>or</p>  <pre> callback(b, BIO_CB_WRITE|BIO_CB_RETURN, data, dlen, 0L, retvalue)
    </pre> <p>after.</p> </dd> 
<dt><b>BIO_gets(b, buf, size)</b></dt> 
<dd> <pre> callback_ex(b, BIO_CB_GETS, buf, size, 0, 0L, 1, NULL, NULL)
    </pre> <p>or</p>  <pre> callback(b, BIO_CB_GETS, buf, size, 0L, 1L)
    </pre> <p>is called before the operation and</p>  <pre> callback_ex(b, BIO_CB_GETS | BIO_CB_RETURN, buf, size, 0, 0L, retvalue,
             &amp;readbytes)
    </pre> <p>or</p>  <pre> callback(b, BIO_CB_GETS|BIO_CB_RETURN, buf, size, 0L, retvalue)
    </pre> <p>after.</p> </dd> 
<dt><b>BIO_puts(b, buf)</b></dt> 
<dd> <pre> callback_ex(b, BIO_CB_PUTS, buf, 0, 0, 0L, 1L, NULL);
    </pre> <p>or</p>  <pre> callback(b, BIO_CB_PUTS, buf, 0, 0L, 1L)
    </pre> <p>is called before the operation and</p>  <pre> callback_ex(b, BIO_CB_PUTS | BIO_CB_RETURN, buf, 0, 0, 0L, retvalue, &amp;written)
    </pre> <p>or</p>  <pre> callback(b, BIO_CB_PUTS|BIO_CB_RETURN, buf, 0, 0L, retvalue)
    </pre> <p>after.</p> </dd> 
<dt><b>BIO_ctrl(BIO *b, int cmd, long larg, void *parg)</b></dt> 
<dd> <pre> callback_ex(b, BIO_CB_CTRL, parg, 0, cmd, larg, 1L, NULL)
    </pre> <p>or</p>  <pre> callback(b, BIO_CB_CTRL, parg, cmd, larg, 1L)
    </pre> <p>is called before the call and</p>  <pre> callback_ex(b, BIO_CB_CTRL | BIO_CB_RETURN, parg, 0, cmd, larg, ret, NULL)
    </pre> <p>or</p>  <pre> callback(b, BIO_CB_CTRL|BIO_CB_RETURN, parg, cmd, larg, ret)
    </pre> <p>after.</p> <p>Note: <b>cmd</b> == <b>BIO_CTRL_SET_CALLBACK</b> is special, because <b>parg</b> is not the argument of type <b>BIO_info_cb</b> itself. In this case <b>parg</b> is a pointer to the actual call parameter, see <b>BIO_callback_ctrl</b>.</p> </dd> 
<dt><b>BIO_sendmmsg(BIO *b, BIO_MSG *msg, size_t stride, size_t num_msg, uint64_t flags, size_t *msgs_processed)</b></dt> 
<dd> <pre>  callback_ex(b, BIO_CB_SENDMMSG, args, 0, 0, 0, 1, NULL)
    </pre> <p>or</p>  <pre>  callback(b, BIO_CB_SENDMMSG, args, 0, 0, 1)
    </pre> <p>is called before the call and</p>  <pre>  callback_ex(b, BIO_CB_SENDMMSG | BIO_CB_RETURN, args, ret, 0, 0, ret, NULL)
    </pre> <p>or</p>  <pre>  callback(b, BIO_CB_SENDMMSG | BIO_CB_RETURN, args, ret, 0, 0, ret)
    </pre> <p>after.</p> <p><b>args</b> is a pointer to a <b>BIO_MMSG_CB_ARGS</b> structure containing the arguments passed to <b>BIO_sendmmsg()</b>. <b>ret</b> is the return value of the <b>BIO_sendmmsg()</b> call. The return value of <b>BIO_sendmmsg()</b> is altered to the value returned by the <b>BIO_CB_SENDMMSG | BIO_CB_RETURN</b> call.</p> </dd> 
<dt><b>BIO_recvmmsg(BIO *b, BIO_MSG *msg, size_t stride, size_t num_msg, uint64_t flags, size_t *msgs_processed)</b></dt> 
<dd>See the documentation for <b>BIO_sendmmsg()</b>. <b>BIO_recvmmsg()</b> works identically except that <b>BIO_CB_RECVMMSG</b> is used instead of <b>BIO_CB_SENDMMSG</b>.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>BIO_get_callback_ex()</b> and <b>BIO_get_callback()</b> return the callback function previously set by a call to <b>BIO_set_callback_ex()</b> and <b>BIO_set_callback()</b> respectively.</p>
<p><b>BIO_get_callback_arg()</b> returns a <b>char</b> pointer to the value previously set via a call to <b>BIO_set_callback_arg()</b>.</p>
<p><b>BIO_debug_callback()</b> returns 1 or <b>ret</b> if it's called after specific BIO operations.</p> <h2>EXAMPLES</h2>
<p>The <b>BIO_debug_callback_ex()</b> function is an example, its source is in crypto/bio/bio_cb.c</p> <h2>HISTORY</h2>
<p>The <b>BIO_debug_callback_ex()</b> function was added in OpenSSL 3.0.</p>
<p><b>BIO_set_callback()</b>, <b>BIO_get_callback()</b>, and <b>BIO_debug_callback()</b> were deprecated in OpenSSL 3.0. Use the non-deprecated _ex functions instead.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
