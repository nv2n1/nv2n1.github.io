---
title: "ares_process_fds(3)"
name: "ares_process_fds"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_process_fds/"
description: "ares_process_fds, ares_process_fd, ares_process – Process events for name resolution"
---

<p>ares_process_fds, ares_process_fd, ares_process – Process events for name resolution</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
/*! Events used by ares_fd_events_t */
typedef enum {
  ARES_FD_EVENT_NONE  = 0,      /*!&lt; No events */
  ARES_FD_EVENT_READ  = 1 &lt;&lt; 0, /*!&lt; Read event (including disconnect/error) */
  ARES_FD_EVENT_WRITE = 1 &lt;&lt; 1  /*!&lt; Write event */
} ares_fd_eventflag_t;
/*! Type holding a file descriptor and mask of events, used by
 *  ares_process_fds() */
typedef struct {
  ares_socket_t fd;     /*!&lt; File descriptor */
  unsigned int  events; /*!&lt; Mask of ares_fd_event_t */
} ares_fd_events_t;
typedef enum {
  ARES_PROCESS_FLAG_NONE        = 0,
  ARES_PROCESS_FLAG_SKIP_NON_FD = 1 &lt;&lt; 0
} ares_process_flag_t;
ares_status_t ares_process_fds(ares_channel_t         *channel,
                               const ares_fd_events_t *events,
                               size_t                  nevents,
                               unsigned int            flags)
void ares_process_fd(ares_channel_t *channel,
                     ares_socket_t read_fd,
                     ares_socket_t write_fd)
void ares_process(ares_channel_t *channel,
                  fd_set *read_fds,
                  fd_set *write_fds)</code></pre><h2>DESCRIPTION</h2>
<p>These functions must be used by integrators choosing not to use the EventThread enabled via <b>ARES_OPT_EVENT_THREAD</b> passed to <b>ares_init_options</b>. This assumes integrators already have their own event loop handling event notifications for various file descriptors and wish to do the same with their integration with c-ares.</p>
<p>The <b>ares_process_fds(3)</b> function handles input/output events on file descriptors and timeouts associated with queries pending on the channel identified by <i>channel</i>. The file descriptors to be processed are passed in an array of <i>ares_fd_events_t</i> data structures in the <i>fd</i> member, and events are a bitwise mask of <i>ares_fd_eventflag_t</i> in the <i>event</i> member. This function can also be used to process timeouts by passing NULL to the <i>events</i> member with <i>nevents</i> value of 0. Flags may also be specified in the <i>flags</i> field and are defined in <b>ares_process_flag_t</b>.</p>
<p><b>ARES_PROCESS_FLAG_SKIP_NON_FD</b> can be specified to specifically skip any processing unrelated to the file descriptor events passed in, examples include timeout processing and cleanup handling. This is useful if an integrator knows they will be sending multiple <i>ares_process_fds(3)</i> requests and wants to skip that extra processing. However, the integrator must send the final request with the flag so that timeout and other processing gets performed before their event loop waits on additional events.</p>
<p>It is allowable to use an <i>ares_fd_events_t</i> with <i>events</i> member of value <i>ARES_FD_EVENT_NONE</i> (0) if there are no events for a given file descriptor if an integrator wishes to simply maintain an array with all possible file descriptors and update readiness via the <i>event</i> member.</p>
<p>This function will return <i>ARES_ENOMEM</i> in out of memory conditions, otherwise will return <i>ARES_SUCCESS</i>.</p>
<p>This function is recommended over <b>ares_process_fd(3)</b> since it can handle processing of multiple file descriptors at once, thus skipping repeating additional logic such as timeout processing which would be required if calling <b>ares_process_fd(3)</b> for multiple file descriptors notified at the same time.</p>
<p>This function is typically used with the <i>ARES_OPT_SOCK_STATE_CB</i> option.</p>
<p><b><a href="/docs/linux/man/3-ares_timeout/">ares_timeout</a>(3)</b> should be used to retrieve the desired timeout, and when the timeout expires, the integrator must call <b>ares_process_fds(3)</b> with a NULL <i>events</i> array. (or <b>ares_process_fd(3)</b> with both sockets set to <i>ARES_SOCKET_BAD</i>). There is no need to do this if events are also delivered for any file descriptors as timeout processing will automatically be handled by any call to <b>ares_process_fds(3)</b> or <b>ares_process_fd(3)</b>.</p>
<p>The <b>ares_process_fd(3)</b> function is the same as <b>ares_process_fds(3)</b> except can only process a single read and write file descriptor at a time. New integrators should use <b>ares_process_fds(3)</b> if possible.</p>
<p>The <b><a href="/docs/linux/man/3-ares_process/">ares_process</a>(3)</b> function works in the same manner, except it works on <i>fd_sets</i> as is used by <b><a href="/docs/linux/man/3-select/">select</a>(3)</b> and retrieved by <b><a href="/docs/linux/man/3-ares_fds/">ares_fds</a>(3)</b>. This method is deprecated and should not be used in modern applications due to known limitations to the <b><a href="/docs/linux/man/3-select/">select</a>(3)</b> implementation.</p>
 <h2>AVAILABILITY</h2>
<p><b>ares_process_fds(3)</b> was introduced in c-ares 1.34.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_fds/">ares_fds</a></b>(3), <b><a href="/docs/linux/man/3-ares_timeout/">ares_timeout</a></b>(3), <b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a></b>(3) with <i>ARES_OPT_EVENT_THREAD</i> or <i>ARES_OPT_SOCK_STATE_CB</i></p>
