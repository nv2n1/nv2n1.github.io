---
title: "llapi_ioctl(3)"
name: "llapi_ioctl"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_ioctl/"
description: "llapi_ioctl – call ioctl() with possible command remapping"
---

<p>llapi_ioctl – call ioctl() with possible command remapping</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_ioctl(int fd, unsigned int cmd, void *buf);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_ioctl()</b> calls the <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) system call with the supplied arguments. However, if the ioctl() returns <b>ENOTTY</b> (no such ioctl) then if <i>cmd</i> has been remapped from an older ioctl command number the ioctl() call will be retried with the old ioctl command number.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_ioctl()</b> typically returns:</p>
<dl> 
<dt>0</dt> 
<dd>on success in most cases</dd> 
<dt>&lt;0</dt> 
<dd>a negative value on failure and sets <b>errno</b>. Due to the variety of ioctl commands, it may return different values and errno as appropriate for the <i>fd</i>, <i>cmd</i> number, and argument <i>buf</i> passed.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>#include &lt;lustre/lustreapi.h&gt;
int main(int argc, char *argv[])
{
        unsigned long group = 1234;
        int rc, fd;
        fd = open(argv[1], O_RDONLY);
        if (rc &lt; 0) {
                fprintf(stderr, &quot;error opening file '%s': %s\n&quot;,
                        argv[1], strerror(errno));
                return -1;
        }
        rc = llapi_ioctl(fd, LL_IOC_GROUP_LOCK, &amp;group);
        if (rc &lt; 0) {
                fprintf(stderr, &quot;%s: ioctl error: %s\n&quot;,
                        argv[1], strerror(errno));
                return rc;
        }
        printf(&quot;%s: locked with group %lu\n&quot;, argv[1], group);
        return 0;
}</pre> <h2>AVAILABILITY</h2>
<p><b>llapi_ioctl()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.16.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b>lustre</b>(7), <b>lustreapi</b>(7)</p>
