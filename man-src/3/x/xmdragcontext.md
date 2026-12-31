---
title: "xmdragcontext(3)"
name: "xmdragcontext"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdragcontext/"
description: "XmDragContext – The DragContext widget class \"XmDragContext\" \"widget class\" \"DragContext\""
---

<p><b>XmDragContext</b> – The DragContext widget class &quot;XmDragContext&quot; &quot;widget class&quot; &quot;DragContext&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DragDrop.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>DragContexts are special widgets used in drag and drop transactions. A DragContext is implemented as a widget, but a client does not explicitly create a DragContext widget. Instead, a client initiates a drag and drop transaction by calling <b>XmDragStart</b>, and this routine initializes and returns a DragContext widget. There is a unique DragContext for each drag operation. The toolkit frees a DragContext when a transaction is complete; therefore, an application programmer should not explicitly destroy a DragContext.</p>
<p>Initiator and receiver clients both use DragContexts to track the state of a transaction. When the initiator and receiver of a transaction are in the same client, they share the same DragContext instance. If they are in different clients, there are two separate DragContexts. In this case, the initiator calls <b>XmDragStart</b> and the toolkit provides a DragContext for the receiver client. The only resources pertinent to the receiver are <b>XmNexportTargets</b> and <b>XmNnumExportTargets</b>. These can both be passed as arguments to the <b>XmDropSiteRetrieve</b> function to obtain information about the current drop site.</p>
<p>In general, in order to receive data, a drop site must share at least one target type and operation in common with a drag source. The DragContext resource, <b>XmNexportTargets</b>, identifies the selection targets for the drag source. These export targets are compared with the <b>XmNimportTargets</b> resource list specified by a drop site. The DragContext resource, <b>XmNdragOperations</b>, identifies the valid operations that can be applied to the source data by the initiator. The drop site counterpart resource is <b>XmNdropSiteOperations</b>, which indicates a drop site's supported operations.</p>
<p>A client uses DragIcon widgets to define the drag-over animation effects associated with a given drag and drop transaction. An initiator specifies a set of drag icons, selects a blending model, and sets foreground and background cursor colors with DragContext resources.</p>
<p>The type of drag-over visual used to represent a drag operation depends on the drag protocol style. In preregister mode, the server is grabbed, and either a cursor or a pixmap may be used as a drag-over visual. In dynamic mode, drag-over visuals must be implemented with the X cursor. If the resulting drag protocol style is Drop Only or None and the <b>XmNdragInitiatorProtocolStyle</b> is <b>XmDRAG_DYNAMIC</b> or <b>XmDRAG_PREFER_DYNAMIC</b>, then a dynamic visual style (cursor) is used. Otherwise, a preregister visual style is used.</p> <h3>Classes</h3>
<p>DragContext inherits behavior and resources from <b>Core</b>.</p>
<p>The class pointer is <b>xmDragContextClass</b>.</p>
<p>The class name is <b>XmDragContext</b>.</p> <h3>New Resources</h3>
<p>The following table defines a set of widget resources used by the programmer to specify data. The programmer can also set the resource values for the inherited classes to set attributes for this widget. To reference a resource by name or by class in a <b>.Xdefaults</b> file, remove the <b>XmN</b> or <b>XmC</b> prefix and use the remaining letters. To specify one of the defined values for a resource in a <b>.Xdefaults</b> file, remove the <b>Xm</b> prefix and use the remaining letters (in either lowercase or uppercase, but include any underscores between words). The codes in the access column indicate if the given resource can be set at creation time (C), set by using XtSetValues (S), retrieved by using XtGetValues (G), or is not applicable (N/A).</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmDragContext Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNblendModel</td> <td style="border-right-style: solid;">XmCBlendModel</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmBLEND_ALL</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNclientData</td> <td style="border-right-style: solid;">XmCClientData</td> <td style="border-right-style: solid;">XtPointer</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNconvertProc</td> <td style="border-right-style: solid;">XmCConvertProc</td> <td style="border-right-style: solid;">XtConvertSelectionIncrProc</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNcursorBackground</td> <td style="border-right-style: solid;">XmCCursorBackground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNcursorForeground</td> <td style="border-right-style: solid;">XmCCursorForeground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdragDropFinishCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdragMotionCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdragOperations</td> <td style="border-right-style: solid;">XmCDragOperations</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmDROP_COPY | XmDROP_MOVE</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdropFinishCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdropSiteEnterCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdropSiteLeaveCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdropStartCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNexportTargets</td> <td style="border-right-style: solid;">XmCExportTargets</td> <td style="border-right-style: solid;">Atom *</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNincremental</td> <td style="border-right-style: solid;">XmCIncremental</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNinvalidCursorForeground</td> <td style="border-right-style: solid;">XmCCursorForeground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNnoneCursorForeground</td> <td style="border-right-style: solid;">XmCCursorForeground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNnumExportTargets</td> <td style="border-right-style: solid;">XmCNumExportTargets</td> <td style="border-right-style: solid;">Cardinal</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNoperationChangedCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNoperationCursorIcon</td> <td style="border-right-style: solid;">XmCOperationCursorIcon</td> <td style="border-right-style: solid;">Widget</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNsourceCursorIcon</td> <td style="border-right-style: solid;">XmCSourceCursorIcon</td> <td style="border-right-style: solid;">Widget</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNsourcePixmapIcon</td> <td style="border-right-style: solid;">XmCSourcePixmapIcon</td> <td style="border-right-style: solid;">Widget</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNstateCursorIcon</td> <td style="border-right-style: solid;">XmCStateCursorIcon</td> <td style="border-right-style: solid;">Widget</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtopLevelEnterCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtopLevelLeaveCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNvalidCursorForeground</td> <td style="border-right-style: solid;">XmCCursorForeground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>
<dl> 
<dt><b>XmNblendModel</b></dt> 
<dd>Specifies which combination of DragIcons are blended to produce a drag-over visual.</dd>
</dl> <dl> 
<dt><b>XmBLEND_ALL</b></dt> 
<dd>Blends all three DragIcons: the source, state and operation icons. The icons are layered from top to bottom with the operation icon on top and the source icon on the bottom. The hotspot is derived from the state icon.</dd> 
<dt><b>XmBLEND_STATE_SOURCE</b></dt> 
<dd>Blends the state and source icons only. The hotspot is derived from the state icon.</dd> 
<dt><b>XmBLEND_JUST_SOURCE</b></dt> 
<dd>Specifies that only the source icon is used, which the initiator updates as required.</dd> 
<dt><b>XmBLEND_NONE</b></dt> 
<dd>Specifies that no drag-over visual is generated. The client tracks the drop site status through callback routines and updates the drag-over visuals as necessary.</dd>
</dl> <dl> 
<dt><b>XmNclientData</b></dt> 
<dd>Specifies the client data to be passed to <b>XmNconvertProc</b> when it is invoked.</dd> 
<dt><b>XmNconvertProc</b></dt> 
<dd>If <b>XmNincremental</b> is True, specifies a procedure of type <b>XtConvertSelectionIncrProc</b> that converts the source data to the format(s) requested by the receiver client. The <i>widget</i> argument passed to this procedure is the DragContext widget. The selection atom passed is _MOTIF_DROP. If <b>XmNincremental</b> is False, the procedure is an <b>XtConvertSelectionProc</b>, and should ignore the <i>max_length</i>, <i>client_data</i>, and <i>request_id</i> arguments and should handle the conversion atomically. Data returned by <b>XmNconvertProc</b> must be allocated using <b>XtMalloc</b>, and will be freed automatically by the toolkit after the transfer. For additional information on selection conversion procedures, see <i>X</i> <i>Toolkit Intrinsics—C Language Interface</i>.</dd> 
<dt><b>XmNcursorBackground</b></dt> 
<dd>Specifies the background pixel value of the cursor.</dd> 
<dt><b>XmNcursorForeground</b></dt> 
<dd>Specifies the foreground pixel value of the cursor when the state icon is not blended. This resource defaults to the foreground color of the widget passed to the <b>XmDragStart</b> function.</dd> 
<dt><b>XmNdragDropFinishCallback</b></dt> 
<dd>Specifies the list of callbacks that are called when the transaction is completed. The type of the structure whose address is passed to this callback is <b>XmDragDropFinishCallbackStruct</b>. The reason sent by the callback is <b>XmCR_DRAG_DROP_FINISH</b>.</dd> 
<dt><b>XmNdragMotionCallback</b></dt> 
<dd>Specifies the list of callbacks that are invoked when the pointer moves. The type of structure whose address is passed to this callback is <b>XmDragMotionCallbackStruct</b>. The reason sent by the callback is <b>XmCR_DRAG_MOTION</b>.</dd> 
<dt><b>XmNdragOperations</b></dt> 
<dd>Specifies the set of valid operations associated with an initiator client for a drag transaction. This resource is a bit mask that is formed by combining one or more of the following values using a bitwise operation such as inclusive OR (|): <b>XmDROP_COPY</b>, <b>XmDROP_LINK</b>, <b>XmDROP_MOVE</b>. The value <b>XmDROP_NOOP</b> for this resource indicates that no operations are valid. For Text and TextField widgets, this resource is set to <b>XmDROP_COPY</b> | <b>XmDROP_MOVE</b>; for List widgets, it is set to <b>XmDROP_COPY</b>.</dd> 
<dt><b>XmNdropFinishCallback</b></dt> 
<dd>Specifies the list of callbacks that are invoked when the drop is completed. The type of the structure whose address is passed to this callback is <b>XmDropFinishCallbackStruct</b>. The reason sent by the callback is <b>XmCR_DROP_FINISH</b>.</dd> 
<dt><b>XmNdropSiteEnterCallback</b></dt> 
<dd>Specifies the list of callbacks that are invoked when the pointer enters a drop site. The type of the structure whose address is passed to this callback is <b>XmDropSiteEnterCallbackStruct</b>. The reason sent by the callback is <b>XmCR_DROP_SITE_ENTER</b>.</dd> 
<dt><b>XmNdropSiteLeaveCallback</b></dt> 
<dd>Specifies the list of callbacks that are invoked when the pointer leaves a drop site. The type of the structure whose address is passed to this callback is <b>XmDropSiteLeaveCallbackStruct</b>. The reason sent by the callback is <b>XmCR_DROP_SITE_LEAVE</b>.</dd> 
<dt><b>XmNdropStartCallback</b></dt> 
<dd>Specifies the list of callbacks that are invoked when a drop is initiated. The type of the structure whose address is passed to this callback is <b>XmDropStartCallbackStruct</b>. The reason sent by the callback is <b>XmCR_DROP_START</b>.</dd> 
<dt><b>XmNexportTargets</b></dt> 
<dd>Specifies the list of target atoms associated with this source. This resource identifies the selection targets this source can be converted to.</dd> 
<dt><b>XmNincremental</b></dt> 
<dd>Specifies a Boolean value that indicates whether the transfer on the initiator side uses the Xt incremental selection transfer mechanism described in <i>X Toolkit Intrinsics—C Language Interface</i>. If the value is True, the initiator uses incremental transfer; if the value is False, the initiator uses atomic transfer.</dd> 
<dt><b>XmNinvalidCursorForeground</b></dt> 
<dd>Specifies the foreground pixel value of the cursor when the state is invalid. This resource defaults to the value of the <b>XmNcursorForeground</b> resource.</dd> 
<dt><b>XmNnoneCursorForeground</b></dt> 
<dd>Specifies the foreground pixel value of the cursor when the state is none. This resource defaults to the value of the <b>XmNcursorForeground</b> resource.</dd> 
<dt><b>XmNnumExportTargets</b></dt> 
<dd>Specifies the number of entries in the list of export targets.</dd> 
<dt><b>XmNoperationChangedCallback</b></dt> 
<dd>Specifies the list of callbacks that are invoked when the drag is started and when the user requests that a different operation be applied to the drop. The type of the structure whose address is passed to this callback is <b>XmOperationChangedCallbackStruct</b>. The reason sent by the callback is <b>XmCR_OPERATION_CHANGED</b>.</dd> 
<dt><b>XmNoperationCursorIcon</b></dt> 
<dd>Specifies the cursor icon used to designate the type of operation performed by the drag transaction. If NULL, <b>XmScreen</b> resources provide default icons for copy, link, and move operations.</dd> 
<dt><b>XmNsourceCursorIcon</b></dt> 
<dd>Specifies the cursor icon used to represent the source when a dynamic visual style is used. If NULL, the <b>XmNdefaultSourceCursorIcon</b> resource of <b>XmScreen</b> provides a default cursor icon.</dd> 
<dt><b>XmNsourcePixmapIcon</b></dt> 
<dd>Specifies the pixmap icon used to represent the source when a preregister visual style is used. The icon is used in conjunction with the colormap of the widget passed to <b>XmDragStart</b>. If NULL, <b>XmNsourceCursorIcon</b> is used.</dd> 
<dt><b>XmNstateCursorIcon</b></dt> 
<dd>Specifies the cursor icon used to designate the state of a drop site. If NULL, <b>XmScreen</b> resources provide default icons for a valid, invalid, and no drop site condition.</dd> 
<dt><b>XmNtopLevelEnterCallback</b></dt> 
<dd>Specifies the list of callbacks that are called when the pointer enters a top-level window or root window (due to changing screens). The type of the structure whose address is passed to this callback is <b>XmTopLevelEnterCallbackStruct</b>. The reason sent by the callback is <b>XmCR_TOP_LEVEL_ENTER</b>.</dd> 
<dt><b>XmNtopLevelLeaveCallback</b></dt> 
<dd>Specifies the list of callbacks that are called when the pointer leaves a top level window or the root window (due to changing screens). The type of the structure whose address is passed to this callback is <b>XmTopLevelLeaveCallbackStruct</b>. The reason sent by the callback is <b>XmCR_TOP_LEVEL_LEAVE</b>.</dd> 
<dt><b>XmNvalidCursorForeground</b></dt> 
<dd>Specifies the foreground pixel value of the cursor designated as a valid cursor icon.</dd>
</dl> <h3>Inherited Resources</h3>
<p>DragContext inherits behavior and resources from the superclass described in the following table. For a complete description of each resource, refer to the <b>Core</b> reference page.</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>Core Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNaccelerators</td> <td style="border-right-style: solid;">XmCAccelerators</td> <td style="border-right-style: solid;">XtAccelerators</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNancestorSensitive</td> <td style="border-right-style: solid;">XmCSensitive</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">dynamic</td> <td>G</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbackground</td> <td style="border-right-style: solid;">XmCBackground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbackgroundPixmap</td> <td style="border-right-style: solid;">XmCPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNborderColor</td> <td style="border-right-style: solid;">XmCBorderColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">XtDefaultForeground</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNborderPixmap</td> <td style="border-right-style: solid;">XmCPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNborderWidth</td> <td style="border-right-style: solid;">XmCBorderWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNcolormap</td> <td style="border-right-style: solid;">XmCColormap</td> <td style="border-right-style: solid;">Colormap</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdepth</td> <td style="border-right-style: solid;">XmCDepth</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdestroyCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNheight</td> <td style="border-right-style: solid;">XmCHeight</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNinitialResourcesPersistent</td> <td style="border-right-style: solid;">XmCInitialResourcesPersistent</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmappedWhenManaged</td> <td style="border-right-style: solid;">XmCMappedWhenManaged</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNscreen</td> <td style="border-right-style: solid;">XmCScreen</td> <td style="border-right-style: solid;">Screen *</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNsensitive</td> <td style="border-right-style: solid;">XmCSensitive</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtranslations</td> <td style="border-right-style: solid;">XmCTranslations</td> <td style="border-right-style: solid;">XtTranslations</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNwidth</td> <td style="border-right-style: solid;">XmCWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNx</td> <td style="border-right-style: solid;">XmCPosition</td> <td style="border-right-style: solid;">Position</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNy</td> <td style="border-right-style: solid;">XmCPosition</td> <td style="border-right-style: solid;">Position</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table> <h3>Callback Information</h3>
<p>Each of the DragContext callbacks has an associated callback structure.</p>
<p>A pointer to the following structure is passed to the <b>XmNdragDropFinishCallback</b> callback:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent  *<i>event</i>;
        Time <i>timeStamp</i>;
}XmDragDropFinishCallbackStruct, *XmDragDropFinishCallback;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback</dd> 
<dt><b>timeStamp</b></dt> 
<dd>Specifies the time at which either the drag or the drop was completed</dd>
</dl>
<p>A pointer to the following structure is passed to callbacks for <b>XmNdragMotionCallback</b>:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent *<i>event</i>;
        Time <i>timeStamp</i>;
        unsigned char <i>operation</i>;
        unsigned char <i>operations</i>;
        unsigned char <i>dropSiteStatus</i>;
        Position <i>x</i>;
        Position <i>y</i>;
}XmDragMotionCallbackStruct, *XmDragMotionCallback;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked.</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback.</dd> 
<dt><b>timeStamp</b></dt> 
<dd>Specifies the timestamp of the logical event.</dd> 
<dt><i>operation</i></dt> 
<dd>Identifies an operation.</dd> 
 
