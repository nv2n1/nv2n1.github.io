---

title: "memcached_destroy_sasl_auth_data(3)"
name: "memcached_destroy_sasl_auth_data"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached_destroy_sasl_auth_data/"
description: "memcached_destroy_sasl_auth_data – libmemcached Documentation"
---

<p>memcached_destroy_sasl_auth_data – libmemcached Documentation</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libmemcached/memcached.h&gt;</b></dt> 
<dd>Compile and link with -lmemcached</dd>
</dl><dl> 
<dt><b>void memcached_set_sasl_callbacks(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const sasl_callback_t *callbacks)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>callbacks</b> -- pointer to <b>sasl_callbacks_t</b> holding the callbacks to use</li>
</ul><dl> 
<dt><b>const sasl_callback_t *memcached_get_sasl_callbacks(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</dd> 
<dt><b>Returns</b></dt> 
<dd>pointer to <b>sasl_callbacks_t</b> holding the callbacks currently used</dd>
</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_set_sasl_auth_data(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr, const char *username, const char *password)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</li> <li><b>username</b> --</li> <li><b>password</b> --</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl><dl> 
<dt><b>memcached_return_t &lt;#_CPPv418memcached_return_t&gt; memcached_destroy_sasl_auth_data(memcached_st &lt;#_CPPv412memcached_st&gt; *ptr)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>ptr</b> -- pointer to initialized <b>memcached_st</b> &lt;#_CPPv412memcached_st&gt; struct</dd> 
<dt><b>Returns</b></dt> 
<dd><b>memcached_return_t</b> &lt;#_CPPv418memcached_return_t&gt; indicating success</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>libmemcached</b> allows you to plug in your own callbacks function used by libsasl to perform SASL authentication.</p>
<p>Please note that SASL requires the memcached binary protocol, and you have to specify the callbacks before you connect to the server.</p>
<p><b>memcached_set_sasl_auth_data()</b> is a helper function defining the basic functionality for you, but it will store the username and password in memory. If you choose to use this method you have to call <b>memcached_destroy_sasl_auth_data()</b> before calling <b>memcached_free()</b> &lt;#_CPPv414memcached_freeP12memcached_st&gt; to avoid a memory leak. You should NOT call <b>memcached_destroy_sasl_auth_data()</b> if you specify your own callback function with <b>memcached_set_sasl_callbacks()</b>.</p> <h2>RETURN VALUE</h2>
<p><b>memcached_get_sasl_callbacks()</b> returns the callbacks currently used by this memcached handle. <b>memcached_set_sasl_auth_data()</b> returns <b>MEMCACHED_SUCCESS</b> &lt;#_CPPv4N18memcached_return_t17MEMCACHED_SUCCESSE&gt; upon success.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-memcached/">memcached</a>(1) &lt;https://linux.die.net/man/1/memcached&gt;</b> <b><a href="/docs/linux/man/3-libmemcached/">libmemcached</a>(3) &lt;https://linux.die.net/man/3/libmemcached&gt;</b> <b><a href="/docs/linux/man/3-memcached_strerror/">memcached_strerror</a>(3) &lt;https://linux.die.net/man/3/memcached_strerror&gt;</b> <b><a href="/docs/linux/man/3-sasl_client_new/">sasl_client_new</a>(3) &lt;https://linux.die.net/man/3/sasl_client_new&gt;</b> <b><a href="/docs/linux/man/3-sasl_callbacks/">sasl_callbacks</a>(3) &lt;https://linux.die.net/man/3/sasl_callbacks&gt;</b></p>
