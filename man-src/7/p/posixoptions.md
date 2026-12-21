---
title: "posixoptions(7)"
name: "posixoptions"
section: "7"
letter: "p"
url: "/docs/linux/man/7-posixoptions/"
description: "posixoptions – optional parts of the POSIX standard"
---

<p>posixoptions – optional parts of the POSIX standard</p> <h2>DESCRIPTION</h2>
<p>The POSIX standard (the information below is from POSIX.1-2001) describes a set of behaviors and interfaces for a compliant system. However, many interfaces are optional and there are feature test macros to test the availability of interfaces at compile time, and functions <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3), <b><a href="/docs/linux/man/3-fpathconf/">fpathconf</a></b>(3), <b><a href="/docs/linux/man/3-pathconf/">pathconf</a></b>(3), <b>confstr</b>(3) to do this at run time. From shell scripts one can use <b><a href="/docs/linux/man/1-getconf/">getconf</a></b>(1). For more detail, see <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3).</p>
<p>We give the name of the POSIX abbreviation, the option, the name of the <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3) parameter used to inquire about the option, and possibly a very short description. Much more precise detail can be found in the POSIX standard itself, versions of which can nowadays be accessed freely on the web.</p> <h3>ADV - _POSIX_ADVISORY_INFO - _SC_ADVISORY_INFO</h3>
<p>The following advisory functions are present:</p>

<pre><i>posix_fadvise</i>()
<i>posix_fallocate</i>()
<i>posix_memalign</i>()
<i>posix_madvise</i>()
</pre> <h3>AIO - _POSIX_ASYNCHRONOUS_IO - _SC_ASYNCHRONOUS_IO</h3>
<p>The header <i>&lt;aio.h&gt;</i> is present. The following functions are present:</p>

<pre><i>aio_cancel</i>()
<i>aio_error</i>()
<i>aio_fsync</i>()
<i>aio_read</i>()
<i>aio_return</i>()
<i>aio_suspend</i>()
<i>aio_write</i>()
<i>lio_listio</i>()
</pre> <h3>BAR - _POSIX_BARRIERS - _SC_BARRIERS</h3>
<p>This option implies the <b>_POSIX_THREADS</b> and <b>_POSIX_THREAD_SAFE_FUNCTIONS</b> options. The following functions are present:</p>

<pre><i>pthread_barrier_destroy</i>()
<i>pthread_barrier_init</i>()
<i>pthread_barrier_wait</i>()
<i>pthread_barrierattr_destroy</i>()
<i>pthread_barrierattr_init</i>()
</pre> <h3>--- - POSIX_CHOWN_RESTRICTED</h3>
<p>If this option is in effect (as it always is under POSIX.1-2001), then only root may change the owner of a file, and nonroot can set the group of a file only to one of the groups it belongs to. This affects the following functions:</p>

<pre><i>chown</i>()
<i>fchown</i>()
</pre> <h3>CS - _POSIX_CLOCK_SELECTION - _SC_CLOCK_SELECTION</h3>
<p>This option implies the <b>_POSIX_TIMERS</b> option. The following functions are present:</p>

<pre><i>pthread_condattr_getclock</i>()
<i>pthread_condattr_setclock</i>()
<i>clock_nanosleep</i>()
</pre>
<p>If <b>CLOCK_REALTIME</b> is changed by the function <i>clock_settime</i>(), then this affects all timers set for an absolute time.</p> <h3>CPT - _POSIX_CPUTIME - _SC_CPUTIME</h3>
<p>The <b>CLOCK_PROCESS_CPUTIME_ID</b> clock ID is supported. The initial value of this clock is 0 for each process. This option implies the <b>_POSIX_TIMERS</b> option. The function <i>clock_getcpuclockid</i>() is present.</p> <h3>--- - _POSIX_FILE_LOCKING - _SC_FILE_LOCKING</h3>
<p>This option has been deleted. Not in final XPG6.</p> <h3>FSC - _POSIX_FSYNC - _SC_FSYNC</h3>
<p>The function <i>fsync</i>() is present.</p> <h3>IP6 - _POSIX_IPV6 - _SC_IPV6</h3>
<p>Internet Protocol Version 6 is supported.</p> <h3>--- - _POSIX_JOB_CONTROL - _SC_JOB_CONTROL</h3>
<p>If this option is in effect (as it always is under POSIX.1-2001), then the system implements POSIX-style job control, and the following functions are present:</p>

