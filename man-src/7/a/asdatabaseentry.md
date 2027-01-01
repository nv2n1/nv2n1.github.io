---
title: "ASDatabaseEntry(7)"
name: "asdatabaseentry"
section: "7"
letter: "a"
url: "/docs/linux/man/7-asdatabaseentry/"
description: "ASDatabaseEntry – to be used in entry of AfterStep database"
---

<p><b>ASDatabaseEntry</b> - to be used in entry of AfterStep database</p>

 <h2>CONFIGURATION OPTIONS</h2>
<dl> 
<dt> <i>AllowCover</i> </dt> 
<dd> <p>Specifies that other windows should be allowed to cover the app window. Turns off <i>AvoidCover</i> . This is the default setting.</p>   </dd> 
<dt> <i>AvoidCover</i> </dt> 
<dd> <p>Specifies that other windows should not be allowed to cover the app window. Prevents other windows from moving in front of (or behind) the app window. If <i>SmartPlacement</i> is specified in the <i>feel</i> file, windows will not be allowed to automatically place themselves over the app window, if possible. <i>AllowCover</i> turns off <i>AvoidCover</i> . The default is <i>AllowCover</i> .</p>   </dd> 
<dt>BorderWidth <i>width</i> </dt> 
<dd> <p>Specifying this in conjunction with <i>NoHandles</i> , sets the border width of a window to be <i>width</i> . A <i>width</i> of0causes no border. This option has no affect if not used with <i>NoHandles</i> . The default is1implicitly for all windows.</p>   </dd> 
<dt>Button <i>number</i> </dt> 
<dd> <p>Specifying a <i>number</i> to each use of <i>Button</i> will cause that buttons number to be displayed in the title bar. Number should be the same as used in <i>TitleButtons</i> setting. The default is to display all buttons defined in the <i>look.name</i> file if the following conditions are met: there is a valid bitmap or pixmap specified for the button in the <i>look.name</i> file; nd the button has not been forced not to display by the use of Motif WM hints specified by application.</p>   </dd> 
<dt> <i>CirculateHit</i> </dt> 
<dd> <p>Enables window to be switched to using ChangeWindowUp, ChangeWindowDown or Warp (also called alt-tabbing) functions. This is the default implicitly for all windows.</p>   </dd> 
<dt> <i>CirculateSkip</i> </dt> 
<dd> <p>Causes windows to be skipped over when the ChangeWindowUp, ChangeWindowDown or Warp (also called alt-tabbing) functions are invoked. This is disabled by default implicitly for all windows.</p>   </dd> 
<dt>DefaultGeometry <i>WIDTHxHEIGHT+X+Y</i> </dt> 
<dd> <p>This will force AfterStep to replace parts of window initial placement with predefined values. For example :</p> <p>Style &quot;*mozilla*&quot; DefaultGeometry 1024x500</p> <p>will force mozilla windows (or any windows that have &quot;mozilla&quot; in its name ) to have initial size 1024x500.</p> <p>Note that in case of mozilla its useful to define several Styles so that you will get different geometries for different dialog boxes, such as search/download/ etc</p>   </dd> 
<dt> <i>Focus</i> </dt> 
<dd> <p>This will set the window to accept input focus. The is the default for all windows.</p>   </dd> 
<dt>FocusOnMap</dt> 
<dd> <p>Client window will be focused when it is mapped even if it is not directly under mouse pointer.</p>   </dd> 
<dt>FocusStyle [ <i>style</i> ]</dt> 
<dd> <p>Specifies a MyStyle to be used for this window when it has the keyboard focus. If <i>style</i> is unspecified, the default focus style will be used instead (see <i>FWindowStyle</i> , below).</p>   </dd> 
<dt>Frame <i>&quot;frame_name&quot;</i> </dt> 
<dd> <p>Enables &quot;frame_name&quot; to be used for decoration of this window.</p>   </dd> 
<dt>Fullscreen</dt> 
<dd> <p>Makes window Fullscreen on startup.</p>   </dd> 
<dt>HandleWidth <i>width</i> </dt> 
<dd> <p>Specifies the <i>width</i> of the resize handles on the The default <i>width</i> is8pixels.</p>   </dd> 
<dt> <i>Handles</i> </dt> 
<dd> <p>Specifies that the app window will display the &quot;low bar&quot; decoration. This is the default for all windows.</p>   </dd> 
<dt>HonorConfig</dt> 
<dd> <p>Forces AfterStep to honor a client's request to reposition itself after its window has been mapped. This is a dangerous behavior as clients do not have a reliable way of determining the best position for themselves. Window positioning should be left to AfterStep as it knows better. Opposite of IgnoreConfig.</p> <p>See Also: IgnoreConfig.</p>   </dd> 
<dt>HonorExtWMHints</dt> 
<dd> <p>Forces AfterStep to use extended window management hints that the client sets on its windows. These generally include window type (dialog, desktop, menu, etc), window state (minimized, maximized, shaded, etc.), desktop, icon and additional data. Note that these window-type hints cause AfterStep to apply one of its policies, which may result in missing decorations, a non-default layer, and other potential irregularities. The opposite is NoExtWMHints.</p> <p>See Also: NoExtWMHints.</p>   </dd> 
<dt>HonorGnomeHints</dt> 
<dd> <p>Forces AfterStep to use the desktop, layer, and other hints data that a client sets on its window using the old, outdated GNOME window management hints. The opposite is NoGnomeHints.</p> <p>See Also: NoGnomeHints.</p>   </dd> 
<dt>HonorGroupHints</dt> 
<dd> <p>AfterStep will utilize a group hint set on the client's window. This will make AfterStep apply group management policies to all windows of the client. For example: when one window in the group is moved to a different desktop, all other windows will follow. Group members will usually be stacked together and utilize the layer of the member with the highest layer within the given group. Transient windows belonging to one of the members will overlay all of the members. The opposite is NoGroupHints.</p> <p>See Also: NoGroupHints.</p>   </dd> 
<dt>HonorKDEHints</dt> 
<dd> <p>AfterStep will honor KDE specific hints set on the client's window. This is mainly used for status bar-type applications. The opposite is NoKDEHints.</p> <p>See Also: NoKDEHints.</p>   </dd> 
<dt>HonorMotifHints</dt> 
<dd> <p>AfterStep will honor Motif specific hints set on the client's window. This includes any decorations that need to be drawn around it and any functions (minimize/maximize/re-size/move) that it supports. The opposite is NoMotifHints.</p> <p>See Also: NoMotifHints.</p>   </dd> 
<dt>HonorPPosition</dt> 
<dd> <p>Forces AfterStep to use PPosition hint for this window. PPosition hint normally means that application has determined its position due to some of its own configuration settings, and position has not been explicitly requested on the command line. This setting overrides NoPPosition setting in feel file.</p>   </dd> 
<dt>HonorRestack</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>HonorTransientHints</dt> 
<dd> <p>Will force AfterStep to use transient hint, effectively attaching window to its parent( placing it on the same layer , etc. )</p>   </dd> 
<dt>HonorXResources</dt> 
<dd> <p>Forces AfterStep to respect XResources database when it comes to window placement.</p>   </dd> 
<dt> <i>HorizontalTitle</i> </dt> 
<dd> <p>Causes the window titlebar to be placed horizontally on top of the window. This is the implicit default for all windows.</p>   </dd> 
<dt>Icon <i>filename</i> </dt> 
<dd> <p>Specifies the [filename] to use when iconified, overriding any icon the app itself might provide. <i>NoIcon</i> turns this off. The default is to use the app's supplied icon or the icon specified with the WM_NAME of &quot;Unknown&quot; or &quot;*&quot;.</p>   </dd> 
<dt> <i>IconTitle</i> </dt> 
<dd> <p>Specifies that a title should be displayed under an iconified app. The colors used are the <i>ForeColor</i> and <i>BackColor</i> of the <i>ButtonTitleFocus</i> in the <i>look.name</i> file. Note: less space is left for the app's icon, so it will be resized acordingly. Only a portion of the icon title will be displayed until the icon gains focus, and then the title &quot;box&quot; will expand to reveal the window's entire name.</p>   </dd> 
<dt>IgnoreConfig</dt> 
<dd> <p>AfterStep will ignore a client's attempts to reposition its window after it has been mapped on the screen. Opposite of HonorConfig.</p> <p>See Also: HonorConfig.</p>   </dd> 
<dt>IgnoreRestack</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>Layer <i>layer</i> </dt> 
<dd> <p>Specifies what layer this window should be in. <i>layer</i> may be any integer (positive, negative, or zero). Windows are grouped according to their layer, and may not be moved out of their layer. Windows in higher layers will be above windows in lower layers. By default, windows are placed in layer 0. <i>StaysOnBack</i> corresponds toLayer -1, and <i>StaysOnTop</i> corresponds to <i>Layer 1</i> .</p>   </dd> 
<dt>LongLiving</dt> 
<dd> <p>A window will stay on the screen long enough to allow application of different placement policies, such as AvoidCover. Opposite of ShortLiving.</p> <p>See Also: ShortLiving.</p>   </dd> 
<dt>NoButton <i>number</i> </dt> 
<dd> <p>Specifying a <i>number</i> to each use of <i>NoButton</i> will cause that buttons be hidden from the title bar. Number should be the same as used in <i>TitleButtons</i> setting. The default is to display all buttons defined in the <i>look.name</i> file if the following conditions are met: there is a valid bitmap or pixmap specified for the button in the <i>look.name</i> file; and the button has not been forced not to display by the use of Motif WM hints specified by application.</p>   </dd> 
<dt>NoExtWMHints</dt> 
<dd> <p>AfterStep will not use extended window management hints that the client sets on its windows. Opposite of HonorExtWMHints.</p> <p>See Also: HonorExtWMHints.</p>   </dd> 
<dt> <i>NoFocus</i> </dt> 
<dd> <p>This will set the window to refuse any input focus. <i>Focus</i> will turn this setting off. This is off by default.</p>   </dd> 
<dt>NoFocusOnMap</dt> 
<dd> <p>AfterStep will not yield a focus to the new window being mapped. This prevents things like passwords typed into popped-up IM windows. Opposite of FocusOnMap.</p> <p>See Also: FocusOnMap.</p>   </dd> 
<dt>NoFrame</dt> 
<dd> <p>Disables frame decorations for this window.</p>   </dd> 
<dt>NoFullscreen</dt> 
<dd> <p>Prevents windows from starting up as Fullscreen.</p>   </dd> 
<dt>NoGnomeHints</dt> 
<dd> <p>Causes AfterStep to disregard layer properties and several obsolete properties for a window. Opposite of HonorGnomeHints.</p> <p>See Also: HonorGnomeHints.</p>   </dd> 
<dt>NoGroupHints</dt> 
<dd> <p>AfterStep will not utilize a group hint set on the client's window. Opposite of HonorGroupHints.</p> <p>See Also: HonorGroupHints.</p>   </dd> 
<dt> <i>NoHandles</i> </dt> 
<dd> <p>Specifies that the app window will not display the &quot;low bar&quot; decoration. This also removes the ability to resize windows with the resize handles on the &quot;low bar&quot; ends. The default is <i>Handles</i> implicitly for all windows.</p>   </dd> 
<dt> <i>NoIcon</i> </dt> 
<dd> <p>Disables icon from being visible when window is iconifyed. That causes window to simply disappear when the app is iconified. Refer to the EXAMPLES below for a method to make all icons disappear.</p>   </dd> 
<dt>NoIconTitle</dt> 
<dd> <p>Specifies that no title should be displayed under an iconified app.</p>   </dd> 
<dt>NoKDEHints</dt> 
<dd> <p>AfterStep will not honor KDE specific hints set on the client's window. Opposite of HonorKDEHints.</p> <p>See Also: HonorKDEHints.</p>   </dd> 
<dt>NoMotifHints</dt> 
<dd> <p>Forces AfterStep to disregard Motif decoration and functionality hints.</p>   </dd> 
<dt>NoPPosition</dt> 
<dd> <p>Species that afterstep should ignore the PPosition field for the specified window, in other words, the window can't choose where to place itself. Adherence to the PPosition field is required for some applications.</p>   </dd> 
<dt> <i>NoTitle</i> </dt> 
<dd> <p>Specifies that <b>afterstep</b> should not put a title bar decoration on the app. The is off by default.</p>   </dd> 
<dt>NoTransientHints</dt> 
<dd> <p>Ignore transient hint - window will be treated as an independent window.</p>   </dd> 
<dt>NoXResources</dt> 
<dd> <p>Forces AfterStep to disregard XResources database when it comes to window placement.</p>   </dd> 
<dt>OverrideGravity <i>NorthWest | North | NorthEast | West | Center | East | SouthWest | South | SouthEast | Static</i> </dt> 
<dd> <p>Some applications (notably xv) have been designed without reading widely accepted and used standards such as ICCCM. Gravity value is one of the hints that often get misplaced by applications. As the result may exhibit weird placement behaviour - such as windows moving to the top-left with each resize or file opened. Try specifying StaticGravity for such apps. Also some applications do not set gravity correctly. For example you start an application with geometry +10-10 which means SouthWestGravity and that should fix position of left and bottom sides of the window. But window set its gravity to NorthWestGravity instead and as the result window gets placed further down to the bottom by the size of the framne decorations. In this cases you can specify whatever gravity you want and thus override those stupid apps.</p> <p>See Also: Gravity type specification for further details.</p>     </dd> 
<dt>ShortLiving</dt> 
<dd> <p>ShortLiving windows are always placed automatically and do not affect AvoidCover stuff.</p>   </dd> 
<dt> <i>Slippery</i> </dt> 
<dd> <p>This is the default setting - windows stay on the desktop they were placed on, and do not &quot;follow&quot; viewport, when desk/view changes.</p>   </dd> 
<dt> <i>StartIconic</i> </dt> 
<dd> <p>Causes the app to start and immediately iconify itself to the <i>IconBox</i> . The default is <i>StartNormal</i> implicitly for all windows.</p>   </dd> 
<dt> <i>StartNormal</i> </dt> 
<dd> <p>Disables the effects of <i>StartIconic</i> setting - window will not be iconifyed upon startup. This is the default</p>   </dd> 
<dt> <i>StartsAnyWhere</i> </dt> 
<dd> <p>Upon startup window will be placed onto the current desktop. This is the implicit default setting for all windows.</p>   </dd> 
<dt>StartsOnDesk <i>number</i> </dt> 
<dd> <p>Causes the app window to start on the specified <i>desk</i> number. If <i>SmartPlacement</i> is used in the <i>feel.name</i> file, the window will appear on the specified <i>desk</i> number, but will require interaction to place it; unless it was called with geometry settings. Specific <i>Viewports</i> are also allowed, refer to them below. The default is <i>StartsAnyWhere</i> implicitly for all windows.</p>   </dd> 
<dt> <i>StaysOnBack</i> </dt> 
<dd> <p>Places window in Layer -1, essentially forcing it to go under most other windows. Default Layer is 0.</p> <p> <br/> <i>NOTE: deprecated, use Layer instead.</i></p>   </dd> 
<dt> <i>StaysOnTop</i> | <i>StaysPut</i> | <i>StaysOnBack</i> </dt> 
<dd> <p>Places window in Layer 1, making it go on TOP of most other windows. Default Layer is 0.</p> <p> <br/> <i>NOTE: deprecated, use Layer instead.</i></p>   </dd> 
<dt> <i>StaysPut</i> </dt> 
<dd> <p>Places window in default Layer 0, disabling effects of <i>StaysOnTop</i> , <i>StaysOnBack</i> and <i>Layer</i> .</p> <p> <br/> <i>NOTE: deprecated, use Layer instead.</i></p>   </dd> 
<dt> <i>Sticky</i> </dt> 
<dd> <p>Causes the app window to stick to it's location for each desktop that becomes current, allowing the window to &quot;follow&quot; while changings desks/ views. The default is <i>Slippery</i> implicitly for all windows.</p>   </dd> 
<dt>StickyStyle <i>style</i> </dt> 
<dd> <p>Specifies a MyStyle to be used for this window when it does not have the keyboard focus, and is sticky. If <i>style</i> is unspecified, the default sticky style will be used instead (see <i>SWindowStyle</i> , below).</p>   </dd> 
<dt> <i>Title</i> </dt> 
<dd> <p>Specifies that <b>afterstep</b> should put a title bar decoration on the app. This the default.</p>   </dd> 
<dt>UnfocusStyle <i>style</i> </dt> 
<dd> <p>Specifies a MyStyle to be used for this window when it does not have the keyboard focus, and is not sticky. If <i>style</i> is unspecified, the default unfocus style will be used instead (see <i>UWindowStyle</i> , below).</p>   </dd> 
<dt>UseAnyViewport</dt> 
<dd> <p>AfterStep will treat an application as if it is relative to the desktop origin, when that application specifies its geometry at the time of mapping.</p> <p>See Also: UseCurrentViewport.</p>   </dd> 
<dt>UseCurrentViewport</dt> 
<dd> <p>AfterStep will treat an application as if it is relative to the current viewport's origin, when that application specifies its geometry at the time of mapping.</p> <p>See Also: UseAnyViewport.</p>   </dd> 
<dt> <i>VerticalTitle</i> </dt> 
<dd> <p>Causes the window titlebar to be placed vertically along the left side of the window, instead of horizontally across the top.</p>   </dd> 
<dt>ViewportX <i>number</i> </dt> 
<dd> <p>Specifies the coordinate along the x-axis that <b>afterstep</b> should place a window. This allows opening a window on a particular desk and view. <i>number</i> is measured in pixels and the screen resolution is the outline of a desk's particular boundaries; where it will then place it upon another desk or view. Combined with <i>ViewportY</i> , a window can be given geometry by <b>afterstep</b> and be placed in the desired desktop and view.</p>   </dd> 
<dt>ViewportY <i>number</i> </dt> 
<dd> <p>Specifies the coordinate along the y-axis that <b>afterstep</b> should place a window. This allows opening a window on a particular desk and view. <i>number</i> is measured in pixels and the screen resolution is the outline of a desk's particular boundaries; where it will then place it upon another desk or view. Combined with <i>ViewportX</i> , a window can be given geometry by <b>afterstep</b> and be placed in the desired desktop and view.</p>   </dd> 
<dt>WindowBox <i>&quot;window_box_name&quot;</i> </dt> 
<dd> <p>Requires AfterStep to use the specified WindowBox for placement of this window.</p>   </dd> 
<dt> <i>WindowListHit</i> </dt> 
<dd> <p>Specifies that the app name will be shown on both the internal Window List (default click of mouse buttons 2 &amp; 3 on the root window), and the <i><a href="/docs/linux/man/1-winlist/">WinList</a>(1)</i> module bar. This is the default implicitly for all windows.</p>   </dd> 
<dt> <i>WindowListSkip</i> </dt> 
<dd> <p>Specifies that the app name will be omitted from both the internal Window List (default click of mouse buttons 2 &amp; 3 on the root window), and the <i><a href="/docs/linux/man/1-winlist/">WinList</a>(1)</i> module bar. The default is <i>WindowListHit</i> implicitly for all windows.</p>   </dd> 
<dt>WindowOpacity</dt> 
<dd> <p>FIXME: add proper description here.</p>     </dd>
</dl>
