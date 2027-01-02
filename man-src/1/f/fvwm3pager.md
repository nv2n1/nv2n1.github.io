---
title: "Fvwm3Pager(1)"
name: "fvwm3pager"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fvwm3pager/"
description: "FvwmPager – The fvwm pager module"
---

<p>FvwmPager – The fvwm pager module</p> <h2>SYNOPSIS</h2>
<p>FvwmPager [ -transient ] [ alias ] [ first desk [ last desk ] ]</p><p>FvwmPager is spawned by fvwm, so no command line invocation will work.</p><p>FvwmPager displays a miniature view of the fvwm virtual desktop(s) showing all desk numbers between first desk and last desk. If last desk is omitted only the first desk is shown. If both desk numbers are omitted, the current desk is used instead. If you use an asterisk, *, in place of first desk the pager will always show the current desktop, even when you switch desks. If you iconify FvwmPager, its icon on the virtual desktop will be a functional version of the pager only showing the current desktop.</p><p>FvwmPager is launched via the Module FvwmPager command from fvwm’s config file, and can be launched from functions, menus, key bindings, and so on. If the pager is started with the -transient option, the next time a button is released the pager is closed. Note that this option only works if the window style of the pager window is Sticky (see the fvwm man page). You should use the StaysOnTop style too.</p><p>The following example shows how to launch two pagers from your config file when fvwm starts. The first is a pager which will show all desks from 0 to 3, and the second is a pager which only shows the current desk.</p><pre><code>AddToFunc StartFunction Module FvwmPager 0 3
AddToFunc StartFunction Module FvwmPager *</code></pre><p>FvwmPager is configured via an fvwm module configuration alias. If an alias is given, FvwmPager will use the alias for the configuration and name of the window. If no alias is given, the default "FvwmPager" alias is used. See the CONFIGURATION section below for a full list of configuration options.</p><h2>DESCRIPTION</h2>
<p>FvwmPager displays a miniature view of the fvwm virtual desktop(s) showing the position of all windows and pages within each visible desktop. If <i>DeskHilight</i> is set, the location of each monitor within the desktop is also shown. The pager can be used as a reference to the location of windows and monitors in the virtual desktops.</p>
<p>The pager can show labels with the names of the virtual desktops and monitors. The labels can be shown individually or together. By default the desk labels are shown, to disable them use <i>NoDeskLabels</i>. To show the monitor labels, use the <i>MonitorLabels</i> option. The labels can be used as buttons to move the monitors to new desktops. See the <b>LABELS</b> configuration section for more details.</p>
<p>The mouse can be used to change the current page/desk, to drag windows to new locations, or send windows fvwm commands. The default behavior is mouse 1 (left button) will switch desk/page a monitor is currently viewing to the area clicked. Mouse 2 (middle) can be used to drag windows to new locations or focus them. And mouse 3 (right) can <i>Scroll</i> the view port to the location clicked.</p>
<p>The mouse behavior can be configured, which button does what, and allow sending custom commands to fvwm. See the <b>MOUSE BEHAVIOUR</b> configuration section below for a more detailed description of mouse behavior and how to customize it.</p>
<p>FvwmPager fully supports multiple monitors and fvwm’s <i>DesktopConfiguration</i>. The <i>Monitor</i> option can be used to show only the windows and virtual desktop area used by specific monitor. See <b>MONITOR AND DESKTOP CONFIGURATION</b> for details on ways to configure the pager to work with <i>per-monitor</i> or <i>shared</i> desktop configurations.</p>
<p>When iconified, FvwmPager’s icon on the desktop is a fully functional pager that only shows the current desk. This icon pager responds to all the same clicks as described above. This is useful by allowing full pager that shows multiple virtual desktops to be iconified to a smaller pager that only shows the current desk. Note that the FvwmPager icon must be visible via 'Style FvwmPager Icon', and not overridden, for this to work.</p>
<p>FvwmPager will compute its initial window size based on your monitor(s) configuration. By default it makes a pager 1/32 the size of your monitor(s) resolution (see <i>DesktopScale</i>) and matches either the global aspect ratio or a single monitor if <i>Monitor</i> is set. Both the size of the pager (see <i>Geometry</i>) and desktop layout (see <i>Cols</i> and <i>Rows</i>) can be configured.</p>
<p>Using the <i>SendToModule</i> fvwm command, some of FvwmPager’s configurations can be modified while running. This allows showing/hiding labels, changing which monitor is being tracked, and a few other things. See the <b>SENDING COMMANDS</b>.</p> <h2>CONFIGURATION</h2>
<p>FvwmPager is configured via a module configuration alias in fvwm’s configuration file. The default alias is &quot;FvwmPager&quot; and can be configured using lines of the form:</p>
 <pre>*FvwmPager: Option parameters</pre> <p>When FvwmPager is launched with an optional <i>alias</i>, that <i>alias</i> will be used for the configuration instead. For example to start a pager that shows the current desk on a single monitor, use the following:</p>
 <pre>DestroyModuleConfig FvwmPagerDP2:*
