---
title: "gensio_mdns_remove_service(3)"
name: "gensio_mdns_remove_service"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gensio_mdns_remove_service/"
description: "gensio_alloc_mdns, gensio_free_mdns, gensio_mdns_add_service, gensio_mdns_remove_service, gensio_mdns_add_watch, gensio_mdns_remove_watch – Functions for doing mDNS operations"
---

<p>gensio_alloc_mdns, gensio_free_mdns, gensio_mdns_add_service, gensio_mdns_remove_service, gensio_mdns_add_watch, gensio_mdns_remove_watch – Functions for doing mDNS operations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gensio/gensio_mdns.h&gt;</code></pre><dl> 
<dt><b>typedef void (*gensio_mdns_done)(struct gensio_mdns *m,</b></dt> 
<dd><b>void *userdata);</b></dd> 
<dt><b>int gensio_alloc_mdns(struct gensio_os_funcs *o,</b></dt> 
<dd><b>struct gensio_mdns **m);</b></dd> 
<dt><b>int gensio_free_mdns(struct gensio_mdns *m, gensio_mdns_done done,</b></dt> 
<dd><b>void *userdata);</b></dd> 
<dt><b>int gensio_mdns_add_service(struct gensio_mdns *m, int interface,</b></dt> 
<dd><b>int ipdomain, const char *name, const char *type,</b> <br/> <b>const char *domain, const char *host,</b> <br/> <b>int port, const char *txt[],</b> <br/> <b>struct gensio_mdns_service **s);</b></dd> 
<dt><b>typedef void (*gensio_mdns_service_cb)(struct gensio_mdns_service *service,</b></dt> 
<dd><b>enum gensio_mdns_service_event ev,</b> <br/> <b>const char *info,</b> <br/> <b>void *cb_data);</b></dd> 
<dt><b>int gensio_mdns_add_service2(struct gensio_mdns *m, int interface,</b></dt> 
<dd><b>int ipdomain, const char *name, const char *type,</b> <br/> <b>const char *domain, const char *host,</b> <br/> <b>int port, const char *txt[],</b> <br/> <b>gensio_mdns_service_cb cb, void *cb_data,</b> <br/> <b>struct gensio_mdns_service **s);</b></dd> 
<dt><b>int gensio_mdns_remove_service(struct gensio_mdns_service *s);</b></dt> 
 
