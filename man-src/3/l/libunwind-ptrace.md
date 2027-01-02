---
title: "libunwind-ptrace(3)"
name: "libunwind-ptrace"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libunwind-ptrace/"
description: "libunwind-ptrace – ptrace() support in libunwind"
---

<p>libunwind-ptrace -- ptrace() support in libunwind</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libunwind-ptrace.h&gt;
unw_accessors_t _UPT_accessors;
void *_UPT_create(pid_t);
void _UPT_destroy(void *);
int _UPT_find_proc_info(unw_addr_space_t, unw_word_t, unw_proc_info_t *, int, void *);
void _UPT_put_unwind_info(unw_addr_space_t, unw_proc_info_t *, void *);
int _UPT_get_dyn_info_list_addr(unw_addr_space_t, unw_word_t *, void *);
int _UPT_access_mem(unw_addr_space_t, unw_word_t, unw_word_t *, int, void *);
int _UPT_access_reg(unw_addr_space_t, unw_regnum_t, unw_word_t *, int, void *);
int _UPT_access_fpreg(unw_addr_space_t, unw_regnum_t, unw_fpreg_t *, int, void *);
int _UPT_get_proc_name(unw_addr_space_t, unw_word_t, char *, size_t, unw_word_t *, void *);
int _UPT_resume(unw_addr_space_t, unw_cursor_t *, void *);</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/2-ptrace/">ptrace</a>(2) system call makes it possible for a process to gain access to the machine state and virtual memory of <i>another</i> process. With the right set of callback routines, it is therefore possible to hook up libunwind to another process via <a href="/docs/linux/man/2-ptrace/">ptrace</a>(2). While it's not very difficult to do so directly, libunwind further facilitates this task by providing ready-to-use callbacks for this purpose. The routines and variables implementing this facility use a name prefix of _UPT, which is stands for ``unwind via ptrace''.</p>
<p>An application that wants to use the libunwind ptrace remote needs to take the folowing steps.</p>
<dl> 
<dt>1.</dt> 
<dd>Create a new libunwind address space that represents the target process. This is done by calling unw_create_addr_space(). In many cases, the application will simply want to pass the address of _UPT_accessors as the first argument to this routine. Doing so will ensure that libunwind will be able to properly unwind the target process.</dd> 
<dt>2.</dt> 
<dd>Turn on ptrace mode on the target process, either by forking a new process, invoking PTRACE_TRACEME, and then starting the target program (via <a href="/docs/linux/man/2-execve/">execve</a>(2)), or by directly attaching to an already running process (via PTRACE_ATTACH).</dd> 
<dt>3.</dt> 
<dd>Once the process-ID (pid) of the target process is known, a UPT info structure can be created by calling _UPT_create(), passing the pid of the target process as the only argument.</dd> 
<dt>4.</dt> 
<dd>The opaque pointer returned then needs to be passed as the ``argument'' pointer (third argument) to unw_init_remote().</dd>
</dl>
<p>In special circumstances, an application may prefer to use only portions of the libunwind ptrace remote. For this reason, the individual callback routines (_UPT_find_proc_info(), _UPT_put_unwind_info(), etc.) are also available for direct use. Of course, the addresses of these routines could also be picked up from _UPT_accessors, but doing so would prevent static initialization. Also, when using _UPT_accessors, <i>all</i> the callback routines will be linked into the application, even if they are never actually called.</p>
<p>The _UPT_resume() routine can be used to resume execution of the target process. It simply invokes <a href="/docs/linux/man/2-ptrace/">ptrace</a>(2) with a command value of PTRACE_CONT.</p>
<p>When the application is done using libunwind on the target process, _UPT_destroy() needs to be called, passing it the opaque pointer that was returned by the call to _UPT_create(). This ensures that all memory and other resources are freed up.</p> <h2>AVAILABILITY</h2>
<p>Since <a href="/docs/linux/man/2-ptrace/">ptrace</a>(2) works within a single machine only, the libunwind ptrace remote by definition is not available in libunwind versions configured for cross-unwinding.</p> <h2>THREAD SAFETY</h2>
<p>The libunwind ptrace remote assumes that a single UPT info structure is never shared between threads. Because of this, no explicit locking is used. As long as only one thread uses a UPT info structure at any given time, this facility is thread-safe.</p> <h2>RETURN VALUE</h2>
<p>_UPT_create() may return a NULL pointer if it fails to create the UPT info structure for any reason. For the current implementation, the only reason this call may fail is when the system is out of memory.</p> <h2>FILES</h2>
<dl> 
<dt>libunwind-ptrace.h</dt> 
<dd>Header file to include when using the interface defined by this library.</dd> 
<dt><b>-l</b>unwind-ptrace <b>-l</b>unwind-generic</dt> 
<dd>Linker switches to add when building a program that uses the functions defined by this library.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>    #include &lt;libunwind-ptrace.h&gt;
    #include &lt;stdio.h&gt;
    #include &lt;stdlib.h&gt;
    int
    main (int argc, char **argv)
    {
      if (argc != 2) {
        fprintf (stderr, &quot;usage: %s PID\n&quot;, argv[0]);
        exit (EXIT_FAILURE);
      }
      char *endptr;
      pid_t target_pid = strtoul (argv[1], &amp;endptr, 10);
      if (target_pid == 0 &amp;&amp; argv[1] == endptr) {
        fprintf (stderr, &quot;usage: %s PID\n&quot;, argv[0]);
        exit (EXIT_FAILURE);
      }
      unw_addr_space_t as = unw_create_addr_space (&amp;_UPT_accessors, 0);
      if (!as) {
        fprintf (stderr, &quot;unw_create_addr_space() failed&quot;);
        exit (EXIT_FAILURE);
      }
      void *ui = _UPT_create (target_pid);
      if (!ui) {
        fprintf (stderr, &quot;_UPT_create() failed&quot;);
        exit (EXIT_FAILURE);
      }
      unw_cursor_t cursor;
      int ret = unw_init_remote (&amp;cursor, as, ui);
      if (ret &lt; 0) {
        fprintf (stderr, &quot;unw_init_remote() failed: ret=%d\n&quot;, ret);
        exit (EXIT_FAILURE);
      }
      do {
        unw_proc_info_t pi;
        ret = unw_get_proc_info (&amp;cursor, &amp;pi);
        if (ret == -UNW_ENOINFO) {
          fprintf (stdout, &quot;no info\n&quot;);
        } else if (ret &gt;= 0) {
          printf (&quot;\tproc=%#016lx-%#016lx\thandler=%#016lx lsda=%#016lx&quot;,
                  (long) pi.start_ip, (long) pi.end_ip,
                  (long) pi.handler, (long) pi.lsda);
        }
        ret = unw_step (&amp;cursor);
      } while (ret &gt; 0);
      if (ret &lt; 0) {
        fprintf (stderr, &quot;unwind failed with ret=%d\n&quot;, ret);
        exit (EXIT_FAILURE);
      }
      _UPT_destroy (ui);
      unw_destroy_addr_space (as);
      exit (EXIT_SUCCESS);
    }
</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-execve/">execve</a>(2), libunwind(3libunwind), <a href="/docs/linux/man/2-ptrace/">ptrace</a>(2)</p> <h2>AUTHOR</h2>
<p>David Mosberger-Tang <br/> Email: <b>dmosberger@gmail.com</b> <br/> WWW: <b>http://www.nongnu.org/libunwind/</b>.</p>
