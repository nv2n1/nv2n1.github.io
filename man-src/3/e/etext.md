---

title: "etext(3)"
name: "etext"
section: "3"
letter: "e"
url: "/docs/linux/man/3-etext/"
description: "etext, edata, end – end of program segments"
---

<p>etext, edata, end – end of program segments</p> <h2>SYNOPSIS</h2>
<pre><code>extern etext;
extern edata;
extern end;</code></pre><h2>DESCRIPTION</h2>
<p>The addresses of these symbols indicate the end of various program segments:</p>
<dl> 
<dt><i>etext</i></dt> 
<dd>This is the first address past the end of the text segment (the program code).</dd> 
<dt><i>edata</i></dt> 
<dd>This is the first address past the end of the initialized data segment.</dd> 
<dt><i>end</i></dt> 
<dd>This is the first address past the end of the uninitialized data segment (also known as the BSS segment).</dd>
</dl> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>Although these symbols have long been provided on most UNIX systems, they are not standardized; use with caution.</p> <h2>NOTES</h2>
<p>The program must explicitly declare these symbols; they are not defined in any header file.</p>
<p>On some systems the names of these symbols are preceded by underscores, thus: <i>_etext</i>, <i>_edata</i>, and <i>_end</i>. These symbols are also defined for programs compiled on Linux.</p>
<p>At the start of program execution, the program break will be somewhere near <i>&amp;end</i> (perhaps at the start of the following page). However, the break will change as memory is allocated via <b><a href="/docs/linux/man/2-brk/">brk</a></b>(2) or <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3). Use <b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2) with an argument of zero to find the current value of the program break.</p> <h2>EXAMPLES</h2>
<p>When run, the program below produces output such as the following:</p>

<pre>$<b> ./a.out</b>
First address past:
    program text (etext)       0x8048568
    initialized data (edata)   0x804a01c
    uninitialized data (end)   0x804a024
</pre><h3>Program source</h3>

<pre>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
extern char etext, edata, end;  /* The symbols must have some type,
                                   or &quot;gcc -Wall&quot; complains */
int
main(void)
{
    printf(&quot;First address past:\n&quot;);
    printf(&quot;    program text (etext)      %10p\n&quot;, &amp;etext);
    printf(&quot;    initialized data (edata)  %10p\n&quot;, &amp;edata);
    printf(&quot;    uninitialized data (end)  %10p\n&quot;, &amp;end);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-objdump/">objdump</a></b>(1), <b><a href="/docs/linux/man/1-readelf/">readelf</a></b>(1), <b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
