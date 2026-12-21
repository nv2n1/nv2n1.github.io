---

title: "hdestroy_r(3)"
name: "hdestroy_r"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hdestroy_r/"
description: "hcreate, hdestroy, hsearch, hcreate_r, hdestroy_r, hsearch_r – hash table management"
---

<p>hcreate, hdestroy, hsearch, hcreate_r, hdestroy_r, hsearch_r – hash table management</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;search.h&gt;
int hcreate(size_t nel);
void hdestroy(void);
ENTRY *hsearch(ENTRY item, ACTION action);
#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;search.h&gt;
int hcreate_r(size_t nel, struct hsearch_data *htab);
void hdestroy_r(struct hsearch_data *htab);
int hsearch_r(ENTRY item, ACTION action, ENTRY **retval,
              struct hsearch_data *htab);</code></pre><h2>DESCRIPTION</h2>
<p>The three functions <b>hcreate</b>(), <b>hsearch</b>(), and <b>hdestroy</b>() allow the caller to create and manage a hash search table containing entries consisting of a key (a string) and associated data. Using these functions, only one hash table can be used at a time.</p>
<p>The three functions <b>hcreate_r</b>(), <b>hsearch_r</b>(), <b>hdestroy_r</b>() are reentrant versions that allow a program to use more than one hash search table at the same time. The last argument, <i>htab</i>, points to a structure that describes the table on which the function is to operate. The programmer should treat this structure as opaque (i.e., do not attempt to directly access or modify the fields in this structure).</p>
<p>First a hash table must be created using <b>hcreate</b>(). The argument <i>nel</i> specifies the maximum number of entries in the table. (This maximum cannot be changed later, so choose it wisely.) The implementation may adjust this value upward to improve the performance of the resulting hash table.</p>
<p>The <b>hcreate_r</b>() function performs the same task as <b>hcreate</b>(), but for the table described by the structure <i>*htab</i>. The structure pointed to by <i>htab</i> must be zeroed before the first call to <b>hcreate_r</b>().</p>
<p>The function <b>hdestroy</b>() frees the memory occupied by the hash table that was created by <b>hcreate</b>(). After calling <b>hdestroy</b>(), a new hash table can be created using <b>hcreate</b>(). The <b>hdestroy_r</b>() function performs the analogous task for a hash table described by <i>*htab</i>, which was previously created using <b>hcreate_r</b>().</p>
<p>The <b>hsearch</b>() function searches the hash table for an item with the same key as <i>item</i> (where &quot;the same&quot; is determined using <b><a href="/docs/linux/man/3-strcmp/">strcmp</a></b>(3)), and if successful returns a pointer to it.</p>
<p>The argument <i>item</i> is of type <i>ENTRY</i>, which is defined in <i>&lt;search.h&gt;</i> as follows:</p>

<pre>typedef struct entry {
    char *key;
    void *data;
} ENTRY;
</pre><p>The field <i>key</i> points to a null-terminated string which is the search key. The field <i>data</i> points to data that is associated with that key.</p>
<p>The argument <i>action</i> determines what <b>hsearch</b>() does after an unsuccessful search. This argument must either have the value <b>ENTER</b>, meaning insert a copy of <i>item</i> (and return a pointer to the new hash table entry as the function result), or the value <b>FIND</b>, meaning that NULL should be returned. (If <i>action</i> is <b>FIND</b>, then <i>data</i> is ignored.)</p>
<p>The <b>hsearch_r</b>() function is like <b>hsearch</b>() but operates on the hash table described by <i>*htab</i>. The <b>hsearch_r</b>() function differs from <b>hsearch</b>() in that a pointer to the found item is returned in <i>*retval</i>, rather than as the function result.</p> <h2>RETURN VALUE</h2>
<p><b>hcreate</b>() and <b>hcreate_r</b>() return nonzero on success. They return 0 on error, with <i>errno</i> set to indicate the error.</p>
<p>On success, <b>hsearch</b>() returns a pointer to an entry in the hash table. <b>hsearch</b>() returns NULL on error, that is, if <i>action</i> is <b>ENTER</b> and the hash table is full, or <i>action</i> is <b>FIND</b> and <i>item</i> cannot be found in the hash table. <b>hsearch_r</b>() returns nonzero on success, and 0 on error. In the event of an error, these two functions set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p><b>hcreate_r</b>() and <b>hdestroy_r</b>() can fail for the following reasons:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>htab</i> is NULL.</dd>
</dl>
<p><b>hsearch</b>() and <b>hsearch_r</b>() can fail for the following reasons:</p>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd><i>action</i> was <b>ENTER</b>, <i>key</i> was not found in the table, and there was no room in the table to add a new entry.</dd> 
<dt><b>ESRCH</b></dt> 
<dd><i>action</i> was <b>FIND</b>, and <i>key</i> was not found in the table.</dd>
</dl>
<p>POSIX.1 specifies only the <b>ENOMEM</b> error.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>hcreate (), hsearch (), hdestroy ()</td> <td>Thread safety</td> <td>MT-Unsafe race:hsearch</td> </tr> <tr> <td>hcreate_r (), hsearch_r (), hdestroy_r ()</td> <td>Thread safety</td> <td>MT-Safe race:htab</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>hcreate</b>()</dt> 
 
