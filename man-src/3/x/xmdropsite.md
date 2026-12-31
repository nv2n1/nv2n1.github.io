---
title: "xmdropsite(3)"
name: "xmdropsite"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdropsite/"
description: "XmDropSite – The DropSite Registry \"XmDropSite\""
---

<p><b>XmDropSite</b> – The DropSite Registry &quot;XmDropSite&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DragDrop.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>A client registers a widget or gadget as a drop site using the <b>XmDropSiteRegister</b> function. In addition, this routine defines the behavior and capabilities of a drop site by specifying appropriate resources. For example, the <b>XmNimportTargets</b> and <b>XmNnumImportTargets</b> resources identify respectively the selection target types and number of types supported by a drop site. The visual animation effects associated with a drop site are also described with DropSite resources.</p>
<p>Drop site animation effects that occur in response to the pointer entering a valid drop site are called drag-under effects. A receiver can select from several animation styles supplied by the toolkit or can provide customized animation effects. Drag-under effects supplied by the toolkit include border highlighting, shadow in/out drawing, and pixmap representation.</p>
<p>When a preregister drag protocol style is used, the toolkit generates drag-under visual effects based on the value of the <b>XmNanimationStyle</b> resource. In dynamic mode, if the drop site <b>XmNdragProc</b> resource is NULL, the toolkit also provides animation effects based on the <b>XmNanimationStyle</b> resource. Otherwise, if the <b>XmNdragProc</b> routine is specified, the receiver can either assume responsibility for animation effects (through the <b>XmNdragProc</b> routine) or rely on the toolkit to provide animation. An application can either handle all or none of the animation effects for a particular drop site. That is, an application should never do a partial job of animation on a particular drop site.</p>
<p>Drop sites may overlap. The initial stacking order corresponds to the order in which the drop sites were registered. When a drop site overlaps another drop site, the drag-under effects of the drop site underneath are clipped by the obscuring drop site(s).</p>
<p>The <b>XmDropSiteUpdate</b> routine sets resources for a widget that is registered as a drop site. <b>XmDropSiteRetrieve</b> gets drop site resource values previously specified for a registered widget. These routines are used instead of <b>XtSetValues</b> and <b>XtGetValues</b>.</p> <h3>Classes</h3>
<p>XmDropSite does not inherit from any widget class.</p> <h3>New Resources</h3>
<p>The following table defines a set of widget resources used by the programmer to specify data. To reference a resource by name or by class in a <b>.Xdefaults</b> file, remove the <b>XmN</b> or <b>XmC</b> prefix and use the remaining letters. To specify one of the defined values for a resource in a <b>.Xdefaults</b> file, remove the <b>Xm</b> prefix and use the remaining letters (in either lowercase or uppercase, but include any underscores between words). The codes in the access column indicate if the given resource can be set at creation time (C), set by using <b>XmDropSiteUpdate</b> (S), retrieved by using <b>XmDropSiteRetrieve</b> (G), or is not applicable (N/A).</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmDropSite Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNanimationMask</td> <td style="border-right-style: solid;">XmCAnimationMask</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNanimationPixmap</td> <td style="border-right-style: solid;">XmCAnimationPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNanimationPixmapDepth</td> <td style="border-right-style: solid;">XmCAnimationPixmapDepth</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNanimationStyle</td> <td style="border-right-style: solid;">XmCAnimationStyle</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmDRAG_UNDER_HIGHLIGHT</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdragProc</td> <td style="border-right-style: solid;">XmCDragProc</td> <td style="border-right-style: solid;">XtCallbackProc</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdropProc</td> <td style="border-right-style: solid;">XmCDropProc</td> <td style="border-right-style: solid;">XtCallbackProc</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdropRectangles</td> <td style="border-right-style: solid;">XmCDropRectangles</td> <td style="border-right-style: solid;">XRectangle *</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdropSiteActivity</td> <td style="border-right-style: solid;">XmCDropSiteActivity</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmDROP_SITE_ACTIVE</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdropSiteOperations</td> <td style="border-right-style: solid;">XmCDropSiteOperations</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmDROP_MOVE | XmDROP_COPY</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdropSiteType</td> <td style="border-right-style: solid;">XmCDropSiteType</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmDROP_SITE_SIMPLE</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNimportTargets</td> <td style="border-right-style: solid;">XmCImportTargets</td> <td style="border-right-style: solid;">Atom *</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNnumDropRectangles</td> <td style="border-right-style: solid;">XmCNumDropRectangles</td> <td style="border-right-style: solid;">Cardinal</td> <td style="border-right-style: solid;">1</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNnumImportTargets</td> <td style="border-right-style: solid;">XmCNumImportTargets</td> <td style="border-right-style: solid;">Cardinal</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>
<dl> 
<dt><b>XmNanimationMask</b></dt> 
<dd>Specifies a mask to use with the pixmap specified by <b>XmNanimationPixmap</b> when the animation style is <b>XmDRAG_UNDER_PIXMAP</b>.</dd> 
<dt><b>XmNanimationPixmap</b></dt> 
<dd>Specifies a pixmap for drag-under animation when the animation style is <b>XmDRAG_UNDER_PIXMAP</b>. The pixmap is drawn with its origin at the upper left corner of the bounding box of the drop site. If the drop site window is larger than the animation pixmap, the portion of the window not covered by the pixmap will be tiled with the window's background color.</dd> 
<dt><b>XmNanimationPixmapDepth</b></dt> 
<dd>Specifies the depth of the pixmap specified by the <b>XmNanimationPixmap</b> resource. When the depth is 1, the colors are taken from the foreground and background of the drop site widget. For any other value, drop site animation occurs only if the <b>XmNanimationPixmapDepth</b> matches the depth of the drop site window. Colors are derived from the current colormap.</dd> 
<dt><b>XmNanimationStyle</b></dt> 
<dd>Specifies the drag-under animation style used when a drag enters a valid drop site. The possible values are</dd>
</dl> <dl> 
<dt><b>XmDRAG_UNDER_HIGHLIGHT</b></dt> 
<dd>The drop site uses highlighting effects.</dd> 
<dt><b>XmDRAG_UNDER_SHADOW_OUT</b></dt> 
<dd>The drop site uses an outset shadow.</dd> 
<dt><b>XmDRAG_UNDER_SHADOW_IN</b></dt> 
<dd>The drop site uses an inset shadow.</dd> 
<dt><b>XmDRAG_UNDER_PIXMAP</b></dt> 
<dd>The drop site uses the pixmap specified by <b>XmNanimationPixmap</b> to indicate that it can receive the drop.</dd> 
<dt><b>XmDRAG_UNDER_NONE</b></dt> 
<dd>The drop site does not use animation effects. A client using a dynamic protocol, may provide drag-under effects in its <b>XmNdragProc</b> routine.</dd>
</dl> <dl> 
<dt><b>XmNdragProc</b></dt> 
<dd>Specifies the procedure that is invoked when the drop site receives a crossing, motion, or operation changed message. This procedure is called only when a dynamic protocol is used. The type of structure whose address is passed to this procedure is <b>XmDragProcCallbackStruct</b>. The reason sent to the procedure is one of the following:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd><b>XmCR_DROP_SITE_ENTER_MESSAGE</b></dd> 
<dt> •</dt> 
<dd><b>XmCR_DROP_SITE_LEAVE_MESSAGE</b></dd> 
<dt> •</dt> 
<dd><b>XmCR_DRAG_MOTION</b></dd> 
<dt> •</dt> 
<dd><b>XmCR_OPERATION_CHANGED</b></dd>
</dl> <dl> 
 
