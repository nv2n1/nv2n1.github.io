---
title: "labwc-theme(5)"
name: "labwc-theme"
section: "5"
letter: "l"
url: "/docs/linux/man/5-labwc-theme/"
description: "labwc – theme files"
---

<p>labwc – theme files</p> <h2>THEME</h2>
<p>The theme engine aims to be compatible with openbox and themes will be searched for in the following order:</p>

<ul> <li>${XDG_DATA_HOME:-$HOME/.local/share}/themes/&lt;theme-name&gt;/labwc/</li> <li>$HOME/.themes/&lt;theme-name&gt;/labwc/</li> <li>/usr/share/themes/&lt;theme-name&gt;/labwc/</li> <li>/usr/local/share/themes/&lt;theme-name&gt;/labwc/</li> <li>/opt/share/themes/&lt;theme-name&gt;/labwc/</li> <li>${XDG_DATA_HOME:-$HOME/.local/share}/themes/&lt;theme-name&gt;/openbox-3/</li> <li>$HOME/.themes/&lt;theme-name&gt;/openbox-3/</li> <li>/usr/share/themes/&lt;theme-name&gt;/openbox-3/</li> <li>/usr/local/share/themes/&lt;theme-name&gt;/openbox-3/</li> <li>/opt/share/themes/&lt;theme-name&gt;/openbox-3/</li>
</ul>
<p>When $XDG_DATA_HOME is defined, it replaces (rather than augments) $HOME/.local/share. The same is the case for $XDG_DATA_DIRS and /usr/share/.</p>
<p>Choosing a theme is done by editing the &lt;name&gt; key in the &lt;theme&gt; section of the rc.xml configuration file (labwc-config(5)).</p>
<p>A theme consists of a themerc file and optionally some titlebar icons (referred to as buttons).</p>
<p>Theme settings specified in themerc can be overridden by creating a 'themerc-override' file in the configuration directory, which is normally $HOME/.config/labwc/ but can be a few other locations as described in labwc-config(5).</p> <h2>DATA TYPES</h2>
<p><b>color</b></p>
<p>Colors can be specified by name or hexadecimal Red-Green-Blue (RGB) value:</p><p><b>color name</b> refers to &quot;X11 color name&quot;, for example: 'white', 'grey40', 'pink' and 'peach puff'. More information can be found here:</p>
<ul> <li>http://en.wikipedia.org/wiki/Web_colors#X11_color_names</li> <li>http://en.wikipedia.org/wiki/X11_color_names</li> <li>https://github.com/labwc/labwc/blob/master/src/common/rgb.txt</li>
</ul>
<p><b>RGB value</b></p>

<ul> <li>#rrggbb (hexadecimal RGB values)</li> <li>#rrggbb aaa (same but with decimal alpha value percentage)</li> <li>#rrggbbaa (same but with inline alpha value in hex encoding)</li> <li>#rgb (hexadecimal RGB values where #fff is shorthand for #f0f0f0) (since 0.9.0)</li>
</ul>
<p>Note: the #rrggbb aaa notation is deprecated starting from labwc 0.7.2 and may be removed in future releases.</p> <p><b>justification</b></p>
<p>Justification determines the horizontal alignment of text. Valid options are Left, Center and Right.</p>
<p><b>textures</b></p>
<p>Textures determine the visual look of an element. They are specified through a text string with a number of fields. Capitalization is not significant. The format is as follows:</p>
 <pre>(Solid | Gradient &lt;type&gt;)</pre> 
