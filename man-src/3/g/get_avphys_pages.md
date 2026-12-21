---

title: "get_avphys_pages(3)"
name: "get_avphys_pages"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_avphys_pages/"
description: "get_phys_pages, get_avphys_pages – get total and available physical page counts"
---

<p>get_phys_pages, get_avphys_pages – get total and available physical page counts</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/sysinfo.h&gt;
long get_phys_pages(void);
long get_avphys_pages(void);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>get_phys_pages</b>() returns the total number of physical pages of memory available on the system.</p>
<p>The function <b>get_avphys_pages</b>() returns the number of currently available physical pages of memory on the system.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return a nonnegative value as given in DESCRIPTION. On failure, they return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOSYS</b></dt> 
<dd>The system could not provide the required information (possibly because the <i>/proc</i> filesystem was not mounted).</dd>
</dl> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>Before glibc 2.23, these functions obtained the required information by scanning the <i>MemTotal</i> and <i>MemFree</i> fields of <i>/proc/meminfo</i>. Since glibc 2.23, these functions obtain the required information by calling <b><a href="/docs/linux/man/2-sysinfo/">sysinfo</a></b>(2).</p> <h2>NOTES</h2>
<p>The following <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3) calls provide a portable means of obtaining the same information as the functions described on this page.</p>

<pre>total_pages = sysconf(_SC_PHYS_PAGES);    /* total pages */
avl_pages = sysconf(_SC_AVPHYS_PAGES);    /* available pages */
</pre><h2>EXAMPLES</h2>
<p>The following example shows how <b>get_phys_pages</b>() and <b>get_avphys_pages</b>() can be used.</p>

<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/sysinfo.h&gt;
int
main(void)
{
    printf(&quot;This system has %ld pages of physical memory and &quot;
            &quot;%ld pages of physical memory available.\n&quot;,
            get_phys_pages(), get_avphys_pages());
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3)</p>