<dd>If the toolkit has just called a DropSite's <b>XmNdragProc</b>, the toolkit initializes <i>operation</i> to the value of the <i>operation</i> member of the <b>XmDragProcCallbackStruct</b> at the time the DropSite's <b>XmNdragProc</b> returns.</dd> 
 
<dd>If the toolkit has not called an <b>XmNdragProc</b> and the pointer is within an active drop site, the toolkit initializes <i>operation</i> by selecting an operation from the bitwise AND of the initial value of the <i>operations</i> member and the value of the DropSite's <b>XmNdropSiteOperations</b> resource. The toolkit searches this set first for <b>XmDROP_MOVE</b>, then for <b>XmDROP_COPY</b>, then for <b>XmDROP_LINK</b>, and initializes <i>operation</i> to the first operation it finds in the set. If the toolkit finds none of these operations in the set, it initializes <i>operation</i> to <b>XmDROP_NOOP</b>.</dd> 
 
<dd>If the toolkit has not called an <b>XmNdragProc</b> and the pointer is not within an active drop site, the toolkit initializes <i>operation</i> by selecting an operation from the initial value of the <i>operations</i> member. The toolkit searches this set first for <b>XmDROP_MOVE</b>, then for <b>XmDROP_COPY</b>, then for <b>XmDROP_LINK</b>, and initializes <i>operation</i> to the first operation it finds in the set. If the toolkit finds none of these operations in the set, it initializes <i>operation</i> to <b>XmDROP_NOOP</b>.</dd> 
<dt><i>operations</i></dt> 
<dd>Indicates the set of operations supported for the source data.</dd> 
 
