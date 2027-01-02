---
title: "labwc-menu(5)"
name: "labwc-menu"
section: "5"
letter: "l"
url: "/docs/linux/man/5-labwc-menu/"
description: "labwc – menu file"
---

<p>labwc – menu file</p> <h2>DESCRIPTION</h2>
<p>Static menus are built based on the menu.xml file located at &quot;~/.config/labwc&quot; and equivalent XDG Base Directories.</p> <h2>SYNTAX</h2>
<p>The menu file must be entirely enclosed within &lt;openbox_menu&gt; and &lt;/openbox_menu&gt; tags. Inside these tags, menus are specified as follows:</p>
 <pre>&lt;!-- A toplevel menu --&gt;
&lt;menu id=&quot;external_menu_settings&quot; label=&quot;External Settings&quot; icon=&quot;preferences-other&quot;&gt;
  &lt;item label=&quot;Display setting&quot;&gt;
    &lt;action name=&quot;Execute&quot; command=&quot;wdisplays&quot; /&gt;
  &lt;/item&gt;
&lt;/menu&gt;
&lt;!-- Another toplevel menu --&gt;
&lt;menu id=&quot;&quot;&gt;
  &lt;!-- A menu entry with an action, for example to execute an application --&gt;
  &lt;item label=&quot;&quot; icon=&quot;&quot;&gt;
    &lt;action&gt;&lt;/action&gt;
  &lt;/item&gt;
  &lt;!-- A submenu defined elsewhere, uses external label and icon attributes --&gt;
  &lt;menu id=&quot;external_menu_settings&quot; /&gt;
  &lt;!-- Horizontal line --&gt;
  &lt;separator /&gt;
  &lt;!-- An inline submenu --&gt;
  &lt;menu id=&quot;&quot; label=&quot;&quot; icon=&quot;&quot;&gt;
    ...some content...
  &lt;/menu&gt;
  &lt;!-- Title --&gt;
  &lt;separator label=&quot;&quot; /&gt;
  &lt;!-- Pipemenu --&gt;
  &lt;menu id=&quot;&quot; label=&quot;&quot; icon=&quot;&quot; execute=&quot;COMMAND&quot; /&gt;
