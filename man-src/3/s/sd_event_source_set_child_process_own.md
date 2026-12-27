---
title: "sd_event_source_set_child_process_own(3)"
name: "sd_event_source_set_child_process_own"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_source_set_child_process_own/"
description: "sd_event_add_child, sd_event_add_child_pidfd, sd_event_source_get_child_pid, sd_event_source_get_child_pidfd, sd_event_source_get_child_pidfd_own, sd_event_source_set_child_pidfd_own, sd_event_source_get_child_process_own, sd_event_source_set_child_process_own, sd_event_source_send_child_signal, sd_event_child_handler_t – Add a child process state change event source to an event loop"
---

<p>sd_event_add_child, sd_event_add_child_pidfd, sd_event_source_get_child_pid, sd_event_source_get_child_pidfd, sd_event_source_get_child_pidfd_own, sd_event_source_set_child_pidfd_own, sd_event_source_get_child_process_own, sd_event_source_set_child_process_own, sd_event_source_send_child_signal, sd_event_child_handler_t - Add a child process state change event source to an event loop</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
typedef struct sd_event_source sd_event_source;
typedef int (*sd_event_child_handler_t)(sd_event_source *s, const siginfo_t *si, void *userdata);
int sd_event_add_child(sd_event *event, sd_event_source **source, pid_t pid, int options, sd_event_child_handler_t handler, void *userdata);
int sd_event_add_child_pidfd(sd_event *event, sd_event_source **source, int pidfd, int options, sd_event_child_handler_t handler, void *userdata);
int sd_event_source_get_child_pid(sd_event_source *source, pid_t *ret);
int sd_event_source_get_child_pidfd(sd_event_source *source);
int sd_event_source_get_child_pidfd_own(sd_event_source *source);
int sd_event_source_set_child_pidfd_own(sd_event_source *source, int own);
int sd_event_source_get_child_process_own(sd_event_source *source);
int sd_event_source_set_child_process_own(sd_event_source *source, int own);
int sd_event_source_send_child_signal(sd_event_source *source, int sig, const siginfo_t *info, unsigned flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_add_child()</b> adds a new child process state change event source to an event loop. The event loop object is specified in the <i>event</i> parameter, the event source object is returned in the <i>source</i> parameter. The <i>pid</i> parameter specifies the PID of the process to watch, which must be a direct child process of the invoking process. The <i>options</i> parameter determines which state changes will be watched for. It must contain an OR-ed mask of <b>WEXITED</b> (watch for the child process terminating), <b>WSTOPPED</b> (watch for the child process being stopped by a signal), <b>WCONTINUED</b> (watch for the child process being resumed by a signal) and <b>WNOWAIT</b> (Do not reap the child process after it exits). See <b><a href="/docs/linux/man/2-waitid/">waitid</a></b>(2) for further information.</p>
<p>The <i>handler</i> must be a function to call when the process changes state or <b>NULL</b>. The handler function will be passed the <i>userdata</i> pointer, which may be chosen freely by the caller. The handler also receives a pointer to a siginfo_t structure containing information about the child process event. The handler may return negative to signal an error (see below), other return values are ignored. If <i>handler</i> is <b>NULL</b>, a default handler that calls <b>sd_event_exit</b>(3) will be used.</p>
<p>Only a single handler may be installed for a specific child process. The handler is enabled for a single event (<b>SD_EVENT_ONESHOT</b>), but this may be changed with <b>sd_event_source_set_enabled</b>(3). If the handler function returns a negative error code, it will either be disabled after the invocation, even if the <b>SD_EVENT_ON</b> mode was requested before, or it will cause the loop to terminate, see <b>sd_event_source_set_exit_on_failure</b>(3).</p>
<p>To destroy an event source object use <b>sd_event_source_unref</b>(3), but note that the event source is only removed from the event loop when all references to the event source are dropped. To make sure an event source does not fire anymore, even when there's still a reference to it kept, consider setting the event source to <b>SD_EVENT_OFF</b> with <b>sd_event_source_set_enabled</b>(3).</p>
<p>The kernel autoreaping logic must be disabled for this function to work as expected (see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)).</p>
<p>When watching for <b>WSTOPPED</b> or <b>WCONTINUED</b>, the <b>SIGCHLD</b> signal must be blocked in all threads before this function is called (using <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2) or <b><a href="/docs/linux/man/3-pthread_sigmask/">pthread_sigmask</a></b>(3)).</p>
<p>If the second parameter of <b>sd_event_add_child()</b> is passed as <b>NULL</b> no reference to the event source object is returned. In this case, the event source is considered &quot;floating&quot;, and will be destroyed implicitly when the event loop itself is destroyed.</p>
<p>Note that the <i>handler</i> function is invoked at a time where the child process is not reaped yet (and thus still is exposed as a zombie process by the kernel). However, the child will be reaped automatically after the function returns. Child processes for which no child process state change event sources are installed will not be reaped by the event loop implementation.</p>
<p>If the <i>handler</i> parameter to <b>sd_event_add_child()</b> is <b>NULL</b>, and the event source fires, this will be considered a request to exit the event loop. In this case, the <i>userdata</i> parameter, cast to an integer, is passed as the exit code parameter to <b>sd_event_exit</b>(3).</p>
<p>If both a child process state change event source and a <b>SIGCHLD</b> signal event source is installed in the same event loop, the configured event source priorities decide which event source is dispatched first. If the signal handler is processed first, it should leave the child processes for which child process state change event sources are installed unreaped.</p>
<p><b>sd_event_add_child_pidfd()</b> is similar to <b>sd_event_add_child()</b> but takes a file descriptor referencing the process (&quot;pidfd&quot;) instead of the numeric PID. A suitable file descriptor may be acquired via <b><a href="/docs/linux/man/2-pidfd_open/">pidfd_open</a></b>(2) and related calls. The passed file descriptor is not closed when the event source is freed again, unless <b>sd_event_source_set_child_pidfd_own()</b> is used to turn this behaviour on. Note that regardless which of <b>sd_event_add_child()</b> and <b>sd_event_add_child_pidfd()</b> is used for allocating an event source, the watched process has to be a direct child process of the invoking process. Also in both cases <b>SIGCHLD</b> has to be blocked in the invoking process when watching for <b>WSTOPPED</b> or <b>WCONTINUED</b> and the kernel autoreaping logic has to be disabled.</p>
<p><b>sd_event_source_get_child_pid()</b> retrieves the configured PID of a child process state change event source created previously with <b>sd_event_add_child()</b>. It takes the event source object as the <i>source</i> parameter and a pointer to a <b>pid_t</b> variable to return the process ID in.</p>
<p><b>sd_event_source_get_child_pidfd()</b> retrieves the file descriptor referencing the watched process (&quot;pidfd&quot;). The event loop internally makes use of pidfds to watch child processes, regardless of whether the individual event sources are allocated via <b>sd_event_add_child()</b> or <b>sd_event_add_child_pidfd()</b>. If the latter call was used to allocate the event source, this function returns the original file descriptor used for allocation. This call takes the event source object as the <i>source</i> parameter and returns the numeric file descriptor.</p>
<p><b>sd_event_source_get_child_pidfd_own()</b> may be used to query whether the pidfd the event source encapsulates shall be closed when the event source is freed. This function returns zero if the pidfd shall be left open, and positive if it shall be closed automatically. By default, this setting defaults to on if the event source was allocated via <b>sd_event_add_child()</b> and off if it was allocated via <b>sd_event_add_child_pidfd()</b>. The <b>sd_event_source_set_child_pidfd_own()</b> function may be used to change the setting and takes a boolean parameter with the new setting.</p>
<p><b>sd_event_source_get_child_process_own()</b> may be used to query whether the process the event source watches shall be killed (with <b>SIGKILL</b>) and reaped when the event source is freed. This function returns zero if the process shell be left running, and positive if it shall be killed and reaped automatically. By default, this setting defaults to off. The <b>sd_event_source_set_child_process_own()</b> function may be used to change the setting and takes a boolean parameter with the new setting. Note that currently if the calling process is terminated abnormally the watched process might survive even thought the event source ceases to exist. This behaviour might change eventually.</p>
<p><b>sd_event_source_send_child_signal()</b> may be used to send a UNIX signal to the watched process via <b><a href="/docs/linux/man/2-pidfd_send_signal/">pidfd_send_signal</a></b>(2). The specified parameters match those of the underlying system call, except that the <i>info</i> is never modified (and is thus declared constant). Like for the underlying system call, the <i>flags</i> parameter currently must be zero.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0 or a positive integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ENOMEM</b></p>
<p>Not enough memory to allocate an object.</p>
<p><b>-EINVAL</b></p>
<p>An invalid argument has been passed. This includes specifying an empty mask in <i>options</i> or a mask which contains values different than a combination of <b>WEXITED</b>, <b>WSTOPPED</b>, and <b>WCONTINUED</b>.</p>
<p><b>-EBUSY</b></p>
<p>A handler is already installed for this child process, or <b>SIGCHLD</b> is not blocked.</p>
<p><b>-ESTALE</b></p>
<p>The event loop is already terminated.</p>
<p><b>-ECHILD</b></p>
<p>The event loop has been created in a different process, library or module instance.</p>
<p><b>-EDOM</b></p>
<p>The passed event source is not a child process event source.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>EXAMPLE</h2>
<p><b>Example 1. Exit loop when the child terminates</b></p>
 <pre>/* SPDX-License-Identifier: MIT-0 */