<dd>If the toolkit has just called a DropSite's <b>XmNdragProc</b>, the toolkit initializes <i>operations</i> to the bitwise AND of the DropSite's <b>XmNdropOperations</b> and the value of the <i>operations</i> member of the <b>XmDragProcCallbackStruct</b> at the time the DropSite's <b>XmNdragProc</b> returns. If the resulting set of operations is empty, the toolkit initializes <i>operations</i> to <b>XmDROP_NOOP</b>.</dd> 
 
<dd>If the toolkit has not called an <b>XmNdragProc</b> and the user does not select an operation (by pressing a modifier key), the toolkit initializes <i>operations</i> to the value of the DragContext's <b>XmNdragOperations</b> resource.</dd> 
 
<dd>If the toolkit has not called an <b>XmNdragProc</b> and the user does select an operation, the toolkit initializes <i>operations</i> to the bitwise AND of the corresponding operation and the value of the DragContext's <b>XmNdragOperations</b> resource. If the resulting set of operations is empty, the toolkit initializes <i>operations</i> to <b>XmDROP_NOOP</b>.</dd> 
<dt><b>dropSiteStatus</b></dt> 
<dd>Indicates whether or not a drop site is valid.</dd> 
 
<dd>If the toolkit has just called a DropSite's <b>XmNdragProc</b>, the toolkit initializes <b>dropSiteStatus</b> to the value of the <b>dropSiteStatus</b> member of the <b>XmDragProcCallbackStruct</b> at the time the DropSite's <b>XmNdragProc</b> returns.</dd> 
 
