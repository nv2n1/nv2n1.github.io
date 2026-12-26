---
title: "xshmqueryextension(3)"
name: "xshmqueryextension"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xshmqueryextension/"
description: "XShmQueryExtension, XShmQueryVersion, XShmPixmapFormat, XShmAttach, XShmDetach XShmCreateImage, XShmPutImage, XShmGetImage, XShmCreatePixmap, XShmGetEventBase – X Shared Memory extension functions"
---

<p>XShmQueryExtension, XShmQueryVersion, XShmPixmapFormat, XShmAttach, XShmDetach XShmCreateImage, XShmPutImage, XShmGetImage, XShmCreatePixmap, XShmGetEventBase – X Shared Memory extension functions</p> <h2>SYNTAX</h2>
<pre>#include &lt;X11/Xlib.h&gt;
#include &lt;sys/ipc.h&gt;
#include &lt;sys/shm.h&gt;
#include &lt;X11/extensions/XShm.h&gt;</pre>
<pre>Bool	XShmQueryExtension(
	Display *display);</pre>
<pre>Bool XShmQueryVersion(
	Display *display;
	int *major, *minor;
	Bool *pixmaps);</pre>
<pre>int XShmPixmapFormat(
	Display *display);</pre>
<pre>Bool XShmAttach(
	Display *display;
	XShmSegmentInfo *shminfo);</pre>
<pre>Bool XShmDetach(
	Display *display;
	XShmSegmentInfo *shminfo);
</pre>
<pre>XImage *XShmCreateImage (
	Display *display;
	Visual *visual;
	unsigned int depth;
	int format;
	char *data;
	XShmSegmentInfo *shminfo;
	unsigned int width, height);</pre>
<pre>Bool XShmPutImage(
	Display *display;
	Drawable d;
	GC gc;
	XImage *image;
	int src_x, src_y, dest_x, dest_y;
	unsigned int width, height;
	bool send_event);</pre>
<pre>Bool XShmGetImage (
	Display *display;
	Drawable d;
	XImage *image;
	int x, y;
	unsigned long plane_mask);</pre>
<pre>Pixmap XShmCreatePixmap(
        Display *display;
        Drawable d;
        char *data;
	XShmSegmentInfo *shminfo;
	unsigned int width, height, depth);</pre>
<pre>Status XShmGetEventBase(
	Display *display);</pre>
 <h2>STRUCTURES</h2>
<pre><i>Events:</i>
typedef struct {
    int type;               /* of event */
    unsigned long serial;   /* # of last request processed by server*/
    Bool send_event;        /* true if this came from a SendEvent request*/
    Display *display;       /* Display the event was read from */
    Drawable drawable;      /* drawable of request */
    int major_code;         /* ShmReqCode */
    int minor_code;         /* X_ShmPutImage */
    ShmSeg shmseg;          /* the ShmSeg used in the request*/
    unsigned long offset;   /* the offset into ShmSeg used in the request*/
} XShmCompletionEvent;</pre>
<pre><i>a structure of type XShmSegmentInfo :</i>
typedef struct {
    ShmSeg shmseg;      /* resource id */
    int shmid;          /* kernel id */
    char *shmaddr;      /* address in client */
    Bool readOnly;      /* how the server should attach it */
} XShmSegmentInfo;
</pre> <h2>DESCRIPTION</h2>
<p><i>XShmQueryExtension</i> checks to see if the shared memory extensions are available for the specified display.</p>
<p><i>XShmQueryVersion</i> returns the version numbers of the extension implementation. Shared memory pixmaps are supported if the pixmaps argument returns true.</p>
<p><i>XShmAttach</i> tells the server to attach to your shared memory segment. If all goes well, you will get a non-zero status, back and your XImage is ready for use.</p>
<p><i>XShmDetach</i> tells the server to detach from your shared memory segment.</p>
<p><i>XShmPutImage</i> combines an image in memory with a shape of the specified drawable. If XYBitmap format is used, the depth must be one, or a ``BadMatch'' error results. The foreground pixel in the GC defines the source for the one bits in the image, and the background pixel defines the source for the zero bits. For XYPixmap and ZPixmap, the depth must match the depth of the drawable, or a ``BadMatch'' error results.</p>
<p><i>XShmGetImage</i> reads image data into a shared memory XImage where display is the display of interest, drawable is the source drawable, image is the destination XImage, x and y are offsets within the drawable, and plane_mask defines which planes are to be read.</p>
<p><i>XShmCreateImage</i> allocates the memory needed for an XImage structure for the specified display but does not allocate space for the image itself.</p>
<p><i>XShmPixmapFormat</i> gets the format for the server. If your application can deal with the server pixmap data format, a shared memory segment and shminfo structure are created.</p>
<p><i>XShmCreatePixmap</i> points to a pixmap which you can manipulate in all of the usual ways, with the added bonus of being able to edit its contents directly through the shared memory segment.</p>
<p><i>XShmGetEventBase</i> gets the completion event value.</p> <h2>SEE ALSO</h2>
<p><i>MIT-SHM - The MIT Shared Memory Extension </i></p>
