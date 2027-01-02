---
title: "tep_parse_saved_cmdlines(3)"
name: "tep_parse_saved_cmdlines"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_parse_saved_cmdlines/"
description: "tep_parse_saved_cmdlines, tep_parse_printk_formats, tep_parse_kallsyms, tep_parse_last_boot_info, tep_load_modules – Parsing functions to load mappings"
---

<p>tep_parse_saved_cmdlines, tep_parse_printk_formats, tep_parse_kallsyms, tep_parse_last_boot_info, tep_load_modules – Parsing functions to load mappings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
int tep_parse_saved_cmdlines(struct tep_handle *tep, const char *buf);
int tep_parse_printk_formats(struct tep_handle *tep, const char *buf);
int tep_parse_kallsyms(struct tep_handle *tep, const char *buf);
int tep_parse_last_boot_info(struct tep_handle *tep, const char *lbi);
int tep_load_modules(struct tep_handle *tep, char *modules, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p><b>tep_parse_saved_cmdlines()</b> is a helper function to parse content in the tracefs file system of the &quot;saved_cmdlines&quot; file (stored in a string buffer passed in by <i>buf</i>) and loads the mapping of the process IDs (pid) to the comm names in the <i>tep</i> handler. The events store the pid and this is used to be able to show the process names associated to those process ids. It parses the string <i>buf</i> that holds the content of saved_cmdlines and ends with a nul character (<i>\0</i>).</p>
<p><b>tep_parse_printk_formats()</b> is a helper function to parse content in the tracefs file system of the &quot;printk_formats&quot; file (stored in a string buffer passed in by <i>buf</i>) and loads the mapping of addresses of strings that may be referenced by events. Events only store the address of constant strings in the kernel, and the mapping of their address to the string is exported to user space in the printk_formats file. It parses the string <i>buf</i> that holds the content of printk_formats and ends with a nul character (<i>\0</i>).</p>
<p><b>tep_parse_kallsyms()</b> is a helper function to parse the Linux kernel /proc/kallsyms format (stored in a string buffer passed in by <i>buf</i>) and load the functions into the <i>tep</i> handler such that function IP addresses can be mapped to their name when parsing events with %pS in the print format field. It parses the string <i>buf</i> that holds the content of /proc/kallsyms and ends with a nul character (<i>\0</i>).</p>
<p><b>tep_parse_last_boot_info()</b> loads information from the last_boot_info file of a persistent ring buffer instance. If a tracefs instance is declared as a persistent ring buffer and contains data from a previous boot, the last_boot_info file will have the addresses of the kernel as well as modules. It will use this information to base the function offsets in the binary buffer to match the function offsets in the kallsyms (loaded by <b>tep_parse_kallsyms()</b>) into the <i>tep</i> handler. The <i>lbi</i> is a nul terminated string that contains the content of the last_boot_info file from the persistent ring buffer instance.</p>
<p><b>tep_load_modules()</b> loads the contents of the file /proc/modules into the <i>tep</i> handler. This will be used to match the modules found in the last_boot_info (loaded by <b>tep_parse_last_boot_info()</b>) to match the offsets of the binary data in in a persistent ring buffer that matches the address of a module from the previous boot to a module address found in <i>modules</i>. The <i>modules</i> parameter does not need to be nul terminated, but <i>size</i> is used to denote the size of the <i>modules</i> string. This function is useless if <b>tep_parse_last_boot_info()</b> isnt used.</p> <h2>RETURN VALUE</h2>
<p>The <b>tep_parse_saved_cmdlines</b>() function returns 0 in case of success, or -1 in case of an error.</p>
<p>The <b>tep_parse_printk_formats</b>() function returns 0 in case of success, or -1 in case of an error.</p>
<p>The <b>tep_parse_kallsyms</b>() function returns 0 in case of success, or -1 in case of an error.</p>
<p>The <b>tep_parse_last_boot_info</b>() function retuns 0 in case of success, or -1 in case of error.</p>
<p>The <b>tep_load_modules</b>() function returns 0 in case of success, or -1 in case of error.</p> <h2>EXAMPLE</h2> <pre>...
#include &lt;event-parse.h&gt;
#include &lt;tracefs.h&gt;
#include &lt;stdlib.h&gt;
int load_cmdlines(struct tep_handle *tep)
{
        char *buf = NULL;
        int r;
        buf = tracefs_instance_file_read(NULL, &quot;saved_cmdlines&quot;, NULL);
        if (!buf)
                return -1;
        r = tep_parse_saved_cmdlines(tep, buf);
        free(buf);
        return r;
}
int load_print_strings(struct tep_handle *tep)
{
        char *buf = NULL;
        int r;
        buf = tracefs_instance_file_read(NULL, &quot;printk_formats&quot;, NULL);
        if (!buf)
                return -1;
        r = tep_parse_printk_formats(tep, buf);
        free(buf);
        return r;
}
static char *read_file(const char *file, size_t *size)
{
        FILE *fp;
        char *line = NULL;
        char *buf = NULL;
        size_t sz = 0;
        size_t len = 0;
        int r;
        fp = fopen(file, &quot;r&quot;);
        while ((r = getline(&amp;line, &amp;sz, fp)) &gt;= 0) {
                buf = realloc(buf, len + r + 1);
                memcpy(buf + len, line, r);
                len += r;
        }
        free(line);
        fclose(fp);
        if (!buf)
                return NULL;
        buf[len] = 0;
        *size = len;
        return buf;
}
int load_kallsyms(struct tep_handle *tep)
{
        char *buf;
        size_t sz;
        int r;
        buf = read_file(&quot;/proc/kallsyms&quot;, &amp;sz);
        if (!buf)
                return -1;
        r = tep_parse_kallsyms(tep, buf);
        free(buf);
        return r;
}
int load_last_boot(struct tep_handle *tep, struct tracefs_instance *instance)
{
        char *buf;
        size_t sz;
        int r;
        buf = tracefs_instance_file_read(instance, &quot;last_boot_info&quot;, NULL);
        if (!buf)
                return 0;
        r = tep_parse_last_boot_info(tep, buf);
        free(buf);
        if (r &lt; 0)
                return r;
        buf = read_file(&quot;/proc/modules&quot;, &amp;sz);
        if (!buf)
                return -1;
        r = tep_parse_kallsyms(tep, buf);
        free(buf);
        return r;
}
...</pre> <h2>FILES</h2> <pre><b>event-parse.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltraceevent</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1), <b>tep_register_comm</b>(3), <b>tep_register_function</b>(3), <b>tep_register_print_string</b>(3)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;, author of <b>libtraceevent</b>.
<b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;, coauthor of <b>libtraceevent</b>.</pre> <h2>REPORTING BUGS</h2>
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
