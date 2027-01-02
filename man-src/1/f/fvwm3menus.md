---
title: "fvwm3menus(1)"
name: "fvwm3menus"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fvwm3menus/"
description: "fvwm3menus – fvwm menus"
---

<p>fvwm3menus – fvwm menus</p> <h2>MENUS</h2>
<p>Before a menu can be opened, it has to be populated with menu items using the <b>AddToMenu</b> command and bound to a key or mouse button with the <b>Key</b>, <b>PointerKey</b> or <b>Mouse</b> command (there are many other ways to invoke a menu too). This is usually done in the configuration file.</p>
<p>Fvwm menus are extremely configurable in look and feel. Even the slightest nuances can be changed to the user’s liking, including the menu item fonts, the background, delays before popping up sub menus, generating menus dynamically and many other features. Please refer to the <b>MenuStyle</b> command to learn more.</p>
<p><b>Types of Menus</b></p>
<p>There are four slightly different types of menus:</p><p>Popup menus can appear everywhere on the screen on their own or attached to a part of a window. The <b>Popup</b> command opens popup menus. If the popup menu was invoked with a mouse button held down, it is closed when the button is released. The item under the pointer is then activated and the associated action is executed.</p>
<p>Normal menus are very similar command, but slightly transient. When invoked by clicking a mouse button, they stay open and can be navigated with no button held. But if invoked by a button press followed by mouse motion, it behaves exactly like a popup menu. The <b>Menu</b> command creates normal menus.</p>
<p>&quot;Sub menus&quot; are menus inside other menus. When a menu item that has the <b>Popup</b> command as its action is selected, the named menu is opened as a sub menu to the parent. Any type of menu can have sub menus.</p>
<p>&quot;Tear off menus&quot; are menus that have been &quot;torn off&quot; their original context on the desktop like a normal window. They are created from other menus by certain key presses or mouse sequences or with the <b>TearMenuOff</b> command from inside a menu.</p> <p><b>Menu Anatomy</b></p>
<p>Menus consist of any number of titles which are inactive menu items that usually appear at the top of the menu, normal items triggering various actions when selected, separator lines between the items, tear off bars (a horizontal broken line) that tear off the menu when selected, and sub menu items indicated with a triangle pointing left or right, depending on the direction in which the sub menu appears. All the above menu items are optional.</p><p>Additionally, if the menu is too long to fit on the screen, the excess menu items are put in a continuation menu and a sub menu with the string &quot;More...&quot; is placed at the bottom of the menu. The &quot;More...&quot; string honors the locale settings.</p>
<p>Finally, there may be a picture running up either side of the menu (a &quot;side bar&quot;).</p> <p><b>Menu Navigation</b></p>
<p>Menus are navigated with the keyboard and the mouse. Many people prefer to use the mouse, but it can be tedious. Keyboard navigation can be much faster. While fvwm displays a menu, it can do nothing else. For example, new windows do not appear before the menu is closed. However, this is not exactly true for tear off menus. See the <b>Tear Off Menus</b> section for details.</p>
<p><b>Mouse Navigation</b></p>
<p>Moving the pointer over a menu selects the item below it. Normally this is indicated by a 3d border around the item, but not all parts of a menu can be selected. Pressing any mouse button while a menu is open by default activates the item below it. Items of a popup menu are also activated by releasing a held mouse button. In case of an item that hides a sub menu, the sub menu is displayed if the pointer hovers over the item long enough or moves close to the triangle indicating the sub menu. This behaviour can be tuned with menu styles.</p><p>Scrolling a mouse wheel over a menu either wraps the pointer along the menu (default), scrolls the menu under the pointer or act as if the menu was clicked depending on the <i>MouseWheel</i> menu style.</p>
<p>Clicking on a selected item activates it - what happens exactly depends on the type of the item.</p>
<p>Clicking on a title, a separator, the side bar, or outside the menu closes the menu (exception: tear off menus can not be closed this way). Pressing mouse button 2 over a menu title or activating a tear off bar creates a tear off menu from the current menu. Clicking on a normal menu item invokes the command that is bound to it, and clicking on a sub menu item either closes all open menus and replaces them with the sub menu or posts the menu (default).</p>
<p>Posting menus is meant to ease mouse navigation. Once a sub menu is posted, only items from that sub menu can be selected. This can be very useful to navigate the menu if the pointer tends to stray off the menu. To unpost the menu and revert back to normal operation, either click on the same sub menu item or press any key.</p> <p><b>Keyboard Navigation</b></p>
<p>Just like with mouse navigation, the item below the pointer is selected. This is achieved by warping the pointer to the menu items when necessary. While a menu is open, all key presses are intercepted by the menu. No other application can get keyboard input (although this is not the case for tear off menus).</p><p>Items can be selected directly by pressing a hotkey that can be configured individually for each menu item. The hotkey is indicated by underlining it in the menu item label. With the <i>AutomaticHotkeys</i> menu style fvwm automatically assigns hotkeys to all menu items.</p>
<p>The most basic keys to navigate through menus are the cursor keys (move up or down one item, enter or leave a sub menu),</p>
<p>(activate item) and</p>
<p>(close menu). Numerous other keys can be used to navigate through menus by default:</p>
<p><i>Enter</i>, <i>Return</i>, <i>Space</i> activate the current item.</p>
<p><i>Escape</i>, <i>Delete</i>, <i>Ctrl-G</i> exit the current sequence of menus or destroy a tear off menu.</p>
<p><i>J</i>, <i>N</i>, <i>Cursor-Down</i>, <i>Tab</i>, <i>Meta-Tab</i>, <i>Ctrl-F</i>, move to the next item.</p>
<p><i>K</i>, <i>P</i>, <i>Cursor-Up</i>, <i>Shift-Tab</i>, <i>Shift-Meta-Tab</i>, <i>Ctrl-B</i>, move to the prior item.</p>
<p><i>L</i>, <i>Cursor-Right</i>, <i>F</i> enter a sub menu.</p>
<p><i>H</i>, <i>Cursor-Left</i>, <i>B</i> return to the prior menu.</p>
<p><i>Ctrl-Cursor-Up</i>, <i>Ctrl-K</i> <i>Ctrl-P</i>, <i>Shift-Ctrl-Meta-Tab</i>, <i>Page-Up</i> move up five items.</p>
<p><i>Ctrl-Cursor-Down</i>, <i>Ctrl-J</i> <i>Ctrl-N</i>, <i>Ctrl-Meta-Tab</i> <i>Page-Down</i> move down five items.</p>
<p><i>Shift-P</i>, <i>Home</i>, <i>Shift-Cursor-Up</i>, <i>Ctrl-A</i> move to the first item.</p>
<p><i>Shift-N</i>, <i>End</i>, <i>Shift-Cursor-Down</i>, <i>Ctrl-E</i> move to the last item.</p>
<p><i>Meta-P</i>, <i>Meta-Cursor-Up</i>, <i>Ctrl-Cursor-Left</i>, <i>Shift-Ctrl-Tab</i>, move up just below the next separator.</p>
<p><i>Meta-N</i>, <i>Meta-Cursor-Down</i>, <i>Ctrl-Cursor-Right</i>, <i>Ctrl-Tab</i>, move down just below the next separator.</p>
<p><i>Insert</i> opens the &quot;More...&quot; sub menu if any.</p>
<p><i>Backspace</i> tears off the menu.</p> <p><b>Menu Bindings</b></p>
<p>The keys and mouse buttons used to navigate the menu can be configured using the <b>Key</b> and <b>Mouse</b> commands with the special context 'M', possible combined with 'T' for the menu title, 'I' for other menu items, 'S' for any border or sidepic, '[' for left border including a left sidepic, ']' for right border including a right sidepic, '-' for top border, '_' for bottom border. The menu context uses its own set of actions that can be bound to keys and mouse buttons. These are _MenuClose_, <i>MenuCloseAndExec</i>, <i>MenuEnterContinuation</i>, <i>MenuEnterSubmenu</i>, <i>MenuLeaveSubmenu</i>, <i>MenuMoveCursor</i>, <i>MenuCursorLeft</i>, <i>MenuCursorRight</i>, <i>MenuSelectItem</i>, <i>MenuScroll</i> and <i>MenuTearOff</i>.</p><p>It is not possible to override the key Escape with no modifiers for closing the menu. Neither is it possible to undefine mouse button 1, the arrow keys or the enter key for minimal navigation.</p>
<p><b>MenuClose</b> exits from the current sequence of menus or destroys a tear off menu.</p>
<p><b>MenuCloseAndExec</b> exits from the current sequence of menus or destroys a tear off menu and executes the rest of the line as a command.</p>
<p><b>MenuEnterContinuation</b> opens the &quot;More...&quot; sub menu if any.</p>
<p><b>MenuEnterSubmenu</b> enters a sub menu.</p>
<p><b>MenuLeaveSubmenu</b> returns to the prior menu.</p>
<p><b>MenuMoveCursor</b> <i>n</i> [<i>m</i>] moves the selection to another item. If the first argument is zero the second argument specifies an absolute item in the menu to move the pointer to. Negative items are counted from the end of the menu. If the first argument is non-zero, the second argument must be omitted, and the first argument specifies a relative change in the selected item. The positions may be suffixed with a 's' to indicate that the items should refer only to the first items after separators.</p>
<p><b>MenuCursorLeft</b> enters a sub menu with the <i>SubmenusLeft</i> menu style, and returns to the prior menu with the <i>SubmenusRight</i> menu style.</p>
<p><b>MenuCursorRight</b> enters a sub menu with the <i>SubmenusRight</i> menu style, and returns to the prior menu with the <i>SubmenusLeft</i> menu style.</p>
<p><b>MenuSelectItem</b> triggers the action for the menu item.</p>
<p><b>MenuScroll </b><i>n</i> performs menu scrolling according to the <i>MouseWheel</i> menu style with <i>n</i> items. The distance can be suffixed with an 's' to indicate the items should refer only to the first items after separators.</p>
<p><b>MenuTearOff</b> turns a normal menu into a &quot;torn off&quot; menu. See <b>Tear</b> <b>Off Menus</b> for details.</p> <p><b>Tear Off Menus</b></p>
<p>A tear off menu is any menu that has been &quot;torn off&quot; the window it was attached to and pinned to the root window. There are three ways to tear off a menu: click on the menu title with mouse button 2, press</p><p>in the menu or activate its tear off bar (a horizontal bar with a broken line). Tear off bars must be added to the menu as any other item by assigning them the command <b>TearMenuOff</b>.</p>
<p>The builtin tear off actions can be overridden by undefining the builtin menu actions bound to tear off. To remove the builtin mouse button 2 binding, use:</p>
 <pre>Mouse 2 MT A -</pre> <p>and to remove the builtin backspace binding, use:</p>
 <pre>Key Backspace M A -</pre> <p>See the section <b>Menu Bindings</b> for details on how to assign other bindings for tear off.</p>
