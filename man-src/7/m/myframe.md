---
title: "MyFrame(7)"
name: "myframe"
section: "7"
letter: "m"
url: "/docs/linux/man/7-myframe/"
description: "MyFrame – defines how AfterStep should construct window's frame"
---

<p><b>MyFrame</b> - defines how AfterStep should construct window's frame</p>

 <h2>CONFIGURATION OPTIONS</h2>
<dl> 
<dt>AllowBorder</dt> 
<dd> <p>Denotes that beveled borders should be drawn around the window frame and titlebar. This is on by default, so this option is only useful in combination with inheriting previously defined window frames.</p> <p>See Also: Inherit MyFrame for details.</p>   </dd> 
<dt>CondenseTitlebar <i>Left|Right|Center</i> </dt> 
<dd> <p>Allows titlebars to be smaller then the size of the window. The parameter defines the Alignment of the whole titlebar.</p> <p>See Also: Alignment flags for further details.</p>   </dd> 
<dt>Corner <i>[ SouthEast | SouthWest | NorthEast | NorthWest ]</i> <i>&quot;pixmap_name&quot;</i> </dt> 
<dd> <p>Specifies the corner of the window frame to be decorated and the pixmap to be used.</p>   </dd> 
<dt>CornerAlign</dt> 
<dd> <p>FIXME: add proper description here.</p> <p>See Also: Alignment flags for further details.</p>   </dd> 
<dt>CornerBevel <i>Bottom|Extra|NoInline|NoOutline|none|Left|Right|Top</i> </dt> 
<dd> <p>Sets the default bevel of a window s frame corners.</p> <p>If you need different bevels for the different window states, use CornerFocusedBevel, CornerUnfocusedBevel, CornerStickyBevel</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>CornerFBevel</dt> 
<dd> <p>Alias for CornerFocusedBevel.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>CornerFocusedBevel <i>Bottom|Extra|NoInline|NoOutline|none|Left|Right|Top</i> </dt> 
<dd> <p>Sets the bevel of the window s frame corners while window is in focused state.</p> <p>If this is not used, values set with CornerBevel will be used.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>CornerSBevel</dt> 
<dd> <p>Alias for CornerStickyBevel.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>CornerSize <i>NorthEast|SouthEast|NorthWest|SouthWest|Any WIDTHxHEIGHT</i> </dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>CornerStickyBevel <i>NorthEast|SouthEast|NorthWest|SouthWest|Any None|[Left,Top,Right,Bottom,Extra,NoOutline]</i> </dt> 
<dd> <p>Sets the bevel of the window s frame corners while window is in sticky state. This overwrites any value set with CornerBevel.</p> <p>If this is not used, values set with CornerBevel will be used.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>CornerUBevel</dt> 
<dd> <p>Alias for CornerUnfocusedBevel.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>CornerUnfocusedBevel <i>Bottom|Extra|NoInline|NoOutline|none|Left|Right|Top</i> </dt> 
<dd> <p>Sets the bevel of the window s frame corners while window is in unfocused state.</p> <p>If this is not used, values set with CornerBevel will be used.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>East <i>&quot;pixmap_name&quot;</i> </dt> 
<dd> <p>Specifies the pixmap to be displayed in the right border of the window frame, if DecorateFrames is set.</p>   </dd> 
<dt>FrameFStyle <i>MyStyle</i> </dt> 
<dd> <p>Alias for FrameFocusedStyle.</p>   </dd> 
<dt>FrameFocusedStyle <i>MyStyle</i> </dt> 
<dd> <p>Defines the MyStyle to apply to the window frame if window is in focused state.</p>   </dd> 
<dt>FrameSStyle <i>MyStyle</i> </dt> 
<dd> <p>Alias for FrameStickyStyle.</p>   </dd> 
<dt>FrameStickyStyle <i>MyStyle</i> </dt> 
<dd> <p>Defines the MyStyle to apply to the window frame if window is in sticky state.</p>   </dd> 
<dt>FrameUStyle <i>MyStyle</i> </dt> 
<dd> <p>Alias for FrameUnfocusedStyle.</p>   </dd> 
<dt>FrameUnfocusedStyle <i>MyStyle</i> </dt> 
<dd> <p>Defines the MyStyle to apply to the window frame if window is in unfocused state.</p>   </dd> 
<dt>Inherit <i>frame_name</i> </dt> 
<dd> <p>Specifies a MyFrame to inherit options from. Options from frame_name will override previously specified options for this frame. Inherit is a good way to save memory and network bandwidth if the same BackPixmap is used for several frames, as the pixmap will only be loaded for the inherited frame.</p>   </dd> 
<dt>InheritDefaults</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>LeftBtnAlign</dt> 
<dd> <p>Defines the alignment of the left buttons in the titlebar.</p> <p>See Also: Look Alignment flags for further details.</p>   </dd> 
<dt>LeftBtnBackAlign</dt> 
<dd> <p>Defines the alignment of the background of the left buttons.</p> <p>See Also: Alignment flags for further details.</p>    </dd> 
<dt>LeftBtnBackground</dt> 
<dd> <p>Defines the background to be used for the left buttons.</p>   </dd> 
<dt>LeftSpacerBackAlign</dt> 
<dd> <p>Defines the alignment of the background of the (by default) leftmost spacer of the titlebar.</p> <p>See Also: Alignment flags for further details.</p>    </dd> 
<dt>LeftSpacerBackground</dt> 
<dd> <p>Defines the background to be used for the (by default) leftmost spacer of the titlebar.</p> <p>See Also: Titlebar Layout for further details.</p>   </dd> 
<dt>LeftTitleSpacerBackAlign</dt> 
<dd> <p>Defines the alignment of the background of the (by default) inner spacer, left of the window title.</p> <p>See Also: Alignment flags for further details.</p>    </dd> 
<dt>LeftTitleSpacerBackground</dt> 
<dd> <p>Defines the background of the (by default) inner spacer, left of the window title.</p>   </dd> 
<dt>LeftTitlebarLayout <i>[Buttons] | [Spacer] | [TitleSpacer]</i> </dt> 
<dd> <p>Defines the order of the elements in the titlebar left of the window title, where default is Spacer - Buttons - TitleSpacer.</p> <p>See Also: Titlebar Layout Flags for further details.</p>   </dd> 
<dt>MyFrame &quot; <i>frame_name</i> &quot;</dt> 
 