<dt><b>hsearch</b>()</dt> 
 
<dt><b>hdestroy</b>()</dt> 
<dd>POSIX.1-2008.</dd> 
<dt><b>hcreate_r</b>()</dt> 
 
<dt><b>hsearch_r</b>()</dt> 
 
<dt><b>hdestroy_r</b>()</dt> 
<dd>GNU.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>hcreate</b>()</dt> 
 
<dt><b>hsearch</b>()</dt> 
 
<dt><b>hdestroy</b>()</dt> 
<dd>SVr4, POSIX.1-2001.</dd> 
<dt><b>hcreate_r</b>()</dt> 
 
<dt><b>hsearch_r</b>()</dt> 
 
<dt><b>hdestroy_r</b>()</dt> 
<dd>GNU.</dd>
</dl> <h2>NOTES</h2>
<p>Hash table implementations are usually more efficient when the table contains enough free space to minimize collisions. Typically, this means that <i>nel</i> should be at least 25% larger than the maximum number of elements that the caller expects to store in the table.</p>
<p>The <b>hdestroy</b>() and <b>hdestroy_r</b>() functions do not free the buffers pointed to by the <i>key</i> and <i>data</i> elements of the hash table entries. (It can't do this because it doesn't know whether these buffers were allocated dynamically.) If these buffers need to be freed (perhaps because the program is repeatedly creating and destroying hash tables, rather than creating a single table whose lifetime matches that of the program), then the program must maintain bookkeeping data structures that allow it to free them.</p> <h2>BUGS</h2>
<p>SVr4 and POSIX.1-2001 specify that <i>action</i> is significant only for unsuccessful searches, so that an <b>ENTER</b> should not do anything for a successful search. In libc and glibc (before glibc 2.3), the implementation violates the specification, updating the <i>data</i> for the given <i>key</i> in this case.</p>
<p>Individual hash table entries can be added, but not deleted.</p> <h2>EXAMPLES</h2>
<p>The following program inserts 24 items into a hash table, then prints some of them.</p>

<pre>#include &lt;search.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
static char *data[] = { &quot;alpha&quot;, &quot;bravo&quot;, &quot;charlie&quot;, &quot;delta&quot;,
     &quot;echo&quot;, &quot;foxtrot&quot;, &quot;golf&quot;, &quot;hotel&quot;, &quot;india&quot;, &quot;juliet&quot;,
     &quot;kilo&quot;, &quot;lima&quot;, &quot;mike&quot;, &quot;november&quot;, &quot;oscar&quot;, &quot;papa&quot;,
     &quot;quebec&quot;, &quot;romeo&quot;, &quot;sierra&quot;, &quot;tango&quot;, &quot;uniform&quot;,
     &quot;victor&quot;, &quot;whisky&quot;, &quot;x-ray&quot;, &quot;yankee&quot;, &quot;zulu&quot;
};
int
main(void)
{
    ENTRY e;
    ENTRY *ep;
    hcreate(30);
    for (size_t i = 0; i &lt; 24; i++) {
        e.key = data[i];
        /* data is just an integer, instead of a
           pointer to something */
        e.data = (void *) i;
        ep = hsearch(e, ENTER);
        /* there should be no failures */
        if (ep == NULL) {
            fprintf(stderr, &quot;entry failed\n&quot;);
            exit(EXIT_FAILURE);
        }
    }
    for (size_t i = 22; i &lt; 26; i++) {
        /* print two entries from the table, and
           show that two are not in the table */
        e.key = data[i];
        ep = hsearch(e, FIND);
        printf(&quot;%9.9s -&gt; %9.9s:%d\n&quot;, e.key,
               ep ? ep-&gt;key : &quot;NULL&quot;, ep ? (int) ep-&gt;data : 0);
    }
    hdestroy();
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-bsearch/">bsearch</a></b>(3), <b><a href="/docs/linux/man/3-lsearch/">lsearch</a></b>(3), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-tsearch/">tsearch</a></b>(3)</p>