<pre><i>setpgid</i>()
<i>tcdrain</i>()
<i>tcflush</i>()
<i>tcgetpgrp</i>()
<i>tcsendbreak</i>()
<i>tcsetattr</i>()
<i>tcsetpgrp</i>()
</pre> <h3>MF - _POSIX_MAPPED_FILES - _SC_MAPPED_FILES</h3>
<p>Shared memory is supported. The include file <i>&lt;sys/mman.h&gt;</i> is present. The following functions are present:</p>

<pre><i>mmap</i>()
<i>msync</i>()
<i>munmap</i>()
</pre> <h3>ML - _POSIX_MEMLOCK - _SC_MEMLOCK</h3>
<p>Shared memory can be locked into core. The following functions are present:</p>

<pre><i>mlockall</i>()
<i>munlockall</i>()
</pre> <h3>MR/MLR - _POSIX_MEMLOCK_RANGE - _SC_MEMLOCK_RANGE</h3>
<p>More precisely, ranges can be locked into core. The following functions are present:</p>

<pre><i>mlock</i>()
<i>munlock</i>()
</pre> <h3>MPR - _POSIX_MEMORY_PROTECTION - _SC_MEMORY_PROTECTION</h3>
<p>The function <i>mprotect</i>() is present.</p> <h3>MSG - _POSIX_MESSAGE_PASSING - _SC_MESSAGE_PASSING</h3>
<p>The include file <i>&lt;mqueue.h&gt;</i> is present. The following functions are present:</p>

<pre><i>mq_close</i>()
<i>mq_getattr</i>()
<i>mq_notify</i>()
<i>mq_open</i>()
<i>mq_receive</i>()
<i>mq_send</i>()
<i>mq_setattr</i>()
<i>mq_unlink</i>()
</pre> <h3>MON - _POSIX_MONOTONIC_CLOCK - _SC_MONOTONIC_CLOCK</h3>
<p><b>CLOCK_MONOTONIC</b> is supported. This option implies the <b>_POSIX_TIMERS</b> option. The following functions are affected:</p>

<pre><i>aio_suspend</i>()
<i>clock_getres</i>()
<i>clock_gettime</i>()
<i>clock_settime</i>()
<i>timer_create</i>()
</pre> <h3>--- - _POSIX_MULTI_PROCESS - _SC_MULTI_PROCESS</h3>
<p>This option has been deleted. Not in final XPG6.</p> <h3>--- - _POSIX_NO_TRUNC</h3>
<p>If this option is in effect (as it always is under POSIX.1-2001), then pathname components longer than <b>NAME_MAX</b> are not truncated, but give an error. This property may be dependent on the path prefix of the component.</p> <h3>PIO - _POSIX_PRIORITIZED_IO - _SC_PRIORITIZED_IO</h3>
<p>This option says that one can specify priorities for asynchronous I/O. This affects the functions</p>

<pre><i>aio_read</i>()
<i>aio_write</i>()
</pre> <h3>PS - _POSIX_PRIORITY_SCHEDULING - _SC_PRIORITY_SCHEDULING</h3>
<p>The include file <i>&lt;sched.h&gt;</i> is present. The following functions are present:</p>

<pre><i>sched_get_priority_max</i>()
<i>sched_get_priority_min</i>()
<i>sched_getparam</i>()
<i>sched_getscheduler</i>()
<i>sched_rr_get_interval</i>()
<i>sched_setparam</i>()
<i>sched_setscheduler</i>()
<i>sched_yield</i>()
</pre>
<p>If also <b>_POSIX_SPAWN</b> is in effect, then the following functions are present:</p>

<pre><i>posix_spawnattr_getschedparam</i>()
<i>posix_spawnattr_getschedpolicy</i>()
<i>posix_spawnattr_setschedparam</i>()
<i>posix_spawnattr_setschedpolicy</i>()
</pre> <h3>RS - _POSIX_RAW_SOCKETS</h3>
<p>Raw sockets are supported. The following functions are affected:</p>