<dd>The drag procedure may change the values of some members of the <b>XmDragProcCallbackStruct</b> passed to it. After the drag procedure returns, the toolkit uses the final values in initializing some members of the callback structure passed to the appropriate callbacks of the initiator (the DragContext's <b>XmNdropSiteEnterCallback</b>, <b>XmNdropSiteLeaveCallback</b>, <b>XmNdragMotionCallback</b>, or <b>XmNoperationChangedCallback</b> callbacks).</dd> 
<dt><b>XmNdropProc</b></dt> 
<dd>Specifies the procedure that is invoked when a drop (excluding a cancel or interrupt action) occurs on a drop site regardless of the status of the drop site. The type of the structure whose address is passed to this procedure is <b>XmDropProcCallbackStruct</b>. The reason sent to the procedure is <b>XmCR_DROP_MESSAGE</b>.</dd> 
 
<dd>The drop procedure may change the values of some members of the <b>XmDropProcCallbackStruct</b> passed to it. After the drop procedure returns, the toolkit uses the final values in initializing some members of the <b>XmDropStartCallbackStruct</b> passed to the initiator's drop start callbacks (the DragContext's <b>XmNdropStartCallback</b> callbacks).</dd> 
<dt><b>XmNdropRectangles</b></dt> 
<dd>Specifies a list of rectangles that describe the shape of a drop site. The locations of the rectangles are relative to the origin of the enclosing object. When <b>XmNdropRectangles</b> is NULL, the drop site is assumed to be the sensitive area of the enclosing widget. If <b>XmNdropSiteType</b> is <b>XmDROP_SITE_COMPOSITE</b>, this resource cannot be specified by the application.</dd> 
 
