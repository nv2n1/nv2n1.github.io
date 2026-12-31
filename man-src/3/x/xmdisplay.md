---
title: "xmdisplay(3)"
name: "xmdisplay"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdisplay/"
description: "XmDisplay – The Display widget class \"XmDisplay\" \"widget class\" \"XmDisplay\""
---

<p><b>XmDisplay</b> – The Display widget class &quot;XmDisplay&quot; &quot;widget class&quot; &quot;XmDisplay&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Display.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The XmDisplay object is used by the Motif widgets to store information that is specific to a display. It also allows the toolkit to access certain information on widget hierarchies that would otherwise be unavailable. Each client has one XmDisplay object for each display it accesses.</p>
<p>An XmDisplay object is automatically created when the application creates the first shell on a display (usually accomplished by a call to <b>XtAppInitialize</b> or <b>XtAppCreateShell</b>). It is not necessary to create an XmDisplay object by any other means. An application can use the function <b>XmGetXmDisplay</b> to obtain the widget ID of the XmDisplay object for a given display.</p>
<p>An application cannot supply initial values for XmDisplay resources as arguments to a call to any function that creates widgets. The application or user can supply initial values in a resource file. After creating the first shell on the display, the application can use <b>XmGetXmDisplay</b> to obtain the widget ID of the XmDisplay object and then call <b>XtSetValues</b> to set the XmDisplay resources.</p>
<p>XmDisplay resources specify the drag protocol style for a client participating in drag and drop transactions. The two basic protocol types are preregister and dynamic. When a preregister protocol is used, the toolkit handles any communication between the initiator and receiver clients and displays the appropriate drag-over and drag-under visual effects. A client registers its drop sites in advance and this information is stored in a property for each top-level window. When the drag pointer enters a top-level window, the drop site information is read by the initiator. A dynamic protocol allows the source and destination clients to dynamically communicate drag and drop state information between each other, and to update their respective visuals accordingly. The toolkit provides drop site information as the pointer passes over any given drop site. In this mode, a receiver can supply a procedure to generate its own drag-under effects.</p> <h3>Classes</h3>
<p>Display inherits behavior and resources from <b>Core</b>, <b>Composite</b>, <b>Shell</b>, <b>WMShell</b>, <b>VendorShell</b>, <b>TopLevelShell</b>, and <b>ApplicationShell</b> classes.</p>
<p>The class pointer is <b>xmDisplayClass</b>.</p>
<p>The class name is <b>XmDisplay</b>.</p> <h3>New Resources</h3>
<p>The following table defines a set of widget resources used by the programmer to specify data. The programmer can also set the resource values for the inherited classes to set attributes for this widget. To reference a resource by name or by class in a <b>.Xdefaults</b> file, remove the <b>XmN</b> or <b>XmC</b> prefix and use the remaining letters. To specify one of the defined values for a resource in a <b>.Xdefaults</b> file, remove the <b>Xm</b> prefix and use the remaining letters (in either lowercase or uppercase, but include any underscores between words). The codes in the access column indicate if the given resource can be set at creation time (C), set by using XtSetValues (S), retrieved by using XtGetValues (G), or is not applicable (N/A).</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmDisplay Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdefaultButtonEmphasis</td> <td style="border-right-style: solid;">XmCDefaultButtonEmphasis</td> <td style="border-right-style: solid;">XtEnum</td> <td style="border-right-style: solid;">XmEXTERNAL_HIGHLIGHT</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdefaultVirtualBindings</td> <td style="border-right-style: solid;">XmCDefaultVirtualBindings</td> <td style="border-right-style: solid;">String</td> <td style="border-right-style: solid;">dynamic</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdragInitiatorProtocolStyle</td> <td style="border-right-style: solid;">XmCDragInitiatorProtocolStyle</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmDRAG_PREFER_RECEIVER</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdragReceiverProtocolStyle</td> <td style="border-right-style: solid;">XmCDragReceiverProtocolStyle</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmDRAG_PREFER_DYNAMIC</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdragStartCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNenableBtn1Transfer</td> <td style="border-right-style: solid;">XmCEnableBtn1Transfer</td> <td style="border-right-style: solid;">XtEnum</td> <td style="border-right-style: solid;">XmOFF</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNenableButtonTab</td> <td style="border-right-style: solid;">XmCEnableButtonTab</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNenableDragIcon</td> <td style="border-right-style: solid;">XmCEnableDragIcon</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNenableEtchedInMenu</td> <td style="border-right-style: solid;">XmCEnableEtchedInMenu</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNenableToggleColor</td> <td style="border-right-style: solid;">XmCEnableToggleColor</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNenableToggleVisual</td> <td style="border-right-style: solid;">XmCEnableToggleVisual</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNenableUnselectableDrag</td> <td style="border-right-style: solid;">XmCEnableUnselectableDrag</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNenableWarp</td> <td style="border-right-style: solid;">XmCEnableWarp</td> <td style="border-right-style: solid;">XtEnum</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmotifVersion</td> <td style="border-right-style: solid;">XmCMotifVersion</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">XmVERSION</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNnoFontCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNnoRenditionCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNuserData</td> <td style="border-right-style: solid;">XmCUserData</td> <td style="border-right-style: solid;">XtPointer</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>
<dl> 
<dt><b>XmNdefaultButtonEmphasis</b></dt> 
<dd>Specifies whether to change the look of the PushButton widget and gadget that have the <b>XmNshowAsDefault</b> resource set. When the PushButton is the default, it has an etched out button which is enclosed with another etched in border. The <b>XmNdefaultButtonEmphasis</b> has the follow possible values, which affect the location cursor:</dd>
</dl> <dl> 
<dt><b>XmINTERNAL_HIGHLIGHT</b></dt> 
<dd>Causes the location cursor to appear in between the two etched borders to minimize the space required.</dd> 
<dt><b>XmEXTERNAL_HIGHLIGHT</b></dt> 
<dd>Causes the PushButton to draw the location cursor outside the second border.</dd>
</dl> <dl> 
<dt><b>XmNdefaultVirtualBindings</b></dt> 
<dd>Specifies the default virtual bindings for the display. Following is an example of a specification for the <b>defaultVirtualBindings</b> resource in a resource file:</dd>
</dl>

