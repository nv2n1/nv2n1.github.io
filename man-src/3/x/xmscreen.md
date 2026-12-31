---
title: "xmscreen(3)"
name: "xmscreen"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmscreen/"
description: "XmScreen – The Screen widget class \"XmScreen\" \"widget class\" \"XmScreen\""
---

<p><b>XmScreen</b> – The Screen widget class &quot;XmScreen&quot; &quot;widget class&quot; &quot;XmScreen&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Screen.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The XmScreen object is used by Motif widgets to store information that is specific to a screen. It also allows the toolkit to store certain information on widget hierarchies that would otherwise be unavailable. Each client has one XmScreen object for each screen that it accesses.</p>
<p>An XmScreen object is automatically created when the application creates the first shell on a screen (usually accomplished by a call to <b>XtAppInitialize</b> or <b>XtAppCreateShell</b>). It is not necessary to create an XmScreen object by any other means. An application can use the function <b>XmGetXmScreen</b> to obtain the widget ID of the XmScreen object for a given screen.</p>
<p>An application cannot supply initial values for XmScreen resources as arguments to a call to any function that creates widgets. The application or user can supply initial values in a resource file. After creating the first shell on the screen, the application can use <b>XmGetXmScreen</b> to obtain the widget ID of the XmScreen object and then call <b>XtSetValues</b> to set the XmScreen resources.</p> <h3>Classes</h3>
<p>Screen inherits behavior and resources from <b>Core</b>.</p>
<p>The class pointer is <b>xmScreenClass</b>.</p>
<p>The class name is <b>XmScreen</b>.</p> <h3>New Resources</h3>
<p>The following table defines a set of widget resources used by the programmer to specify data. The programmer can also set the resource values for the inherited classes to set attributes for this widget. To reference a resource by name or by class in an <b>.Xdefaults</b> file, remove the <b>XmN</b> or <b>XmC</b> prefix and use the remaining letters. To specify one of the defined values for a resource in an <b>.Xdefaults</b> file, remove the <b>Xm</b> prefix and use the remaining letters (in either lowercase or uppercase, but include any underscores between words). The codes in the access column indicate if the given resource can be set at creation time (C), set by using <b>XtSetValues</b> (S), retrieved by using <b>XtGetValues</b> (G), or is not applicable (N/A).</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmScreen Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbitmapConversionModel</td> <td style="border-right-style: solid;">XmCBitmapConversionModel</td> <td style="border-right-style: solid;">XtEnum</td> <td style="border-right-style: solid;">XmPIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNcolorAllocationProc</td> <td style="border-right-style: solid;">XmCColorAllocationProc</td> <td style="border-right-style: solid;">XtProc</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNcolorCalculationProc</td> <td style="border-right-style: solid;">XmCColorCalculationProc</td> <td style="border-right-style: solid;">XtProc</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdarkThreshold</td> <td style="border-right-style: solid;">XmCDarkThreshold</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">dynamic</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdefaultCopyCursorIcon</td> <td style="border-right-style: solid;">XmCDefaultCopyCursorIcon</td> <td style="border-right-style: solid;">Widget</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdefaultInvalidCursorIcon</td> <td style="border-right-style: solid;">XmCDefaultInvalidCursorIcon</td> <td style="border-right-style: solid;">Widget</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdefaultLinkCursorIcon</td> <td style="border-right-style: solid;">XmCDefaultLinkCursorIcon</td> <td style="border-right-style: solid;">Widget</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdefaultMoveCursorIcon</td> <td style="border-right-style: solid;">XmCDefaultMoveCursorIcon</td> <td style="border-right-style: solid;">Widget</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdefaultNoneCursorIcon</td> <td style="border-right-style: solid;">XmCDefaultNoneCursorIcon</td> <td style="border-right-style: solid;">Widget</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdefaultSourceCursorIcon</td> <td style="border-right-style: solid;">XmCDefaultSourceCursorIcon</td> <td style="border-right-style: solid;">Widget</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdefaultValidCursorIcon</td> <td style="border-right-style: solid;">XmCDefaultValidCursorIcon</td> <td style="border-right-style: solid;">Widget</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNfont</td> <td style="border-right-style: solid;">XmCFont</td> <td style="border-right-style: solid;">XFontStruct *</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNforegroundThreshold</td> <td style="border-right-style: solid;">XmCForegroundThreshold</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">dynamic</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhorizontalFontUnit</td> <td style="border-right-style: solid;">XmCHorizontalFontUnit</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNinsensitiveStippleBitmap</td> <td style="border-right-style: solid;">XmCinsensitiveStippleBitmap</td> <td style="border-right-style: solid;">Bitmap</td> <td style="border-right-style: solid;">&quot;50_foreground&quot;</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNlightThreshold</td> <td style="border-right-style: solid;">XmCLightThreshold</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">dynamic</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmenuCursor</td> <td style="border-right-style: solid;">XmCCursor</td> <td style="border-right-style: solid;">Cursor</td> <td style="border-right-style: solid;">arrow</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmoveOpaque</td> <td style="border-right-style: solid;">XmCMoveOpaque</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNunpostBehavior</td> <td style="border-right-style: solid;">XmCUnpostBehavior</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmUNPOST_AND_REPLAY</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNuseColorObject</td> <td style="border-right-style: solid;">XmCUseColorObject</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNuserData</td> <td style="border-right-style: solid;">XmCUserData</td> <td style="border-right-style: solid;">XtPointer</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNverticalFontUnit</td> <td style="border-right-style: solid;">XmCVerticalFontUnit</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>
<dl> 
<dt><b>XmNbitmapConversionModel</b></dt> 
<dd>Provides a policy for the conversion of xbm and xpm files to the <b>Pixmap</b> type. This resource takes the following values:</dd>
</dl> <dl> 
<dt><b>XmMATCH_DEPTH</b></dt> 
<dd>From a supplied xbm or xpm file, generates a converted pixmap file having the same depth as the widget.</dd> 
<dt><b>XmDYNAMIC_DEPTH</b></dt> 
<dd>Converts an input xbm file to a <b>Pixmap</b> of depth 1, or converts an input xpm file to a <b>Pixmap</b> having the same depth as the widget.</dd>
</dl> <dl> 
<dt><b>XmNcolorAllocationProc</b></dt> 
<dd>Identifies the procedure to be used for color allocation. Normally, this procedure is an application-defined color allocation procedure. However, if no application-defined color allocation procedure is set, the system uses Motif's predefined color allocation procedure.</dd> 
<dt><b>XmNcolorCalculationProc</b></dt> 
<dd>Identifies the procedure to be used for per-widget color calculation. Normally, this procedure is an application-defined color calculation procedure. However, if no application-defined color calculation procedure is set, the system uses Motif's predefined color calculation procedure.</dd> 
<dt><b>XmNdarkThreshold</b></dt> 
<dd>An integer between 0 (zero) and 100, inclusive, that specifies a level of perceived brightness for a color. If the perceived brightness of the background color is below this level, Motif treats the background as &quot;dark&quot; when computing default shadow and select colors. If this resource is specified for a particular screen, it applies to widgets created on that screen; otherwise it applies to widgets created on all screens. The default value is implementation specific.</dd> 
<dt><b>XmNdefaultCopyCursorIcon</b></dt> 
<dd>Specifies the DragIcon used during a drag operation when the operation is a copy and no other pixmap is specified by the application. If this resource is NULL, a system default icon is used. The system default icon is determined by the Display resource <b>XmNenableDragIcon</b>.</dd> 
<dt><b>XmNdefaultInvalidCursorIcon</b></dt> 
<dd>Specifies the DragIcon used to indicate that the cursor is over an invalid drop site during a drag operation when no other pixmap symbol is specified by the application. If this resource is NULL, a system default icon is used. The system default icon is determined by the Display resource <b>XmNenableDragIcon</b>.</dd> 
<dt><b>XmNdefaultLinkCursorIcon</b></dt> 
<dd>Specifies the DragIcon used during a drag operation when the operation is a link and no other pixmap is specified by the application. If this resource is NULL, a system default icon is used. The system default icon is determined by the Display resource <b>XmNenableDragIcon</b>.</dd> 
<dt><b>XmNdefaultMoveCursorIcon</b></dt> 
<dd>Specifies the DragIcon used during a drag operation when the operation is a move and no other pixmap is specified by the application. If this resource is NULL, a system default icon is used. The system default icon is determined by the Display resource <b>XmNenableDragIcon</b>.</dd> 
<dt><b>XmNdefaultNoneCursorIcon</b></dt> 
<dd>Specifies the DragIcon used to indicate that the cursor is not over a drop site during a drag operation when no other pixmap is specified by the application. If this resource is NULL, a system default icon is used. The system default icon is determined by the Display resource <b>XmNenableDragIcon</b>.</dd> 
<dt><b>XmNdefaultSourceCursorIcon</b></dt> 
<dd>Specifies the depth-1 pixmap used as a cursor when an <b>XmNsourceCursorIcon</b> is not provided by the DragContext, or it is not usable. If this resource is NULL, a system default icon is used. The system default icon is determined by the Display resource <b>XmNenableDragIcon</b>.</dd> 
<dt><b>XmNdefaultValidCursorIcon</b></dt> 
<dd>Specifies the DragIcon used to indicate that the cursor is over a valid drop site during a drag operation when no other pixmap is specified by the application. If this resource is NULL, a system default icon is used. The system default icon is determined by the Display resource <b>XmNenableDragIcon</b>.</dd> 
<dt><b>XmNfont</b></dt> 
<dd>Specifies a font for use in computing values for <b>XmNhorizontalFontUnit</b> and <b>XmNverticalFontUnit</b>. When an application is initialized, this resource can be supplied in a resource file or through the standard command line options <b>-fn</b>, <b>-font</b>, and <b>-xrm</b>. Note that this resource is used only for the calculation of the font unit values. To specify a font to be used to display text, use a widget's render table resource (<b>XmNrenderTable</b>).</dd> 
<dt><b>XmNforegroundThreshold</b></dt> 
<dd>An integer between 0 (zero) and 100, inclusive, that specifies a level of perceived brightness for a color. If the perceived brightness of the background color is equal to or below this level, Motif treats the background as &quot;dark&quot; when computing the default foreground and highlight colors. If the perceived brightness of the background color is above this level, Motif treats the background as &quot;light&quot; when computing the default foreground and highlight colors. When the background is &quot;dark,&quot; the default foreground and highlight is white; when the background is &quot;light,&quot; the default foreground and highlight is black. If this resource is specified for a particular screen, it applies to widgets created on that screen; otherwise, it applies to widgets created on all screens. The default value is implementation specific.</dd> 
<dt><b>XmNhorizontalFontUnit</b></dt> 
<dd>Specifies the horizontal component of the font units used by <b>XmConvertUnits</b>, and is used to interpret the values of geometry resources when the <b>XmNshellUnitType</b> resource of VendorShell or the <b>XmNunitType</b> resource of Gadget, Manager, or Primitive has the value <b>Xm100TH_FONT_UNITS</b>. If no initial value is supplied for this resource, the default is computed from the font specified in <b>XmNfont</b>. If no initial value is supplied for this resource or for <b>XmNfont</b>, the default is 10.</dd> 
 
