---
title: "Feel(7)"
name: "feel"
section: "7"
letter: "f"
url: "/docs/linux/man/7-feel/"
description: "Feel – AfterStep feel configuration"
---

<p><b>Feel</b> - AfterStep feel configuration</p>

 <h2>CONFIGURATION OPTIONS</h2>
<dl> 
<dt>AnimateDeskChange</dt> 
<dd> <p>That setting requests nice animation to be drawn over the desktop, during desktop switching.Comment it out to speed up desktop switching.</p>   </dd> 
<dt>AppsBackingStore</dt> 
<dd> <p>Specifies that app windows should request backing store. X-terminals and low memory systems should avoid this as redrawing will be quicker than pulling the saved image from swap space. Backing store will always be faster than redraw on machines that have enough memory. This causes non-ICCCM compliance.</p>   </dd> 
<dt>AutoFocus</dt> 
<dd> <p>Do not use. Obsolete.</p>   </dd> 
<dt>AutoRaise <i>delay</i> </dt> 
<dd> <p>Specifies the delay in milliseconds of focus a window must attain before being raised.</p>   </dd> 
<dt>AutoReverse <i>0|1|2</i> </dt> 
<dd> <p>Specifies the window Warping (also called alt-tabbing) style. 0 (the default) causes switching among windows in one direction. 1 causes a closed loop switching - #1-&gt;#2-&gt;#3-&gt;#4 then #4-&gt;#3-&gt;#2-&gt;#1. 2 causes an open loop switching - #1-&gt;#2-&gt;#3-&gt;#4 then #4-&gt;#1-&gt;#2-&gt;#3 etc.</p>   </dd> 
<dt>AutoTabThroughDesks</dt> 
<dd> <p>In conjunction with AutoReverse, this will Warp (alt-tab) through windows on all desks.</p>   </dd> 
<dt>BackingStore</dt> 
<dd> <p>Specifies that decorations should request backing store. Refer to AppsBackingStore for further details.</p>   </dd> 
<dt>CenterOnCirculate</dt> 
<dd> <p>Specifies that when Warping (alt-tabbing), the desktop page containing the window to which the pointer is moving will be automatically selected and afterstep will attempt to center the target window in the desktop viewport, rather than just flipping to the desktop the window resides in.</p>   </dd> 
<dt>CirculateSkipIcons</dt> 
<dd> <p>Specifies that all icons should be skipped when Warping (alt- tabbing) between windows.</p>   </dd> 
<dt>ClickTime</dt> 
<dd> <p>Specifies that afterstep should consider two mouse clicks made within delay milliseconds to be a double mouse click, and not two single mouse clicks. The default delay is 150 milliseconds.</p>   </dd> 
<dt>ClickToFocus</dt> 
<dd> <p>Specifies that the keyboard input (aka focus) stays with one window until a new window's TitleBar is clicked on, or gains focus through Warping or de-iconification.</p> <p>AfterStep will not switch focus following mouse pointer, but instead will switch it when window is explicitly clicked. This is the same as before. The only difference is that AfterStep will not Raise window automagically, unless some other settings are set. Possible way to Raise window on focusing include:</p> <p>- set AutoRaise 0 in feel file ( delay of 0 )</p> <p>- bind mouse clicks to Raise or RaiseLower function in feel file.</p> <p>- set ClickToRaise flag in feel file.</p>   </dd> 
<dt>ClickToRaise</dt> 
<dd> <p>Specifies that windows should be raised when a button is clicked in the titlebar, handle (low bar), or application area. buttons specifies the list of buttons which triggers this function. In AutoRaise mode this will simply raise the window if the click is before the delay specified in AutoRaise. In ClickToFocus mode, this will raise the window and give it focus.</p>   </dd> 
<dt>CoverAnimationSteps <i>steps count</i> </dt> 
<dd> <p>CoverAnimationSteps is the number of animation steps to take while removing blue-tinted cover window.</p>   </dd> 
<dt>CoverAnimationType <i>type</i> </dt> 
<dd> <p>CoverAnimationType determines what type of animation to use while removing blue-tinted desktop cover - use values from 0 to 13.</p>   </dd> 
<dt>Cursor <i>cursor_number cursor_type</i> </dt> 
<dd> <p>Specifies the <i>cursor_type</i> for the given <i>cursor_number</i> . Valid <i>cursor_numbers</i> are 0 though 10 and listed in all the shipped <i>feel.name</i> files. The <i>cursor_types</i> are listed in the /usr/include/X11/cursorfont.h file.</p>   </dd> 
<dt>CustomCursor <i>path</i> </dt> 
<dd> <p>Adds a custom cursor from the search paths. AfterStep searches the following paths in addition to the system Xorg/Xfree paths: ~/.afterstep/desktop/cursors/ and $SHAREDIR/afterstep/desktop/cursors/.</p> <p>Note: under Xorg, this is probably depreciated. Current Xorg uses the Xcursor library to load cursor data from a single file.</p>   </dd> 
<dt>DecorateTransients</dt> 
<dd> <p>Specifies that transient windows (pop-up dialog boxes), which are normally not decorated, should be given the usual title and low bars. Note: some pop-up windows and menus are not managed by the window manager, so do not get these decorations.</p>   </dd> 
<dt>DefaultWindowBox <i>&quot;windowbox_name&quot;</i> </dt> 
<dd> <p>Window boxes are processed in order they were listed in config. If suitable windowbox could not be found for the window in the database file - then windowbox named in DefaultWindowBox will be forced.</p>   </dd> 
<dt>DeskAnimationSteps <i>steps</i> </dt> 
<dd> <p>Specifies how many animation steps should be rendered while switching desktops/removing blue cover. Reduce that number to speedup animation.</p>   </dd> 
<dt>DeskAnimationType <i>value</i> </dt> 
<dd> <p>This requests particular type of animation to be rendered while switching desktops. Available values are in range of 0 to 12.</p>   </dd> 
<dt>DontMoveOff</dt> 
<dd> <p>Specifies that windows should not be moved off or initially placed off of the desktop. A few programs will not work cor- rectly if you use this option. This only keeps windows from being completely lost off the edge of the desktop. It insists on keeping 16 pixels on the desktop, but does not attempt to keep the entire window on the desk.</p>   </dd> 
<dt>DontRestoreFocus</dt> 
<dd> <p>Will not restore focus to the recently focused application wile switching desktops.</p>   </dd> 
<dt>EdgeResistance <i>delay pixels</i> </dt> 
<dd> <p>Specifies how hard it should be to change views within a desktop by moving the mouse over the edge of the screen, and how hard it hould be to move a window over the edge of a screen.</p> <p>The delay in milliseconds, defines how long the pointer must spend at the screen edge before that view becomes current. This is useful in conjunction with EdgeScroll 100 100, so the views don't get switched accidently.</p> <p>The pixels defines how far over the edge a window must &quot;appear&quot; to move before it actually moves partially off the screen.</p> <p>Note that with EdgeScroll 0 0, it is still possible to move or resize windows across the edge of the current screen. By setting the pixels parameter of EdgeResistance to 10000, this type of motion is impossible. However, with EdgeResistances less than 10000, but greater than 0, moving over pages becomes difficult but not impossible.</p>   </dd> 
<dt>EdgeScroll <i>horizontal vertical</i> </dt> 
<dd> <p>Specifies the percentage of a page to scroll when the cursor hits the edge of a page. Setting EdgeScroll to 0 0 will disable scrolling. Setting this option to 100 100 will scroll whole pages. Set to 1000 1000, scrolling will wrap around at the edge of the desktop. Both horizontal and vertical should be positive numbers.</p>   </dd> 
<dt>FollowTitleChanges</dt> 
<dd> <p>That will force AfterStep to reread and merge all the hints and settings from the database files, whenever window changes either its name or icon name.</p>   </dd> 
<dt>Function</dt> 
<dd> <p>Specifies a complex function definition and is covered in the built-in command/function.</p> <p>See Also: AS Function for further details.</p>   </dd> 
<dt>IconTitle</dt> 
<dd> <p>Specifies that a title should be displayed under an iconified app. The colors used are the ForeColor and BackColor of the ButtonTitleFocus in the look.name file. Note: less space is left for the app's icon, so it will be resized acordingly. Only a portion of the icon title will be displayed until the icon gains focus, and then the title &quot;box&quot; will expand to reveal the window's entire name.</p>   </dd> 
<dt> <i>KeepIconWindows</i> </dt> 
<dd> <p>Specifies that applications should be allowed to specify their own icon windows.</p>   </dd> 
<dt>Key <i>keyname</i> <i>context</i> <i>modifier</i> <i>Command</i> </dt> 
<dd> <p>Specifies a key-stroke binding definition, similar to <i>Mouse</i> . <i>keyname</i> is the keyboard key name. Valid <i>keyname</i> 's are found in the /usr/X11/include/X11/keysymdef.h file and are specified here without the leading &quot;XK_&quot;. The <i>context</i> describes where the mouse is resting when the <i>keyname</i> is pressed and can be any combination of the following: R = Root window (main background) F = Window Frame (the BottomBar handle corners) S = Window TitleBar or BottomBar I = Iconified Button (minimized window icon) T = Window TitleBar W = Application Window A = Any of the above except for TitleButtons 1-10 = TitleButton number of the TitleBar [ not very useful here ] <br/> <i>modifier</i> is the key-stroke combination associated with the <i>context</i> entry, to issue the <i>Command</i> . Valid <i>modifier</i> 's are:</p> <p> <br/> <br/> N = No modifiers <br/> C = Control <br/> S = Shift <br/> M = Meta <br/> A = Any modifier</p> <p> <br/> <i>Command</i> can be any <b>afterstep</b> <i>Built-in</i> command/ function, <i>Popup</i> or user defined <i>Function</i> .</p> <p>See Also: AS Function for further details.</p>      </dd> 
<dt>MenusHigh</dt> 
<dd> <p>Specifies that any pop-up menu's submenu should appear at the top of the parent menu instead of starting at the point in the parent window where the submenu item lies.</p>   </dd> 
<dt>Mouse <i>button</i> <i>context</i> <i>modifier</i> <i>Command</i> </dt> 
<dd> <p>Specifies a mouse binding definition. <i>button</i> is the mouse button number [0, 1, 2, or 3]. If <i>button</i> is zero, then any mouse button invoked issues the <i>Command</i> . <i>context</i> describes where the mouse click occurred and can be any combination of the following:</p> <p> <br/> <br/> R = Root window (main background) <br/> F = Window Frame (the BottomBar handle corners) <br/> S = Window TitleBar or BottomBar <br/> I = Iconified Button (minimized window icon) <br/> T = Window TitleBar <br/> W = Application Window <br/> A = Any of the above except for TitleButtons 1-10 = TitleButton number of the TitleBar, corresponds to the <br/> entry in the <i>look.name</i> file</p> <p>The action to be taken by the defined TitleButton is defined in the <i>feel.name</i> file. Defining a TitleButton without having a corresponding entry in the <i>feel.name</i> file will cause the TitleButton icon to be displayed, but not react when pressed.</p> <p> <br/> <i>modifier</i> is the key-stroke combination associated with the <i>context</i> entry, to issue the <i>Command</i> . Valid <i>modifier</i> 's are:</p> <p> <br/> <br/> N = No modifiers <br/> C = Control <br/> S = Shift <br/> M = Meta <br/> A = Any modifier</p> <p> <br/> <i>Command</i> can be any <b>afterstep</b> <i>Built-in</i> command/ function, <i>Popup</i> or user defined <i>Function</i> .</p> <p>See Also: AS Function for further details.</p>   </dd> 
<dt>NoPPosition</dt> 
<dd> <p>Species that afterstep should ignore the PPosition field when placing new windows, in other words, windows can't choose where to place themselves. Adherence to the PPosition field is required for some applications.</p>   </dd> 
<dt>NoSnapKey <i>key</i> </dt> 
<dd> <p>AfterStep now has a feature that &quot;snaps&quot; windows to different desktop features, such as edges of other windows and edge of the screen. To disable it temorarily you can press and hold Shift key. Use this setting to request different modifier key instead of Shift.</p>   </dd> 
<dt>OpaqueMove <i>%</i> </dt> 
<dd> <p>Specifies the maximum size window where opaque window movement should be used. % is percent of the total screen area. Set to 0, all windows will be moved using the traditional rubber-band outline. Set to 100, all windows will be move as solid windows. The default is 5 which allows small windows to be moved in an opaque manner, but large windows to be moved as rubber-bands. Using this option with large values can slow down video response on slower systems.</p>   </dd> 
<dt>OpaqueResize <i>%</i> </dt> 
<dd> <p>Specifies the maximum size window where opaque resizing should be used. % is percent of the total screen area. Set to 0, all windows will be resized using the traditional rubber-band out- line. Set to 100, all windows will be resized as solid windows. The default is 5 which allows small windows to be resized in an opaque manner, but large windows to be resized as rubber-bands. Using this option with large values can slow down video response on slower systems.</p>   </dd> 
<dt>PagingDefault <i>0|1</i> </dt> 
<dd> <p>Specifies if Paging should be enabled (1) or disabled (0). Paging is set to enabled by default.</p>   </dd> 
<dt>PersistentMenus</dt> 
<dd> <p>Right now if you try to open a menu when its already opened - that will cause menu to close. To disable this behaviour and instead pop-up a menu again - use this setting.</p>   </dd> 
<dt>Popup</dt> 
<dd> <p>Specifies a menu popup definition and is covered in the built-in command/function.</p> <p>See Also: AS Function for further details.</p>   </dd> 
<dt>RandomPlacement</dt> 
<dd> <p>Specifies that windows which would normally require user inter- vention for placement be automagically placed in ever-so- slightly random locations.</p>   </dd> 
<dt>RecentSubmenuItems <i>number_of_items</i> </dt> 
<dd> <p>Defines maximum number of recently used submenu items to be listed under menu item. Set to 0 to disable feature. Default is 4.</p>   </dd> 
<dt>SaveUnders</dt> 
<dd> <p>Specifies that afterstep frames should request saveunders. This will cause afterstep to save those portions of windows that are not visible to system memory. This can significantly improve the performance during opaque moves, but it causes a significant increase in memory usage. This can also cause garbled display with some applications.</p>   </dd> 
<dt>ScreenEdgeAttraction <i>distance</i> </dt> 
<dd> <p>Defines distance from which window will be attracted to the screen edge, while being interactively moved/resized.</p>   </dd> 
<dt>ShadeAnimationSteps <i>steps</i> </dt> 
<dd> <p>Defines how many steps to use to render animation when window gets shaded/unshaded.</p>   </dd> 
<dt>ShadeAnimationSteps <i>steps</i> </dt> 
<dd> <p>Defines how many steps to use to render animation when window gets shaded/unshaded.</p>   </dd> 
<dt>SloppyFocus</dt> 
<dd> <p>Specifies that windows retain focus until the mouse moves to another window, or Warping causes another window to gain focus.</p> <p>SloppyFocus has no effect if ClickToFocus is also specified.</p>   </dd> 
<dt>SmartPlacement</dt> 
<dd> <p>Specifies that windows be placed in areas that no other windows occupy, otherwise user intervention becomes required for placement. Have fun, try specifying both. :-)</p>   </dd> 
<dt>StickyIcons</dt> 
<dd> <p>Specifies that icons should stick to the screen's glass and fol- low it from desk/view to desk/view.</p>   </dd> 
<dt>StubbornIconPlacement</dt> 
<dd> <p>Specifies that icons should avoid being hidden behind windows placed over the IconBox by moving themselves around (dancing icons).</p>   </dd> 
<dt>StubbornIcons</dt> 
<dd> <p>Specifies that icons should uniconify to their original desk. By default, icons uniconify to the current desk.</p>   </dd> 
<dt>StubbornPlacement</dt> 
<dd> <p>Specifies that new windows should avoid being placed over icons.</p>   </dd> 
<dt>SuppressIcons</dt> 
<dd> <p>Specifies that no icon should be shown for any window being iconified, similar to NoIcon.</p>    </dd> 
<dt>WinListHideIcons</dt> 
<dd> <p>When set, Icons in internal WindowList ( the window that pops up if you right click on root window) will not be shown.</p>   </dd> 
<dt>WinListSortOrder <i>0/1/2/3</i> </dt> 
<dd> <p>Arranges WinList entries based-on the following qualifiers: 0 - circulations order (default), 1 - Alpha order, 2 - Stacking order (unimplemented), 3 - creation order (unimplemented).</p>   </dd> 
<dt>WindowBox <i>&quot;windowbox_name&quot;</i> </dt> 
<dd> <p>WindowBox defines an area on the screen/virtual desktop into which a window will be placed on startup.</p> <p>See Also: Feel WindowBox definition for further details.</p>   </dd> 
<dt>WindowEdgeAttraction <i>distance</i> </dt> 
<dd> <p>Defines distance from which window will be attracted to the other window's edge, while being interactively moved/resized.</p>   </dd> 
<dt> <i>XorValue value</i> </dt> 
<dd> <p>Specifies the <i>value</i> with which bits are XOR'ed when doing rubber-band window moving or resizing. Setting this value is a trial-and-error process.</p>   </dd> 
<dt> <i>Xzap number</i> </dt> 
<dd> <p>Specifies the horizontal offset of the cursor when warping. This offset is relative to the upper-left corner of the window being warped to.</p>   </dd> 
<dt> <i>Yzap number</i> </dt> 
<dd> <p>Specifies the vertical offset of the cursor when warping. This offset is relative to the upper-left corner of the window being warped to.</p>     </dd>
</dl>