<dt> <i>frame_option</i> </dt> 
 
<dt>~MyFrame</dt> 
<dd> <p>Specifies the beginning of a frame definition. The frame can be referred to later by <i>frame_name</i> . <i>~MyFrame</i> ends a frame definition.</p>   </dd> 
<dt>NoBorder</dt> 
<dd> <p>Denotes that beveled borders should not be drawn around the window frame and titlebar.</p>   </dd> 
<dt>NoCorner</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>NoSide</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>North <i>&quot;pixmap_name&quot;</i> </dt> 
<dd> <p>Specifies the pixmap to be displayed in the top border of the window frame, if DecorateFrames is set.</p>   </dd> 
<dt>NorthEast <i>&quot;pixmap_name&quot;</i> </dt> 
<dd> <p>Specifies the pixmap to be displayed in the top right corner of the window frame, if DecorateFrames is set.</p>   </dd> 
<dt>NorthWest <i>&quot;pixmap_name&quot;</i> </dt> 
<dd> <p>Specifies the pixmap to be displayed in the top left corner of the window frame, if DecorateFrames is set.</p>   </dd> 
<dt>RightBtnAlign</dt> 
<dd> <p>Defines the alignment of the right buttons in the titlebar.</p> <p>See Also: Look Alignment flags for further details.</p>   </dd> 
<dt>RightBtnBackAlign</dt> 
<dd> <p>Defines the alignment of the background of the right buttons.</p> <p>See Also: Alignment flags for further details.</p>    </dd> 
<dt>RightBtnBackground</dt> 
<dd> <p>Defines the background to be used for the right buttons.</p>   </dd> 
<dt>RightSpacerBackAlign</dt> 
<dd> <p>Defines the alignment of the background of the (by default) rightmost spacer of the titlebar.</p> <p>See Also: Alignment flags for further details.</p>    </dd> 
<dt>RightSpacerBackground</dt> 
<dd> <p>Defines the background to be used for the (by default) rightmost spacer of the titlebar.</p> <p>See Also: Titlebar Layout for further details.</p>   </dd> 
<dt>RightTitleSpacerBackAlign</dt> 
<dd> <p>Defines the alignment of the background of the (by default) inner spacer, right of the window title.</p> <p>See Also: Alignment flags for further details.</p>    </dd> 
<dt>RightTitleSpacerBackground</dt> 
<dd> <p>Defines the background of the (by default) inner spacer, right of the window title.</p>   </dd> 
<dt>RightTitlebarLayout <i>[Buttons] | [Spacer] | [TitleSpacer]</i> </dt> 
<dd> <p>Defines the order of the elements in the titlebar left of the window title, where default is TitleSpacer, Buttons, Spacer.</p> <p>See Also: Titlebar Layout Flags for further details.</p>   </dd> 
<dt>Side <i>[ South | North | East | West ]</i> <i>&quot;pixmap_name&quot;</i> </dt> 
<dd> <p>Specifies the side of the window frame to be decorated and the pixmap to be used.</p>   </dd> 
<dt>SideAlign</dt> 
<dd> <p>FIXME: add proper description here.</p> <p>See Also: Alignment flags for further details.</p>   </dd> 
<dt>SideBevel <i>Bottom|Extra|NoInline|NoOutline|none|Left|Right|Top</i> </dt> 
<dd> <p>Sets the default bevel of a window s frame sides.</p> <p>If you need different bevels for the different window states, use SideFocusedBevel, SideUnfocusedBevel, SideStickyBevel</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>SideFBevel</dt> 
<dd> <p>Alias for SideFocusedBevel.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>SideFocusedBevel <i>Bottom|Extra|NoInline|NoOutline|none|Left|Right|Top</i> </dt> 
<dd> <p>Sets the bevel of the window s frame sides while window is in focused state.</p> <p>If this is not used, values set with SideBevel will be used.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>SideSBevel</dt> 
<dd> <p>Alias for SideStickyBevel.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>SideSize</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>SideSlicing</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>SideStickyBevel <i>Bottom|Extra|NoInline|NoOutline|none|Left|Right|Top</i> </dt> 
<dd> <p>Sets the bevel of the window s frame sides while window is in sticky state.</p> <p>If this is not used, values set with SideBevel will be used.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>SideUBevel</dt> 
<dd> <p>Alias for SideUnfocusedBevel.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>SideUnfocusedBevel <i>Bottom|Extra|NoInline|NoOutline|none|Left|Right|Top</i> </dt> 
<dd> <p>Sets the bevel of the window s frame sides while window is in unfocused state.</p> <p>If this is not used, values set with SideBevel will be used.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>South <i>&quot;pixmap_name&quot;</i> </dt> 
<dd> <p>Specifies the pixmap to be displayed in the bottom border of the window frame, if DecorateFrames is set.</p>   </dd> 
<dt>SouthEast <i>&quot;pixmap_name&quot;</i> </dt> 
<dd> <p>Specifies the pixmap to be displayed in the bottom right corner of the window frame, if DecorateFrames is set.</p>   </dd> 
<dt>SouthWest <i>&quot;pixmap_name&quot;</i> </dt> 
<dd> <p>Specifies the pixmap to be displayed in the bottom left corner of the window frame, if DecorateFrames is set.</p>   </dd> 
<dt>TitleAlign</dt> 
<dd> <p>FIXME: add proper description here.</p> <p>See Also: Alignment flags for further details.</p>   </dd> 
<dt>TitleBackground</dt> 
<dd> <p>Defines the background to be used for the window title.</p>   </dd> 
<dt>TitleBackgroundAlign</dt> 
<dd> <p>Defines the alignment of the background of the window title.</p> <p>See Also: Alignment flags for further details.</p>    </dd> 
<dt>TitleBevel</dt> 
<dd> <p>Determines the bevel to be drawn around the title bar. If you wish to have different bevels, depending on the window s state, use TitleFocusedBevel, TitleUnfocusedBevel or TitleStickyBevel.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>TitleCompositionMethod</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>TitleFBevel</dt> 
<dd> <p>Alias for TitleFocusedBevel.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>TitleFCompositionMethod</dt> 
<dd> <p>Alias for TitleFocusedCompositionMethod.</p>   </dd> 
<dt>TitleFHue</dt> 
<dd> <p>Alias for TitleFocusedHue.</p>   </dd> 
<dt>TitleFSaturation</dt> 
<dd> <p>Alias for TitleFocusedSaturation.</p>   </dd> 
<dt>TitleFStyle <i>MyStyle</i> </dt> 
<dd> <p>Alias for TitleFocusedStyle.</p>   </dd> 
<dt>TitleFocusedBevel</dt> 
<dd> <p>Determines the bevel to be drawn around the title bar if window is in focused state.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>TitleFocusedCompositionMethod</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>TitleFocusedHue</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>TitleFocusedSaturation</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>TitleFocusedStyle <i>MyStyle</i> </dt> 
<dd> <p>MyStyle to apply to titlebar if window is in focused state.</p>   </dd> 
<dt>TitleHSpacing <i>value</i> </dt> 
<dd> <p>Defines the space in pixel to insert between window title and the buttons/spacers. Please note that CondenseTitlebar is influencing the behaviour of this option.</p>   </dd> 
<dt>TitleSBevel</dt> 
<dd> <p>Alias for TitleStickyBevel.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>TitleSCompositionMethod</dt> 
<dd> <p>Alias for TitleStickyCompositionMethod.</p>   </dd> 
<dt>TitleSHue</dt> 
<dd> <p>Alias for TitleStickyHue.</p>   </dd> 
<dt>TitleSSaturation</dt> 
<dd> <p>Alias for TitleStickySaturation.</p>   </dd> 
<dt>TitleSStyle <i>MyStyle</i> </dt> 
<dd> <p>Alias for TitleStickyStyle.</p>   </dd> 
<dt>TitleStickyBevel</dt> 
<dd> <p>Determines the bevel to be drawn around the title bar if window is in unfocused state.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>TitleStickyCompositionMethod</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>TitleStickyHue</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>TitleStickySaturation</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>TitleStickyStyle <i>MyStyle</i> </dt> 
<dd> <p>MyStyle to apply to titlebar if window is in sticky state.</p>   </dd> 
<dt>TitleUBevel</dt> 
<dd> <p>Alias for TitleUnfocusedBevel.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>TitleUCompositionMethod</dt> 
<dd> <p>Alias for TitleUnfocusedCompositionMethod.</p>   </dd> 
<dt>TitleUHue</dt> 
<dd> <p>Alias for TitleUnfocusedHue.</p>   </dd> 
<dt>TitleUSaturation</dt> 
<dd> <p>Alias for TitleUnfocusedSaturation.</p>   </dd> 
<dt>TitleUStyle <i>MyStyle</i> </dt> 
<dd> <p>Alias for TitleUnfocusedStyle.</p>   </dd> 
<dt>TitleUnfocusedBevel</dt> 
<dd> <p>Determines the bevel to be drawn around the title bar if window is in unfocused state.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>TitleUnfocusedCompositionMethod</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>TitleUnfocusedHue</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>TitleUnfocusedSaturation</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>TitleUnfocusedStyle <i>MyStyle</i> </dt> 
<dd> <p>MyStyle to apply to titlebar if window is in unfocused state.</p>   </dd> 
<dt>TitleVSpacing <i>value</i> </dt> 
 