<dt><b>typedef void gensio_mdns_watch_cb(struct gensio_mdns_watch *w,</b></dt> 
<dd><b>enum gensio_mdns_data_state state,</b> <br/> <b>int interface, int ipdomain,</b> <br/> <b>const char *name, const char *type,</b> <br/> <b>const char *domain, const char *host,</b> <br/> <b>const struct gensio_addr *addr, const char *txt[],</b> <br/> <b>void *userdata);</b></dd> 
<dt><b>int gensio_mdns_add_watch(struct gensio_mdns *m, int interface,</b></dt> 
<dd><b>int ipdomain, const char *name, const char *type,</b> <br/> <b>const char *domain, const char *host,</b> <br/> <b>gensio_mdns_watch_cb callback, void *userdata,</b> <br/> <b>struct gensio_mdns_watch **w);</b></dd> 
<dt><b>int gensio_mdns_remove_watch(struct gensio_mdns_watch *w);</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>These functions and type deal with mDNS (Multicast DNS) discovery of services on a local network. They can be used to advertise services or find services. These provide a powerful and easy to use interface to mDNS capabilities.</p>
<p>To do these things, you must first use <b>gensio_alloc_mdns</b> to allocate an mdns structure with the standard gensio OS functions structure. You must, of course, do the standard OS functions wait loops and such. When you are finished, you should free the mdns structure with <b>gensio_free_mdns.</b> Note that code may still be in mdns callbacks when the free returns, you have to make sure to wait until the done callback is called to know the code is out of all callbacks. The done callback is optional if you don't care. Also note that the mdns will not be freed (and done not called) until all the services and watches are freed for it.</p>
<p>For the remaining functions, the <i>interface</i> parameter is the system interface number of the network device, and may be -1 to specify all interfaces. The <i>ipdomain</i> parameter is one of:</p>
<dl> 
<dt><i>GENSIO_NETTYPE_UNSPEC</i></dt> 
<dd>Do both IPV4 and IPV4</dd> 
<dt><i>GENSIO_NETTYPE_IPV4</i></dt> 
<dd>IPV4 only</dd> 
<dt><i>GENSIO_NETTYPE_IPV6</i></dt> 
<dd>IPV6 only</dd>
</dl>
<p>The <i>name, type, domain, and host</i> parameters are the standard mDNS fields, see documentation on mDNS for details. The <i>txt</i> parameter is for mDNS text fields, and is a standard argv-like array.</p>
<p>Once you have an mdns structure, you can advertise a service on the net with it using <b>gensio_mdns_add_service2.</b> That service will continue to be advertised until you call <b>gensio_mdns_remove_service</b> on it or your program terminates. The <i>domain</i> and <i>host</i> parameters should generally be NULL to take the system defaults. The <i>txt</i> parameter may be NULL if you don't have any.</p>
<p><b>gensio_mdns_add_service2</b> takes a callback, it will be called when the service has been registered, and possible with a new name if there was a name conflict. You may pass in a NULL for the callback if you don't care. The callback <b>parameter can take the following values:</b></p>
<dl> 
<dt><i>GENSIO_MDNS_SERVICE_READY</i></dt> 
<dd>The service is now registered, and the name is the same as the name you passed in.</dd> 
<dt><i>GENSIO_MDNS_SERVICE_READY_NEW_NAME</i></dt> 
<dd>The service is now registered, but the name was changed, it will be in the info parameter.</dd> 
<dt><i>GENSIO_MDNS_SERVICE_REMOVED</i></dt> 
<dd>You requested the service be removed, the remove is now complete and the callback will not be called again.</dd> 
<dt><i>GENSIO_MDNS_SERVICE_ERROR</i></dt> 
<dd>An error occurred as part of service registration.</dd>
</dl>
<p>There is a <b>gensio_mdns_add_service</b> function for backwards compatibility, it is equivalent to calling <b>gensio_mdns_add_service2</b> with a NULL callback. Don't use it in new code.</p>
<p>To find services on the network, you add a watch with <b>gensio_mdns_add_watch.</b> Any service that matches your query will be reported with the callback functions and all fields will be provided in the callback. Once you are done with a watch, you may call <b>gensio_mdns_remove_watch</b> Note that code may still be in mdns callbacks when the remove returns, you have to make sure to wait until the done callback is called to know the code is out of all callbacks. The done callback is optional if you don't care.</p>
<p>Some MDNS libraries do not support an NULL <b>type</b> for the watch, and some do. For portable code, always specify the watch. If the library does not support a null <b>type</b> the function will return <b>GE_INCONSISTENT.</b></p>
<p>The watch callback state has three possible values:</p>
<dl> 
<dt><i>GENSIO_MDNS_WATCH_NEW_DATA</i></dt> 
<dd>This is a new entry being reported.</dd> 
<dt><i>GENSIO_MDNS_WATCH_DATA_GONE</i></dt> 
<dd>An entry that was previously reported as gone away.</dd> 
<dt><i>GENSIO_MDNS_WATCH_ALL_FOR_NOW</i></dt> 
<dd>This is called one time after the watch is created, it reports that all currently known entries have been reported. New ones may be reported in the future, but those will have been dynamically added later.</dd>
</dl>
<p>In the watch callback, you must make copies of all the strings and addresses passed to you to keep them. Their continued existence is not guaranteed.</p>
<p>In watches, all of the string fields may be NULL, meaning you want to take anything in that field. So if all the strings are NULL and the interface is -1 and the ipdomain is <i>GENSIO_NETTYPE_UNSPEC</i> you will get all of the fields.</p> <h2>STRING VALUES FOR WATCHES</h2>
<p>The string values to the watch add function may use regular expressions. If the string starts with '%', then the data after it is treated as a regular expression and fields are matched against that. See the <a href="/docs/linux/man/7-regex/">regex</a>(7) man page for details.</p>
<p>Globs are supported on some platforms, but their use is discouraged because they aren't available on some platforms. If the string starts with '@', the the data after it is treated as a standard glob. See the <a href="/docs/linux/man/7-glob/">glob</a>(7) man page for details. An error will be returned if the platform doesn't have glob matching.</p>
<p>If the string starts with '=', an exact comparison is done with the data after it.</p>
<p>If the string starts with a-z0-9_ or a space, then an exact string comparison is done, including the first character.</p>
<p>The behavior of matching for any other starting character is undefined. In general, you should always use '@', '%', or '=' as the starting character of all your query strings to be sure.</p> <h2>RETURN VALUES</h2>
<p>Zero is returned on success, or a gensio error on failure.</p> <h2>SEE ALSO</h2>
<p>gensio_err(3), gensio_os_funcs(3), <a href="/docs/linux/man/7-regex/">regex</a>(7), <a href="/docs/linux/man/7-glob/">glob</a>(7)</p>