<dd>If the toolkit has not called an <b>XmNdragProc</b>, it initializes <b>dropSiteStatus</b> as follows: the toolkit initializes <b>dropSiteStatus</b> to <b>XmNO_DROP_SITE</b> if the pointer is over an inactive drop site or is not over a drop site. The toolkit initializes <b>dropSiteStatus</b> to <b>XmDROP_SITE_VALID</b> if all the following conditions are met:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd>The pointer is over an active drop site.</dd> 
<dt> •</dt> 
<dd>The DragContext's <b>XmNexportTargets</b> and the DropSite's <b>XmNimportTargets</b> are compatible.</dd> 
<dt> •</dt> 
<dd>The initial value of the <i>operation</i> member is not <b>XmDROP_NOOP</b>.</dd>
<dd>Otherwise, the toolkit initializes <b>dropSiteStatus</b> to <b>XmDROP_SITE_INVALID</b>.</dd></dl>
<p>A pointer to the following structure is passed for the <b>XmNdropFinishCallback</b> callback:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent *<i>event</i>;
        Time <i>timeStamp</i>;
        unsigned char <i>operation</i>;
        unsigned char <i>operations</i>;
        unsigned char <i>dropSiteStatus</i>;
        unsigned char <i>dropAction</i>;
        unsigned char <i>completionStatus</i>;
}XmDropFinishCallbackStruct, *XmDropFinishCallback;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked.</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback.</dd> 
<dt><b>timeStamp</b></dt> 
<dd>Specifies the time at which the drop was completed.</dd> 
<dt><i>operation</i></dt> 
<dd>Identifies an operation.</dd> 
 
<dd>If the pointer is over an active drop site when the drop begins, the toolkit initializes <i>operation</i> to the value of the <i>operation</i> member of the <b>XmDropProcCallbackStruct</b> at the time the DropSite's <b>XmNdropProc</b> returns.</dd> 
 
