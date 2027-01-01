---
title: "MonitorWharf(1)"
name: "monitorwharf"
section: "1"
letter: "m"
url: "/docs/linux/man/1-monitorwharf/"
description: "Wharf – AfterStep module for launching or docking applications aka button bar"
---

<p><b>Wharf</b> - AfterStep module for launching or docking applications aka button bar</p>

 <h2>MyStyle DEFINITIONS</h2>
<dl> 
<dt>MyStyle &quot;*WharfTile&quot;</dt> 
<dd> <p>Specifies the style of the wharf button tiles, including background color, background pixmap (which may be transparent), and background gradient. This method of specifying the background is preferred over the BgColor, MaxColors, Pixmap, TextureColor, and TextureType options, although those (older) options do still work. See <i>MyStyle</i> format for details.</p>  </dd> 
<dt>MyStyle &quot;*WharfOddTile&quot;</dt> 
<dd> <p>Specifies the style of every odd wharf button tile. See <i>MyStyle</i> format for details.</p>  </dd> 
<dt>MyStyle &quot;*WharfFocusedTile&quot;</dt> 
<dd> <p>Specifies the style of the wharf button tile under the mouse pointer, including background color, background pixmap (which may be transparent), and background gradient. See <i>MyStyle</i> format for details.</p>  </dd> 
<dt>MyStyle &quot;*WharfOddFocusedTile&quot;</dt> 
<dd> <p>Specifies the style of every odd wharf button tile under the mouse pointer. See <i>MyStyle</i> format for details.</p>    </dd>
</dl> <h2>CONFIGURATION OPTIONS</h2>
<dl> 
<dt>AlignContents <i>Left,Top,Right,Bottom,HTiled,VTiled,HScaled,VScaled,HCenter,VCenter</i> </dt> 
<dd> <p>That will force contents of each Wharf's button to be aligned to either side of the button, when FitContents is not used.</p> <p>See Also: Alignment flags for further details.</p>   </dd> 
<dt>Animate</dt> 
<dd> <p>If specified, the opening and closing of Folders will be animated, rather than simply drawn in one frame.</p>   </dd> 
<dt>AnimateDelay</dt> 
<dd> <p>Specifies the <i>delay</i> in milliseconds that the animation will pause between each move when opening or closing a folder.</p>   </dd> 
<dt>AnimateMain</dt> 
<dd> <p>Designates that full-length <b>Wharf</b> withdraws will be animated.</p>   </dd> 
<dt>AnimateSteps</dt> 
<dd> <p>Specifies the <i>steps</i> a Folder takes in animating while opening or closing. This translates into the Folder button moving button-size/ <i>steps</i> pixels each step.</p>   </dd> 
<dt>AnimateStepsMain</dt> 
<dd> <p>Specifies the <i>steps</i> the main Wharf takes in iconification or de-iconification upon mouse button 3 being pressed. This translates into the main Wharf moving &lt;button-size&gt;/ <i>steps</i> pixels each step.</p>   </dd> 
<dt>BalloonBorderHilite</dt> 
<dd> <p>Defines bevel to be drawn around balloons - replaces the BorderWidth setting.</p> <p>See Also: Bevel flags for further details.</p>   </dd> 
<dt>BalloonCloseDelay <i>number</i> </dt> 
<dd> <p>Specifies the period in milliseconds to delay the disappearance of the balloon when leaving window with the mouse.</p>   </dd> 
<dt>BalloonDelay <i>number</i> </dt> 
<dd> <p>Specifies the period in milliseconds to delay the appearance of the balloon.</p>   </dd> 
<dt>BalloonStyle <i>MyStyle</i> </dt> 
<dd> <p>MyStyle to be used to draw balloon. Note that balloons could be shaped (BackPixmap 125 and 126).</p>   </dd> 
<dt>BalloonTextPaddingX size</dt> 
<dd> <p>width of the border around the text in balloons.</p>   </dd> 
<dt>BalloonTextPaddingY size</dt> 
<dd> <p>height of the border around the text in balloons.</p>   </dd> 
<dt>BalloonXOffset</dt> 
<dd> <p>The balloon window is positioned to be horizontally centered against the <b>Wharf</b> window it is describing. The horizontal position may be set as an offset. Negative offsets of-Nare placed <i>N</i> pixels left of the <b>Wharf</b> window, positive offsets of <i>+N</i> are placed <i>N</i> pixels right of the window. Defaults to +2.</p>   </dd> 
<dt>BalloonYOffset</dt> 
<dd> <p>The balloon window is positioned to be horizontally centered against the <b>Wharf</b> window it is describing. The vertical position may be set as an offset. Negative offsets of-Nare placed <i>N</i> pixels above the <b>Wharf</b> window, positive offsets of <i>+N</i> are placed <i>N</i> pixels below. Defaults to +2.</p>   </dd> 
<dt>Balloons</dt> 
<dd> <p>Turns on the balloon feature. A &quot;balloon&quot; is displayed showing the name of the button the pointer is resting on in the <b>Wharf</b> . The balloon background and text are configured with the MyStyle &quot;*WharfBalloon&quot;. See <i>afterstep(1x)</i> for more information on MyStyles.</p>   </dd> 
<dt>Bevel <i>None|[Left,Top,Right,Bottom,Extra,NoOutline]</i> </dt> 
<dd> <p>Determines exact size and shape of the 3D bevel drawn around each button. This option is somewhat synonymous to NoBorder. If NoBorder is encountered after Bevel - then it will override Bevel, otherwise Bevel will override NoBorder.</p> <p>See Also: Bevel flags for further details.</p>    </dd> 
<dt>Columns</dt> 
<dd> <p>Specifies the number of <i>columns</i> of buttons to be created. This will give your <b>Wharf</b> a vertical layout, with the number of columns equal to the number specificed in <i>columns</i> . If unspecified, the number of columns will be set to 1. If the <i>columns</i> are set to a number greater than 1, then there will be that number of columns with enough rows to satisfy the requested number of buttons. Only one of <i>*WharfRows</i> or <i>*WharfColumns</i> should be specified.</p>   </dd> 
<dt>CompositionMethod <i>testure_type</i> </dt> 
<dd> <p>Determines algorithm used to blend all the icons and Wharf background to form the button's image. Valid es are 130-145 ( see MyStyles section ). The default value is 131 ( alpha-blending )</p>   </dd> 
<dt>FitContents</dt> 
<dd> <p>Wharf will draw each button so that it fits its contents perfectly (icon or swallowed app ). That will cause some of the Wharf's buttons to differ in size from others. Use in conjunction with ShapeToContents.</p>   </dd> 
<dt>FlipLabel</dt> 
<dd> <p>Will cause Wharf to draw vertical label text.</p>   </dd> 
<dt>FolderOffset <i>size</i> </dt> 
<dd> <p>sets the distance between opened folder and its parent.</p>   </dd> 
<dt>ForceSize <i>Size</i> </dt> 
<dd> <p>If specified, will force pixmaps to Size instead of the default of 64x64. This has no effect on the Size of the displayed icons (they will be croped if larger).</p>    </dd> 
<dt>Geometry</dt> 
<dd> <p>Specifies the <b>Wharf</b> window location and/or size. If the size is not specified, Wharf will auto-size itself in a reasonable manner. The <i>geometry</i> is a standard X11 window geometry specification; see <i><a href="/docs/linux/man/3-xparsegeometry/">XParseGeometry</a>(3x)</i> , and <i>EXAMPLES</i> (below) for further details.</p>   </dd> 
<dt>LabelLocation <i>number</i> </dt> 
<dd> <p>Specifies the location of the label. Correct values are integers from 0-32. label could be drawn on each side of the button and just on top of icon. It could also be aligned to different sides.</p>   </dd> 
<dt>MyStyle</dt> 
<dd> <p>Specifies the style of the wharf button tiles, including background color, background pixmap (which may be transparent), and background gradient. This method of specifying the background is preferred over the BgColor, MaxColors, Pixmap, TextureColor, and TextureType options, although those (older) options do still work.</p> <p>See Also: MyStyle definition for further details.</p>   </dd> 
<dt>NoBalloons</dt> 
<dd> <p>Do not show Balloons in Wharf.</p>      </dd> 
<dt>OrthogonalFolderOffset <i>size</i> </dt> 
<dd> <p>sets the offset of an opened folder relative to its parent orthogonal to the opening direction. In other words this can be used to move the opened folder parallel to its parent</p>    </dd> 
<dt>Rows</dt> 
<dd> <p>Specifies the number of <i>rows</i> of buttons to be created. This will give your <b>Wharf</b> a horizontal layout, with the number of rows equal to the number specified in <i>rows</i> . If unspecified, the number of rows will be set to 1. If the <i>rows</i> are set to a number greater than 1, then there will be that number of rows with enough columns to satisfy the requested number of buttons. Only one of <i>*WharfRows</i> or <i>*WharfColumns</i> should be specified.</p>   </dd> 
<dt>ShapeToContents</dt> 
<dd> <p>Will cause Wharf to use X Shaped extensions and have a window of non-rectangular shape. Shape is composed from the overall geometry of buttons ( see FitContents ), shape of the MyStyle used to draw Wharf background ( if BackPixmap 126 or 125 is used ), contents of each button - such as swallowed app's shape, label and icons.</p>   </dd> 
<dt>ShowHints</dt> 
<dd> <p>FIXME: add proper description here.</p> <p>See Also: Balloon Contents flags for further details.</p>   </dd> 
<dt>ShowLabel</dt> 
<dd> <p>Tells Wharf to render a label on each of its buttons, effectively immitating the behaviour of the discontinued Zharf module.</p>   </dd> 
<dt>Sound</dt> 
<dd> <p>FIXME: add proper description here.</p> <p>See Also: Wharf sound definition for further details.</p>   </dd> 
<dt>StretchBackground</dt> 
<dd> <p>This should allow for all kinds of skins where each button is just a part of large shaped figure.</p>     </dd> 
<dt>WithdrawStyle</dt> 
<dd> <p>Specifies the circumstances under which button 3 should cause the Wharf to withdraw to a corner. If style is 0, button 3 will do nothing. If style is 1 (the default), a click on any button in the toplevel bar will cause Wharf to withdraw to the nearest corner. If style is 2, a click on either the first or the last button in the toplevel bar will cause the withdrawal.</p>     </dd>
</dl>