<p>.. where <b>|</b> stands for &quot;or&quot;.</p>
<dl> 
<dt>•</dt> 
<dd><b>Solid</b> means that the background of the texture is filled with a single color. The texture must be accompanied by a single color field. For example:</dd>
</dl>  <pre>window.*.title.bg: Solid
window.*.title.bg.color: #f8f5f2</pre>  <dl> 
<dt>•</dt> 
<dd><b>Gradient</b> means that the background of the texture is filled with a gradient from one color to another. When Gradient is specified, it must be followed by the gradient's type. It must also be accompanied by the fields <b>color</b> and <b>colorTo</b>. Valid gradient types are: (1) <b>Vertical</b> where the gradient goes from the top edge to the bottom (2) <b>SplitVertical</b> where the gradient is split in the middle and goes out toward the top and bottom edges. SplitVertical gradients have two extra, optional color fields: <b>color.splitTo</b> and <b>colorTo.splitTo</b>. These colors are the light colors used on the far top and bottom of the SplitVertical gradient. When these are omitted, the default values for these are <b>color x 5/4</b> and <b>colorTo x 17/16</b>. Examples:</dd>
</dl>  <pre># Vertical gradient
window.*.title.bg: Gradient Vertical
window.*.title.bg.color: #658fb5
window.*.title.bg.colorTo: #4d6982
# SplitVertical gradient
window.*.title.bg: Gradient SplitVertical
window.*.title.bg.color: #658fb5
window.*.title.bg.color.splitTo: #7595b9
window.*.title.bg.colorTo: #4d6982
window.*.title.bg.colorTo.splitTo: #557485</pre> <h2>THEME ELEMENTS</h2>
<p><b>border.width</b></p>
<p>Line width (integer) of border drawn around window frames. Default is 1.</p>
<p><b>window.titlebar.padding.width</b></p>
<p>Horizontal titlebar padding size, in pixels, between border and first button on the left/right. Default is 0.</p>
<p><b>window.titlebar.padding.height</b></p>
<p>Vertical titlebar padding size, in pixels. Default is 0.</p>
<p><b>window.active.border.color</b></p>
<p>Border color of active window. Default is #aaaaaa.</p>
<p><b>window.inactive.border.color</b></p>
<p>Border color of inactive window. Default is #aaaaaa.</p>
<p><b>window.active.indicator.toggled-keybind.color</b></p>
<p>Status indicator for the ToggleKeybinds action. Can be set to the same value as set for window.active.border.color to disable the status indicator. Default is #ff0000.</p>
<p><b>window.active.title.bg</b></p>
<p>Texture for the focused window's titlebar. See texture section above. Default is <b>Solid</b>.</p>
<p><b>window.active.title.bg.color</b></p>
<p>Background color for the focused window's titlebar. See texture section for additional color fields associated with gradients. Default is #e1dedb.</p>
<p><b>window.inactive.title.bg</b></p>
<p>Texture for non-focused windows' titlebars. See texture section above. Default is <b>Solid</b>.</p>
<p><b>window.inactive.title.bg.color</b></p>
<p>Background color for non-focused windows' titlebars. See texture section for additional color fields associated with gradients. Default is #f6f5f4.</p>
<p><b>window.active.label.text.color</b></p>
<p>Text color for the focused window's titlebar. Default is #000000.</p>
<p><b>window.inactive.label.text.color</b></p>
<p>Text color non-focused windows' titlebars. Default is #000000.</p>
<p><b>window.label.text.justify</b></p>
<p>Specifies how window titles are aligned in the titlebar for both focused and unfocused windows. Type justification. Default is Center.</p>
<p><b>window.button.width</b></p>
<p>Width of a titlebar button, in pixels. Default is 26.</p>
<p><b>window.button.height</b></p>
<p>Height of a titlebar button, in pixels. Default is 26.</p>
<p><b>window.button.spacing</b></p>
<p>Space between titlebar buttons, in pixels. Default is 0.</p>
<p>Note: The <b>window.button.hover</b> namespace (below) relates to button hover overlay effects which work with all buttons including svg, png and xbm.</p>
<p>The <b>window.button.hover</b> effects are only shown if there is no corresponding hover icon, like <b>close_hover-active.svg</b>.</p>
<p>Openbox only supports hover effects rendered behind buttons which makes sense for the xbm format, but not for others. For reference, these are defined by <b>window.active|inactive.button.STATE.bg</b> where <b>STATE</b> can be any of <b>pressed</b>, <b>hover</b> and <b>disabled</b>. These are not (yet) supported by labwc and are mentioned here for comparison only.</p>
<p><b>window.button.hover.bg.color</b></p>
<p>Color of the hover effect of a titlebar button. Default is #80808020.</p>
<p><b>window.button.hover.bg.corner-radius</b></p>
<p>Radius of the hover effect of a titlebar button, in pixels. Default is 0.</p><p>Note: for a circular hover effect, set <b>window.button.width</b> and <b>window.button.height</b> equal and <b>window.button.hover.bg.corner-radius</b> half of them.</p> <p><b>window.active.button.unpressed.image.color</b></p>
<p>Color of the images in titlebar buttons in their default, unpressed, state. This element is for the focused window. Default is #000000.</p>
<p><b>window.inactive.button.unpressed.image.color</b></p>
<p>Color of the images in titlebar buttons in their default, unpressed, state. This element is for non-focused windows. Default is #000000.</p>
<p>Note: Button elements (i.e. window.[in]active.button.*) may be defined uniquely for each type of button (&quot;menu&quot;, &quot;iconify&quot;, &quot;max&quot;, &quot;shade&quot;, &quot;desk&quot; or &quot;close&quot;) by appending the type after the &quot;button&quot; node. For example:</p>