<dd>If the pointer is not over an active drop site when the drop begins, the toolkit initializes <i>operation</i> by selecting an operation from the initial value of the <i>operations</i> member. The toolkit searches this set first for <b>XmDROP_MOVE</b>, then for <b>XmDROP_COPY</b>, then for <b>XmDROP_LINK</b>, and initializes <i>operation</i> to the first operation it finds in the set. If it finds none of these operations in the set, it initializes <i>operation</i> to <b>XmDROP_NOOP</b>.</dd> 
<dt><i>operations</i></dt> 
<dd>Indicates the set of operations supported for the source data.</dd> 
 
<dd>If the pointer is over an active drop site when the drop begins, the toolkit initializes <i>operations</i> to the bitwise AND of the DropSite's <b>XmNdropOperations</b> and the value of the <i>operations</i> member of the <b>XmDropProcCallbackStruct</b> at the time the DropSite's <b>XmNdropProc</b> returns. If the resulting set of operations is empty, the toolkit initializes <i>operations</i> to <b>XmDROP_NOOP</b>.</dd> 
 
<dd>If the pointer is not over an active drop site when the drop begins and if the user does not select an operation (by pressing a modifier key), the toolkit initializes <i>operations</i> to the value of the DragContext's <b>XmNdragOperations</b> resource.</dd> 
 
<dd>If the pointer is not over an active drop site when the drop begins and if the user does select an operation, the toolkit initializes <i>operations</i> to the bitwise AND of the corresponding operation and the value of the DragContext's <b>XmNdragOperations</b> resource. If the resulting set of operations is empty, the toolkit initializes <i>operations</i> to <b>XmDROP_NOOP</b>.</dd> 
<dt><b>dropSiteStatus</b></dt> 
<dd>Indicates whether or not a drop site is valid.</dd> 
 
<dd>If the pointer is over an active drop site when the drop begins, the toolkit initializes <b>dropSiteStatus</b> to the value of the <b>dropSiteStatus</b> member of the <b>XmDropProcCallbackStruct</b> at the time the DropSite's <b>XmNdropProc</b> returns.</dd> 
 
<dd>If the pointer is not over an active drop site when the drop begins, the toolkit initializes <b>dropSiteStatus</b> to <b>XmNO_DROP_SITE</b>.</dd> 
<dt><b>dropAction</b></dt> 
<dd>Identifies the drop action. The values are <b>XmDROP</b>, <b>XmDROP_CANCEL</b>, <b>XmDROP_HELP</b>, and <b>XmDROP_INTERRUPT</b>. The <b>XmDROP_INTERRUPT</b> value is currently unsupported; if specified, it will be interpreted as an <b>XmDROP_CANCEL</b>.</dd> 
<dt><b>completionStatus</b></dt> 
<dd>An IN/OUT member that indicates the status of the drop action. After the last callback procedure has returned, the final value of this member determines what visual transition effects will be applied. There are two values:</dd>
</dl> <dl> 
<dt><b>XmDROP_SUCCESS</b></dt> 
<dd>The drop was successful.</dd> 
<dt><b>XmDROP_FAILURE</b></dt> 
<dd>The drop was unsuccessful.</dd>
</dl> <p>A pointer to the following structure is passed to callbacks for <b>XmNdropSiteEnterCallback</b>:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent *<i>event</i>;
        Time <i>timeStamp</i>;
        unsigned char <i>operation</i>;
        unsigned char <i>operations</i>;
        unsigned char <i>dropSiteStatus</i>;
        Position <i>x</i>;
        Position <i>y</i>;
}XmDropSiteEnterCallbackStruct, *XmDropSiteEnterCallback;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked.</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback.</dd> 
<dt><b>timeStamp</b></dt> 
<dd>Specifies the time the crossing event occurred.</dd> 
<dt><i>operation</i></dt> 
<dd>Identifies an operation.</dd> 
 
<dd>If the toolkit has just called a DropSite's <b>XmNdragProc</b>, the toolkit initializes <i>operation</i> to the value of the <i>operation</i> member of the <b>XmDragProcCallbackStruct</b> at the time the DropSite's <b>XmNdragProc</b> returns.</dd> 
 
<dd>If the toolkit has not called an <b>XmNdragProc</b>, it initializes <i>operation</i> by selecting an operation from the bitwise AND of the initial value of the <i>operations</i> member and the value of the DropSite's <b>XmNdropSiteOperations</b> resource. The toolkit searches this set first for <b>XmDROP_MOVE</b>, then for <b>XmDROP_COPY</b>, then for <b>XmDROP_LINK</b>, and initializes <i>operation</i> to the first operation it finds in the set. If the toolkit finds none of these operations in the set, it initializes <i>operation</i> to <b>XmDROP_NOOP</b>.</dd> 
<dt><i>operations</i></dt> 
<dd>Indicates the set of operations supported for the source data.</dd> 
 
<dd>If the toolkit has just called a DropSite's <b>XmNdragProc</b>, the toolkit initializes <i>operations</i> to the bitwise AND of the DropSite's <b>XmNdropOperations</b> and the value of the <i>operations</i> member of the <b>XmDragProcCallbackStruct</b> at the time the DropSite's <b>XmNdragProc</b> returns. If the resulting set of operations is empty, the toolkit initializes <i>operations</i> to <b>XmDROP_NOOP</b>.</dd> 
 
<dd>If the toolkit has not called an <b>XmNdragProc</b> and the user does not select an operation (by pressing a modifier key), the toolkit initializes <i>operations</i> to the value of the DragContext's <b>XmNdragOperations</b> resource.</dd> 
 
<dd>If the toolkit has not called an <b>XmNdragProc</b> and the user does select an operation, the toolkit initializes <i>operations</i> to the bitwise AND of the corresponding operation and the value of the DragContext's <b>XmNdragOperations</b> resource. If the resulting set of operations is empty, the toolkit initializes <i>operations</i> to <b>XmDROP_NOOP</b>.</dd> 
<dt><b>dropSiteStatus</b></dt> 
<dd>Indicates whether or not a drop site is valid.</dd> 
 