<pre>*defaultVirtualBindings: \
        osfBackSpace:       &lt;Key&gt;BackSpace       \n\
        osfInsert:       &lt;Key&gt;InsertChar      \n\
        osfDelete:       &lt;Key&gt;DeleteChar      \n\
        ...
        osfLeft:       &lt;Key&gt;left, Ctrl&lt;Key&gt;H</pre>
<dl> 
<dt><b>XmNdragInitiatorProtocolStyle</b></dt> 
<dd>Specifies the drag and drop protocol requirements or preference when the client is an initiator. The possible values are</dd>
</dl> <dl> 
<dt><b>XmDRAG_PREREGISTER</b></dt> 
<dd>As an initiator, this client does not use the dynamic protocol and can only arrange visual effects with receivers who provide preregistered information.</dd> 
<dt><b>XmDRAG_DYNAMIC</b></dt> 
<dd>As an initiator, this client does not make use of any preregistered drop site information made available by other clients, and can only arrange visual effects with receivers who use the dynamic protocol.</dd> 
<dt><b>XmDRAG_NONE</b></dt> 
<dd>Specifies that drag and drop is disabled for this client.</dd> 
<dt><b>XmDRAG_DROP_ONLY</b></dt> 
<dd>As an initiator, this client does not use either the preregistered drop site information or the dynamic protocol. It supports dragging, and any time the cursor is over a client that supports drag and drop, valid feedback is provided. There are no other visual effects.</dd> 
<dt><b>XmDRAG_PREFER_DYNAMIC</b></dt> 
<dd>As an initiator, this client can support both the preregister and dynamic protocols, but prefers to use dynamic protocols whenever possible in order to provide high-quality drag-under feedback.</dd> 
<dt><b>XmDRAG_PREFER_PREREGISTER</b></dt> 
<dd>As an initiator, this client can support both the preregister and dynamic protocols, but prefers to use the preregister protocol whenever possible in order to accommodate performance needs or to provide consistent drag-over feedback.</dd> 
<dt><b>XmDRAG_PREFER_RECEIVER</b></dt> 
<dd>Indicates that this client can support both preregister and dynamic protocols, but will defer to the preference of the receiver client. This value is valid only for the <b>XmNdragInitiatorProtocolStyle</b> resource, and is its default value.</dd>
</dl> <dl> 
<dt><b>XmNdragReceiverProtocolStyle</b></dt> 
<dd>Specifies the drag and drop protocol requirements or preference when this client is a receiver. The values are</dd>
</dl> <dl> 
<dt><b>XmDRAG_PREREGISTER</b></dt> 
<dd>As a receiver, this client preregisters drop site information and does not use the dynamic protocol. It can only arrange visual effects with initiators who make use of the preregistered information.</dd> 
<dt><b>XmDRAG_DYNAMIC</b></dt> 
<dd>As a receiver, this client uses the dynamic protocol and does not preregister drop site information. It can only arrange visual effects with initiators who use the dynamic protocol.</dd> 
<dt><b>XmDRAG_NONE</b></dt> 
<dd>Specifies that drag and drop is disabled for this client.</dd> 
<dt><b>XmDRAG_DROP_ONLY</b></dt> 
<dd>As a receiver, this client neither uses the dynamic protocol nor preregisters drop site information. It supports dropping, and when dragging over this client, valid feedback is always provided, but there are no other visual effects.</dd> 
<dt><b>XmDRAG_PREFER_DYNAMIC</b></dt> 
<dd>As a receiver, this client can support both the preregister and dynamic protocols, but prefers to use the dynamic protocol whenever possible in order to provide high-quality drag-under feedback.</dd> 
<dt><b>XmDRAG_PREFER_PREREGISTER</b></dt> 
<dd>As a receiver, this client can support both the preregister and dynamic protocols, but prefers to use the preregister protocol whenever possible in order to accommodate performance needs.</dd>
</dl> <dl> 
 