<pre><i>getsockopt</i>()
<i>setsockopt</i>()
</pre> <h3>--- - _POSIX_READER_WRITER_LOCKS - _SC_READER_WRITER_LOCKS</h3>
<p>This option implies the <b>_POSIX_THREADS</b> option. Conversely, under POSIX.1-2001 the <b>_POSIX_THREADS</b> option implies this option.</p>
<p>The following functions are present:</p>

<pre><i>pthread_rwlock_destroy</i>()
<i>pthread_rwlock_init</i>()
<i>pthread_rwlock_rdlock</i>()
<i>pthread_rwlock_tryrdlock</i>()
<i>pthread_rwlock_trywrlock</i>()
<i>pthread_rwlock_unlock</i>()
<i>pthread_rwlock_wrlock</i>()
<i>pthread_rwlockattr_destroy</i>()
<i>pthread_rwlockattr_init</i>()
</pre> <h3>RTS - _POSIX_REALTIME_SIGNALS - _SC_REALTIME_SIGNALS</h3>
<p>Realtime signals are supported. The following functions are present:</p>

<pre><i>sigqueue</i>()
<i>sigtimedwait</i>()
<i>sigwaitinfo</i>()
</pre> <h3>--- - _POSIX_REGEXP - _SC_REGEXP</h3>
<p>If this option is in effect (as it always is under POSIX.1-2001), then POSIX regular expressions are supported and the following functions are present:</p>

<pre><i>regcomp</i>()
<i>regerror</i>()
<i>regexec</i>()
<i>regfree</i>()
</pre> <h3>--- - _POSIX_SAVED_IDS - _SC_SAVED_IDS</h3>
<p>If this option is in effect (as it always is under POSIX.1-2001), then a process has a saved set-user-ID and a saved set-group-ID. The following functions are affected:</p>

<pre><i>exec</i>()
<i>kill</i>()
<i>seteuid</i>()
<i>setegid</i>()
<i>setgid</i>()
<i>setuid</i>()
</pre> <h3>SEM - _POSIX_SEMAPHORES - _SC_SEMAPHORES</h3>
<p>The include file <i>&lt;semaphore.h&gt;</i> is present. The following functions are present:</p>

<pre><i>sem_close</i>()
<i>sem_destroy</i>()
<i>sem_getvalue</i>()
<i>sem_init</i>()
<i>sem_open</i>()
<i>sem_post</i>()
<i>sem_trywait</i>()
<i>sem_unlink</i>()
<i>sem_wait</i>()
</pre> <h3>SHM - _POSIX_SHARED_MEMORY_OBJECTS - _SC_SHARED_MEMORY_OBJECTS</h3>
<p>The following functions are present:</p>

<pre><i>mmap</i>()
<i>munmap</i>()
<i>shm_open</i>()
<i>shm_unlink</i>()
</pre> <h3>--- - _POSIX_SHELL - _SC_SHELL</h3>
<p>If this option is in effect (as it always is under POSIX.1-2001), the function <i>system</i>() is present.</p> <h3>SPN - _POSIX_SPAWN - _SC_SPAWN</h3>
<p>This option describes support for process creation in a context where it is difficult or impossible to use <i>fork</i>(), for example, because no MMU is present.</p>
<p>If <b>_POSIX_SPAWN</b> is in effect, then the include file <i>&lt;spawn.h&gt;</i> and the following functions are present:</p>

<pre><i>posix_spawn</i>()
<i>posix_spawn_file_actions_addclose</i>()
<i>posix_spawn_file_actions_adddup2</i>()
<i>posix_spawn_file_actions_addopen</i>()
<i>posix_spawn_file_actions_destroy</i>()
<i>posix_spawn_file_actions_init</i>()
<i>posix_spawnattr_destroy</i>()
<i>posix_spawnattr_getsigdefault</i>()
<i>posix_spawnattr_getflags</i>()
<i>posix_spawnattr_getpgroup</i>()
<i>posix_spawnattr_getsigmask</i>()
<i>posix_spawnattr_init</i>()
<i>posix_spawnattr_setsigdefault</i>()
<i>posix_spawnattr_setflags</i>()
<i>posix_spawnattr_setpgroup</i>()
<i>posix_spawnattr_setsigmask</i>()
<i>posix_spawnp</i>()
</pre>
<p>If also <b>_POSIX_PRIORITY_SCHEDULING</b> is in effect, then the following functions are present:</p>