<dd>If the toolkit has just called a DropSite's <b>XmNdragProc</b>, the toolkit initializes <b>dropSiteStatus</b> to the value of the <b>dropSiteStatus</b> member of the <b>XmDragProcCallbackStruct</b> at the time the DropSite's <b>XmNdragProc</b> returns.</dd> 
 
<dd>If the toolkit has not called <b>XmNdragProc</b>, it initializes <b>dropSiteStatus</b> to <b>XmDROP_SITE_VALID</b> if the DragContext's <b>XmNexportTargets</b> and the DropSite's <b>XmNimportTargets</b> are compatible and if the initial value of the <i>operation</i> member is not <b>XmDROP_NOOP</b>. Otherwise, the toolkit initializes <b>dropSiteStatus</b> to <b>XmDROP_SITE_INVALID</b>.</dd> 
<dt><i>x</i></dt> 
<dd>Indicates the x-coordinate of the pointer in root window coordinates.</dd> 
<dt><i>y</i></dt> 
<dd>Indicates the y-coordinate of the pointer in root window coordinates.</dd>
</dl>
<p>A pointer to the following structure is passed to callbacks for <b>XmNdropSiteLeaveCallback</b>:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent *<i>event</i>;
        Time <i>timeStamp</i>;
}XmDropSiteLeaveCallbackStruct, *XmDropSiteLeaveCallback;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback</dd> 
<dt><b>timeStamp</b></dt> 
<dd>Specifies the timestamp of the logical event</dd>
</dl>
<p>A pointer to the following structure is passed for the <b>XmNdropStartCallback</b> callback:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent *<i>event</i>;
        Time <i>timeStamp</i>;
        unsigned char <i>operation</i>;
        unsigned char <i>operations</i>;
        unsigned char <i>dropSiteStatus</i>;
        unsigned char <i>dropAction</i>;
        Position <i>x</i>;
        Position <i>y</i>;
}XmDropStartCallbackStruct, *XmDropStartCallback;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked.</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback.</dd> 
<dt><b>timeStamp</b></dt> 
<dd>Specifies the time at which the drag was completed.</dd> 
<dt><i>operation</i></dt> 
<dd>Identifies an operation.</dd> 
 
<dd>If the pointer is over an active drop site when the drop begins, the toolkit initializes <i>operation</i> to the value of the <i>operation</i> member of the <b>XmDropProcCallbackStruct</b> at the time the DropSite's <b>XmNdropProc</b> returns.</dd> 
 
<dd>If the pointer is not over an active drop site when the drop begins, the toolkit initializes <i>operation</i> by selecting an operation from the initial value of the <i>operations</i> member. The toolkit searches this set first for <b>XmDROP_MOVE</b>, then for <b>XmDROP_COPY</b>, then for <b>XmDROP_LINK</b>, and initializes <i>operation</i> to the first operation it finds in the set. If it finds none of these operations in the set, it initializes <i>operation</i> to <b>XmDROP_NOOP</b>.</dd> 
<dt><i>operations</i></dt> 
<dd>Indicates the set of operations supported for the source data.</dd> 
 
<dd>If the pointer is over an active drop site when the drop begins, the toolkit initializes <i>operations</i> to the bitwise AND of the DropSite's <b>XmNdropOperations</b> and the value of the <i>operations</i> member of the <b>XmDropProcCallbackStruct</b> at the time the DropSite's <b>XmNdropProc</b> returns. If the resulting set of operations is empty, the toolkit initializes <i>operations</i> to <b>XmDROP_NOOP</b>.</dd> 
 
<dd>If the pointer is not over an active drop site when the drop begins and if the user does not select an operation (by pressing a modifier key), the toolkit initializes <i>operations</i> to the value of the DragContext's <b>XmNdragOperations</b> resource.</dd> 
 
<dd>If the pointer is not over an active drop site when the drop begins and if the user does select an operation, the toolkit initializes <i>operations</i> to the bitwise AND of the corresponding operation and the value of the DragContext's <b>XmNdragOperations</b> resource. If the resulting set of operations is empty, the toolkit initializes <i>operations</i> to <b>XmDROP_NOOP</b>.</dd> 
<dt><b>dropSiteStatus</b></dt> 
<dd>Indicates whether or not a drop site is valid.</dd> 
 
<dd>If the pointer is over an active drop site when the drop begins, the toolkit initializes <b>dropSiteStatus</b> to the value of the <b>dropSiteStatus</b> member of the <b>XmDropProcCallbackStruct</b> at the time the DropSite's <b>XmNdropProc</b> returns.</dd> 
 
<dd>If the pointer is not over an active drop site when the drop begins, the toolkit initializes <b>dropSiteStatus</b> to <b>XmNO_DROP_SITE</b>.</dd> 
 
<dd>This field is invalid if the <b>dropAction</b> field is set to <b>XmDROP_CANCEL</b>.</dd> 
<dt><b>dropAction</b></dt> 
<dd>An IN/OUT member that identifies the drop action. The values are <b>XmDROP</b>, <b>XmDROP_CANCEL</b>, <b>XmDROP_HELP</b>, and <b>XmDROP_INTERRUPT</b>. The value of <b>dropAction</b> can be modified to change the action actually initiated. The value <b>XmDROP_INTERRUPT</b> is currently unsupported; if specified, it will be interpreted as an <b>XmDROP_CANCEL</b>.</dd> 
<dt><i>x</i></dt> 
<dd>Indicates the x-coordinate of the pointer in root window coordinates.</dd> 
<dt><i>y</i></dt> 
<dd>Indicates the y-coordinate of the pointer in root window coordinates.</dd>
</dl>
<p>A pointer to the following structure is passed to the <b>XmNoperationChangedCallback</b> callback:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent  *<i>event</i>;
        Time <i>timeStamp</i>;
        unsigned char <i>operation</i>;
        unsigned char <i>operations</i>;
        unsigned char <i>dropSiteStatus</i>;
}XmOperationChangedCallbackStruct, *XmOperationChangedCallback;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked.</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback.</dd> 
<dt><b>timeStamp</b></dt> 
<dd>Specifies the time at which the crossing event occurred.</dd> 
<dt><i>operation</i></dt> 
<dd>Identifies an operation.</dd> 
 
