---
title: "EV::libev(3)"
name: "ev-libev"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ev-libev/"
description: "libev – a high performance full-featured event loop written in C"
---

<p>libev – a high performance full-featured event loop written in C</p> <h2>SYNOPSIS</h2>
<pre><code>   #include &lt;ev.h&gt;</code></pre><h3>EXAMPLE PROGRAM</h3><pre><code>   // a single header file is required
   #include &lt;ev.h&gt;
   #include &lt;stdio.h&gt; // for puts
   // every watcher type has its own typedef'd struct
   // with the name ev_TYPE
   ev_io stdin_watcher;
   ev_timer timeout_watcher;
   // all watcher callbacks have a similar signature
   // this callback is called when data is readable on stdin
   static void
   stdin_cb (EV_P_ ev_io *w, int revents)
   {
     puts ("stdin ready");
     // for one-shot events, one must manually stop the watcher
     // with its corresponding stop function.
     ev_io_stop (EV_A_ w);
     // this causes all nested ev_run's to stop iterating
     ev_break (EV_A_ EVBREAK_ALL);
   }
   // another callback, this time for a time-out
   static void
   timeout_cb (EV_P_ ev_timer *w, int revents)
   {
     puts ("timeout");
     // this causes the innermost ev_run to stop iterating
     ev_break (EV_A_ EVBREAK_ONE);
   }
   int
   main (void)
   {
     // use the default event loop unless you have special needs
     struct ev_loop *loop = EV_DEFAULT;
     // initialise an io watcher, then start it
     // this one will watch for stdin to become readable
     ev_io_init (&amp;stdin_watcher, stdin_cb, /*STDIN_FILENO*/ 0, EV_READ);
     ev_io_start (loop, &amp;stdin_watcher);
     // initialise a timer watcher, then start it
     // simple non-repeating 5.5 second timeout
     ev_timer_init (&amp;timeout_watcher, timeout_cb, 5.5, 0.);
     ev_timer_start (loop, &amp;timeout_watcher);
     // now wait for events to arrive
     ev_run (loop, 0);
     // break was called, so exit
     return 0;
   }</code></pre><h2>ABOUT THIS DOCUMENT</h2>
