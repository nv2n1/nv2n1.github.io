---
title: "xresqueryclientpixmapbytes(3)"
name: "xresqueryclientpixmapbytes"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xresqueryclientpixmapbytes/"
description: "XRes – X-Resource extension client library"
---

<p>XRes – X-Resource extension client library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/XRes.h&gt;
typedef struct {
	XID	resource_base;
	XID	resource_mask;
} XResClient;
typedef struct {
	Atom	resource_type;
	unsigned int	count;
} XResType;
Bool XResQueryExtension(Display *dpy, int *event_base_return, int *error_base_return);
Status XResQueryVersion(Display *dpy, int *major_version_return, int *minor_version_return);
Status XResQueryClients(Display *dpy, int *num_clients, XResClient **clients);
Status XResQueryClientResources(Display *dpy, XID xid, int *num_types, XResType **types);
Status XResQueryClientPixmapBytes(Display *dpy, XID xid, unsigned long *bytes);</code></pre><h2>DESCRIPTION</h2>
<p><b>X-Resource</b> is an extension that allows a client to query the X server about its usage of various resources. It should not be confused with the X resource database access functions.</p>
<p><b>XResQueryExtension</b> returns <b>True</b> if the <i>XRes</i> extension is available on the given display. A client must call <b>XResQueryExtension</b> before calling any other XRes function in order to negotiate a compatible protocol version; otherwise the client will get undefined behavior (XRes may or may not work).</p>
<p><b>XResQueryVersion</b> returns <b>True</b> if the request succeeded; the values of the major and minor protocol versions supported by the server are returned in <i>major_version_return</i> and <i>minor_version_return .</i></p>
<p><b>XResQueryClients</b> fills a list of clients of the given display. For each client it returns in the <i>XResClient</i> structure a mask and a base value of the resources used by these clients. Returns <b>True</b> on success or <b>False</b> on failure.</p>
<p><b>XResQueryClientResources</b> fills a list of XResType structures, indicating for each resource type allocated by the client its name (as an Atom) and the number of resources of this type allocated. Returns <b>True</b> on success or <b>False</b> on failure.</p>
<p><b>XResQueryClientPixmapBytes</b> gives, for resources of type <i>PIXMAP</i> the total number of bytes allocated in the X server by the given client. Returns <b>True</b> on success or <b>False</b> on failure.</p> <h2>ERRORS</h2>
<p><b>XResQueryClientResources</b> and <b>XResQueryClientPixmapBytes</b> will return <i>BadValue</i> if passed an illegal client identifier.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-x/">X</a>(7)</p> <h2>AUTHOR</h2>
<p>Mark Vojkovich, originally for The XFree86 Project Inc.</p> <h2>STABILITY</h2>
<p>This API is considered as experimental. The XRes library major revision may be incremented whenever incompatible changes are done to the API without notice. Use with care.</p>