<dd>If the toolkit has just called a DropSite's <b>XmNdragProc</b>, the toolkit initializes <i>operation</i> to the value of the <i>operation</i> member of the <b>XmDragProcCallbackStruct</b> at the time the DropSite's <b>XmNdragProc</b> returns.</dd> 
 
<dd>If the toolkit has not called an <b>XmNdragProc</b>, and the pointer is within an active drop site, the toolkit initializes <i>operation</i> by selecting an operation from the bitwise AND of the initial value of the <i>operations</i> member and the value of the DropSite's <b>XmNdropSiteOperations</b> resource. The toolkit searches this set first for <b>XmDROP_MOVE</b>, then for <b>XmDROP_COPY</b>, then for <b>XmDROP_LINK</b>, and initializes <i>operation</i> to the first operation it finds in the set. If the toolkit finds none of these operations in the set, it initializes <i>operation</i> to <b>XmDROP_NOOP</b>.</dd> 
 
<dd>If the toolkit has not called an <b>XmNdragProc</b>, and the pointer is not within an active drop site, the toolkit initializes <i>operation</i> by selecting an operation from the initial value of the <i>operations</i> member. The toolkit searches this set first for <b>XmDROP_MOVE</b>, then for <b>XmDROP_COPY</b>, then for <b>XmDROP_LINK</b>, and initializes <i>operation</i> to the first operation it finds in the set. If the toolkit finds none of these operations in the set, it initializes <i>operation</i> to <b>XmDROP_NOOP</b>.</dd> 
<dt><i>operations</i></dt> 
<dd>Indicates the set of operations supported for the source data.</dd> 
 
<dd>If the toolkit has just called a DropSite's <b>XmNdragProc</b>, the toolkit initializes <i>operations</i> to the bitwise AND of the DropSite's <b>XmNdropOperations</b> and the value of the <i>operations</i> member of the <b>XmDragProcCallbackStruct</b> at the time the DropSite's <b>XmNdragProc</b> returns. If the resulting set of operations is empty, the toolkit initializes <i>operations</i> to <b>XmDROP_NOOP</b>.</dd> 
 
<dd>If the toolkit has not called an <b>XmNdragProc</b>, and the user does not select an operation (by pressing a modifier key), the toolkit initializes <i>operations</i> to the value of the DragContext's <b>XmNdragOperations</b> resource.</dd> 
 
<dd>If the toolkit has not called an <b>XmNdragProc</b>, and the user does select an operation, the toolkit initializes <i>operations</i> to the bitwise AND of the corresponding operation and the value of the DragContext's <b>XmNdragOperations</b> resource. If the resulting set of operations is empty, the toolkit initializes <i>operations</i> to <b>XmDROP_NOOP</b>.</dd> 
<dt><b>dropSiteStatus</b></dt> 
<dd>Indicates whether or not a drop site is valid.</dd> 
 
<dd>If the toolkit has just called a DropSite's <b>XmNdragProc</b>, the toolkit initializes <b>dropSiteStatus</b> to the value of the <b>dropSiteStatus</b> member of the <b>XmDragProcCallbackStruct</b> at the time the DropSite's <b>XmNdragProc</b> returns.</dd> 
 