<pre><i>posix_spawnattr_getschedparam</i>()
<i>posix_spawnattr_getschedpolicy</i>()
<i>posix_spawnattr_setschedparam</i>()
<i>posix_spawnattr_setschedpolicy</i>()
</pre> <h3>SPI - _POSIX_SPIN_LOCKS - _SC_SPIN_LOCKS</h3>
<p>This option implies the <b>_POSIX_THREADS</b> and <b>_POSIX_THREAD_SAFE_FUNCTIONS</b> options. The following functions are present:</p>

<pre><i>pthread_spin_destroy</i>()
<i>pthread_spin_init</i>()
<i>pthread_spin_lock</i>()
<i>pthread_spin_trylock</i>()
<i>pthread_spin_unlock</i>()
</pre> <h3>SS - _POSIX_SPORADIC_SERVER - _SC_SPORADIC_SERVER</h3>
<p>The scheduling policy <b>SCHED_SPORADIC</b> is supported. This option implies the <b>_POSIX_PRIORITY_SCHEDULING</b> option. The following functions are affected:</p>

<pre><i>sched_setparam</i>()
<i>sched_setscheduler</i>()
</pre> <h3>SIO - _POSIX_SYNCHRONIZED_IO - _SC_SYNCHRONIZED_IO</h3>
<p>The following functions are affected:</p>

<pre><i>open</i>()
<i>msync</i>()
<i>fsync</i>()
<i>fdatasync</i>()
</pre> <h3>TSA - _POSIX_THREAD_ATTR_STACKADDR - _SC_THREAD_ATTR_STACKADDR</h3>
<p>The following functions are affected:</p>

<pre><i>pthread_attr_getstack</i>()
<i>pthread_attr_getstackaddr</i>()
<i>pthread_attr_setstack</i>()
<i>pthread_attr_setstackaddr</i>()
</pre> <h3>TSS - _POSIX_THREAD_ATTR_STACKSIZE - _SC_THREAD_ATTR_STACKSIZE</h3>
<p>The following functions are affected:</p>

<pre><i>pthread_attr_getstack</i>()
<i>pthread_attr_getstacksize</i>()
<i>pthread_attr_setstack</i>()
<i>pthread_attr_setstacksize</i>()
</pre> <h3>TCT - _POSIX_THREAD_CPUTIME - _SC_THREAD_CPUTIME</h3>
<p>The clockID CLOCK_THREAD_CPUTIME_ID is supported. This option implies the <b>_POSIX_TIMERS</b> option. The following functions are affected:</p>

<pre><i>pthread_getcpuclockid</i>()
<i>clock_getres</i>()
<i>clock_gettime</i>()
<i>clock_settime</i>()
<i>timer_create</i>()
</pre> <h3>TPI - _POSIX_THREAD_PRIO_INHERIT - _SC_THREAD_PRIO_INHERIT</h3>
<p>The following functions are affected:</p>

<pre><i>pthread_mutexattr_getprotocol</i>()
<i>pthread_mutexattr_setprotocol</i>()
</pre> <h3>TPP - _POSIX_THREAD_PRIO_PROTECT - _SC_THREAD_PRIO_PROTECT</h3>
<p>The following functions are affected:</p>

<pre><i>pthread_mutex_getprioceiling</i>()
<i>pthread_mutex_setprioceiling</i>()
<i>pthread_mutexattr_getprioceiling</i>()
<i>pthread_mutexattr_getprotocol</i>()
<i>pthread_mutexattr_setprioceiling</i>()
<i>pthread_mutexattr_setprotocol</i>()
</pre> <h3>TPS - _POSIX_THREAD_PRIORITY_SCHEDULING - _SC_THREAD_PRIORITY_SCHEDULING</h3>
<p>If this option is in effect, the different threads inside a process can run with different priorities and/or different schedulers. The following functions are affected:</p>

