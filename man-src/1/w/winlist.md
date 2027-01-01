---
title: "WinList(1)"
name: "winlist"
section: "1"
letter: "w"
url: "/docs/linux/man/1-winlist/"
description: "WinList – AfterStep module displaying list of opened windows"
---

<p><b>WinList</b> - AfterStep module displaying list of opened windows</p>

 <h2>CONFIGURATION OPTIONS</h2>
<dl> 
<dt>Action <i>1|2|3|4|5 action</i> </dt> 
<dd> <p>Defines what function should be executed on the window when specific mouse button is clicked over window's button.</p>   </dd> 
<dt>Align <i>Left,Right,Top,Bottom</i> </dt> 
<dd> <p>Sets align of the text label in WinList buttons.</p> <p>See Also: Alignment flags for further details.</p>   </dd> 
<dt>AllowCollides</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>BalloonBorderHilite</dt> 
<dd> <p>Defines the bevel to be drawn around balloons - replaces the BorderWidth setting.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>BalloonCloseDelay <i>number</i> </dt> 
<dd> <p>Determines the delay in ms between when balloon is shown and before it disapears.</p>   </dd> 
<dt>BalloonDelay <i>number</i> </dt> 
<dd> <p>Specifies the period in milliseconds to delay the appearance of the balloon.</p>   </dd> 
<dt>BalloonStyle <i>MyStyle</i> </dt> 
<dd> <p>MyStyle to be used to draw balloon. Note that balloons could be shaped (BackPixmap 125 and 126).</p>   </dd> 
<dt>BalloonTextPaddingX size</dt> 
<dd> <p>width of the border around the text in balloons.</p>   </dd> 
<dt>BalloonTextPaddingY size</dt> 
<dd> <p>height of the border around the text in balloons.</p>   </dd> 
<dt>BalloonXOffset <i>offset</i> </dt> 
<dd> <p>Specifies the horizontal offset (in pixels) to use when displaying balloons.</p>   </dd> 
<dt>BalloonYOffset <i>offset</i> </dt> 
<dd> <p>Specifies the vertical offset (in pixels) to use when displaying balloons.</p>   </dd> 
<dt>Balloons</dt> 
<dd> <p>Turns on the balloon feature. A &quot;balloon&quot; is displayed showing the name of the button the pointer is resting on in the WinList. The balloon background and text are configured with the MyStyle &quot;*WinListBalloon&quot;</p>   </dd> 
<dt>Bevel <i>None,Left,Right,Top, Bottom, NoOutline</i> </dt> 
<dd> <p>Defines 3D bevel of WinList buttons.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>CompositionMethod</dt> 
<dd> <p>Sets composition method to be used to draw WinList buttons. Default is alpha-blending. Valid values are in range 130-145.</p>    </dd> 
<dt>FBevel <i>None,Left,Right,Top, Bottom, NoOutline</i> </dt> 
<dd> <p>Defines 3D bevel of WinList buttons for windows that are in focused state.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>FCompositionMethod</dt> 
<dd> <p>CompositionMethod for WinList buttons representing focused windows.</p>   </dd> 
<dt>FillRowsFirst</dt> 
<dd> <p>Flag, indicating that WinList should should add new row when new button is added, and only if MaxRows or max height is reached - add new column. By Default WinLIst adds columns first.</p>   </dd> 
<dt>FocusedBevel</dt> 
<dd> <p>Style used when defining the Bevel appearance for the active window.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>FocusedStyle <i>&quot;style&quot;</i> </dt> 
<dd> <p>MyStyle to be used for rendering of window buttons for windows thar are in focused state.</p>   </dd> 
<dt>Geometry <i>+x+y</i> </dt> 
<dd> <p>Specifies the location of the WinList window. Note that only position can be specified - size is defined by other parameters and number of buttons.</p>   </dd> 
<dt>HSpacing</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>IconAlign align[,align[,...]]</dt> 
<dd> <p>Alignment of the icon</p> <p>See Also: Look Alignment flags for further details.</p>   </dd> 
<dt>IconLocation location</dt> 
<dd> <p>Determines where icon is placed in relation to text label. Numbers from 1 to 9. On keypad 5 represent the text label, so other numbers represent location of the icon to be the same as location of the key in relation to 5. Say location 6 is to the right of the text label.</p>   </dd> 
<dt>IconSize WxH</dt> 
<dd> <p>Setxs the size icon should be scaled to.</p>   </dd> 
<dt>MaxColWidth <i>width</i> </dt> 
<dd> <p>Maximum width of the column. Older *WinListMaxWidth is still supported for compatibility, but depreciated.</p>   </dd> 
<dt>MaxColumns <i>count</i> </dt> 
<dd> <p>Maximum number of columns in WinList.</p>   </dd> 
<dt>MaxRows <i>count</i> </dt> 
<dd> <p>Maximum number of rows in WinList.</p>   </dd> 
<dt>MaxSize <i>WxH</i> </dt> 
<dd> <p>Maximum size of the WinList. WinList will not grow larger then this size, when number of buttons increase, but instead it will shrink buttons to fit in allowed space. You can set only Width, only Height or both. extra rows/columns could be added when max size is reached in one direction.</p>   </dd> 
<dt>MaxWidth</dt> 
<dd> <p>This is depreciated and just there for compatibility. Please use MaxSize/MinSize instead.</p>   </dd> 
<dt>MinColWidth <i>width</i> </dt> 
<dd> <p>Minimum width of the column</p>   </dd> 
<dt>MinColWidth <i>width</i> </dt> 
<dd> <p>Minimum width of the column</p>   </dd> 
<dt>MinSize <i>WxH</i> </dt> 
<dd> <p>Minimum size of the WinList. WinList will not shrink smaller then this size, when number of buttons is small, but instead it will enlarge buttons to fill extra space. You can set only Width, only Height or both.</p>   </dd> 
<dt>MyStyle</dt> 
<dd> <p>Styles for different WinList properties are called from the file &quot;winlist&quot;, and the associated MyStyle definitions are located in a selected Look file. Fonts, foreground and background colors, gradients, pixmaps, and text styles can be specified for WinList's components.</p> <p>See Also: MyStyle definition for further details.</p>   </dd> 
<dt>NoBalloons</dt> 
<dd> <p>Do not show Balloons in WinList.</p>   </dd> 
<dt>NoCollides</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>NoCollidesSpacing</dt> 
<dd> <p>FIXME: add proper description here.</p>    </dd> 
<dt>SBevel <i>None,Left,Right,Top, Bottom, NoOutline</i> </dt> 
<dd> <p>Defines 3D bevel of WinList buttons for windows that are in sticky state.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>SCompositionMethod</dt> 
<dd> <p>CompositionMethod for WinList buttons representing sticky windows.</p>   </dd> 
<dt>ScaleIconToTextHeight</dt> 
<dd> <p>If set will cause icon to be scaled to the height of the text label.</p>   </dd> 
<dt>ShapeToContents</dt> 
<dd> <p>When Shaped extensions are available - it will cause WinList to have non-rectangular shape to wrap around columns/rows of buttons.</p>   </dd> 
<dt>ShowHints</dt> 
<dd> <p>FIXME: add proper description here.</p> <p>See Also: Balloon Contents flags for further details.</p>   </dd> 
<dt>ShowIcon</dt> 
<dd> <p>Will make WinList show an icon next to the window name.</p>   </dd> 
<dt>Spacing <i>pixels</i> </dt> 
<dd> <p>Based-on the WinList font height, this function adds the specified number of pixels above and below the displayed text. Note that this function will also increase the size of the icon images in WinList.</p>   </dd> 
<dt>StickyBevel</dt> 
<dd> <p>Style used when defining the Bevel appearance for Sticky windows (those windows tagged as Sticky that appear on all views and desktops).</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>StickyStyle <i></i> </dt> 
<dd> <p>MyStyle to be used for rendering of window buttons for windows thar are in sticky state.</p>   </dd> 
<dt>UBevel <i>None,Left,Right,Top, Bottom, NoOutline</i> </dt> 
<dd> <p>Defines 3D bevel of WinList buttons for windows that are in unfocused state.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>UCompositionMethod</dt> 
<dd> <p>CompositionMethod for WinList buttons representing unfocused windows.</p>   </dd> 
<dt>UnfocusedBevel</dt> 
<dd> <p>Style used when defining the Bevel appearance inactive active windows.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>UnfocusedStyle <i>&quot;style&quot;</i> </dt> 
<dd> <p>MyStyle to be used for rendering of window buttons for windows thar are in focused state.</p>   </dd> 
<dt>UrgentStyle</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>UseName <i>0|1|2|3|5</i> </dt> 
<dd> <p>Tells WinList what type of name to use for displaying in WinList label.</p> <p># 0 - Name, 1 - icon, 2 - res_name, 3 - res_class, 5 - display only icon but no text in winlist</p>   </dd> 
<dt>UseSkipList</dt> 
<dd> <p>Obey SkipWinList flags set by applications or database config.</p>   </dd> 
<dt>VSpacing</dt> 
<dd> <p>FIXME: add proper description here.</p>  <p>The <b>WinList</b> module provides a window list made up of buttons, each corresponding to a window that AfterStep is managing. Clicking on the buttons with any of the three mouse buttons will either do a default action or can be user configured by editing the <i>winlist</i> file.</p>    </dd>
</dl>
