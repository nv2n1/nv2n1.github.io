---
title: "tep_reset_function_resolver(3)"
name: "tep_reset_function_resolver"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_reset_function_resolver/"
description: "tep_set_function_resolver, tep_reset_function_resolver, tep_register_function, tep_register_print_string, tep_get_function_count – function related tep APIs"
---

<p>tep_set_function_resolver, tep_reset_function_resolver, tep_register_function, tep_register_print_string, tep_get_function_count – function related tep APIs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
typedef char *(tep_func_resolver_t)(void *priv, unsigned long long *addrp, char **modp);
int tep_set_function_resolver(struct tep_handle *tep, tep_func_resolver_t *func, void *priv);
void tep_reset_function_resolver(struct tep_handle *tep);
int tep_register_function(struct tep_handle *tep, char *name, unsigned long long addr, char *mod);
int tep_register_print_string(struct tep_handle *tep, const char *fmt, unsigned long long addr);
int tep_get_function_count(struct tep_handle *tep)</code></pre><h2>DESCRIPTION</h2>
<p>Some tools may have already a way to resolve the kernel functions. These APIs allow them to keep using it instead of duplicating all the entries inside.</p>
<p>The <i>tep_func_resolver_t</i> type is the prototype of the alternative kernel functions resolver. This function receives a pointer to its custom context (set with the <b>tep_set_function_resolver()</b> call ) and the address of a kernel function, which has to be resolved. In case of success, it should return the name of the function and its module (if any) in <i>modp</i>.</p>
<p>The <b>tep_set_function_resolver()</b> function registers <i>func</i> as an alternative kernel functions resolver. The <i>tep</i> argument is trace event parser context. The <i>priv</i> argument is a custom context of the <i>func</i> function. The function resolver is used by the APIs <b>tep_find_function</b>(3), <b>tep_find_function_address</b>(3), and <b>tep_print_func_field()</b> to resolve a function address to a function name.</p>
<p>The <b>tep_reset_function_resolver()</b> function resets the kernel functions resolver to the default function. The <i>tep</i> argument is trace event parser context.</p>
<p>These APIs can be used to find function name and start address, by given address. The given address does not have to be exact, it will select the function that would contain it.</p>
<p>The <b>tep_register_function()</b> function registers a function name mapped to an address and (optional) module. This mapping is used in case the function tracer or events have &quot;%pS&quot; parameter in its format string. It is common to pass in the kallsyms function names with their corresponding addresses with this function. The <i>tep</i> argument is the trace event parser context. The <i>name</i> is the name of the function, the string is copied internally. The <i>addr</i> is the start address of the function. The <i>mod</i> is the kernel module the function may be in (NULL for none).</p>
<p>The <b>tep_register_print_string()</b> function registers a string by the address it was stored in the kernel. Some strings internal to the kernel with static address are passed to certain events. The &quot;%s&quot; in the event’s format field which has an address needs to know what string would be at that address. The tep_register_print_string() supplies the parsing with the mapping between kernel addresses and those strings. The <i>tep</i> argument is the trace event parser context. The <i>fmt</i> is the string to register, it is copied internally. The <i>addr</i> is the address the string was located at.</p>
<p><b>tep_get_function_count</b>() returns the number of registered functions in a tep handler.</p> <h2>RETURN VALUE</h2>
<p>The <b>tep_set_function_resolver()</b> function returns 0 in case of success, or -1 in case of an error.</p>
<p>The <b>tep_register_function()</b> function returns 0 in case of success. In case of an error -1 is returned, and errno is set to the appropriate error number.</p>
<p>The <b>tep_register_print_string()</b> function returns 0 in case of success. In case of an error -1 is returned, and errno is set to the appropriate error number.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
char *my_resolve_kernel_addr(void *context,
                             unsigned long long *addrp, char **modp)
{
        struct db *function_database = context;
        struct symbol *sym = sql_lookup(function_database, *addrp);
        if (!sym)
                return NULL;
        *modp = sym-&gt;module_name;
        return sym-&gt;name;
}
void show_function( unsigned long long addr)
{
        unsigned long long fstart;
        const char *fname;
        if (tep_set_function_resolver(tep, my_resolve_kernel_addr,
                                      function_database) != 0) {
                /* failed to register my_resolve_kernel_addr */
        }
        /* These APIs use my_resolve_kernel_addr() to resolve the addr */
        fname = tep_find_function(tep, addr);
        fstart = tep_find_function_address(tep, addr);
        /*
           addr is in function named fname, starting at fstart address,
           at offset (addr - fstart)
        */
        tep_reset_function_resolver(tep);
}
...
        if (tep_register_function(tep, &quot;kvm_exit&quot;,
                                (unsigned long long) 0x12345678, &quot;kvm&quot;) != 0) {
                /* Failed to register kvm_exit address mapping */
        }
...
        if (tep_register_print_string(tep, &quot;print string&quot;,
                                (unsigned long long) 0x87654321, NULL) != 0) {
                /* Failed to register &quot;print string&quot; address mapping */
        }
...</pre> <h2>FILES</h2> <pre><b>event-parse.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltraceevent</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;, author of <b>libtraceevent</b>.
<b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;, author of this man page.</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[3]&gt;</p> <h2>LICENSE</h2>
<p>libtraceevent is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/libs/libtrace/libtraceevent.git/</b></p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
<dl> 
<dt> 2.</dt> 
<dd>tz.stoyanov@gmail.com</dd>
</dl>
<p>mailto:tz.stoyanov@gmail.com</p>
<dl> 
<dt> 3.</dt> 
<dd>linux-trace-devel@vger.kernel.org</dd>
</dl>
<p>mailto:linux-trace-devel@vger.kernel.org</p>