#define _GNU_SOURCE 1
#include &lt;assert.h&gt;
#include &lt;stdio.h&gt;
#include &lt;unistd.h&gt;
#include &lt;systemd/sd-event.h&gt;
int main(int argc, char **argv) {
  pid_t pid = fork();
  assert(pid &gt;= 0);
  if (pid == 0)  /* child */
    sleep(1);
  else {         /* parent */
    sd_event *e = NULL;
    int r;
    /* Create the default event loop */
    sd_event_default(&amp;e);
    assert(e);
    /* We create a floating child event source (attached to 'e').
     * The default handler will be called with 666 as userdata, which
     * will become the exit value of the loop. */
    r = sd_event_add_child(e, NULL, pid, WEXITED, NULL, (void*) 666);
    assert(r &gt;= 0);
    r = sd_event_loop(e);
    assert(r == 666);
    sd_event_unref(e);
  }
  return 0;
}</pre> <h2>HISTORY</h2>
<p><b>sd_event_add_child()</b>, <b>sd_event_child_handler_t()</b>, and <b>sd_event_source_get_child_pid()</b> were added in version 217.</p>
<p><b>sd_event_add_child_pidfd()</b>, <b>sd_event_source_get_child_pidfd()</b>, <b>sd_event_source_get_child_pidfd_own()</b>, <b>sd_event_source_set_child_pidfd_own()</b>, <b>sd_event_source_get_child_process_own()</b>, <b>sd_event_source_set_child_process_own()</b>, and <b>sd_event_source_send_child_signal()</b> were added in version 245.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-event</b>(3), <b>sd_event_new</b>(3), <b>sd_event_now</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_inotify</b>(3), <b>sd_event_add_defer</b>(3), <b>sd_event_source_set_enabled</b>(3), <b>sd_event_source_set_priority</b>(3), <b>sd_event_source_set_userdata</b>(3), <b>sd_event_source_set_description</b>(3), <b>sd_event_source_set_floating</b>(3), <b><a href="/docs/linux/man/2-waitid/">waitid</a></b>(2), <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), <b><a href="/docs/linux/man/3-pthread_sigmask/">pthread_sigmask</a></b>(3), <b><a href="/docs/linux/man/2-pidfd_open/">pidfd_open</a></b>(2), <b><a href="/docs/linux/man/2-pidfd_send_signal/">pidfd_send_signal</a></b>(2), <b><a href="/docs/linux/man/2-rt_sigqueueinfo/">rt_sigqueueinfo</a></b>(2), <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2)</p>
