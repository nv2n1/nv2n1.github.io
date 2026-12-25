---
title: "tk_unmaintaingeometry(3)"
name: "tk_unmaintaingeometry"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_unmaintaingeometry/"
description: "Tk_MaintainGeometry, Tk_UnmaintainGeometry – maintain geometry of one window relative to another"
---

<p>Tk_MaintainGeometry, Tk_UnmaintainGeometry – maintain geometry of one window relative to another</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_MaintainGeometry(window, container, x, y, width, height)
Tk_UnmaintainGeometry(window, container)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Window <i>window</i> (in)</dt> 
<dd>Window whose geometry is to be controlled.</dd> 
<dt>Tk_Window <i>container</i> (in)</dt> 
<dd>Window relative to which <i>window</i>'s geometry will be controlled.</dd> 
<dt>int <i>x</i> (in)</dt> 
<dd>Desired x-coordinate of <i>window</i> in <i>container</i>, measured in pixels from the inside of <i>container</i>'s left border to the outside of <i>window</i>'s left border.</dd> 
<dt>int <i>y</i> (in)</dt> 
<dd>Desired y-coordinate of <i>window</i> in <i>container</i>, measured in pixels from the inside of <i>container</i>'s top border to the outside of <i>window</i>'s top border.</dd> 
<dt>int <i>width</i> (in)</dt> 
<dd>Desired width for <i>window</i>, in pixels.</dd> 
<dt>int <i>height</i> (in)</dt> 
<dd>Desired height for <i>window</i>, in pixels.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_MaintainGeometry</b> and <b>Tk_UnmaintainGeometry</b> make it easier for geometry managers to deal with windows whose containers are not their parents. Three problems arise if the container for a window is not its parent:</p>
<dl> 
<dt>[1]</dt> 
<dd>The x- and y-position of the window must be translated from the coordinate system of the container to that of the parent before positioning the window.</dd> 
<dt>[2]</dt> 
<dd>If the container window, or any of its ancestors up to the window's parent, is moved, then the window must be repositioned within its parent in order to maintain the correct position relative to the container.</dd> 
<dt>[3]</dt> 
<dd>If the container or one of its ancestors is mapped or unmapped, then the window must be mapped or unmapped to correspond.</dd>
</dl>
<p>None of these problems is an issue if the parent and container are the same. For example, if the container or one of its ancestors is unmapped, the window is automatically removed by the screen by X.</p>
<p><b>Tk_MaintainGeometry</b> deals with these problems for windows whose containers are not their parents, as well as handling the simpler case of windows whose container are their parents. <b>Tk_MaintainGeometry</b> is typically called by a window manager once it has decided where a window should be positioned relative to its container. <b>Tk_MaintainGeometry</b> translates the coordinates to the coordinate system of <i>window</i>'s parent and then moves and resizes the window appropriately. Furthermore, it remembers the desired position and creates event handlers to monitor the container and all of its ancestors up to (but not including) the window's parent. If any of these windows is moved, mapped, or unmapped, the window will be adjusted so that it is mapped only when the container is mapped and its geometry relative to the container remains as specified by <i>x</i>, <i>y</i>, <i>width</i>, and <i>height</i>.</p>
<p>When a window manager relinquishes control over a window, or if it decides that it does not want the window to appear on the screen under any conditions, it calls <b>Tk_UnmaintainGeometry</b>. <b>Tk_UnmaintainGeometry</b> unmaps the window and cancels any previous calls to <b>Tk_MaintainGeometry</b> for the <i>container</i>-<i>window</i> pair, so that the window's geometry and mapped state are no longer maintained automatically. <b>Tk_UnmaintainGeometry</b> need not be called by a geometry manager if the window, the container, or any of the container's ancestors is destroyed: Tk will call it automatically.</p>
<p>If <b>Tk_MaintainGeometry</b> is called repeatedly for the same <i>container</i>-<i>window</i> pair, the information from the most recent call supersedes any older information. If <b>Tk_UnmaintainGeometry</b> is called for a <i>container</i>-<i>window</i> pair that is is not currently managed, the call has no effect.</p> <h2>KEYWORDS</h2>
<p>geometry manager, map, container, parent, position, window, unmap</p>