<dd>The default value of this resource is dependent on the capabilities of the display. If the display supports the shape extension, allowing the dynamic protocol to use arbitrarily sized drag cursors, the default of this resource is <b>XmDRAG_PREFER_DYNAMIC</b>, otherwise the default is <b>XmDRAG_PREFER_PREREGISTER</b>.</dd> 
 
<dd>The actual protocol used between an initiator and a receiver is based on the protocol style of the receiver and initiator. The decision matrix is described in the following table. <table style="border-style: solid;"> <tr> <td rowspan="14" style="text-align: center; border-right-style: solid;"><b>Drag Initiator</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Drag Receiver Protocol Style</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>Preregister</b></td> <td style="border-right-style: solid;"><b>Prefer Preregister</b></td> <td style="border-right-style: solid;"><b>Prefer Dynamic</b></td> <td><b>Dynamic</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">Preregister</td> <td style="border-right-style: solid;">Preregister</td> <td style="border-right-style: solid;">Preregister</td> <td>Drop Only</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">Preregister</td> <td style="border-right-style: solid;">Preregister</td> <td style="border-right-style: solid;">Preregister</td> <td>Dynamic</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">Preregister</td> <td style="border-right-style: solid;">Preregister</td> <td style="border-right-style: solid;">Dynamic</td> <td>Dynamic</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">Preregister</td> <td style="border-right-style: solid;">Dynamic</td> <td style="border-right-style: solid;">Dynamic</td> <td>Dynamic</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">Drop Only</td> <td style="border-right-style: solid;">Dynamic</td> <td style="border-right-style: solid;">Dynamic</td> <td>Dynamic</td> </tr> </table> </dd> 
 
<dd>The value <b>XmDRAG_NONE</b> does not appear in the matrix. When specified for either the initiator or receiver side, <b>XmDRAG_NONE</b> implies that drag and drop transactions are not supported. A value of <b>XmDRAG_DROP_ONLY</b> (Drop Only) results when an initiator and receiver cannot compromise protocol styles, that is, one client requires dynamic mode while the other can only support preregister mode, or if either explicitly has specified <b>XmDRAG_DROP_ONLY</b>.</dd> 
<dt><b>XmNdragStartCallback</b></dt> 
<dd>Specifies the list of callbacks that are invoked when the <b>XmDragStart</b> function is called. The type of structure whose address is passed to this callback is <b>XmDragStartCallbackStruct</b>. The callback reason is <b>XmCR_DRAG_START</b>.</dd> 
<dt><b>XmNenableBtn1Transfer</b></dt> 
<dd>Specifies if selection and transfer actions are integrated on Btn1 and extend actions are activated on Btn2. This resource can take the following values:</dd>
</dl> <dl> 
<dt><b>XmOFF</b></dt> 
<dd>Disables integration and selection activation on Btn1.</dd> 
<dt><b>XmBUTTON2_TRANSFER</b></dt> 
<dd>Enables integration and selection activation on Btn1 and transfer on Btn2.</dd> 
<dt><b>XmBUTTON2_ADJUST</b></dt> 
<dd>Enables integration and selection activation on Btn1 and adjust on Btn2.</dd>
</dl> <dl> 
 
