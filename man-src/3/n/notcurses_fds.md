---
title: "notcurses_fds(3)"
name: "notcurses_fds"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_fds/"
description: "notcurses_fds – dumping file descriptors and subprocesses to planes"
---

<p>notcurses_fds – dumping file descriptors and subprocesses to planes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;</code></pre><dl> 
 
<dd> <pre>struct ncplane;
struct ncfdplane;
struct ncsubproc;
typedef struct ncfdplane_options {
  void* curry; // parameter provided to callbacks
  bool follow; // keep reading after hitting end?
} ncfdplane_options;
typedef struct ncsubproc_options {
  void* curry; // parameter provided to callbacks
  uint64_t restart_period;  // restart after exit
} ncsubproc_options;
    </pre> </dd>
</dl><pre><code>typedef int(ncfdplane_callback)(struct ncfdplane n, const void* buf, size_t s, void* curry);
typedef int(ncfdplane_done_cb)(struct ncfdplane n, int fderrno, void* curry);
struct ncfdplane* ncfdplane_create(struct ncplane* n, const ncfdplane_options* opts, int fd, ncfdplane_callback cbfxn, ncfdplane_done_cb donecbfxn);
struct ncplane* ncfdplane_plane(struct ncfdplane* n);
int ncfdplane_destroy(struct ncfdplane* n);
struct ncsubproc* ncsubproc_createv(struct ncplane* n, const ncsubproc_options* opts, const char* bin, char* const arg[], ncfdplane_callback cbfxn, ncfdplane_done_cb donecbfxn);
struct ncsubproc* ncsubproc_createvp(struct ncplane* n, const ncsubproc_options* opts, const char* bin, char* const arg[], ncfdplane_callback cbfxn, ncfdplane_done_cb donecbfxn);
struct ncsubproc* ncsubproc_createvpe(struct ncplane* n, const ncsubproc_options* opts, const char* bin, char* const arg[], char* const env[], ncfdplane_callback cbfxn, ncfdplane_done_cb donecbfxn);
struct ncplane* ncsubproc_plane(struct ncsubproc* n);
int ncsubproc_destroy(struct ncsubproc* n);</code></pre><h2>DESCRIPTION</h2>
<p>These widgets cause a file descriptor to be read until EOF, and written to a scrolling <b>ncplane</b>. The reading will take place in a notcurses-managed context (the particulars of this context are not defined, and should not be depended upon), which will invoke the provided callbacks with the data read. Essentially, they are simply portable interfaces to asynchronous reading, with <b>ncsubproc</b> also providing subprocess management.</p>
<p>If <b>ncsubproc_destroy</b> is called before the subprocess has exited, it will be sent a SIGKILL. If <b>ncsubproc_destroy</b> or <b>ncfdplane_destroy</b> is called while a callback is being invoked, the destroy function will block until the callback is done being invoked. If a user callback returns non-0, the calling object will destroy itself. If a user callback calls the relevant destroy function itself, the thread will exit as if non-0 had been returned, and the <b>ncsubproc</b>'s resources will at that time be reclaimed.</p>
<p>It is essential that the destroy function be called once and only once, whether it is from within the thread's context, or external to that context.</p> <h2>NOTES</h2>
<p><b>ncsubproc</b> makes use of pidfds and <b><a href="/docs/linux/man/2-pidfd_send_signal/">pidfd_send_signal</a>(2)</b>, and thus makes reliable use of signals (it will never target a process other than the true subprocess).</p>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-pidfd_open/">pidfd_open</a>(2)</b>, <b>notcurses(3)</b>, <b>notcurses_plane(3)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
