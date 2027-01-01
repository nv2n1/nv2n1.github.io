---
title: "llapi_file_create_foreign(3)"
name: "llapi_file_create_foreign"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_file_create_foreign/"
description: "llapi_file_create_foreign – create a file with foreign layout on a Lustre filesystem"
---

<p>llapi_file_create_foreign – create a file with foreign layout on a Lustre filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/stat.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;lustre/lustreapi.h&gt;
int llapi_file_create_foreign(const char *name, mode_t mode,
                              __u32 type, __u32 flags,
                              char *foreign_lov);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_file_create_foreign()</b> creates a file with <i>foreign_lov</i> free format layout and <i>mode</i> and <i>name</i> on a Lustre filesystem, followed by file close.</p>
<dl> 
<dt><i>mode</i></dt> 
<dd>specifies the permission bits. Refer to <b><a href="/docs/linux/man/2-open/">open</a>(2)</b> man page for a detailed description.</dd> 
<dt><i>type</i></dt> 
<dd>specifies a type of foreign layout.</dd> 
<dt><i>flags</i></dt> 
<dd>specifies any flags for foreign layout.</dd> 
<dt><i>foreign_lov</i></dt> 
<dd>free-format string to be set as file layout/LOV EA.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>llapi_file_create_foreign()</b> return:</p>
<dl> 
<dt>&gt;=0</dt> 
<dd>on success, for <b>llapi_file_open()</b> the return value is a file descriptor.</dd> 
<dt>&lt;0</dt> 
<dd>on failure, the absolute value is an error code.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><small>EEXIST</small></dt> 
<dd><i>name</i> already exists.</dd> 
<dt><small>ENOTTY</small></dt> 
<dd><i>name</i> may not point to a Lustre filesystem.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>#include &lt;sys/types.h&gt;
#include &lt;sys/stat.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;errno.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lustre/lustreapi.h&gt;
int main(int argc, char *argv[])
{
        int rc;
        if (argc != 2)
                return -1;
        rc = llapi_file_create_foreign(argv[1], 0600, LOV_FOREIGN_TYPE_SYMLINK,
				       0xda05, &quot;PUUID/CUUID&quot;);
        if (rc &lt; 0) {
                fprintf(stderr, &quot;file creation has failed, %s\n&quot;, strerror(-rc));
                return -1;
        }
        printf(&quot;foreign file %s has been created with 'PUUID/CUUID' layout!\n&quot;,
               argv[1]);
        return 0;
}</pre> <h2>AVAILABILITY</h2>
<p><b>llapi_file_create_foreign()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.13.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b>llapi_file_open</b>(3), <b>lustre</b>(7), <b>lustreapi</b>(7)</p>