<dd>If a call to <b>XtSetValues</b> specifies a value for <b>XmNhorizontalFontUnit</b>, this resource is set to that value. If a call to <b>XtSetValues</b> specifies a value for <b>XmNfont</b> but not for <b>XmNhorizontalFontUnit</b>, this resource is set to a value computed from the new <b>XmNfont</b>.</dd> 
 
<dd>A horizontal font unit is derived from a font as follows:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd>If the font has an <b>AVERAGE_WIDTH</b> property, the horizontal font unit is the <b>AVERAGE_WIDTH</b> property divided by 10.</dd> 
<dt> •</dt> 
<dd>If the font has no <b>AVERAGE_WIDTH</b> property but has a <b>QUAD_WIDTH</b> property, the horizontal font unit is the <b>QUAD_WIDTH</b> property.</dd> 
<dt> •</dt> 
<dd>If the font has no <b>AVERAGE_WIDTH</b> or <b>QUAD_WIDTH</b> property, the horizontal font unit is the sum of the font structure's <i>min_bounds.width</i> and <i>max_bounds.width</i> divided by 2.3.</dd>
</dl> <dl> 
<dt><b>XmNinsensitiveStippleBitmap</b></dt> 
<dd>Provides widgets with the bitmap to use when generating the insensitive visual. This bitmap is to be used as the stipple for the rendering of insensitive visuals.</dd> 
<dt><b>XmNlightThreshold</b></dt> 
<dd>An integer between 0 (zero) and 100, inclusive, that specifies a level of perceived brightness for a color. If the perceived brightness of the background color is above this level, Motif treats the background as &quot;light&quot; when computing default shadow and select colors. If this resource is specified for a particular screen, it applies to widgets created on that screen; otherwise, it applies to widgets created on all screens. The default value is implementation specific.</dd> 
<dt><b>XmNmenuCursor</b></dt> 
<dd>Sets a variable that controls the cursor used whenever this application posts a menu. This resource can be specified only once at application startup time, either by placing it within a defaults file or by using the <b>-xrm</b> command line argument. For example:</dd> 
 