<dd>This resource affects the actions of Text, TextField, List, and Container.</dd> 
<dt><b>XmNenableButtonTab</b></dt> 
<dd>Specifies if the action for the <b>&lt;Tab&gt;</b> key (<b>KNextField</b> and <b>KPrevField</b> actions) is to be modified. A value of True modifies the key to move as an arrow key until the boundary of a tab group is reached. Then, at the boundary of the tab group, <b>KNextField</b> and <b>KPrevField</b> will move to the next or previous tab group, respectively. A value of False does not cause modification.</dd> 
<dt><b>XmNenableDragIcon</b></dt> 
<dd>Specifies which set of icons are to be used for system default cursors during drag and drop operations. A value of False specifies that earlier versions of Motif release icons are used, a value of True specifies that alternate icons are used. This resource affects both the 16x16 and the 32x32 icons that the system defaults for each of the Screen objects associated with this display.</dd> 
<dt><b>XmNenableEtchedInMenu</b></dt> 
<dd>Specifies the shadowing of the button widgets and gadgets in menus when the control is activated. A value of True causes the selected menu to be drawn with the shadow etched in; this shadow style is consistent with the selected appearance of other button widgets outside of menus. A value of False causes the selected menu to be draw with the shadow etched out. This resource affects the actions of PushButton, ToggleButton, and CascadeButton widgets and gadgets when they are children of Menu.</dd> 
 
<dd>When this resource is set, the background of a button in a menu uses the <b>XmNselectColor</b> (derived from the <b>XmNselectPixel</b>) when armed as a default. A <b>PushButton</b> uses the <b>XmNarmColor</b> if it is defined. A <b>ToggleButton</b> uses the <b>XmNselectColor</b> if <b>XmNindicatorOn</b> is <b>False</b> and <b>XmNfillOnSelect</b> is <b>True</b>.</dd> 
<dt><b>XmNenableToggleColor</b></dt> 
<dd>Specifies how to determine the default value of the <b>XmNselectColor</b> resource of ToggleButton and ToggleButtonGadget. A value of True causes the default value of <b>XmNselectColor</b> to be set to the value of <b>XmNhighlightColor</b>. A value of False causes the default value of <b>XmNselectColor</b> to be set to the value of <b>XmNbackground</b>. This resource only affects the appearance of ToggleButton widgets and gadgets that are in <b>XmONE_OF_MANY</b> or <b>XmONE_OF_MANY_ROUND</b> mode. In addition, <b>XmNenableToggleColor</b> only influences the default value of <b>XmNselectColor</b>. That is, if the user or application sets a value for <b>XmNselectColor</b>, then <b>XmNenableToggleColor</b> is ignored.</dd> 
<dt><b>XmNenableToggleVisual</b></dt> 
<dd>Specifies the visual appearance of the ToggleButton widget and/or gadget. This resource affects the default value of the ToggleButton[Gadget] <b>XmNindicatorType</b> and <b>XmNindicatorOn</b> resources. When the ToggleButton is in a RadioBox, a value of True causes the <b>XmONE_OF_MANY_ROUND</b> (a shadowed circle) to be the default. Otherwise, when this resource is True, the ToggleButton <b>XmNindicatorOn</b> resource causes a default of <b>XmN_OF_MANY</b>, which will be a shadowed square with a check mark (check box).</dd> 
 
<dd>A value of False causes the following:</dd>
</dl> <dl> 
<dt><b>XmONE_OF_MANY</b></dt> 
<dd>Is a shadowed diamond.</dd> 
<dt><b>XmN_OF_MANY</b></dt> 
<dd>Is a shadowed square.</dd>
</dl> <dl> 
<dt><b>XmNenableUnselectableDrag</b></dt> 
<dd>Specifies whether or not it is possible to drag from Label and Scale. A value of True enables the drag; a value of False disables it.</dd> 
<dt><b>XmNenableWarp</b></dt> 
<dd>Specifies if an application is allowed to warp the pointer from the user. A value of True enables warping, a value of False does not.</dd> 
<dt><b>XmNmotifVersion</b></dt> 
<dd>Specifies the current version of Motif that the current implementation is supposed to behave like. By default, this resource gets its value from release values in <b>Xm.h</b>.</dd> 
<dt><b>XmNnoFontCallback</b></dt> 
<dd>This callback is called whenever a rendition attempts to load a font or fontset and fails. This can happen on creation if the font is specified as <b>XmLOAD_IMMEDIATE</b> or when an attempt is made to render an <b>XmString</b> using a font specified as <b>XmLOAD_DEFERRED</b>. An application can have this callback attempt to remedy this problem by calling <b>XmRenditionUpdate</b> on the input rendition to provide a font for the widget to use. This may be done by either providing an an alternative font name to be loaded using the <b>XmNfontName</b> and <b>XmNfontType</b> resources or with an already loaded font using the <b>XmNfont</b> resource. The callback reason is <b>XmCR_NO_FONT</b>. This callback uses the <b>XmDisplayCallbackStruct</b> structure.</dd> 
<dt><b>XmNnoRenditionCallback</b></dt> 
<dd>This callback is called whenever an attempt is made to render a segment with a <b>RENDITION</b> tag which does not match any renditions in a given render table. The callback reason is <b>XmCR_NO_RENDITION</b>. This callback uses the <b>XmDisplayCallbackStruct</b> structure.</dd> 
 