<pre><i>pthread_attr_getinheritsched</i>()
<i>pthread_attr_getschedpolicy</i>()
<i>pthread_attr_getscope</i>()
<i>pthread_attr_setinheritsched</i>()
<i>pthread_attr_setschedpolicy</i>()
<i>pthread_attr_setscope</i>()
<i>pthread_getschedparam</i>()
<i>pthread_setschedparam</i>()
<i>pthread_setschedprio</i>()
</pre> <h3>TSH - _POSIX_THREAD_PROCESS_SHARED - _SC_THREAD_PROCESS_SHARED</h3>
<p>The following functions are affected:</p>

<pre><i>pthread_barrierattr_getpshared</i>()
<i>pthread_barrierattr_setpshared</i>()
<i>pthread_condattr_getpshared</i>()
<i>pthread_condattr_setpshared</i>()
<i>pthread_mutexattr_getpshared</i>()
<i>pthread_mutexattr_setpshared</i>()
<i>pthread_rwlockattr_getpshared</i>()
<i>pthread_rwlockattr_setpshared</i>()
</pre> <h3>TSF - _POSIX_THREAD_SAFE_FUNCTIONS - _SC_THREAD_SAFE_FUNCTIONS</h3>
<p>The following functions are affected:</p>

<pre><i>readdir_r</i>()
<i>getgrgid_r</i>()
<i>getgrnam_r</i>()
<i>getpwnam_r</i>()
<i>getpwuid_r</i>()
<i>flockfile</i>()
<i>ftrylockfile</i>()
<i>funlockfile</i>()
<i>getc_unlocked</i>()
<i>getchar_unlocked</i>()
<i>putc_unlocked</i>()
<i>putchar_unlocked</i>()
<i>rand_r</i>()
<i>strerror_r</i>()
<i>strtok_r</i>()
<i>asctime_r</i>()
<i>ctime_r</i>()
<i>gmtime_r</i>()
<i>localtime_r</i>()
</pre> <h3>TSP - _POSIX_THREAD_SPORADIC_SERVER - _SC_THREAD_SPORADIC_SERVER</h3>
<p>This option implies the <b>_POSIX_THREAD_PRIORITY_SCHEDULING</b> option. The following functions are affected:</p>

<pre><i>sched_getparam</i>()
<i>sched_setparam</i>()
<i>sched_setscheduler</i>()
</pre> <h3>THR - _POSIX_THREADS - _SC_THREADS</h3>
<p>Basic support for POSIX threads is available. The following functions are present:</p>

<pre><i>pthread_atfork</i>()
<i>pthread_attr_destroy</i>()
<i>pthread_attr_getdetachstate</i>()
<i>pthread_attr_getschedparam</i>()
<i>pthread_attr_init</i>()
<i>pthread_attr_setdetachstate</i>()
<i>pthread_attr_setschedparam</i>()
<i>pthread_cancel</i>()
<i>pthread_cleanup_push</i>()
<i>pthread_cleanup_pop</i>()
<i>pthread_cond_broadcast</i>()
<i>pthread_cond_destroy</i>()
<i>pthread_cond_init</i>()
<i>pthread_cond_signal</i>()
<i>pthread_cond_timedwait</i>()
<i>pthread_cond_wait</i>()
<i>pthread_condattr_destroy</i>()
<i>pthread_condattr_init</i>()
<i>pthread_create</i>()
<i>pthread_detach</i>()
<i>pthread_equal</i>()
<i>pthread_exit</i>()
<i>pthread_getspecific</i>()
<i>pthread_join</i>()
<i>pthread_key_create</i>()
<i>pthread_key_delete</i>()
<i>pthread_mutex_destroy</i>()
<i>pthread_mutex_init</i>()
<i>pthread_mutex_lock</i>()
<i>pthread_mutex_trylock</i>()
<i>pthread_mutex_unlock</i>()
<i>pthread_mutexattr_destroy</i>()
<i>pthread_mutexattr_init</i>()
<i>pthread_once</i>()
<i>pthread_rwlock_destroy</i>()
<i>pthread_rwlock_init</i>()
<i>pthread_rwlock_rdlock</i>()
<i>pthread_rwlock_tryrdlock</i>()
<i>pthread_rwlock_trywrlock</i>()
<i>pthread_rwlock_unlock</i>()
<i>pthread_rwlock_wrlock</i>()
<i>pthread_rwlockattr_destroy</i>()
<i>pthread_rwlockattr_init</i>()
<i>pthread_self</i>()
<i>pthread_setcancelstate</i>()
<i>pthread_setcanceltype</i>()
<i>pthread_setspecific</i>()
<i>pthread_testcancel</i>()
</pre> <h3>TMO - _POSIX_TIMEOUTS - _SC_TIMEOUTS</h3>
<p>The following functions are present:</p>

