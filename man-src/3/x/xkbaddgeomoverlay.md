---
title: "xkbaddgeomoverlay(3)"
name: "xkbaddgeomoverlay"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbaddgeomoverlay/"
description: "XkbAddGeomOverlay – Add one overlay to a section"
---

<p>XkbAddGeomOverlay – Add one overlay to a section</p> <h2>SYNOPSIS</h2>
<pre><code>XkbOverlayPtr XkbAddGeomOverlay (XkbSectionPtr
    section, Atom name, int
    sz_rows);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>section</i></dt> 
<dd>section to which an overlay will be added</dd> 
<dt><i>name</i></dt> 
<dd>name of the overlay</dd> 
<dt><i>sz_rows</i></dt> 
<dd>number of rows to reserve in the overlay</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Xkb provides functions to add a single new element to the top-level keyboard geometry. In each case the <i>num_ *</i> fields of the corresponding structure is incremented by 1. These functions do not change <i>sz_*</i> unless there is no more room in the array. Some of these functions fill in the values of the element's structure from the arguments. For other functions, you must explicitly write code to fill the structure's elements.</p>
<p>The top-level geometry description includes a list of <i>geometry properties.</i> A geometry property associates an arbitrary string with an equally arbitrary name. Programs that display images of keyboards can use geometry properties as hints, but they are not interpreted by Xkb. No other geometry structures refer to geometry properties.</p>
<p><i>XkbAddGeomOverlay</i> adds an overlay with the specified name to the specified <i>section.</i> The new overlay is created with space allocated for <i>sz_rows</i> rows. If an overlay with name <i>name</i> already exists in the section, a pointer to the existing overlay is returned. <i>XkbAddGeomOverlay</i> returns NULL if any of the parameters is empty or if it was not able to allocate space for the overlay. To allocate space for an arbitrary number of overlays to a section, use the <i>XkbAllocGeomOverlay</i> function.</p> <h2>STRUCTURES</h2>
<pre>    typedef struct _XkbOverlayRec {
        Atom                  name;            /* overlay name */
        XkbSectionPtr         section_under;   /* the section under this overlay */
        unsigned short        num_rows;        /* number of rows in the rows array */
        unsigned short        sz_rows;         /* size of the rows array */
        XkbOverlayRowPtr      rows;            /* array of rows in the overlay */
        XkbBoundsPtr          bounds;          /* bounding box for the overlay */
    } XkbOverlayRec,*XkbOverlayPtr;
</pre> <h2>SEE ALSO</h2>
<p><b>XkbAllocGeomOverlay</b>(3)</p>