<p>Note that prior to fvwm 2.5.20 the tear off mouse bindings were redefined in different way, which no longer work.</p>
<p>The window containing the menu is placed as any other window would be. If you find it confusing to have your tear off menus appear at random positions on the screen, put this line in your configuration file:</p>
 <pre>Style fvwm_menu UsePPosition</pre> <p>To remove borders and buttons from a tear-off menu but keep the menu title, you can use</p>
 <pre>Style fvwm_menu !Button 0, !Button 1
Style fvwm_menu !Button 2, !Button 3
Style fvwm_menu !Button 4, !Button 5
Style fvwm_menu !Button 6, !Button 7
Style fvwm_menu !Button 8, !Button 9
Style fvwm_menu Title, HandleWidth 0</pre> <p>A tear off menu is a cross breeding between a window and a menu. The menu is swallowed by a window and its title is stripped off and displayed in the window title. The main advantage is that the menu becomes permanent - activating an item does not close the menu. Therefore, it can be used multiple times without reopening it. To destroy such a menu, close its window or press the Escape key.</p>
<p>Tear off menus behave somewhat differently than normal menus and windows. They do not take the keyboard focus, but while the pointer is over one of them, all key presses are sent to the menu. Other fvwm key bindings are disabled as long as the pointer is inside the tear off menu or one of its sub menus. When the pointer leaves this area, all sub menus are closed immediately. Note that the window containing a tear off menu is never hilighted as if it had the focus.</p>
<p>A tear off menu is an independent copy of the menu it originated from. As such, it is not affected by adding items to that menu or changing its menu style.</p>
<p>To create a tear off menu without opening the normal menu first, the option <i>TearOffImmediately</i> can be added to the <b>Menu</b> or <b>Popup</b> command.</p> <h3>Building menu contents</h3>
<p><b>AddToMenu</b> <i>menu-name</i> [<i>menu-label</i> <i>action</i>]</p>
<p>Begins or adds to a menu definition. Typically a menu definition looks like this:</p> <pre>AddToMenu Utilities Utilities Title
 + Xterm           Exec  exec xterm -e tcsh
 + Rxvt            Exec  exec rxvt
 + &quot;Remote Logins&quot; Popup Remote-Logins
 + Top             Exec  exec rxvt -T Top -n Top -e top
 + Calculator      Exec  exec xcalc
 + Xman            Exec  exec xman
 + Xmag            Exec  exec xmag
 + emacs           Exec  exec xemacs
 + Mail            MailFunction xmh &quot;-font fixed&quot;
 + &quot;&quot;              Nop
 + Modules         Popup Module-Popup
 + &quot;&quot;              Nop
 + Exit Fvwm       Popup Quit-Verify</pre> <p>The menu could be invoked via</p>
 <pre>Mouse 1 R A Menu Utilities Nop</pre> <p>or</p>
 <pre>Mouse 1 R A Popup Utilities</pre> <p>There is no end-of-menu symbol. Menus do not have to be defined in a contiguous region of the <i>config</i> file. The quoted (or first word) portion in the above examples is the menu label, which appears in the menu when the user pops it up. The remaining portion is an fvwm command which is executed if the user selects that menu item. An empty menu-label (&quot;&quot;) and the <b>Nop</b> function are used to insert a separator into the menu.</p>