<pre><i>mq_timedreceive</i>()
<i>mq_timedsend</i>()
<i>pthread_mutex_timedlock</i>()
<i>pthread_rwlock_timedrdlock</i>()
<i>pthread_rwlock_timedwrlock</i>()
<i>sem_timedwait</i>()
<i>posix_trace_timedgetnext_event</i>()
</pre> <h3>TMR - _POSIX_TIMERS - _SC_TIMERS</h3>
<p>The following functions are present:</p>

<pre><i>clock_getres</i>()
<i>clock_gettime</i>()
<i>clock_settime</i>()
<i>nanosleep</i>()
<i>timer_create</i>()
<i>timer_delete</i>()
<i>timer_gettime</i>()
<i>timer_getoverrun</i>()
<i>timer_settime</i>()
</pre> <h3>TRC - _POSIX_TRACE - _SC_TRACE</h3>
<p>POSIX tracing is available. The following functions are present:</p>

<pre><i>posix_trace_attr_destroy</i>()
<i>posix_trace_attr_getclockres</i>()
<i>posix_trace_attr_getcreatetime</i>()
<i>posix_trace_attr_getgenversion</i>()
<i>posix_trace_attr_getmaxdatasize</i>()
<i>posix_trace_attr_getmaxsystemeventsize</i>()
<i>posix_trace_attr_getmaxusereventsize</i>()
<i>posix_trace_attr_getname</i>()
<i>posix_trace_attr_getstreamfullpolicy</i>()
<i>posix_trace_attr_getstreamsize</i>()
<i>posix_trace_attr_init</i>()
<i>posix_trace_attr_setmaxdatasize</i>()
<i>posix_trace_attr_setname</i>()
<i>posix_trace_attr_setstreamsize</i>()
<i>posix_trace_attr_setstreamfullpolicy</i>()
<i>posix_trace_clear</i>()
<i>posix_trace_create</i>()
<i>posix_trace_event</i>()
<i>posix_trace_eventid_equal</i>()
<i>posix_trace_eventid_get_name</i>()
<i>posix_trace_eventid_open</i>()
<i>posix_trace_eventtypelist_getnext_id</i>()
<i>posix_trace_eventtypelist_rewind</i>()
<i>posix_trace_flush</i>()
<i>posix_trace_get_attr</i>()
<i>posix_trace_get_status</i>()
<i>posix_trace_getnext_event</i>()
<i>posix_trace_shutdown</i>()
<i>posix_trace_start</i>()
<i>posix_trace_stop</i>()
<i>posix_trace_trygetnext_event</i>()
</pre> <h3>TEF - _POSIX_TRACE_EVENT_FILTER - _SC_TRACE_EVENT_FILTER</h3>
<p>This option implies the <b>_POSIX_TRACE</b> option. The following functions are present:</p>

<pre><i>posix_trace_eventset_add</i>()
<i>posix_trace_eventset_del</i>()
<i>posix_trace_eventset_empty</i>()
<i>posix_trace_eventset_fill</i>()
<i>posix_trace_eventset_ismember</i>()
<i>posix_trace_get_filter</i>()
<i>posix_trace_set_filter</i>()
<i>posix_trace_trid_eventid_open</i>()
</pre> <h3>TRI - _POSIX_TRACE_INHERIT - _SC_TRACE_INHERIT</h3>
<p>Tracing children of the traced process is supported. This option implies the <b>_POSIX_TRACE</b> option. The following functions are present:</p>

<pre><i>posix_trace_attr_getinherited</i>()
<i>posix_trace_attr_setinherited</i>()
</pre> <h3>TRL - _POSIX_TRACE_LOG - _SC_TRACE_LOG</h3>
<p>This option implies the <b>_POSIX_TRACE</b> option. The following functions are present:</p>