<p>This document documents the libev software package.</p>
<p>The newest version of this document is also available as an html-formatted web page you might find easier to navigate when reading it for the first time: &lt;http://pod.tst.eu/http://cvs.schmorp.de/libev/ev.pod&gt;.</p>
<p>While this document tries to be as complete as possible in documenting libev, its usage and the rationale behind its design, it is not a tutorial on event-based programming, nor will it introduce event-based programming with libev.</p>
<p>Familiarity with event based programming techniques in general is assumed throughout this document.</p> <h2>WHAT TO READ WHEN IN A HURRY</h2>
<p>This manual tries to be very detailed, but unfortunately, this also makes it very long. If you just want to know the basics of libev, I suggest reading &quot;ANATOMY OF A WATCHER&quot;, then the &quot;EXAMPLE PROGRAM&quot; above and look up the missing functions in &quot;GLOBAL FUNCTIONS&quot; and the &quot;ev_io&quot; and &quot;ev_timer&quot; sections in &quot;WATCHER TYPES&quot;.</p> <h2>ABOUT LIBEV</h2>
<p>Libev is an event loop: you register interest in certain events (such as a file descriptor being readable or a timeout occurring), and it will manage these event sources and provide your program with events.</p>
<p>To do this, it must take more or less complete control over your process (or thread) by executing the <i>event loop</i> handler, and will then communicate events via a callback mechanism.</p>
<p>You register interest in certain events by registering so-called <i>event</i> <i>watchers</i>, which are relatively small C structures you initialise with the details of the event, and then hand it over to libev by <i>starting</i> the watcher.</p> <h3>FEATURES</h3>
<p>Libev supports &quot;select&quot;, &quot;poll&quot;, the Linux-specific aio and &quot;epoll&quot; interfaces, the BSD-specific &quot;kqueue&quot; and the Solaris-specific event port mechanisms for file descriptor events (&quot;ev_io&quot;), the Linux &quot;inotify&quot; interface (for &quot;ev_stat&quot;), Linux eventfd/signalfd (for faster and cleaner inter-thread wakeup (&quot;ev_async&quot;)/signal handling (&quot;ev_signal&quot;)) relative timers (&quot;ev_timer&quot;), absolute timers with customised rescheduling (&quot;ev_periodic&quot;), synchronous signals (&quot;ev_signal&quot;), process status change events (&quot;ev_child&quot;), and event watchers dealing with the event loop mechanism itself (&quot;ev_idle&quot;, &quot;ev_embed&quot;, &quot;ev_prepare&quot; and &quot;ev_check&quot; watchers) as well as file watchers (&quot;ev_stat&quot;) and even limited support for fork events (&quot;ev_fork&quot;).</p>
<p>It also is quite fast (see this benchmark &lt;http://libev.schmorp.de/bench.html&gt; comparing it to libevent for example).</p> <h3>CONVENTIONS</h3>
<p>Libev is very configurable. In this manual the default (and most common) configuration will be described, which supports multiple event loops. For more info about various configuration options please have a look at <b>EMBED</b> section in this manual. If libev was configured without support for multiple event loops, then all functions taking an initial argument of name &quot;loop&quot; (which is always of type &quot;struct ev_loop *&quot;) will not have this argument.</p> <h3>TIME REPRESENTATION</h3>
<p>Libev represents time as a single floating point number, representing the (fractional) number of seconds since the (POSIX) epoch (in practice somewhere near the beginning of 1970, details are complicated, don't ask). This type is called &quot;ev_tstamp&quot;, which is what you should use too. It usually aliases to the &quot;double&quot; type in C. When you need to do any calculations on it, you should treat it as some floating point value.</p>
<p>Unlike the name component &quot;stamp&quot; might indicate, it is also used for time differences (e.g. delays) throughout libev.</p> <h2>ERROR HANDLING</h2>
<p>Libev knows three classes of errors: operating system errors, usage errors and internal errors (bugs).</p>
<p>When libev catches an operating system error it cannot handle (for example a system call indicating a condition libev cannot fix), it calls the callback set via &quot;ev_set_syserr_cb&quot;, which is supposed to fix the problem or abort. The default is to print a diagnostic message and to call &quot;abort ()&quot;.</p>
<p>When libev detects a usage error such as a negative timer interval, then it will print a diagnostic message and abort (via the &quot;assert&quot; mechanism, so &quot;NDEBUG&quot; will disable this checking): these are programming errors in the libev caller and need to be fixed there.</p>
<p>Via the &quot;EV_FREQUENT&quot; macro you can compile in and/or enable extensive consistency checking code inside libev that can be used to check for internal inconsistencies, suually caused by application bugs.</p>
<p>Libev also has a few internal error-checking &quot;assert&quot;ions. These do not trigger under normal circumstances, as they indicate either a bug in libev or worse.</p> <h2>GLOBAL FUNCTIONS</h2>
<p>These functions can be called anytime, even before initialising the library in any way.</p>
<dl> 
<dt>ev_tstamp ev_time ()</dt> 
<dd>Returns the current time as libev would use it. Please note that the &quot;ev_now&quot; function is usually faster and also often returns the timestamp you actually want to know. Also interesting is the combination of &quot;ev_now_update&quot; and &quot;ev_now&quot;.</dd> 
<dt>ev_sleep (ev_tstamp interval)</dt> 
<dd>Sleep for the given interval: The current thread will be blocked until either it is interrupted or the given time interval has passed (approximately - it might return a bit earlier even if not interrupted). Returns immediately if &quot;interval &lt;= 0&quot;. <p>Basically this is a sub-second-resolution &quot;sleep ()&quot;.</p> <p>The range of the &quot;interval&quot; is limited - libev only guarantees to work with sleep times of up to one day (&quot;interval &lt;= 86400&quot;).</p> </dd> 
<dt>int ev_version_major ()</dt> 
 
<dt>int ev_version_minor ()</dt> 
<dd>You can find out the major and minor ABI version numbers of the library you linked against by calling the functions &quot;ev_version_major&quot; and &quot;ev_version_minor&quot;. If you want, you can compare against the global symbols &quot;EV_VERSION_MAJOR&quot; and &quot;EV_VERSION_MINOR&quot;, which specify the version of the library your program was compiled against. <p>These version numbers refer to the ABI version of the library, not the release version.</p> <p>Usually, it's a good idea to terminate if the major versions mismatch, as this indicates an incompatible change. Minor versions are usually compatible to older versions, so a larger minor version alone is usually not a problem.</p> <p>Example: Make sure we haven't accidentally been linked against the wrong version (note, however, that this will not detect other ABI mismatches, such as LFS or reentrancy).</p>  <pre>   assert ((&quot;libev version mismatch&quot;,
            ev_version_major () == EV_VERSION_MAJOR
            &amp;&amp; ev_version_minor () &gt;= EV_VERSION_MINOR));
    </pre> </dd> 
<dt>unsigned int ev_supported_backends ()</dt> 
<dd>Return the set of all backends (i.e. their corresponding &quot;EV_BACKEND_*&quot; value) compiled into this binary of libev (independent of their availability on the system you are running on). See &quot;ev_default_loop&quot; for a description of the set values. <p>Example: make sure we have the epoll method, because yeah this is cool and a must have and can we have a torrent of it please!!!11</p>  <pre>   assert ((&quot;sorry, no epoll, no sex&quot;,
            ev_supported_backends () &amp; EVBACKEND_EPOLL));
    </pre> </dd> 
<dt>unsigned int ev_recommended_backends ()</dt> 
<dd>Return the set of all backends compiled into this binary of libev and also recommended for this platform, meaning it will work for most file descriptor types. This set is often smaller than the one returned by &quot;ev_supported_backends&quot;, as for example kqueue is broken on most BSDs and will not be auto-detected unless you explicitly request it (assuming you know what you are doing). This is the set of backends that libev will probe for if you specify no backends explicitly.</dd> 
<dt>unsigned int ev_embeddable_backends ()</dt> 
<dd>Returns the set of backends that are embeddable in other event loops. This value is platform-specific but can include backends not available on the current system. To find which embeddable backends might be supported on the current system, you would need to look at &quot;ev_embeddable_backends () &amp; ev_supported_backends ()&quot;, likewise for recommended ones. <p>See the description of &quot;ev_embed&quot; watchers for more info.</p> </dd> 
<dt>ev_set_allocator (void *(*cb)(void *ptr, long size) throw ())</dt> 
<dd>Sets the allocation function to use (the prototype is similar - the semantics are identical to the &quot;realloc&quot; C89/SuS/POSIX function). It is used to allocate and free memory (no surprises here). If it returns zero when memory needs to be allocated (&quot;size != 0&quot;), the library might abort or take some potentially destructive action. <p>Since some systems (at least OpenBSD and Darwin) fail to implement correct &quot;realloc&quot; semantics, libev will use a wrapper around the system &quot;realloc&quot; and &quot;free&quot; functions by default.</p> <p>You could override this function in high-availability programs to, say, free some memory if it cannot allocate memory, to use a special allocator, or even to sleep a while and retry until some memory is available.</p> <p>Example: The following is the &quot;realloc&quot; function that libev itself uses which should work with &quot;realloc&quot; and &quot;free&quot; functions of all kinds and is probably a good basis for your own implementation.</p>  <pre>   static void *
   ev_realloc_emul (void *ptr, long size) EV_NOEXCEPT
   {
     if (size)
       return realloc (ptr, size);
     free (ptr);
     return 0;
   }
    </pre> <p>Example: Replace the libev allocator with one that waits a bit and then retries.</p>  <pre>   static void *
   persistent_realloc (void *ptr, size_t size)
   {
     if (!size)
       {
         free (ptr);
         return 0;
       }
     for (;;)
       {
         void *newptr = realloc (ptr, size);
         if (newptr)
           return newptr;
         sleep (60);
       }
   }
   ...
   ev_set_allocator (persistent_realloc);
    </pre> </dd> 
<dt>ev_set_syserr_cb (void (*cb)(const char *msg) throw ())</dt> 
<dd>Set the callback function to call on a retryable system call error (such as failed select, poll, epoll_wait). The message is a printable string indicating the system call or subsystem causing the problem. If this callback is set, then libev will expect it to remedy the situation, no matter what, when it returns. That is, libev will generally retry the requested operation, or, if the condition doesn't go away, do bad stuff (such as abort). <p>Example: This is basically the same thing that libev does internally, too.</p>  <pre>   static void
   fatal_error (const char *msg)
   {
     perror (msg);
     abort ();
   }
   ...
   ev_set_syserr_cb (fatal_error);
    </pre> </dd> 
<dt>ev_feed_signal (int signum)</dt> 
<dd>This function can be used to &quot;simulate&quot; a signal receive. It is completely safe to call this function at any time, from any context, including signal handlers or random threads. <p>Its main use is to customise signal handling in your process, especially in the presence of threads. For example, you could block signals by default in all threads (and specifying &quot;EVFLAG_NOSIGMASK&quot; when creating any loops), and in one thread, use &quot;sigwait&quot; or any other mechanism to wait for signals, then &quot;deliver&quot; them to libev by calling &quot;ev_feed_signal&quot;.</p> </dd>
</dl> <h2>FUNCTIONS CONTROLLING EVENT LOOPS</h2>
<p>An event loop is described by a &quot;struct ev_loop *&quot; (the &quot;struct&quot; is <i>not</i> optional in this case unless libev 3 compatibility is disabled, as libev 3 had an &quot;ev_loop&quot; function colliding with the struct name).</p>
<p>The library knows two types of such loops, the <i>default</i> loop, which supports child process events, and dynamically created event loops which do not.</p>
<dl> 
<dt>struct ev_loop *ev_default_loop (unsigned int flags)</dt> 
<dd>This returns the &quot;default&quot; event loop object, which is what you should normally use when you just need &quot;the event loop&quot;. Event loop objects and the &quot;flags&quot; parameter are described in more detail in the entry for &quot;ev_loop_new&quot;. <p>If the default loop is already initialised then this function simply returns it (and ignores the flags. If that is troubling you, check &quot;ev_backend ()&quot; afterwards). Otherwise it will create it with the given flags, which should almost always be 0, unless the caller is also the one calling &quot;ev_run&quot; or otherwise qualifies as &quot;the main program&quot;.</p> <p>If you don't know what event loop to use, use the one returned from this function (or via the &quot;EV_DEFAULT&quot; macro).</p> <p>Note that this function is <i>not</i> thread-safe, so if you want to use it from multiple threads, you have to employ some kind of mutex (note also that this case is unlikely, as loops cannot be shared easily between threads anyway).</p> <p>The default loop is the only loop that can handle &quot;ev_child&quot; watchers, and to do this, it always registers a handler for &quot;SIGCHLD&quot;. If this is a problem for your application you can either create a dynamic loop with &quot;ev_loop_new&quot; which doesn't do that, or you can simply overwrite the &quot;SIGCHLD&quot; signal handler <i>after</i> calling &quot;ev_default_init&quot;.</p> <p>Example: This is the most typical usage.</p>  <pre>   if (!ev_default_loop (0))
     fatal (&quot;could not initialise libev, bad $LIBEV_FLAGS in environment?&quot;);
    </pre> <p>Example: Restrict libev to the select and poll backends, and do not allow environment settings to be taken into account:</p>  <pre>   ev_default_loop (EVBACKEND_POLL | EVBACKEND_SELECT | EVFLAG_NOENV);
    </pre> </dd> 
<dt>struct ev_loop *ev_loop_new (unsigned int flags)</dt> 
<dd>This will create and initialise a new event loop object. If the loop could not be initialised, returns false. <p>This function is thread-safe, and one common way to use libev with threads is indeed to create one loop per thread, and using the default loop in the &quot;main&quot; or &quot;initial&quot; thread.</p> <p>The flags argument can be used to specify special behaviour or specific backends to use, and is usually specified as 0 (or &quot;EVFLAG_AUTO&quot;).</p> <p>The following flags are supported:</p> </dd>
</dl> <dl> 
<dt>&quot;EVFLAG_AUTO&quot;</dt> 
<dd>The default flags value. Use this if you have no clue (it's the right thing, believe me).</dd> 
<dt>&quot;EVFLAG_NOENV&quot;</dt> 
<dd>If this flag bit is or'ed into the flag value (or the program runs setuid or setgid) then libev will <i>not</i> look at the environment variable &quot;LIBEV_FLAGS&quot;. Otherwise (the default), this environment variable will override the flags completely if it is found in the environment. This is useful to try out specific backends to test their performance, to work around bugs, or to make libev threadsafe (accessing environment variables cannot be done in a threadsafe way, but usually it works if no other thread modifies them).</dd> 
<dt>&quot;EVFLAG_FORKCHECK&quot;</dt> 
<dd>Instead of calling &quot;ev_loop_fork&quot; manually after a fork, you can also make libev check for a fork in each iteration by enabling this flag. <p>This works by calling &quot;getpid ()&quot; on every iteration of the loop, and thus this might slow down your event loop if you do a lot of loop iterations and little real work, but is usually not noticeable (on my GNU/Linux system for example, &quot;getpid&quot; is actually a simple 5-insn sequence without a system call and thus <i>very</i> fast, but my GNU/Linux system also has &quot;pthread_atfork&quot; which is even faster). (Update: glibc versions 2.25 apparently removed the &quot;getpid&quot; optimisation again).</p> <p>The big advantage of this flag is that you can forget about fork (and forget about forgetting to tell libev about forking, although you still have to ignore &quot;SIGPIPE&quot;) when you use this flag.</p> <p>This flag setting cannot be overridden or specified in the &quot;LIBEV_FLAGS&quot; environment variable.</p> </dd> 
<dt>&quot;EVFLAG_NOINOTIFY&quot;</dt> 
<dd>When this flag is specified, then libev will not attempt to use the <i>inotify</i> API for its &quot;ev_stat&quot; watchers. Apart from debugging and testing, this flag can be useful to conserve inotify file descriptors, as otherwise each loop using &quot;ev_stat&quot; watchers consumes one inotify handle.</dd> 
<dt>&quot;EVFLAG_SIGNALFD&quot;</dt> 
<dd>When this flag is specified, then libev will attempt to use the <i>signalfd</i> API for its &quot;ev_signal&quot; (and &quot;ev_child&quot;) watchers. This API delivers signals synchronously, which makes it both faster and might make it possible to get the queued signal data. It can also simplify signal handling with threads, as long as you properly block signals in your threads that are not interested in handling them. <p>Signalfd will not be used by default as this changes your signal mask, and there are a lot of shoddy libraries and programs (glib's threadpool for example) that can't properly initialise their signal masks.</p> </dd> 
<dt>&quot;EVFLAG_NOSIGMASK&quot;</dt> 
<dd>When this flag is specified, then libev will avoid to modify the signal mask. Specifically, this means you have to make sure signals are unblocked when you want to receive them. <p>This behaviour is useful when you want to do your own signal handling, or want to handle signals only in specific threads and want to avoid libev unblocking the signals.</p> <p>It's also required by POSIX in a threaded program, as libev calls &quot;sigprocmask&quot;, whose behaviour is officially unspecified.</p> </dd> 
<dt>&quot;EVFLAG_NOTIMERFD&quot;</dt> 
<dd>When this flag is specified, the libev will avoid using a &quot;timerfd&quot; to detect time jumps. It will still be able to detect time jumps, but takes longer and has a lower accuracy in doing so, but saves a file descriptor per loop. <p>The current implementation only tries to use a &quot;timerfd&quot; when the first &quot;ev_periodic&quot; watcher is started and falls back on other methods if it cannot be created, but this behaviour might change in the future.</p> </dd> 
<dt>&quot;EVBACKEND_SELECT&quot; (value 1, portable select backend)</dt> 
<dd>This is your standard <b><a href="/docs/linux/man/2-select/">select</a></b>(2) backend. Not <i>completely</i> standard, as libev tries to roll its own fd_set with no limits on the number of fds, but if that fails, expect a fairly low limit on the number of fds when using this backend. It doesn't scale too well (O(highest_fd)), but its usually the fastest backend for a low number of (low-numbered :) fds. <p>To get good performance out of this backend you need a high amount of parallelism (most of the file descriptors should be busy). If you are writing a server, you should &quot;accept ()&quot; in a loop to accept as many connections as possible during one iteration. You might also want to have a look at &quot;ev_set_io_collect_interval ()&quot; to increase the amount of readiness notifications you get per iteration.</p> <p>This backend maps &quot;EV_READ&quot; to the &quot;readfds&quot; set and &quot;EV_WRITE&quot; to the &quot;writefds&quot; set (and to work around Microsoft Windows bugs, also onto the &quot;exceptfds&quot; set on that platform).</p> </dd> 
<dt>&quot;EVBACKEND_POLL&quot; (value 2, poll backend, available everywhere except on windows)</dt> 
<dd>And this is your standard <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) backend. It's more complicated than select, but handles sparse fds better and has no artificial limit on the number of fds you can use (except it will slow down considerably with a lot of inactive fds). It scales similarly to select, i.e. O(total_fds). See the entry for &quot;EVBACKEND_SELECT&quot;, above, for performance tips. <p>This backend maps &quot;EV_READ&quot; to &quot;POLLIN | POLLERR | POLLHUP&quot;, and &quot;EV_WRITE&quot; to &quot;POLLOUT | POLLERR | POLLHUP&quot;.</p> </dd> 
<dt>&quot;EVBACKEND_EPOLL&quot; (value 4, Linux)</dt> 
<dd>Use the Linux-specific <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7) interface (for both pre- and post-2.6.9 kernels). <p>For few fds, this backend is a bit little slower than poll and select, but it scales phenomenally better. While poll and select usually scale like O(total_fds) where total_fds is the total number of fds (or the highest fd), epoll scales either O(1) or O(active_fds).</p> <p>The epoll mechanism deserves honorable mention as the most misdesigned of the more advanced event mechanisms: mere annoyances include silently dropping file descriptors, requiring a system call per change per file descriptor (and unnecessary guessing of parameters), problems with dup, returning before the timeout value, resulting in additional iterations (and only giving 5ms accuracy while select on the same platform gives 0.1ms) and so on. The biggest issue is fork races, however - if a program forks then <i>both</i> parent and child process have to recreate the epoll set, which can take considerable time (one syscall per file descriptor) and is of course hard to detect.</p> <p>Epoll is also notoriously buggy - embedding epoll fds <i>should</i> work, but of course <i>doesn't</i>, and epoll just loves to report events for totally <i>different</i> file descriptors (even already closed ones, so one cannot even remove them from the set) than registered in the set (especially on SMP systems). Libev tries to counter these spurious notifications by employing an additional generation counter and comparing that against the events to filter out spurious ones, recreating the set when required. Epoll also erroneously rounds down timeouts, but gives you no way to know when and by how much, so sometimes you have to busy-wait because epoll returns immediately despite a nonzero timeout. And last not least, it also refuses to work with some file descriptors which work perfectly fine with &quot;select&quot; (files, many character devices...).</p> <p>Epoll is truly the train wreck among event poll mechanisms, a frankenpoll, cobbled together in a hurry, no thought to design or interaction with others. Oh, the pain, will it ever stop...</p> <p>While stopping, setting and starting an I/O watcher in the same iteration will result in some caching, there is still a system call per such incident (because the same <i>file descriptor</i> could point to a different <i>file description</i> now), so its best to avoid that. Also, &quot;dup ()&quot;'ed file descriptors might not work very well if you register events for both file descriptors.</p> <p>Best performance from this backend is achieved by not unregistering all watchers for a file descriptor until it has been closed, if possible, i.e. keep at least one watcher active per fd at all times. Stopping and starting a watcher (without re-setting it) also usually doesn't cause extra overhead. A fork can both result in spurious notifications as well as in libev having to destroy and recreate the epoll object, which can take considerable time and thus should be avoided.</p> <p>All this means that, in practice, &quot;EVBACKEND_SELECT&quot; can be as fast or faster than epoll for maybe up to a hundred file descriptors, depending on the usage. So sad.</p> <p>While nominally embeddable in other event loops, this feature is broken in a lot of kernel revisions, but probably(!) works in current versions.</p> <p>This backend maps &quot;EV_READ&quot; and &quot;EV_WRITE&quot; in the same way as &quot;EVBACKEND_POLL&quot;.</p> </dd> 
<dt>&quot;EVBACKEND_IOURING&quot; (value 128, linux)</dt> 
<dd>Use the linux-specific io_uring backend. It offers an enourmous amount of features other than just I/O events, but suffers from an extreme feature-first, correctness-later approach, and is slower than epoll, so it is not used by default. <p>One important misdesign is that when sleeping in io_uring, the kernel wrongly counts that as disk I/O wait, keeping loadavg and a cpu core &quot;virtually&quot; busy, even if nothing actually waits for disk or uses CPU.</p> <p>If your application forks frequently, then this backend might be faster, as setting it up again after a fork is far more efficient with this backend, and it also doesn't suffer from the epoll design flaw of receiving events for closed file descriptors.</p> </dd> 
<dt>&quot;EVBACKEND_LINUXAIO&quot; (value 64, Linux)</dt> 
<dd>Use the Linux-specific Linux AIO (<i>not</i> <a href="/docs/linux/man/7-aio/">aio</a>(7) but <a href="/docs/linux/man/2-io_submit/">io_submit</a>(2)) event interface available in post-4.18 kernels (but libev only tries to use it in 4.19+). <p>This is another Linux train wreck of an event interface.</p> <p>If this backend works for you (as of this writing, it was very experimental), it is the best event interface available on Linux and might be well worth enabling it - if it isn't available in your kernel this will be detected and this backend will be skipped.</p> <p>This backend can batch oneshot requests and supports a user-space ring buffer to receive events. It also doesn't suffer from most of the design problems of epoll (such as not being able to remove event sources from the epoll set), and generally sounds too good to be true. Because, this being the Linux kernel, of course it suffers from a whole new set of limitations, forcing you to fall back to epoll, inheriting all its design issues.</p> <p>For one, it is not easily embeddable (but probably could be done using an event fd at some extra overhead). It also is subject to a system wide limit that can be configured in <i>/proc/sys/fs/aio-max-nr</i>. If no AIO requests are left, this backend will be skipped during initialisation, and will switch to epoll when the loop is active.</p> <p>Most problematic in practice, however, is that not all file descriptors work with it. For example, in Linux 5.1, TCP sockets, pipes, event fds, files, <i>/dev/null</i> and many others are supported, but ttys do not work properly (a known bug that the kernel developers don't care about, see &lt;https://lore.kernel.org/patchwork/patch/1047453/&gt;), so this is not (yet?) a generic event polling interface.</p> <p>Overall, it seems the Linux developers just don't want it to have a generic event handling mechanism other than &quot;select&quot; or &quot;poll&quot;.</p> <p>To work around all these problem, the current version of libev uses its epoll backend as a fallback for file descriptor types that do not work. Or falls back completely to epoll if the kernel acts up.</p> <p>This backend maps &quot;EV_READ&quot; and &quot;EV_WRITE&quot; in the same way as &quot;EVBACKEND_POLL&quot;.</p> </dd> 
<dt>&quot;EVBACKEND_KQUEUE&quot; (value 8, most BSD clones)</dt> 
<dd>Kqueue deserves special mention, as at the time this backend was implemented, it was broken on all BSDs except NetBSD (usually it doesn't work reliably with anything but sockets and pipes, except on Darwin, where of course it's completely useless). Unlike epoll, however, whose brokenness is by design, these kqueue bugs can be (and mostly have been) fixed without API changes to existing programs. For this reason it's not being &quot;auto-detected&quot; on all platforms unless you explicitly specify it in the flags (i.e. using &quot;EVBACKEND_KQUEUE&quot;) or libev was compiled on a known-to-be-good (-enough) system like NetBSD. <p>You still can embed kqueue into a normal poll or select backend and use it only for sockets (after having made sure that sockets work with kqueue on the target platform). See &quot;ev_embed&quot; watchers for more info.</p> <p>It scales in the same way as the epoll backend, but the interface to the kernel is more efficient (which says nothing about its actual speed, of course). While stopping, setting and starting an I/O watcher does never cause an extra system call as with &quot;EVBACKEND_EPOLL&quot;, it still adds up to two event changes per incident. Support for &quot;fork ()&quot; is very bad (you might have to leak fds on fork, but it's more sane than epoll) and it drops fds silently in similarly hard-to-detect cases.</p> <p>This backend usually performs well under most conditions.</p> <p>While nominally embeddable in other event loops, this doesn't work everywhere, so you might need to test for this. And since it is broken almost everywhere, you should only use it when you have a lot of sockets (for which it usually works), by embedding it into another event loop (e.g. &quot;EVBACKEND_SELECT&quot; or &quot;EVBACKEND_POLL&quot; (but &quot;poll&quot; is of course also broken on OS X)) and, did I mention it, using it only for sockets.</p> <p>This backend maps &quot;EV_READ&quot; into an &quot;EVFILT_READ&quot; kevent with &quot;NOTE_EOF&quot;, and &quot;EV_WRITE&quot; into an &quot;EVFILT_WRITE&quot; kevent with &quot;NOTE_EOF&quot;.</p> </dd> 
<dt>&quot;EVBACKEND_DEVPOLL&quot; (value 16, Solaris 8)</dt> 
<dd>This is not implemented yet (and might never be, unless you send me an implementation). According to reports, &quot;/dev/poll&quot; only supports sockets and is not embeddable, which would limit the usefulness of this backend immensely.</dd> 
<dt>&quot;EVBACKEND_PORT&quot; (value 32, Solaris 10)</dt> 
<dd>This uses the Solaris 10 event port mechanism. As with everything on Solaris, it's really slow, but it still scales very well (O(active_fds)). <p>While this backend scales well, it requires one system call per active file descriptor per loop iteration. For small and medium numbers of file descriptors a &quot;slow&quot; &quot;EVBACKEND_SELECT&quot; or &quot;EVBACKEND_POLL&quot; backend might perform better.</p> <p>On the positive side, this backend actually performed fully to specification in all tests and is fully embeddable, which is a rare feat among the OS-specific backends (I vastly prefer correctness over speed hacks).</p> <p>On the negative side, the interface is <i>bizarre</i> - so bizarre that even sun itself gets it wrong in their code examples: The event polling function sometimes returns events to the caller even though an error occurred, but with no indication whether it has done so or not (yes, it's even documented that way) - deadly for edge-triggered interfaces where you absolutely have to know whether an event occurred or not because you have to re-arm the watcher.</p> <p>Fortunately libev seems to be able to work around these idiocies.</p> <p>This backend maps &quot;EV_READ&quot; and &quot;EV_WRITE&quot; in the same way as &quot;EVBACKEND_POLL&quot;.</p> </dd> 
<dt>&quot;EVBACKEND_ALL&quot;</dt> 
<dd>Try all backends (even potentially broken ones that wouldn't be tried with &quot;EVFLAG_AUTO&quot;). Since this is a mask, you can do stuff such as &quot;EVBACKEND_ALL &amp; ~EVBACKEND_KQUEUE&quot;. <p>It is definitely not recommended to use this flag, use whatever &quot;ev_recommended_backends ()&quot; returns, or simply do not specify a backend at all.</p> </dd> 
<dt>&quot;EVBACKEND_MASK&quot;</dt> 
<dd>Not a backend at all, but a mask to select all backend bits from a &quot;flags&quot; value, in case you want to mask out any backends from a flags value (e.g. when modifying the &quot;LIBEV_FLAGS&quot; environment variable).</dd>
</dl> <p>If one or more of the backend flags are or'ed into the flags value, then only these backends will be tried (in the reverse order as listed here). If none are specified, all backends in &quot;ev_recommended_backends ()&quot; will be tried.</p>
<p>Example: Try to create a event loop that uses epoll and nothing else.</p>

<pre>   struct ev_loop *epoller = ev_loop_new (EVBACKEND_EPOLL | EVFLAG_NOENV);
   if (!epoller)
     fatal (&quot;no epoll found here, maybe it hides under your chair&quot;);
</pre>
<p>Example: Use whatever libev has to offer, but make sure that kqueue is used if available.</p>

<pre>   struct ev_loop *loop = ev_loop_new (ev_recommended_backends () | EVBACKEND_KQUEUE);
</pre>
<p>Example: Similarly, on linux, you mgiht want to take advantage of the linux aio backend if possible, but fall back to something else if that isn't available.</p>

<pre>   struct ev_loop *loop = ev_loop_new (ev_recommended_backends () | EVBACKEND_LINUXAIO);
</pre> <dl> 
<dt>ev_loop_destroy (loop)</dt> 
<dd>Destroys an event loop object (frees all memory and kernel state etc.). None of the active event watchers will be stopped in the normal sense, so e.g. &quot;ev_is_active&quot; might still return true. It is your responsibility to either stop all watchers cleanly yourself <i>before</i> calling this function, or cope with the fact afterwards (which is usually the easiest thing, you can just ignore the watchers and/or &quot;free ()&quot; them for example). <p>Note that certain global state, such as signal state (and installed signal handlers), will not be freed by this function, and related watchers (such as signal and child watchers) would need to be stopped manually.</p> <p>This function is normally used on loop objects allocated by &quot;ev_loop_new&quot;, but it can also be used on the default loop returned by &quot;ev_default_loop&quot;, in which case it is not thread-safe.</p> <p>Note that it is not advisable to call this function on the default loop except in the rare occasion where you really need to free its resources. If you need dynamically allocated loops it is better to use &quot;ev_loop_new&quot; and &quot;ev_loop_destroy&quot;.</p> </dd> 
<dt>ev_loop_fork (loop)</dt> 
<dd>This function sets a flag that causes subsequent &quot;ev_run&quot; iterations to reinitialise the kernel state for backends that have one. Despite the name, you can call it anytime you are allowed to start or stop watchers (except inside an &quot;ev_prepare&quot; callback), but it makes most sense after forking, in the child process. You <i>must</i> call it (or use &quot;EVFLAG_FORKCHECK&quot;) in the child before resuming or calling &quot;ev_run&quot;. <p>In addition, if you want to reuse a loop (via this function or &quot;EVFLAG_FORKCHECK&quot;), you <i>also</i> have to ignore &quot;SIGPIPE&quot;.</p> <p>Again, you <i>have</i> to call it on <i>any</i> loop that you want to re-use after a fork, <i>even if you do not plan to use the loop in the parent</i>. This is because some kernel interfaces *cough* <i>kqueue</i> *cough* do funny things during fork.</p> <p>On the other hand, you only need to call this function in the child process if and only if you want to use the event loop in the child. If you just fork+exec or create a new loop in the child, you don't have to call it at all (in fact, &quot;epoll&quot; is so badly broken that it makes a difference, but libev will usually detect this case on its own and do a costly reset of the backend).</p> <p>The function itself is quite fast and it's usually not a problem to call it just in case after a fork.</p> <p>Example: Automate calling &quot;ev_loop_fork&quot; on the default loop when using pthreads.</p>  <pre>   static void
   post_fork_child (void)
   {
     ev_loop_fork (EV_DEFAULT);
   }
   ...
   pthread_atfork (0, 0, post_fork_child);
    </pre> </dd> 
<dt>int ev_is_default_loop (loop)</dt> 
<dd>Returns true when the given loop is, in fact, the default loop, and false otherwise.</dd> 
<dt>unsigned int ev_iteration (loop)</dt> 
<dd>Returns the current iteration count for the event loop, which is identical to the number of times libev did poll for new events. It starts at 0 and happily wraps around with enough iterations. <p>This value can sometimes be useful as a generation counter of sorts (it &quot;ticks&quot; the number of loop iterations), as it roughly corresponds with &quot;ev_prepare&quot; and &quot;ev_check&quot; calls - and is incremented between the prepare and check phases.</p> </dd> 
<dt>unsigned int ev_depth (loop)</dt> 
<dd>Returns the number of times &quot;ev_run&quot; was entered minus the number of times &quot;ev_run&quot; was exited normally, in other words, the recursion depth. <p>Outside &quot;ev_run&quot;, this number is zero. In a callback, this number is 1, unless &quot;ev_run&quot; was invoked recursively (or from another thread), in which case it is higher.</p> <p>Leaving &quot;ev_run&quot; abnormally (setjmp/longjmp, cancelling the thread, throwing an exception etc.), doesn't count as &quot;exit&quot; - consider this as a hint to avoid such ungentleman-like behaviour unless it's really convenient, in which case it is fully supported.</p> </dd> 
<dt>unsigned int ev_backend (loop)</dt> 
<dd>Returns one of the &quot;EVBACKEND_*&quot; flags indicating the event backend in use.</dd> 
<dt>ev_tstamp ev_now (loop)</dt> 
<dd>Returns the current &quot;event loop time&quot;, which is the time the event loop received events and started processing them. This timestamp does not change as long as callbacks are being processed, and this is also the base time used for relative timers. You can treat it as the timestamp of the event occurring (or more correctly, libev finding out about it).</dd> 
<dt>ev_now_update (loop)</dt> 
<dd>Establishes the current time by querying the kernel, updating the time returned by &quot;ev_now ()&quot; in the progress. This is a costly operation and is usually done automatically within &quot;ev_run ()&quot;. <p>This function is rarely useful, but when some event callback runs for a very long time without entering the event loop, updating libev's idea of the current time is a good idea.</p> <p>See also &quot;The special problem of time updates&quot; in the &quot;ev_timer&quot; section.</p> </dd> 
<dt>ev_suspend (loop)</dt> 
 
<dt>ev_resume (loop)</dt> 
<dd>These two functions suspend and resume an event loop, for use when the loop is not used for a while and timeouts should not be processed. <p>A typical use case would be an interactive program such as a game: When the user presses &quot;^Z&quot; to suspend the game and resumes it an hour later it would be best to handle timeouts as if no time had actually passed while the program was suspended. This can be achieved by calling &quot;ev_suspend&quot; in your &quot;SIGTSTP&quot; handler, sending yourself a &quot;SIGSTOP&quot; and calling &quot;ev_resume&quot; directly afterwards to resume timer processing.</p> <p>Effectively, all &quot;ev_timer&quot; watchers will be delayed by the time spend between &quot;ev_suspend&quot; and &quot;ev_resume&quot;, and all &quot;ev_periodic&quot; watchers will be rescheduled (that is, they will lose any events that would have occurred while suspended).</p> <p>After calling &quot;ev_suspend&quot; you <b>must not</b> call <i>any</i> function on the given loop other than &quot;ev_resume&quot;, and you <b>must not</b> call &quot;ev_resume&quot; without a previous call to &quot;ev_suspend&quot;.</p> <p>Calling &quot;ev_suspend&quot;/&quot;ev_resume&quot; has the side effect of updating the event loop time (see &quot;ev_now_update&quot;).</p> </dd> 
<dt>bool ev_run (loop, int flags)</dt> 
<dd>Finally, this is it, the event handler. This function usually is called after you have initialised all your watchers and you want to start handling events. It will ask the operating system for any new events, call the watcher callbacks, and then repeat the whole process indefinitely: This is why event loops are called <i>loops</i>. <p>If the flags argument is specified as 0, it will keep handling events until either no event watchers are active anymore or &quot;ev_break&quot; was called.</p> <p>The return value is false if there are no more active watchers (which usually means &quot;all jobs done&quot; or &quot;deadlock&quot;), and true in all other cases (which usually means &quot; you should call &quot;ev_run&quot; again&quot;).</p> <p>Please note that an explicit &quot;ev_break&quot; is usually better than relying on all watchers to be stopped when deciding when a program has finished (especially in interactive programs), but having a program that automatically loops as long as it has to and no longer by virtue of relying on its watchers stopping correctly, that is truly a thing of beauty.</p> <p>This function is <i>mostly</i> exception-safe - you can break out of a &quot;ev_run&quot; call by calling &quot;longjmp&quot; in a callback, throwing a C++ exception and so on. This does not decrement the &quot;ev_depth&quot; value, nor will it clear any outstanding &quot;EVBREAK_ONE&quot; breaks.</p> <p>A flags value of &quot;EVRUN_NOWAIT&quot; will look for new events, will handle those events and any already outstanding ones, but will not wait and block your process in case there are no events and will return after one iteration of the loop. This is sometimes useful to poll and handle new events while doing lengthy calculations, to keep the program responsive.</p> <p>A flags value of &quot;EVRUN_ONCE&quot; will look for new events (waiting if necessary) and will handle those and any already outstanding ones. It will block your process until at least one new event arrives (which could be an event internal to libev itself, so there is no guarantee that a user-registered callback will be called), and will return after one iteration of the loop.</p> <p>This is useful if you are waiting for some external event in conjunction with something not expressible using other libev watchers (i.e. &quot;roll your own &quot;ev_run&quot;&quot;). However, a pair of &quot;ev_prepare&quot;/&quot;ev_check&quot; watchers is usually a better approach for this kind of thing.</p> <p>Here are the gory details of what &quot;ev_run&quot; does (this is for your understanding, not a guarantee that things will work exactly like this in future versions):</p>  <pre>   - Increment loop depth.
   - Reset the ev_break status.
   - Before the first iteration, call any pending watchers.
   LOOP:
   - If EVFLAG_FORKCHECK was used, check for a fork.
   - If a fork was detected (by any means), queue and call all fork watchers.
   - Queue and call all prepare watchers.
   - If ev_break was called, goto FINISH.
   - If we have been forked, detach and recreate the kernel state
     as to not disturb the other process.
   - Update the kernel state with all outstanding changes.
   - Update the &quot;event loop time&quot; (ev_now ()).
   - Calculate for how long to sleep or block, if at all
     (active idle watchers, EVRUN_NOWAIT or not having
     any active watchers at all will result in not sleeping).
   - Sleep if the I/O and timer collect interval say so.
   - Increment loop iteration counter.
   - Block the process, waiting for any events.
   - Queue all outstanding I/O (fd) events.
   - Update the &quot;event loop time&quot; (ev_now ()), and do time jump adjustments.
   - Queue all expired timers.
   - Queue all expired periodics.
   - Queue all idle watchers with priority higher than that of pending events.
   - Queue all check watchers.
   - Call all queued watchers in reverse order (i.e. check watchers first).
     Signals, async and child watchers are implemented as I/O watchers, and
     will be handled here by queueing them when their watcher gets executed.
   - If ev_break has been called, or EVRUN_ONCE or EVRUN_NOWAIT
     were used, or there are no active watchers, goto FINISH, otherwise
     continue with step LOOP.
   FINISH:
   - Reset the ev_break status iff it was EVBREAK_ONE.
   - Decrement the loop depth.
   - Return.
    </pre> <p>Example: Queue some jobs and then loop until no events are outstanding anymore.</p>  <pre>   ... queue jobs here, make sure they register event watchers as long
   ... as they still have work to do (even an idle watcher will do..)
   ev_run (my_loop, 0);
   ... jobs done or somebody called break. yeah!
    </pre> </dd> 
<dt>ev_break (loop, how)</dt> 
<dd>Can be used to make a call to &quot;ev_run&quot; return early (but only after it has processed all outstanding events). The &quot;how&quot; argument must be either &quot;EVBREAK_ONE&quot;, which will make the innermost &quot;ev_run&quot; call return, or &quot;EVBREAK_ALL&quot;, which will make all nested &quot;ev_run&quot; calls return. <p>This &quot;break state&quot; will be cleared on the next call to &quot;ev_run&quot;.</p> <p>It is safe to call &quot;ev_break&quot; from outside any &quot;ev_run&quot; calls, too, in which case it will have no effect.</p> </dd> 
<dt>ev_ref (loop)</dt> 
 
<dt>ev_unref (loop)</dt> 
<dd>Ref/unref can be used to add or remove a reference count on the event loop: Every watcher keeps one reference, and as long as the reference count is nonzero, &quot;ev_run&quot; will not return on its own. <p>This is useful when you have a watcher that you never intend to unregister, but that nevertheless should not keep &quot;ev_run&quot; from returning. In such a case, call &quot;ev_unref&quot; after starting, and &quot;ev_ref&quot; before stopping it.</p> <p>As an example, libev itself uses this for its internal signal pipe: It is not visible to the libev user and should not keep &quot;ev_run&quot; from exiting if no event watchers registered by it are active. It is also an excellent way to do this for generic recurring timers or from within third-party libraries. Just remember to <i>unref after start</i> and <i>ref</i> <i>before stop</i> (but only if the watcher wasn't active before, or was active before, respectively. Note also that libev might stop watchers itself (e.g. non-repeating timers) in which case you have to &quot;ev_ref&quot; in the callback).</p> <p>Example: Create a signal watcher, but keep it from keeping &quot;ev_run&quot; running when nothing else is active.</p>  <pre>   ev_signal exitsig;
   ev_signal_init (&amp;exitsig, sig_cb, SIGINT);
   ev_signal_start (loop, &amp;exitsig);
   ev_unref (loop);
    </pre> <p>Example: For some weird reason, unregister the above signal handler again.</p>  <pre>   ev_ref (loop);
   ev_signal_stop (loop, &amp;exitsig);
    </pre> </dd> 
<dt>ev_set_io_collect_interval (loop, ev_tstamp interval)</dt> 
 
<dt>ev_set_timeout_collect_interval (loop, ev_tstamp interval)</dt> 
<dd>These advanced functions influence the time that libev will spend waiting for events. Both time intervals are by default 0, meaning that libev will try to invoke timer/periodic callbacks and I/O callbacks with minimum latency. <p>Setting these to a higher value (the &quot;interval&quot; <i>must</i> be &gt;= 0) allows libev to delay invocation of I/O and timer/periodic callbacks to increase efficiency of loop iterations (or to increase power-saving opportunities).</p> <p>The idea is that sometimes your program runs just fast enough to handle one (or very few) event(s) per loop iteration. While this makes the program responsive, it also wastes a lot of CPU time to poll for new events, especially with backends like &quot;select ()&quot; which have a high overhead for the actual polling but can deliver many events at once.</p> <p>By setting a higher <i>io collect interval</i> you allow libev to spend more time collecting I/O events, so you can handle more events per iteration, at the cost of increasing latency. Timeouts (both &quot;ev_periodic&quot; and &quot;ev_timer&quot;) will not be affected. Setting this to a non-null value will introduce an additional &quot;ev_sleep ()&quot; call into most loop iterations. The sleep time ensures that libev will not poll for I/O events more often then once per this interval, on average (as long as the host time resolution is good enough).</p> <p>Likewise, by setting a higher <i>timeout collect interval</i> you allow libev to spend more time collecting timeouts, at the expense of increased latency/jitter/inexactness (the watcher callback will be called later). &quot;ev_io&quot; watchers will not be affected. Setting this to a non-null value will not introduce any overhead in libev.</p> <p>Many (busy) programs can usually benefit by setting the I/O collect interval to a value near 0.1 or so, which is often enough for interactive servers (of course not for games), likewise for timeouts. It usually doesn't make much sense to set it to a lower value than 0.01, as this approaches the timing granularity of most systems. Note that if you do transactions with the outside world and you can't increase the parallelity, then this setting will limit your transaction rate (if you need to poll once per transaction and the I/O collect interval is 0.01, then you can't do more than 100 transactions per second).</p> <p>Setting the <i>timeout collect interval</i> can improve the opportunity for saving power, as the program will &quot;bundle&quot; timer callback invocations that are &quot;near&quot; in time together, by delaying some, thus reducing the number of times the process sleeps and wakes up again. Another useful technique to reduce iterations/wake-ups is to use &quot;ev_periodic&quot; watchers and make sure they fire on, say, one-second boundaries only.</p> <p>Example: we only need 0.1s timeout granularity, and we wish not to poll more often than 100 times per second:</p>  <pre>   ev_set_timeout_collect_interval (EV_DEFAULT_UC_ 0.1);
   ev_set_io_collect_interval (EV_DEFAULT_UC_ 0.01);
    </pre> </dd> 
<dt>ev_invoke_pending (loop)</dt> 
<dd>This call will simply invoke all pending watchers while resetting their pending state. Normally, &quot;ev_run&quot; does this automatically when required, but when overriding the invoke callback this call comes handy. This function can be invoked from a watcher - this can be useful for example when you want to do some lengthy calculation and want to pass further event handling to another thread (you still have to make sure only one thread executes within &quot;ev_invoke_pending&quot; or &quot;ev_run&quot; of course).</dd> 
<dt>int ev_pending_count (loop)</dt> 
<dd>Returns the number of pending watchers - zero indicates that no watchers are pending.</dd> 
<dt>ev_set_invoke_pending_cb (loop, void (*invoke_pending_cb)(EV_P))</dt> 
<dd>This overrides the invoke pending functionality of the loop: Instead of invoking all pending watchers when there are any, &quot;ev_run&quot; will call this callback instead. This is useful, for example, when you want to invoke the actual watchers inside another context (another thread etc.). <p>If you want to reset the callback, use &quot;ev_invoke_pending&quot; as new callback.</p> </dd> 
<dt>ev_set_loop_release_cb (loop, void (*release)(EV_P) throw (), void (*acquire)(EV_P) throw ())</dt> 
<dd>Sometimes you want to share the same loop between multiple threads. This can be done relatively simply by putting mutex_lock/unlock calls around each call to a libev function. <p>However, &quot;ev_run&quot; can run an indefinite time, so it is not feasible to wait for it to return. One way around this is to wake up the event loop via &quot;ev_break&quot; and &quot;ev_async_send&quot;, another way is to set these <i>release</i> and <i>acquire</i> callbacks on the loop.</p> <p>When set, then &quot;release&quot; will be called just before the thread is suspended waiting for new events, and &quot;acquire&quot; is called just afterwards.</p> <p>Ideally, &quot;release&quot; will just call your mutex_unlock function, and &quot;acquire&quot; will just call the mutex_lock function again.</p> <p>While event loop modifications are allowed between invocations of &quot;release&quot; and &quot;acquire&quot; (that's their only purpose after all), no modifications done will affect the event loop, i.e. adding watchers will have no effect on the set of file descriptors being watched, or the time waited. Use an &quot;ev_async&quot; watcher to wake up &quot;ev_run&quot; when you want it to take note of any changes you made.</p> <p>In theory, threads executing &quot;ev_run&quot; will be async-cancel safe between invocations of &quot;release&quot; and &quot;acquire&quot;.</p> <p>See also the locking example in the &quot;THREADS&quot; section later in this document.</p> </dd> 
<dt>ev_set_userdata (loop, void *data)</dt> 
 
<dt>void *ev_userdata (loop)</dt> 
<dd>Set and retrieve a single &quot;void *&quot; associated with a loop. When &quot;ev_set_userdata&quot; has never been called, then &quot;ev_userdata&quot; returns 0. <p>These two functions can be used to associate arbitrary data with a loop, and are intended solely for the &quot;invoke_pending_cb&quot;, &quot;release&quot; and &quot;acquire&quot; callbacks described above, but of course can be (ab-)used for any other purpose as well.</p> </dd> 
<dt>ev_verify (loop)</dt> 
<dd>This function only does something when &quot;EV_VERIFY&quot; support has been compiled in, which is the default for non-minimal builds. It tries to go through all internal structures and checks them for validity. If anything is found to be inconsistent, it will print an error message to standard error and call &quot;abort ()&quot;. <p>This can be used to catch bugs inside libev itself: under normal circumstances, this function will never abort as of course libev keeps its data structures consistent.</p> </dd>
</dl> <h2>ANATOMY OF A WATCHER</h2>
<p>In the following description, uppercase &quot;TYPE&quot; in names stands for the watcher type, e.g. &quot;ev_TYPE_start&quot; can mean &quot;ev_timer_start&quot; for timer watchers and &quot;ev_io_start&quot; for I/O watchers.</p>
<p>A watcher is an opaque structure that you allocate and register to record your interest in some event. To make a concrete example, imagine you want to wait for STDIN to become readable, you would create an &quot;ev_io&quot; watcher for that:</p>

<pre>   static void my_cb (struct ev_loop *loop, ev_io *w, int revents)
   {
     ev_io_stop (w);
     ev_break (loop, EVBREAK_ALL);
   }
   struct ev_loop *loop = ev_default_loop (0);
   ev_io stdin_watcher;
   ev_init (&amp;stdin_watcher, my_cb);
   ev_io_set (&amp;stdin_watcher, STDIN_FILENO, EV_READ);
   ev_io_start (loop, &amp;stdin_watcher);
   ev_run (loop, 0);
</pre>
<p>As you can see, you are responsible for allocating the memory for your watcher structures (and it is <i>usually</i> a bad idea to do this on the stack).</p>
<p>Each watcher has an associated watcher structure (called &quot;struct ev_TYPE&quot; or simply &quot;ev_TYPE&quot;, as typedefs are provided for all watcher structs).</p>
<p>Each watcher structure must be initialised by a call to &quot;ev_init (watcher *, callback)&quot;, which expects a callback to be provided. This callback is invoked each time the event occurs (or, in the case of I/O watchers, each time the event loop detects that the file descriptor given is readable and/or writable).</p>
<p>Each watcher type further has its own &quot;ev_TYPE_set (watcher *, ...)&quot; macro to configure it, with arguments specific to the watcher type. There is also a macro to combine initialisation and setting in one call: &quot;ev_TYPE_init (watcher *, callback, ...)&quot;.</p>
<p>To make the watcher actually watch out for events, you have to start it with a watcher-specific start function (&quot;ev_TYPE_start (loop, watcher *)&quot;), and you can stop watching for events at any time by calling the corresponding stop function (&quot;ev_TYPE_stop (loop, watcher *)&quot;.</p>
<p>As long as your watcher is active (has been started but not stopped) you must not touch the values stored in it except when explicitly documented otherwise. Most specifically you must never reinitialise it or call its &quot;ev_TYPE_set&quot; macro.</p>
<p>Each and every callback receives the event loop pointer as first, the registered watcher structure as second, and a bitset of received events as third argument.</p>
<p>The received events usually include a single bit per event type received (you can receive multiple events at the same time). The possible bit masks are:</p>
<dl> 
<dt>&quot;EV_READ&quot;</dt> 
 
<dt>&quot;EV_WRITE&quot;</dt> 
<dd>The file descriptor in the &quot;ev_io&quot; watcher has become readable and/or writable.</dd> 
<dt>&quot;EV_TIMER&quot;</dt> 
<dd>The &quot;ev_timer&quot; watcher has timed out.</dd> 
<dt>&quot;EV_PERIODIC&quot;</dt> 
<dd>The &quot;ev_periodic&quot; watcher has timed out.</dd> 
<dt>&quot;EV_SIGNAL&quot;</dt> 
<dd>The signal specified in the &quot;ev_signal&quot; watcher has been received by a thread.</dd> 
<dt>&quot;EV_CHILD&quot;</dt> 
<dd>The pid specified in the &quot;ev_child&quot; watcher has received a status change.</dd> 
<dt>&quot;EV_STAT&quot;</dt> 
<dd>The path specified in the &quot;ev_stat&quot; watcher changed its attributes somehow.</dd> 
<dt>&quot;EV_IDLE&quot;</dt> 
<dd>The &quot;ev_idle&quot; watcher has determined that you have nothing better to do.</dd> 
<dt>&quot;EV_PREPARE&quot;</dt> 
 
<dt>&quot;EV_CHECK&quot;</dt> 
<dd>All &quot;ev_prepare&quot; watchers are invoked just <i>before</i> &quot;ev_run&quot; starts to gather new events, and all &quot;ev_check&quot; watchers are queued (not invoked) just after &quot;ev_run&quot; has gathered them, but before it queues any callbacks for any received events. That means &quot;ev_prepare&quot; watchers are the last watchers invoked before the event loop sleeps or polls for new events, and &quot;ev_check&quot; watchers will be invoked before any other watchers of the same or lower priority within an event loop iteration. <p>Callbacks of both watcher types can start and stop as many watchers as they want, and all of them will be taken into account (for example, a &quot;ev_prepare&quot; watcher might start an idle watcher to keep &quot;ev_run&quot; from blocking).</p> </dd> 
<dt>&quot;EV_EMBED&quot;</dt> 
<dd>The embedded event loop specified in the &quot;ev_embed&quot; watcher needs attention.</dd> 
<dt>&quot;EV_FORK&quot;</dt> 
<dd>The event loop has been resumed in the child process after fork (see &quot;ev_fork&quot;).</dd> 
<dt>&quot;EV_CLEANUP&quot;</dt> 
<dd>The event loop is about to be destroyed (see &quot;ev_cleanup&quot;).</dd> 
<dt>&quot;EV_ASYNC&quot;</dt> 
<dd>The given async watcher has been asynchronously notified (see &quot;ev_async&quot;).</dd> 
<dt>&quot;EV_CUSTOM&quot;</dt> 
<dd>Not ever sent (or otherwise used) by libev itself, but can be freely used by libev users to signal watchers (e.g. via &quot;ev_feed_event&quot;).</dd> 
<dt>&quot;EV_ERROR&quot;</dt> 
<dd>An unspecified error has occurred, the watcher has been stopped. This might happen because the watcher could not be properly started because libev ran out of memory, a file descriptor was found to be closed or any other problem. Libev considers these application bugs. <p>You best act on it by reporting the problem and somehow coping with the watcher being stopped. Note that well-written programs should not receive an error ever, so when your watcher receives it, this usually indicates a bug in your program.</p> <p>Libev will usually signal a few &quot;dummy&quot; events together with an error, for example it might indicate that a fd is readable or writable, and if your callbacks is well-written it can just attempt the operation and cope with the error from <b>read()</b> or <b>write()</b>. This will not work in multi-threaded programs, though, as the fd could already be closed and reused for another thing, so beware.</p> </dd>
</dl> <h3>GENERIC WATCHER FUNCTIONS</h3>
<dl> 
<dt>&quot;ev_init&quot; (ev_TYPE *watcher, callback)</dt> 
<dd>This macro initialises the generic portion of a watcher. The contents of the watcher object can be arbitrary (so &quot;malloc&quot; will do). Only the generic parts of the watcher are initialised, you <i>need</i> to call the type-specific &quot;ev_TYPE_set&quot; macro afterwards to initialise the type-specific parts. For each type there is also a &quot;ev_TYPE_init&quot; macro which rolls both calls into one. <p>You can reinitialise a watcher at any time as long as it has been stopped (or never started) and there are no pending events outstanding.</p> <p>The callback is always of type &quot;void (*)(struct ev_loop *loop, ev_TYPE *watcher, int revents)&quot;.</p> <p>Example: Initialise an &quot;ev_io&quot; watcher in two steps.</p>  <pre>   ev_io w;
   ev_init (&amp;w, my_cb);
   ev_io_set (&amp;w, STDIN_FILENO, EV_READ);
    </pre> </dd> 
<dt>&quot;ev_TYPE_set&quot; (ev_TYPE *watcher, [args])</dt> 
<dd>This macro initialises the type-specific parts of a watcher. You need to call &quot;ev_init&quot; at least once before you call this macro, but you can call &quot;ev_TYPE_set&quot; any number of times. You must not, however, call this macro on a watcher that is active (it can be pending, however, which is a difference to the &quot;ev_init&quot; macro). <p>Although some watcher types do not have type-specific arguments (e.g. &quot;ev_prepare&quot;) you still need to call its &quot;set&quot; macro.</p> <p>See &quot;ev_init&quot;, above, for an example.</p> </dd> 
<dt>&quot;ev_TYPE_init&quot; (ev_TYPE *watcher, callback, [args])</dt> 
<dd>This convenience macro rolls both &quot;ev_init&quot; and &quot;ev_TYPE_set&quot; macro calls into a single call. This is the most convenient method to initialise a watcher. The same limitations apply, of course. <p>Example: Initialise and set an &quot;ev_io&quot; watcher in one step.</p>  <pre>   ev_io_init (&amp;w, my_cb, STDIN_FILENO, EV_READ);
    </pre> </dd> 
<dt>&quot;ev_TYPE_start&quot; (loop, ev_TYPE *watcher)</dt> 
<dd>Starts (activates) the given watcher. Only active watchers will receive events. If the watcher is already active nothing will happen. <p>Example: Start the &quot;ev_io&quot; watcher that is being abused as example in this whole section.</p>  <pre>   ev_io_start (EV_DEFAULT_UC, &amp;w);
    </pre> </dd> 
<dt>&quot;ev_TYPE_stop&quot; (loop, ev_TYPE *watcher)</dt> 
<dd>Stops the given watcher if active, and clears the pending status (whether the watcher was active or not). <p>It is possible that stopped watchers are pending - for example, non-repeating timers are being stopped when they become pending - but calling &quot;ev_TYPE_stop&quot; ensures that the watcher is neither active nor pending. If you want to free or reuse the memory used by the watcher it is therefore a good idea to always call its &quot;ev_TYPE_stop&quot; function.</p> </dd> 
<dt>bool ev_is_active (ev_TYPE *watcher)</dt> 
<dd>Returns a true value iff the watcher is active (i.e. it has been started and not yet been stopped). As long as a watcher is active you must not modify it unless documented otherwise. <p>Obviously, it is safe to call this on an active watcher, or actually any watcher that is initialised.</p> </dd> 
<dt>bool ev_is_pending (ev_TYPE *watcher)</dt> 
<dd>Returns a true value iff the watcher is pending, (i.e. it has outstanding events but its callback has not yet been invoked). As long as a watcher is pending (but not active) you must not call an init function on it (but &quot;ev_TYPE_set&quot; is safe), you must not change its priority, and you must make sure the watcher is available to libev (e.g. you cannot &quot;free ()&quot; it). <p>It is safe to call this on any watcher in any state as long as it is initialised.</p> </dd> 
<dt>callback ev_cb (ev_TYPE *watcher)</dt> 
<dd>Returns the callback currently set on the watcher.</dd> 
<dt>ev_set_cb (ev_TYPE *watcher, callback)</dt> 
<dd>Change the callback. You can change the callback at virtually any time (modulo threads).</dd> 
<dt>ev_set_priority (ev_TYPE *watcher, int priority)</dt> 
 
<dt>int ev_priority (ev_TYPE *watcher)</dt> 
<dd>Set and query the priority of the watcher. The priority is a small integer between &quot;EV_MAXPRI&quot; (default: 2) and &quot;EV_MINPRI&quot; (default: -2). Pending watchers with higher priority will be invoked before watchers with lower priority, but priority will not keep watchers from being executed (except for &quot;ev_idle&quot; watchers). <p>If you need to suppress invocation when higher priority events are pending you need to look at &quot;ev_idle&quot; watchers, which provide this functionality.</p> <p>You <i>must not</i> change the priority of a watcher as long as it is active or pending. Reading the priority with &quot;ev_priority&quot; is fine in any state.</p> <p>Setting a priority outside the range of &quot;EV_MINPRI&quot; to &quot;EV_MAXPRI&quot; is fine, as long as you do not mind that the priority value you query might or might not have been clamped to the valid range.</p> <p>The default priority used by watchers when no priority has been set is always 0, which is supposed to not be too high and not be too low :).</p> <p>See &quot;WATCHER PRIORITY MODELS&quot;, below, for a more thorough treatment of priorities.</p> </dd> 
<dt>ev_invoke (loop, ev_TYPE *watcher, int revents)</dt> 
<dd>Invoke the &quot;watcher&quot; with the given &quot;loop&quot; and &quot;revents&quot;. Neither &quot;loop&quot; nor &quot;revents&quot; need to be valid as long as the watcher callback can deal with that fact, as both are simply passed through to the callback.</dd> 
<dt>int ev_clear_pending (loop, ev_TYPE *watcher)</dt> 
<dd>If the watcher is pending, this function clears its pending status and returns its &quot;revents&quot; bitset (as if its callback was invoked). If the watcher isn't pending it does nothing and returns 0. <p>Sometimes it can be useful to &quot;poll&quot; a watcher instead of waiting for its callback to be invoked, which can be accomplished with this function.</p> </dd> 
<dt>ev_feed_event (loop, ev_TYPE *watcher, int revents)</dt> 
<dd>Feeds the given event set into the event loop, as if the specified event had happened for the specified watcher (which must be a pointer to an initialised but not necessarily started event watcher, though it can be active). Obviously you must not free the watcher as long as it has pending events. <p>Stopping the watcher, letting libev invoke it, or calling &quot;ev_clear_pending&quot; will clear the pending event, even if the watcher was not started in the first place.</p> <p>See also &quot;ev_feed_fd_event&quot; and &quot;ev_feed_signal_event&quot; for related functions that do not need a watcher.</p> </dd>
</dl>
<p>See also the &quot;ASSOCIATING CUSTOM DATA WITH A WATCHER&quot; and &quot;BUILDING YOUR OWN COMPOSITE WATCHERS&quot; idioms.</p> <h3>WATCHER STATES</h3>
<p>There are various watcher states mentioned throughout this manual - active, pending and so on. In this section these states and the rules to transition between them will be described in more detail - and while these rules might look complicated, they usually do &quot;the right thing&quot;.</p>
<dl> 
<dt>initialised</dt> 
<dd>Before a watcher can be registered with the event loop it has to be initialised. This can be done with a call to &quot;ev_TYPE_init&quot;, or calls to &quot;ev_init&quot; followed by the watcher-specific &quot;ev_TYPE_set&quot; function. <p>In this state it is simply some block of memory that is suitable for use in an event loop. It can be moved around, freed, reused etc. at will - as long as you either keep the memory contents intact, or call &quot;ev_TYPE_init&quot; again.</p> </dd> 
<dt>started/running/active</dt> 
<dd>Once a watcher has been started with a call to &quot;ev_TYPE_start&quot; it becomes property of the event loop, and is actively waiting for events. While in this state it cannot be accessed (except in a few documented ways, such as stoping it), moved, freed or anything else - the only legal thing is to keep a pointer to it, and call libev functions on it that are documented to work on active watchers. <p>As a rule of thumb, before accessing a member or calling any function on a watcher, it should be stopped (or freshly initialised). If that is not convenient, you can check the documentation for that function or member to see if it is safe to use on an active watcher.</p> </dd> 
<dt>pending</dt> 
<dd>If a watcher is active and libev determines that an event it is interested in has occurred (such as a timer expiring), it will become pending. It will stay in this pending state until either it is explicitly stopped or its callback is about to be invoked, so it is not normally pending inside the watcher callback. <p>Generally, the watcher might or might not be active while it is pending (for example, an expired non-repeating timer can be pending but no longer active). If it is pending but not active, it can be freely accessed (e.g. by calling &quot;ev_TYPE_set&quot;), but it is still property of the event loop at this time, so cannot be moved, freed or reused. And if it is active the rules described in the previous item still apply.</p> <p>Explicitly stopping a watcher will also clear the pending state unconditionally, so it is safe to stop a watcher and then free it.</p> <p>It is also possible to feed an event on a watcher that is not active (e.g. via &quot;ev_feed_event&quot;), in which case it becomes pending without being active.</p> </dd> 
<dt>stopped</dt> 
<dd>A watcher can be stopped implicitly by libev (in which case it might still be pending), or explicitly by calling its &quot;ev_TYPE_stop&quot; function. The latter will clear any pending state the watcher might be in, regardless of whether it was active or not, so stopping a watcher explicitly before freeing it is often a good idea. <p>While stopped (and not pending) the watcher is essentially in the initialised state, that is, it can be reused, moved, modified in any way you wish (but when you trash the memory block, you need to &quot;ev_TYPE_init&quot; it again).</p> </dd>
</dl> <h3>WATCHER PRIORITY MODELS</h3>
<p>Many event loops support <i>watcher priorities</i>, which are usually small integers that influence the ordering of event callback invocation between watchers in some way, all else being equal.</p>
<p>In libev, watcher priorities can be set using &quot;ev_set_priority&quot;. See its description for the more technical details such as the actual priority range.</p>
<p>There are two common ways how these these priorities are being interpreted by event loops:</p>
<p>In the more common lock-out model, higher priorities &quot;lock out&quot; invocation of lower priority watchers, which means as long as higher priority watchers receive events, lower priority watchers are not being invoked.</p>
<p>The less common only-for-ordering model uses priorities solely to order callback invocation within a single event loop iteration: Higher priority watchers are invoked before lower priority ones, but they all get invoked before polling for new events.</p>
<p>Libev uses the second (only-for-ordering) model for all its watchers except for idle watchers (which use the lock-out model).</p>
<p>The rationale behind this is that implementing the lock-out model for watchers is not well supported by most kernel interfaces, and most event libraries will just poll for the same events again and again as long as their callbacks have not been executed, which is very inefficient in the common case of one high-priority watcher locking out a mass of lower priority ones.</p>
<p>Static (ordering) priorities are most useful when you have two or more watchers handling the same resource: a typical usage example is having an &quot;ev_io&quot; watcher to receive data, and an associated &quot;ev_timer&quot; to handle timeouts. Under load, data might be received while the program handles other jobs, but since timers normally get invoked first, the timeout handler will be executed before checking for data. In that case, giving the timer a lower priority than the I/O watcher ensures that I/O will be handled first even under adverse conditions (which is usually, but not always, what you want).</p>
<p>Since idle watchers use the &quot;lock-out&quot; model, meaning that idle watchers will only be executed when no same or higher priority watchers have received events, they can be used to implement the &quot;lock-out&quot; model when required.</p>
<p>For example, to emulate how many other event libraries handle priorities, you can associate an &quot;ev_idle&quot; watcher to each such watcher, and in the normal watcher callback, you just start the idle watcher. The real processing is done in the idle watcher callback. This causes libev to continuously poll and process kernel event data for the watcher, but when the lock-out case is known to be rare (which in turn is rare :), this is workable.</p>
<p>Usually, however, the lock-out model implemented that way will perform miserably under the type of load it was designed to handle. In that case, it might be preferable to stop the real watcher before starting the idle watcher, so the kernel will not have to process the event in case the actual processing will be delayed for considerable time.</p>
<p>Here is an example of an I/O watcher that should run at a strictly lower priority than the default, and which should only process data when no other events are pending:</p>

<pre>   ev_idle idle; // actual processing watcher
   ev_io io;     // actual event watcher
   static void
   io_cb (EV_P_ ev_io *w, int revents)
   {
     // stop the I/O watcher, we received the event, but
     // are not yet ready to handle it.
     ev_io_stop (EV_A_ w);
     // start the idle watcher to handle the actual event.
     // it will not be executed as long as other watchers
     // with the default priority are receiving events.
     ev_idle_start (EV_A_ &amp;idle);
   }
   static void
   idle_cb (EV_P_ ev_idle *w, int revents)
   {
     // actual processing
     read (STDIN_FILENO, ...);
     // have to start the I/O watcher again, as
     // we have handled the event
     ev_io_start (EV_P_ &amp;io);
   }
   // initialisation
   ev_idle_init (&amp;idle, idle_cb);
   ev_io_init (&amp;io, io_cb, STDIN_FILENO, EV_READ);
   ev_io_start (EV_DEFAULT_ &amp;io);
</pre>
<p>In the &quot;real&quot; world, it might also be beneficial to start a timer, so that low-priority connections can not be locked out forever under load. This enables your program to keep a lower latency for important connections during short periods of high load, while not completely locking out less important ones.</p> <h2>WATCHER TYPES</h2>
<p>This section describes each watcher in detail, but will not repeat information given in the last section. Any initialisation/set macros, functions and members specific to the watcher type are explained.</p>
<p>Most members are additionally marked with either <i>[read-only]</i>, meaning that, while the watcher is active, you can look at the member and expect some sensible content, but you must not modify it (you can modify it while the watcher is stopped to your hearts content), or <i>[read-write]</i>, which means you can expect it to have some sensible content while the watcher is active, but you can also modify it (within the same thread as the event loop, i.e. without creating data races). Modifying it may not do something sensible or take immediate effect (or do anything at all), but libev will not crash or malfunction in any way.</p>
<p>In any case, the documentation for each member will explain what the effects are, and if there are any additional access restrictions.</p> <h3>&quot;ev_io&quot; - is this file descriptor readable or writable?</h3>
<p>I/O watchers check whether a file descriptor is readable or writable in each iteration of the event loop, or, more precisely, when reading would not block the process and writing would at least be able to write some data. This behaviour is called level-triggering because you keep receiving events as long as the condition persists. Remember you can stop the watcher if you don't want to act on the event and neither want to receive future events.</p>
<p>In general you can register as many read and/or write event watchers per fd as you want (as long as you don't confuse yourself). Setting all file descriptors to non-blocking mode is also usually a good idea (but not required if you know what you are doing).</p>
<p>Another thing you have to watch out for is that it is quite easy to receive &quot;spurious&quot; readiness notifications, that is, your callback might be called with &quot;EV_READ&quot; but a subsequent &quot;read&quot;(2) will actually block because there is no data. It is very easy to get into this situation even with a relatively standard program structure. Thus it is best to always use non-blocking I/O: An extra &quot;read&quot;(2) returning &quot;EAGAIN&quot; is far preferable to a program hanging until some data arrives.</p>
<p>If you cannot run the fd in non-blocking mode (for example you should not play around with an Xlib connection), then you have to separately re-test whether a file descriptor is really ready with a known-to-be good interface such as poll (fortunately in the case of Xlib, it already does this on its own, so its quite safe to use). Some people additionally use &quot;SIGALRM&quot; and an interval timer, just to be sure you won't block indefinitely.</p>
<p>But really, best use non-blocking mode.</p>
<p><i>The special problem of disappearing file descriptors</i></p>
<p>Some backends (e.g. kqueue, epoll, linuxaio) need to be told about closing a file descriptor (either due to calling &quot;close&quot; explicitly or any other means, such as &quot;dup2&quot;). The reason is that you register interest in some file descriptor, but when it goes away, the operating system will silently drop this interest. If another file descriptor with the same number then is registered with libev, there is no efficient way to see that this is, in fact, a different file descriptor.</p>
<p>To avoid having to explicitly tell libev about such cases, libev follows the following policy: Each time &quot;ev_io_set&quot; is being called, libev will assume that this is potentially a new file descriptor, otherwise it is assumed that the file descriptor stays the same. That means that you <i>have</i> to call &quot;ev_io_set&quot; (or &quot;ev_io_init&quot;) when you change the descriptor even if the file descriptor number itself did not change.</p>
<p>This is how one would do it normally anyway, the important point is that the libev application should not optimise around libev but should leave optimisations to libev.</p>
<p><i>The special problem of dup'ed file descriptors</i></p>
<p>Some backends (e.g. epoll), cannot register events for file descriptors, but only events for the underlying file descriptions. That means when you have &quot;dup ()&quot;'ed file descriptors or weirder constellations, and register events for them, only one file descriptor might actually receive events.</p>
<p>There is no workaround possible except not registering events for potentially &quot;dup ()&quot;'ed file descriptors, or to resort to &quot;EVBACKEND_SELECT&quot; or &quot;EVBACKEND_POLL&quot;.</p>
<p><i>The special problem of files</i></p>
<p>Many people try to use &quot;select&quot; (or libev) on file descriptors representing files, and expect it to become ready when their program doesn't block on disk accesses (which can take a long time on their own).</p>
<p>However, this cannot ever work in the &quot;expected&quot; way - you get a readiness notification as soon as the kernel knows whether and how much data is there, and in the case of open files, that's always the case, so you always get a readiness notification instantly, and your read (or possibly write) will still block on the disk I/O.</p>
<p>Another way to view it is that in the case of sockets, pipes, character devices and so on, there is another party (the sender) that delivers data on its own, but in the case of files, there is no such thing: the disk will not send data on its own, simply because it doesn't know what you wish to read - you would first have to request some data.</p>
<p>Since files are typically not-so-well supported by advanced notification mechanism, libev tries hard to emulate POSIX behaviour with respect to files, even though you should not use it. The reason for this is convenience: sometimes you want to watch STDIN or STDOUT, which is usually a tty, often a pipe, but also sometimes files or special devices (for example, &quot;epoll&quot; on Linux works with <i>/dev/random</i> but not with <i>/dev/urandom</i>), and even though the file might better be served with asynchronous I/O instead of with non-blocking I/O, it is still useful when it &quot;just works&quot; instead of freezing.</p>
<p>So avoid file descriptors pointing to files when you know it (e.g. use libeio), but use them when it is convenient, e.g. for STDIN/STDOUT, or when you rarely read from a file instead of from a socket, and want to reuse the same code path.</p>
<p><i>The special problem of fork</i></p>
<p>Some backends (epoll, kqueue, linuxaio, iouring) do not support &quot;fork ()&quot; at all or exhibit useless behaviour. Libev fully supports fork, but needs to be told about it in the child if you want to continue to use it in the child.</p>
<p>To support fork in your child processes, you have to call &quot;ev_loop_fork ()&quot; after a fork in the child, enable &quot;EVFLAG_FORKCHECK&quot;, or resort to &quot;EVBACKEND_SELECT&quot; or &quot;EVBACKEND_POLL&quot;.</p>
<p><i>The special problem of SIGPIPE</i></p>
<p>While not really specific to libev, it is easy to forget about &quot;SIGPIPE&quot;: when writing to a pipe whose other end has been closed, your program gets sent a SIGPIPE, which, by default, aborts your program. For most programs this is sensible behaviour, for daemons, this is usually undesirable.</p>
<p>So when you encounter spurious, unexplained daemon exits, make sure you ignore SIGPIPE (and maybe make sure you log the exit status of your daemon somewhere, as that would have given you a big clue).</p>
<p><i>The special problem of </i><b><i>accept()</i></b><i>ing when you can't</i></p>
<p>Many implementations of the POSIX &quot;accept&quot; function (for example, found in post-2004 Linux) have the peculiar behaviour of not removing a connection from the pending queue in all error cases.</p>
<p>For example, larger servers often run out of file descriptors (because of resource limits), causing &quot;accept&quot; to fail with &quot;ENFILE&quot; but not rejecting the connection, leading to libev signalling readiness on the next iteration again (the connection still exists after all), and typically causing the program to loop at 100% CPU usage.</p>
<p>Unfortunately, the set of errors that cause this issue differs between operating systems, there is usually little the app can do to remedy the situation, and no known thread-safe method of removing the connection to cope with overload is known (to me).</p>
<p>One of the easiest ways to handle this situation is to just ignore it - when the program encounters an overload, it will just loop until the situation is over. While this is a form of busy waiting, no OS offers an event-based way to handle this situation, so it's the best one can do.</p>
<p>A better way to handle the situation is to log any errors other than &quot;EAGAIN&quot; and &quot;EWOULDBLOCK&quot;, making sure not to flood the log with such messages, and continue as usual, which at least gives the user an idea of what could be wrong (&quot;raise the ulimit!&quot;). For extra points one could stop the &quot;ev_io&quot; watcher on the listening fd &quot;for a while&quot;, which reduces CPU usage.</p>
<p>If your program is single-threaded, then you could also keep a dummy file descriptor for overload situations (e.g. by opening <i>/dev/null</i>), and when you run into &quot;ENFILE&quot; or &quot;EMFILE&quot;, close it, run &quot;accept&quot;, close that fd, and create a new dummy fd. This will gracefully refuse clients under typical overload conditions.</p>
<p>The last way to handle it is to simply log the error and &quot;exit&quot;, as is often done with &quot;malloc&quot; failures, but this results in an easy opportunity for a DoS attack.</p>
<p><i>Watcher-Specific Functions</i></p>
<dl> 
<dt>ev_io_init (ev_io *, callback, int fd, int events)</dt> 
 
<dt>ev_io_set (ev_io *, int fd, int events)</dt> 
<dd>Configures an &quot;ev_io&quot; watcher. The &quot;fd&quot; is the file descriptor to receive events for and &quot;events&quot; is either &quot;EV_READ&quot;, &quot;EV_WRITE&quot;, both &quot;EV_READ | EV_WRITE&quot; or 0, to express the desire to receive the given events. <p>Note that setting the &quot;events&quot; to 0 and starting the watcher is supported, but not specially optimized - if your program sometimes happens to generate this combination this is fine, but if it is easy to avoid starting an io watcher watching for no events you should do so.</p> </dd> 
<dt>ev_io_modify (ev_io *, int events)</dt> 
<dd>Similar to &quot;ev_io_set&quot;, but only changes the requested events. Using this might be faster with some backends, as libev can assume that the &quot;fd&quot; still refers to the same underlying file description, something it cannot do when using &quot;ev_io_set&quot;.</dd> 
<dt>int fd [no-modify]</dt> 
<dd>The file descriptor being watched. While it can be read at any time, you must not modify this member even when the watcher is stopped - always use &quot;ev_io_set&quot; for that.</dd> 
<dt>int events [no-modify]</dt> 
<dd>The set of events the fd is being watched for, among other flags. Remember that this is a bit set - to test for &quot;EV_READ&quot;, use &quot;w-&gt;events &amp; EV_READ&quot;, and similarly for &quot;EV_WRITE&quot;. <p>As with &quot;fd&quot;, you must not modify this member even when the watcher is stopped, always use &quot;ev_io_set&quot; or &quot;ev_io_modify&quot; for that.</p> </dd>
</dl>
<p><i>Examples</i></p>
<p>Example: Call &quot;stdin_readable_cb&quot; when STDIN_FILENO has become, well readable, but only once. Since it is likely line-buffered, you could attempt to read a whole line in the callback.</p>

<pre>   static void
   stdin_readable_cb (struct ev_loop *loop, ev_io *w, int revents)
   {
      ev_io_stop (loop, w);
     .. read from stdin here (or from w-&gt;fd) and handle any I/O errors
   }
   ...
   struct ev_loop *loop = ev_default_init (0);
   ev_io stdin_readable;
   ev_io_init (&amp;stdin_readable, stdin_readable_cb, STDIN_FILENO, EV_READ);
   ev_io_start (loop, &amp;stdin_readable);
   ev_run (loop, 0);
</pre> <h3>&quot;ev_timer&quot; - relative and optionally repeating timeouts</h3>
<p>Timer watchers are simple relative timers that generate an event after a given time, and optionally repeating in regular intervals after that.</p>
<p>The timers are based on real time, that is, if you register an event that times out after an hour and you reset your system clock to January last year, it will still time out after (roughly) one hour. &quot;Roughly&quot; because detecting time jumps is hard, and some inaccuracies are unavoidable (the monotonic clock option helps a lot here).</p>
<p>The callback is guaranteed to be invoked only <i>after</i> its timeout has passed (not <i>at</i>, so on systems with very low-resolution clocks this might introduce a small delay, see &quot;the special problem of being too early&quot;, below). If multiple timers become ready during the same loop iteration then the ones with earlier time-out values are invoked before ones of the same priority with later time-out values (but this is no longer true when a callback calls &quot;ev_run&quot; recursively).</p>
<p><i>Be smart about timeouts</i></p>
<p>Many real-world problems involve some kind of timeout, usually for error recovery. A typical example is an HTTP request - if the other side hangs, you want to raise some error after a while.</p>
<p>What follows are some ways to handle this problem, from obvious and inefficient to smart and efficient.</p>
<p>In the following, a 60 second activity timeout is assumed - a timeout that gets reset to 60 seconds each time there is activity (e.g. each time some data or other life sign was received).</p>
<dl> 
<dt>1. Use a timer and stop, reinitialise and start it on activity.</dt> 
<dd>This is the most obvious, but not the most simple way: In the beginning, start the watcher:  <pre>   ev_timer_init (timer, callback, 60., 0.);
   ev_timer_start (loop, timer);
    </pre> <p>Then, each time there is some activity, &quot;ev_timer_stop&quot; it, initialise it and start it again:</p>  <pre>   ev_timer_stop (loop, timer);
   ev_timer_set (timer, 60., 0.);
   ev_timer_start (loop, timer);
    </pre> <p>This is relatively simple to implement, but means that each time there is some activity, libev will first have to remove the timer from its internal data structure and then add it again. Libev tries to be fast, but it's still not a constant-time operation.</p> </dd> 
<dt>2. Use a timer and re-start it with &quot;ev_timer_again&quot; inactivity.</dt> 
<dd>This is the easiest way, and involves using &quot;ev_timer_again&quot; instead of &quot;ev_timer_start&quot;. <p>To implement this, configure an &quot;ev_timer&quot; with a &quot;repeat&quot; value of 60 and then call &quot;ev_timer_again&quot; at start and each time you successfully read or write some data. If you go into an idle state where you do not expect data to travel on the socket, you can &quot;ev_timer_stop&quot; the timer, and &quot;ev_timer_again&quot; will automatically restart it if need be.</p> <p>That means you can ignore both the &quot;ev_timer_start&quot; function and the &quot;after&quot; argument to &quot;ev_timer_set&quot;, and only ever use the &quot;repeat&quot; member and &quot;ev_timer_again&quot;.</p> <p>At start:</p>  <pre>   ev_init (timer, callback);
   timer-&gt;repeat = 60.;
   ev_timer_again (loop, timer);
    </pre> <p>Each time there is some activity:</p>  <pre>   ev_timer_again (loop, timer);
    </pre> <p>It is even possible to change the time-out on the fly, regardless of whether the watcher is active or not:</p>  <pre>   timer-&gt;repeat = 30.;
   ev_timer_again (loop, timer);
    </pre> <p>This is slightly more efficient then stopping/starting the timer each time you want to modify its timeout value, as libev does not have to completely remove and re-insert the timer from/into its internal data structure.</p> <p>It is, however, even simpler than the &quot;obvious&quot; way to do it.</p> </dd> 
<dt>3. Let the timer time out, but then re-arm it as required.</dt> 
<dd>This method is more tricky, but usually most efficient: Most timeouts are relatively long compared to the intervals between other activity - in our example, within 60 seconds, there are usually many I/O events with associated activity resets. <p>In this case, it would be more efficient to leave the &quot;ev_timer&quot; alone, but remember the time of last activity, and check for a real timeout only within the callback:</p>  <pre>   ev_tstamp timeout = 60.;
   ev_tstamp last_activity; // time of last activity
   ev_timer timer;
   static void
   callback (EV_P_ ev_timer *w, int revents)
   {
     // calculate when the timeout would happen
     ev_tstamp after = last_activity - ev_now (EV_A) + timeout;
     // if negative, it means we the timeout already occurred
     if (after &lt; 0.)
       {
         // timeout occurred, take action
       }
     else
       {
         // callback was invoked, but there was some recent 
         // activity. simply restart the timer to time out
         // after &quot;after&quot; seconds, which is the earliest time
         // the timeout can occur.
         ev_timer_set (w, after, 0.);
         ev_timer_start (EV_A_ w);
       }
   }
    </pre> <p>To summarise the callback: first calculate in how many seconds the timeout will occur (by calculating the absolute time when it would occur, &quot;last_activity + timeout&quot;, and subtracting the current time, &quot;ev_now (EV_A)&quot; from that).</p> <p>If this value is negative, then we are already past the timeout, i.e. we timed out, and need to do whatever is needed in this case.</p> <p>Otherwise, we now the earliest time at which the timeout would trigger, and simply start the timer with this timeout value.</p> <p>In other words, each time the callback is invoked it will check whether the timeout occurred. If not, it will simply reschedule itself to check again at the earliest time it could time out. Rinse. Repeat.</p> <p>This scheme causes more callback invocations (about one every 60 seconds minus half the average time between activity), but virtually no calls to libev to change the timeout.</p> <p>To start the machinery, simply initialise the watcher and set &quot;last_activity&quot; to the current time (meaning there was some activity just now), then call the callback, which will &quot;do the right thing&quot; and start the timer:</p>  <pre>   last_activity = ev_now (EV_A);
   ev_init (&amp;timer, callback);
   callback (EV_A_ &amp;timer, 0);
    </pre> <p>When there is some activity, simply store the current time in &quot;last_activity&quot;, no libev calls at all:</p>  <pre>   if (activity detected)
     last_activity = ev_now (EV_A);
    </pre> <p>When your timeout value changes, then the timeout can be changed by simply providing a new value, stopping the timer and calling the callback, which will again do the right thing (for example, time out immediately :).</p>  <pre>   timeout = new_value;
   ev_timer_stop (EV_A_ &amp;timer);
   callback (EV_A_ &amp;timer, 0);
    </pre> <p>This technique is slightly more complex, but in most cases where the time-out is unlikely to be triggered, much more efficient.</p> </dd> 
<dt>4. Wee, just use a double-linked list for your timeouts.</dt> 
<dd>If there is not one request, but many thousands (millions...), all employing some kind of timeout with the same timeout value, then one can do even better: <p>When starting the timeout, calculate the timeout value and put the timeout at the <i>end</i> of the list.</p> <p>Then use an &quot;ev_timer&quot; to fire when the timeout at the <i>beginning</i> of the list is expected to fire (for example, using the technique #3).</p> <p>When there is some activity, remove the timer from the list, recalculate the timeout, append it to the end of the list again, and make sure to update the &quot;ev_timer&quot; if it was taken from the beginning of the list.</p> <p>This way, one can manage an unlimited number of timeouts in O(1) time for starting, stopping and updating the timers, at the expense of a major complication, and having to use a constant timeout. The constant timeout ensures that the list stays sorted.</p> </dd>
</dl>
<p>So which method the best?</p>
<p>Method #2 is a simple no-brain-required solution that is adequate in most situations. Method #3 requires a bit more thinking, but handles many cases better, and isn't very complicated either. In most case, choosing either one is fine, with #3 being better in typical situations.</p>
<p>Method #1 is almost always a bad idea, and buys you nothing. Method #4 is rather complicated, but extremely efficient, something that really pays off after the first million or so of active timers, i.e. it's usually overkill :)</p>
<p><i>The special problem of being too early</i></p>
<p>If you ask a timer to call your callback after three seconds, then you expect it to be invoked after three seconds - but of course, this cannot be guaranteed to infinite precision. Less obviously, it cannot be guaranteed to any precision by libev - imagine somebody suspending the process with a STOP signal for a few hours for example.</p>
<p>So, libev tries to invoke your callback as soon as possible <i>after</i> the delay has occurred, but cannot guarantee this.</p>
<p>A less obvious failure mode is calling your callback too early: many event loops compare timestamps with a &quot;elapsed delay &gt;= requested delay&quot;, but this can cause your callback to be invoked much earlier than you would expect.</p>
<p>To see why, imagine a system with a clock that only offers full second resolution (think windows if you can't come up with a broken enough OS yourself). If you schedule a one-second timer at the time 500.9, then the event loop will schedule your timeout to elapse at a system time of 500 (500.9 truncated to the resolution) + 1, or 501.</p>
<p>If an event library looks at the timeout 0.1s later, it will see &quot;501 &gt;= 501&quot; and invoke the callback 0.1s after it was started, even though a one-second delay was requested - this is being &quot;too early&quot;, despite best intentions.</p>
<p>This is the reason why libev will never invoke the callback if the elapsed delay equals the requested delay, but only when the elapsed delay is larger than the requested delay. In the example above, libev would only invoke the callback at system time 502, or 1.1s after the timer was started.</p>
<p>So, while libev cannot guarantee that your callback will be invoked exactly when requested, it <i>can</i> and <i>does</i> guarantee that the requested delay has actually elapsed, or in other words, it always errs on the &quot;too late&quot; side of things.</p>
<p><i>The special problem of time updates</i></p>
<p>Establishing the current time is a costly operation (it usually takes at least one system call): EV therefore updates its idea of the current time only before and after &quot;ev_run&quot; collects new events, which causes a growing difference between &quot;ev_now ()&quot; and &quot;ev_time ()&quot; when handling lots of events in one iteration.</p>
<p>The relative timeouts are calculated relative to the &quot;ev_now ()&quot; time. This is usually the right thing as this timestamp refers to the time of the event triggering whatever timeout you are modifying/starting. If you suspect event processing to be delayed and you <i>need</i> to base the timeout on the current time, use something like the following to adjust for it:</p>

<pre>   ev_timer_set (&amp;timer, after + (ev_time () - ev_now ()), 0.);
</pre>
<p>If the event loop is suspended for a long time, you can also force an update of the time returned by &quot;ev_now ()&quot; by calling &quot;ev_now_update ()&quot;, although that will push the event time of all outstanding events further into the future.</p>
<p><i>The special problem of unsynchronised clocks</i></p>
<p>Modern systems have a variety of clocks - libev itself uses the normal &quot;wall clock&quot; clock and, if available, the monotonic clock (to avoid time jumps).</p>
<p>Neither of these clocks is synchronised with each other or any other clock on the system, so &quot;ev_time ()&quot; might return a considerably different time than &quot;gettimeofday ()&quot; or &quot;time ()&quot;. On a GNU/Linux system, for example, a call to &quot;gettimeofday&quot; might return a second count that is one higher than a directly following call to &quot;time&quot;.</p>
<p>The moral of this is to only compare libev-related timestamps with &quot;ev_time ()&quot; and &quot;ev_now ()&quot;, at least if you want better precision than a second or so.</p>
<p>One more problem arises due to this lack of synchronisation: if libev uses the system monotonic clock and you compare timestamps from &quot;ev_time&quot; or &quot;ev_now&quot; from when you started your timer and when your callback is invoked, you will find that sometimes the callback is a bit &quot;early&quot;.</p>
<p>This is because &quot;ev_timer&quot;s work in real time, not wall clock time, so libev makes sure your callback is not invoked before the delay happened, <i>measured according to the real time</i>, not the system clock.</p>
<p>If your timeouts are based on a physical timescale (e.g. &quot;time out this connection after 100 seconds&quot;) then this shouldn't bother you as it is exactly the right behaviour.</p>
<p>If you want to compare wall clock/system timestamps to your timers, then you need to use &quot;ev_periodic&quot;s, as these are based on the wall clock time, where your comparisons will always generate correct results.</p>
<p><i>The special problems of suspended animation</i></p>
<p>When you leave the server world it is quite customary to hit machines that can suspend/hibernate - what happens to the clocks during such a suspend?</p>
<p>Some quick tests made with a Linux 2.6.28 indicate that a suspend freezes all processes, while the clocks (&quot;times&quot;, &quot;CLOCK_MONOTONIC&quot;) continue to run until the system is suspended, but they will not advance while the system is suspended. That means, on resume, it will be as if the program was frozen for a few seconds, but the suspend time will not be counted towards &quot;ev_timer&quot; when a monotonic clock source is used. The real time clock advanced as expected, but if it is used as sole clocksource, then a long suspend would be detected as a time jump by libev, and timers would be adjusted accordingly.</p>
<p>I would not be surprised to see different behaviour in different between operating systems, OS versions or even different hardware.</p>
<p>The other form of suspend (job control, or sending a SIGSTOP) will see a time jump in the monotonic clocks and the realtime clock. If the program is suspended for a very long time, and monotonic clock sources are in use, then you can expect &quot;ev_timer&quot;s to expire as the full suspension time will be counted towards the timers. When no monotonic clock source is in use, then libev will again assume a timejump and adjust accordingly.</p>
<p>It might be beneficial for this latter case to call &quot;ev_suspend&quot; and &quot;ev_resume&quot; in code that handles &quot;SIGTSTP&quot;, to at least get deterministic behaviour in this case (you can do nothing against &quot;SIGSTOP&quot;).</p>
<p><i>Watcher-Specific Functions and Data Members</i></p>
<dl> 
<dt>ev_timer_init (ev_timer *, callback, ev_tstamp after, ev_tstamp repeat)</dt> 
 
<dt>ev_timer_set (ev_timer *, ev_tstamp after, ev_tstamp repeat)</dt> 
<dd>Configure the timer to trigger after &quot;after&quot; seconds (fractional and negative values are supported). If &quot;repeat&quot; is 0., then it will automatically be stopped once the timeout is reached. If it is positive, then the timer will automatically be configured to trigger again &quot;repeat&quot; seconds later, again, and again, until stopped manually. <p>The timer itself will do a best-effort at avoiding drift, that is, if you configure a timer to trigger every 10 seconds, then it will normally trigger at exactly 10 second intervals. If, however, your program cannot keep up with the timer (because it takes longer than those 10 seconds to do stuff) the timer will not fire more than once per event loop iteration.</p> </dd> 
<dt>ev_timer_again (loop, ev_timer *)</dt> 
<dd>This will act as if the timer timed out, and restarts it again if it is repeating. It basically works like calling &quot;ev_timer_stop&quot;, updating the timeout to the &quot;repeat&quot; value and calling &quot;ev_timer_start&quot;. <p>The exact semantics are as in the following rules, all of which will be applied to the watcher:</p> </dd>
</dl> <dl> 
<dt>If the timer is pending, the pending status is always cleared.</dt> 
 
<dt>If the timer is started but non-repeating, stop it (as if it timed out, without invoking it).</dt> 
 
<dt>If the timer is repeating, make the &quot;repeat&quot; value the new timeout and start the timer, if necessary.</dt> 

</dl> <p>This sounds a bit complicated, see &quot;Be smart about timeouts&quot;, above, for a usage example.</p> <dl> 
<dt>ev_tstamp ev_timer_remaining (loop, ev_timer *)</dt> 
<dd>Returns the remaining time until a timer fires. If the timer is active, then this time is relative to the current event loop time, otherwise it's the timeout value currently configured. <p>That is, after an &quot;ev_timer_set (w, 5, 7)&quot;, &quot;ev_timer_remaining&quot; returns 5. When the timer is started and one second passes, &quot;ev_timer_remaining&quot; will return 4. When the timer expires and is restarted, it will return roughly 7 (likely slightly less as callback invocation takes some time, too), and so on.</p> </dd> 
<dt>ev_tstamp repeat [read-write]</dt> 
<dd>The current &quot;repeat&quot; value. Will be used each time the watcher times out or &quot;ev_timer_again&quot; is called, and determines the next timeout (if any), which is also when any modifications are taken into account.</dd>
</dl>
<p><i>Examples</i></p>
<p>Example: Create a timer that fires after 60 seconds.</p>

<pre>   static void
   one_minute_cb (struct ev_loop *loop, ev_timer *w, int revents)
   {
     .. one minute over, w is actually stopped right here
   }
   ev_timer mytimer;
   ev_timer_init (&amp;mytimer, one_minute_cb, 60., 0.);
   ev_timer_start (loop, &amp;mytimer);
</pre>
<p>Example: Create a timeout timer that times out after 10 seconds of inactivity.</p>

<pre>   static void
   timeout_cb (struct ev_loop *loop, ev_timer *w, int revents)
   {
     .. ten seconds without any activity
   }
   ev_timer mytimer;
   ev_timer_init (&amp;mytimer, timeout_cb, 0., 10.); /* note, only repeat used */
   ev_timer_again (&amp;mytimer); /* start timer */
   ev_run (loop, 0);
   // and in some piece of code that gets executed on any &quot;activity&quot;:
   // reset the timeout to start ticking again at 10 seconds
   ev_timer_again (&amp;mytimer);
</pre> <h3>&quot;ev_periodic&quot; - to cron or not to cron?</h3>
<p>Periodic watchers are also timers of a kind, but they are very versatile (and unfortunately a bit complex).</p>
<p>Unlike &quot;ev_timer&quot;, periodic watchers are not based on real time (or relative time, the physical time that passes) but on wall clock time (absolute time, the thing you can read on your calendar or clock). The difference is that wall clock time can run faster or slower than real time, and time jumps are not uncommon (e.g. when you adjust your wrist-watch).</p>
<p>You can tell a periodic watcher to trigger after some specific point in time: for example, if you tell a periodic watcher to trigger &quot;in 10 seconds&quot; (by specifying e.g. &quot;ev_now () + 10.&quot;, that is, an absolute time not a delay) and then reset your system clock to January of the previous year, then it will take a year or more to trigger the event (unlike an &quot;ev_timer&quot;, which would still trigger roughly 10 seconds after starting it, as it uses a relative timeout).</p>
<p>&quot;ev_periodic&quot; watchers can also be used to implement vastly more complex timers, such as triggering an event on each &quot;midnight, local time&quot;, or other complicated rules. This cannot easily be done with &quot;ev_timer&quot; watchers, as those cannot react to time jumps.</p>
<p>As with timers, the callback is guaranteed to be invoked only when the point in time where it is supposed to trigger has passed. If multiple timers become ready during the same loop iteration then the ones with earlier time-out values are invoked before ones with later time-out values (but this is no longer true when a callback calls &quot;ev_run&quot; recursively).</p>
<p><i>Watcher-Specific Functions and Data Members</i></p>
<dl> 
<dt>ev_periodic_init (ev_periodic *, callback, ev_tstamp offset, ev_tstamp interval, reschedule_cb)</dt> 
 
<dt>ev_periodic_set (ev_periodic *, ev_tstamp offset, ev_tstamp interval, reschedule_cb)</dt> 
<dd>Lots of arguments, let's sort it out... There are basically three modes of operation, and we will explain them from simplest to most complex:</dd>
</dl> <ul> <li>absolute timer (offset = absolute time, interval = 0, reschedule_cb = 0) <p>In this configuration the watcher triggers an event after the wall clock time &quot;offset&quot; has passed. It will not repeat and will not adjust when a time jump occurs, that is, if it is to be run at January 1st 2011 then it will be stopped and invoked when the system clock reaches or surpasses this point in time.</p> </li> <li>repeating interval timer (offset = offset within interval, interval &gt; 0, reschedule_cb = 0) <p>In this mode the watcher will always be scheduled to time out at the next &quot;offset + N * interval&quot; time (for some integer N, which can also be negative) and then repeat, regardless of any time jumps. The &quot;offset&quot; argument is merely an offset into the &quot;interval&quot; periods.</p> <p>This can be used to create timers that do not drift with respect to the system clock, for example, here is an &quot;ev_periodic&quot; that triggers each hour, on the hour (with respect to UTC):</p>  <pre>   ev_periodic_set (&amp;periodic, 0., 3600., 0);
    </pre> <p>This doesn't mean there will always be 3600 seconds in between triggers, but only that the callback will be called when the system time shows a full hour (UTC), or more correctly, when the system time is evenly divisible by 3600.</p> <p>Another way to think about it (for the mathematically inclined) is that &quot;ev_periodic&quot; will try to run the callback in this mode at the next possible time where &quot;time = offset (mod interval)&quot;, regardless of any time jumps.</p> <p>The &quot;interval&quot; <i>MUST</i> be positive, and for numerical stability, the interval value should be higher than &quot;1/8192&quot; (which is around 100 microseconds) and &quot;offset&quot; should be higher than 0 and should have at most a similar magnitude as the current time (say, within a factor of ten). Typical values for offset are, in fact, 0 or something between 0 and &quot;interval&quot;, which is also the recommended range.</p> <p>Note also that there is an upper limit to how often a timer can fire (CPU speed for example), so if &quot;interval&quot; is very small then timing stability will of course deteriorate. Libev itself tries to be exact to be about one millisecond (if the OS supports it and the machine is fast enough).</p> </li> <li>manual reschedule mode (offset ignored, interval ignored, reschedule_cb = callback) <p>In this mode the values for &quot;interval&quot; and &quot;offset&quot; are both being ignored. Instead, each time the periodic watcher gets scheduled, the reschedule callback will be called with the watcher as first, and the current time as second argument.</p> <p>NOTE: <i>This callback MUST NOT stop or destroy any periodic watcher, ever,</i> <i>or make ANY other event loop modifications whatsoever, unless explicitly</i> <i>allowed by documentation here</i>.</p> <p>If you need to stop it, return &quot;now + 1e30&quot; (or so, fudge fudge) and stop it afterwards (e.g. by starting an &quot;ev_prepare&quot; watcher, which is the only event loop modification you are allowed to do).</p> <p>The callback prototype is &quot;ev_tstamp (*reschedule_cb)(ev_periodic *w, ev_tstamp now)&quot;, e.g.:</p>  <pre>   static ev_tstamp
   my_rescheduler (ev_periodic *w, ev_tstamp now)
   {
     return now + 60.;
   }
    </pre> <p>It must return the next time to trigger, based on the passed time value (that is, the lowest time value larger than to the second argument). It will usually be called just before the callback will be triggered, but might be called at other times, too.</p> <p>NOTE: <i>This callback must always return a time that is higher than or</i> <i>equal to the passed </i><i>&quot;now&quot;</i><i> value</i>.</p> <p>This can be used to create very complex timers, such as a timer that triggers on &quot;next midnight, local time&quot;. To do this, you would calculate the next midnight after &quot;now&quot; and return the timestamp value for this. Here is a (completely untested, no error checking) example on how to do this:</p>  <pre>   #include &lt;time.h&gt;
   static ev_tstamp
   my_rescheduler (ev_periodic *w, ev_tstamp now)
   {
     time_t tnow = (time_t)now;
     struct tm tm;
     localtime_r (&amp;tnow, &amp;tm);
     tm.tm_sec = tm.tm_min = tm.tm_hour = 0; // midnight current day
     ++tm.tm_mday; // midnight next day
     return mktime (&amp;tm);
   }
    </pre> <p>Note: this code might run into trouble on days that have more then two midnights (beginning and end).</p> </li>
</ul> 
<dl> 
<dt>ev_periodic_again (loop, ev_periodic *)</dt> 
<dd>Simply stops and restarts the periodic watcher again. This is only useful when you changed some parameters or the reschedule callback would return a different time than the last time it was called (e.g. in a crond like program when the crontabs have changed).</dd> 
<dt>ev_tstamp ev_periodic_at (ev_periodic *)</dt> 
<dd>When active, returns the absolute time that the watcher is supposed to trigger next. This is not the same as the &quot;offset&quot; argument to &quot;ev_periodic_set&quot;, but indeed works even in interval and manual rescheduling modes.</dd> 
<dt>ev_tstamp offset [read-write]</dt> 
<dd>When repeating, this contains the offset value, otherwise this is the absolute point in time (the &quot;offset&quot; value passed to &quot;ev_periodic_set&quot;, although libev might modify this value for better numerical stability). <p>Can be modified any time, but changes only take effect when the periodic timer fires or &quot;ev_periodic_again&quot; is being called.</p> </dd> 
<dt>ev_tstamp interval [read-write]</dt> 
<dd>The current interval value. Can be modified any time, but changes only take effect when the periodic timer fires or &quot;ev_periodic_again&quot; is being called.</dd> 
<dt>ev_tstamp (*reschedule_cb)(ev_periodic *w, ev_tstamp now) [read-write]</dt> 
<dd>The current reschedule callback, or 0, if this functionality is switched off. Can be changed any time, but changes only take effect when the periodic timer fires or &quot;ev_periodic_again&quot; is being called.</dd>
</dl>
<p><i>Examples</i></p>
<p>Example: Call a callback every hour, or, more precisely, whenever the system time is divisible by 3600. The callback invocation times have potentially a lot of jitter, but good long-term stability.</p>

<pre>   static void
   clock_cb (struct ev_loop *loop, ev_periodic *w, int revents)
   {
     ... its now a full hour (UTC, or TAI or whatever your clock follows)
   }
   ev_periodic hourly_tick;
   ev_periodic_init (&amp;hourly_tick, clock_cb, 0., 3600., 0);
   ev_periodic_start (loop, &amp;hourly_tick);
</pre>
<p>Example: The same as above, but use a reschedule callback to do it:</p>

<pre>   #include &lt;math.h&gt;
   static ev_tstamp
   my_scheduler_cb (ev_periodic *w, ev_tstamp now)
   {
     return now + (3600. - fmod (now, 3600.));
   }
   ev_periodic_init (&amp;hourly_tick, clock_cb, 0., 0., my_scheduler_cb);
</pre>
<p>Example: Call a callback every hour, starting now:</p>

<pre>   ev_periodic hourly_tick;
   ev_periodic_init (&amp;hourly_tick, clock_cb,
                     fmod (ev_now (loop), 3600.), 3600., 0);
   ev_periodic_start (loop, &amp;hourly_tick);
</pre> <h3>&quot;ev_signal&quot; - signal me when a signal gets signalled!</h3>
<p>Signal watchers will trigger an event when the process receives a specific signal one or more times. Even though signals are very asynchronous, libev will try its best to deliver signals synchronously, i.e. as part of the normal event processing, like any other event.</p>
<p>If you want signals to be delivered truly asynchronously, just use &quot;sigaction&quot; as you would do without libev and forget about sharing the signal. You can even use &quot;ev_async&quot; from a signal handler to synchronously wake up an event loop.</p>
<p>You can configure as many watchers as you like for the same signal, but only within the same loop, i.e. you can watch for &quot;SIGINT&quot; in your default loop and for &quot;SIGIO&quot; in another loop, but you cannot watch for &quot;SIGINT&quot; in both the default loop and another loop at the same time. At the moment, &quot;SIGCHLD&quot; is permanently tied to the default loop.</p>
<p>Only after the first watcher for a signal is started will libev actually register something with the kernel. It thus coexists with your own signal handlers as long as you don't register any with libev for the same signal.</p>
<p>If possible and supported, libev will install its handlers with &quot;SA_RESTART&quot; (or equivalent) behaviour enabled, so system calls should not be unduly interrupted. If you have a problem with system calls getting interrupted by signals you can block all signals in an &quot;ev_check&quot; watcher and unblock them in an &quot;ev_prepare&quot; watcher.</p>
<p><i>The special problem of inheritance over fork/execve/pthread_create</i></p>
<p>Both the signal mask (&quot;sigprocmask&quot;) and the signal disposition (&quot;sigaction&quot;) are unspecified after starting a signal watcher (and after stopping it again), that is, libev might or might not block the signal, and might or might not set or restore the installed signal handler (but see &quot;EVFLAG_NOSIGMASK&quot;).</p>
<p>While this does not matter for the signal disposition (libev never sets signals to &quot;SIG_IGN&quot;, so handlers will be reset to &quot;SIG_DFL&quot; on &quot;execve&quot;), this matters for the signal mask: many programs do not expect certain signals to be blocked.</p>
<p>This means that before calling &quot;exec&quot; (from the child) you should reset the signal mask to whatever &quot;default&quot; you expect (all clear is a good choice usually).</p>
<p>The simplest way to ensure that the signal mask is reset in the child is to install a fork handler with &quot;pthread_atfork&quot; that resets it. That will catch fork calls done by libraries (such as the libc) as well.</p>
<p>In current versions of libev, the signal will not be blocked indefinitely unless you use the &quot;signalfd&quot; API (&quot;EV_SIGNALFD&quot;). While this reduces the window of opportunity for problems, it will not go away, as libev <i>has</i> to modify the signal mask, at least temporarily.</p>
<p>So I can't stress this enough: <i>If you do not reset your signal mask when</i> <i>you expect it to be empty, you have a race condition in your code</i>. This is not a libev-specific thing, this is true for most event libraries.</p>
<p><i>The special problem of threads signal handling</i></p>
<p>POSIX threads has problematic signal handling semantics, specifically, a lot of functionality (sigfd, sigwait etc.) only really works if all threads in a process block signals, which is hard to achieve.</p>
<p>When you want to use sigwait (or mix libev signal handling with your own for the same signals), you can tackle this problem by globally blocking all signals before creating any threads (or creating them with a fully set sigprocmask) and also specifying the &quot;EVFLAG_NOSIGMASK&quot; when creating loops. Then designate one thread as &quot;signal receiver thread&quot; which handles these signals. You can pass on any signals that libev might be interested in by calling &quot;ev_feed_signal&quot;.</p>
<p><i>Watcher-Specific Functions and Data Members</i></p>
<dl> 
<dt>ev_signal_init (ev_signal *, callback, int signum)</dt> 
 
<dt>ev_signal_set (ev_signal *, int signum)</dt> 
<dd>Configures the watcher to trigger on the given signal number (usually one of the &quot;SIGxxx&quot; constants).</dd> 
<dt>int signum [read-only]</dt> 
<dd>The signal the watcher watches out for.</dd>
</dl>
<p><i>Examples</i></p>
<p>Example: Try to exit cleanly on SIGINT.</p>

<pre>   static void
   sigint_cb (struct ev_loop *loop, ev_signal *w, int revents)
   {
     ev_break (loop, EVBREAK_ALL);
   }
   ev_signal signal_watcher;
   ev_signal_init (&amp;signal_watcher, sigint_cb, SIGINT);
   ev_signal_start (loop, &amp;signal_watcher);
</pre> <h3>&quot;ev_child&quot; - watch out for process status changes</h3>
<p>Child watchers trigger when your process receives a SIGCHLD in response to some child status changes (most typically when a child of yours dies or exits). It is permissible to install a child watcher <i>after</i> the child has been forked (which implies it might have already exited), as long as the event loop isn't entered (or is continued from a watcher), i.e., forking and then immediately registering a watcher for the child is fine, but forking and registering a watcher a few event loop iterations later or in the next callback invocation is not.</p>
<p>Only the default event loop is capable of handling signals, and therefore you can only register child watchers in the default event loop.</p>
<p>Due to some design glitches inside libev, child watchers will always be handled at maximum priority (their priority is set to &quot;EV_MAXPRI&quot; by libev)</p>
<p><i>Process Interaction</i></p>
<p>Libev grabs &quot;SIGCHLD&quot; as soon as the default event loop is initialised. This is necessary to guarantee proper behaviour even if the first child watcher is started after the child exits. The occurrence of &quot;SIGCHLD&quot; is recorded asynchronously, but child reaping is done synchronously as part of the event loop processing. Libev always reaps all children, even ones not watched.</p>
<p><i>Overriding the Built-In Processing</i></p>
<p>Libev offers no special support for overriding the built-in child processing, but if your application collides with libev's default child handler, you can override it easily by installing your own handler for &quot;SIGCHLD&quot; after initialising the default loop, and making sure the default loop never gets destroyed. You are encouraged, however, to use an event-based approach to child reaping and thus use libev's support for that, so other libev users can use &quot;ev_child&quot; watchers freely.</p>
<p><i>Stopping the Child Watcher</i></p>
<p>Currently, the child watcher never gets stopped, even when the child terminates, so normally one needs to stop the watcher in the callback. Future versions of libev might stop the watcher automatically when a child exit is detected (calling &quot;ev_child_stop&quot; twice is not a problem).</p>
<p><i>Watcher-Specific Functions and Data Members</i></p>
<dl> 
<dt>ev_child_init (ev_child *, callback, int pid, int trace)</dt> 
 
<dt>ev_child_set (ev_child *, int pid, int trace)</dt> 
<dd>Configures the watcher to wait for status changes of process &quot;pid&quot; (or <i>any</i> process if &quot;pid&quot; is specified as 0). The callback can look at the &quot;rstatus&quot; member of the &quot;ev_child&quot; watcher structure to see the status word (use the macros from &quot;sys/wait.h&quot; and see your systems &quot;waitpid&quot; documentation). The &quot;rpid&quot; member contains the pid of the process causing the status change. &quot;trace&quot; must be either 0 (only activate the watcher when the process terminates) or 1 (additionally activate the watcher when the process is stopped or continued).</dd> 
<dt>int pid [read-only]</dt> 
<dd>The process id this watcher watches out for, or 0, meaning any process id.</dd> 
<dt>int rpid [read-write]</dt> 
<dd>The process id that detected a status change.</dd> 
<dt>int rstatus [read-write]</dt> 
<dd>The process exit/trace status caused by &quot;rpid&quot; (see your systems &quot;waitpid&quot; and &quot;sys/wait.h&quot; documentation for details).</dd>
</dl>
<p><i>Examples</i></p>
<p>Example: fork() a new process and install a child handler to wait for its completion.</p>

<pre>   ev_child cw;
   static void
   child_cb (EV_P_ ev_child *w, int revents)
   {
     ev_child_stop (EV_A_ w);
     printf (&quot;process %d exited with status %x\n&quot;, w-&gt;rpid, w-&gt;rstatus);
   }
   pid_t pid = fork ();
   if (pid &lt; 0)
     // error
   else if (pid == 0)
     {
       // the forked child executes here
       exit (1);
     }
   else
     {
       ev_child_init (&amp;cw, child_cb, pid, 0);
       ev_child_start (EV_DEFAULT_ &amp;cw);
     }
</pre> <h3>&quot;ev_stat&quot; - did the file attributes just change?</h3>
<p>This watches a file system path for attribute changes. That is, it calls &quot;stat&quot; on that path in regular intervals (or when the OS says it changed) and sees if it changed compared to the last time, invoking the callback if it did. Starting the watcher &quot;stat&quot;'s the file, so only changes that happen after the watcher has been started will be reported.</p>
<p>The path does not need to exist: changing from &quot;path exists&quot; to &quot;path does not exist&quot; is a status change like any other. The condition &quot;path does not exist&quot; (or more correctly &quot;path cannot be stat'ed&quot;) is signified by the &quot;st_nlink&quot; field being zero (which is otherwise always forced to be at least one) and all the other fields of the stat buffer having unspecified contents.</p>
<p>The path <i>must not</i> end in a slash or contain special components such as &quot;.&quot; or &quot;..&quot;. The path <i>should</i> be absolute: If it is relative and your working directory changes, then the behaviour is undefined.</p>
<p>Since there is no portable change notification interface available, the portable implementation simply calls <a href="/docs/linux/man/2-stat/">stat</a>(2) regularly on the path to see if it changed somehow. You can specify a recommended polling interval for this case. If you specify a polling interval of 0 (highly recommended!) then a <i>suitable, unspecified default</i> value will be used (which you can expect to be around five seconds, although this might change dynamically). Libev will also impose a minimum interval which is currently around 0.1, but that's usually overkill.</p>
<p>This watcher type is not meant for massive numbers of stat watchers, as even with OS-supported change notifications, this can be resource-intensive.</p>
<p>At the time of this writing, the only OS-specific interface implemented is the Linux inotify interface (implementing kqueue support is left as an exercise for the reader. Note, however, that the author sees no way of implementing &quot;ev_stat&quot; semantics with kqueue, except as a hint).</p>
<p><i>ABI Issues (Largefile Support)</i></p>
<p>Libev by default (unless the user overrides this) uses the default compilation environment, which means that on systems with large file support disabled by default, you get the 32 bit version of the stat structure. When using the library from programs that change the ABI to use 64 bit file offsets the programs will fail. In that case you have to compile libev with the same flags to get binary compatibility. This is obviously the case with any flags that change the ABI, but the problem is most noticeably displayed with ev_stat and large file support.</p>
<p>The solution for this is to lobby your distribution maker to make large file interfaces available by default (as e.g. FreeBSD does) and not optional. Libev cannot simply switch on large file support because it has to exchange stat structures with application programs compiled using the default compilation environment.</p>
<p><i>Inotify and Kqueue</i></p>
<p>When &quot;inotify (7)&quot; support has been compiled into libev and present at runtime, it will be used to speed up change detection where possible. The inotify descriptor will be created lazily when the first &quot;ev_stat&quot; watcher is being started.</p>
<p>Inotify presence does not change the semantics of &quot;ev_stat&quot; watchers except that changes might be detected earlier, and in some cases, to avoid making regular &quot;stat&quot; calls. Even in the presence of inotify support there are many cases where libev has to resort to regular &quot;stat&quot; polling, but as long as kernel 2.6.25 or newer is used (2.6.24 and older have too many bugs), the path exists (i.e. stat succeeds), and the path resides on a local filesystem (libev currently assumes only ext2/3, jfs, reiserfs and xfs are fully working) libev usually gets away without polling.</p>
<p>There is no support for kqueue, as apparently it cannot be used to implement this functionality, due to the requirement of having a file descriptor open on the object at all times, and detecting renames, unlinks etc. is difficult.</p>
<p><i>&quot;stat ()&quot;</i><i> is a synchronous operation</i></p>
<p>Libev doesn't normally do any kind of I/O itself, and so is not blocking the process. The exception are &quot;ev_stat&quot; watchers - those call &quot;stat ()&quot;, which is a synchronous operation.</p>
<p>For local paths, this usually doesn't matter: unless the system is very busy or the intervals between stat's are large, a stat call will be fast, as the path data is usually in memory already (except when starting the watcher).</p>
<p>For networked file systems, calling &quot;stat ()&quot; can block an indefinite time due to network issues, and even under good conditions, a stat call often takes multiple milliseconds.</p>
<p>Therefore, it is best to avoid using &quot;ev_stat&quot; watchers on networked paths, although this is fully supported by libev.</p>
<p><i>The special problem of stat time resolution</i></p>
<p>The &quot;stat ()&quot; system call only supports full-second resolution portably, and even on systems where the resolution is higher, most file systems still only support whole seconds.</p>
<p>That means that, if the time is the only thing that changes, you can easily miss updates: on the first update, &quot;ev_stat&quot; detects a change and calls your callback, which does something. When there is another update within the same second, &quot;ev_stat&quot; will be unable to detect unless the stat data does change in other ways (e.g. file size).</p>
<p>The solution to this is to delay acting on a change for slightly more than a second (or till slightly after the next full second boundary), using a roughly one-second-delay &quot;ev_timer&quot; (e.g. &quot;ev_timer_set (w, 0., 1.02); ev_timer_again (loop, w)&quot;).</p>
<p>The .02 offset is added to work around small timing inconsistencies of some operating systems (where the second counter of the current time might be be delayed. One such system is the Linux kernel, where a call to &quot;gettimeofday&quot; might return a timestamp with a full second later than a subsequent &quot;time&quot; call - if the equivalent of &quot;time ()&quot; is used to update file times then there will be a small window where the kernel uses the previous second to update file times but libev might already execute the timer callback).</p>
<p><i>Watcher-Specific Functions and Data Members</i></p>
<dl> 
<dt>ev_stat_init (ev_stat *, callback, const char *path, ev_tstamp interval)</dt> 
 
<dt>ev_stat_set (ev_stat *, const char *path, ev_tstamp interval)</dt> 
<dd>Configures the watcher to wait for status changes of the given &quot;path&quot;. The &quot;interval&quot; is a hint on how quickly a change is expected to be detected and should normally be specified as 0 to let libev choose a suitable value. The memory pointed to by &quot;path&quot; must point to the same path for as long as the watcher is active. <p>The callback will receive an &quot;EV_STAT&quot; event when a change was detected, relative to the attributes at the time the watcher was started (or the last change was detected).</p> </dd> 
<dt>ev_stat_stat (loop, ev_stat *)</dt> 
<dd>Updates the stat buffer immediately with new values. If you change the watched path in your callback, you could call this function to avoid detecting this change (while introducing a race condition if you are not the only one changing the path). Can also be useful simply to find out the new values.</dd> 
<dt>ev_statdata attr [read-only]</dt> 
<dd>The most-recently detected attributes of the file. Although the type is &quot;ev_statdata&quot;, this is usually the (or one of the) &quot;struct stat&quot; types suitable for your system, but you can only rely on the POSIX-standardised members to be present. If the &quot;st_nlink&quot; member is 0, then there was some error while &quot;stat&quot;ing the file.</dd> 
<dt>ev_statdata prev [read-only]</dt> 
<dd>The previous attributes of the file. The callback gets invoked whenever &quot;prev&quot; != &quot;attr&quot;, or, more precisely, one or more of these members differ: &quot;st_dev&quot;, &quot;st_ino&quot;, &quot;st_mode&quot;, &quot;st_nlink&quot;, &quot;st_uid&quot;, &quot;st_gid&quot;, &quot;st_rdev&quot;, &quot;st_size&quot;, &quot;st_atime&quot;, &quot;st_mtime&quot;, &quot;st_ctime&quot;.</dd> 
<dt>ev_tstamp interval [read-only]</dt> 
<dd>The specified interval.</dd> 
<dt>const char *path [read-only]</dt> 
<dd>The file system path that is being watched.</dd>
</dl>
<p><i>Examples</i></p>
<p>Example: Watch &quot;/etc/passwd&quot; for attribute changes.</p>

<pre>   static void
   passwd_cb (struct ev_loop *loop, ev_stat *w, int revents)
   {
     /* /etc/passwd changed in some way */
     if (w-&gt;attr.st_nlink)
       {
         printf (&quot;passwd current size  %ld\n&quot;, (long)w-&gt;attr.st_size);
         printf (&quot;passwd current atime %ld\n&quot;, (long)w-&gt;attr.st_mtime);
         printf (&quot;passwd current mtime %ld\n&quot;, (long)w-&gt;attr.st_mtime);
       }
     else
       /* you shalt not abuse printf for puts */
       puts (&quot;wow, /etc/passwd is not there, expect problems. &quot;
             &quot;if this is windows, they already arrived\n&quot;);
   }
   ...
   ev_stat passwd;
   ev_stat_init (&amp;passwd, passwd_cb, &quot;/etc/passwd&quot;, 0.);
   ev_stat_start (loop, &amp;passwd);
</pre>
<p>Example: Like above, but additionally use a one-second delay so we do not miss updates (however, frequent updates will delay processing, too, so one might do the work both on &quot;ev_stat&quot; callback invocation <i>and</i> on &quot;ev_timer&quot; callback invocation).</p>

<pre>   static ev_stat passwd;
   static ev_timer timer;
   static void
   timer_cb (EV_P_ ev_timer *w, int revents)
   {
     ev_timer_stop (EV_A_ w);
     /* now it's one second after the most recent passwd change */
   }
   static void
   stat_cb (EV_P_ ev_stat *w, int revents)
   {
     /* reset the one-second timer */
     ev_timer_again (EV_A_ &amp;timer);
   }
   ...
   ev_stat_init (&amp;passwd, stat_cb, &quot;/etc/passwd&quot;, 0.);
   ev_stat_start (loop, &amp;passwd);
   ev_timer_init (&amp;timer, timer_cb, 0., 1.02);
</pre> <h3>&quot;ev_idle&quot; - when you've got nothing better to do...</h3>
<p>Idle watchers trigger events when no other events of the same or higher priority are pending (prepare, check and other idle watchers do not count as receiving &quot;events&quot;).</p>
<p>That is, as long as your process is busy handling sockets or timeouts (or even signals, imagine) of the same or higher priority it will not be triggered. But when your process is idle (or only lower-priority watchers are pending), the idle watchers are being called once per event loop iteration - until stopped, that is, or your process receives more events and becomes busy again with higher priority stuff.</p>
<p>The most noteworthy effect is that as long as any idle watchers are active, the process will not block when waiting for new events.</p>
<p>Apart from keeping your process non-blocking (which is a useful effect on its own sometimes), idle watchers are a good place to do &quot;pseudo-background processing&quot;, or delay processing stuff to after the event loop has handled all outstanding events.</p>
<p><i>Abusing an </i><i>&quot;ev_idle&quot;</i><i> watcher for its side-effect</i></p>
<p>As long as there is at least one active idle watcher, libev will never sleep unnecessarily. Or in other words, it will loop as fast as possible. For this to work, the idle watcher doesn't need to be invoked at all - the lowest priority will do.</p>
<p>This mode of operation can be useful together with an &quot;ev_check&quot; watcher, to do something on each event loop iteration - for example to balance load between different connections.</p>
<p>See &quot;Abusing an ev_check watcher for its side-effect&quot; for a longer example.</p>
<p><i>Watcher-Specific Functions and Data Members</i></p>
<dl> 
<dt>ev_idle_init (ev_idle *, callback)</dt> 
<dd>Initialises and configures the idle watcher - it has no parameters of any kind. There is a &quot;ev_idle_set&quot; macro, but using it is utterly pointless, believe me.</dd>
</dl>
<p><i>Examples</i></p>
<p>Example: Dynamically allocate an &quot;ev_idle&quot; watcher, start it, and in the callback, free it. Also, use no error checking, as usual.</p>

<pre>   static void
   idle_cb (struct ev_loop *loop, ev_idle *w, int revents)
   {
     // stop the watcher
     ev_idle_stop (loop, w);
     // now we can free it
     free (w);
     // now do something you wanted to do when the program has
     // no longer anything immediate to do.
   }
   ev_idle *idle_watcher = malloc (sizeof (ev_idle));
   ev_idle_init (idle_watcher, idle_cb);
   ev_idle_start (loop, idle_watcher);
</pre> <h3>&quot;ev_prepare&quot; and &quot;ev_check&quot; - customise your event loop!</h3>
<p>Prepare and check watchers are often (but not always) used in pairs: prepare watchers get invoked before the process blocks and check watchers afterwards.</p>
<p>You <i>must not</i> call &quot;ev_run&quot; (or similar functions that enter the current event loop) or &quot;ev_loop_fork&quot; from either &quot;ev_prepare&quot; or &quot;ev_check&quot; watchers. Other loops than the current one are fine, however. The rationale behind this is that you do not need to check for recursion in those watchers, i.e. the sequence will always be &quot;ev_prepare&quot;, blocking, &quot;ev_check&quot; so if you have one watcher of each kind they will always be called in pairs bracketing the blocking call.</p>
<p>Their main purpose is to integrate other event mechanisms into libev and their use is somewhat advanced. They could be used, for example, to track variable changes, implement your own watchers, integrate net-snmp or a coroutine library and lots more. They are also occasionally useful if you cache some data and want to flush it before blocking (for example, in X programs you might want to do an &quot;XFlush ()&quot; in an &quot;ev_prepare&quot; watcher).</p>
<p>This is done by examining in each prepare call which file descriptors need to be watched by the other library, registering &quot;ev_io&quot; watchers for them and starting an &quot;ev_timer&quot; watcher for any timeouts (many libraries provide exactly this functionality). Then, in the check watcher, you check for any events that occurred (by checking the pending status of all watchers and stopping them) and call back into the library. The I/O and timer callbacks will never actually be called (but must be valid nevertheless, because you never know, you know?).</p>
<p>As another example, the Perl Coro module uses these hooks to integrate coroutines into libev programs, by yielding to other active coroutines during each prepare and only letting the process block if no coroutines are ready to run (it's actually more complicated: it only runs coroutines with priority higher than or equal to the event loop and one coroutine of lower priority, but only once, using idle watchers to keep the event loop from blocking if lower-priority coroutines are active, thus mapping low-priority coroutines to idle/background tasks).</p>
<p>When used for this purpose, it is recommended to give &quot;ev_check&quot; watchers highest (&quot;EV_MAXPRI&quot;) priority, to ensure that they are being run before any other watchers after the poll (this doesn't matter for &quot;ev_prepare&quot; watchers).</p>
<p>Also, &quot;ev_check&quot; watchers (and &quot;ev_prepare&quot; watchers, too) should not activate (&quot;feed&quot;) events into libev. While libev fully supports this, they might get executed before other &quot;ev_check&quot; watchers did their job. As &quot;ev_check&quot; watchers are often used to embed other (non-libev) event loops those other event loops might be in an unusable state until their &quot;ev_check&quot; watcher ran (always remind yourself to coexist peacefully with others).</p>
<p><i>Abusing an </i><i>&quot;ev_check&quot;</i><i> watcher for its side-effect</i></p>
<p>&quot;ev_check&quot; (and less often also &quot;ev_prepare&quot;) watchers can also be useful because they are called once per event loop iteration. For example, if you want to handle a large number of connections fairly, you normally only do a bit of work for each active connection, and if there is more work to do, you wait for the next event loop iteration, so other connections have a chance of making progress.</p>
<p>Using an &quot;ev_check&quot; watcher is almost enough: it will be called on the next event loop iteration. However, that isn't as soon as possible - without external events, your &quot;ev_check&quot; watcher will not be invoked.</p>
<p>This is where &quot;ev_idle&quot; watchers come in handy - all you need is a single global idle watcher that is active as long as you have one active &quot;ev_check&quot; watcher. The &quot;ev_idle&quot; watcher makes sure the event loop will not sleep, and the &quot;ev_check&quot; watcher makes sure a callback gets invoked. Neither watcher alone can do that.</p>
<p><i>Watcher-Specific Functions and Data Members</i></p>
<dl> 
<dt>ev_prepare_init (ev_prepare *, callback)</dt> 
 
<dt>ev_check_init (ev_check *, callback)</dt> 
<dd>Initialises and configures the prepare or check watcher - they have no parameters of any kind. There are &quot;ev_prepare_set&quot; and &quot;ev_check_set&quot; macros, but using them is utterly, utterly, utterly and completely pointless.</dd>
</dl>
<p><i>Examples</i></p>
<p>There are a number of principal ways to embed other event loops or modules into libev. Here are some ideas on how to include libadns into libev (there is a Perl module named &quot;EV::ADNS&quot; that does this, which you could use as a working example. Another Perl module named &quot;EV::Glib&quot; embeds a Glib main context into libev, and finally, &quot;Glib::EV&quot; embeds EV into the Glib event loop).</p>
<p>Method 1: Add IO watchers and a timeout watcher in a prepare handler, and in a check watcher, destroy them and call into libadns. What follows is pseudo-code only of course. This requires you to either use a low priority for the check watcher or use &quot;ev_clear_pending&quot; explicitly, as the callbacks for the IO/timeout watchers might not have been called yet.</p>

<pre>   static ev_io iow [nfd];
   static ev_timer tw;
   static void
   io_cb (struct ev_loop *loop, ev_io *w, int revents)
   {
   }
   // create io watchers for each fd and a timer before blocking
   static void
   adns_prepare_cb (struct ev_loop *loop, ev_prepare *w, int revents)
   {
     int timeout = 3600000;
     struct pollfd fds [nfd];
     // actual code will need to loop here and realloc etc.
     adns_beforepoll (ads, fds, &amp;nfd, &amp;timeout, timeval_from (ev_time ()));
     /* the callback is illegal, but won't be called as we stop during check */
     ev_timer_init (&amp;tw, 0, timeout * 1e-3, 0.);
     ev_timer_start (loop, &amp;tw);
     // create one ev_io per pollfd
     for (int i = 0; i &lt; nfd; ++i)
       {
         ev_io_init (iow + i, io_cb, fds [i].fd,
           ((fds [i].events &amp; POLLIN ? EV_READ : 0)
            | (fds [i].events &amp; POLLOUT ? EV_WRITE : 0)));
         fds [i].revents = 0;
         ev_io_start (loop, iow + i);
       }
   }
   // stop all watchers after blocking
   static void
   adns_check_cb (struct ev_loop *loop, ev_check *w, int revents)
   {
     ev_timer_stop (loop, &amp;tw);
     for (int i = 0; i &lt; nfd; ++i)
       {
         // set the relevant poll flags
         // could also call adns_processreadable etc. here
         struct pollfd *fd = fds + i;
         int revents = ev_clear_pending (iow + i);
         if (revents &amp; EV_READ ) fd-&gt;revents |= fd-&gt;events &amp; POLLIN;
         if (revents &amp; EV_WRITE) fd-&gt;revents |= fd-&gt;events &amp; POLLOUT;
         // now stop the watcher
         ev_io_stop (loop, iow + i);
       }
     adns_afterpoll (adns, fds, nfd, timeval_from (ev_now (loop));
   }
</pre>
<p>Method 2: This would be just like method 1, but you run &quot;adns_afterpoll&quot; in the prepare watcher and would dispose of the check watcher.</p>
<p>Method 3: If the module to be embedded supports explicit event notification (libadns does), you can also make use of the actual watcher callbacks, and only destroy/create the watchers in the prepare watcher.</p>

<pre>   static void
   timer_cb (EV_P_ ev_timer *w, int revents)
   {
     adns_state ads = (adns_state)w-&gt;data;
     update_now (EV_A);
     adns_processtimeouts (ads, &amp;tv_now);
   }
   static void
   io_cb (EV_P_ ev_io *w, int revents)
   {
     adns_state ads = (adns_state)w-&gt;data;
     update_now (EV_A);
     if (revents &amp; EV_READ ) adns_processreadable  (ads, w-&gt;fd, &amp;tv_now);
     if (revents &amp; EV_WRITE) adns_processwriteable (ads, w-&gt;fd, &amp;tv_now);
   }
   // do not ever call adns_afterpoll
</pre>
<p>Method 4: Do not use a prepare or check watcher because the module you want to embed is not flexible enough to support it. Instead, you can override their poll function. The drawback with this solution is that the main loop is now no longer controllable by EV. The &quot;Glib::EV&quot; module uses this approach, effectively embedding EV as a client into the horrible libglib event loop.</p>

<pre>   static gint
   event_poll_func (GPollFD *fds, guint nfds, gint timeout)
   {
     int got_events = 0;
     for (n = 0; n &lt; nfds; ++n)
       // create/start io watcher that sets the relevant bits in fds[n] and increment got_events
     if (timeout &gt;= 0)
       // create/start timer
     // poll
     ev_run (EV_A_ 0);
     // stop timer again
     if (timeout &gt;= 0)
       ev_timer_stop (EV_A_ &amp;to);
     // stop io watchers again - their callbacks should have set
     for (n = 0; n &lt; nfds; ++n)
       ev_io_stop (EV_A_ iow [n]);
     return got_events;
   }
</pre> <h3>&quot;ev_embed&quot; - when one backend isn't enough...</h3>
<p>This is a rather advanced watcher type that lets you embed one event loop into another (currently only &quot;ev_io&quot; events are supported in the embedded loop, other types of watchers might be handled in a delayed or incorrect fashion and must not be used).</p>
<p>There are primarily two reasons you would want that: work around bugs and prioritise I/O.</p>
<p>As an example for a bug workaround, the kqueue backend might only support sockets on some platform, so it is unusable as generic backend, but you still want to make use of it because you have many sockets and it scales so nicely. In this case, you would create a kqueue-based loop and embed it into your default loop (which might use e.g. poll). Overall operation will be a bit slower because first libev has to call &quot;poll&quot; and then &quot;kevent&quot;, but at least you can use both mechanisms for what they are best: &quot;kqueue&quot; for scalable sockets and &quot;poll&quot; if you want it to work :)</p>
<p>As for prioritising I/O: under rare circumstances you have the case where some fds have to be watched and handled very quickly (with low latency), and even priorities and idle watchers might have too much overhead. In this case you would put all the high priority stuff in one loop and all the rest in a second one, and embed the second one in the first.</p>
<p>As long as the watcher is active, the callback will be invoked every time there might be events pending in the embedded loop. The callback must then call &quot;ev_embed_sweep (mainloop, watcher)&quot; to make a single sweep and invoke their callbacks (the callback doesn't need to invoke the &quot;ev_embed_sweep&quot; function directly, it could also start an idle watcher to give the embedded loop strictly lower priority for example).</p>
<p>You can also set the callback to 0, in which case the embed watcher will automatically execute the embedded loop sweep whenever necessary.</p>
<p>Fork detection will be handled transparently while the &quot;ev_embed&quot; watcher is active, i.e., the embedded loop will automatically be forked when the embedding loop forks. In other cases, the user is responsible for calling &quot;ev_loop_fork&quot; on the embedded loop.</p>
<p>Unfortunately, not all backends are embeddable: only the ones returned by &quot;ev_embeddable_backends&quot; are, which, unfortunately, does not include any portable one.</p>
<p>So when you want to use this feature you will always have to be prepared that you cannot get an embeddable loop. The recommended way to get around this is to have a separate variables for your embeddable loop, try to create it, and if that fails, use the normal loop for everything.</p>
<p><i>&quot;ev_embed&quot;</i><i> and fork</i></p>
<p>While the &quot;ev_embed&quot; watcher is running, forks in the embedding loop will automatically be applied to the embedded loop as well, so no special fork handling is required in that case. When the watcher is not running, however, it is still the task of the libev user to call &quot;ev_loop_fork ()&quot; as applicable.</p>
<p><i>Watcher-Specific Functions and Data Members</i></p>
<dl> 
<dt>ev_embed_init (ev_embed *, callback, struct ev_loop *embedded_loop)</dt> 
 
<dt>ev_embed_set (ev_embed *, struct ev_loop *embedded_loop)</dt> 
<dd>Configures the watcher to embed the given loop, which must be embeddable. If the callback is 0, then &quot;ev_embed_sweep&quot; will be invoked automatically, otherwise it is the responsibility of the callback to invoke it (it will continue to be called until the sweep has been done, if you do not want that, you need to temporarily stop the embed watcher).</dd> 
<dt>ev_embed_sweep (loop, ev_embed *)</dt> 
<dd>Make a single, non-blocking sweep over the embedded loop. This works similarly to &quot;ev_run (embedded_loop, EVRUN_NOWAIT)&quot;, but in the most appropriate way for embedded loops.</dd> 
<dt>struct ev_loop *other [read-only]</dt> 
<dd>The embedded event loop.</dd>
</dl>
<p><i>Examples</i></p>
<p>Example: Try to get an embeddable event loop and embed it into the default event loop. If that is not possible, use the default loop. The default loop is stored in &quot;loop_hi&quot;, while the embeddable loop is stored in &quot;loop_lo&quot; (which is &quot;loop_hi&quot; in the case no embeddable loop can be used).</p>

<pre>   struct ev_loop *loop_hi = ev_default_init (0);
   struct ev_loop *loop_lo = 0;
   ev_embed embed;
   // see if there is a chance of getting one that works
   // (remember that a flags value of 0 means autodetection)
   loop_lo = ev_embeddable_backends () &amp; ev_recommended_backends ()
     ? ev_loop_new (ev_embeddable_backends () &amp; ev_recommended_backends ())
     : 0;
   // if we got one, then embed it, otherwise default to loop_hi
   if (loop_lo)
     {
       ev_embed_init (&amp;embed, 0, loop_lo);
       ev_embed_start (loop_hi, &amp;embed);
     }
   else
     loop_lo = loop_hi;
</pre>
<p>Example: Check if kqueue is available but not recommended and create a kqueue backend for use with sockets (which usually work with any kqueue implementation). Store the kqueue/socket-only event loop in &quot;loop_socket&quot;. (One might optionally use &quot;EVFLAG_NOENV&quot;, too).</p>

<pre>   struct ev_loop *loop = ev_default_init (0);
   struct ev_loop *loop_socket = 0;
   ev_embed embed;
   if (ev_supported_backends () &amp; ~ev_recommended_backends () &amp; EVBACKEND_KQUEUE)
     if ((loop_socket = ev_loop_new (EVBACKEND_KQUEUE))
       {
         ev_embed_init (&amp;embed, 0, loop_socket);
         ev_embed_start (loop, &amp;embed);
       }
   if (!loop_socket)
     loop_socket = loop;
   // now use loop_socket for all sockets, and loop for everything else
</pre> <h3>&quot;ev_fork&quot; - the audacity to resume the event loop after a fork</h3>
<p>Fork watchers are called when a &quot;fork ()&quot; was detected (usually because whoever is a good citizen cared to tell libev about it by calling &quot;ev_loop_fork&quot;). The invocation is done before the event loop blocks next and before &quot;ev_check&quot; watchers are being called, and only in the child after the fork. If whoever good citizen calling &quot;ev_default_fork&quot; cheats and calls it in the wrong process, the fork handlers will be invoked, too, of course.</p>
<p><i>The special problem of life after fork - how is it possible?</i></p>
<p>Most uses of &quot;fork ()&quot; consist of forking, then some simple calls to set up/change the process environment, followed by a call to exec(). This sequence should be handled by libev without any problems.</p>
<p>This changes when the application actually wants to do event handling in the child, or both parent in child, in effect &quot;continuing&quot; after the fork.</p>
<p>The default mode of operation (for libev, with application help to detect forks) is to duplicate all the state in the child, as would be expected when <i>either</i> the parent <i>or</i> the child process continues.</p>
<p>When both processes want to continue using libev, then this is usually the wrong result. In that case, usually one process (typically the parent) is supposed to continue with all watchers in place as before, while the other process typically wants to start fresh, i.e. without any active watchers.</p>
<p>The cleanest and most efficient way to achieve that with libev is to simply create a new event loop, which of course will be &quot;empty&quot;, and use that for new watchers. This has the advantage of not touching more memory than necessary, and thus avoiding the copy-on-write, and the disadvantage of having to use multiple event loops (which do not support signal watchers).</p>
<p>When this is not possible, or you want to use the default loop for other reasons, then in the process that wants to start &quot;fresh&quot;, call &quot;ev_loop_destroy (EV_DEFAULT)&quot; followed by &quot;ev_default_loop (...)&quot;. Destroying the default loop will &quot;orphan&quot; (not stop) all registered watchers, so you have to be careful not to execute code that modifies those watchers. Note also that in that case, you have to re-register any signal watchers.</p>
<p><i>Watcher-Specific Functions and Data Members</i></p>
<dl> 
<dt>ev_fork_init (ev_fork *, callback)</dt> 
<dd>Initialises and configures the fork watcher - it has no parameters of any kind. There is a &quot;ev_fork_set&quot; macro, but using it is utterly pointless, really.</dd>
</dl> <h3>&quot;ev_cleanup&quot; - even the best things end</h3>
<p>Cleanup watchers are called just before the event loop is being destroyed by a call to &quot;ev_loop_destroy&quot;.</p>
<p>While there is no guarantee that the event loop gets destroyed, cleanup watchers provide a convenient method to install cleanup hooks for your program, worker threads and so on - you just to make sure to destroy the loop when you want them to be invoked.</p>
<p>Cleanup watchers are invoked in the same way as any other watcher. Unlike all other watchers, they do not keep a reference to the event loop (which makes a lot of sense if you think about it). Like all other watchers, you can call libev functions in the callback, except &quot;ev_cleanup_start&quot;.</p>
<p><i>Watcher-Specific Functions and Data Members</i></p>
<dl> 
<dt>ev_cleanup_init (ev_cleanup *, callback)</dt> 
<dd>Initialises and configures the cleanup watcher - it has no parameters of any kind. There is a &quot;ev_cleanup_set&quot; macro, but using it is utterly pointless, I assure you.</dd>
</dl>
<p>Example: Register an atexit handler to destroy the default loop, so any cleanup functions are called.</p>

<pre>   static void
   program_exits (void)
   {
     ev_loop_destroy (EV_DEFAULT_UC);
   }
   ...
   atexit (program_exits);
</pre> <h3>&quot;ev_async&quot; - how to wake up an event loop</h3>
<p>In general, you cannot use an &quot;ev_loop&quot; from multiple threads or other asynchronous sources such as signal handlers (as opposed to multiple event loops - those are of course safe to use in different threads).</p>
<p>Sometimes, however, you need to wake up an event loop you do not control, for example because it belongs to another thread. This is what &quot;ev_async&quot; watchers do: as long as the &quot;ev_async&quot; watcher is active, you can signal it by calling &quot;ev_async_send&quot;, which is thread- and signal safe.</p>
<p>This functionality is very similar to &quot;ev_signal&quot; watchers, as signals, too, are asynchronous in nature, and signals, too, will be compressed (i.e. the number of callback invocations may be less than the number of &quot;ev_async_send&quot; calls). In fact, you could use signal watchers as a kind of &quot;global async watchers&quot; by using a watcher on an otherwise unused signal, and &quot;ev_feed_signal&quot; to signal this watcher from another thread, even without knowing which loop owns the signal.</p>
<p><i>Queueing</i></p>
<p>&quot;ev_async&quot; does not support queueing of data in any way. The reason is that the author does not know of a simple (or any) algorithm for a multiple-writer-single-reader queue that works in all cases and doesn't need elaborate support such as pthreads or unportable memory access semantics.</p>
<p>That means that if you want to queue data, you have to provide your own queue. But at least I can tell you how to implement locking around your queue:</p>
<dl> 
<dt>queueing from a signal handler context</dt> 
<dd>To implement race-free queueing, you simply add to the queue in the signal handler but you block the signal handler in the watcher callback. Here is an example that does that for some fictitious SIGUSR1 handler:  <pre>   static ev_async mysig;
   static void
   sigusr1_handler (void)
   {
     sometype data;
     // no locking etc.
     queue_put (data);
     ev_async_send (EV_DEFAULT_ &amp;mysig);
   }
   static void
   mysig_cb (EV_P_ ev_async *w, int revents)
   {
     sometype data;
     sigset_t block, prev;
     sigemptyset (&amp;block);
     sigaddset (&amp;block, SIGUSR1);
     sigprocmask (SIG_BLOCK, &amp;block, &amp;prev);
     while (queue_get (&amp;data))
       process (data);
     if (sigismember (&amp;prev, SIGUSR1)
       sigprocmask (SIG_UNBLOCK, &amp;block, 0);
   }
    </pre> <p>(Note: pthreads in theory requires you to use &quot;pthread_setmask&quot; instead of &quot;sigprocmask&quot; when you use threads, but libev doesn't do it either...).</p> </dd> 
<dt>queueing from a thread context</dt> 
<dd>The strategy for threads is different, as you cannot (easily) block threads but you can easily preempt them, so to queue safely you need to employ a traditional mutex lock, such as in this pthread example:  <pre>   static ev_async mysig;
   static pthread_mutex_t mymutex = PTHREAD_MUTEX_INITIALIZER;
   static void
   otherthread (void)
   {
     // only need to lock the actual queueing operation
     pthread_mutex_lock (&amp;mymutex);
     queue_put (data);
     pthread_mutex_unlock (&amp;mymutex);
     ev_async_send (EV_DEFAULT_ &amp;mysig);
   }
   static void
   mysig_cb (EV_P_ ev_async *w, int revents)
   {
     pthread_mutex_lock (&amp;mymutex);
     while (queue_get (&amp;data))
       process (data);
     pthread_mutex_unlock (&amp;mymutex);
   }
    </pre> </dd>
</dl>
<p><i>Watcher-Specific Functions and Data Members</i></p>
<dl> 
<dt>ev_async_init (ev_async *, callback)</dt> 
<dd>Initialises and configures the async watcher - it has no parameters of any kind. There is a &quot;ev_async_set&quot; macro, but using it is utterly pointless, trust me.</dd> 
<dt>ev_async_send (loop, ev_async *)</dt> 
<dd>Sends/signals/activates the given &quot;ev_async&quot; watcher, that is, feeds an &quot;EV_ASYNC&quot; event on the watcher into the event loop, and instantly returns. <p>Unlike &quot;ev_feed_event&quot;, this call is safe to do from other threads, signal or similar contexts (see the discussion of &quot;EV_ATOMIC_T&quot; in the embedding section below on what exactly this means).</p> <p>Note that, as with other watchers in libev, multiple events might get compressed into a single callback invocation (another way to look at this is that &quot;ev_async&quot; watchers are level-triggered: they are set on &quot;ev_async_send&quot;, reset when the event loop detects that).</p> <p>This call incurs the overhead of at most one extra system call per event loop iteration, if the event loop is blocked, and no syscall at all if the event loop (or your program) is processing events. That means that repeated calls are basically free (there is no need to avoid calls for performance reasons) and that the overhead becomes smaller (typically zero) under load.</p> </dd> 
<dt>bool = ev_async_pending (ev_async *)</dt> 
<dd>Returns a non-zero value when &quot;ev_async_send&quot; has been called on the watcher but the event has not yet been processed (or even noted) by the event loop. <p>&quot;ev_async_send&quot; sets a flag in the watcher and wakes up the loop. When the loop iterates next and checks for the watcher to have become active, it will reset the flag again. &quot;ev_async_pending&quot; can be used to very quickly check whether invoking the loop might be a good idea.</p> <p>Not that this does <i>not</i> check whether the watcher itself is pending, only whether it has been requested to make this watcher pending: there is a time window between the event loop checking and resetting the async notification, and the callback being invoked.</p> </dd>
</dl> <h2>OTHER FUNCTIONS</h2>
<p>There are some other functions of possible interest. Described. Here. Now.</p>
<dl> 
<dt>ev_once (loop, int fd, int events, ev_tstamp timeout, callback, arg)</dt> 
<dd>This function combines a simple timer and an I/O watcher, calls your callback on whichever event happens first and automatically stops both watchers. This is useful if you want to wait for a single event on an fd or timeout without having to allocate/configure/start/stop/free one or more watchers yourself. <p>If &quot;fd&quot; is less than 0, then no I/O watcher will be started and the &quot;events&quot; argument is being ignored. Otherwise, an &quot;ev_io&quot; watcher for the given &quot;fd&quot; and &quot;events&quot; set will be created and started.</p> <p>If &quot;timeout&quot; is less than 0, then no timeout watcher will be started. Otherwise an &quot;ev_timer&quot; watcher with after = &quot;timeout&quot; (and repeat = 0) will be started. 0 is a valid timeout.</p> <p>The callback has the type &quot;void (*cb)(int revents, void *arg)&quot; and is passed an &quot;revents&quot; set like normal event callbacks (a combination of &quot;EV_ERROR&quot;, &quot;EV_READ&quot;, &quot;EV_WRITE&quot; or &quot;EV_TIMER&quot;) and the &quot;arg&quot; value passed to &quot;ev_once&quot;. Note that it is possible to receive <i>both</i> a timeout and an io event at the same time - you probably should give io events precedence.</p> <p>Example: wait up to ten seconds for data to appear on STDIN_FILENO.</p>  <pre>   static void stdin_ready (int revents, void *arg)
   {
     if (revents &amp; EV_READ)
       /* stdin might have data for us, joy! */;
     else if (revents &amp; EV_TIMER)
       /* doh, nothing entered */;
   }
   ev_once (STDIN_FILENO, EV_READ, 10., stdin_ready, 0);
    </pre> </dd> 
<dt>ev_feed_fd_event (loop, int fd, int revents)</dt> 
<dd>Feed an event on the given fd, as if a file descriptor backend detected the given events.</dd> 
<dt>ev_feed_signal_event (loop, int signum)</dt> 
<dd>Feed an event as if the given signal occurred. See also &quot;ev_feed_signal&quot;, which is async-safe.</dd>
</dl> <h2>COMMON OR USEFUL IDIOMS (OR BOTH)</h2>
<p>This section explains some common idioms that are not immediately obvious. Note that examples are sprinkled over the whole manual, and this section only contains stuff that wouldn't fit anywhere else.</p> <h3>ASSOCIATING CUSTOM DATA WITH A WATCHER</h3>
<p>Each watcher has, by default, a &quot;void *data&quot; member that you can read or modify at any time: libev will completely ignore it. This can be used to associate arbitrary data with your watcher. If you need more data and don't want to allocate memory separately and store a pointer to it in that data member, you can also &quot;subclass&quot; the watcher type and provide your own data:</p>

<pre>   struct my_io
   {
     ev_io io;
     int otherfd;
     void *somedata;
     struct whatever *mostinteresting;
   };
   ...
   struct my_io w;
   ev_io_init (&amp;w.io, my_cb, fd, EV_READ);
</pre>
<p>And since your callback will be called with a pointer to the watcher, you can cast it back to your own type:</p>

<pre>   static void my_cb (struct ev_loop *loop, ev_io *w_, int revents)
   {
     struct my_io *w = (struct my_io *)w_;
     ...
   }
</pre>
<p>More interesting and less C-conformant ways of casting your callback function type instead have been omitted.</p> <h3>BUILDING YOUR OWN COMPOSITE WATCHERS</h3>
<p>Another common scenario is to use some data structure with multiple embedded watchers, in effect creating your own watcher that combines multiple libev event sources into one &quot;super-watcher&quot;:</p>

<pre>   struct my_biggy
   {
     int some_data;
     ev_timer t1;
     ev_timer t2;
   }
</pre>
<p>In this case getting the pointer to &quot;my_biggy&quot; is a bit more complicated: Either you store the address of your &quot;my_biggy&quot; struct in the &quot;data&quot; member of the watcher (for woozies or C++ coders), or you need to use some pointer arithmetic using &quot;offsetof&quot; inside your watchers (for real programmers):</p>

<pre>   #include &lt;stddef.h&gt;
   static void
   t1_cb (EV_P_ ev_timer *w, int revents)
   {
     struct my_biggy big = (struct my_biggy *)
       (((char *)w) - offsetof (struct my_biggy, t1));
   }
   static void
   t2_cb (EV_P_ ev_timer *w, int revents)
   {
     struct my_biggy big = (struct my_biggy *)
       (((char *)w) - offsetof (struct my_biggy, t2));
   }
</pre> <h3>AVOIDING FINISHING BEFORE RETURNING</h3>
<p>Often you have structures like this in event-based programs:</p>

<pre>  callback ()
  {
    free (request);
  }
  request = start_new_request (..., callback);
</pre>
<p>The intent is to start some &quot;lengthy&quot; operation. The &quot;request&quot; could be used to cancel the operation, or do other things with it.</p>
<p>It's not uncommon to have code paths in &quot;start_new_request&quot; that immediately invoke the callback, for example, to report errors. Or you add some caching layer that finds that it can skip the lengthy aspects of the operation and simply invoke the callback with the result.</p>
<p>The problem here is that this will happen <i>before</i> &quot;start_new_request&quot; has returned, so &quot;request&quot; is not set.</p>
<p>Even if you pass the request by some safer means to the callback, you might want to do something to the request after starting it, such as canceling it, which probably isn't working so well when the callback has already been invoked.</p>
<p>A common way around all these issues is to make sure that &quot;start_new_request&quot; <i>always</i> returns before the callback is invoked. If &quot;start_new_request&quot; immediately knows the result, it can artificially delay invoking the callback by using a &quot;prepare&quot; or &quot;idle&quot; watcher for example, or more sneakily, by reusing an existing (stopped) watcher and pushing it into the pending queue:</p>

<pre>   ev_set_cb (watcher, callback);
   ev_feed_event (EV_A_ watcher, 0);
</pre>
<p>This way, &quot;start_new_request&quot; can safely return before the callback is invoked, while not delaying callback invocation too much.</p> <h3>MODEL/NESTED EVENT LOOP INVOCATIONS AND EXIT CONDITIONS</h3>
<p>Often (especially in GUI toolkits) there are places where you have <i>modal</i> interaction, which is most easily implemented by recursively invoking &quot;ev_run&quot;.</p>
<p>This brings the problem of exiting - a callback might want to finish the main &quot;ev_run&quot; call, but not the nested one (e.g. user clicked &quot;Quit&quot;, but a modal &quot;Are you sure?&quot; dialog is still waiting), or just the nested one and not the main one (e.g. user clocked &quot;Ok&quot; in a modal dialog), or some other combination: In these cases, a simple &quot;ev_break&quot; will not work.</p>
<p>The solution is to maintain &quot;break this loop&quot; variable for each &quot;ev_run&quot; invocation, and use a loop around &quot;ev_run&quot; until the condition is triggered, using &quot;EVRUN_ONCE&quot;:</p>

<pre>   // main loop
   int exit_main_loop = 0;
   while (!exit_main_loop)
     ev_run (EV_DEFAULT_ EVRUN_ONCE);
   // in a modal watcher
   int exit_nested_loop = 0;
   while (!exit_nested_loop)
     ev_run (EV_A_ EVRUN_ONCE);
</pre>
<p>To exit from any of these loops, just set the corresponding exit variable:</p>

<pre>   // exit modal loop
   exit_nested_loop = 1;
   // exit main program, after modal loop is finished
   exit_main_loop = 1;
   // exit both
   exit_main_loop = exit_nested_loop = 1;
</pre> <h3>THREAD LOCKING EXAMPLE</h3>
<p>Here is a fictitious example of how to run an event loop in a different thread from where callbacks are being invoked and watchers are created/added/removed.</p>
<p>For a real-world example, see the &quot;EV::Loop::Async&quot; perl module, which uses exactly this technique (which is suited for many high-level languages).</p>
<p>The example uses a pthread mutex to protect the loop data, a condition variable to wait for callback invocations, an async watcher to notify the event loop thread and an unspecified mechanism to wake up the main thread.</p>
<p>First, you need to associate some data with the event loop:</p>

<pre>   typedef struct {
     pthread_mutex_t lock; /* global loop lock */
     pthread_t tid;
     pthread_cond_t invoke_cv;
     ev_async async_w;
   } userdata;
   void prepare_loop (EV_P)
   {
      // for simplicity, we use a static userdata struct.
      static userdata u;
      ev_async_init (&amp;u.async_w, async_cb);
      ev_async_start (EV_A_ &amp;u.async_w);
      pthread_mutex_init (&amp;u.lock, 0);
      pthread_cond_init (&amp;u.invoke_cv, 0);
      // now associate this with the loop
      ev_set_userdata (EV_A_ &amp;u);
      ev_set_invoke_pending_cb (EV_A_ l_invoke);
      ev_set_loop_release_cb (EV_A_ l_release, l_acquire);
      // then create the thread running ev_run
      pthread_create (&amp;u.tid, 0, l_run, EV_A);
   }
</pre>
<p>The callback for the &quot;ev_async&quot; watcher does nothing: the watcher is used solely to wake up the event loop so it takes notice of any new watchers that might have been added:</p>

<pre>   static void
   async_cb (EV_P_ ev_async *w, int revents)
   {
      // just used for the side effects
   }
</pre>
<p>The &quot;l_release&quot; and &quot;l_acquire&quot; callbacks simply unlock/lock the mutex protecting the loop data, respectively.</p>

<pre>   static void
   l_release (EV_P)
   {
     userdata *u = ev_userdata (EV_A);
     pthread_mutex_unlock (&amp;u-&gt;lock);
   }
   static void
   l_acquire (EV_P)
   {
     userdata *u = ev_userdata (EV_A);
     pthread_mutex_lock (&amp;u-&gt;lock);
   }
</pre>
<p>The event loop thread first acquires the mutex, and then jumps straight into &quot;ev_run&quot;:</p>

<pre>   void *
   l_run (void *thr_arg)
   {
     struct ev_loop *loop = (struct ev_loop *)thr_arg;
     l_acquire (EV_A);
     pthread_setcanceltype (PTHREAD_CANCEL_ASYNCHRONOUS, 0);
     ev_run (EV_A_ 0);
     l_release (EV_A);
     return 0;
   }
</pre>
<p>Instead of invoking all pending watchers, the &quot;l_invoke&quot; callback will signal the main thread via some unspecified mechanism (signals? pipe writes? &quot;Async::Interrupt&quot;?) and then waits until all pending watchers have been called (in a while loop because a) spurious wakeups are possible and b) skipping inter-thread-communication when there are no pending watchers is very beneficial):</p>

<pre>   static void
   l_invoke (EV_P)
   {
     userdata *u = ev_userdata (EV_A);
     while (ev_pending_count (EV_A))
       {
         wake_up_other_thread_in_some_magic_or_not_so_magic_way ();
         pthread_cond_wait (&amp;u-&gt;invoke_cv, &amp;u-&gt;lock);
       }
   }
</pre>
<p>Now, whenever the main thread gets told to invoke pending watchers, it will grab the lock, call &quot;ev_invoke_pending&quot; and then signal the loop thread to continue:</p>

<pre>   static void
   real_invoke_pending (EV_P)
   {
     userdata *u = ev_userdata (EV_A);
     pthread_mutex_lock (&amp;u-&gt;lock);
     ev_invoke_pending (EV_A);
     pthread_cond_signal (&amp;u-&gt;invoke_cv);
     pthread_mutex_unlock (&amp;u-&gt;lock);
   }
</pre>
<p>Whenever you want to start/stop a watcher or do other modifications to an event loop, you will now have to lock:</p>

<pre>   ev_timer timeout_watcher;
   userdata *u = ev_userdata (EV_A);
   ev_timer_init (&amp;timeout_watcher, timeout_cb, 5.5, 0.);
   pthread_mutex_lock (&amp;u-&gt;lock);
   ev_timer_start (EV_A_ &amp;timeout_watcher);
   ev_async_send (EV_A_ &amp;u-&gt;async_w);
   pthread_mutex_unlock (&amp;u-&gt;lock);
</pre>
<p>Note that sending the &quot;ev_async&quot; watcher is required because otherwise an event loop currently blocking in the kernel will have no knowledge about the newly added timer. By waking up the loop it will pick up any new watchers in the next event loop iteration.</p> <h3>THREADS, COROUTINES, CONTINUATIONS, QUEUES... INSTEAD OF CALLBACKS</h3>
<p>While the overhead of a callback that e.g. schedules a thread is small, it is still an overhead. If you embed libev, and your main usage is with some kind of threads or coroutines, you might want to customise libev so that doesn't need callbacks anymore.</p>
<p>Imagine you have coroutines that you can switch to using a function &quot;switch_to (coro)&quot;, that libev runs in a coroutine called &quot;libev_coro&quot; and that due to some magic, the currently active coroutine is stored in a global called &quot;current_coro&quot;. Then you can build your own &quot;wait for libev event&quot; primitive by changing &quot;EV_CB_DECLARE&quot; and &quot;EV_CB_INVOKE&quot; (note the differing &quot;;&quot; conventions):</p>

<pre>   #define EV_CB_DECLARE(type)   struct my_coro *cb;
   #define EV_CB_INVOKE(watcher) switch_to ((watcher)-&gt;cb)
</pre>
<p>That means instead of having a C callback function, you store the coroutine to switch to in each watcher, and instead of having libev call your callback, you instead have it switch to that coroutine.</p>
<p>A coroutine might now wait for an event with a function called &quot;wait_for_event&quot;. (the watcher needs to be started, as always, but it doesn't matter when, or whether the watcher is active or not when this function is called):</p>

<pre>   void
   wait_for_event (ev_watcher *w)
   {
     ev_set_cb (w, current_coro);
     switch_to (libev_coro);
   }
</pre>
<p>That basically suspends the coroutine inside &quot;wait_for_event&quot; and continues the libev coroutine, which, when appropriate, switches back to this or any other coroutine.</p>
<p>You can do similar tricks if you have, say, threads with an event queue - instead of storing a coroutine, you store the queue object and instead of switching to a coroutine, you push the watcher onto the queue and notify any waiters.</p>
<p>To embed libev, see &quot;EMBEDDING&quot;, but in short, it's easiest to create two files, <i>my_ev.h</i> and <i>my_ev.c</i> that include the respective libev files:</p>

<pre>   // my_ev.h
   #define EV_CB_DECLARE(type)   struct my_coro *cb;
   #define EV_CB_INVOKE(watcher) switch_to ((watcher)-&gt;cb)
   #include &quot;../libev/ev.h&quot;
   // my_ev.c
   #define EV_H &quot;my_ev.h&quot;
   #include &quot;../libev/ev.c&quot;
</pre>
<p>And then use <i>my_ev.h</i> when you would normally use <i>ev.h</i>, and compile <i>my_ev.c</i> into your project. When properly specifying include paths, you can even use <i>ev.h</i> as header file name directly.</p> <h2>LIBEVENT EMULATION</h2>
<p>Libev offers a compatibility emulation layer for libevent. It cannot emulate the internals of libevent, so here are some usage hints:</p>
<ul> <li>Only the libevent-1.4.1-beta API is being emulated. <p>This was the newest libevent version available when libev was implemented, and is still mostly unchanged in 2010.</p> </li> <li>Use it by including &lt;event.h&gt;, as usual.</li> <li>The following members are fully supported: ev_base, ev_callback, ev_arg, ev_fd, ev_res, ev_events.</li> <li>Avoid using ev_flags and the EVLIST_*-macros, while it is maintained by libev, it does not work exactly the same way as in libevent (consider it a private API).</li> <li>Priorities are not currently supported. Initialising priorities will fail and all watchers will have the same priority, even though there is an ev_pri field.</li> <li>In libevent, the last base created gets the signals, in libev, the base that registered the signal gets the signals.</li> <li>Other members are not supported.</li> <li>The libev emulation is <i>not</i> ABI compatible to libevent, you need to use the libev header file and library.</li>
</ul> <h2>C++ SUPPORT</h2> <h3>C API</h3>
<p>The normal C API should work fine when used from C++: both ev.h and the libev sources can be compiled as C++. Therefore, code that uses the C API will work fine.</p>
<p>Proper exception specifications might have to be added to callbacks passed to libev: exceptions may be thrown only from watcher callbacks, all other callbacks (allocator, syserr, loop acquire/release and periodic reschedule callbacks) must not throw exceptions, and might need a &quot;noexcept&quot; specification. If you have code that needs to be compiled as both C and C++ you can use the &quot;EV_NOEXCEPT&quot; macro for this:</p>

<pre>   static void
   fatal_error (const char *msg) EV_NOEXCEPT
   {
     perror (msg);
     abort ();
   }
   ...
   ev_set_syserr_cb (fatal_error);
</pre>
<p>The only API functions that can currently throw exceptions are &quot;ev_run&quot;, &quot;ev_invoke&quot;, &quot;ev_invoke_pending&quot; and &quot;ev_loop_destroy&quot; (the latter because it runs cleanup watchers).</p>
<p>Throwing exceptions in watcher callbacks is only supported if libev itself is compiled with a C++ compiler or your C and C++ environments allow throwing exceptions through C libraries (most do).</p> <h3>C++ API</h3>
<p>Libev comes with some simplistic wrapper classes for C++ that mainly allow you to use some convenience methods to start/stop watchers and also change the callback model to a model using method callbacks on objects.</p>
<p>To use it,</p>

<pre>   #include &lt;ev++.h&gt;
</pre>
<p>This automatically includes <i>ev.h</i> and puts all of its definitions (many of them macros) into the global namespace. All C++ specific things are put into the &quot;ev&quot; namespace. It should support all the same embedding options as <i>ev.h</i>, most notably &quot;EV_MULTIPLICITY&quot;.</p>
<p>Care has been taken to keep the overhead low. The only data member the C++ classes add (compared to plain C-style watchers) is the event loop pointer that the watcher is associated with (or no additional members at all if you disable &quot;EV_MULTIPLICITY&quot; when embedding libev).</p>
<p>Currently, functions, static and non-static member functions and classes with &quot;operator ()&quot; can be used as callbacks. Other types should be easy to add as long as they only need one additional pointer for context. If you need support for other types of functors please contact the author (preferably after implementing it).</p>
<p>For all this to work, your C++ compiler either has to use the same calling conventions as your C compiler (for static member functions), or you have to embed libev and compile libev itself as C++.</p>
<p>Here is a list of things available in the &quot;ev&quot; namespace:</p>
<dl> 
<dt>&quot;ev::READ&quot;, &quot;ev::WRITE&quot; etc.</dt> 
<dd>These are just enum values with the same values as the &quot;EV_READ&quot; etc. macros from <i>ev.h</i>.</dd> 
<dt>&quot;ev::tstamp&quot;, &quot;ev::now&quot;</dt> 
<dd>Aliases to the same types/functions as with the &quot;ev_&quot; prefix.</dd> 
<dt>&quot;ev::io&quot;, &quot;ev::timer&quot;, &quot;ev::periodic&quot;, &quot;ev::idle&quot;, &quot;ev::sig&quot; etc.</dt> 
<dd>For each &quot;ev_TYPE&quot; watcher in <i>ev.h</i> there is a corresponding class of the same name in the &quot;ev&quot; namespace, with the exception of &quot;ev_signal&quot; which is called &quot;ev::sig&quot; to avoid clashes with the &quot;signal&quot; macro defined by many implementations. <p>All of those classes have these methods:</p> </dd>
</dl> <dl> 
<dt>ev::TYPE::TYPE ()</dt> 
 
<dt>ev::TYPE::TYPE (loop)</dt> 
 
<dt>ev::TYPE::~TYPE</dt> 
<dd>The constructor (optionally) takes an event loop to associate the watcher with. If it is omitted, it will use &quot;EV_DEFAULT&quot;. <p>The constructor calls &quot;ev_init&quot; for you, which means you have to call the &quot;set&quot; method before starting it.</p> <p>It will not set a callback, however: You have to call the templated &quot;set&quot; method to set a callback before you can start the watcher.</p> <p>(The reason why you have to use a method is a limitation in C++ which does not allow explicit template arguments for constructors).</p> <p>The destructor automatically stops the watcher if it is active.</p> </dd> 
<dt>w-&gt;set&lt;class, &amp;class::method&gt; (object *)</dt> 
<dd>This method sets the callback method to call. The method has to have a signature of &quot;void (*)(ev_TYPE &amp;, int)&quot;, it receives the watcher as first argument and the &quot;revents&quot; as second. The object must be given as parameter and is stored in the &quot;data&quot; member of the watcher. <p>This method synthesizes efficient thunking code to call your method from the C callback that libev requires. If your compiler can inline your callback (i.e. it is visible to it at the place of the &quot;set&quot; call and your compiler is good :), then the method will be fully inlined into the thunking function, making it as fast as a direct C callback.</p> <p>Example: simple class declaration and watcher initialisation</p>  <pre>   struct myclass
   {
     void io_cb (ev::io &amp;w, int revents) { }
   }
   myclass obj;
   ev::io iow;
   iow.set &lt;myclass, &amp;myclass::io_cb&gt; (&amp;obj);
    </pre> </dd> 
<dt>w-&gt;set (object *)</dt> 
<dd>This is a variation of a method callback - leaving out the method to call will default the method to &quot;operator ()&quot;, which makes it possible to use functor objects without having to manually specify the &quot;operator ()&quot; all the time. Incidentally, you can then also leave out the template argument list. <p>The &quot;operator ()&quot; method prototype must be &quot;void operator ()(watcher &amp;w, int revents)&quot;.</p> <p>See the method-&quot;set&quot; above for more details.</p> <p>Example: use a functor object as callback.</p>  <pre>   struct myfunctor
   {
     void operator() (ev::io &amp;w, int revents)
     {
       ...
     }
   }
   myfunctor f;
   ev::io w;
   w.set (&amp;f);
    </pre> </dd> 
<dt>w-&gt;set&lt;function&gt; (void *data = 0)</dt> 
<dd>Also sets a callback, but uses a static method or plain function as callback. The optional &quot;data&quot; argument will be stored in the watcher's &quot;data&quot; member and is free for you to use. <p>The prototype of the &quot;function&quot; must be &quot;void (*)(ev::TYPE &amp;w, int)&quot;.</p> <p>See the method-&quot;set&quot; above for more details.</p> <p>Example: Use a plain function as callback.</p>  <pre>   static void io_cb (ev::io &amp;w, int revents) { }
   iow.set &lt;io_cb&gt; ();
    </pre> </dd> 
<dt>w-&gt;set (loop)</dt> 
<dd>Associates a different &quot;struct ev_loop&quot; with this watcher. You can only do this when the watcher is inactive (and not pending either).</dd> 
<dt>w-&gt;set ([arguments])</dt> 
<dd>Basically the same as &quot;ev_TYPE_set&quot; (except for &quot;ev::embed&quot; watchers&gt;), with the same arguments. Either this method or a suitable start method must be called at least once. Unlike the C counterpart, an active watcher gets automatically stopped and restarted when reconfiguring it with this method. <p>For &quot;ev::embed&quot; watchers this method is called &quot;set_embed&quot;, to avoid clashing with the &quot;set (loop)&quot; method.</p> <p>For &quot;ev::io&quot; watchers there is an additional &quot;set&quot; method that acepts a new event mask only, and internally calls &quot;ev_io_modify&quot;.</p> </dd> 
<dt>w-&gt;start ()</dt> 
<dd>Starts the watcher. Note that there is no &quot;loop&quot; argument, as the constructor already stores the event loop.</dd> 
<dt>w-&gt;start ([arguments])</dt> 
<dd>Instead of calling &quot;set&quot; and &quot;start&quot; methods separately, it is often convenient to wrap them in one call. Uses the same type of arguments as the configure &quot;set&quot; method of the watcher.</dd> 
<dt>w-&gt;stop ()</dt> 
<dd>Stops the watcher if it is active. Again, no &quot;loop&quot; argument.</dd> 
<dt>w-&gt;again () (&quot;ev::timer&quot;, &quot;ev::periodic&quot; only)</dt> 
<dd>For &quot;ev::timer&quot; and &quot;ev::periodic&quot;, this invokes the corresponding &quot;ev_TYPE_again&quot; function.</dd> 
<dt>w-&gt;sweep () (&quot;ev::embed&quot; only)</dt> 
<dd>Invokes &quot;ev_embed_sweep&quot;.</dd> 
<dt>w-&gt;update () (&quot;ev::stat&quot; only)</dt> 
<dd>Invokes &quot;ev_stat_stat&quot;.</dd>
</dl> 
<p>Example: Define a class with two I/O and idle watchers, start the I/O watchers in the constructor.</p>

<pre>   class myclass
   {
     ev::io   io  ; void io_cb   (ev::io   &amp;w, int revents);
     ev::io   io2 ; void io2_cb  (ev::io   &amp;w, int revents);
     ev::idle idle; void idle_cb (ev::idle &amp;w, int revents);
     myclass (int fd)
     {
       io  .set &lt;myclass, &amp;myclass::io_cb  &gt; (this);
       io2 .set &lt;myclass, &amp;myclass::io2_cb &gt; (this);
       idle.set &lt;myclass, &amp;myclass::idle_cb&gt; (this);
       io.set (fd, ev::WRITE); // configure the watcher
       io.start ();            // start it whenever convenient
       io2.start (fd, ev::READ); // set + start in one call
     }
   };
</pre> <h2>OTHER LANGUAGE BINDINGS</h2>
<p>Libev does not offer other language bindings itself, but bindings for a number of languages exist in the form of third-party packages. If you know any interesting language binding in addition to the ones listed here, drop me a note.</p>
<dl> 
<dt>Perl</dt> 
<dd>The EV module implements the full libev API and is actually used to test libev. EV is developed together with libev. Apart from the EV core module, there are additional modules that implement libev-compatible interfaces to &quot;libadns&quot; (&quot;EV::ADNS&quot;, but &quot;AnyEvent::DNS&quot; is preferred nowadays), &quot;Net::SNMP&quot; (&quot;Net::SNMP::EV&quot;) and the &quot;libglib&quot; event core (&quot;Glib::EV&quot; and &quot;EV::Glib&quot;). <p>It can be found and installed via CPAN, its homepage is at &lt;http://software.schmorp.de/pkg/EV&gt;.</p> </dd> 
<dt>Python</dt> 
<dd>Python bindings can be found at &lt;http://code.google.com/p/pyev/&gt;. It seems to be quite complete and well-documented.</dd> 
<dt>Ruby</dt> 
<dd>Tony Arcieri has written a ruby extension that offers access to a subset of the libev API and adds file handle abstractions, asynchronous DNS and more on top of it. It can be found via gem servers. Its homepage is at &lt;http://rev.rubyforge.org/&gt;. <p>Roger Pack reports that using the link order &quot;-lws2_32 -lmsvcrt-ruby-190&quot; makes rev work even on mingw.</p> </dd> 
<dt>Haskell</dt> 
<dd>A haskell binding to libev is available at &lt;http://hackage.haskell.org/cgi-bin/hackage-scripts/package/hlibev&gt;.</dd> 
<dt>D</dt> 
<dd>Leandro Lucarella has written a D language binding (<i>ev.d</i>) for libev, to be found at &lt;http://www.llucax.com.ar/proj/ev.d/index.html&gt;.</dd> 
<dt>Ocaml</dt> 
<dd>Erkki Seppala has written Ocaml bindings for libev, to be found at &lt;http://modeemi.cs.tut.fi/~flux/software/ocaml-ev/&gt;.</dd> 
<dt>Lua</dt> 
<dd>Brian Maher has written a partial interface to libev for lua (at the time of this writing, only &quot;ev_io&quot; and &quot;ev_timer&quot;), to be found at &lt;http://github.com/brimworks/lua-ev&gt;.</dd> 
<dt>Javascript</dt> 
<dd>Node.js (&lt;http://nodejs.org&gt;) uses libev as the underlying event library.</dd> 
<dt>Others</dt> 
<dd>There are others, and I stopped counting.</dd>
</dl> <h2>MACRO MAGIC</h2>
<p>Libev can be compiled with a variety of options, the most fundamental of which is &quot;EV_MULTIPLICITY&quot;. This option determines whether (most) functions and callbacks have an initial &quot;struct ev_loop *&quot; argument.</p>
<p>To make it easier to write programs that cope with either variant, the following macros are defined:</p>
<dl> 
<dt>&quot;EV_A&quot;, &quot;EV_A_&quot;</dt> 
<dd>This provides the loop <i>argument</i> for functions, if one is required (&quot;ev loop argument&quot;). The &quot;EV_A&quot; form is used when this is the sole argument, &quot;EV_A_&quot; is used when other arguments are following. Example:  <pre>   ev_unref (EV_A);
   ev_timer_add (EV_A_ watcher);
   ev_run (EV_A_ 0);
    </pre> <p>It assumes the variable &quot;loop&quot; of type &quot;struct ev_loop *&quot; is in scope, which is often provided by the following macro.</p> </dd> 
<dt>&quot;EV_P&quot;, &quot;EV_P_&quot;</dt> 
<dd>This provides the loop <i>parameter</i> for functions, if one is required (&quot;ev loop parameter&quot;). The &quot;EV_P&quot; form is used when this is the sole parameter, &quot;EV_P_&quot; is used when other parameters are following. Example:  <pre>   // this is how ev_unref is being declared
   static void ev_unref (EV_P);
   // this is how you can declare your typical callback
   static void cb (EV_P_ ev_timer *w, int revents)
    </pre> <p>It declares a parameter &quot;loop&quot; of type &quot;struct ev_loop *&quot;, quite suitable for use with &quot;EV_A&quot;.</p> </dd> 
<dt>&quot;EV_DEFAULT&quot;, &quot;EV_DEFAULT_&quot;</dt> 
<dd>Similar to the other two macros, this gives you the value of the default loop, if multiple loops are supported (&quot;ev loop default&quot;). The default loop will be initialised if it isn't already initialised. <p>For non-multiplicity builds, these macros do nothing, so you always have to initialise the loop somewhere.</p> </dd> 
<dt>&quot;EV_DEFAULT_UC&quot;, &quot;EV_DEFAULT_UC_&quot;</dt> 
<dd>Usage identical to &quot;EV_DEFAULT&quot; and &quot;EV_DEFAULT_&quot;, but requires that the default loop has been initialised (&quot;UC&quot; == unchecked). Their behaviour is undefined when the default loop has not been initialised by a previous execution of &quot;EV_DEFAULT&quot;, &quot;EV_DEFAULT_&quot; or &quot;ev_default_init (...)&quot;. <p>It is often prudent to use &quot;EV_DEFAULT&quot; when initialising the first watcher in a function but use &quot;EV_DEFAULT_UC&quot; afterwards.</p> </dd>
</dl>
<p>Example: Declare and initialise a check watcher, utilising the above macros so it will work regardless of whether multiple loops are supported or not.</p>

<pre>   static void
   check_cb (EV_P_ ev_timer *w, int revents)
   {
     ev_check_stop (EV_A_ w);
   }
   ev_check check;
   ev_check_init (&amp;check, check_cb);
   ev_check_start (EV_DEFAULT_ &amp;check);
   ev_run (EV_DEFAULT_ 0);
</pre> <h2>EMBEDDING</h2>
<p>Libev can (and often is) directly embedded into host applications. Examples of applications that embed it include the Deliantra Game Server, the EV perl module, the GNU Virtual Private Ethernet (gvpe) and rxvt-unicode.</p>
<p>The goal is to enable you to just copy the necessary files into your source directory without having to change even a single line in them, so you can easily upgrade by simply copying (or having a checked-out copy of libev somewhere in your source tree).</p> <h3>FILESETS</h3>
<p>Depending on what features you need you need to include one or more sets of files in your application.</p>
<p><i>CORE EVENT LOOP</i></p>
<p>To include only the libev core (all the &quot;ev_*&quot; functions), with manual configuration (no autoconf):</p>

<pre>   #define EV_STANDALONE 1
   #include &quot;ev.c&quot;
</pre>
<p>This will automatically include <i>ev.h</i>, too, and should be done in a single C source file only to provide the function implementations. To use it, do the same for <i>ev.h</i> in all files wishing to use this API (best done by writing a wrapper around <i>ev.h</i> that you can include instead and where you can put other configuration options):</p>

<pre>   #define EV_STANDALONE 1
   #include &quot;ev.h&quot;
</pre>
<p>Both header files and implementation files can be compiled with a C++ compiler (at least, that's a stated goal, and breakage will be treated as a bug).</p>
<p>You need the following files in your source tree, or in a directory in your include path (e.g. in libev/ when using -Ilibev):</p>

<pre>   ev.h
   ev.c
   ev_vars.h
   ev_wrap.h
   ev_win32.c      required on win32 platforms only
   ev_select.c     only when select backend is enabled
   ev_poll.c       only when poll backend is enabled
   ev_epoll.c      only when the epoll backend is enabled
   ev_linuxaio.c   only when the linux aio backend is enabled
   ev_iouring.c    only when the linux io_uring backend is enabled
   ev_kqueue.c     only when the kqueue backend is enabled
   ev_port.c       only when the solaris port backend is enabled
</pre>
<p><i>ev.c</i> includes the backend files directly when enabled, so you only need to compile this single file.</p>
<p><i>LIBEVENT COMPATIBILITY API</i></p>
<p>To include the libevent compatibility API, also include:</p>

<pre>   #include &quot;event.c&quot;
</pre>
<p>in the file including <i>ev.c</i>, and:</p>

<pre>   #include &quot;event.h&quot;
</pre>
<p>in the files that want to use the libevent API. This also includes <i>ev.h</i>.</p>
<p>You need the following additional files for this:</p>

<pre>   event.h
   event.c
</pre>
<p><i>AUTOCONF SUPPORT</i></p>
<p>Instead of using &quot;EV_STANDALONE=1&quot; and providing your configuration in whatever way you want, you can also m4_include([libev.m4]) in your <i>configure.ac</i> and leave &quot;EV_STANDALONE&quot; undefined. <i>ev.c</i> will then include <i>config.h</i> and configure itself accordingly.</p>
<p>For this of course you need the m4 file:</p>

<pre>   libev.m4
</pre> <h3>PREPROCESSOR SYMBOLS/MACROS</h3>
<p>Libev can be configured via a variety of preprocessor symbols you have to define before including (or compiling) any of its files. The default in the absence of autoconf is documented for every option.</p>
<p>Symbols marked with &quot;(h)&quot; do not change the ABI, and can have different values when compiling libev vs. including <i>ev.h</i>, so it is permissible to redefine them before including <i>ev.h</i> without breaking compatibility to a compiled library. All other symbols change the ABI, which means all users of libev and the libev code itself must be compiled with compatible settings.</p>
<dl> 
<dt>EV_COMPAT3 (h)</dt> 
<dd>Backwards compatibility is a major concern for libev. This is why this release of libev comes with wrappers for the functions and symbols that have been renamed between libev version 3 and 4. <p>You can disable these wrappers (to test compatibility with future versions) by defining &quot;EV_COMPAT3&quot; to 0 when compiling your sources. This has the additional advantage that you can drop the &quot;struct&quot; from &quot;struct ev_loop&quot; declarations, as libev will provide an &quot;ev_loop&quot; typedef in that case.</p> <p>In some future version, the default for &quot;EV_COMPAT3&quot; will become 0, and in some even more future version the compatibility code will be removed completely.</p> </dd> 
<dt>EV_STANDALONE (h)</dt> 
<dd>Must always be 1 if you do not use autoconf configuration, which keeps libev from including <i>config.h</i>, and it also defines dummy implementations for some libevent functions (such as logging, which is not supported). It will also not define any of the structs usually found in <i>event.h</i> that are not directly supported by the libev core alone. <p>In standalone mode, libev will still try to automatically deduce the configuration, but has to be more conservative.</p> </dd> 
<dt>EV_USE_FLOOR</dt> 
<dd>If defined to be 1, libev will use the &quot;floor ()&quot; function for its periodic reschedule calculations, otherwise libev will fall back on a portable (slower) implementation. If you enable this, you usually have to link against libm or something equivalent. Enabling this when the &quot;floor&quot; function is not available will fail, so the safe default is to not enable this.</dd> 
<dt>EV_USE_MONOTONIC</dt> 
<dd>If defined to be 1, libev will try to detect the availability of the monotonic clock option at both compile time and runtime. Otherwise no use of the monotonic clock option will be attempted. If you enable this, you usually have to link against librt or something similar. Enabling it when the functionality isn't available is safe, though, although you have to make sure you link against any libraries where the &quot;clock_gettime&quot; function is hiding in (often <i>-lrt</i>). See also &quot;EV_USE_CLOCK_SYSCALL&quot;.</dd> 
<dt>EV_USE_REALTIME</dt> 
<dd>If defined to be 1, libev will try to detect the availability of the real-time clock option at compile time (and assume its availability at runtime if successful). Otherwise no use of the real-time clock option will be attempted. This effectively replaces &quot;gettimeofday&quot; by &quot;clock_get (CLOCK_REALTIME, ...)&quot; and will not normally affect correctness. See the note about libraries in the description of &quot;EV_USE_MONOTONIC&quot;, though. Defaults to the opposite value of &quot;EV_USE_CLOCK_SYSCALL&quot;.</dd> 
<dt>EV_USE_CLOCK_SYSCALL</dt> 
<dd>If defined to be 1, libev will try to use a direct syscall instead of calling the system-provided &quot;clock_gettime&quot; function. This option exists because on GNU/Linux, &quot;clock_gettime&quot; is in &quot;librt&quot;, but &quot;librt&quot; unconditionally pulls in &quot;libpthread&quot;, slowing down single-threaded programs needlessly. Using a direct syscall is slightly slower (in theory), because no optimised vdso implementation can be used, but avoids the pthread dependency. Defaults to 1 on GNU/Linux with glibc 2.x or higher, as it simplifies linking (no need for &quot;-lrt&quot;).</dd> 
<dt>EV_USE_NANOSLEEP</dt> 
<dd>If defined to be 1, libev will assume that &quot;nanosleep ()&quot; is available and will use it for delays. Otherwise it will use &quot;select ()&quot;.</dd> 
<dt>EV_USE_EVENTFD</dt> 
<dd>If defined to be 1, then libev will assume that &quot;eventfd ()&quot; is available and will probe for kernel support at runtime. This will improve &quot;ev_signal&quot; and &quot;ev_async&quot; performance and reduce resource consumption. If undefined, it will be enabled if the headers indicate GNU/Linux + Glibc 2.7 or newer, otherwise disabled.</dd> 
<dt>EV_USE_SIGNALFD</dt> 
<dd>If defined to be 1, then libev will assume that &quot;signalfd ()&quot; is available and will probe for kernel support at runtime. This enables the use of EVFLAG_SIGNALFD for faster and simpler signal handling. If undefined, it will be enabled if the headers indicate GNU/Linux + Glibc 2.7 or newer, otherwise disabled.</dd> 
<dt>EV_USE_TIMERFD</dt> 
<dd>If defined to be 1, then libev will assume that &quot;timerfd ()&quot; is available and will probe for kernel support at runtime. This allows libev to detect time jumps accurately. If undefined, it will be enabled if the headers indicate GNU/Linux + Glibc 2.8 or newer and define &quot;TFD_TIMER_CANCEL_ON_SET&quot;, otherwise disabled.</dd> 
<dt>EV_USE_EVENTFD</dt> 
<dd>If defined to be 1, then libev will assume that &quot;eventfd ()&quot; is available and will probe for kernel support at runtime. This will improve &quot;ev_signal&quot; and &quot;ev_async&quot; performance and reduce resource consumption. If undefined, it will be enabled if the headers indicate GNU/Linux + Glibc 2.7 or newer, otherwise disabled.</dd> 
<dt>EV_USE_SELECT</dt> 
<dd>If undefined or defined to be 1, libev will compile in support for the &quot;select&quot;(2) backend. No attempt at auto-detection will be done: if no other method takes over, select will be it. Otherwise the select backend will not be compiled in.</dd> 
<dt>EV_SELECT_USE_FD_SET</dt> 
<dd>If defined to 1, then the select backend will use the system &quot;fd_set&quot; structure. This is useful if libev doesn't compile due to a missing &quot;NFDBITS&quot; or &quot;fd_mask&quot; definition or it mis-guesses the bitset layout on exotic systems. This usually limits the range of file descriptors to some low limit such as 1024 or might have other limitations (winsocket only allows 64 sockets). The &quot;FD_SETSIZE&quot; macro, set before compilation, configures the maximum size of the &quot;fd_set&quot;.</dd> 
<dt>EV_SELECT_IS_WINSOCKET</dt> 
<dd>When defined to 1, the select backend will assume that select/socket/connect etc. don't understand file descriptors but wants osf handles on win32 (this is the case when the select to be used is the winsock select). This means that it will call &quot;_get_osfhandle&quot; on the fd to convert it to an OS handle. Otherwise, it is assumed that all these functions actually work on fds, even on win32. Should not be defined on non-win32 platforms.</dd> 
<dt>EV_FD_TO_WIN32_HANDLE(fd)</dt> 
<dd>If &quot;EV_SELECT_IS_WINSOCKET&quot; is enabled, then libev needs a way to map file descriptors to socket handles. When not defining this symbol (the default), then libev will call &quot;_get_osfhandle&quot;, which is usually correct. In some cases, programs use their own file descriptor management, in which case they can provide this function to map fds to socket handles.</dd> 
<dt>EV_WIN32_HANDLE_TO_FD(handle)</dt> 
<dd>If &quot;EV_SELECT_IS_WINSOCKET&quot; then libev maps handles to file descriptors using the standard &quot;_open_osfhandle&quot; function. For programs implementing their own fd to handle mapping, overwriting this function makes it easier to do so. This can be done by defining this macro to an appropriate value.</dd> 
<dt>EV_WIN32_CLOSE_FD(fd)</dt> 
<dd>If programs implement their own fd to handle mapping on win32, then this macro can be used to override the &quot;close&quot; function, useful to unregister file descriptors again. Note that the replacement function has to close the underlying OS handle.</dd> 
<dt>EV_USE_WSASOCKET</dt> 
<dd>If defined to be 1, libev will use &quot;WSASocket&quot; to create its internal communication socket, which works better in some environments. Otherwise, the normal &quot;socket&quot; function will be used, which works better in other environments.</dd> 
<dt>EV_USE_POLL</dt> 
<dd>If defined to be 1, libev will compile in support for the &quot;poll&quot;(2) backend. Otherwise it will be enabled on non-win32 platforms. It takes precedence over select.</dd> 
<dt>EV_USE_EPOLL</dt> 
<dd>If defined to be 1, libev will compile in support for the Linux &quot;epoll&quot;(7) backend. Its availability will be detected at runtime, otherwise another method will be used as fallback. This is the preferred backend for GNU/Linux systems. If undefined, it will be enabled if the headers indicate GNU/Linux + Glibc 2.4 or newer, otherwise disabled.</dd> 
<dt>EV_USE_LINUXAIO</dt> 
<dd>If defined to be 1, libev will compile in support for the Linux aio backend (&quot;EV_USE_EPOLL&quot; must also be enabled). If undefined, it will be enabled on linux, otherwise disabled.</dd> 
<dt>EV_USE_IOURING</dt> 
<dd>If defined to be 1, libev will compile in support for the Linux io_uring backend (&quot;EV_USE_EPOLL&quot; must also be enabled). Note thet epoll take precedence because it is faster, so it has to be requested explicitly currently. If undefined, it will be enabled on linux, otherwise disabled.</dd> 
<dt>EV_USE_KQUEUE</dt> 
<dd>If defined to be 1, libev will compile in support for the BSD style &quot;kqueue&quot;(2) backend. Its actual availability will be detected at runtime, otherwise another method will be used as fallback. This is the preferred backend for BSD and BSD-like systems, although on most BSDs kqueue only supports some types of fds correctly (the only platform we found that supports ptys for example was NetBSD), so kqueue might be compiled in, but not be used unless explicitly requested. The best way to use it is to find out whether kqueue supports your type of fd properly and use an embedded kqueue loop.</dd> 
<dt>EV_USE_PORT</dt> 
<dd>If defined to be 1, libev will compile in support for the Solaris 10 port style backend. Its availability will be detected at runtime, otherwise another method will be used as fallback. This is the preferred backend for Solaris 10 systems.</dd> 
<dt>EV_USE_DEVPOLL</dt> 
<dd>Reserved for future expansion, works like the USE symbols above.</dd> 
<dt>EV_USE_INOTIFY</dt> 
<dd>If defined to be 1, libev will compile in support for the Linux inotify interface to speed up &quot;ev_stat&quot; watchers. Its actual availability will be detected at runtime. If undefined, it will be enabled if the headers indicate GNU/Linux + Glibc 2.4 or newer, otherwise disabled.</dd> 
<dt>EV_NO_SMP</dt> 
<dd>If defined to be 1, libev will assume that memory is always coherent between threads, that is, threads can be used, but threads never run on different cpus (or different cpu cores). This reduces dependencies and makes libev faster.</dd> 
<dt>EV_NO_THREADS</dt> 
<dd>If defined to be 1, libev will assume that it will never be called from different threads (that includes signal handlers), which is a stronger assumption than &quot;EV_NO_SMP&quot;, above. This reduces dependencies and makes libev faster.</dd> 
<dt>EV_ATOMIC_T</dt> 
<dd>Libev requires an integer type (suitable for storing 0 or 1) whose access is atomic with respect to other threads or signal contexts. No such type is easily found in the C language, so you can provide your own type that you know is safe for your purposes. It is used both for signal handler &quot;locking&quot; as well as for signal and thread safety in &quot;ev_async&quot; watchers. <p>In the absence of this define, libev will use &quot;sig_atomic_t volatile&quot; (from <i>signal.h</i>), which is usually good enough on most platforms.</p> </dd> 
<dt>EV_H (h)</dt> 
<dd>The name of the <i>ev.h</i> header file used to include it. The default if undefined is &quot;ev.h&quot; in <i>event.h</i>, <i>ev.c</i> and <i>ev++.h</i>. This can be used to virtually rename the <i>ev.h</i> header file in case of conflicts.</dd> 
<dt>EV_CONFIG_H (h)</dt> 
<dd>If &quot;EV_STANDALONE&quot; isn't 1, this variable can be used to override <i>ev.c</i>'s idea of where to find the <i>config.h</i> file, similarly to &quot;EV_H&quot;, above.</dd> 
<dt>EV_EVENT_H (h)</dt> 
<dd>Similarly to &quot;EV_H&quot;, this macro can be used to override <i>event.c</i>'s idea of how the <i>event.h</i> header can be found, the default is &quot;event.h&quot;.</dd> 
<dt>EV_PROTOTYPES (h)</dt> 
<dd>If defined to be 0, then <i>ev.h</i> will not define any function prototypes, but still define all the structs and other symbols. This is occasionally useful if you want to provide your own wrapper functions around libev functions.</dd> 
<dt>EV_MULTIPLICITY</dt> 
<dd>If undefined or defined to 1, then all event-loop-specific functions will have the &quot;struct ev_loop *&quot; as first argument, and you can create additional independent event loops. Otherwise there will be no support for multiple event loops and there is no first event loop pointer argument. Instead, all functions act on the single default loop. <p>Note that &quot;EV_DEFAULT&quot; and &quot;EV_DEFAULT_&quot; will no longer provide a default loop when multiplicity is switched off - you always have to initialise the loop manually in this case.</p> </dd> 
<dt>EV_MINPRI</dt> 
 
<dt>EV_MAXPRI</dt> 
<dd>The range of allowed priorities. &quot;EV_MINPRI&quot; must be smaller or equal to &quot;EV_MAXPRI&quot;, but otherwise there are no non-obvious limitations. You can provide for more priorities by overriding those symbols (usually defined to be -2 and 2, respectively). <p>When doing priority-based operations, libev usually has to linearly search all the priorities, so having many of them (hundreds) uses a lot of space and time, so using the defaults of five priorities (-2 .. +2) is usually fine.</p> <p>If your embedding application does not need any priorities, defining these both to 0 will save some memory and CPU.</p> </dd> 
<dt>EV_PERIODIC_ENABLE, EV_IDLE_ENABLE, EV_EMBED_ENABLE, EV_STAT_ENABLE, EV_PREPARE_ENABLE, EV_CHECK_ENABLE, EV_FORK_ENABLE, EV_SIGNAL_ENABLE, EV_ASYNC_ENABLE, EV_CHILD_ENABLE.</dt> 
<dd>If undefined or defined to be 1 (and the platform supports it), then the respective watcher type is supported. If defined to be 0, then it is not. Disabling watcher types mainly saves code size.</dd> 
<dt>EV_FEATURES</dt> 
<dd>If you need to shave off some kilobytes of code at the expense of some speed (but with the full API), you can define this symbol to request certain subsets of functionality. The default is to enable all features that can be enabled on the platform. <p>A typical way to use this symbol is to define it to 0 (or to a bitset with some broad features you want) and then selectively re-enable additional parts you want, for example if you want everything minimal, but multiple event loop support, async and child watchers and the poll backend, use this:</p>  <pre>   #define EV_FEATURES 0
   #define EV_MULTIPLICITY 1
   #define EV_USE_POLL 1
   #define EV_CHILD_ENABLE 1
   #define EV_ASYNC_ENABLE 1
    </pre> <p>The actual value is a bitset, it can be a combination of the following values (by default, all of these are enabled):</p> </dd>
</dl> <dl> 
<dt>1 - faster/larger code</dt> 
<dd>Use larger code to speed up some operations. <p>Currently this is used to override some inlining decisions (enlarging the code size by roughly 30% on amd64).</p> <p>When optimising for size, use of compiler flags such as &quot;-Os&quot; with gcc is recommended, as well as &quot;-DNDEBUG&quot;, as libev contains a number of assertions.</p> <p>The default is off when &quot;__OPTIMIZE_SIZE__&quot; is defined by your compiler (e.g. gcc with &quot;-Os&quot;).</p> </dd> 
<dt>2 - faster/larger data structures</dt> 
<dd>Replaces the small 2-heap for timer management by a faster 4-heap, larger hash table sizes and so on. This will usually further increase code size and can additionally have an effect on the size of data structures at runtime. <p>The default is off when &quot;__OPTIMIZE_SIZE__&quot; is defined by your compiler (e.g. gcc with &quot;-Os&quot;).</p> </dd> 
<dt>4 - full API configuration</dt> 
<dd>This enables priorities (sets &quot;EV_MAXPRI&quot;=2 and &quot;EV_MINPRI&quot;=-2), and enables multiplicity (&quot;EV_MULTIPLICITY&quot;=1).</dd> 
<dt>8 - full API</dt> 
<dd>This enables a lot of the &quot;lesser used&quot; API functions. See &quot;ev.h&quot; for details on which parts of the API are still available without this feature, and do not complain if this subset changes over time.</dd> 
<dt>16 - enable all optional watcher types</dt> 
<dd>Enables all optional watcher types. If you want to selectively enable only some watcher types other than I/O and timers (e.g. prepare, embed, async, child...) you can enable them manually by defining &quot;EV_watchertype_ENABLE&quot; to 1 instead.</dd> 
<dt>32 - enable all backends</dt> 
<dd>This enables all backends - without this feature, you need to enable at least one backend manually (&quot;EV_USE_SELECT&quot; is a good choice).</dd> 
<dt>64 - enable OS-specific &quot;helper&quot; APIs</dt> 
<dd>Enable inotify, eventfd, signalfd and similar OS-specific helper APIs by default.</dd>
</dl> <p>Compiling with &quot;gcc -Os -DEV_STANDALONE -DEV_USE_EPOLL=1 -DEV_FEATURES=0&quot; reduces the compiled size of libev from 24.7Kb code/2.8Kb data to 6.5Kb code/0.3Kb data on my GNU/Linux amd64 system, while still giving you I/O watchers, timers and monotonic clock support.</p>
<p>With an intelligent-enough linker (gcc+binutils are intelligent enough when you use &quot;-Wl,--gc-sections -ffunction-sections&quot;) functions unused by your program might be left out as well - a binary starting a timer and an I/O watcher then might come out at only 5Kb.</p> <dl> 
<dt>EV_API_STATIC</dt> 
<dd>If this symbol is defined (by default it is not), then all identifiers will have static linkage. This means that libev will not export any identifiers, and you cannot link against libev anymore. This can be useful when you embed libev, only want to use libev functions in a single file, and do not want its identifiers to be visible. <p>To use this, define &quot;EV_API_STATIC&quot; and include <i>ev.c</i> in the file that wants to use libev.</p> <p>This option only works when libev is compiled with a C compiler, as C++ doesn't support the required declaration syntax.</p> </dd> 
<dt>EV_AVOID_STDIO</dt> 
<dd>If this is set to 1 at compiletime, then libev will avoid using stdio functions (printf, scanf, perror etc.). This will increase the code size somewhat, but if your program doesn't otherwise depend on stdio and your libc allows it, this avoids linking in the stdio library which is quite big. <p>Note that error messages might become less precise when this option is enabled.</p> </dd> 
<dt>EV_NSIG</dt> 
<dd>The highest supported signal number, +1 (or, the number of signals): Normally, libev tries to deduce the maximum number of signals automatically, but sometimes this fails, in which case it can be specified. Also, using a lower number than detected (32 should be good for about any system in existence) can save some memory, as libev statically allocates some 12-24 bytes per signal number.</dd> 
<dt>EV_PID_HASHSIZE</dt> 
<dd>&quot;ev_child&quot; watchers use a small hash table to distribute workload by pid. The default size is 16 (or 1 with &quot;EV_FEATURES&quot; disabled), usually more than enough. If you need to manage thousands of children you might want to increase this value (<i>must</i> be a power of two).</dd> 
<dt>EV_INOTIFY_HASHSIZE</dt> 
<dd>&quot;ev_stat&quot; watchers use a small hash table to distribute workload by inotify watch id. The default size is 16 (or 1 with &quot;EV_FEATURES&quot; disabled), usually more than enough. If you need to manage thousands of &quot;ev_stat&quot; watchers you might want to increase this value (<i>must</i> be a power of two).</dd> 
<dt>EV_USE_4HEAP</dt> 
<dd>Heaps are not very cache-efficient. To improve the cache-efficiency of the timer and periodics heaps, libev uses a 4-heap when this symbol is defined to 1. The 4-heap uses more complicated (longer) code but has noticeably faster performance with many (thousands) of watchers. <p>The default is 1, unless &quot;EV_FEATURES&quot; overrides it, in which case it will be 0.</p> </dd> 
<dt>EV_HEAP_CACHE_AT</dt> 
<dd>Heaps are not very cache-efficient. To improve the cache-efficiency of the timer and periodics heaps, libev can cache the timestamp (<i>at</i>) within the heap structure (selected by defining &quot;EV_HEAP_CACHE_AT&quot; to 1), which uses 8-12 bytes more per watcher and a few hundred bytes more code, but avoids random read accesses on heap changes. This improves performance noticeably with many (hundreds) of watchers. <p>The default is 1, unless &quot;EV_FEATURES&quot; overrides it, in which case it will be 0.</p> </dd> 
<dt>EV_VERIFY</dt> 
<dd>Controls how much internal verification (see &quot;ev_verify ()&quot;) will be done: If set to 0, no internal verification code will be compiled in. If set to 1, then verification code will be compiled in, but not called. If set to 2, then the internal verification code will be called once per loop, which can slow down libev. If set to 3, then the verification code will be called very frequently, which will slow down libev considerably. <p>Verification errors are reported via C's &quot;assert&quot; mechanism, so if you disable that (e.g. by defining &quot;NDEBUG&quot;) then no errors will be reported.</p> <p>The default is 1, unless &quot;EV_FEATURES&quot; overrides it, in which case it will be 0.</p> </dd> 
<dt>EV_COMMON</dt> 
<dd>By default, all watchers have a &quot;void *data&quot; member. By redefining this macro to something else you can include more and other types of members. You have to define it each time you include one of the files, though, and it must be identical each time. <p>For example, the perl EV module uses something like this:</p>  <pre>   #define EV_COMMON                       \
     SV *self; /* contains this struct */  \
     SV *cb_sv, *fh /* note no trailing &quot;;&quot; */
    </pre> </dd> 
<dt>EV_CB_DECLARE (type)</dt> 
 
<dt>EV_CB_INVOKE (watcher, revents)</dt> 
 
<dt>ev_set_cb (ev, cb)</dt> 
<dd>Can be used to change the callback member declaration in each watcher, and the way callbacks are invoked and set. Must expand to a struct member definition and a statement, respectively. See the <i>ev.h</i> header file for their default definitions. One possible use for overriding these is to avoid the &quot;struct ev_loop *&quot; as first argument in all cases, or to use method calls instead of plain function calls in C++.</dd>
</dl> <h3>EXPORTED API SYMBOLS</h3>
<p>If you need to re-export the API (e.g. via a DLL) and you need a list of exported symbols, you can use the provided <i>Symbol.*</i> files which list all public symbols, one per line:</p>

<pre>   Symbols.ev      for libev proper
   Symbols.event   for the libevent emulation
</pre>
<p>This can also be used to rename all public symbols to avoid clashes with multiple versions of libev linked together (which is obviously bad in itself, but sometimes it is inconvenient to avoid this).</p>
<p>A sed command like this will create wrapper &quot;#define&quot;'s that you need to include before including <i>ev.h</i>:</p>

<pre>   &lt;Symbols.ev sed -e &quot;s/.*/#define &amp; myprefix_&amp;/&quot; &gt;wrap.h
</pre>
<p>This would create a file <i>wrap.h</i> which essentially looks like this:</p>

<pre>   #define ev_backend     myprefix_ev_backend
   #define ev_check_start myprefix_ev_check_start
   #define ev_check_stop  myprefix_ev_check_stop
   ...
</pre> <h3>EXAMPLES</h3>
<p>For a real-world example of a program the includes libev verbatim, you can have a look at the EV perl module (&lt;http://software.schmorp.de/pkg/EV.html&gt;). It has the libev files in the <i>libev/</i> subdirectory and includes them in the <i>EV/EVAPI.h</i> (public interface) and <i>EV.xs</i> (implementation) files. Only the <i>EV.xs</i> file will be compiled. It is pretty complex because it provides its own header file.</p>
<p>The usage in rxvt-unicode is simpler. It has a <i>ev_cpp.h</i> header file that everybody includes and which overrides some configure choices:</p>

<pre>   #define EV_FEATURES 8
   #define EV_USE_SELECT 1
   #define EV_PREPARE_ENABLE 1
   #define EV_IDLE_ENABLE 1
   #define EV_SIGNAL_ENABLE 1
   #define EV_CHILD_ENABLE 1
   #define EV_USE_STDEXCEPT 0
   #define EV_CONFIG_H &lt;config.h&gt;
   #include &quot;ev++.h&quot;
</pre>
<p>And a <i>ev_cpp.C</i> implementation file that contains libev proper and is compiled:</p>

<pre>   #include &quot;ev_cpp.h&quot;
   #include &quot;ev.c&quot;
</pre> <h2>INTERACTION WITH OTHER PROGRAMS, LIBRARIES OR THE ENVIRONMENT</h2> <h3>THREADS AND COROUTINES</h3>
<p><i>THREADS</i></p>
<p>All libev functions are reentrant and thread-safe unless explicitly documented otherwise, but libev implements no locking itself. This means that you can use as many loops as you want in parallel, as long as there are no concurrent calls into any libev function with the same loop parameter (&quot;ev_default_*&quot; calls have an implicit default loop parameter, of course): libev guarantees that different event loops share no data structures that need any locking.</p>
<p>Or to put it differently: calls with different loop parameters can be done concurrently from multiple threads, calls with the same loop parameter must be done serially (but can be done from different threads, as long as only one thread ever is inside a call at any point in time, e.g. by using a mutex per loop).</p>
<p>Specifically to support threads (and signal handlers), libev implements so-called &quot;ev_async&quot; watchers, which allow some limited form of concurrency on the same event loop, namely waking it up &quot;from the outside&quot;.</p>
<p>If you want to know which design (one loop, locking, or multiple loops without or something else still) is best for your problem, then I cannot help you, but here is some generic advice:</p>
<ul> <li>most applications have a main thread: use the default libev loop in that thread, or create a separate thread running only the default loop. <p>This helps integrating other libraries or software modules that use libev themselves and don't care/know about threading.</p> </li> <li>one loop per thread is usually a good model. <p>Doing this is almost never wrong, sometimes a better-performance model exists, but it is always a good start.</p> </li> <li>other models exist, such as the leader/follower pattern, where one loop is handed through multiple threads in a kind of round-robin fashion. <p>Choosing a model is hard - look around, learn, know that usually you can do better than you currently do :-)</p> </li> <li>often you need to talk to some other thread which blocks in the event loop. <p>&quot;ev_async&quot; watchers can be used to wake them up from other threads safely (or from signal contexts...).</p> <p>An example use would be to communicate signals or other events that only work in the default loop by registering the signal watcher with the default loop and triggering an &quot;ev_async&quot; watcher from the default loop watcher callback into the event loop interested in the signal.</p> </li>
</ul>
<p>See also &quot;THREAD LOCKING EXAMPLE&quot;.</p>
<p><i>COROUTINES</i></p>
<p>Libev is very accommodating to coroutines (&quot;cooperative threads&quot;): libev fully supports nesting calls to its functions from different coroutines (e.g. you can call &quot;ev_run&quot; on the same loop from two different coroutines, and switch freely between both coroutines running the loop, as long as you don't confuse yourself). The only exception is that you must not do this from &quot;ev_periodic&quot; reschedule callbacks.</p>
<p>Care has been taken to ensure that libev does not keep local state inside &quot;ev_run&quot;, and other calls do not usually allow for coroutine switches as they do not call any callbacks.</p> <h3>COMPILER WARNINGS</h3>
<p>Depending on your compiler and compiler settings, you might get no or a lot of warnings when compiling libev code. Some people are apparently scared by this.</p>
<p>However, these are unavoidable for many reasons. For one, each compiler has different warnings, and each user has different tastes regarding warning options. &quot;Warn-free&quot; code therefore cannot be a goal except when targeting a specific compiler and compiler-version.</p>
<p>Another reason is that some compiler warnings require elaborate workarounds, or other changes to the code that make it less clear and less maintainable.</p>
<p>And of course, some compiler warnings are just plain stupid, or simply wrong (because they don't actually warn about the condition their message seems to warn about). For example, certain older gcc versions had some warnings that resulted in an extreme number of false positives. These have been fixed, but some people still insist on making code warn-free with such buggy versions.</p>
<p>While libev is written to generate as few warnings as possible, &quot;warn-free&quot; code is not a goal, and it is recommended not to build libev with any compiler warnings enabled unless you are prepared to cope with them (e.g. by ignoring them). Remember that warnings are just that: warnings, not errors, or proof of bugs.</p> <h3>VALGRIND</h3>
<p>Valgrind has a special section here because it is a popular tool that is highly useful. Unfortunately, valgrind reports are very hard to interpret.</p>
<p>If you think you found a bug (memory leak, uninitialised data access etc.) in libev, then check twice: If valgrind reports something like:</p>

<pre>   ==2274==    definitely lost: 0 bytes in 0 blocks.
   ==2274==      possibly lost: 0 bytes in 0 blocks.
   ==2274==    still reachable: 256 bytes in 1 blocks.
</pre>
<p>Then there is no memory leak, just as memory accounted to global variables is not a memleak - the memory is still being referenced, and didn't leak.</p>
<p>Similarly, under some circumstances, valgrind might report kernel bugs as if it were a bug in libev (e.g. in realloc or in the poll backend, although an acceptable workaround has been found here), or it might be confused.</p>
<p>Keep in mind that valgrind is a very good tool, but only a tool. Don't make it into some kind of religion.</p>
<p>If you are unsure about something, feel free to contact the mailing list with the full valgrind report and an explanation on why you think this is a bug in libev (best check the archives, too :). However, don't be annoyed when you get a brisk &quot;this is no bug&quot; answer and take the chance of learning how to interpret valgrind properly.</p>
<p>If you need, for some reason, empty reports from valgrind for your project I suggest using suppression lists.</p> <h2>PORTABILITY NOTES</h2> <h3>GNU/LINUX 32 BIT LIMITATIONS</h3>
<p>GNU/Linux is the only common platform that supports 64 bit file/large file interfaces but <i>disables</i> them by default.</p>
<p>That means that libev compiled in the default environment doesn't support files larger than 2GiB or so, which mainly affects &quot;ev_stat&quot; watchers.</p>
<p>Unfortunately, many programs try to work around this GNU/Linux issue by enabling the large file API, which makes them incompatible with the standard libev compiled for their system.</p>
<p>Likewise, libev cannot enable the large file API itself as this would suddenly make it incompatible to the default compile time environment, i.e. all programs not using special compile switches.</p> <h3>OS/X AND DARWIN BUGS</h3>
<p>The whole thing is a bug if you ask me - basically any system interface you touch is broken, whether it is locales, poll, kqueue or even the OpenGL drivers.</p>
<p><i>&quot;kqueue&quot;</i><i> is buggy</i></p>
<p>The kqueue syscall is broken in all known versions - most versions support only sockets, many support pipes.</p>
<p>Libev tries to work around this by not using &quot;kqueue&quot; by default on this rotten platform, but of course you can still ask for it when creating a loop - embedding a socket-only kqueue loop into a select-based one is probably going to work well.</p>
<p><i>&quot;poll&quot;</i><i> is buggy</i></p>
<p>Instead of fixing &quot;kqueue&quot;, Apple replaced their (working) &quot;poll&quot; implementation by something calling &quot;kqueue&quot; internally around the 10.5.6 release, so now &quot;kqueue&quot; <i>and</i> &quot;poll&quot; are broken.</p>
<p>Libev tries to work around this by not using &quot;poll&quot; by default on this rotten platform, but of course you can still ask for it when creating a loop.</p>
<p><i>&quot;select&quot;</i><i> is buggy</i></p>
<p>All that's left is &quot;select&quot;, and of course Apple found a way to fuck this one up as well: On OS/X, &quot;select&quot; actively limits the number of file descriptors you can pass in to 1024 - your program suddenly crashes when you use more.</p>
<p>There is an undocumented &quot;workaround&quot; for this - defining &quot;_DARWIN_UNLIMITED_SELECT&quot;, which libev tries to use, so select <i>should</i> work on OS/X.</p> <h3>SOLARIS PROBLEMS AND WORKAROUNDS</h3>
<p><i>&quot;errno&quot;</i><i> reentrancy</i></p>
<p>The default compile environment on Solaris is unfortunately so thread-unsafe that you can't even use components/libraries compiled without &quot;-D_REENTRANT&quot; in a threaded program, which, of course, isn't defined by default. A valid, if stupid, implementation choice.</p>
<p>If you want to use libev in threaded environments you have to make sure it's compiled with &quot;_REENTRANT&quot; defined.</p>
<p><i>Event port backend</i></p>
<p>The scalable event interface for Solaris is called &quot;event ports&quot;. Unfortunately, this mechanism is very buggy in all major releases. If you run into high CPU usage, your program freezes or you get a large number of spurious wakeups, make sure you have all the relevant and latest kernel patches applied. No, I don't know which ones, but there are multiple ones to apply, and afterwards, event ports actually work great.</p>
<p>If you can't get it to work, you can try running the program by setting the environment variable &quot;LIBEV_FLAGS=3&quot; to only allow &quot;poll&quot; and &quot;select&quot; backends.</p> <h3>AIX POLL BUG</h3>
<p>AIX unfortunately has a broken &quot;poll.h&quot; header. Libev works around this by trying to avoid the poll backend altogether (i.e. it's not even compiled in), which normally isn't a big problem as &quot;select&quot; works fine with large bitsets on AIX, and AIX is dead anyway.</p> <h3>WIN32 PLATFORM LIMITATIONS AND WORKAROUNDS</h3>
<p><i>General issues</i></p>
<p>Win32 doesn't support any of the standards (e.g. POSIX) that libev requires, and its I/O model is fundamentally incompatible with the POSIX model. Libev still offers limited functionality on this platform in the form of the &quot;EVBACKEND_SELECT&quot; backend, and only supports socket descriptors. This only applies when using Win32 natively, not when using e.g. cygwin. Actually, it only applies to the microsofts own compilers, as every compiler comes with a slightly differently broken/incompatible environment.</p>
<p>Lifting these limitations would basically require the full re-implementation of the I/O system. If you are into this kind of thing, then note that glib does exactly that for you in a very portable way (note also that glib is the slowest event library known to man).</p>
<p>There is no supported compilation method available on windows except embedding it into other applications.</p>
<p>Sensible signal handling is officially unsupported by Microsoft - libev tries its best, but under most conditions, signals will simply not work.</p>
<p>Not a libev limitation but worth mentioning: windows apparently doesn't accept large writes: instead of resulting in a partial write, windows will either accept everything or return &quot;ENOBUFS&quot; if the buffer is too large, so make sure you only write small amounts into your sockets (less than a megabyte seems safe, but this apparently depends on the amount of memory available).</p>
<p>Due to the many, low, and arbitrary limits on the win32 platform and the abysmal performance of winsockets, using a large number of sockets is not recommended (and not reasonable). If your program needs to use more than a hundred or so sockets, then likely it needs to use a totally different implementation for windows, as libev offers the POSIX readiness notification model, which cannot be implemented efficiently on windows (due to Microsoft monopoly games).</p>
<p>A typical way to use libev under windows is to embed it (see the embedding section for details) and use the following <i>evwrap.h</i> header file instead of <i>ev.h</i>:</p>

<pre>   #define EV_STANDALONE              /* keeps ev from requiring config.h */
   #define EV_SELECT_IS_WINSOCKET 1   /* configure libev for windows select */
   #include &quot;ev.h&quot;
</pre>
<p>And compile the following <i>evwrap.c</i> file into your project (make sure you do <i>not</i> compile the <i>ev.c</i> or any other embedded source files!):</p>

<pre>   #include &quot;evwrap.h&quot;
   #include &quot;ev.c&quot;
</pre>
<p><i>The winsocket </i><i>&quot;select&quot;</i><i> function</i></p>
<p>The winsocket &quot;select&quot; function doesn't follow POSIX in that it requires socket <i>handles</i> and not socket <i>file descriptors</i> (it is also extremely buggy). This makes select very inefficient, and also requires a mapping from file descriptors to socket handles (the Microsoft C runtime provides the function &quot;_open_osfhandle&quot; for this). See the discussion of the &quot;EV_SELECT_USE_FD_SET&quot;, &quot;EV_SELECT_IS_WINSOCKET&quot; and &quot;EV_FD_TO_WIN32_HANDLE&quot; preprocessor symbols for more info.</p>
<p>The configuration for a &quot;naked&quot; win32 using the Microsoft runtime libraries and raw winsocket select is:</p>

<pre>   #define EV_USE_SELECT 1
   #define EV_SELECT_IS_WINSOCKET 1   /* forces EV_SELECT_USE_FD_SET, too */
</pre>
<p>Note that winsockets handling of fd sets is O(n), so you can easily get a complexity in the O(n²) range when using win32.</p>
<p><i>Limited number of file descriptors</i></p>
<p>Windows has numerous arbitrary (and low) limits on things.</p>
<p>Early versions of winsocket's select only supported waiting for a maximum of 64 handles (probably owning to the fact that all windows kernels can only wait for 64 things at the same time internally; Microsoft recommends spawning a chain of threads and wait for 63 handles and the previous thread in each. Sounds great!).</p>
<p>Newer versions support more handles, but you need to define &quot;FD_SETSIZE&quot; to some high number (e.g. 2048) before compiling the winsocket select call (which might be in libev or elsewhere, for example, perl and many other interpreters do their own select emulation on windows).</p>
<p>Another limit is the number of file descriptors in the Microsoft runtime libraries, which by default is 64 (there must be a hidden <i>64</i> fetish or something like this inside Microsoft). You can increase this by calling &quot;_setmaxstdio&quot;, which can increase this limit to 2048 (another arbitrary limit), but is broken in many versions of the Microsoft runtime libraries. This might get you to about 512 or 2048 sockets (depending on windows version and/or the phase of the moon). To get more, you need to wrap all I/O functions and provide your own fd management, but the cost of calling select (O(n²)) will likely make this unworkable.</p> <h3>PORTABILITY REQUIREMENTS</h3>
<p>In addition to a working ISO-C implementation and of course the backend-specific APIs, libev relies on a few additional extensions:</p>
<dl> 
<dt>&quot;void (*)(ev_watcher_type *, int revents)&quot; must have compatible calling conventions regardless of &quot;ev_watcher_type *&quot;.</dt> 
<dd>Libev assumes not only that all watcher pointers have the same internal structure (guaranteed by POSIX but not by ISO C for example), but it also assumes that the same (machine) code can be used to call any watcher callback: The watcher callbacks have different type signatures, but libev calls them using an &quot;ev_watcher *&quot; internally.</dd> 
<dt>null pointers and integer zero are represented by 0 bytes</dt> 
<dd>Libev uses &quot;memset&quot; to initialise structs and arrays to 0 bytes, and relies on this setting pointers and integers to null.</dd> 
<dt>pointer accesses must be thread-atomic</dt> 
<dd>Accessing a pointer value must be atomic, it must both be readable and writable in one piece - this is the case on all current architectures.</dd> 
<dt>&quot;sig_atomic_t volatile&quot; must be thread-atomic as well</dt> 
<dd>The type &quot;sig_atomic_t volatile&quot; (or whatever is defined as &quot;EV_ATOMIC_T&quot;) must be atomic with respect to accesses from different threads. This is not part of the specification for &quot;sig_atomic_t&quot;, but is believed to be sufficiently portable.</dd> 
<dt>&quot;sigprocmask&quot; must work in a threaded environment</dt> 
<dd>Libev uses &quot;sigprocmask&quot; to temporarily block signals. This is not allowed in a threaded program (&quot;pthread_sigmask&quot; has to be used). Typical pthread implementations will either allow &quot;sigprocmask&quot; in the &quot;main thread&quot; or will block signals process-wide, both behaviours would be compatible with libev. Interaction between &quot;sigprocmask&quot; and &quot;pthread_sigmask&quot; could complicate things, however. <p>The most portable way to handle signals is to block signals in all threads except the initial one, and run the signal handling loop in the initial thread as well.</p> </dd> 
<dt>&quot;long&quot; must be large enough for common memory allocation sizes</dt> 
<dd>To improve portability and simplify its API, libev uses &quot;long&quot; internally instead of &quot;size_t&quot; when allocating its data structures. On non-POSIX systems (Microsoft...) this might be unexpectedly low, but is still at least 31 bits everywhere, which is enough for hundreds of millions of watchers.</dd> 
<dt>&quot;double&quot; must hold a time value in seconds with enough accuracy</dt> 
<dd>The type &quot;double&quot; is used to represent timestamps. It is required to have at least 51 bits of mantissa (and 9 bits of exponent), which is good enough for at least into the year 4000 with millisecond accuracy (the design goal for libev). This requirement is overfulfilled by implementations using IEEE 754, which is basically all existing ones. <p>With IEEE 754 doubles, you get microsecond accuracy until at least the year 2255 (and millisecond accuracy till the year 287396 - by then, libev is either obsolete or somebody patched it to use &quot;long double&quot; or something like that, just kidding).</p> </dd>
</dl>
<p>If you know of other additional requirements drop me a note.</p> <h2>ALGORITHMIC COMPLEXITIES</h2>
<p>In this section the complexities of (many of) the algorithms used inside libev will be documented. For complexity discussions about backends see the documentation for &quot;ev_default_init&quot;.</p>
<p>All of the following are about amortised time: If an array needs to be extended, libev needs to realloc and move the whole array, but this happens asymptotically rarer with higher number of elements, so O(1) might mean that libev does a lengthy realloc operation in rare cases, but on average it is much faster and asymptotically approaches constant time.</p>
<dl> 
<dt>Starting and stopping timer/periodic watchers: O(log skipped_other_timers)</dt> 
<dd>This means that, when you have a watcher that triggers in one hour and there are 100 watchers that would trigger before that, then inserting will have to skip roughly seven (&quot;ld 100&quot;) of these watchers.</dd> 
<dt>Changing timer/periodic watchers (by autorepeat or calling again): O(log skipped_other_timers)</dt> 
<dd>That means that changing a timer costs less than removing/adding them, as only the relative motion in the event queue has to be paid for.</dd> 
<dt>Starting io/check/prepare/idle/signal/child/fork/async watchers: O(1)</dt> 
<dd>These just add the watcher into an array or at the head of a list.</dd> 
<dt>Stopping check/prepare/idle/fork/async watchers: O(1)</dt> 
 
<dt>Stopping an io/signal/child watcher: O(number_of_watchers_for_this_(fd/signal/pid % EV_PID_HASHSIZE))</dt> 
<dd>These watchers are stored in lists, so they need to be walked to find the correct watcher to remove. The lists are usually short (you don't usually have many watchers waiting for the same fd or signal: one is typical, two is rare).</dd> 
<dt>Finding the next timer in each loop iteration: O(1)</dt> 
<dd>By virtue of using a binary or 4-heap, the next timer is always found at a fixed position in the storage array.</dd> 
<dt>Each change on a file descriptor per loop iteration: O(number_of_watchers_for_this_fd)</dt> 
<dd>A change means an I/O watcher gets started or stopped, which requires libev to recalculate its status (and possibly tell the kernel, depending on backend and whether &quot;ev_io_set&quot; was used).</dd> 
<dt>Activating one watcher (putting it into the pending state): O(1)</dt> 
 
<dt>Priority handling: O(number_of_priorities)</dt> 
<dd>Priorities are implemented by allocating some space for each priority. When doing priority-based operations, libev usually has to linearly search all the priorities, but starting/stopping and activating watchers becomes O(1) with respect to priority handling.</dd> 
<dt>Sending an ev_async: O(1)</dt> 
 
<dt>Processing ev_async_send: O(number_of_async_watchers)</dt> 
 
<dt>Processing signals: O(max_signal_number)</dt> 
<dd>Sending involves a system call <i>iff</i> there were no other &quot;ev_async_send&quot; calls in the current loop iteration and the loop is currently blocked. Checking for async and signal events involves iterating over all running async watchers or all signal numbers.</dd>
</dl> <h2>PORTING FROM LIBEV 3.X TO 4.X</h2>
<p>The major version 4 introduced some incompatible changes to the API.</p>
<p>At the moment, the &quot;ev.h&quot; header file provides compatibility definitions for all changes, so most programs should still compile. The compatibility layer might be removed in later versions of libev, so better update to the new API early than late.</p>
<dl> 
<dt>&quot;EV_COMPAT3&quot; backwards compatibility mechanism</dt> 
<dd>The backward compatibility mechanism can be controlled by &quot;EV_COMPAT3&quot;. See &quot;PREPROCESSOR SYMBOLS/MACROS&quot; in the &quot;EMBEDDING&quot; section.</dd> 
<dt>&quot;ev_default_destroy&quot; and &quot;ev_default_fork&quot; have been removed</dt> 
<dd>These calls can be replaced easily by their &quot;ev_loop_xxx&quot; counterparts:  <pre>   ev_loop_destroy (EV_DEFAULT_UC);
   ev_loop_fork (EV_DEFAULT);
    </pre> </dd> 
<dt>function/symbol renames</dt> 
<dd>A number of functions and symbols have been renamed:  <pre>  ev_loop         =&gt; ev_run
  EVLOOP_NONBLOCK =&gt; EVRUN_NOWAIT
  EVLOOP_ONESHOT  =&gt; EVRUN_ONCE
  ev_unloop       =&gt; ev_break
  EVUNLOOP_CANCEL =&gt; EVBREAK_CANCEL
  EVUNLOOP_ONE    =&gt; EVBREAK_ONE
  EVUNLOOP_ALL    =&gt; EVBREAK_ALL
  EV_TIMEOUT      =&gt; EV_TIMER
  ev_loop_count   =&gt; ev_iteration
  ev_loop_depth   =&gt; ev_depth
  ev_loop_verify  =&gt; ev_verify
    </pre> <p>Most functions working on &quot;struct ev_loop&quot; objects don't have an &quot;ev_loop_&quot; prefix, so it was removed; &quot;ev_loop&quot;, &quot;ev_unloop&quot; and associated constants have been renamed to not collide with the &quot;struct ev_loop&quot; anymore and &quot;EV_TIMER&quot; now follows the same naming scheme as all other watcher types. Note that &quot;ev_loop_fork&quot; is still called &quot;ev_loop_fork&quot; because it would otherwise clash with the &quot;ev_fork&quot; typedef.</p> </dd> 
<dt>&quot;EV_MINIMAL&quot; mechanism replaced by &quot;EV_FEATURES&quot;</dt> 
<dd>The preprocessor symbol &quot;EV_MINIMAL&quot; has been replaced by a different mechanism, &quot;EV_FEATURES&quot;. Programs using &quot;EV_MINIMAL&quot; usually compile and work, but the library code will of course be larger.</dd>
</dl> <h2>GLOSSARY</h2>
<dl> 
<dt>active</dt> 
<dd>A watcher is active as long as it has been started and not yet stopped. See &quot;WATCHER STATES&quot; for details.</dd> 
<dt>application</dt> 
<dd>In this document, an application is whatever is using libev.</dd> 
<dt>backend</dt> 
<dd>The part of the code dealing with the operating system interfaces.</dd> 
<dt>callback</dt> 
<dd>The address of a function that is called when some event has been detected. Callbacks are being passed the event loop, the watcher that received the event, and the actual event bitset.</dd> 
<dt>callback/watcher invocation</dt> 
<dd>The act of calling the callback associated with a watcher.</dd> 
<dt>event</dt> 
<dd>A change of state of some external event, such as data now being available for reading on a file descriptor, time having passed or simply not having any other events happening anymore. <p>In libev, events are represented as single bits (such as &quot;EV_READ&quot; or &quot;EV_TIMER&quot;).</p> </dd> 
<dt>event library</dt> 
<dd>A software package implementing an event model and loop.</dd> 
<dt>event loop</dt> 
<dd>An entity that handles and processes external events and converts them into callback invocations.</dd> 
<dt>event model</dt> 
<dd>The model used to describe how an event loop handles and processes watchers and events.</dd> 
<dt>pending</dt> 
<dd>A watcher is pending as soon as the corresponding event has been detected. See &quot;WATCHER STATES&quot; for details.</dd> 
<dt>real time</dt> 
<dd>The physical time that is observed. It is apparently strictly monotonic :)</dd> 
<dt>wall-clock time</dt> 
<dd>The time and date as shown on clocks. Unlike real time, it can actually be wrong and jump forwards and backwards, e.g. when you adjust your clock.</dd> 
<dt>watcher</dt> 
<dd>A data structure that describes interest in certain events. Watchers need to be started (attached to an event loop) before they can receive events.</dd>
</dl> <h2>AUTHOR</h2>
<p>Marc Lehmann &lt;libev@schmorp.de&gt;, with repeated corrections by Mikael Magnusson and Emanuele Giaquinta, and minor corrections by many others.</p>