<p>The keywords <i>DynamicPopUpAction</i> and <i>DynamicPopDownAction</i> have a special meaning when used as the name of a menu item. The action following the keyword is executed whenever the menu is popped up or down. This way you can implement dynamic menus. It is even possible to destroy itself with <b>DestroyMenu</b> and the rebuild from scratch. When the menu has been destroyed (unless you used the <i>recreate</i> option when destroying the menu), do not forget to add the dynamic action again.</p>
<p>Note: Do not trigger actions that require user interaction. They may fail and may screw up your menus. See the <b>Silent</b> command.</p>
<p><b>Warning</b> Do not issue <b>MenuStyle</b> commands as dynamic menu actions. Chances are good that this crashes fvwm.</p>
<p>The keyword <i>Greyed</i> will still render the menu item, but will grey it out making the option unselectable.</p>
<p>There are several configurable scripts installed together with fvwm for automatic menu generation. They have their own man pages. Some of them, specifically <b>fvwm-menu-directory</b> and <b>fvwm-menu-desktop</b>, may be used with <i>DynamicPopupAction</i> to create a directory listing or GNOME/KDE application listing.</p>
<p>Example (File browser):</p>
 <pre># You can find the shell script fvwm_make_browse_menu.sh
# in the utils/ directory of the distribution.
AddToMenu BrowseMenu
+ DynamicPopupAction PipeRead \
'fvwm_make_browse_menu.sh BrowseMenu'</pre> <p>Example (Picture menu):</p>
 <pre># Build a menu of all .jpg files in
# $HOME/Pictures
AddToMenu JpgMenu foo title
+ DynamicPopupAction Function MakeJpgMenu
AddToFunc MakeJpgMenu
+ I DestroyMenu recreate JpgMenu
+ I AddToMenu JpgMenu Pictures Title
+ I PipeRead 'for i in $HOME/Pictures/*.jpg; \
do echo AddToMenu JpgMenu &quot;`basename $i`&quot; Exec xv $i; done'</pre> <p>The keyword <i>MissingSubmenuFunction</i> has a similar meaning. It is executed whenever you try to pop up a sub menu that does not exist. With this function you can define and destroy menus on the fly. You can use any command after the keyword, but if the name of an item (that is a submenu) defined with <b>AddToFunc</b> follows it, fvwm executes this command:</p>
 <pre>Function &lt;function-name&gt; &lt;submenu-name&gt;</pre> <p>i.e. the name is passed to the function as its first argument and can be referred to with &quot;$0&quot;.</p>
<p>The <b>fvwm-menu-directory</b> script mentioned above may be used with <i>MissingSubmenuFunction</i> to create an up to date recursive directory listing.</p>
<p>Example:</p>
 <pre># There is another shell script fvwm_make_directory_menu.sh
# in the utils/ directory of the distribution. To use it,
# define this function in your configuration file:
DestroyFunc MakeMissingDirectoryMenu
AddToFunc MakeMissingDirectoryMenu
+ I PipeRead fvwm_make_directory_menu.sh $0
DestroyMenu SomeMenu
AddToMenu SomeMenu
+ MissingSubmenuFunction MakeMissingDirectoryMenu
+ &quot;Root directory&quot; Popup /</pre> <p>This is another implementation of the file browser that uses sub menus for subdirectories.</p>
<p>Titles can be used within the menu. If you add the option <i>top</i> behind the keyword <b>Title</b>, the title is added to the top of the menu. If there was a title already, it is overwritten.</p>
 <pre>AddToMenu Utilities Tools Title top</pre> <p>All text up to the first Tab in the menu label is aligned to the left side of t the menu, all text right of the first is aligned to the left in a second column and all text thereafter is placed right aligned in the third column. All other s are replaced by spaces. Note that you can change this format with the <i>ItemFormat</i> option of the <b>MenuStyle</b> command.</p>
<p>If the menu-label contains an ampersand ('&amp;'), the next character is taken as a hot-key for the menu item. Hot-keys are underlined in the label. To get a literal '&amp;', insert &quot;&amp;&amp;&quot;. Pressing the hot-key moves through the list of menu items with this hot-key or selects an item that is the only one with this hot-key.</p>
<p>If the menu-label contains a sub-string which is set off by stars, then the text between the stars is expected to be the name of an image file to insert in the menu. To get a literal '<b>', insert &quot;</b>*&quot;. For example</p>
 <pre>+ Calculator*xcalc.xpm* Exec exec xcalc</pre> <p>inserts a menu item labeled &quot;Calculator&quot; with a picture of a calculator above it. The following:</p>
 <pre>+ *xcalc.xpm*           Exec exec xcalc</pre> <p>Omits the &quot;Calculator&quot; label, but leaves the picture.</p>