*FvwmPagerDP2: Monitor DP-2
*FvwmPagerDP2: Font None
*FvwmPagerDP2: MiniIcons
AddToFunc StartFunction Module FvwmPager FvwmPagerDP2 *</pre> <p>The full list of configuration options and their parameters are listed below.</p> <h2>CONFIGURATION OPTIONS</h2>
<p>The configuration options are split into two groups to help organize the large list of configuration options the pager has. Below you can find configuration options for the <b>GEOMETRY</b>, <b>LABELS</b>, <b>HILIGHTING</b>, <b>WINDOW LOOKS</b>, <b>BALLOON WINDOWS</b>, <b>MOUSE BEHAVIOUR</b>, <b>MONITOR AND DESKTOP CONFIGURATION</b>, <b>DESK STYLES</b>, and <b>MISCELLANEOUS</b>.</p> <h3>GEOMETRY</h3>
<p>Configures the size of the pager along with how the desktops are arranged in a grid when viewing more than one desktop.</p>
<p>*FvwmPager: Geometry geometry</p>
<p>Completely or partially specifies the pager’s window size and location as a <i>geometry</i> string, 'WIDTHxHEIGHT+X+Y'. If both width and height are set, FvwmPager will use that size, and not respect the aspect ratio of the monitors. To maintain an undistorted aspect ratio, set one dimension to zero. For example 400x0 will make a 400 pixel wide window whose height matches the monitors aspect ratio.</p><p>If <i>X</i> or <i>Y</i> are included in the geometry string, the pager will open at the specified position. The sign specifies which edge to measure from: <i>+X</i> from the left edge, <i>-X</i> from right edge, <i>+Y</i> from top edge, or <i>-Y</i> from bottom edge.</p> <p>*FvwmPager: DesktopScale number</p>
<p>If the <i>Geometry</i> is not specified, then a desktop reduction factor is used to calculate the pager’s size. The pager will scale a single page to be 1/<i>number</i> of the actual size. The final size of the pager window is then based off the number of pages and/or desks shown. For example, A <i>number</i> of 10 will make each page a tenth of the actual size. A default of 32 is used to size the pager.</p>
<p>*FvwmPager: Rows rows</p>
<p>FvwmPager can show multiple virtual desktops at once. The desktops can be arranged in a horizontal line (one row, the default behavior), a vertical line (one column), or in a grid with multiple rows and columns. This configures the number of rows used.</p>
<p>*FvwmPager: Columns columns</p>
<p>Tells FvwmPager how many columns of desks to use when laying out the grid of desktops.</p>
<p>*FvwmPager: IconGeometry geometry</p>
<p>Specifies a size (optional) and location (optional) for the pager’s icon window. Since there is no easy way for FvwmPager to determine the height of the icon’s label, you will have to make an allowance for the icon label height when using negative y-coordinates in the icon location specification (used to specify a location relative to the bottom instead of the top of the screen).</p> <h3>LABELS</h3>
<p>FvwmPager can add labels to each virtual desktop shown. The labels can show the name of the desktops and/or the name of the monitors. Labels can be used as buttons to move monitors between virtual desktops. They can be positioned either above or below each desktop. If <i>ShapeLabels</i> is set, only the labels on the current desktop are shown.</p>
<p>*FvwmPager: Font font-name</p>
<p>Specified a font to use to label the desktops. If <i>font_name</i> is &quot;None&quot; then no desktop or monitor labels will be displayed. Note, if <i>MonitorLabels</i> or <i>DeskLabels</i> is used after <i>Font none</i>, the labels will be shown with a default font.</p>
<p>*FvwmPager: LabelsBelow</p>
<p>Causes the pager to draw desk labels below the corresponding desk.</p>
<p>*FvwmPager: LabelsAbove</p>
<p>Causes the pager to draw desk labels above the corresponding desk. Useful for canceling the effect of the <i>LabelsBelow</i> option.</p>
<p>*FvwmPager: ShapeLabels</p>
<p>Causes the pager to hide the labels of all but the current desk.</p>
<p>*FvwmPager: NoShapeLabels</p>
<p>Causes the pager to show the labels of all visible desks. Useful for canceling the effect of the <i>ShapeLabels</i> option.</p>
<p>*FvwmPager: DeskLabels</p>
<p>Tells FvwmPager to display a label for each desk. If <i>LabelHilight</i> is set, the active desk will be highlighted. This is the default state, but this is useful for undoing <i>Font none</i> or <i>NoDeskLabels</i>.</p>
<p>*FvwmPager: NoDeskLabels</p>
<p>Tells FvwmPager to not display desk labels.</p>
<p>*FvwmPager: MonitorLabels</p>
<p>Tells FvwmPager to display a row of monitor labels. If <i>LabelHilight</i> is set, the monitor label on the desktop the monitor is currently viewing will be highlighted using the hilight color. Clicking on a monitor label will move that monitor to the selected desktop. This option is goes well with 'DesktopConfiguration shared' to be able to control which monitor is moved to a selected desktop.</p>
<p>*FvwmPager: NoMonitorLabels</p>
<p>Tells FvwmPager to not display monitor labels, the default state.</p> <h3>HILIGHTING</h3>
<p>FvwmPager will highlight the current location of each monitor in the virtual desktop. This can highlight both the area inside the desk, and the desk labels. Which labels are highlighted is a combination of the <i>DesktopConfiguration</i> and the below options.</p>
<p>*FvwmPager: DeskHilight</p>
<p>Highlight the area shown by all active monitors with the current highlight color/pixmap. The default behavior.</p>
<p>*FvwmPager: NoDeskHilight</p>
<p>Don’t highlight the active monitor location.</p>
<p>*FvwmPager: LabelHilight</p>
<p>Highlight the label of the current monitor and/or desk. What is highlighted depends on a combination of what <i>DesktopConfiguration</i> is used and which labels are shown. This is the default state.</p>
<p>*FvwmPager: NoLabelHilight</p>
<p>Don’t highlight the current labels. This is useful when using pixmaps or transparent colorsets, to remove the filled rectangle on the highlighted label.</p> <h3>WINDOW LOOKS</h3>
<p>The following options can be used to specify the general look of the mini windows. This includes labels, borders, mini icons, and how to deal with small windows. By default windows use the foreground (border and labels) and background of the colorset used in fvwm. See 'DESK STYLES' below for options to configure custom colors.</p>
<p>*FvwmPager: WindowFont font-name</p>
<p>Specify a font to use to label the mini windows in the pager. If not specified, or set to &quot;None&quot;, the window labels will be omitted. Window labels are often far bigger than the mini window has space for, due to how tiny the mini windows are and how long window names are. 'BALLOON WINDOWS' below can be configured to have a popup label that appears when the mouse hovers over the window.</p><p>Note, for backwards compatibility the option <i>SmallFont</i> is an alias for this option.</p> <p>*FvwmPager: WindowLabelFormat format</p>
<p>This specifies a printf() like format for the labels in the mini window. Possible flags are: %t, %i, %c, and %r for the window’s title, icon title, class, or resource name, respectively. The default is &quot;%i&quot;.</p>
<p>*FvwmPager: WindowBorderWidth n</p>
<p>Specifies the width of the border drawn around the mini windows. This also affects the minimum size of the mini windows, which will be 2 * <i>WindowBorderWidth</i> + <i>WindowMinSize</i>. The default is 1.</p>
<p>*FvwmPager: Window3DBorders</p>
<p>Specifies that the mini windows should have a 3D borders based on the mini window background. This option only works when windows are configured using colorsets. See both <i>WindowColorset</i> and <i>FocusColorset</i> under 'DESK STYLES' below.</p>
<p>*FvwmPager: MiniIcons</p>
<p>Allow the pager to display a window’s mini icon in the pager, if it has one, instead of showing the window’s label. Note, when setting custom <i>MiniIcons</i> in fvwm, you may need to add the 'EWMHMiniIconOverride' style for applications that supply an icon.</p>
<p>*FvwmPager: WindowMinSize n</p>
<p>Specifies the minimum size as <i>n</i> pixels of the mini windows. This does not include the width of the border, so the actual minimum size is 2 * <i>WindowBorderWidth</i> + <i>WindowMinSize</i>. The default is 3.</p>
<p>*FvwmPager: HideSmallWindows</p>
<p>Tells FvwmPager to not show windows that are the minimum size. Useful for tiny pagers where small windows will appear out of place.</p> <h3>BALLOON WINDOWS</h3>
<p>Balloon windows provide popup labels for each window when the mouse hovers over it. The label, font, color, and position of these balloon windows can be configured below.</p>
<p>*FvwmPager: Balloons type</p>
<p>Show a balloon describing the window when the pointer is moved into a window in the pager. The default format (the window’s icon name) can be changed using <i>BalloonStringFormat</i>. If <i>type</i> is &quot;Pager&quot; balloons are just shown for an un-iconified pager. If <i>type</i> is &quot;Icon&quot; balloons are just shown for an iconified pager. If <i>type</i> is &quot;All&quot; (or any unused non blank value) balloons are always shown. If <i>type</i> is &quot;None&quot; balloons are never shown (the default behavior).</p>
<p>*FvwmPager: BalloonFont font-name</p>
<p>Specifies a font to use for the balloon text. Defaults to <i>fixed</i>.</p>
<p>*FvwmPager: BalloonStringFormat format</p>
<p>The same as <i>WindowLabelFormat</i>, this specifies the string to display in the balloons. Possible flags are: %t, %i, %c, and %r for the window’s title, icon title, class, or resource name, respectively. The default is &quot;%i&quot;.</p>
<p>*FvwmPager: BalloonBorderWidth number</p>
<p>Sets the width of the balloon window’s border. Defaults to 1.</p>
<p>*FvwmPager: BalloonYOffset number</p>
<p>The balloon window is positioned to be horizontally centered against the pager window it is describing. The vertical position may be set as an offset. Negative offsets of <i>-n</i> are placed <i>n</i> pixels above the pager window, positive offsets of <i>+n</i> are placed <i>n</i> pixels below. Offsets of -1 and 1 represent the balloon window close to the original window without a gap. Offsets of 0 are not permitted, as this would permit direct transit from pager window to balloon window, causing an event loop. Defaults to +3. The offset will change sign automatically, as needed, to keep the balloon on the screen.</p> <h3>MOUSE BEHAVIOUR</h3>
<p>The mouse can be used to change the current virtual desk/page, <i>Scroll</i> through the pages, move windows and more using the mouse. These actions can be configured using the following <i>Mouse</i> options. Each mouse button &lt;N&gt; can have a single action bound to it. Only the primary mouse buttons, 1 - 5 are supported. The default bindings are as follows:</p>
 <pre>*FvwmPager: Mouse 1 ChangePage
