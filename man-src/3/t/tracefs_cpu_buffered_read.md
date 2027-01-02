---
title: "tracefs_cpu_buffered_read(3)"
name: "tracefs_cpu_buffered_read"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_cpu_buffered_read/"
description: "tracefs_cpu_read_size, tracefs_cpu_read, tracefs_cpu_buffered_read, tracefs_cpu_write, tracefs_cpu_stop, tracefs_cpu_flush, tracefs_cpu_flush_write, tracefs_cpu_pipe – Reading trace_pipe_raw data"
---

<p>tracefs_cpu_read_size, tracefs_cpu_read, tracefs_cpu_buffered_read, tracefs_cpu_write, tracefs_cpu_stop, tracefs_cpu_flush, tracefs_cpu_flush_write, tracefs_cpu_pipe – Reading trace_pipe_raw data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
int tracefs_cpu_read_size(struct tracefs_cpu *tcpu);
int tracefs_cpu_read(struct tracefs_cpu *tcpu, void *buffer, bool nonblock);
int tracefs_cpu_buffered_read(struct tracefs_cpu *tcpu, void *buffer, bool nonblock);
int tracefs_cpu_write(struct tracefs_cpu *tcpu, int wfd, bool nonblock);
int tracefs_cpu_stop(struct tracefs_cpu *tcpu);
int tracefs_cpu_flush(struct tracefs_cpu *tcpu, void *buffer);
int tracefs_cpu_flush_write(struct tracefs_cpu *tcpu, int wfd);
int tracefs_cpu_pipe(struct tracefs_cpu *tcpu, int wfd, bool nonblock);</code></pre><h2>DESCRIPTION</h2>
<p>This set of APIs can be used to read the raw data from the trace_pipe_raw files in the tracefs file system.</p>
<p>The <b>tracefs_cpu_read_size()</b> returns the subbuffer size of the trace_pipe_raw. This returns the minimum size of the buffer that is passed to the below functions.</p>
<p>The <b>tracefs_cpu_read()</b> reads the trace_pipe_raw files associated to <i>tcpu</i> into <i>buffer</i>. <i>buffer</i> must be at least the size of the sub buffer of the ring buffer, which is returned by <b>tracefs_cpu_read_size()</b>. If <i>nonblock</i> is set, and there’s no data available, it will return immediately. Otherwise depending on how <i>tcpu</i> was opened, it will block. If <i>tcpu</i> was opened with nonblock set, then this <i>nonblock</i> will make no difference.</p>
<p>The <b>tracefs_cpu_buffered_read()</b> is basically the same as <b>tracefs_cpu_read()</b> except that it uses a pipe through splice to buffer reads. This will batch reads keeping the reading from the ring buffer less intrusive to the system, as just reading all the time can cause quite a disturbance. Note, one difference between this and <b>tracefs_cpu_read()</b> is that it will read only in sub buffer pages. If the ring buffer has not filled a page, then it will not return anything, even with <i>nonblock</i> set. Calls to <b>tracefs_cpu_flush()</b> should be done to read the rest of the file at the end of the trace.</p>
<p>The <b>tracefs_cpu_write()</b> will pipe the data from the trace_pipe_raw file associated with <i>tcpu</i> into the <i>wfd</i> file descriptor. If <i>nonblock</i> is set, then it will not block on if there’s nothing to write. Note, it will only write sub buffer size data to <i>wfd</i>. Calls to tracefs_cpu_flush_write() are needed to write out the rest.</p>
<p>The <b>tracefs_cpu_stop()</b> will attempt to unblock a task blocked on <i>tcpu</i> reading it. On older kernels, it may not do anything for the pipe reads, as older kernels do not wake up tasks waiting on the ring buffer. Returns 0 if it definitely woke up any possible waiters, but returns 1 if it is not sure it worked and waiters may need to have a signal sent to them.</p>
<p>The <b>tracefs_cpu_flush()</b> reads the trace_pipe_raw file associated by the <i>tcpu</i> and puts it into <i>buffer</i>, which must be the size of the sub buffer which is retrieved. by <b>tracefs_cpu_read_size()</b>. This should be called at the end of tracing to get the rest of the data. This call will convert the file descriptor of trace_pipe_raw into non-blocking mode.</p>
<p>The <b>tracefs_cpu_flush_write()</b> same as <b>trace_cpu_flush()</b> except it takes a file descriptor <i>wfd</i> to flush the data into.</p>
<p>The <b>tracefs_cpu_pipe()</b> is similar to <b>tracefs_cpu_write()</b> but the <i>wfd</i> file descriptor must be a pipe. This call is an optimization of <b>tracefs_cpu_write()</b> that uses two calls to <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2) in order to connect the trace_pipe_raw file descriptor with the write file descriptor. <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2) requires that one of the passed in file descriptors is a pipe. If the application wants to pass the data to an existing pipe, there’s no reason for there to be two <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2) system calls and <b>tracefs_cpu_pipe()</b> can simply use a single call to <i>wfd</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracefs_cpu_open()</b> returns a struct tracefs_cpu descriptor that can be used by the other functions or NULL on error.</p>
<p>The <b>tracefs_cpu_read_size()</b> returns the minimum size of the buffers to be used with <b>tracefs_cpu_read()</b>, <b>tracefs_cpu_buffered_read()</b> and <b>tracefs_cpu_flush()</b>. Returns negative on error.</p>
<p>The <b>tracefs_cpu_read()</b> returns the number of bytes read, or negative on error.</p>
<p>The <b>tracefs_cpu_buffered_read()</b> returns the number of bytes read or negative on error.</p>
<p>The <b>tracefs_cpu_write()</b> returns the number of bytes written to the file or negative on error.</p>
<p>The <b>tracefs_cpu_stop()</b> returns zero if any waiters were guaranteed to be woken up from waiting on input, or returns one if this is an older kernel that does not supply that guarantee, and a signal may need to be sent to any waiters. Returns negative on error.</p>
<p>The <b>tracefs_cpu_flush()</b> returns the number of bytes read or negative on error.</p>
<p>The <b>tracefs_cpu_flush_write()</b> returns the number of bytes written to the file or negative on error.</p> <h2>EXAMPLE</h2> <pre>#define _LARGEFILE64_SOURCE
#include &lt;stdlib.h&gt;
#include &lt;ctype.h&gt;
#include &lt;pthread.h&gt;
#include &lt;unistd.h&gt;
#include &lt;tracefs.h&gt;
struct thread_data {
        struct tracefs_cpu      *tcpu;
        int                     done;
        int                     fd;
};
static void *thread_run(void *arg)
{
        struct thread_data *data = arg;
        struct tracefs_cpu *tcpu = data-&gt;tcpu;
        int fd = data-&gt;fd;
        int ret;
        while (!data-&gt;done) {
                ret = tracefs_cpu_write(tcpu, fd, false);
                printf(&quot;wrote %d\n&quot;, ret);
        }
        return NULL;
}
int main (int argc, char **argv)
{
        struct tracefs_instance *instance;
        struct thread_data data;
        pthread_t thread;
        char *file;
        int secs = 10;
        int cpu;
        int ret;
        if (argc &lt; 3 || !isdigit(argv[1][0])) {
                printf(&quot;usage: %s cpu file_destination [sleep secs]\n\n&quot;, argv[0]);
                exit(-1);
        }
        cpu = atoi(argv[1]);
        file = argv[2];
        if (argc &gt; 3)
                secs = atoi(argv[3]);
        instance = tracefs_instance_create(&quot;cpu_write&quot;);
        if (!instance) {
                perror(&quot;create instance&quot;);
                exit(-1);
        }
        memset(&amp;data, 0, sizeof(data));
        data.tcpu = tracefs_cpu_open(instance, cpu, 0);
        if (!data.tcpu) {
                perror(&quot;Open instance&quot;);
                exit(-1);
        }
        data.fd = open(file, O_WRONLY | O_CREAT | O_TRUNC | O_LARGEFILE, 0644);
        if (data.fd &lt; 0) {
                perror(file);
                exit(-1);
        }
        pthread_create(&amp;thread, NULL, thread_run, &amp;data);
        sleep(secs);
        data.done = 1;
        printf(&quot;stopping\n&quot;);
        ret = tracefs_cpu_stop(data.tcpu);
        printf(&quot;joining %d\n&quot;, ret);
        pthread_join(thread, NULL);
        tracefs_trace_off(instance);
        do {
                ret = tracefs_cpu_flush_write(data.tcpu, data.fd);
                printf(&quot;flushed %d\n&quot;, ret);
        } while (ret &gt; 0);
        tracefs_trace_on(instance);
        tracefs_cpu_close(data.tcpu);
        close(data.fd);
        return 0;
}</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b>tracefs_cpu_open</b>(3) <b>tracefs_cpu_close</b>(3) <b>tracefs_cpu_read_buf</b>(3) <b>tracefs_cpu_buffered_read_buf</b>(3) <b>tracefs_cpu_flush_buf</b>(3) <b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[2]&gt;</p> <h2>LICENSE</h2>
<p>libtracefs is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/libs/libtrace/libtracefs.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2022 Google, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
<dl> 
<dt> 2.</dt> 
<dd>linux-trace-devel@vger.kernel.org</dd>
</dl>
<p>mailto:linux-trace-devel@vger.kernel.org</p>