<pre><i>posix_trace_attr_getlogfullpolicy</i>()
<i>posix_trace_attr_getlogsize</i>()
<i>posix_trace_attr_setlogfullpolicy</i>()
<i>posix_trace_attr_setlogsize</i>()
<i>posix_trace_close</i>()
<i>posix_trace_create_withlog</i>()
<i>posix_trace_open</i>()
<i>posix_trace_rewind</i>()
</pre> <h3>TYM - _POSIX_TYPED_MEMORY_OBJECTS - _SC_TYPED_MEMORY_OBJECT</h3>
<p>The following functions are present:</p>

<pre><i>posix_mem_offset</i>()
<i>posix_typed_mem_get_info</i>()
<i>posix_typed_mem_open</i>()
</pre> <h3>--- - _POSIX_VDISABLE</h3>
<p>Always present (probably 0). Value to set a changeable special control character to indicate that it is disabled.</p> <h2>X/OPEN SYSTEM INTERFACE EXTENSIONS</h2> <h3>XSI - _XOPEN_CRYPT - _SC_XOPEN_CRYPT</h3>
<p>The following functions are present:</p>

<pre><i>crypt</i>()
<i>encrypt</i>()
<i>setkey</i>()</pre> <h3>XSI - _XOPEN_REALTIME - _SC_XOPEN_REALTIME</h3>
<p>This option implies the following options:</p>

<dl> 
<dt><b>_POSIX_ASYNCHRONOUS_IO</b>==<b>200112L</b></dt> 
 
<dt><b>_POSIX_FSYNC</b></dt> 
 
<dt><b>_POSIX_MAPPED_FILES</b></dt> 
 
<dt><b>_POSIX_MEMLOCK</b>==<b>200112L</b></dt> 
 
<dt><b>_POSIX_MEMLOCK_RANGE</b>==<b>200112L</b></dt> 
 
<dt><b>_POSIX_MEMORY_PROTECTION</b></dt> 
 
<dt><b>_POSIX_MESSAGE_PASSING</b>==<b>200112L</b></dt> 
 
<dt><b>_POSIX_PRIORITIZED_IO</b></dt> 
 
<dt><b>_POSIX_PRIORITY_SCHEDULING</b>==<b>200112L</b></dt> 
 
<dt><b>_POSIX_REALTIME_SIGNALS</b>==<b>200112L</b></dt> 
 
<dt><b>_POSIX_SEMAPHORES</b>==<b>200112L</b></dt> 
 
<dt><b>_POSIX_SHARED_MEMORY_OBJECTS</b>==<b>200112L</b></dt> 
 
<dt><b>_POSIX_SYNCHRONIZED_IO</b>==<b>200112L</b></dt> 
 
<dt><b>_POSIX_TIMERS</b>==<b>200112L</b></dt> 

</dl> <h3>ADV - --- - ---</h3>
<p>The Advanced Realtime option group implies that the following options are all defined to 200112L:</p>

<dl> 
<dt><b>_POSIX_ADVISORY_INFO</b></dt> 
 
<dt><b>_POSIX_CLOCK_SELECTION</b></dt> 
<dd>(implies <b>_POSIX_TIMERS</b>)</dd> 
<dt><b>_POSIX_CPUTIME</b></dt> 
<dd>(implies <b>_POSIX_TIMERS</b>)</dd> 
<dt><b>_POSIX_MONOTONIC_CLOCK</b></dt> 
<dd>(implies <b>_POSIX_TIMERS</b>)</dd> 
<dt><b>_POSIX_SPAWN</b></dt> 
 
<dt><b>_POSIX_SPORADIC_SERVER</b></dt> 
<dd>(implies <b>_POSIX_PRIORITY_SCHEDULING</b>)</dd> 
<dt><b>_POSIX_TIMEOUTS</b></dt> 
 
<dt><b>_POSIX_TYPED_MEMORY_OBJECTS</b></dt> 

</dl> <h3>XSI - _XOPEN_REALTIME_THREADS - _SC_XOPEN_REALTIME_THREADS</h3>
<p>This option implies that the following options are all defined to 200112L:</p>

<dl> 
<dt><b>_POSIX_THREAD_PRIO_INHERIT</b></dt> 
 
<dt><b>_POSIX_THREAD_PRIO_PROTECT</b></dt> 
 
<dt><b>_POSIX_THREAD_PRIORITY_SCHEDULING</b></dt> 

