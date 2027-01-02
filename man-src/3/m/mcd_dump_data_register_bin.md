---
title: "mcd_dump_data_register_bin(3)"
name: "mcd_dump_data_register_bin"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mcd_dump_data_register_bin/"
description: "mcd_dump_data_register_bin – register binary data to be dumped"
---

<p>mcd_dump_data_register_bin – register binary data to be dumped</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;minicoredumper.h&gt;
int mcd_dump_data_register_bin(const char *ident,
                               unsigned long dump_scope,
                               mcd_dump_data_t *save_ptr,
                               void *data_ptr,
                               size_t data_size,
                               enum mcd_dump_data_flags flags);</code></pre><p>Compile and link with -lminicoredumper.</p><h2>DESCRIPTION</h2>
<p>The <b>mcd_dump_data_register_bin</b>() function registers binary data to be dumped. <i>ident</i> is a string to identify the binary dump later. If non-NULL, it must be unique! If <i>ident</i> is NULL, the data is only dumped if this is the crashing application, in which case the data will be explicitly stored in the <b><a href="/docs/linux/man/5-core/">core</a></b>(5) file. The data will only be dumped if a scope value greater than or equal to <i>dump_scope</i> is requested by the <b>minicoredumper</b>(8). If <i>save_ptr</i> is non-NULL, a pointer to the registered dump will be stored there. This is needed if <b>mcd_dump_data_unregister</b>(3) will be used. <i>data_ptr</i> contains a pointer to the memory location of the data to dump (or a pointer to that pointer). <i>flags</i> specifies how <i>data_ptr</i> and <i>data_size</i> should be interpreted when dumping data. <i>data_size</i> specifies the number of bytes of data to dump (or a pointer to the number).</p> <h2>DATA FLAGS</h2>
<p>The <i>flags</i> option specifies how <i>data_ptr</i> and <i>data_size</i> should be interpreted when dumping data. It can also affect dump behavior. The flags are bitwise combined to describe the desired behavior. The flags available are:</p>
<dl> 
<dt><b>MCD_DATA_PTR_DIRECT</b></dt> 
<dd><i>data_ptr</i> is a pointer to the data to dump.</dd> 
<dt><b>MCD_DATA_PTR_INDIRECT</b></dt> 
<dd><i>data_ptr</i> is a pointer to a second pointer that points to the data to dump. The second pointer is evaluated at dump. See <b>BUGS</b> for details about the dangers of this flag.</dd> 
<dt><b>MCD_LENGTH_DIRECT</b></dt> 
<dd><i>data_size</i> specifies the size (in bytes) of data to dump.</dd> 
<dt><b>MCD_LENGTH_INDIRECT</b></dt> 
<dd><i>data_size</i> is a pointer to the size (in bytes) of data to dump. The pointer is evaluated at dump. See <b>BUGS</b> for details about the dangers of this flag.</dd> 
<dt><b>MCD_DATA_NODUMP</b></dt> 
<dd>Do not dump the specified data and size. Only store information about where in memory and the <b><a href="/docs/linux/man/5-core/">core</a></b>(5) file this data would be stored. This information is stored in the <i>symbol.map</i> dump file and can be used by the <b>coreinject</b>(1) tool to inject data to the registered location.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>mcd_dump_data_register_bin</b>() returns 0 on success, otherwise an error value is returned.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory available to allocate internal structures.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>data_ptr</i> was NULL, <i>data_size</i> was 0, or <i>ident</i> was invalid.</dd> 
<dt><b>EEXIST</b></dt> 
<dd>A binary or text dump matching the non-NULL <i>ident</i> was already registered.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Register a binary dump with direct data and direct size.</p>
 <pre>mcd_dump_data_t dd1;
unsigned long val1;
mcd_dump_data_register_bin(&quot;bdump1.bin&quot;, 6, &amp;dd1, &amp;val1, sizeof(val1),
                           MCD_DATA_PTR_DIRECT | MCD_LENGTH_DIRECT);</pre> <p>Register a binary dump with indirect data and direct size.</p>
 <pre>mcd_dump_data_t dd2;
unsigned long *val2;
val2 = malloc(sizeof(unsigned long));
mcd_dump_data_register_bin(&quot;bdump2.bin&quot;, 6, &amp;dd2, &amp;val2, sizeof(*val2),
                           MCD_DATA_PTR_INDIRECT | MCD_LENGTH_DIRECT);</pre> <p>Register a binary dump with indirect data and indirect size.</p>
 <pre>mcd_dump_data_t dd3;
unsigned long *val3;
size_t s3;
s3 = sizeof(unsigned long);
val3 = malloc(s3);
mcd_dump_data_register_bin(&quot;bdump3.bin&quot;, 6, &amp;dd3, &amp;val3, (size_t)&amp;s3,
                           MCD_DATA_PTR_INDIRECT | MCD_LENGTH_INDIRECT);</pre> <h2>BUGS</h2>
<p><i>MCD_DATA_PTR_INDIRECT</i> and <i>MCD_LENGTH_INDIRECT</i> allow an application to change the size and location of data to dump during run-time. However, such changes should be performed carefully because an application can not know when a dump will occur.</p>
<p>The string specified in <i>ident</i> is also the file name of the dump file. For this reason characters such as '/' are not permitted.</p> <h2>SEE ALSO</h2>
<p><b>libminicoredumper</b>(7), <b>mcd_dump_data_unregister</b>(3), <b>coreinject</b>(1)</p>
<p>The DiaMon Workgroup: &lt;http://www.diamon.org&gt;</p>
