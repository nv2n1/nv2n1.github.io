---
title: "wl_client(3)"
name: "wl_client"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wl_client/"
description: "wl_client"
---

<p>wl_client</p> <h2>SYNOPSIS</h2>
<h3>Public Member Functions</h3><pre><code>void wl_client_flush (struct wl_client *client)
struct wl_display * wl_client_get_display (struct wl_client *client)
void wl_client_get_credentials (const struct wl_client *client, pid_t *pid, uid_t *uid, gid_t *gid)
int wl_client_get_fd (struct wl_client *client)
struct wl_resource * wl_client_get_object (struct wl_client *client, uint32_t id)
void wl_client_post_implementation_error (struct wl_client *client, char const *msg,...)
void wl_client_add_destroy_listener (struct wl_client *client, struct wl_listener *listener)
void wl_client_add_destroy_late_listener (struct wl_client *client, struct wl_listener *listener)
struct wl_list * wl_client_get_link (struct wl_client *client)
struct wl_client * wl_client_from_link (struct wl_list *link)
void wl_client_add_resource_created_listener (struct wl_client *client, struct wl_listener *listener)
void wl_client_for_each_resource (struct wl_client *client, wl_client_for_each_resource_iterator_func_t iterator, void *user_data)
void wl_client_set_max_buffer_size (struct wl_client *client, size_t max_buffer_size)</code></pre><h3>Data Fields</h3><p>struct wl_connection * connection struct wl_event_source * source struct wl_display * display struct wl_resource * display_resource struct wl_list link struct wl_map objects struct wl_priv_signal destroy_signal struct wl_priv_signal destroy_late_signal pid_t pid uid_t uid gid_t gid bool error struct wl_priv_signal resource_created_signal void * data wl_user_data_destroy_func_t data_dtor</p><h2>Member Function Documentation</h2> <h3>void wl_client_add_destroy_late_listener (struct <b>wl_client</b> * client, struct <b>wl_listener</b> * listener)</h3>
<p>Add a listener to be called at the end of <b>wl_client</b> destruction</p>

<p>The listener provided will be called when <b>wl_client</b> destroy is nearly complete, after all of that client's resources have been destroyed.</p>

<p>There is no requirement to remove the link of the <b>wl_listener</b> when the signal is emitted.</p>

<p><b>Since</b></p>
<p>1.22.0</p> <h3>void wl_client_add_destroy_listener (struct <b>wl_client</b> * client, struct <b>wl_listener</b> * listener)</h3>
<p>Add a listener to be called at the beginning of <b>wl_client</b> destruction</p>

<p>The listener provided will be called when <b>wl_client</b> destroy has begun, before any of that client's resources have been destroyed.</p>

<p>There is no requirement to remove the link of the <b>wl_listener</b> when the signal is emitted.</p> <h3>void wl_client_add_resource_created_listener (struct <b>wl_client</b> * client, struct <b>wl_listener</b> * listener)</h3>
<p>Add a listener for the client's resource creation signal</p>

<p><b>Parameters</b></p>
<p><i>client</i> The client object
<br/>
<i>listener</i> The listener to be added</p>
<p>When a new resource is created for this client the listener will be notified, carrying the new resource as the data argument.</p> <h3>void wl_client_flush (struct <b>wl_client</b> * client)</h3>
<p>Flush pending events to the client</p>

<p><b>Parameters</b></p>
<p><i>client</i> The client object</p>
<p>Events sent to clients are queued in a buffer and written to the socket later - typically when the compositor has handled all requests and goes back to block in the event loop. This function flushes all queued up events for a client immediately.</p> <h3>void wl_client_for_each_resource (struct <b>wl_client</b> * client, <b>wl_client_for_each_resource_iterator_func_t</b> iterator, void * user_data)</h3>
<p>Iterate over all the resources of a client</p>

<p><b>Parameters</b></p>
<p><i>client</i> The client object
<br/>
<i>iterator</i> The iterator function
<br/>
<i>user_data</i> The user data pointer</p>
<p>The function pointed by <i>iterator</i> will be called for each resource owned by the client. The <i>user_data</i> will be passed as the second argument of the iterator function. If the <i>iterator</i> function returns <i>WL_ITERATOR_CONTINUE</i> the iteration will continue, if it returns <i>WL_ITERATOR_STOP</i> it will stop.</p>

<p>Creating and destroying resources while iterating is safe, but new resources may or may not be picked up by the iterator.</p>

<p><b>See also</b></p>
<p><b>wl_iterator_result</b></p> <h3>struct <b>wl_client</b> * wl_client_from_link (struct <b>wl_list</b> * link)</h3>
<p>Get a <b>wl_client</b> by its link</p>

<p><b>Parameters</b></p>
<p><i>link</i> The link of a <b>wl_client</b></p>
<p><b>See also</b></p>
<p><b>wl_client_for_each()</b></p>
<p><b>wl_display_get_client_list()</b></p>

<p><b>wl_client_get_link()</b></p> <h3>void wl_client_get_credentials (const struct <b>wl_client</b> * client, pid_t * pid, uid_t * uid, gid_t * gid)</h3>
<p>Return Unix credentials for the client</p>

