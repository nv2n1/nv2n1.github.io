---
title: "libunwind-nto(3)"
name: "libunwind-nto"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libunwind-nto/"
description: "libunwind-nto – QNX Neutrino support in libunwind"
---

<p>libunwind-nto -- QNX Neutrino support in libunwind</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libunwind-nto.h&gt;
unw_accessors_t unw_nto_accessors;
void *unw_nto_create(pid_t, pthread_t);
void unw_nto_destroy(void *);
int unw_nto_find_proc_info(unw_addr_space_t, unw_word_t, unw_proc_info_t *, int, void *);
void unw_nto_put_unwind_info(unw_addr_space_t, unw_proc_info_t *, void *);
int unw_nto_get_dyn_info_list_addr(unw_addr_space_t, unw_word_t *, void *);
int unw_nto_access_mem(unw_addr_space_t, unw_word_t, unw_word_t *, int, void *);
int unw_nto_access_reg(unw_addr_space_t, unw_regnum_t, unw_word_t *, int, void *);
int unw_nto_access_fpreg(unw_addr_space_t, unw_regnum_t, unw_fpreg_t *, int, void *);
int unw_nto_get_proc_name(unw_addr_space_t, unw_word_t, char *, size_t, unw_word_t *, void *);
int unw_nto_resume(unw_addr_space_t, unw_cursor_t *, void *);</code></pre><h2>DESCRIPTION</h2>
<p>The QNX operating system makes it possible for a process to gain access to the machine state and virtual memory of <i>another</i> process, or a different thread within the same process. gain access to the machine state and virtual memory of <i>another</i> it is possible to hook up libunwind to another process. While it's not very difficult to do so directly, libunwind further facilitates this task by providing ready-to-use callbacks for this purpose. The routines and variables implementing this facility use a name prefix of unw_nto, which is stands for ``unwind-via-nto''.</p>
<p>An application that wants to use the libunwind NTO remote needs to take the following steps.</p>
<dl> 
<dt>1.</dt> 
<dd>Create a new libunwind address-space that represents the target process and thread. This is done by calling unw_create_addr_space(). In many cases, the application will simply want to pass the address of unw_nto_accessors as the first argument to this routine. Doing so will ensure that libunwind will be able to properly unwind the target process.</dd> 
<dt>2.</dt> 
<dd>Create an NTO info structure by calling unw_nto_create(), passing the pid and tid of the target process thread as the arguments. This will stop the target thread. The process ID (pid) of the target process must be known, and only a single thread can be unwound at a time so the thread ID (tid) must also be specified.</dd> 
<dt>3.</dt> 
<dd>The opaque pointer returned then needs to be passed as the ``argument'' pointer (third argument) to unw_init_remote().</dd>
</dl>
<p>When the application is done using libunwind on the target process, unw_nto_destroy() needs to be called, passing it the opaque pointer that was returned by the call to unw_nto_create(). This ensures that all memory and other resources are freed up.</p>
<p>The unw_nto_resume() is not supported on the NTO remote.</p>
<p>In special circumstances, an application may prefer to use only portions of the libunwind NTO remote. For this reason, the individual callback routines (unw_nto_find_proc_info(), unw_nto_put_unwind_info(), etc.) are also available for direct use. Of course, the addresses of these routines could also be picked up from unw_nto_accessors, but doing so would prevent static initialization. Also, when using unw_nto_accessors, <i>all</i> the callback routines will be linked into the application, even if they are never actually called.</p> <h2>THREAD SAFETY</h2>
<p>The libunwind NTO remote assumes that a single unw_nto-info structure is never shared between threads of the unwinding program. Because of this, no explicit locking is used. As long as only one thread uses an NTO info structure at any given time, this facility is thread-safe.</p> <h2>RETURN VALUE</h2>
<p>unw_nto_create() may return a NULL if it fails to create the NTO info structure for any reason.</p> <h2>FILES</h2>
<dl> 
<dt>libunwind-nto.h</dt> 
<dd>Headerfile to include when using the interface defined by this library.</dd> 
<dt><b>-l</b>unwind-nto <b>-l</b>unwind-generic</dt> 
<dd>Linker-switches to add when building a program that uses the functions defined by this library.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>    #include &lt;libunwind-nto.h&gt;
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
      unw_addr_space_t as = unw_create_addr_space (&amp;unw_nto_accessors, 0);
      if (!as) {
        fprintf (stderr, &quot;unw_create_addr_space() failed&quot;);
        exit (EXIT_FAILURE);
      }
      void *ui = unw_nto_create (target_pid, (thread_t)1);
      if (!ui) {
        fprintf (stderr, &quot;unw_nto_create() failed&quot;);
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
      unw_nto_destroy (ui);
      unw_destroy_addr_space (as);
      exit (EXIT_SUCCESS);
    }
</pre> <h2>SEE ALSO</h2>
<p>libunwind(3libunwind)</p>