<dd><b>myProg -xrm &quot;*menuCursor: arrow&quot;</b></dd> 
 
<dd>The menu cursor can also be selected in the program through the function <b>XmSetMenuCursor</b>. The following list shows acceptable cursor names. If the application does not specify a cursor or if an invalid name is supplied, the default cursor (an arrow pointing up and to the right) is used.</dd>
</dl> <dl> 
<dt><b>X_cursor</b></dt> 
<dd><i>leftbutton</i></dd> 
<dt><i>arrow</i></dt> 
<dd><b>ll_angle</b></dd> 
<dt><b>based_arrow_down</b></dt> 
<dd><b>lr_angle</b></dd> 
<dt><b>based_arrow_up</b></dt> 
<dd><i>man</i></dd> 
<dt><i>boat</i></dt> 
<dd><i>middlebutton</i></dd> 
<dt><i>bogosity</i></dt> 
<dd><i>mouse</i></dd> 
<dt><b>bottom_left_corner</b></dt> 
<dd><i>pencil</i></dd> 
<dt><b>bottom_right_corner</b></dt> 
<dd><i>pirate</i></dd> 
<dt><b>bottom_side</b></dt> 
<dd><i>plus</i></dd> 
<dt><b>bottom_tee</b></dt> 
<dd><b>question_arrow</b></dd> 
<dt><b>box_spiral</b></dt> 
<dd><b>right_ptr</b></dd> 
<dt><b>center_ptr</b></dt> 
<dd><b>right_side</b></dd> 
<dt><i>circle</i></dt> 
<dd><b>right_tee</b></dd> 
<dt><i>clock</i></dt> 
<dd><i>rightbutton</i></dd> 
<dt><b>coffee_mug</b></dt> 
<dd><b>rtl_logo</b></dd> 
<dt><i>cross</i></dt> 
<dd><i>sailboat</i></dd> 
<dt><b>cross_reverse</b></dt> 
<dd><b>sb_down_arrow</b></dd> 
<dt><i>crosshair</i></dt> 
<dd><b>sb_h_double_arrow</b></dd> 
<dt><b>diamond_cross</b></dt> 
<dd><b>sb_left_arrow</b></dd> 
<dt><i>dot</i></dt> 
<dd><b>sb_right_arrow</b></dd> 
<dt><i>dotbox</i></dt> 
<dd><b>sb_up_arrow</b></dd> 
<dt><b>double_arrow</b></dt> 
<dd><b>sb_v_double_arrow</b></dd> 
<dt><b>draft_large</b></dt> 
<dd><i>shuttle</i></dd> 
<dt><b>draft_small</b></dt> 
<dd><i>sizing</i></dd> 
<dt><b>draped_box</b></dt> 
<dd><i>spider</i></dd> 
<dt><i>exchange</i></dt> 
<dd><i>spraycan</i></dd> 
<dt><i>fleur</i></dt> 
<dd><i>star</i></dd> 
<dt><i>gobbler</i></dt> 
<dd><i>target</i></dd> 
<dt><i>gumby</i></dt> 
<dd><i>tcross</i></dd> 
<dt><b>hand1</b></dt> 
<dd><b>top_left_arrow</b></dd> 
<dt><b>hand2</b></dt> 
<dd><b>top_left_corner</b></dd> 
<dt><i>heart</i></dt> 
<dd><b>top_right_corner</b></dd> 
<dt><i>icon</i></dt> 
<dd><b>top_side</b></dd> 
<dt><b>iron_cross</b></dt> 
<dd><b>left_ptr</b></dd> 
<dt><b>left_side</b></dt> 
<dd><b>top_tee</b></dd> 
<dt><b>left_tee</b></dt> 
<dd><i>trek</i></dd> 
<dt><b>ul_angle</b></dt> 
<dd><i>umbrella</i></dd> 
<dt><b>ur_angle</b></dt> 
<dd><i>watch</i></dd> 
<dt><b>xterm</b></dt> 