<dt>West <i>&quot;pixmap_name&quot;</i> </dt> 
<dd> <p>Specifies the pixmap to be displayed in the left border of the window frame, if DecorateFrames is set.</p>   </dd> 
<dt>Window frame decorations (aka MyFrame)</dt> 
<dd> <p>Each window is surrounded by so-called frame decoration. each frame decoration could be built from 9 TBars:</p> <p>1) Main Titlebar with icons on left, label in the middle and icons on right. Label may also have special underlying image - so called Title Background. Ordering of this elements is set by TitleButtonOrder setting ( see below ).</p> <p>2) 4 frame sides. Each of this have fixed width that is determined by SideSize setting or image size if SideSize is omitted. Second dimension of the TBar changes to match the size of the window.</p> <p>3) 4 frame corners. Each of this have both fixed width and height, as determined by CornerSize setting or image size.</p> <p>Each of above elements is rendered by generating background using respective MyStyle, and then overlaying images/buttons and text on top of it. Default overlaying is done using composition method alpha-blend. In case of main Titlebar that could be changed. Bevel is then drawn on top of the image as specified in respective setting.</p> <p>MyFrame allows different MyStyles to be used for titlebar and frame decorations. If any of those are omitted - default setting from FWindowStyle/UWindowStyle/SWindowStyle will be used.</p> <p>Important: If you use semi-transparent images for frame sides - they will be overlayed on top of MyStyle generated background, so if you want it to be overlayed over root background - you should use MyStyle with BackPixmap set to 129 or 149.</p> <p>Also note that unless you use MYStyle with BackPixmap 126 and 125 - frame decorations will not be shaped. Likewise if you want frame part to have only the shape of the image, you specified, with no background at all - use MyStyle with BackPixmap set like so :</p> <p>BackPixmap 126 empty.xpm</p> <p>Where empty.xpm is 1x1 completely transparent image (supplied as desktop/icons/common/empty.xpm ).</p> <p>To identify side/corner it is possible to use abbreviations, such as: N, NW, SW, etc.</p> <p>All the CompositionMethod settings must have one of the BackPixmap types from MyStyles ( ie 130-143 )</p> <p>Align setting may have different meaning/capabilities for different items. When applied to text - it simply aligns text to sides mentioned. When applied to image - such as title background or frame side pixmap - it also specifies if image should be tiled, scaled or left same size. Make sure that you use HTiled,VTiled or HScaled,VScaled for frame sides - otherwise images on they will not be resized to match window size (this is also a feature :).</p> <p>To center item specify Align to include both sides. For example :</p> <p>Align Left,Right</p> <p>will center item horizontally.</p> <p>Note that TitleBackground option allows you to specify an image to be used under titlebar label in addition to the MyStyle. This was done for better shaped titlebars. You may have MyStyle to be completely transparent shape, while TitleBackground some non-transparent image, and that will provide better visibility for the titlebar text.</p> <p> <br/> MyFrame &quot;name&quot; <br/> Inherit &quot;name&quot;] <br/> #traditional form : <br/> [North ] 	[East ] <br/> [South ] 	[West ] <br/> [NorthEast ] <br/> [NorthWest ] <br/> [SouthEast ] 	[SouthWest ] <br/> #alternative form : 	[Side North|South|East|West|Any []] 	if pixmap is omitted - empty bevel will be drawn <br/> [NoSide North|South|East|West|Any] <br/> [Corner NorthEast|SouthEast|NorthWest|SouthWest|Any ] 	if pixmap is omitted - empty bevel will be drawn <br/> [NoCorner NorthEast|SouthEast|NorthWest|SouthWest|Any] <br/> #new settings : <br/> [TitleUnfocusedStyle ] <br/> [TitleFocusedStyle ] <br/> [TitleStickyStyle ] <br/> [FrameUnfocusedStyle ] <br/> [FrameFocusedStyle ] <br/> [FrameStickyStyle ] <br/> [TitleBackground ] 	 gets overlayed over background and under the text <br/> [LeftBtnBackground ] 	 gets overlayed over background and under the left block of buttons <br/> [LeftSpacerBackground ] 	 gets overlayed over background between left block of buttons and text label <br/> [RightSpacerBackground ] 	 gets overlayed over background between right block of buttons and text label <br/> [RightBtnBackground ] 	 gets overlayed over background and under the right block of buttons</p> <p> <br/> #additional attributes : 	[SideSize North|South|East|West|Any</p>    </dd>
</dl>