<p>If the menu-label contains a sub-string which is set off by percent signs, then the text between the percent signs is expected to be the name of image file (a so called mini icon to insert to the left of the menu label. A second mini icon that is drawn at the right side of the menu can be given in the same way. To get a literal '%', insert &quot;%%&quot;. For example</p>
 <pre>+ Calculator%xcalc.xpm% Exec exec xcalc</pre> <p>inserts a menu item labeled &quot;Calculator&quot; with a picture of a calculator to the left. The following:</p>
 <pre>+ %xcalc.xpm%           Exec exec xcalc</pre> <p>Omits the &quot;Calculator&quot; label, but leaves the picture. The pictures used with this feature should be small (perhaps 16x16).</p>
<p>If the menu-name (not the label) contains a sub-string which is set off by at signs ('@'), then the text between them is expected to be the name of an image file to draw along the left side of the menu (a side pixmap). You may want to use the <i>SidePic</i> option of the <b>MenuStyle</b> command instead. To get a literal '@', insert &quot;@@&quot;. For example</p>
 <pre>AddToMenu StartMenu@linux-menu.xpm@</pre> <p>creates a menu with a picture in its bottom left corner.</p>
<p>If the menu-name also contains a sub-string surrounded by '^'s, then the text between '^'s is expected to be the name of an X11 color and the column containing the side picture is colored with that color. You can set this color for a menu style using the <i>SideColor</i> option of the <b>MenuStyle</b> command. To get a literal '^', insert &quot;^^&quot;. Example:</p>
 <pre>AddToMenu StartMenu@linux-menu.xpm@^blue^</pre> <p>creates a menu with a picture in its bottom left corner and colors with blue the region of the menu containing the picture.</p>
<p>In all the above cases, the name of the resulting menu is name specified, stripped of the substrings between the various delimiters.</p> <p><b>DestroyMenu</b> [recreate] <i>menu</i></p>
<p>Deletes a menu, so that subsequent references to it are no longer valid. You can use this to change the contents of a menu during an fvwm session. The menu can be rebuilt using <b>AddToMenu</b>. The optional parameter <i>recreate</i> tells fvwm not to throw away the menu completely but to throw away all the menu items (including the title).</p> <pre>DestroyMenu Utilities</pre> <p><b>Title</b></p>
<p>Does nothing. It is used to insert a title line in a popup or menu.</p> <h3>Commands that open menus</h3>
<p><b>Menu</b> <i>menu-name</i> [<i>position</i>] [<i>double-click-action</i>]</p>
<p>Causes a previously defined menu to be popped up in a sticky manner. That is, if the user invokes the menu with a click action instead of a drag action, the menu stays up. The command <i>double-click-action</i> is invoked if the user double-clicks a button (or hits the key rapidly twice if the menu is bound to a key) when bringing up the menu. If the double click action is not specified, double clicking on the menu does nothing. However, if the menu begins with a menu item (i.e. not with a title or a separator) and the double click action is not given, double clicking invokes the first item of the menu (but only if the pointer really was over the item).</p><p>The pointer is warped to where it was when the menu was invoked if it was both invoked and closed with a keystroke.</p>
<p>The <i>position</i> arguments allow placement of the menu somewhere on the screen, for example centered on the visible screen or above a title bar. Basically it works like this: you specify a <i>context-rectangle</i> and an offset to this rectangle by which the upper left corner of the menu is moved from the upper left corner of the rectangle. The <i>position</i> arguments consist of several parts:</p>
<p>[<i>context-rectangle</i>] <i>x</i> <i>y</i> [<i>special options</i>]</p>
<p>The <i>context-rectangle</i> can be one of:</p>
<p><i>Root</i></p>
<p>the root window of the current screen.</p>
<p><i>Monitor</i></p>
<p>the area of the current RandR screen.</p>
<p><i>Mouse</i></p>
<p>a 1x1 rectangle at the mouse position.</p>
<p><i>Window</i></p>
<p>the frame of the context window.</p>
<p><i>Interior</i></p>
<p>the inside of the context window.</p>
<p><i>Title</i></p>
<p>the title of the context window or icon.</p>
<p><i>Button&lt;n&gt;</i></p>
<p>button &lt;n&gt; of the context window.</p>
<p><i>Icon</i></p>
<p>the icon of the context window.</p>
<p><i>Menu</i></p>
<p>the current menu.</p>
<p><i>Item</i></p>
<p>the current menu item.</p>
<p><i>Context</i></p>
<p>the current window, menu or icon.</p>
<p><i>This</i></p>
<p>whatever widget the pointer is on (e.g. a corner of a window or the root window).</p>
<p><i>Rectangle</i> &lt;_geometry_&gt;</p>
<p>the rectangle defined by &lt;_geometry_&gt; in X geometry format. Width and height default to 1 if omitted.</p><p>If the context-rectangle is omitted or invalid (e.g. &quot;item&quot; on a window), &quot;Mouse&quot; is the default. Note that not all of these make sense under all circumstances (e.g. &quot;Icon&quot; if the pointer is on a menu).</p>
<p>The offset values <i>x</i> and <i>y</i> specify how far the menu is moved from its default position. By default, the numeric value given is interpreted as a percentage of the context rectangle’s width (height), but with a trailing '<i>m</i>' the menu’s width (height) is used instead. Furthermore a trailing '<i>p</i>' changes the interpretation to mean pixels.</p>
<p>Instead of a single value you can use a list of values. All additional numbers after the first one are separated from their predecessor by their sign. Do not use any other separators.</p>
<p>If <i>x</i> or <i>y</i> are prefixed with &quot;'<i>o</i>&lt;number&gt;&quot; where &lt;number&gt; is an integer, the menu and the rectangle are moved to overlap at the specified position before any other offsets are applied. The menu and the rectangle are placed so that the pixel at &lt;number&gt; percent of the rectangle’s width/height is right over the pixel at &lt;number&gt; percent of the menu’s width/height. So &quot;o0&quot; means that the top/left borders of the menu and the rectangle overlap, with &quot;o100&quot; it’s the bottom/right borders and if you use &quot;o50&quot; they are centered upon each other (try it and you will see it is much simpler than this description). The default is &quot;o0&quot;. The prefix &quot;o&lt;number&gt;&quot; is an abbreviation for &quot;+&lt;number&gt;-&lt;number&gt;m&quot;.</p>
<p>A prefix of '<i>c</i>' is equivalent to &quot;o50&quot;. Examples:</p>
 <pre># window list in the middle of the screen
WindowList Root c c
# menu to the left of a window
Menu name window -100m c+0
# popup menu 8 pixels above the mouse pointer
Popup name mouse c -100m-8p
# somewhere on the screen
Menu name rectangle 512x384+1+1 +0 +0
# centered vertically around a menu item
AddToMenu foobar-menu
 + &quot;first item&quot; Nop
 + &quot;special item&quot; Popup &quot;another menu&quot; item +100 c
 + &quot;last item&quot; Nop
# above the first menu item
AddToMenu foobar-menu
 + &quot;first item&quot; Popup &quot;another menu&quot; item +0 -100m</pre> <p>Note that you can put a sub menu far off the current menu so you could not reach it with the mouse without leaving the menu. If the pointer leaves the current menu in the general direction of the sub menu the menu stays up.</p> <p><i>Special options</i></p> <p>To create a tear off menu without opening the normal menu, add the option <i>TearOffImmediately</i>. Normally the menu opens in normal state for a split second before being torn off. As tearing off places the menu like any other window, a position should be specified explicitly:</p>
 <pre># Forbid fvwm to place the menu window
Style &lt;name of menu&gt; UsePPosition
# Menu at top left corner of screen
Menu Root 0p 0p TearOffImmediately</pre> <p>The <i>Animated</i> and <i>Mwm</i> or <i>Win</i> menu styles may move a menu somewhere else on the screen. If you do not want this you can add <i>Fixed</i> as an option. This might happen for example if you want the menu always in the top right corner of the screen.</p>
<p>Where do you want a menu to appear when you click on its menu item? The default is to place the title under the cursor, but if you want it where the position arguments say, use the <i>SelectInPlace</i> option. If you want the pointer on the title of the menu, use <i>SelectWarp</i> too. Note that these options apply only if the <i>PopupAsRootMenu</i> <b>MenuStyle</b> option is used.</p>
<p>The pointer is warped to the title of a sub menu whenever the pointer would be on an item when the sub menu is popped up (<i>fvwm</i> menu style) or never warped to the title at all (<i>Mwm</i> or <i>Win</i> menu styles). You can force (forbid) warping whenever the sub menu is opened with the <i>WarpTitle</i> (<i>NoWarp</i>) option.</p>
<p>Note that the <i>special-options</i> do work with a normal menu that has no other position arguments.</p> <p><b>Popup</b> <i>PopupName</i> [<i>position</i>] [<i>default-action</i>]</p>
<p>This command has two purposes: to bind a menu to a key or mouse button, and to bind a sub menu into a menu. The formats for the two purposes differ slightly. The <i>position</i> arguments are the same as for <b>Menu</b>. The command <i>default-action</i> is invoked if the user clicks a button to invoke the menu and releases it immediately again (or hits the key rapidly twice if the menu is bound to a key). If the default action is not specified, double clicking on the menu does nothing. However, if the menu begins with a menu item (i.e. not with a title or a separator) and the default action is not given, double clicking invokes the first item of the menu (but only if the pointer really was over the item).</p><p>To bind a previously defined pop-up menu to a key or mouse button:</p>
<p>The following example binds mouse buttons 2 and 3 to a pop-up called &quot;Window Ops&quot;. The menu pops up if the buttons 2 or 3 are pressed in the window frame, side-bar, or title-bar, with no modifiers (none of shift, control, or meta).</p>
 <pre>Mouse 2 FST N Popup &quot;Window Ops&quot;
Mouse 3 FST N Popup &quot;Window Ops&quot;</pre> <p>Pop-ups can be bound to keys through the use of the <b>Key</b> command. Pop-ups can be operated without using the mouse by binding to keys and operating via the up arrow, down arrow, and enter keys.</p>
<p>To bind a previously defined pop-up menu to another menu, for use as a sub menu:</p>
<p>The following example defines a sub menu &quot;Quit-Verify&quot; and binds it into a main menu, called &quot;RootMenu&quot;:</p>
 <pre>AddToMenu Quit-Verify
 + &quot;Really Quit Fvwm?&quot; Title
 + &quot;Yes, Really Quit&quot;  Quit
 + &quot;Restart Fvwm&quot;      Restart
 + &quot;&quot;                  Nop
 + &quot;No, Don't Quit&quot;    Nop
AddToMenu RootMenu &quot;Root Menu&quot; Title
 + &quot;Open XTerm Window&quot; Popup NewWindowMenu
 + &quot;Login as Root&quot;     Exec exec xterm -T Root -n Root -e su -
 + &quot;Login as Anyone&quot;   Popup AnyoneMenu
 + &quot;Remote Hosts&quot;      Popup HostMenu
 + &quot;&quot;                  Nop
 + &quot;X utilities&quot;       Popup Xutils
 + &quot;&quot;                  Nop
 + &quot;Fvwm Modules&quot;      Popup Module-Popup
 + &quot;Fvwm Window Ops&quot;   Popup Window-Ops
 + &quot;&quot;                  Nop
 + &quot;Previous Focus&quot;    Prev (AcceptsFocus) Focus
 + &quot;Next Focus&quot;        Next (AcceptsFocus) Focus
 + &quot;&quot;                  Nop
 + &quot;Refresh screen&quot;    Refresh
 + &quot;&quot;                  Nop
 + &quot;Reset X defaults&quot;  Exec xrdb -load \
                 $HOME/.Xdefaults
 + &quot;&quot;                  Nop
 + &quot;&quot;                  Nop
 + Quit                Popup Quit-Verify</pre> <p>Popup differs from <b>Menu</b> in that pop-ups do not stay up if the user simply clicks. These are popup-menus, which are a little hard on the wrist. <b>Menu</b> menus stay up on a click action. See the <b>Menu</b> command for an explanation of the interactive behavior of menus. A menu can be open up to ten times at once, so a menu may even use itself or any of its predecessors as a sub menu.</p> <p><b>TearMenuOff</b></p>
<p>When assigned to a menu item, it inserts a tear off bar into the menu (a horizontal broken line). Activating that item tears off the menu. If the menu item has a label, it is shown instead of the broken line. If used outside menus, this command does nothing. Examples:</p> <pre>AddToMenu WindowMenu
+ I &quot;&quot; TearMenuOff
AddToMenu RootMenu
+ I &quot;click here to tear me off&quot; TearMenuOff</pre> <h3>Menu style commands</h3>
<p>Menu styles describe the looks and behaviour like normal styles do for windows. Menu styles are assigned to individual or all menus, and changing the menu style immediately affects all menus that use it. (If a menu style is used from within a menu, the changes are applied the next time an affected menu is opened.)</p>
<p><b>ChangeMenuStyle</b> <i>menustyle</i> <i>menu</i> ...</p>
<p>Changes the menu style of <i>menu</i> to <i>menustyle</i>. You may specify more than one menu in each call of <b>ChangeMenuStyle</b>.</p>
<p><b>CopyMenuStyle</b> <i>orig-menustyle</i> <i>dest-menustyle</i></p>
<p>Copy <i>orig-menustyle</i> to <i>dest-menustyle</i>, where <i>orig-menustyle</i> is an existing menu style. If the menu style <i>dest_menustyle</i> does not exist, then it is created.</p>
<p><b>DestroyMenuStyle</b> <i>menustyle</i></p>
<p>Deletes the menu style named <i>menustyle</i> and changes all menus using this style to the default style, you cannot destroy the default menu style.</p> <pre>DestroyMenuStyle pixmap1</pre> <p><b>MenuStyle</b> <i>stylename</i> [<i>options</i>]</p>
<p>Sets a new menu style or changes a previously defined style. The <i>stylename</i> is the style name; if it contains spaces or tabs it has to be quoted. The name &quot;<b>&quot; is reserved for the default menu style. The</b> <b>default menu style is used for every menu-like object (e.g. the window</b> <b>created by the *WindowList</b> command) that had not be assigned a style using the <b>ChangeMenuStyle</b>. See also <b>DestroyMenuStyle</b>. When using monochrome color options are ignored.</p><p><i>options</i> is a comma separated list containing some of the keywords Fvwm / Mwm / Win, BorderWidth, HilightBack / !HilightBack, HilightTitleBack, ActiveFore / !ActiveFore, MenuColorset, ActiveColorset, GreyedColorset, TitleColorset, Hilight3DThick / Hilight3DThin / Hilight3DOff, Hilight3DThickness, Animation / !Animation, Font, TitleFont, PopupDelay, PopupOffset, TitleWarp / !TitleWarp, TitleUnderlines0 / TitleUnderlines1 / TitleUnderlines2, SeparatorsLong / SeparatorsShort, TrianglesSolid / TrianglesRelief, PopupImmediately / PopupDelayed, PopdownImmediately / PopdownDelayed, PopupActiveArea, DoubleClickTime, SidePic, SideColor, PopupAsRootMenu / PopupAsSubmenu / PopupIgnore / PopupClose, RemoveSubmenus / HoldSubmenus, SubmenusRight / SubmenusLeft, SelectOnRelease, ItemFormat, VerticalItemSpacing, VerticalMargins, VerticalTitleSpacing, AutomaticHotkeys / !AutomaticHotkeys, UniqueHotkeyActivatesImmediate / !UniqueHotkeyActivatesImmediate, MouseWheel, ScrollOffPage / !ScrollOffPage, TrianglesUseFore / !TrianglesUseFore, Translucent / !Translucent.</p>
<p>In the above list some options are listed as option pairs or triples with a '/' in between. These options exclude each other. All paired options can be negated to have the effect of the counterpart option by prefixing ! to the option.</p>
<p><i>Fvwm</i>, <i>Mwm</i>, <i>Win</i> reset all options to the style with the same name in former versions of fvwm. The default for new menu styles is <i>Fvwm</i> style. These options override all others except <i>HilightBack</i>, <i>ActiveFore</i> and <i>PopupDelay</i>, so they should be used only as the first option specified for a menu style or to reset the style to defined behavior. The same effect can be created by setting all the other options one by one.</p>
<p><i>Mwm</i> and <i>Win</i> style menus popup sub menus automatically. <i>Win</i> menus indicate the current menu item by changing the background to dark. <i>Fvwm</i> sub menus overlap the parent menu, <i>Mwm</i> and <i>Win</i> style menus never overlap the parent menu.</p>
<p><i>Fvwm</i> style is equivalent to !HilightBack, Hilight3DThin, !ActiveFore, !Animation, Font, PopupOffset 0 67, TitleWarp, TitleUnderlines1, SeparatorsShort, TrianglesRelief, PopupDelayed, PopdownDelayed, PopupDelay 150, PopdownDelay 150, PopupAsSubmenu, HoldSubmenus, SubmenusRight, BorderWidth 2, !AutomaticHotkeys, UniqueHotkeyActivatesImmediate, PopupActiveArea 75.</p>
<p><i>Mwm</i> style is equivalent to !HilightBack, Hilight3DThick, !ActiveFore, !Animation, Font, PopupOffset -3 100, !TitleWarp, TitleUnderlines2, SeparatorsLong, TrianglesRelief, PopupImmediately, PopdownDelayed, PopdownDelay 150, PopupAsSubmenu, HoldSubmenus, SubmenusRight, BorderWidth 2, UniqueHotkeyActivatesImmediate, !AutomaticHotkeys, PopupActiveArea 75.</p>
<p><i>Win</i> style is equivalent to HilightBack, Hilight3DOff, ActiveFore, !Animation, Font, PopupOffset -5 100, !TitleWarp, TitleUnderlines1, SeparatorsShort, TrianglesSolid, PopupImmediately, PopdownDelayed, PopdownDelay 150, PopupAsSubmenu, RemoveSubmenus, SubmenusRight, BorderWidth 2, UniqueHotkeyActivatesImmediate, !AutomaticHotkeys, PopupActiveArea 75.</p>
<p><i>BorderWidth</i> takes the thickness of the border around the menus in pixels. It may be zero to 50 pixels. The default is 2. Using an invalid value reverts the border width to the default.</p>
<p><i>HilightBack</i> and <i>!HilightBack</i> switch hilighting the background of the selected menu item on and off. The <i>ActiveColorset</i> background color is used for the hilighting.</p>
<p><i>HilightTitleBack</i> switches hilighting the background of menu titles on. The <i>TitleColorset</i> background color is used for the hilighting.</p>
<p><i>ActiveFore</i> and <i>!ActiveFore</i> switch hilighting the foreground of the selected menu item on and off. The <i>ActiveColorset</i> foreground color is used for the hilighting.</p>
<p><i>MenuColorset</i> controls the colorset used to color the menu. If the colorset has a pixmap or gradient defined, this is used as the background of the menu. The shape mask from the colorset is used to shape the menu. Please refer to the <b>Colorsets</b> section for details about colorsets.</p>
<p><i>ActiveColorset</i> controls the color of the active menu item, provided the <i>HilightBack</i> or <i>ActiveFore</i> menu styles are used. If specified, the hilight and shadow colors from the colorset are used too. The pixmap and shape mask from the colorset are not used. Hilighting the background or foreground can be turned off individually with the <i>!ActiveFore</i> or <i>!HilightBack</i> menu styles.</p>
<p><i>GreyedColorset</i> works exactly like <i>MenuColorset</i>, but the foreground from the colorset replaces the color given with the <i>Greyed</i> menu style. No other parts of the colorset are used.</p>
<p><i>TitleColorset</i> works exactly like <i>MenuColorset</i>, but is used only for menu titles.</p>
<p><i>Translucent</i> controls a pseudo transparent effect that uses a image of the desktop under the menu as its background image. This option takes one value that is a number between 0 (fully translucent) and 100 (not translucent), which is the percent of the translucency. Use <i>!Translucent</i> (or no additional value) to turn the effect off. The translucent effect only applies to normal menus and does not apply to &quot;torn off&quot; menus. Note, only the menu background is translucent, the <i>HilightBack</i> of the active item and <i>HilightTitleBack</i> of the title are not. To have a fully translucent menu use the following.</p>
 <pre>MenuStyle * Translucent 60, !HilightBack, !HilightTitleBack, ActiveFore</pre> <p><i>Hilight3DThick</i>, <i>Hilight3DThin</i> and <i>Hilight3DOff</i> determine if the selected menu item is hilighted with a 3D relief. Thick reliefs are two pixels wide, thin reliefs are one pixel wide.</p>
<p><i>Hilight3DThickness</i> takes one numeric argument that may be between -50 and +50 pixels. With negative values the menu item gets a pressed in look. The above three commands are equivalent to a thickness of 2, 1 and 0.</p>
<p><i>Animation</i> and <i>!Animation</i> turn menu animation on or off. When animation is on, sub menus that do not fit on the screen cause the parent menu to be shifted to the left so the sub menu can be seen.</p>
<p><i>Font</i> and <i>TitleFont</i> take a font name as an argument. If a font by this name exists it is used for the text of all menu items. If it does not exist or if the name is left blank the built-in default is used. If a <i>TitleFont</i> is given, it is used for all menu titles instead of the normal font.</p>
<p><i>PopupDelay</i> requires one numeric argument. This value is the delay in milliseconds before a sub menu is popped up when the pointer moves over a menu item that has a sub menu. If the value is zero no automatic pop up is done. If the argument is omitted the built-in default is used. Note that the popup delay has no effect if the <i>PopupImmediately</i> option is used since sub menus pop up immediately then.</p>
<p><i>PopupImmediately</i> makes menu items with sub menus pop up it up as soon as the pointer enters the item. The <i>PopupDelay option</i> is ignored then. If <i>PopupDelayed</i> is used fvwm looks at the <i>PopupDelay</i> option if or when this automatic popup happens.</p>
<p><i>PopdownDelay</i> works exactly like <i>PopupDelay</i> but determines the timeout of the <i>PopupDelayed</i> style.</p>
<p><i>PopdownImmediately</i> makes sub menus vanish as soon as the pointer leaves the sub menu and the correspondent item in the parent menu. With the opposite option <i>PopdownDelayed</i> the sub menu only pops down after the time specified with the <i>PopdownDelay</i> option. This comes handy when the pointer often strays off the menu item when trying to move into the sub menu. Whenever there is a conflict between the <i>PopupImmediately</i>, <i>PopupDelayed</i>, <i>PopupDelay</i> styles and the <i>PopdownImmediately</i>, <i>PopdownDelayed</i>, <i>PopdownDelay</i> styles, the <i>Popup...</i> styles win when using mouse navigation and the <i>Popdown...</i> styles win when navigating with the keyboard.</p>
<p><i>PopupOffset</i> requires two integer arguments. Both values affect where sub menus are placed relative to the parent menu. If both values are zero, the left edge of the sub menu overlaps the left edge of the parent menu. If the first value is non-zero the sub menu is shifted that many pixels to the right (or left if negative). If the second value is non-zero the menu is moved by that many percent of the parent menu’s width to the right or left.</p>
<p><i>PopupActiveArea</i> requires an integer value between 51 and 100. Normally, when the pointer is over a menu item with a sub menu and the pointer enters the area that starts at 75% of the menu width, the sub menu is shown immediately. This percentage can be changed with <i>PopupActiveArea</i>. Setting this value to 100 disables this kind of automatic popups altogether. The default value is restored if no or an invalid value is given.</p>
<p><i>TitleWarp</i> and <i>!TitleWarp</i> affect if the pointer warps to the menu title when a sub menu is opened or not. Note that regardless of this setting the pointer is not warped if the menu does not pop up under the pointer.</p>
<p><i>TitleUnderlines0</i>, <i>TitleUnderlines1</i> and <i>TitleUnderlines2</i> specify how many lines are drawn below a menu title.</p>
<p><i>SeparatorsLong</i> and <i>SeparatorsShort</i> set the length of menu separators. Long separators run from the left edge all the way to the right edge. Short separators leave a few pixels to the edges of the menu.</p>
<p><i>TrianglesSolid</i> and <i>TrianglesRelief</i> affect how the small triangles for sub menus is drawn. Solid triangles are filled with a color while relief triangles are hollow.</p>
<p><i>DoubleClickTime</i> requires one numeric argument. This value is the time in milliseconds between two mouse clicks in a menu to be considered as a double click. The default is 450 milliseconds. If the argument is omitted the double click time is reset to this default.</p>
<p><i>SidePic</i> takes the name of an image file as an argument. The picture is drawn along the left side of the menu. The <i>SidePic</i> option can be overridden by a menu specific side pixmap (see <b>AddToMenu</b>). If the file name is omitted an existing side pixmap is removed from the menu style.</p>
<p><i>SideColor</i> takes the name of an X11 color as an argument. This color is used to color the column containing the side picture (see above). The SideColor option can be overridden by a menu specific side color (see <b>AddToMenu</b>). If the color name is omitted the side color option is switched off.</p>
<p><i>PopupAsRootMenu</i>, <i>PopupAsSubmenu</i>, <i>PopupIgnore</i> and <i>PopupClose</i> change the behavior when you click on a menu item that opens a sub menu. With <i>PopupAsRootMenu</i> the original menu is closed before the sub menu appears, with <i>PopupAsSubmenu</i> it is not, so you can navigate back into the parent menu. Furthermore, with <i>PopupAsSubmenu</i> the sub menu is held open (posted) regardless of where you move the mouse. Depending on your menu style this may simplify navigating through the menu. <b>Any</b> keystroke while a menu is posted reverts the menu back to the normal behavior. With <i>PopupClose</i> the menu is closed when a sub menu item is activated, and the menu stays open if <i>PopupIgnore</i> is used (even if the menu was invoked with the <b>Popup</b> command). <i>PopupAsSubmenu</i> is the default.</p>
<p><i>RemoveSubmenus</i> instructs fvwm to remove sub menu when you move back into the parent menu. With <i>HoldSubmenus</i> the sub menu remains visible. You probably want to use <i>HoldSubmenus</i> if you are using the <i>PopupDelayed</i> style. <i>RemoveSubmenus</i> affects menu navigation with the keyboard.</p>
<p><i>SelectOnRelease</i> takes an optional key name as an argument. If the given key is released in a menu using this style, the current menu item is selected. This is intended for <b>WindowList</b> navigation. The key name is a standard X11 key name as defined in <i>/usr/include/X11/keysymdef.h</i>, (without the <i>XK_</i> prefix), or the keysym database <i>/usr/X11R6/lib/X11/XKeysymDB</i>. To disable this behavior, omit the key name.</p>
<p>Note: Some X servers do not support KeyRelease events. <i>SelectOnRelease</i> does not work on such a machine.</p>
<p><i>ItemFormat</i> takes a special string as its argument that determines the layout of the menu items. Think of the format string as if it were a menu item. All you have to do is tell fvwm where to place the different parts of the menu item (i.e. the labels, the triangle denoting a sub menu, the mini icons and the side pic) in the blank area. The string consists of spaces,</p>
<p>characters and formatting directives beginning with '%'. Any invalid characters and formatting directives are silently ignored:</p>
<p><b>%l</b>, <b>%c</b> and <b>%r</b></p>
<p>Insert the next item label. Up to three labels can be used. The item column is left-aligned (<b>%l</b>), centered (<b>%c</b>) or right-aligned (<b>%r</b>).</p>
<p><b>%i</b></p>
<p>Inserts the mini icon.</p>
<p><b>%&gt;</b> and <b>%&lt;</b></p>
<p>Insert the sub menu triangle pointing either to the right (<b>%&gt;</b>) or to the left (<b>%&lt;</b>).</p>
<p><b>%|</b></p>
<p>The first <b>%|</b> denotes the beginning of the area that is highlighted either with a background color or a relief (or both). The second <b>%|</b> marks the end of this area. <b>%|</b> can be used up to twice in the string. If you do not add one or both of them, fvwm sets the margins to the margins of the whole item (not counting the side picture).</p>
<p><b>%s</b></p>
<p>Places the side picture either at the beginning or the end of the menu. This directive may be used only once and only as the first or last in the format string. If the <b>%s</b> is not at the beginning of the string, menus are not drawn properly.</p>
<p><b>Space</b>, <b>Tab</b>, <b>%Space</b> and <b>%Tab</b></p>
<p>Add gap of one space, or a tab, using the width of the menu font. When using a tab, the size of the gap can be one to 8 spaces since the tab position is a multiple of 8 from the edge of the menu. The whole string must be quoted if spaces or tabs are used.</p>
<p><b>%p</b></p>
<p>Like Space and Tab <b>%p</b> inserts an empty area into the item, but with better control of its size (see below).</p>
<p>You can define an additional space before and after each of the objects like this</p>
 <pre>%left.rightp</pre> <p>This means: if the object is defined in the menu (e.g. if it is <b>%s</b> and you use a side picture, or it is <b>%l</b> for the third column and there are items defined that actually have a third column), then add <i>left</i> pixels before the object and <i>right</i> pixels after it. You may leave out the <i>left</i> or the <i>.right</i> parts if you do not need them. All values up to the screen width are allowed. Even negative values can be used with care. The <b>p</b> may be replaced with any other formatting directives described above.</p>
<p>Note: Only items defined in the format string are visible in the menus. So if you do not put a <b>%s</b> in there you do not see a side picture, even if one is specified.</p>
<p>Note: The <i>SubmenusLeft</i> style changes the default <i>ItemFormat</i> string, but if it was set manually it is not modified.</p>
<p>Note: If any unformatted title of the menu is wider than the widest menu item, the spaces between the different parts of the menu items are enlarged to match the width of the title. Leading left aligned objects in the format string (<b>%l</b>, <b>%i</b>, <b>%&lt;</b>, first <b>%|</b>) stick to the left edge of the menu and trailing right aligned objects (<b>%r</b>, <b>%i</b>, <b>%&gt;</b>, second <b>%|</b>) stick to the right edge. The gaps between the remaining items are enlarged equally.</p>
<p>Examples:</p>
 <pre>MenuStyle * ItemFormat &quot;%.4s%.1|%.5i%.5l%.5l%.5r%.5i%2.3&gt;%1|&quot;</pre> <p>Is the default string used by fvwm: (side picture + 4 pixels gap) (beginning of the hilighted area + 1 pixel gap) (mini icon + 5p) (first column left aligned + 5p) (second column left aligned + 5p) (third column right aligned + 5p) (second mini icon + 5p) (2p + sub menu triangle + 3p) (1p + end of hilighted area).</p>
 <pre>MenuStyle * ItemFormat &quot;%.1|%3.2&lt;%5i%5l%5l%5r%5i%1|%4s&quot;</pre> <p>Is used by fvwm with the <i>SubmenusLeft</i> option below.</p>
<p><i>VerticalItemSpacing</i> and <i>VerticalTitleSpacing</i> control the vertical spacing of menu items and titles like <i>ItemFormat</i> controls the horizontal spacing. Both take two numeric arguments that may range from -100 to +100. The first is the gap in pixels above a normal menu item (or a menu title), the second is the gap in pixels below it. Negative numbers do not make much sense and may screw up the menu completely. If no arguments are given or the given arguments are invalid, the built-in defaults are used: one pixel above the item or title and two below.</p>
<p><i>VerticalMargins</i> can be used to add some padding at the top and bottom of menus. It takes two numeric arguments that must be positive integers (or zero). If the number of arguments or its values are incorrect, fvwm defaults both to 0, which means no padding at all. If the values are correct, the first one is used for the top margin, and the second one is used for the bottom margin.</p>
<p><i>SubmenusLeft</i> mirrors the menu layout and behavior. Sub menus pop up to the left, the sub menu triangle is drawn left and the mini icon and side picture are drawn at the right side of the menu. The default is <i>SubmenusRight</i>. The position hints of a menu are also affected by this setting, i.e. position hints using <i>item</i> or <i>menu</i> as context rectangle and position hints using <i>m</i> offsets.</p>
<p><i>AutomaticHotkeys</i> and <i>!AutomaticHotkeys</i> control the menu’s ability to automatically provide hot-keys on the first character of each menu item’s label. This behavior is always overridden if an explicit hot-key is assigned in the <b>AddToMenu</b> command.</p>
<p><i>UniqueHotkeyActivatesImmediate</i> and <i>!UniqueHotkeyActivatesImmediate</i> controls how menu items are invoked when used with hotkeys. By default, if a given menu entry only has one completeable match for a given hotkey, the action for that menu entry is invoked and the menu is closed. This is due to the <i>UniqueHotkeyActivatesImmediate</i> option. However, the menu can be told to remain open, waiting for the user to invoke the selected item instead when there is only one matched item for a given hotkey, by using the <i>!UniqueHotkeyActivatesImmediate</i> option.</p>
<p><i>MouseWheel</i> controls the ability to scroll the menu using a mouse wheel. It takes one argument, that can be one of ScrollsPointer, ScrollsMenu, ScrollsMenuBackwards or ActivatesItem. ScrollsPointer makes the mouse wheel scroll the pointer over a menu. This is the default. ScrollsMenu and ScrollsMenuBackwards scroll the menu beneath the pointer. ActivatesItem disables scrolling by mouse wheel and makes the use of a mouse wheel act as if the menu was clicked. If no argument is supplied the default setting is restored.</p>
<p><i>ScrollOffPage</i> allows a menu to be scrolled out of the visible area if <i>MouseWheel</i> is set to ScrollsMenu or ScrollsMenuBackwards. This is the default. The opposite, <i>!ScrollOffPage</i> disables this behaviour.</p>
<p><i>TrianglesUseFore</i> draws sub menu triangles with the foreground color of the menu colorset (normally drawn with the hilight color). <i>!TrianglesUseFore</i> disables this behaviour.</p>
