---
title: "xkbaddgeomdoodad(3)"
name: "xkbaddgeomdoodad"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbaddgeomdoodad/"
description: "XkbAddGeomDoodad – Add one doodad to a section of a keyboard geometry or to the top-level geometry"
---

<p>XkbAddGeomDoodad – Add one doodad to a section of a keyboard geometry or to the top-level geometry</p> <h2>SYNOPSIS</h2>
<pre><code>XkbDoodadPtr XkbAddGeomDoodad (XkbGeometryPtr
    geom, XkbSectionPtr section, Atom
    name);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>geom</i></dt> 
<dd>geometry to which the doodad is added</dd> 
<dt><i>section</i></dt> 
<dd>section, if any, to which the doodad is added</dd> 
<dt><i>name</i></dt> 
<dd>name of the new doodad</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Xkb provides functions to add a single new element to the top-level keyboard geometry. In each case the <i>num_ *</i> fields of the corresponding structure is incremented by 1. These functions do not change <i>sz_*</i> unless there is no more room in the array. Some of these functions fill in the values of the element's structure from the arguments. For other functions, you must explicitly write code to fill the structure's elements.</p>
<p>The top-level geometry description includes a list of <i>geometry properties.</i> A geometry property associates an arbitrary string with an equally arbitrary name. Programs that display images of keyboards can use geometry properties as hints, but they are not interpreted by Xkb. No other geometry structures refer to geometry properties.</p>
<p>A <i>doodad</i> describes some visible aspect of the keyboard that is not a key and is not a section. <i>XkbAddGeomDoodad</i> adds a doodad with name specified by <i>name</i> to the geometry <i>geom</i> if <i>section</i> is NULL or to the section of the geometry specified by <i>section</i> if <i>section</i> is not NULL. <i>XkbAddGeomDoodad</i> returns NULL if any of the parameters is empty or if it was not able to allocate space for the doodad. If there is already a doodad with the name <i>name</i> in the doodad array for the geometry (if <i>section</i> is NULL) or the section (if <i>section</i> is non-NULL), a pointer to that doodad is returned. To allocate space for an arbitrary number of doodads to a section, use the <i>XkbAllocGeomSectionDoodads</i> function. To allocate space for an arbitrary number of doodads to a keyboard geometry, use the <i>XkbAllocGeomDoodads</i> function.</p> <h2>STRUCTURES</h2>
<pre>    typedef union _XkbDoodad {
        XkbAnyDoodadRec            any;
        XkbShapeDoodadRec          shape;
        XkbTextDoodadRec           text;
        XkbIndicatorDoodadRec      indicator;
        XkbLogoDoodadRec           logo;
    } XkbDoodadRec, *XkbDoodadPtr;
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xkballocgeomdoodads/">XkbAllocGeomDoodads</a></b>(3), <b><a href="/docs/linux/man/3-xkballocgeomsectiondoodads/">XkbAllocGeomSectionDoodads</a></b>(3)</p>