</dl> <dl> 
<dt><b>XmNmoveOpaque</b></dt> 
<dd>Specifies whether an interactive operation that moves a window, such as tearing off and dragging a tear-off menu or moving a window in MWM, displays an outline of the window or a representation of the window itself during the move. If the value is True, the operation displays a representation of the window during the move. If the value is False, the operation displays an outline of the window.</dd> 
<dt><b>XmNunpostBehavior</b></dt> 
<dd>Specifies the behavior of an active menu posted in traversal mode when a subsequent menu button selection is made outside the posted menu. When the value is <b>XmUNPOST_AND_REPLAY</b>, the resource unposts the menu hierarchy and causes the server to replay the event to the window in which the pointer is located. When the value is <b>XmUNPOST</b>, the resource unposts the hierarchy without replaying the event.</dd> 
<dt><b>XmNuseColorObject</b></dt> 
<dd>Enables and disables the sharing of colors between widgets, and the dynamic changing of colors. A value of False disables this, and a value of True enables it.</dd> 
<dt><b>XmNuserData</b></dt> 
<dd>Allows the application to attach any necessary specific data to the widget. This is an internally unused resource.</dd> 
<dt><b>XmNverticalFontUnit</b></dt> 
<dd>Specifies the vertical component of the font units used by <b>XmConvertUnits</b> and used to interpret the values of geometry resources when the <b>XmNshellUnitType</b> resource of VendorShell or the <b>XmNunitType</b> resource of Gadget, Manager, or Primitive has the value <b>Xm100TH_FONT_UNITS</b>. If no initial value is supplied for this resource, the default is computed from the font specified in <b>XmNfont</b>. If no initial value is supplied for this resource or for <b>XmNfont</b>, the default is 10.</dd> 
 
