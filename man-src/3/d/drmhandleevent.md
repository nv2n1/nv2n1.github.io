---
title: "drmhandleevent(3)"
name: "drmhandleevent"
section: "3"
letter: "d"
url: "/docs/linux/man/3-drmhandleevent/"
description: "drmHandleEvent – read and process pending DRM events"
---

<p>drmHandleEvent - read and process pending DRM events</p> <h2>Synopsis</h2>
<pre><code>#include &lt;xf86drm.h&gt;
int drmHandleEvent(int fd, drmEventContextPtr evctx);</code></pre><h2>Description</h2>
<p><b>drmHandleEvent</b> processes outstanding DRM events on the DRM file-descriptor passed as <b>fd</b>. This function should be called after the DRM file-descriptor has polled readable; it will read the events and use the passed-in <b>evctx</b> structure to call function pointers with the parameters noted below:</p> 
<pre>typedef struct _drmEventContext {
    int version;
    void (*vblank_handler) (int fd,
                            unsigned int sequence,
                            unsigned int tv_sec,
                            unsigned int tv_usec,
                            void *user_data)
    void (*page_flip_handler) (int fd,
                               unsigned int sequence,
                               unsigned int tv_sec,
                               unsigned int tv_usec,
                               void *user_data)
} drmEventContext, *drmEventContextPtr;
</pre>
<h2>Return Value</h2>
<p><b>drmHandleEvent</b> returns 0 on success, or if there is no data to read from the file-descriptor. Returns -1 if the read on the file-descriptor fails or returns less than a full event record.</p> <h2>Reporting Bugs</h2>
<p>Bugs in this function should be reported to &lt;https://gitlab.freedesktop.org/mesa/libdrm/-/issues&gt;</p> <h2>See Also</h2>
<p><b><a href="/docs/linux/man/7-drm/">drm</a></b>(7), <b><a href="/docs/linux/man/7-drm-kms/">drm-kms</a></b>(7), <b>drmModePageFlip</b>(3), <b>drmWaitVBlank</b>(3)</p>
