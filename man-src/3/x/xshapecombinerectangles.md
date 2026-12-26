---
title: "xshapecombinerectangles(3)"
name: "xshapecombinerectangles"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xshapecombinerectangles/"
description: "XShapeQueryExtension, XShapeQueryVersion, XShapeCombineRegion, XShapeCombineRectangles, XShapeCombineMask, XShapeCombineShape, XShapeOffsetShape, XShapeQueryExtents, XShapeSelectInput, XShapeInputSelected, XShapeGetRectangles – X nonrectangular shape functions"
---

<p>XShapeQueryExtension, XShapeQueryVersion, XShapeCombineRegion, XShapeCombineRectangles, XShapeCombineMask, XShapeCombineShape, XShapeOffsetShape, XShapeQueryExtents, XShapeSelectInput, XShapeInputSelected, XShapeGetRectangles - X nonrectangular shape functions</p> <h2>SYNTAX</h2>
<pre>#include &lt;X11/extensions/shape.h&gt;</pre>
<pre>Bool XShapeQueryExtension (
	Display *dpy,
	int *event_basep,
	int *error_basep);</pre>
<pre>Status XShapeQueryVersion (
	Display *dpy,
	int *major_versionp,
	int *minor_versionp);</pre>
<pre>void XShapeCombineRegion (
	Display *dpy,
	Window dest,
	int destKind,
	int xOff,
	int yOff,
	struct _XRegion *r,
	int op);</pre>
<pre>void XShapeCombineRectangles (
	Display *dpy,
	XID dest,
	int destKind,
	int xOff,
	int yOff,
	XRectangle *rects,
	int n_rects,
	int op,
	int ordering);</pre>
<pre>void XShapeCombineMask (
	Display *dpy,
	XID dest,
	int destKind,
	int xOff,
	int yOff,
	Pixmap src,
	int op);</pre>
<pre>void XShapeCombineShape (
	Display *dpy,
	XID dest,
	int destKind,
	int xOff,
	int yOff,
	Pixmap src,
	int srcKind,
	int op);</pre>
<pre>void XShapeOffsetShape (
	Display *dpy,
	XID dest,
	int destKind,
	int xOff,
	int yOff);</pre>
<pre>Status XShapeQueryExtents (
	Display *dpy,
	Window window,
	int *bShaped,
	int *xbs,
	int *ybs,
	unsigned int *wbs,
	unsigned int *hbs,
	int *cShaped,
	int *xcs,
	int *ycs,
	unsigned int *wcs,
	unsigned int *hcs);</pre>
<pre>void XShapeSelectInput (
	Display *dpy,
	Window window,
	unsigned longmask);</pre>
<pre>unsigned long XShapeInputSelected (
	Display *dpy,
	Window window);</pre>
<pre>XRectangle *XShapeGetRectangles (
	Display *dpy,
	Window window,
	int kind,
	int *count,
	int *ordering);</pre> <h2>STRUCTURES</h2>
<pre>typedef struct {
    int type;	/* of event */
    unsigned long serial;	/* # of last request processed by server */
    Bool send_event;	/* true if this came from a SendEvent request */
    Display *display;	/* Display the event was read from */
    Window window;	/* window of event */
    int kind;	/* ShapeBounding or ShapeClip */
    int x, y;	/* extents of new region */
    unsigned width, height;
    Time time;	/* server timestamp when region changed */
    Bool shaped;	/* true if the region exists */
} XShapeEvent;
</pre> <h2>DESCRIPTION</h2>
<p>The <i>X11 Nonrectangular Window Shape Extension</i> adds nonrectangular windows to the X Window System.</p> <h2>PREDEFINED VALUES</h2>
<p>Operations:</p> <pre><i>ShapeSet</i>
<i>ShapeUnion</i>
<i>ShapeIntersect</i>
<i>ShapeSubtract</i>
<i>ShapeInvert</i></pre> <p>Shape Kinds:</p> <pre><i>ShapeBounding</i>
<i>ShapeClip</i></pre> <p>Event defines:</p> <pre><i>ShapeNotifyMask</i>
<i>ShapeNotify</i></pre> <h2>BUGS</h2>
<p>This manual page needs a lot more work.</p> <h2>SEE ALSO</h2>
<p><i>X11 Nonrectangular Window Shape Extension</i></p>