*FvwmPager: Mouse 2 MoveWindow FlipFocus NoWarp
*FvwmPager: Mouse 3 Scroll
*FvwmPager: Mouse 4 Nop
*FvwmPager: Mouse 5 Nop</pre> <p>The mouse bindings and additional behaviors can be configured using the following options.</p>
<p>*FvwmPager: Mouse &lt;N&gt; ChangePage</p>
<p>Change the virtual page and/or desktop currently visible, base on the location clicked. The exact behavior depends on which <i>DesktopConfiguration</i> is used what mode the pager is in. In general the pager will only change desk/page if it is absolutely clear which monitor to move. The behavior for each <i>DesktopConfiguration</i> is:</p>
<p>•<b>global</b>: Clicks on labels or pages will move all monitors to the desktop and/or page clicked.</p>

<p>•<b>per-monitor</b>: Clicks on monitor labels will move that monitor to the corresponding desktop. Clicks on desk labels will do nothing. Clicks on a page will move the monitor corresponding to the area clicked to that page.</p>

<p>•<b>shared</b>: The only way to move monitors between desktops is to click on the monitor labels. Clicks on pages will move the current monitor (if any) on that desktop to the corresponding page.</p> <p>*FvwmPager: Mouse &lt;N&gt; MoveWindow [command]</p>
<p>Move a window by clicking and dragging it to a new location. If the window is moved out of the pager, the window is moved to the pointer and can continued to be move on the current monitor. The distance a window must be moved to be registered is set by the <i>MoveThreshold</i> option, with a default of 3 pixels. Windows moved less than the <i>MoveThreshold</i>, will have the optional fvwm <i>command</i> (if set) sent to them. The default is command &quot;FlipFocus NoWarp&quot;. Setting the <i>SendCmdAfterMove</i> option will also send the <i>command</i> after the window is placed in its new location. Note, by default the EWMH working area is honored, and windows placement will be adjusted to fit inside the working area of the monitor they are placed on. To turn this off use the <i>IgnoreWorkingArea</i> option.</p>
<p>*FvwmPager: Mouse &lt;N&gt; WindowCmd command</p>
<p>Send the fvwm <i>command</i> to the window clicked. This can be used to focus, maximize, iconify, windows from the pager.</p>
<p>*FvwmPager: Mouse &lt;N&gt; Scroll</p>
<p>Clicking on a page will center the view port at that point using the fvwm <i>Scroll</i> command. Holding the button down and dragging will cause the view port <i>Scroll</i> to follow the mouse. This works best with global <i>DesktopConfiguration</i>.</p>
<p>*FvwmPager: Mouse &lt;N&gt; Cmd command</p>
<p>Clicking anywhere on the pager will send the <i>command</i> to fvwm. This can be used to make the mouse wheel change virtual desktops on a pager that is only viewing the active desktop.</p>
<p>*FvwmPager: Mouse &lt;N&gt; Nop</p>
<p>This does nothing. Useful for disabling the default bindings.</p>
<p>*FvwmPager: MoveThreshold pixels</p>
<p>Defines the distance the pointer has to be moved before a window being dragged with button 2 is actually moved. The default value is three pixels. If the pointer moved less that this amount the window snaps back to its original position when the button is released. If <i>pixels</i> is less than zero the default value is used. The value set with the <i>MoveThreshold</i> command in fvwm is inherited by FvwmPager but can be overridden with this option.</p>
<p>*FvwmPager: SloppyFocus</p>
<p>If the SloppyFocus option is used, you do not need to click into the mini window in the pager to give the real window the focus. Simply putting the pointer over the window inside the pager is enough.</p><p>Note: This option interferes slightly with the MouseFocus and SloppyFocus styles of fvwm. Sometimes, if you click into the pager window to change pages or desks and then move the pointer to a place on the screen where a window of the new page will appear, this new window does not get the input focus. This may happen if you drag the pointer over one of the mini windows in the pager. There is nothing that can be done about this - except not using SloppyFocus in the pager.</p> <p>*FvwmPager: SendCmdAfterMove</p>
<p>After moving a window using the pager, send the configured command, &quot;FlipFocus NoWarp&quot; by default, to the window. By default the command is only sent on a click, not a move.</p>
<p>*FvwmPager: IgnoreWorkingArea</p>
<p>After moving a window, ignore the working area when placing the window. This makes it so the window’s position will no longer be adjusted to fit inside the working area of the monitor it is placed in.</p> <h3>MONITOR AND DESKTOP CONFIGURATION</h3>
<p>FvwmPager supports multiple monitors and the per-monitor and shared <i>DesktopConfiguration</i>. FvwmPager can further be configured to show only a single monitor or to interact with the monitors in specific ways.</p>
<p>*FvwmPager: Monitor RandRName</p>
<p>Tells FvwmPager to display windows only on <i>RandRName</i> monitor. This is especially meaningful when the <i>DesktopConfiguration</i> command is set to <i>shared</i>. If <i>RandRName</i> is <b>none</b>, the monitor is unset, and the pager will show windows on all monitors.</p>
<p>*FvwmPager: CurrentMonitor RandRName</p>
<p>When viewing only the current desktop, either via the icon pager or running <b>FvwmPager *</b>, the current desktop is updated each time any monitor changes desktops. This may not be preferable if using <i>per-monitor</i> or <i>shared</i> mode. This option sets the current monitor to <i>RandRName</i>, and the current desk is only updated when that monitor changes desks, ignoring changes from any other monitor. If <i>RandRName</i> is <b>none</b>, the current_monitor is unset, reverting to default behavior.</p>
<p>*FvwmPager: CurrentDeskPerMonitor</p>
<p>When viewing only the current desktop, either via the icon pager or running <b>FvwmPager *</b>, this option makes the pager show the windows on the desktop each monitor is viewing independently. For example, the area of the pager for monitor 0 would show its windows on desktop 2, while the area of the pager for monitor 1 would show its windows on desktop 1, the desktop it is currently viewing. When used with <i>DeskLabels</i>, there will be one desk label per monitor stating the desk each monitor is viewing, and use <i>MonitorLabels</i> to get the monitor names associated with each desk.</p>
<p>*FvwmPager: CurrentDeskGlobal</p>
<p>This option cancels setting <i>CurrentDeskPerMonitor</i>, reverting to the default.</p>
<p>*FvwmPager: IsShared</p>
<p>Setting this option tells fvwm to use shared mode, which is designed to work best with <i>DesktopConfiguration shared</i>. In this mode, each desktop shows only the windows and area occupied by the last monitor to view that desktop. Pair this with <i>MonitorLabels</i> to change the desktop of each monitor by clicking on their label.</p>
<p>*FvwmPager: IsNotShared</p>
<p>This setting turns off the previous, <i>IsShared</i>, setting.</p> <h3>DESK STYLES</h3>
<p>These configuration options can be used to configure the look of each desk the pager shows individually. The options all take one or two parameters, The first optional parameter is the <i>desk</i> to configure and the second is the value to set. If the <i>desk</i> is not provided, or a &quot;*&quot; is used, the setting applies to all desktops.</p>
<p>Colorsets are preferred over color names. Once a colorset is configured, the related color settings will have no affect. When using colorsets, the pager will update if the colorset is changed in fvwm. Color names are still supported, and any valid 'X11/rgb.txt' name is accepted. For best results, don’t mix colorsets and color names.</p>
<p>Note setting an option for all desks will override any previous options set, so make sure to set the global options for all desks first, and the individual options for single desks second. For example, to make all desks use colorsets 10 and 11 except desk 2 which uses colorsets 12 and 13, use the following:</p>
 <pre>*FvwmPager: Colorset 10