<dd>If the toolkit has not called an <b>XmNdragProc</b> it initializes <b>dropSiteStatus</b> to <b>XmNO_DROP_SITE</b> if the pointer is over an inactive drop site or is not over a drop site. The toolkit initializes <b>dropSiteStatus</b> to <b>XmDROP_SITE_VALID</b> if all the following conditions are met:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd>The pointer is over an active drop site</dd> 
<dt> •</dt> 
<dd>The DragContext's <b>XmNexportTargets</b> and the DropSite's <b>XmNimportTargets</b> are compatible</dd> 
<dt> •</dt> 
<dd>The initial value of the <i>operation</i> member is not <b>XmDROP_NOOP</b></dd>
<dd>Otherwise, the toolkit initializes <b>dropSiteStatus</b> to <b>XmDROP_SITE_INVALID</b>.</dd></dl>
<p>A pointer to the following structure is passed to callbacks for <b>XmNtopLevelEnterCallback</b>:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent *<i>event</i>;
        Time <i>timeStamp</i>;
        Screen <i>screen</i>;
        Window <i>window</i>;
        Position <i>x</i>;
        Position <i>y</i>;
        unsigned char <i>dragProtocolStyle</i>;
}XmTopLevelEnterCallbackStruct, *XmTopLevelEnterCallback;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked.</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback.</dd> 
<dt><b>timeStamp</b></dt> 
<dd>Specifies the timestamp of the logical event.</dd> 
<dt><i>screen</i></dt> 
<dd>Specifies the screen associated with the top-level window or root window being entered.</dd> 
<dt><i>window</i></dt> 
<dd>Specifies the ID of the top-level window or root window being entered.</dd> 
<dt><i>x</i></dt> 
<dd>Indicates the x-coordinate of the pointer in root window coordinates.</dd> 
<dt><i>y</i></dt> 
<dd>Indicates the y-coordinate of the pointer in root window coordinates.</dd> 
<dt><b>dragProtocolStyle</b></dt> 
<dd>Specifies the protocol style adopted by the initiator. The values are <b>XmDRAG_DROP_ONLY</b>, <b>XmDRAG_DYNAMIC</b>, <b>XmDRAG_NONE</b>, and <b>XmDRAG_PREREGISTER</b>.</dd>
</dl>
<p>A pointer to the following structure is passed to callbacks for <b>XmNtopLevelLeaveCallback</b>:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent  *<i>event</i>;
        Time <i>timeStamp</i>;
        Screen <i>screen</i>;
        Window <i>window</i>;
}XmTopLevelLeaveCallbackStruct, *XmTopLevelLeaveCallback;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback</dd> 
<dt><b>timeStamp</b></dt> 
<dd>Specifies the timestamp of the logical event</dd> 
<dt><i>screen</i></dt> 
<dd>Specifies a screen associated with the top-level window or root window being left</dd> 
<dt><i>window</i></dt> 
<dd>Specifies the ID of the top-level window or root window being left</dd>
</dl> <h3>Translations</h3>
<p>The XmDragContext translations are described in the following list. The following key names are listed in the X standard key event translation table syntax. This format is the one used by Motif to specify the widget actions corresponding to a given key. A brief overview of the format is provided under <b><a href="/docs/linux/man/3-virtualbindings/">VirtualBindings</a></b>(3). For a complete description of the format, please refer to the X Toolkit Instrinsics Documentation.</p>
<dl> 
<dt><b>Button1&lt;Enter&gt;</b>:</dt> 
<dd>DragMotion()</dd> 
<dt><b>Button1&lt;Leave&gt;</b>:</dt> 
<dd>DragMotion()</dd> 
<dt><b>Button1&lt;Motion&gt;</b>:</dt> 
<dd>DragMotion()</dd> 
<dt><b>Button2&lt;Enter&gt;</b>:</dt> 
<dd>DragMotion()</dd> 
<dt><b>Button2&lt;Leave&gt;</b>:</dt> 
<dd>DragMotion()</dd> 
<dt><b>Button2&lt;Motion&gt;</b>:</dt> 
<dd>DragMotion()</dd> 
<dt><b>&lt;Btn2Up&gt;</b>:</dt> 
<dd>FinishDrag()</dd> 
<dt><b>&lt;Btn1Up&gt;</b>:</dt> 
<dd>FinishDrag()</dd> 
<dt><b>&lt;Key&gt;</b><b>Return</b>:</dt> 
<dd>FinishDrag()</dd> 
<dt><b>&lt;Key&gt;</b><b>&lt;osfActivate&gt;</b>:</dt> 
<dd>FinishDrag()</dd> 
<dt><b>&lt;BtnDown&gt;</b>:</dt> 
<dd>IgnoreButtons()</dd> 
<dt><b>&lt;BtnUp&gt;</b>:</dt> 
<dd>IgnoreButtons()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfCancel&gt;</b>:</dt> 
<dd>CancelDrag()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfHelp&gt;</b>:</dt> 
<dd>HelpDrag()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfUp&gt;</b>:</dt> 
<dd>DragKey(<b>Up</b>)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfDown&gt;</b>:</dt> 
<dd>DragKey(<b>Down</b>)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfLeft&gt;</b>:</dt> 
<dd>DragKey(<b>Left</b>)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfRight&gt;</b>:</dt> 
<dd>DragKey(<b>Right</b>)</dd> 
<dt><b>:&lt;KeyUp&gt;</b>:</dt> 
<dd>DragKey(<b>Update</b>)</dd> 
<dt><b>:&lt;KeyDown&gt;</b>:</dt> 
<dd>DragKey(<b>Update</b>)</dd>
</dl> <h3>Action Routines</h3>
<p>The XmDragContext action routines are</p>
<dl> 
<dt>CancelDrag():</dt> 
<dd>Cancels the drag operation and frees the associated DragContext.</dd> 
<dt>DragKey(<b>String</b><b>)</b></dt> 
<dd>If the value of <b>String</b> is <b>Left</b>, <b>Right</b>, <b>Up</b>, or <b>Down</b>, this action moves the dragged object in the corresponding location. Any other values of <b>String</b> are ignored.</dd> 
<dt>DragMotion():</dt> 
<dd>Drags the selected data as the pointer is moved.</dd> 
<dt>FinishDrag():</dt> 
<dd>Finishes the drag operation and starts the drop operation.</dd> 
<dt>HelpDrag():</dt> 
<dd>Initiates a conditional drop that enables the receiver to provide help information to the user. The user can cancel or continue the drop operation in response to this information.</dd>
</dl> <h3>Virtual Bindings</h3>
<p>The bindings for virtual keys are vendor specific. For information about bindings for virtual buttons and keys, see <b><a href="/docs/linux/man/3-virtualbindings/">VirtualBindings</a></b>(3).</p> <h2>RELATED INFORMATION</h2>
<p><b><a href="/docs/linux/man/3-core/">Core</a></b>(3), <b><a href="/docs/linux/man/3-xmdisplay/">XmDisplay</a></b>(3), <b><a href="/docs/linux/man/3-xmdragcancel/">XmDragCancel</a></b>(3), <b><a href="/docs/linux/man/3-xmdragicon/">XmDragIcon</a></b>(3), <b><a href="/docs/linux/man/3-xmdragstart/">XmDragStart</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsite/">XmDropSite</a></b>(3), <b><a href="/docs/linux/man/3-xmdroptransfer/">XmDropTransfer</a></b>(3), and <b><a href="/docs/linux/man/3-xmscreen/">XmScreen</a></b>(3).</p>
