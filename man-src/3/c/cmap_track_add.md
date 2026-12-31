---

title: "cmap_track_add(3)"
name: "cmap_track_add"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmap_track_add/"
description: "cmap_track_add – Set tracking function for values in CMAP"
---

<p>cmap_track_add – Set tracking function for values in CMAP</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/cmap.h&gt;
cs_error_t cmap_track_add (cmap_handle_t handle, const char *key_name, int32_t track_type, cmap_notify_fn_t notify_fn, void *user_data, cmap_track_handle_t *cmap_track_handle);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cmap_track_add</b> function is used to set function which tracks changes in CMAP. One CMAP connection can track multiple keys and also it's possible to track one key multiple times. The <i>handle</i> argument is connection to CMAP database obtained by calling <b><a href="/docs/linux/man/3-cmap_initialize/">cmap_initialize</a>(3)</b> function. <i>key_name</i> argument is ether exact key name or prefix of key name to track changes on. <i>track_type</i> is bitfield which may consist of following values:</p>
<p><b>CMAP_TRACK_ADD</b> - track addition of new key (or key added in callback)</p>
<p><b>CMAP_TRACK_DELETE</b> - track deletion of key (or key deleted in callback)</p>
<p><b>CMAP_TRACK_MODIFY</b> - track modification of key (or key modified in callback)</p>
<p><b>CMAP_TRACK_PREFIX</b> - whole prefix is tracked, instead of key only, so &quot;totem.&quot; tracking means that &quot;totem.nodeid&quot;, &quot;totem.version&quot;, ... applies (this value is never returned in callback)</p>
<p><i>notify_fn</i> is pointer to function which is called when value is changed. It's definition and meaning of parameters is discussed below. <i>user_data</i> argument is passed directly to <i>notify_fn</i> without any changes. <i>cmap_track_handle</i> is used for removing of tracking when no longer needed by calling <b><a href="/docs/linux/man/3-cmap_track_delete/">cmap_track_delete</a>(3)</b> function.</p>
<p>Callback function is defined as:</p> <pre>typedef void (*cmap_notify_fn_t) (
    cmap_handle_t cmap_handle,
    cmap_track_handle_t cmap_track_handle,
    int32_t event,
    const char *key_name,
    struct cmap_notify_value new_value,
    struct cmap_notify_value old_value,
    void *user_data);
</pre> <p>where <i>cmap_handle</i> is handle used in registration of track function. <i>cmap_track_handle</i> is handle returned by <b>cmap_track_add</b> function. <i>event</i> is one of <b>CMAP_TRACK_ADD</b>, <b>CMAP_TRACK_DELETE</b> or <b>CMAP_TRACK_MODIFY</b>. <i>key_name</i> is name of changed key. <i>new_value</i> is new value of key, or unset if <i>event</i> is <b>CMAP_TRACK_DELETE</b>. <i>old_value</i> is previous value of key or unset if <i>event</i> is <b>CMAP_TRACK_ADD</b> or for some special keys set directly by Corosync due to speed optimizations. Both <i>new_value</i> and <i>old_value</i> are structures defined as:</p> <pre>struct cmap_notify_value {
    cmap_value_types_t type;
    size_t len;
    const void *data;
};
</pre> <p>If value is unset, all fields are set to 0. Otherwise <i>type</i> is one of cmap types (as described in <b><a href="/docs/linux/man/3-cmap_get/">cmap_get</a>(3)</b> function), <i>len</i> is length of value in cmap and <i>data</i> is pointer to value of item. Data storage is dynamically allocated by caller and notify function must not try to free it.</p>
 <h2>RETURN VALUE</h2>
<p>This call returns the CS_OK value if successful. It can return CS_ERR_INVALID_PARAM if notify_fn is NULL or track_type is invalid value.</p>
 <h2>NOTES</h2>
<p>Modification tracking of individual keys is supported in the stats map, but not prefixes. Add/Delete operations are supported on prefixes though so you can track for new ipc connections or knet interfaces. In the icmap map, prefix tracking is fully supported.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cmap_track_delete/">cmap_track_delete</a></b>(3), <b><a href="/docs/linux/man/3-cmap_initialize/">cmap_initialize</a></b>(3), <b><a href="/docs/linux/man/3-cmap_get/">cmap_get</a></b>(3), <b><a href="/docs/linux/man/3-cmap_dispatch/">cmap_dispatch</a></b>(3), <b>cmap_overview</b>(3)</p>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