&lt;/menu&gt;</pre> <p><b>menu.id</b> (when at toplevel)</p>
<p>Define a menu tree. Each menu must be given an id, which is a unique identifier of the menu. This id is used to refer to the menu in a ShowMenu action. Default identifiers are</p>
<ul> <li>&quot;root-menu&quot; for the root window context menu</li> <li>&quot;client-menu&quot; for a window's titlebar context menu</li> <li>&quot;client-list-combined-menu&quot; for a list of all windows across all workspaces. Will change focus to the app that gets selected or go to workspace without activating any app if &quot;Go there&quot; is selected.</li> <li>&quot;client-send-to-menu&quot; shows all workspaces and sends current window to that workspace when selected.</li>
</ul> <p><b>menu.id</b> (when nested under other <b>&lt;menu&gt;</b> element)</p>
<p>Link to a submenu defined elsewhere (by a <b>&lt;menu id=&quot;&quot;&gt;</b> at toplevel).</p>
<p><b>menu.label</b></p>
<p>The title of the menu, shown in its parent. A label must be given when defining a menu unless it is the topmost menu element.</p><p>Note that Openbox requires a label=&quot;&quot; defined for topmost elements too, but for simplicity labwc handles these with or without the label attribute.</p> <p><b>menu.icon</b></p>
<p>An icon to be rendered, shown in its parent. This argument is optional. See <b>menu.item.icon</b> for further details.</p>
<p><b>menu.item.label</b></p>
<p>The visible name of the menu item.</p>
<p><b>menu.item.icon</b></p>
<p>The name of an icon to be rendered in front of the menu entry. This attribute is optional. The name follows naming conventions of &quot;Icon=&quot; entries in .desktop files. If used, it is recommended to use the name of the icon only rather than a full path. This ensures that the icon will be looked up in the scale of the output where the menu is rendered. E.g. use of icon=&quot;vlc&quot; is suggested over using icon=&quot;/usr/share/icons/hicolor/16x16/apps/vlc.png&quot;.</p>
<p><b>menu.item.action</b></p>
<p>See labwc-actions(5). Note: XML CDATA is supported for this node in order to maintain compatibility with obmenu-generator.</p>
<p><b>menu.separator</b></p>
<p>Horizontal line.</p>
<p><b>menu.separator.label</b></p>
<p>In a &quot;separator&quot; element, the label attribute transforms the separator from a horizontal line to a menu title (heading) with the text specified by label in it.</p>
<p><b>menu.execute</b></p>
<p>Command to execute for pipe menu. See details below.</p> <h2>PIPE MENUS</h2>
<p>Pipe menus are menus generated dynamically based on output of scripts or binaries. They are so-called because the output of the executable is piped to the labwc menu.</p>
<p>For any <b>&lt;menu id=&quot;&quot; label=&quot;&quot; execute=&quot;COMMAND&quot; /&gt;</b> entry in menu.xml, the COMMAND will be executed the first time the item is selected (for example by cursor or keyboard input). The XML output of the command will be parsed and shown as a submenu. The content of pipemenus is cached until the whole menu (not just the pipemenu) is closed.</p>
<p>The content of the output must be entirely enclosed within <b>&lt;openbox_pipe_menu&gt;</b> tags. Inside these, menus are specified in the same way as static (normal) menus, for example:</p>
 <pre>&lt;openbox_pipe_menu&gt;
  &lt;item label=&quot;Terminal&quot;&gt;
    &lt;action name=&quot;Execute&quot; command=&quot;xterm&quot; /&gt;
  &lt;/item&gt;
&lt;/openbox_pipe_menu&gt;</pre> <p>Inline submenus and nested pipemenus are supported.</p>
<p>Note that it is the responsibility of the pipemenu executable to ensure that ID attributes are unique. Duplicates are ignored.</p>
<p>When writing pipe menu scripts, make sure to escape XML special characters such as &quot;&amp;&quot; (&quot;&amp;amp;&quot;), &quot;&lt;&quot; (&quot;&amp;lt;&quot;), and &quot;&gt;&quot; (&quot;&amp;gt;&quot;).</p>
<p>A pipemenu can also be used to define the toplevel <b>&lt;menu&gt;</b> element. In this case the entire menu.xml file would be reduced to something like this (replacing obmenu-generator with the menu generator of your choice):</p>
 <pre>&lt;?xml version=&quot;1.0&quot;?&gt;
&lt;openbox_menu&gt;
  &lt;menu id=&quot;root-menu&quot; label=&quot;&quot; execute=&quot;obmenu-generator&quot; /&gt;
&lt;/openbox_menu&gt;</pre> <h2>ACCELERATORS / MNEMONICS</h2>
<p>Menu accelerators are one-letter mnemonics to quickly select/exec items from the current menu. For each menu item, the accelerator is defined as the first character of the item label, converted to lowercase. A different accelerator can be explicitly defined in menu.xml with the special '_' character before the target letter. Accelerators can be any unicode character and are not limited to ASCII. A usual underscore can be shown by duplicating it.</p>
<p>If the menu only contains a single instance of the pressed accelerator the item will be executed directly. Otherwise, all matching items are cycled through.</p>
<p>Example: The accelerator for an item with the label &quot;e_Macs&quot; is 'm'.</p> <h2>LOCALISATION</h2>
<p>Available localisation for the default &quot;client-menu&quot; is only shown if no &quot;client-menu&quot; is present in menu.xml. Any menu definition in menu.xml is interpreted as a user-override.</p> <h2>SEE ALSO</h2>
<p>labwc(1), labwc-actions(5), labwc-config(5), labwc-theme(5)</p>
