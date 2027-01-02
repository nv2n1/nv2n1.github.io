---
title: "gensio_get_defaultaddr(3)"
name: "gensio_get_defaultaddr"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gensio_get_defaultaddr/"
description: "gensio_add_default, gensio_set_default, gensio_get_default, gensio_get_defaultaddr, gensio_del_default, gensio_reset_defaults – Handle default values for gensios"
---

<p>gensio_add_default, gensio_set_default, gensio_get_default, gensio_get_defaultaddr, gensio_del_default, gensio_reset_defaults – Handle default values for gensios</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gensio/gensio.h&gt;
struct gensio_enum_val {
char *name;
int val;
};</code></pre><dl> 
<dt><b>int gensio_add_default(struct gensio_os_funcs *o,</b></dt> 
<dd><b>const char *name,</b> <br/> <b>enum gensio_default_type type,</b> <br/> <b>const char *strval, int intval,</b> <br/> <b>int minval, int maxval,</b> <br/> <b>const struct gensio_enum_val *enums);</b></dd> 
<dt><b>int gensio_set_default(struct gensio_os_funcs *o,</b></dt> 
<dd><b>const char *class, const char *name,</b> <br/> <b>const char *strval, int intval);</b></dd> 
<dt><b>int gensio_get_default(struct gensio_os_funcs *o,</b></dt> 
<dd><b>const char *class, const char *name,</b> <br/> <b>bool classonly,</b> <br/> <b>enum gensio_default_type type,</b> <br/> <b>char **strval, int *intval);</b></dd> 
<dt><b>int gensio_get_defaultaddr(struct gensio_os_funcs *o,</b></dt> 
<dd><b>const char *class, const char *name,</b> <br/> <b>bool classonly,</b> <br/> <b>int iprotocol, bool listen,</b> <br/> <b>bool require_port,</b> <br/> <b>struct addrinfo **rai);</b></dd> 
<dt><b>int gensio_del_default(struct gensio_os_funcs *o,</b></dt> 
<dd><b>const char *class, const char *name,</b> <br/> <b>bool delclasses);</b></dd> 
<dt><b>int gensio_reset_defaults(struct gensio_os_funcs *o);</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>Defaults provide a way to set overall or class-based defaults for gensio options (or you can use it yourself to create your own defaults). The various options for gensios are described in gensio(5).</p>
<p>For default values, each class will use <b>gensio_get_default</b> with their <i>class</i> (serialdev, telnet, ssl, etc.) with the <i>name</i> as the given option name. If a value has been set for its class, it will use that value. If a value has been set with class set to NULL (a &quot;global&quot; default) then the value will be used from there. Otherwise the code will use it's own internal default value.</p>
<p>Any option provided in the gensio string will override any default value, of course.</p>
<p>The <i>classonly</i> parameter means to not look in the global defaults. If you use this for your own defaults, it is recommended that you use your own <i>class</i> and set <i>classonly to true.</i></p>
<p>Defaults come in one of four formats defined by <i>type:</i> <i>GENSIO_DEFAULT_INT,</i> <i>GENSIO_DEFAULT_BOOL,</i> <i>GENSIO_DEFAULT_ENUM,</i> <i>GENSIO_DEFAULT_STR,</i> <i>GENSIO_DEFAULT_DATA.</i> int and bool are pretty self-explanatory. Except that if you pass in a non-NULL strval when setting one, the code will attempt to get the value from the strval and will return NULL if the value is not valid. It will attempt to translate &quot;true&quot; and &quot;false&quot; for bool values. If the value is <i>&lt;minval</i> or <i>&gt;maxval,</i> <i>GE_OUTOFRANGE</i> is returned from any set operation.</p>
<p>When setting a str, the value is copied, you don't have to keep the copy around for yourself.</p>
<p>When getting a string value, the value is duplicated with <b>gensio_strdup,</b> you should free it with <b>o-&gt;free().</b></p>
<p>Data is like strings, except the length is passed in <i>intval</i> and it is returned the same way. This will hold arbitrary raw data. Like strings, when you get a data value you should free it with <b>o-&gt;free().</b></p>
<p>If it's a enum, setting the value you will pass in a string and a table of possible values in <i>enum</i> (terminated with a NULL name). The code will look up the string you pass in in the enums table, and set the value to the integer value. If the string is not in the enums table, it will return <i>GE_INVAL.</i> When you get the value, it will return the value in intval.</p>
<p>When getting the value, the type must match what is set in the set call. If the name is not found, <i>GE_NOTFOUND</i> is returned. If the type does not match, then <i>GE_INVAL</i> is returned. Note that if you save a value as an enum, you can fetch it as an int.</p>
<p>Setting the same default again will replace the old value.</p>
<p><b>gensio_del_default</b> deletes the given default. You can only delete user-added defaults, not ones created by the gensio library. If there are any class-specific default registered against the default, this call will fail with <i>GE_INUSE</i> unless <i>delclasses</i> is true, which will cause all the class defaults to be deleted, too.</p>
<p><b>gensio_reset_defaults</b> will reset all defaults to the value set when <b>gensio_add_default</b> was called to create the default, or the built-in default value.</p>
<p><b>gesnio_get_defaultaddr</b> gets an address from the given default string. See gensi_scan_network_port in gensio/gensio.h for details on how the string is formatted, what the parameters mean, and how to handle the addrinfo struct.</p> <h2>RETURN VALUES</h2>
<p>Zero is returned on success, or a gensio error on failure.</p> <h2>SEE ALSO</h2>
<p>gensio_err(3), gensio(5)</p>