</dl> <h3>ADVANCED REALTIME THREADS - --- - ---</h3>
<p>This option implies that the following options are all defined to 200112L:</p>

<dl> 
<dt><b>_POSIX_BARRIERS</b></dt> 
<dd>(implies <b>_POSIX_THREADS</b>, <b>_POSIX_THREAD_SAFE_FUNCTIONS</b>)</dd> 
<dt><b>_POSIX_SPIN_LOCKS</b></dt> 
<dd>(implies <b>_POSIX_THREADS</b>, <b>_POSIX_THREAD_SAFE_FUNCTIONS</b>)</dd> 
<dt><b>_POSIX_THREAD_CPUTIME</b></dt> 
<dd>(implies <b>_POSIX_TIMERS</b>)</dd> 
<dt><b>_POSIX_THREAD_SPORADIC_SERVER</b></dt> 
<dd>(implies <b>_POSIX_THREAD_PRIORITY_SCHEDULING</b>)</dd>
</dl> <h3>TRACING - --- - ---</h3>
<p>This option implies that the following options are all defined to 200112L:</p>

<dl> 
<dt><b>_POSIX_TRACE</b></dt> 
 
<dt><b>_POSIX_TRACE_EVENT_FILTER</b></dt> 
 
<dt><b>_POSIX_TRACE_LOG</b></dt> 
 
<dt><b>_POSIX_TRACE_INHERIT</b></dt> 

</dl> <h3>STREAMS - _XOPEN_STREAMS - _SC_XOPEN_STREAMS</h3>
<p>The following functions are present:</p>

<pre><i>fattach</i>()
<i>fdetach</i>()
<i>getmsg</i>()
<i>getpmsg</i>()
<i>ioctl</i>()
<i>isastream</i>()
<i>putmsg</i>()
<i>putpmsg</i>()
</pre> <h3>XSI - _XOPEN_LEGACY - _SC_XOPEN_LEGACY</h3>
<p>Functions included in the legacy option group were previously mandatory, but are now optional in this version. The following functions are present:</p>

<pre><i>bcmp</i>()
<i>bcopy</i>()
<i>bzero</i>()
<i>ecvt</i>()
<i>fcvt</i>()
<i>ftime</i>()
<i>gcvt</i>()
<i>getwd</i>()
<i>index</i>()
<i>mktemp</i>()
<i>rindex</i>()
<i>utimes</i>()
<i>wcswcs</i>()
</pre> <h3>XSI - _XOPEN_UNIX - _SC_XOPEN_UNIX</h3>
<p>The following functions are present:</p>

<pre><i>mmap</i>()
<i>munmap</i>()
<i>msync</i>()
</pre>
<p>This option implies the following options:</p>

<dl> 
<dt><b>_POSIX_FSYNC</b></dt> 
 
<dt><b>_POSIX_MAPPED_FILES</b></dt> 
 
<dt><b>_POSIX_MEMORY_PROTECTION</b></dt> 
 
<dt><b>_POSIX_THREAD_ATTR_STACKADDR</b></dt> 
 
<dt><b>_POSIX_THREAD_ATTR_STACKSIZE</b></dt> 
 
<dt><b>_POSIX_THREAD_PROCESS_SHARED</b></dt> 
 
<dt><b>_POSIX_THREAD_SAFE_FUNCTIONS</b></dt> 
 
<dt><b>_POSIX_THREADS</b></dt> 

</dl>
<p>This option may imply the following options from the XSI option groups:</p>

<dl> 
<dt>Encryption (<b>_XOPEN_CRYPT</b>)</dt> 
 
<dt>Realtime (<b>_XOPEN_REALTIME</b>)</dt> 
 
<dt>Advanced Realtime (<b>ADB</b>)</dt> 
 
<dt>Realtime Threads (<b>_XOPEN_REALTIME_THREADS</b>)</dt> 
 
<dt>Advanced Realtime Threads (<b>ADVANCED REALTIME THREADS</b>)</dt> 
 
<dt>Tracing (<b>TRACING</b>)</dt> 
 
<dt>XSI Streams (<b>STREAMS</b>)</dt> 
 
<dt>Legacy (<b>_XOPEN_LEGACY</b>)</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3), <b><a href="/docs/linux/man/7-standards/">standards</a></b>(7)</p>