<dd>Retrieving this resource returns allocated memory that needs to be freed with the <b>XtFree</b> function.</dd> 
<dt><b>XmNdropSiteActivity</b></dt> 
<dd>Indicates whether a drop site is active or inactive. The values are <b>XmDROP_SITE_ACTIVE</b>, <b>XmDROP_SITE_INACTIVE</b>, and <b>XmDROP_SITE_IGNORE</b>. An active drop site can receive a drop, whereas an inactive drop site is dormant. An inactive drop site is treated as if it was not a registered drop site and any drag-under visuals associated with entering or leaving the drop site do not occur. However, it is still used for clipping drag-under effects. A value of <b>XmDROP_SITE_IGNORE</b> indicates that a drop site should be ignored for all purposes.</dd> 
<dt><b>XmNdropSiteOperations</b></dt> 
<dd>Specifies the set of valid operations associated with a drop site. This resource is a bit mask that is formed by combining one or more of the following values using a bitwise operation such as inclusive OR (|): <b>XmDROP_COPY</b>, <b>XmDROP_LINK</b>, and <b>XmDROP_MOVE</b>. The value <b>XmDROP_NOOP</b> for this resource indicates that no operations are valid.</dd> 
<dt><b>XmNdropSiteType</b></dt> 
<dd>Specifies the type of the drop site. The possible values are</dd>
</dl> <dl> 
<dt><b>XmDROP_SITE_SIMPLE</b></dt> 
<dd>The widget does not have any additional children that are registered as drop sites.</dd> 
<dt><b>XmDROP_SITE_COMPOSITE</b></dt> 
<dd>The widget will have children that are registered as drop sites.</dd>
</dl> <dl> 
<dt><b>XmNimportTargets</b></dt> 
<dd>Specifies the list of target atoms that this drop site accepts.</dd> 
<dt><b>XmNnumDropRectangles</b></dt> 
<dd>Specifies the number of rectangles in the <b>XmNdropRectangles</b> list. If the drop site type is <b>XmDROP_SITE_COMPOSITE</b>, this resource can not be specified by the application.</dd> 
<dt><b>XmNnumImportTargets</b></dt> 
<dd>Specifies the number of atoms in the target atom list.</dd>
</dl> <h3>Callback Information</h3>
<p>A pointer to the following structure is passed to the <b>XmNdragProc</b> routine when the drop site receives crossing, motion, or operation changed messages:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent *<i>event</i>;
        Time <i>timeStamp</i>;
        Widget <i>dragContext</i>;
        Position <i>x</i>;
        Position <i>y</i>;
        unsigned char <i>dropSiteStatus</i>;
        unsigned char <i>operation</i>;
        unsigned char <i>operations</i>;
        Boolean <i>animate</i>;
} XmDragProcCallbackStruct, *XmDragProcCallback;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked.</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback.</dd> 
<dt><b>timeStamp</b></dt> 
<dd>Specifies the timestamp of the logical event.</dd> 
<dt><i>dragContext</i></dt> 
<dd>Specifies the ID of the DragContext widget associated with the transaction.</dd> 
<dt><i>x</i></dt> 
<dd>Indicates the x-coordinate of the pointer relative to the drop site.</dd> 
<dt><i>y</i></dt> 
<dd>Indicates the y-coordinate of the pointer relative to the drop site.</dd> 
<dt><b>dropSiteStatus</b></dt> 
<dd>An IN/OUT member that indicates whether or not a drop site is valid.</dd> 
 
