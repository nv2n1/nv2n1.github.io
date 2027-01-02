---
title: "amiwm(1)"
name: "amiwm"
section: "1"
letter: "a"
url: "/docs/linux/man/1-amiwm/"
description: "amiwm – Amiga Workbench-like X Window Manager"
---

<p>amiwm – Amiga Workbench-like X Window Manager</p> <h2>SYNOPSIS</h2>
<pre><code>amiwm</code></pre><h2>DESCRIPTION</h2>
<p><i>amiwm</i> is an X Window manager that tries to make your workstation look like an Amiga®.</p>
 <h2>OPTIONS</h2>
<p><i>Amiwm</i> is configurable with a $HOME/.amiwmrc-file containing some or all of the following options:</p> <h2>FastQuit: {yes|no}</h2>
<p>Specifies whether amiwm should quit directly when the Quit menu item is selected, rather than popping up a requester. (on/off or true/false can be used instead of yes/no.)</p>
 <h2>SizeBorder {right|bottom|both|none}</h2>
<p>Specifies which border should be enlarged when a sizegadget is present.</p>
 <h2>ForceMove {manual|auto|always}</h2>
<p>Enables you to move windows outside the perimeter of the root window when pressing shift, when trying to drag at least 25% of the window ofscreen, or always, respectively.</p>
 <h2>IconDir path</h2>
<p>Specifies a directory in which amiwm will look for icons.</p>
 <h2>DefaultIcon name</h2>
<p>Gives the filename of the .info file to use as a default icon. It is relative to the IconDir.</p>
 <h2>IconPalette {system|magicwb|schwartz|“<b>filename&quot;}</b></h2>
<p>Selects either the Workbench® default palette, or the MagicWorkbench standard palette for use with icons. The third option is a 16 color palette used on the &quot;Eric Schwartz Productions CD Archive&quot;. Alternatively, the filename of a PPM file representing the palette to use can be used.</p>
 <h2>ScreenFont “<b>fontname&quot;</b></h2>
<p>Selects a font to use for windowtitles etc.</p>
 <h2>IconFont “<b>fontname&quot;</b></h2>
<p>Selects a font for icontitles.</p>
 <h2>{detailpen|blockpen|textpen|shinepen|shadowpen|fillpen|filltextpen|</h2><p> backgroundpen|highlighttextpen|bardetailpen|barblockpen| <br/> bartrimpen} “<b>colorname&quot;</b></p>
<p>Modifies the colour scheme for the window manager.</p>
 <h2>CustomIconsOnly {yes|no}</h2>
<p>This prevent applications to display their own icons when in iconified state. Only icons defined in amiwmrc for each apps will be used. Because apps own icon are too different from one eachother. They comes in various sizes and themes. Some icons will be 32x32, while some other will be a 128x128 or even bigger .. By using this option, You have the possibility to decide which icon should be used for each app. If no custom icons are defined at all, the def_tool.info will be used for all iconified apps. Format is: style { class &quot;myClass&quot; icon &quot;myIcon.info&quot; } To find out a given program's class, use &quot;xlsclients -l&quot; to list all opened applications, and then use &quot;xprop -id &lt;0x0000000&gt;&quot; to list a given app's properties. Use either WM_CLASS or WM_ICON_NAME strings in amiwmrc.</p>
 <h2>ShortLabelIcons {yes|no}</h2>
<p>This limit the length of the text for iconified programs. For example, if this option is activated, an iconified program text will be limited to 8 chars + &quot;..&quot; Use this option if you don't want iconified program text to be loong strings..</p>
 <h2>TitleBarClock {yes|no}</h2>
<p>Enables a clock in the titlebar. It displays the date and time.</p>
 <h2>TitleClockFormat [&lt;number&gt;] time string</h2>
<p>This lets you choose a new format to display the Title Bar Clock. The time string is formatted with the standard strftime() parameters. The default is &quot;%c&quot;. It has been found that &quot;%a %b %e %Y %l:%M %p&quot; works well too. Number is the update interval in seconds.</p>
 <h2>ToolItem “<b>name&quot;</b> <b></b>“<b>command&quot;</b> <b></b>“<b>hotkey&quot;</b></h2>
<p>Adds an item in the Tools menu with the specified name, which executes the command when selected. A string containing a single uppercase letter may be specified as the third argument, making this letter a hotkey for the item.</p>
 <h2>ToolItem Separator</h2>
<p>Inserts a separator bar in the Tools menu.</p>
 <h2>ToolItem “<b>name&quot;</b> <b>{</b> <b>&lt;tool</b> <b>item</b> <b>commands&gt;}</b></h2>
<p>Create ToolItem:s in a submenu with the specified name. It is not legal to create a submenu inside another submenu.</p>
 <h2>Screen [&lt;number&gt;] “<b>name&quot;</b></h2>
<p>Create a new screen with the specified name. It will be placed below all earlier created screens. To move a window between two screens, iconify it and drag the icon over to the other screen. If the second argument is given, this screen is placed on the corresponding X screen.</p>
 <h2>ModulePath “<b>path(:path...)&quot;</b></h2>
<p>Sets one or more directories where amiwm will look for module binaries. The default is AMIWM_HOME. Note that the module binaries cannot be shared amongst different architectures.</p>
 <h2>Module “<b>name&quot;</b> <b>[&quot;initstring&quot;]</b></h2>
<p>Start a module with the specified name. If initstring is specified, it is sent to the module. There are currently two modules shipped with amiwm; Background and Keyboard. These are documented in the file README.modules. If a module is limited to a single screen, like the Background module, the screen that was created last is used.</p>
 <h2>InterScreenGap number</h2>
<p>Sets the size in number of pixels of the &quot;video DMA off&quot; area that appears between screens when they are dragged.</p>
 <h2>AutoRaise {yes|no}</h2>
<p>Selects whether windows will automatically be moved to the front when they are activated.</p>
 <h2>Focus {followmouse|sloppy|clicktotype}</h2>
<p>Sets the policy by which windows are given focus. Followmouse is the default and means that the window that contains the mouse pointer will have focus. Sloppy means that the window that had focus last will keep it when the pointer is not over a window. ClickToType is the original AmigaOS policy in which you have to explicitly give focus to windows by clicking in them.</p>

 <h2>TROUBLESHOOTING</h2>
<p>The most likely reason for amiwm to crash is if it can't find its default icon, or if this is not accepted as a *.info file. If this happens, amiwm _will_ dump core. So make sure that either 'make install' runs successfully (in which case amiwm will know where its icon is), or that the file .amiwmrc contains a correct specification of the icon's location.</p>
 <h2>FILES</h2>
<pre>$HOME/.amiwmrc
$AMIWM_HOME/system.amiwmrc</pre>
 <h2>COPYRIGHT NOTICES</h2>
<p>This program is distributed as freeware. The copyright remains with the author. See the file LICENSE for more information. Amiga and Workbench are registered trademarks of AMIGA International Inc.</p>
 <h2>AUTHOR</h2>
<p>Marcus Comstedt, <i>marcus@mc.pp.se</i></p>