<dl> 
<dt>•</dt> 
<dd>window.active.button.iconify.unpressed.image.color indicates the color of the iconify button for active windows; while</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>window.inactive.button.close.unpressed.image.color indicates the color of the close button for inactive windows.</dd>
</dl>
<p>This syntax is not documented by Openbox, but is supported and is used by many popular themes. For the sake of brevity, these elements are not listed here, but all are supported.</p>
<p><b>window.active.shadow.size</b></p>
<p>Size of the drop-shadow for the focused window, in pixels. Default is 60.</p>
<p><b>window.inactive.shadow.size</b></p>
<p>Size of drop-shadows for non-focused windows, in pixels. Default is 40.</p>
<p><b>window.active.shadow.color</b></p>
<p>Color of the drop-shadow for the focused window, including opacity. Default is #00000060 (black with 38% opacity).</p>
<p><b>window.inactive.shadow.color</b></p>
<p>Color of drop-shadows for non-focused windows, including opacity. Default is #00000040 (black with 25% opacity).</p>
<p><b>menu.overlap.x</b></p>
<p>Horizontal overlap in pixels between submenus and their parents. A positive value move submenus over the top of their parents, whereas a negative value creates a gap between submenus and their parents. Default is 0.</p>
<p><b>menu.overlap.y</b></p>
<p>Vertical offset in pixels between submenus and their parents. Positive values for downwards and negative for upwards. Default is 0.</p>
<p><b>menu.width.min</b></p>
<p>Minimal width for menus. Default is 20. A fixed width can be achieved by setting .min and .max to the same value.</p>
<p><b>menu.width.max</b></p>
<p>Maximal width for menus. Default is 200. A fixed width can be achieved by setting .min and .max to the same value.</p>
<p><b>menu.border.width</b></p>
<p>Border width of menus in pixels. Inherits <b>border.width</b> if not set.</p>
<p><b>menu.border.color</b></p>
<p>Border color of menus. Inherits <b>window.active.border.color</b> if not set.</p>
<p><b>menu.items.padding.x</b></p>
<p>Horizontal padding of menu text entries in pixels. Default is 7.</p>
<p><b>menu.items.padding.y</b></p>
<p>Vertical padding of menu text entries in pixels. Default is 4.</p>
<p><b>menu.items.bg.color</b></p>
<p>Background color of inactive menu items. Default is #fcfbfa.</p>
<p><b>menu.items.text.color</b></p>
<p>Text color of inactive menu item. Default is #000000.</p>
<p><b>menu.items.active.bg.color</b></p>
<p>Background color of active menu items. Default is #e1dedb.</p>
<p><b>menu.items.active.text.color</b></p>
<p>Text color of active menu item. Default is #000000.</p>
<p><b>menu.separator.width</b></p>
<p>Line thickness of menu separators. Default is 1.</p>
<p><b>menu.separator.padding.width</b></p>
<p>Space on the left and right side of each separator line. Default is 6.</p>
<p><b>menu.separator.padding.height</b></p>
<p>Space above and below each separator line. Default is 3.</p>
<p><b>menu.separator.color</b></p>
<p>Menu separator color. Default is #888888.</p>
<p><b>menu.title.bg.color</b></p>
<p>Menu title color. Default is #589bda. Note: A menu title is a separator with a label.</p>
<p><b>menu.title.text.justify</b></p>
<p>Specifies how menu titles are aligned in the titlebar. Type justification. Default is Center.</p>
<p><b>menu.title.text.color</b></p>
<p>Text color of separator label. Default is #ffffff.</p>
<p><b>osd.bg.color</b></p>
<p>Background color of on-screen-display. Inherits <b>window.active.title.bg.color</b> if not set.</p>
<p><b>osd.border.color</b></p>
<p>Border color of on-screen-display. Inherits <b>osd.label.text.color</b> if not set.</p>
<p><b>osd.border.width</b></p>
<p>Border width of on-screen-display. Inherits <b>border.width</b> if not set.</p>
<p><b>osd.label.text.color</b></p>
<p>Text color of on-screen-display. Inherits <b>window.active.label.text.color</b> if not set.</p>
<p><b>osd.window-switcher.style-classic</b></p>
<p>Theme for window switcher when using &lt;windowSwitcher style=&quot;classic&quot; /&gt;. See below for details.</p>
<p><b>osd.window-switcher.style-classic.width</b></p>
<p>Width of window switcher in pixels. Width can also be a percentage of the monitor width by adding '%' as suffix (e.g. 70%). Default is 600.</p>
<p><b>osd.window-switcher.style-classic.padding</b></p>
<p>Padding of window switcher in pixels. This is the space between the window-switcher border and its items. Default is 4.</p>
<p><b>osd.window-switcher.style-classic.item.padding.x</b></p>
<p>Horizontal padding of window switcher entries in pixels. Default is 10.</p>
<p><b>osd.window-switcher.style-classic.item.padding.y</b></p>
<p>Vertical padding of window switcher entries in pixels. Default is 1.</p>
<p><b>osd.window-switcher.style-classic.item.active.border.width</b></p>
<p>Border width of the selection box in the window switcher in pixels. Default is 2.</p>
<p><b>osd.window-switcher.style-classic.item.active.border.color</b></p>
<p>Border color around the selected window switcher item. Default is <b>osd.label.text.color</b> with 50% opacity.</p>
<p><b>osd.window-switcher.style-classic.item.active.bg.color</b></p>
<p>Background color of the selected window switcher item. Default is <b>osd.label.text.color</b> with 15% opacity.</p>
<p><b>osd.window-switcher.style-classic.item.icon.size</b></p>
<p>Size of the icon in window switcher, in pixels. If not set, the font size derived from &lt;theme&gt;&lt;font place=&quot;OnScreenDisplay&quot;&gt; is used.</p>
<p><b>osd.window-switcher.style-thumbnail</b></p>
<p>Theme for window switcher when using &lt;windowSwitcher style=&quot;thumbnail&quot; /&gt;. See below for details.</p>
<p><b>osd.window-switcher.style-thumbnail.width.max</b></p>
<p>Maximum width of window switcher in pixels. Width can also be a percentage of the monitor width by adding '%' as suffix (e.g. 70%). Default is 80%.</p>
<p><b>osd.window-switcher.style-thumbnail.padding</b></p>
<p>Padding of window switcher in pixels. This is the space between the window-switcher border and its items. Default is 4.</p>
<p><b>osd.window-switcher.style-thumbnail.item.width</b></p>
<p>Width of window switcher items in pixels. Default is 300.</p>
<p><b>osd.window-switcher.style-thumbnail.item.height</b></p>
<p>Height of window switcher items in pixels. Default is 250.</p>
<p><b>osd.window-switcher.style-thumbnail.item.padding</b></p>
<p>Padding of window switcher items in pixels. This is the space between the border around selected items and window thumbnail. Default is 2.</p>
<p><b>osd.window-switcher.style-thumbnail.item.active.border.width</b></p>
<p>Border width of selected window switcher items in pixels. Default is 2.</p>
<p><b>osd.window-switcher.style-thumbnail.item.active.border.color</b></p>
<p>Color of border around selected window switcher items. Default is <b>osd.label.text.color</b> with 50% opacity.</p>
<p><b>osd.window-switcher.style-thumbnail.item.active.bg.color</b></p>
<p>Color of selected window switcher items. Default is <b>osd.label.text.color</b> with 15% opacity.</p>
<p><b>osd.window-switcher.style-thumbnail.item.icon.size</b></p>
<p>Size of window icons in window switcher items in pixels. Default is 60.</p>
<p><b>osd.window-switcher.preview.border.width</b></p>
<p>Border width of the outlines shown as the preview of the window selected by window switcher. Inherits <b>osd.border.width</b> if not set.</p>
<p><b>osd.window-switcher.preview.border.color</b></p>
<p>Color(s) of the outlines shown as the preview of the window selected by window switcher. Possible value is a color or up to 3 colors separated by commas (e.g. &quot;#ffffff,#000000,#ffffff&quot;). When multiple colors are specified, a multi-line rectangle with each line having the specified color is drawn. If not set, this inherits the on-screen-display theme (&quot;[<b>osd.bg.color</b>],[<b>osd.label.text.color</b>],[<b>osd.bg.color</b>]&quot;).</p>
<p><b>osd.workspace-switcher.boxes.width</b></p>
<p>Width of boxes in workspace switcher in pixels. Setting to 0 disables boxes. Default is 20.</p>
<p><b>osd.workspace-switcher.boxes.height</b></p>
<p>Height of boxes in workspace switcher in pixels. Setting to 0 disables boxes. Default is 20.</p>
<p><b>osd.workspace-switcher.boxes.border.width</b></p>
<p>Border width of boxes in workspace switcher in pixels. Default is 2.</p>
<p><b>snapping.overlay.region.bg.enabled</b> [yes|no]</p>
<p>Show a filled rectangle as an overlay when a window is snapped to a region. Default is yes for hardware-based renderers and no for software-based renderers.</p>
<p><b>snapping.overlay.edge.bg.enabled</b> [yes|no]</p>
<p>Show a filled rectangle as an overlay when a window is snapped to an edge. Default is yes for hardware-based renderer and no for software-based renderers.</p>
<p><b>snapping.overlay.region.border.enabled</b> [yes|no]</p>
<p>Show an outlined rectangle as an overlay when a window is snapped to a region. Default is no for hardware-based renderers and yes for software-based renderers.</p>
<p><b>snapping.overlay.edge.border.enabled</b> [yes|no]</p>
<p>Show an outlined rectangle as an overlay when a window is snapped to an edge. Default is no for hardware-based renderer and yes for software-based renderers.</p>
<p><b>snapping.overlay.region.bg.color</b></p>
<p>Color of a filled rectangle shown as an overlay when a window is snapped to a region. Default is #8080b380.</p>
<p><b>snapping.overlay.edge.bg.color</b></p>
<p>Color of a filled rectangle shown as an overlay when a window is snapped to an edge. Default is #8080b380.</p>
<p><b>snapping.overlay.region.border.width</b></p>
<p>Border width of an outlined rectangle shown as an overlay when a window is snapped to a region. Inherits `osd.border.width` if not set.</p>
<p><b>snapping.overlay.edge.border.width</b></p>
<p>Border width of an outlined rectangle shown as an overlay when a window is snapped to an edge. Inherits `osd.border.width` if not set.</p>
<p><b>snapping.overlay.region.border.color</b></p>
<p>Color(s) of an outlined rectangle shown as an overlay when a window is snapped to a region. Possible values and the default value are the same as those of <b>osd.window-switcher.preview.border.color</b>.</p>
<p><b>snapping.overlay.edge.border.color</b></p>
<p>Color(s) of an outlined rectangle shown as an overlay when a window is snapped to an edge. Possible values and the default value are the same as those of <b>osd.window-switcher.preview.border.color</b>.</p>
<p><b>border.color</b></p>
<p>Set both <b>window.active.border.color</b> and <b>window.inactive.border.color</b>. This is obsolete, but supported for backward compatibility as some themes still contain it.</p>
<p><b>magnifier.border.width</b></p>
<p>Width of magnifier window border in pixels. Default is 1.</p>
<p><b>magnifier.border.color</b></p>
<p>Color of the magnifier window border. Default is #ff0000 (red).</p> <h2>BUTTONS</h2>
<p>The images used for the titlebar icons are referred to as buttons.</p>
<p>The image formats listed below are supported. They are listed in order of precedence, where the first format in the list is searched for first.</p>

<ul> <li>png</li> <li>svg</li> <li>xbm</li>
</ul>
<p>By default, buttons are 1-bit xbm (X Bitmaps). These are masks where 0=clear and 1=colored. The xbm image files are placed in the same directory as the themerc file within a particular theme. The following xbm buttons are supported:</p>

<ul> <li>max.xbm</li> <li>iconify.xbm</li> <li>close.xbm</li> <li>menu.xbm</li> <li>max_toggled.xbm</li> <li>desk.xbm</li> <li>desk_toggled.xbm</li> <li>shade.xbm</li> <li>shade_toggled.xbm</li>
</ul>
<p>Additional icons can be defined to be shown when the mouse pointer is hovering over the button in question:</p>

<ul> <li>max_hover.xbm</li> <li>iconify_hover.xbm</li> <li>close_hover.xbm</li> <li>menu_hover.xbm</li> <li>max_toggled_hover.xbm</li> <li>desk_hover.xbm</li> <li>desk_toggle_hover.xbm</li> <li>shade_hover.xbm</li> <li>shade_toggle_hover.xbm</li>
</ul>
<p>One advantage of xbm buttons over other formats is that they change color based on the theme. Other formats use the suffices &quot;-active&quot; and &quot;-inactive&quot; to align with the respective titlebar colors. For example: &quot;close-active.png&quot;</p>
<p>For compatibility reasons, the following alternative names are supported for xbm files:</p>

<dl> 
<dt>•</dt> 
<dd>max_hover_toggled.xbm for max_toggled_hover.xbm</dd>
</dl>
<p>When using png or svg icons, for a full theme experience all of the following icons should be added:</p>

<ul> <li>close-active.[png|svg]</li> <li>close_hover-active.[png|svg]</li> <li>close_hover-inactive.[png|svg]</li> <li>close-inactive.[png|svg]</li> <li>iconify-active.[png|svg]</li> <li>iconify_hover-active.[png|svg]</li> <li>iconify_hover-inactive.[png|svg]</li> <li>iconify-inactive.[png|svg]</li> <li>max-active.[png|svg]</li> <li>max_hover-active.[png|svg]</li> <li>max_hover-inactive.[png|svg]</li> <li>max-inactive.[png|svg]</li> <li>max_toggled-active.[png|svg]</li> <li>max_toggled_hover-active.[png|svg]</li> <li>max_toggled_hover-inactive.[png|svg]</li> <li>max_toggled-inactive.[png|svg]</li> <li>menu-active.[png|svg]</li> <li>menu_hover-active.[png|svg]</li> <li>menu_hover-inactive.[png|svg]</li> <li>menu-inactive.[png|svg]</li> <li>shade-active.[png|svg]</li> <li>shade_hover-active.[png|svg]</li> <li>shade_hover-inactive.[png|svg]</li> <li>shade-inactive.[png|svg]</li> <li>shade_toggled-active.[png|svg]</li> <li>shade_toggled-inactive.[png|svg]</li> <li>shade_toggled_hover-active.[png|svg]</li> <li>shade_toggled_hover-inactive.[png|svg]</li> <li>desk-active.[png|svg]</li> <li>desk_hover-active.[png|svg]</li> <li>desk_hover-inactive.[png|svg]</li> <li>desk-inactive.[png|svg]</li> <li>desk_toggled-active.[png|svg]</li> <li>desk_toggled-inactive.[png|svg]</li> <li>desk_toggled_hover-active.[png|svg]</li> <li>desk_toggled_hover-inactive.[png|svg]</li>
</ul> <h2>DEFINITIONS</h2>
<p>The handle is the window edge decoration at the bottom of the window.</p> <h2>SEE ALSO</h2>
<p>labwc(1), labwc-config(5), labwc-actions(5)</p>
