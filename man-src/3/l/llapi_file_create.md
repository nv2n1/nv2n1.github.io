---
title: "llapi_file_create(3)"
name: "llapi_file_create"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_file_create/"
description: "llapi_file_open, llapi_file_create – open and possibly create a file or a device on a Lustre filesystem"
---

<p>llapi_file_open, llapi_file_create – open and possibly create a file or a device on a Lustre filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/stat.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;lustre/lustreapi.h&gt;
int llapi_file_open(const char *name, int flags, int mode,
                    unsigned long long stripe_size, int stripe_offset,
                    int stripe_count, int stripe_pattern);
int llapi_file_create(const char *name, unsigned long long stripe_size,
                      int stripe_offset, int stripe_count,
                      int stripe_pattern);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_file_create()</b> call is equivalent to <b>llapi_file_open</b> call with <i>flags</i> equal to <b>O_CREAT|O_WRONLY</b> and <i>mode</i> equal to <b>0644</b>, followed by file close.</p>
<p><b>llapi_file_open()</b> opens a file with a given <i>name</i> on a Lustre filesystem.</p>
<dl> 
<dt><i>flags</i></dt> 
<dd>can be a combination of <b>O_RDONLY</b>, <b>O_WRONLY</b>, <b>O_RDWR</b>, <b>O_CREAT</b>, <b>O_EXCL</b>, <b>O_NOCTTY</b>, <b>O_TRUNC</b>, <b>O_APPEND</b>, <b>O_NONBLOCK</b>, <b>O_SYNC</b>, <b>FASYNC</b>, <b>O_DIRECT</b>, <b>O_LARGEFILE</b>, <b>O_DIRECTORY</b>, <b>O_NOFOLLOW</b>, <b>O_NOATIME</b>.</dd>
<dd>Refer to <b><a href="/docs/linux/man/2-open/">open</a>(2)</b> man page for a detailed description.</dd></dl>
<dl> 
<dt><i>mode</i></dt> 
<dd>specifies the permission bits to be used for a new file when <b>O_CREAT</b> is used.</dd>
<dd>Refer to <b><a href="/docs/linux/man/2-open/">open</a>(2)</b> man page for a detailed description.</dd></dl>
<dl> 
<dt><i>stripe_size</i></dt> 
<dd>specifies stripe size in bytes and should be multiple of 64 KiB not exceeding 4 GiB.</dd> 
<dt><i>stripe_offset</i></dt> 
<dd>specifies an OST index from which the file should start, -1 to use the default setting.</dd> 
<dt><i>stripe_count</i></dt> 
<dd>specifies number of OSTs to stripe the file across, -1 to use the default setting.</dd> 
<dt><i>stripe_pattern</i></dt> 
<dd>specifies striping pattern, only LOV_PATTERN_RAID0 is available in this Lustre version, 0 to use the default setting.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>llapi_file_open()</b> and <b>llapi_file_create()</b> return:</p>
<dl> 
<dt>&gt;=0</dt> 
<dd>on success, for <b>llapi_file_open</b> the return value is a file descriptor.</dd> 
<dt>&lt;0</dt> 
<dd>on failure, the absolute value is an error code.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><small>EINVAL</small></dt> 
<dd><i>stripe_size</i> or <i>stripe_offset</i> or <i>stripe_count</i> or <i>stripe_pattern</i> is invalid.</dd> 
<dt><small>EEXIST</small></dt> 
<dd>Striping information has already been set and cannot be altered.</dd>
<dd><i>name</i> already exists.</dd></dl>
<dl> 
<dt><small>EALREADY</small></dt> 
<dd>Striping information has already been set and cannot be altered.</dd> 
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
        rc = llapi_file_create(argv[1], 1048576, 0, 2, LOV_PATTERN_RAID0);
        if (rc &lt; 0) {
                fprintf(stderr, &quot;file creation has failed, %s\n&quot;, strerror(-rc));
                return -1;
        }
        printf(&quot;%s with stripe size 1048576, striped across 2 OSTs,&quot;
               &quot; has been created!\n&quot;, argv[1]);
        return 0;
}</pre> <h2>AVAILABILITY</h2>
<p><b>llapi_file_open()</b> and <b>llapi_file_create()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.4.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b>lustre</b>(7), <b>lustreapi</b>(7)</p>
