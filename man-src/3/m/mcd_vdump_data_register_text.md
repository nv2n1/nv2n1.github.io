---
title: "mcd_vdump_data_register_text(3)"
name: "mcd_vdump_data_register_text"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mcd_vdump_data_register_text/"
description: "mcd_dump_data_register_text, mcd_vdump_data_register_text – register text data to be dumped"
---

<p>mcd_dump_data_register_text, mcd_vdump_data_register_text – register text data to be dumped</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;minicoredumper.h&gt;
int mcd_dump_data_register_text(const char *ident,
                                unsigned long dump_scope,
                                mcd_dump_data_t *save_ptr,
                                const char *fmt, ...);
int mcd_vdump_data_register_text(const char *ident,
                                 unsigned long dump_scope,
                                 mcd_dump_data_t *save_ptr,
                                 const char *fmt,
                                 va_list ap);</code></pre><p>Compile and link with -lminicoredumper.</p><h2>DESCRIPTION</h2>
<p>The <b>mcd_dump_data_register_text</b>() function registers text data to be dumped. <i>ident</i> is a string to identify the text dump later. It must be non-NULL. If the <i>ident</i> is not unique, the text dump is appended to previously registered text dumps with the same <i>ident</i>. The data will only be dumped if a scope value greater than or equal to <i>dump_scope</i> is requested by the <b>minicoredumper</b>(8). If <i>save_ptr</i> is non-NULL, a pointer to the registered dump will be stored there. This is needed if <b>mcd_dump_data_unregister</b>(3) will be used. <i>fmt</i> is a <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) format string used to print the text data to a dump file. The remaining arguments are pointer arguments specified by <i>fmt</i>. Each pointer argument must be of a type that is appropriate for the associated length modifier and conversion specifier in <i>fmt</i>. Since the arguments are always pointers, the syntax for these arguments matches that of <b><a href="/docs/linux/man/3-scanf/">scanf</a></b>(3).</p>
<p>The <b>mcd_vdump_data_register_text</b>() function is equivalent to the function <b>mcd_dump_data_register_text</b>() except that it is called with a <i>va_list</i> instead of a variable number of arguments. These functions do not call the <i>va_end</i> macro. Because they invoke the <i>va_arg</i> macro, the value of <i>ap</i> is undefined after the call. See <b><a href="/docs/linux/man/3-stdarg/">stdarg</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p><b>mcd_dump_data_register_text</b>() and <b>mcd_vdump_data_register_text</b>() return 0 on success, otherwise an error value is returned.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory available to allocate internal structures.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>ident</i> was invalid or <i>fmt</i> was NULL.</dd> 
<dt><b>EEXIST</b></dt> 
<dd>A binary dump matching <i>ident</i> was already registered.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Register a text dump with 2 different sized variables.</p>
 <pre>mcd_dump_data_t dd;
unsigned long val1;
unsigned char val2;
mcd_dump_data_register_text(&quot;tdump.txt&quot;, 6, &amp;dd,
                            &quot;val1=0x%lx val2=0x%hhx\n&quot;,
                            &amp;val1, &amp;val2);</pre> <h2>BUGS</h2>
<p>When dumping, each pointer argument is typecasted based on the length modifier and conversion specifier associated with that argument. If this does not match the true type of the variable, the dumped text may be invalid.</p>
<p>The string specified in <i>ident</i> is also the file name of the text dump file. For this reason characters such as '/' are not permitted.</p> <h2>SEE ALSO</h2>
<p><b>libminicoredumper</b>(7), <b>mcd_dump_data_unregister</b>(3)</p>
<p>The DiaMon Workgroup: &lt;http://www.diamon.org&gt;</p>