<dd>When <i>reason</i> is <b>XmCR_DROP_SITE_ENTER_MESSAGE</b> or <b>XmCR_OPERATION_CHANGED</b>, or <i>reason</i> is <b>XmCR_DRAG_MOTION</b> or <b>XmCR_DROP_SITE_LEAVE_MESSAGE</b> and the pointer is not in the same drop site as on the previous invocation of the drag procedure, the toolkit initializes <b>dropSiteStatus</b> to <b>XmDROP_SITE_VALID</b> if the DragContext's <b>XmNexportTargets</b> and the DropSite's <b>XmNimportTargets</b> are compatible and if the initial value of the <i>operation</i> member is not <b>XmDROP_NOOP</b>. Otherwise, the toolkit initializes <b>dropSiteStatus</b> to <b>XmDROP_SITE_INVALID</b>.</dd> 
 
<dd>When the <i>reason</i> is <b>XmCR_DRAG_MOTION</b> or <b>XmCR_DROP_SITE_LEAVE_MESSAGE</b> and the pointer is within the same drop site as on the previous invocation of the drag procedure, the toolkit initializes <b>dropSiteStatus</b> to the value of <b>dropSiteStatus</b> at the time the previous invocation of the drag procedure returns.</dd> 
 
<dd>The drag procedure may change the value of this member. After the drag procedure returns, the toolkit uses the final value in initializing the <b>dropSiteStatus</b> member of the callback struct passed to the appropriate callbacks of the initiator.</dd> 
<dt><i>operation</i></dt> 
<dd>An IN/OUT member that identifies an operation.</dd> 
 
<dd>The toolkit initializes <i>operation</i> by selecting an operation from the bitwise AND of the initial value of the <i>operations</i> member and the value of the DropSite's <b>XmNdropSiteOperations</b> resource. The toolkit searches this set first for <b>XmDROP_MOVE</b>, then for <b>XmDROP_COPY</b>, then for <b>XmDROP_LINK</b>, and initializes <i>operation</i> to the first operation it finds in the set. If the toolkit finds none of these operations in the set, it initializes <i>operation</i> to <b>XmDROP_NOOP</b>.</dd> 
 
<dd>The drag procedure may change the value of this member. After the drag procedure returns, the toolkit uses the final value in initializing the <i>operation</i> member of the callback struct passed to the appropriate callbacks of the initiator.</dd> 
<dt><i>operations</i></dt> 
<dd>An IN/OUT member that indicates the set of operations supported for the source data.</dd> 
 
<dd>If the user does not select an operation (by pressing a modifier key), the toolkit initializes <i>operations</i> to the value of the DragContext's <b>XmNdragOperations</b> resource. If the user does select an operation, the toolkit initializes <i>operations</i> to the bitwise AND of the corresponding operation and the value of the DragContext's <b>XmNdragOperations</b> resource. If the resulting set of operations is empty, the toolkit initializes <i>operations</i> to <b>XmDROP_NOOP</b>.</dd> 
 
<dd>The drag procedure may change the value of this member. After the drag procedure returns, the toolkit uses the final value in initializing the <i>operations</i> member of the callback struct passed to the appropriate callbacks of the initiator.</dd> 
<dt><i>animate</i></dt> 
<dd>An OUT member that indicates whether the toolkit or the receiver client provides drag-under effects for a valid drop site. If <i>animate</i> is set to True, the toolkit provides drop site animation per the <b>XmNanimationStyle</b> resource value; if it is set to False, the receiver generates drag-under animation effects.</dd>
</dl>
<p>A pointer to the following structure is passed to the <b>XmNdropProc</b> routine when the drop site receives a drop message:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent *<i>event</i>;
        Time <i>timeStamp</i>;
        Widget <i>dragContext</i>;
        Position <i>x</i>;
        Position <i>y</i>;
        unsigned char <i>dropSiteStatus</i>;
        unsigned char <i>operation</i>;
        unsigned char <i>operations</i>;
        unsigned char <i>dropAction</i>;
} XmDropProcCallbackStruct, *XmDropProcCallback;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked.</dd> 
<dt><i>event</i></dt> 
<dd>Specifies the <b>XEvent</b> that triggered the callback.</dd> 
<dt><b>timeStamp</b></dt> 
<dd>Specifies the timestamp of the logical event.</dd> 
<dt><i>dragContext</i></dt> 
<dd>Specifies the ID of the DragContext widget associated with the transaction.</dd> 
<dt><i>x</i></dt> 
<dd>Indicates the x-coordinate of the pointer relative to the drop site.</dd> 
<dt><i>y</i></dt> 
<dd>Indicates the y-coordinate of the pointer relative to the drop site.</dd> 
<dt><b>dropSiteStatus</b></dt> 
<dd>An IN/OUT member that indicates whether or not a drop site is valid.</dd> 
 