*FvwmPager: HilightColorset 11
*FvwmPager: Colorset 2 12
*FvwmPager: HilightColorset 2 13</pre> <h3>COLORSETS</h3>
<p>*FvwmPager: Colorset [desk] colorset</p>
<p>Sets the <i>colorset</i> number used by each desktop. This colorset is used for the foreground text in the <i>DeskLabels</i> and <i>MonitorLabels</i>, and the background color for each desktop. The colorset can also set a pixmap to use for the background, or be transparent. This colorset overrides and sets both <i>Fore</i> and <i>Back</i> below.</p>
<p>*FvwmPager: HilightColorset [desk] colorset</p>
<p>Sets the <i>colorset</i> for the highlighted monitor location and labels. The foreground color is used for the text in highlighted labels, and the background sets the color of both the labels and active monitor locations. In addition pixmaps or transparency can be used for the background instead. This colorset overrides and sets both <i>HiFore</i> and <i>HiBack</i> below.</p>
<p>*FvwmPager: WindowColorset [desk] colorset</p>
<p>Sets the <i>colorset</i> the mini windows use. The foreground is used for the border and text labels, while the background color is used for the window itself. If <i>Windows3DBorders</i> is specified, the hilight and shadow colors from the colorset are used to for the 3D beveled borders. Supports pixmaps and transparent colorsets too.</p>
<p>*FvwmPager: FocusColorset [desk] colorset</p>
<p>Sets the <i>colorset</i> for the focused mini window. This is the same as <i>WindowColorset</i>, except it applies to the focus window.</p>
<p>*FvwmPager: WindowColorsets WindowColorset FocusColorset</p>
<p>This option is for backwards compatibility, and sets both the window <i>WindowColorset</i> and the <i>FocusColorset</i> for all desktops. Use the individual commands to set per desktop colorsets.</p>
<p>*FvwmPager: BalloonColorset [desk] colorset</p>
<p>Sets the <i>colorset</i> used for both the foreground, background, and borders of the balloon window.</p> <h3>COLORS</h3>
<p>*FvwmPager: Fore [desk] color</p>
<p>Sets the foreground color, which is used to write desktop labels and to draw the page-grid lines.</p>
<p>*FvwmPager: Back [desk] color</p>
<p>Sets the background color, which is used for the background of each desk.</p><p>For backwards compatibility the option, '*FvwmPager: DeskColor [desk] color', is an alias for this option and works the same.</p> <p>*FvwmPager: HiFore [desk] color</p>
<p>Sets the foreground color the for text used in the highlighted <i>DeskLabels</i> and <i>MonitorLabels</i> if <i>DeskHilight</i> is set.</p>
<p>*FvwmPager: HiBack [desk] color</p>
<p>Sets the background color the for the highlighted labels when using <i>DeskLabels</i> or <i>MonitorLabels</i>, and sets the color used for the location of any active monitors. Has no effect if <i>DeskHilight</i> is not set.</p><p>For backwards compatibility the option, '*FvwmPager: Hilight [desk] color', is an alias for this option and works the same.</p> <p>*FvwmPager: WindowFore [desk] color</p>
<p>Sets the foreground color for the mini windows. This color is used for the borders and any text labels in the windows.</p>
<p>*FvwmPager: WindowBack [desk] color</p>
<p>Sets the background color for the mini windows.</p>
<p>*FvwmPager: FocusFore [desk] color</p>
<p>Same as <i>WindowFore</i>, except it sets the foreground color of the focused window.</p>
<p>*FvwmPager: FocusBack [desk] color</p>
<p>Same as <i>WindowBack</i>, except it sets the background color of the focused window.</p>
<p>*FvwmPager: WindowColors WindowFore WindowBack FocusFore FocusBack</p>
<p>This option is for backwards compatibility, and sets all four colors <i>WindowFore</i>, <i>WindowBack</i>, <i>FocusFore</i>, and <i>FocusBack</i> in a single command for all desktops. Use the individual commands to set per desktop colors.</p>
<p>*FvwmPager: BalloonFore [desk] color</p>
<p>Specifies the color for text in the balloon window. If omitted it defaults to the foreground color for the window being described.</p>
<p>*FvwmPager: BalloonBack [desk] color</p>
<p>Specifies the background color for the balloon window. If omitted it defaults to the background color for the window being described.</p>
<p>*FvwmPager: BalloonBorderColor [desk] color</p>
<p>Sets the color of the balloon window’s border. Defaults to black.</p> <h3>PIXMAPS</h3>
<p>*FvwmPager: Pixmap [desk] pixmap</p>
<p>Sets the <i>pixmap</i> to be used as the background image instead of the <i>Back</i> color for the desktop <i>desk</i>.</p><p>For backwards compatibility the option, '*FvwmPager: DeskPixmap [desk] pixmap', is an alias for this option and works the same.</p> <p>*FvwmPager: HilightPixmap [desk] pixmap</p>
<p>Sets the <i>pixmap</i> to be used as the background image of the active monitor locations instead of 'Hilight' color for the desktop <i>desk</i>.</p>
<p>*FvwmPager: LabelPixmap [desk] True|False</p>
<p>By default pixmaps are drawn in the root window for each desk, which covers the labels. Turning this option off by using <i>False</i>, <i>F</i>, or <i>0</i>, will draw pixmaps only over the virtual desktop window, making the labels easier to see. This option can be turned back on with <i>True</i>, <i>T</i>, or <i>1</i>. Note, disabling this will not work with transparent colorsets.</p> <h3>MISCELLANEOUS</h3>
<p>*FvwmPager: UseSkipList</p>
<p>Tells FvwmPager to not show the windows that are using the WindowListSkip style.</p>
<p>*FvwmPager: StartIconic</p>
<p>Causes the pager to start iconified.</p>
<p>*FvwmPager: NoStartIconic</p>
<p>Causes the pager to start normally. Useful for canceling the effect of the <i>StartIconic</i> option.</p>
<p>*FvwmPager: SolidSeparators</p>
<p>By default the pages of the virtual desktop are separated by dashed lines in the pager window. This option causes FvwmPager to use solid lines instead.</p>
<p>*FvwmPager: NoSeparators</p>
<p>Turns off the lines separating the pages of the virtual desktop.</p> <h2>SENDING COMMANDS</h2>
<p>Using the <i>SendToModule</i> command, <i>FvwmPager</i> can be sent the following list of commands: <b>Monitor</b>, <b>CurrentMonitor</b>, <b>DeskLabels</b>, <b>NoDeskLabels</b>, <b>MonitorLabels</b>, <b>NoMonitorLabels</b>, <b>CurrentDeskPerMonitor</b>, <b>CurrentDeskGlobal</b>, <b>IsShared</b>, and <b>IsNotShared</b>. Each command functions identically to its configuration option, changing the configuration of the running pager.</p>
<p><b>Note</b>: these commands work only on the running instance only, to make any changes permanent, update the relevant config file.</p>
<p>For example, you can tell a running instance of <i>FvwmPager</i> to track a specific monitor by sending it the following command:</p>
 <pre>SendToModule FvwmPager Monitor RandRname</pre> <p>This will either change which monitor is being shown or tell the pager to only show a specific monitor. Note that the special value of <b>none</b> will show all windows on all monitors.</p> <h2>AUTHOR</h2>
<p>Robert Nation <br/> DeskColor patch contributed by Alan Wild <br/> MiniIcons &amp; WindowColors patch contributed by Rob Whapham <br/> Balloons patch by Ric Lister <i></i> &lt;ric@giccs.georgetown.edu&gt; <br/> fvwm-workers: Dominik, Olivier, Hippo and others.</p>