<dd>If a call to <b>XtSetValues</b> specifies a value for <b>XmNverticalFontUnit</b>, this resource is set to that value. If a call to <b>XtSetValues</b> specifies a value for <b>XmNfont</b> but not for <b>XmNverticalFontUnit</b>, this resource is set to a value computed from the new <b>XmNfont</b>.</dd> 
 
<dd>A vertical font unit is derived from a font as follows:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd>If the font has a <b>PIXEL_SIZE</b> property, the vertical font unit is the <b>PIXEL_SIZE</b> property divided by 1.8.</dd> 
<dt> •</dt> 
<dd>If the font has no <b>PIXEL_SIZE</b> property but has <b>POINT_SIZE</b> and <b>RESOLUTION_Y</b> properties, the vertical font unit is the product of the <b>POINT_SIZE</b> and <b>RESOLUTION_Y</b> properties divided by 1400.</dd> 
<dt> •</dt> 
<dd>If the font has no <b>PIXEL_SIZE</b>, <b>POINT_SIZE</b>, or <b>RESOLUTION_Y</b> properties, the vertical font unit is the sum of the font structure's <i>max_bounds.ascent</i> and <i>max_bounds.descent</i> divided by 2.2.</dd>
</dl> <h3>Inherited Resources</h3>
<p>All of the superclass resources inherited by <b>XmScreen</b> are designated N/A (not applicable).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-core/">Core</a></b>(3), <b><a href="/docs/linux/man/3-xmdisplay/">XmDisplay</a></b>(3), <b><a href="/docs/linux/man/3-xmgetxmscreen/">XmGetXmScreen</a></b>(3), and <b><a href="/docs/linux/man/3-xmsetmenucursor/">XmSetMenuCursor</a></b>(3),</p>