<dd>The toolkit initializes <b>dropSiteStatus</b> to <b>XmDROP_SITE_VALID</b> if the DragContext's <b>XmNexportTargets</b> and the DropSite's <b>XmNimportTargets</b> are compatible and if the initial value of the <i>operation</i> member is not <b>XmDROP_NOOP</b>. Otherwise, the toolkit initializes <b>dropSiteStatus</b> to <b>XmDROP_SITE_INVALID</b>.</dd> 
 
<dd>The drop procedure may change the value of this member. After the drop procedure returns, the toolkit uses the final value in initializing the <b>dropSiteStatus</b> member of the <b>XmDropStartCallbackStruct</b> passed to the initiator's drop start callbacks (the DragContext's <b>XmNdropStartCallback</b> callbacks).</dd> 
<dt><i>operation</i></dt> 
<dd>An IN/OUT member that identifies an operation.</dd> 
 
<dd>The toolkit initializes <i>operation</i> by selecting an operation from the bitwise AND of the initial value of the <i>operations</i> member and the value of the DropSite's <b>XmNdropSiteOperations</b> resource. The toolkit searches this set first for <b>XmDROP_MOVE</b>, then for <b>XmDROP_COPY</b>, then for <b>XmDROP_LINK</b>, and initializes <i>operation</i> to the first operation it finds in the set. If it finds none of these operations in the set, it initializes <i>operation</i> to <b>XmDROP_NOOP</b>.</dd> 
 
<dd>The drop procedure may change the value of this member. After the drop procedure returns, the toolkit uses the final value in initializing the <i>operation</i> member of the <b>XmDropStartCallbackStruct</b> passed to the initiator's drop start callbacks (the DragContext's <b>XmNdropStartCallback</b> callbacks).</dd> 
<dt><i>operations</i></dt> 
<dd>An IN/OUT member that indicates the set of operations supported for the source data.</dd> 
 
<dd>If the user does not select an operation (by pressing a modifier key), the toolkit initializes <i>operations</i> to the value of the DragContext's <b>XmNdragOperations</b> resource. If the user does select an operation, the toolkit initializes <i>operations</i> to the bitwise AND of the corresponding operation and the value of the DragContext's <b>XmNdragOperations</b> resource. If the resulting set of operations is empty, the toolkit initializes <i>operations</i> to <b>XmDROP_NOOP</b>.</dd> 
 
<dd>The drop procedure may change the value of this member. After the drop procedure returns, the toolkit uses the final value in initializing the <i>operations</i> member of the <b>XmDropStartCallbackStruct</b> passed to the initiator's drop start callbacks (the DragContext's <b>XmNdropStartCallback</b> callbacks).</dd> 
<dt><b>dropAction</b></dt> 
<dd>An IN/OUT member that identifies the action associated with the drop. The possible values are</dd>
</dl> <dl> 
<dt><b>XmDROP</b></dt> 
<dd>A drop was attempted. If the drop site is valid, drop transfer handling proceeds.</dd> 
<dt><b>XmDROP_HELP</b></dt> 
<dd>The user has requested help on the drop site.</dd>
<dd>The drop procedure may change the value of this member. After the drop procedure returns, the toolkit uses the final value in initializing the <b>dropAction</b> member of the <b>XmDropStartCallbackStruct</b> passed to the initiator's drop start callbacks (the DragContext's <b>XmNdropStartCallback</b> callbacks).</dd></dl> <h2>RELATED INFORMATION</h2>
<p><b><a href="/docs/linux/man/3-xmdragcontext/">XmDragContext</a></b>(3), <b><a href="/docs/linux/man/3-xmdragicon/">XmDragIcon</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsiteconfigurestackingorder/">XmDropSiteConfigureStackingOrder</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsiteendupdate/">XmDropSiteEndUpdate</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsitequerystackingorder/">XmDropSiteQueryStackingOrder</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsiteregister/">XmDropSiteRegister</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsitestartupdate/">XmDropSiteStartUpdate</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsiteupdate/">XmDropSiteUpdate</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsiteunregister/">XmDropSiteUnregister</a></b>(3), <b><a href="/docs/linux/man/3-xmdroptransfer/">XmDropTransfer</a></b>(3), and <b><a href="/docs/linux/man/3-xmtargetsarecompatible/">XmTargetsAreCompatible</a></b>(3).</p>