<dd>An application can have this callback attempt to remedy this problem by creating a new rendition with the given tag and adding it to <b>render_table</b>.</dd> 
 
<dd>The <b>XmNnoRenditionCallback</b> should deallocate the render table passed in in the <b>render_table</b> field of the callback structure. Note that the table will automatically be deallocated if the <b>XmRenderTableAddRenditions</b> function is called on it. The callback should NOT deallocate the modified render table that is passed back to Motif in the <b>render_table</b> field. If the application wishes to manipulate this render table further, it should make a copy with the <b>XmRenderTableCopy</b> function before returning from the callback.</dd> 
<dt><b>XmNuserData</b></dt> 
<dd>Specifies a client data pointer for applications. An internally unused resource.</dd>
</dl> <h3>Inherited Resources</h3>
<p>All of the superclass resources inherited by XmDisplay are designated N/A (not applicable).</p> <h3>Callback Information</h3>
<p>A pointer to the following structure is passed to the <b>XmNdragStartCallback</b> callback:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent  *<i>event</i>;
        Widget <i>timeStamp</i>;
        Boolean <i>doit</i>;
}XmDragStartCallbackStruct;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback</dd> 
<dt><i>widget</i></dt> 
<dd>Indicates the ID of the widget from which the drag was initiated.</dd> 
<dt><i>doit</i></dt> 
<dd>Is an IN/OUT member that allows the callback to determine whether to continue with the drag or cancel. Setting <i>doit</i> to False will cancel the drag. The default value is NULL.</dd>
</dl>
<p>A pointer to the following structure is passed to the <b>XmNnoFontCallback</b> and <b>XmNnoRenditionCallback</b> callbacks:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent *<i>event</i>;
        XmRendition <i>rendition</i>;
        char *<i>font_name</i>;
        XmRenderTable <i>render_table</i>;
        XmStringTag <i>tag</i>;
}XmDisplayCallbackStruct;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked.</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback. It can be NULL.</dd> 
<dt><i>rendition</i></dt> 
<dd>Specifies the rendition with the missing font.</dd> 
<dt><i>font_name</i></dt> 
<dd>Specifies the name of the font or font set which could not be loaded.</dd> 
<dt><b>render_table</b></dt> 
<dd>Specifies the render table with the missing rendition.</dd> 
<dt><i>tag</i></dt> 
<dd>Specifies the tag of the missing rendition.</dd>
</dl>
<p>The following table describes the reasons for which the individual callback structure fields are valid.</p>
<table style="border-style: solid;"> <tr> <td style="border-right-style: solid;"><b>Reason</b></td> <td><b>Valid Fields</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmCR_NO_FONT</td> <td><i>rendition, font_name</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmCR_NO_RENDITION</td> <td><i>render_table, tag</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-applicationshell/">ApplicationShell</a></b>(3), <b><a href="/docs/linux/man/3-composite/">Composite</a></b>(3), <b><a href="/docs/linux/man/3-core/">Core</a></b>(3), <b><a href="/docs/linux/man/3-toplevelshell/">TopLevelShell</a></b>(3), <b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3), <b><a href="/docs/linux/man/3-wmshell/">WMShell</a></b>(3), <b><a href="/docs/linux/man/3-xmgetxmdisplay/">XmGetXmDisplay</a></b>(3), and <b><a href="/docs/linux/man/3-xmscreen/">XmScreen</a></b>(3).</p>