<p><b>Parameters</b></p>
<p><i>client</i> The display object
<br/>
<i>pid</i> Returns the process ID
<br/>
<i>uid</i> Returns the user ID
<br/>
<i>gid</i> Returns the group ID</p>
<p>This function returns the process ID, the user ID and the group ID for the given client. The credentials come from getsockopt() with SO_PEERCRED, on the client socket fd. All the pointers can be NULL, if the caller is not interested in a particular ID.</p>

<p>Note, process IDs are subject to race conditions and are not a reliable way to identify a client.</p>

<p>Be aware that for clients that a compositor forks and execs and then connects using socketpair(), this function will return the credentials for the compositor. The credentials for the socketpair are set at creation time in the compositor.</p> <h3>struct <b>wl_display</b> * wl_client_get_display (struct <b>wl_client</b> * client)</h3>
<p>Get the display object for the given client</p>

<p><b>Parameters</b></p>
<p><i>client</i> The client object</p>
<p><b>Returns</b></p>
<p>The display object the client is associated with.</p> <h3>int wl_client_get_fd (struct <b>wl_client</b> * client)</h3>
<p>Get the file descriptor for the client</p>

<p><b>Parameters</b></p>
<p><i>client</i> The display object</p>
<p><b>Returns</b></p>
<p>The file descriptor to use for the connection</p>
<p>This function returns the file descriptor for the given client.</p>

<p>Be sure to use the file descriptor from the client for inspection only. If the caller does anything to the file descriptor that changes its state, it will likely cause problems.</p>

<p>See also <b>wl_client_get_credentials()</b>. It is recommended that you evaluate whether <b>wl_client_get_credentials()</b> can be applied to your use case instead of this function.</p>

<p>If you would like to distinguish just between the client and the compositor itself from the client's request, it can be done by getting the client credentials and by checking the PID of the client and the compositor's PID. Regarding the case in which the socketpair() is being used, you need to be careful. Please note the documentation for <b>wl_client_get_credentials()</b>.</p>

<p>This function can be used for a compositor to validate a request from a client if there are additional information provided from the client's file descriptor. For instance, suppose you can get the security contexts from the client's file descriptor. The compositor can validate the client's request with the contexts and make a decision whether it permits or deny it.</p> <h3>struct <b>wl_list</b> * wl_client_get_link (struct <b>wl_client</b> * client)</h3>
<p>Get the link by which a client is inserted in the client list</p>

<p><b>Parameters</b></p>
<p><i>client</i> The client object</p>
<p><b>See also</b></p>
<p><b>wl_client_for_each()</b></p>
<p><b>wl_display_get_client_list()</b></p>

<p><b>wl_client_from_link()</b></p> <h3>struct <b>wl_resource</b> * wl_client_get_object (struct <b>wl_client</b> * client, uint32_t id)</h3>
<p>Look up an object in the client name space</p>

<p><b>Parameters</b></p>
<p><i>client</i> The client object
<br/>
<i>id</i> The object id</p>
<p><b>Returns</b></p>
<p>The object or NULL if there is not object for the given ID</p>
<p>This looks up an object in the client object name space by its object ID.</p> <h3>void wl_client_post_implementation_error (struct <b>wl_client</b> * client, char const * msg, ...)</h3>
<p>Report an internal server error</p>

<p><b>Parameters</b></p>
<p><i>client</i> The client object
<br/>
<i>msg</i> A printf-style format string
<br/>
<i>...</i> Format string arguments</p>
<p>Report an unspecified internal implementation error and disconnect the client.</p> <h3>void wl_client_set_max_buffer_size (struct <b>wl_client</b> * client, size_t max_buffer_size)</h3>
<p>Adjust the maximum size of the client connection buffers</p>

<p><b>Parameters</b></p>
<p><i>client</i> The client object
<br/>
<i>max_buffer_size</i> The maximum size of the connection buffers</p>
<p>The actual size of the connection buffers is a power of two, the requested <i>max_buffer_size</i> is therefore rounded up to the nearest power of two value.</p>

<p>Lowering the maximum size may not take effect immediately if the current content of the buffer does not fit within the new size limit.</p>

<p>The minimum buffer size is 4096. The default buffers size can be set using <b>wl_display_set_default_max_buffer_size()</b>.</p>

<p><b>See also</b></p>
<p><b>wl_display_set_default_max_buffer_size()</b></p>
<p><b>Since</b></p>
<p>1.22.90</p> <h2>Field Documentation</h2> <h3>struct wl_connection* wl_client::connection</h3> <h3>void* wl_client::data</h3> <h3><b>wl_user_data_destroy_func_t</b> wl_client::data_dtor</h3> <h3>struct wl_priv_signal wl_client::destroy_late_signal</h3> <h3>struct wl_priv_signal wl_client::destroy_signal</h3> <h3>struct <b>wl_display</b>* wl_client::display</h3> <h3>struct <b>wl_resource</b>* wl_client::display_resource</h3> <h3>bool wl_client::error</h3> <h3>gid_t wl_client::gid</h3> <h3>struct <b>wl_list</b> wl_client::link</h3> <h3>struct wl_map wl_client::objects</h3> <h3>pid_t wl_client::pid</h3> <h3>struct wl_priv_signal wl_client::resource_created_signal</h3> <h3>struct <b>wl_event_source</b>* wl_client::source</h3> <h3>uid_t wl_client::uid</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland from the source code.</p>
