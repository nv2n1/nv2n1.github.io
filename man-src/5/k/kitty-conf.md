---
title: "kitty.conf(5)"
name: "kitty-conf"
section: "5"
letter: "k"
url: "/docs/linux/man/5-kitty-conf/"
description: "kitty.conf – Configuration file for kitty"
---

<p>kitty.conf - Configuration file for kitty</p> <h2>Overview</h2>
<p><i>kitty</i> is highly customizable, everything from keyboard shortcuts, to rendering frames-per-second. See below for an overview of all customization possibilities.</p>
<p>You can open the config file within <i>kitty</i> by pressing <b>ctrl+shift+f2</b> (<b>⌘</b>+<b>,</b> on macOS). A <b>kitty.conf</b> with commented default configurations and descriptions will be created if the file does not exist. The configuration is automatically reloaded when modified, controlled by <b>auto_reload_config</b>. You can manually reload the config by pressing <b>ctrl+shift+f5</b> (<b>⌃</b>+<b>⌘</b>+<b>,</b> on macOS) or sending <i>kitty</i> the <b>SIGUSR1</b> signal with <b>kill -SIGUSR1 $KITTY_PID</b>. You can also display the current configuration by pressing <b>ctrl+shift+f6</b> (<b>⌥</b>+<b>⌘</b>+<b>,</b> on macOS).</p>
<p><i>kitty</i> looks for a config file in the OS config directories (usually <b>~/.config/kitty/kitty.conf</b>) but you can pass a specific path via the <b>kitty --config</b> option or use the <b>KITTY_CONFIG_DIRECTORY</b> environment variable. See <b>kitty --config</b> for full details.</p>
<p><b>Comments</b> can be added to the config file as lines starting with the <b>#</b> character. This works only if the <b>#</b> character is the first character in the line.</p>
<p><b>Lines can be split</b> by starting the next line with the <b>\</b> character. All leading whitespace and the <b>\</b> character are removed.</p>
<p>You can <b>include secondary config files</b> via the <b>include</b> directive. If you use a relative path for <b>include</b>, it is resolved with respect to the location of the current config file. Note that environment variables are expanded, so <b>${USER}.conf</b> becomes <b>name.conf</b> if <b>USER=name</b>. A special environment variable <b>KITTY_OS</b> is available, to detect the operating system. It is <b>linux</b>, <b>macos</b> or <b>bsd</b>. Also, you can use <b>globinclude</b> to include files matching a shell glob pattern and <b>envinclude</b> to include configuration from environment variables. Finally, you can dynamically generate configuration by running a program using <b>geninclude</b>. For example:</p> 
<pre># Include other.conf
include other.conf
# Include *.conf files from all subdirs of kitty.d inside the kitty config dir
globinclude kitty.d/**/*.conf
# Include the *contents* of all env vars starting with KITTY_CONF_
envinclude KITTY_CONF_*
# Run the script dynamic.py placed in the same directory as this config file
# and include its :file:`STDOUT`. Note that Python scripts are fastest
# as they use the embedded Python interpreter, but any executable script
# or program is supported, in any language. Remember to mark the script
# file executable.
geninclude dynamic.py
</pre>
<h2>Fonts</h2>
<p>kitty has very powerful font management. You can configure individual font faces and even specify special fonts for particular characters.</p> <dl> 
<dt><b>font_family, bold_font, italic_font, bold_italic_font</b></dt> 

</dl>
<pre>font_family      monospace
bold_font        auto
italic_font      auto
bold_italic_font auto
</pre>
<p>You can specify different fonts for the bold/italic/bold-italic variants. The easiest way to select fonts is to run the <b>kitten choose-fonts</b> command which will present a nice UI for you to select the fonts you want with previews and support for selecting variable fonts and font features. If you want to learn to select fonts manually, read the font specification syntax.</p> <dl> 
<dt><b>font_size</b></dt> 

</dl>
<pre>font_size 11.0
</pre>
<p>Font size (in pts).</p> <dl> 
<dt><b>force_ltr</b></dt> 

</dl>
<pre>force_ltr no
</pre>
<p>kitty does not support BIDI (bidirectional text), however, for RTL scripts, words are automatically displayed in RTL. That is to say, in an RTL script, the words &quot;HELLO WORLD&quot; display in kitty as &quot;WORLD HELLO&quot;, and if you try to select a substring of an RTL-shaped string, you will get the character that would be there had the string been LTR. For example, assuming the Hebrew word ירושלים, selecting the character that on the screen appears to be ם actually writes into the selection buffer the character י. kitty's default behavior is useful in conjunction with a filter to reverse the word order, however, if you wish to manipulate RTL glyphs, it can be very challenging to work with, so this option is provided to turn it off. Furthermore, this option can be used with the command line program GNU FriBidi &lt;https://github.com/fribidi/fribidi#executable&gt; to get BIDI support, because it will force kitty to always treat the text as LTR, which FriBidi expects for terminals.</p> <dl> 
<dt><b>symbol_map</b></dt> 

</dl><p>Has no default values. Example values are shown below:</p> 
<pre>symbol_map U+E0A0-U+E0A3,U+E0C0-U+E0C7 PowerlineSymbols
</pre>
<p>Map the specified Unicode codepoints to a particular font. Useful if you need special rendering for some symbols, such as for Powerline. Avoids the need for patched fonts. Each Unicode code point is specified in the form <b>U+&lt;code</b> <b>point in hexadecimal&gt;</b>. You can specify multiple code points, separated by commas and ranges separated by hyphens. This option can be specified multiple times. The syntax is:</p> 
<pre>symbol_map codepoints Font Family Name
</pre>
<dl> 
<dt><b>narrow_symbols</b></dt> 

</dl><p>Has no default values. Example values are shown below:</p> 
<pre>narrow_symbols U+E0A0-U+E0A3,U+E0C0-U+E0C7 1
</pre>
<p>Usually, for Private Use Unicode characters and some symbol/dingbat characters, if the character is followed by one or more spaces, kitty will use those extra cells to render the character larger, if the character in the font has a wide aspect ratio. Using this option you can force kitty to restrict the specified code points to render in the specified number of cells (defaulting to one cell). This option can be specified multiple times. The syntax is:</p> 
<pre>narrow_symbols codepoints [optionally the number of cells]
</pre>
<dl> 
<dt><b>disable_ligatures</b></dt> 

</dl>
<pre>disable_ligatures never
</pre>
<p>Choose how you want to handle multi-character ligatures. The default is to always render them. You can tell kitty to not render them when the cursor is over them by using <b>cursor</b> to make editing easier, or have kitty never render them at all by using <b>always</b>, if you don't like them. The ligature strategy can be set per-window either using the kitty remote control facility or by defining shortcuts for it in <b>kitty.conf</b>, for example:</p> 
<pre>map alt+1 disable_ligatures_in active always
map alt+2 disable_ligatures_in all never
map alt+3 disable_ligatures_in tab cursor
</pre>
<p>Note that this refers to programming ligatures, typically implemented using the <b>calt</b> OpenType feature. For disabling general ligatures, use the <b>font_features</b> option.</p> <dl> 
<dt><b>font_features</b></dt> 

</dl><p>Has no default values. Example values are shown below:</p> 
<pre>font_features none
</pre>
<p>Choose exactly which OpenType features to enable or disable. Note that for the main fonts, features can be specified when selecting the font using the choose-fonts kitten. This setting is useful for fallback fonts.</p>
<p>Some fonts might have features worthwhile in a terminal. For example, Fira Code includes a discretionary feature, <b>zero</b>, which in that font changes the appearance of the zero (0), to make it more easily distinguishable from Ø. Fira Code also includes other discretionary features known as Stylistic Sets which have the tags <b>ss01</b> through <b>ss20</b>.</p>
<p>For the exact syntax to use for individual features, see the HarfBuzz documentation &lt;https://harfbuzz.github.io/harfbuzz-hb-common.html#hb-feature-from-string&gt;.</p>
<p>Note that this code is indexed by PostScript name, and not the font family. This allows you to define very precise feature settings; e.g. you can disable a feature in the italic font but not in the regular font.</p>
<p>On Linux, font features are first read from the FontConfig database and then this option is applied, so they can be configured in a single, central place.</p>
<p>To get the PostScript name for a font, use the <b>fc-scan file.ttf</b> command on Linux or the Font Book tool on macOS &lt;https://apple.stackexchange.com/questions/79875/how-can-i-get-the-postscript-name-of-a-ttf-font-installed-in-os-x&gt;.</p>
<p>Enable alternate zero and oldstyle numerals:</p> 
<pre>font_features FiraCode-Retina +zero +onum
</pre>
<p>Enable only alternate zero in the bold font:</p> 
<pre>font_features FiraCode-Bold +zero
</pre>
<p>Disable the normal ligatures, but keep the <b>calt</b> feature which (in this font) breaks up monotony:</p> 
<pre>font_features TT2020StyleB-Regular -liga +calt
</pre>
<p>In conjunction with <b>force_ltr</b>, you may want to disable Arabic shaping entirely, and only look at their isolated forms if they show up in a document. You can do this with e.g.:</p> 
<pre>font_features UnifontMedium +isol -medi -fina -init
</pre>
<dl> 
<dt><b>modify_font</b></dt> 

</dl><p>Modify font characteristics such as the position or thickness of the underline and strikethrough. The modifications can have the suffix <b>px</b> for pixels or <b>%</b> for percentage of original value. No suffix means use pts. For example:</p> 
<pre>modify_font underline_position -2
modify_font underline_thickness 150%
modify_font strikethrough_thickness 200%
modify_font strikethrough_position 2px
</pre>
<p>Additionally, you can modify the size of the cell in which each font glyph is rendered and the baseline at which the glyph is placed in the cell. For example:</p> 
<pre>modify_font cell_width 80%
modify_font cell_height -2px
modify_font baseline 3
</pre>
<p>Note that modifying the baseline will automatically adjust the underline and strikethrough positions by the same amount. Increasing the baseline raises glyphs inside the cell and decreasing it lowers them. Decreasing the cell size might cause rendering artifacts, so use with care.</p> <dl> 
<dt><b>box_drawing_scale</b></dt> 

</dl>
<pre>box_drawing_scale 0.001, 1, 1.5, 2
</pre>
<p>The sizes of the lines used for the box drawing Unicode characters. These values are in pts. They will be scaled by the monitor DPI to arrive at a pixel value. There must be four values corresponding to thin, normal, thick, and very thick lines.</p> <dl> 
<dt><b>undercurl_style</b></dt> 

</dl>
<pre>undercurl_style thin-sparse
</pre>
<p>The style with which undercurls are rendered. This option takes the form <b>(thin|thick)-(sparse|dense)</b>. Thin and thick control the thickness of the undercurl. Sparse and dense control how often the curl oscillates. With sparse the curl will peak once per character, with dense twice. Changing this option dynamically via reloading the config or remote control is undefined.</p> <dl> 
<dt><b>underline_exclusion</b></dt> 

</dl>
<pre>underline_exclusion 1
</pre>
<p>By default kitty renders gaps in underlines when they overlap with descenders (the parts of letters below the baseline, such as for y, q, p etc.). This option controls the thickness of the gaps. It can be either a unitless number in which case it is a fraction of the underline thickness as specified in the font or it can have a suffix of <b>px</b> for pixels or <b>pt</b> for points. Set to zero to disable the gaps. Changing this option dynamically via reloading the config or remote control is undefined.</p> <dl> 
<dt><b>text_composition_strategy</b></dt> 

</dl>
<pre>text_composition_strategy platform
</pre>
<p>Control how kitty composites text glyphs onto the background color. The default value of <b>platform</b> tries for text rendering as close to &quot;native&quot; for the platform kitty is running on as possible.</p>
<p>A value of <b>legacy</b> uses the old (pre kitty 0.28) strategy for how glyphs are composited. This will make dark text on light backgrounds look thicker and light text on dark backgrounds thinner. It might also make some text appear like the strokes are uneven.</p>
<p>You can fine tune the actual contrast curve used for glyph composition by specifying up to two space-separated numbers for this setting.</p>
<p>The first number is the gamma adjustment, which controls the thickness of dark text on light backgrounds. Increasing the value will make text appear thicker. The default value for this is <b>1.0</b> on Linux and <b>1.7</b> on macOS. Valid values are <b>0.01</b> and above. The result is scaled based on the luminance difference between the background and the foreground. Dark text on light backgrounds receives the full impact of the curve while light text on dark backgrounds is affected very little.</p>
<p>The second number is an additional multiplicative contrast. It is percentage ranging from <b>0</b> to <b>100</b>. The default value is <b>0</b> on Linux and <b>30</b> on macOS.</p>
<p>If you wish to achieve similar looking thickness in light and dark themes, a good way to experiment is start by setting the value to <b>1.0 0</b> and use a dark theme. Then adjust the second parameter until it looks good. Then switch to a light theme and adjust the first parameter until the perceived thickness matches the dark theme.</p> <dl> 
<dt><b>text_fg_override_threshold</b></dt> 

</dl>
<pre>text_fg_override_threshold 0
</pre>
<p>A setting to prevent low contrast between foreground and background colors. Useful when working with applications that use colors that do not contrast well with your preferred color scheme. The default value is <b>0</b>, which means no color overriding is performed. There are two modes of operation:</p>
<p>A value with the suffix <b>ratio</b> represents the minimum accepted contrast ratio between the foreground and background color. Possible values range from <b>0.0 ratio</b> to <b>21.0 ratio</b>. For example, to meet WCAG level AA &lt;https://en.wikipedia.org/wiki/Web_Content_Accessibility_Guidelines&gt; a value of <b>4.5 ratio</b> can be provided. The algorithm is implemented using HSLuv &lt;https://www.hsluv.org/&gt; which enables it to change the perceived lightness of a color just as much as needed without really changing its hue and saturation.</p>
<p>A value with the suffix <b>%</b> represents the minimum accepted difference in luminance between the foreground and background color, below which kitty will override the foreground color. It is percentage ranging from <b>0 %</b> to <b>100 %</b>. If the difference in luminance of the foreground and background is below this threshold, the foreground color will be set to white if the background is dark or black if the background is light.</p>
<p>WARNING: Some programs use characters (such as block characters) for graphics display and may expect to be able to set the foreground and background to the same color (or similar colors). If you see unexpected stripes, dots, lines, incorrect color, no color where you expect color, or any kind of graphic display problem try setting <b>text_fg_override_threshold</b> to <b>0</b> to see if this is the cause of the problem or consider using the <b>ratio</b> mode of operation described above instead of the <b>%</b> mode of operation.</p> <h2>Text cursor customization</h2> <dl> 
<dt><b>cursor</b></dt> 

</dl>
<pre>cursor #cccccc
</pre>
<p>Default text cursor color. If set to the special value <b>none</b> the cursor will be rendered with a &quot;reverse video&quot; effect. Its color will be the color of the text in the cell it is over and the text will be rendered with the background color of the cell. Note that if the program running in the terminal sets a cursor color, this takes precedence. Also, the cursor colors are modified if the cell background and foreground colors have very low contrast. Note that some themes set this value, so if you want to override it, place your value after the lines where the theme file is included.</p> <dl> 
<dt><b>cursor_text_color</b></dt> 

</dl>
<pre>cursor_text_color #111111
</pre>
<p>The color of text under the cursor. If you want it rendered with the background color of the cell underneath instead, use the special keyword: <i>background</i>. Note that if <b>cursor</b> is set to <b>none</b> then this option is ignored. Note that some themes set this value, so if you want to override it, place your value after the lines where the theme file is included.</p> <dl> 
<dt><b>cursor_shape</b></dt> 

</dl>
<pre>cursor_shape block
</pre>
<p>The cursor shape can be one of <b>block</b>, <b>beam</b>, <b>underline</b>. Note that when reloading the config this will be changed only if the cursor shape has not been set by the program running in the terminal. This sets the default cursor shape, applications running in the terminal can override it. In particular, shell integration in kitty sets the cursor shape to <b>beam</b> at shell prompts. You can avoid this by setting <b>shell_integration</b> to <b>no-cursor</b>.</p> <dl> 
<dt><b>cursor_shape_unfocused</b></dt> 

</dl>
<pre>cursor_shape_unfocused hollow
</pre>
<p>Defines the text cursor shape when the OS window is not focused. The unfocused cursor shape can be one of <b>block</b>, <b>beam</b>, <b>underline</b>, <b>hollow</b> and <b>unchanged</b> (leave the cursor shape as it is).</p> <dl> 
<dt><b>cursor_beam_thickness</b></dt> 

</dl>
<pre>cursor_beam_thickness 1.5
</pre>
<p>The thickness of the beam cursor (in pts).</p> <dl> 
<dt><b>cursor_underline_thickness</b></dt> 

</dl>
<pre>cursor_underline_thickness 2.0
</pre>
<p>The thickness of the underline cursor (in pts).</p> <dl> 
<dt><b>cursor_blink_interval</b></dt> 

</dl>
<pre>cursor_blink_interval -1
</pre>
<p>The interval to blink the cursor (in seconds). Set to zero to disable blinking. Negative values mean use system default. Note that the minimum interval will be limited to <b>repaint_delay</b>. You can also animate the cursor blink by specifying an easing function. For example, setting this to option to <b>0.5 ease-in-out</b> will cause the cursor blink to be animated over a second, in the first half of the second it will go from opaque to transparent and then back again over the next half. You can specify different easing functions for the two halves, for example: <b>-1 linear ease-out</b>. kitty supports all the CSS easing functions &lt;https://developer.mozilla.org/en-US/docs/Web/CSS/easing-function&gt;. Note that turning on animations uses extra power as it means the screen is redrawn multiple times per blink interval. See also, <b>cursor_stop_blinking_after</b>. This setting also controls blinking text, which blinks in exact rhythm with the cursor.</p> <dl> 
<dt><b>cursor_stop_blinking_after</b></dt> 

</dl>
<pre>cursor_stop_blinking_after 15.0
</pre>
<p>Stop blinking cursor after the specified number of seconds of keyboard inactivity. Set to zero to never stop blinking. This setting also controls blinking text, which blinks in exact rhythm with the cursor.</p> <dl> 
<dt><b>cursor_trail</b></dt> 

</dl>
<pre>cursor_trail 0
</pre>
<p>Set this to a value larger than zero to enable a &quot;cursor trail&quot; animation. This is an animation that shows a &quot;trail&quot; following the movement of the text cursor. It makes it easy to follow large cursor jumps and makes for a cool visual effect of the cursor zooming around the screen. The actual value of this option controls when the animation is triggered. It is a number of milliseconds. The trail animation only follows cursors that have stayed in their position for longer than the specified number of milliseconds. This prevents trails from appearing for cursors that rapidly change their positions during UI updates in complex applications. See <b>cursor_trail_decay</b> to control the animation speed and <b>cursor_trail_start_threshold</b> to control when a cursor trail is started.</p> <dl> 
<dt><b>cursor_trail_decay</b></dt> 

</dl>
<pre>cursor_trail_decay 0.1 0.4
</pre>
<p>Controls the decay times for the cursor trail effect when the <b>cursor_trail</b> is enabled. This option accepts two positive float values specifying the fastest and slowest decay times in seconds. The first value corresponds to the fastest decay time (minimum), and the second value corresponds to the slowest decay time (maximum). The second value must be equal to or greater than the first value. Smaller values result in a faster decay of the cursor trail. Adjust these values to control how quickly the cursor trail fades away.</p> <dl> 
<dt><b>cursor_trail_start_threshold</b></dt> 

</dl>
<pre>cursor_trail_start_threshold 2
</pre>
<p>Set the distance threshold for starting the cursor trail. This option accepts one or two positive integer values. When a single value is specified, it sets the threshold for both horizontal (x) and vertical (y) movement. When two values are specified, the first sets the x (horizontal) threshold and the second sets the y (vertical) threshold. The values represent the minimum number of cells the cursor must move in each dimension before the trail is started. When the cursor moves less than the threshold in both dimensions, the trail is skipped, reducing unnecessary cursor trail animation.</p> <dl> 
<dt><b>cursor_trail_color</b></dt> 

</dl>
<pre>cursor_trail_color none
</pre>
<p>Set the color of the cursor trail when <b>cursor_trail</b> is enabled. If set to 'none' (the default), the cursor trail will use the cursor's background color. Otherwise, specify a color value (e.g., #ff0000 for red, or a named color like 'red'). This allows you to customize the appearance of the cursor trail independently of the cursor color.</p> <h2>Scrollback</h2> <dl> 
<dt><b>scrollback_lines</b></dt> 

</dl>
<pre>scrollback_lines 2000
</pre>
<p>Number of lines of history to keep in memory for scrolling back. Memory is allocated on demand. Negative numbers are (effectively) infinite scrollback. Note that using very large scrollback is not recommended as it can slow down performance of the terminal and also use large amounts of RAM. Instead, consider using <b>scrollback_pager_history_size</b>. Note that on config reload if this is changed it will only affect newly created windows, not existing ones.</p> <dl> 
<dt><b>scrollbar</b></dt> 

</dl>
<pre>scrollbar scrolled
</pre>
<p>Control when the scrollbar is displayed.</p> <dl> 
<dt><b><b>scrolled</b></b></dt> 
<dd>means when the scrolling backwards has started.</dd> 
<dt><b><b>hovered</b></b></dt> 
<dd>means when the mouse is hovering on the right edge of the window.</dd> 
<dt><b><b>scrolled-and-hovered</b></b></dt> 
<dd>means when the mouse is over the scrollbar region <i>and</i> scrolling backwards has started.</dd> 
<dt><b><b>always</b></b></dt> 
<dd>means whenever any scrollback is present</dd> 
<dt><b><b>never</b></b></dt> 
<dd>means disable the scrollbar.</dd>
</dl><dl> 
<dt><b>scrollbar_interactive</b></dt> 

</dl>
<pre>scrollbar_interactive yes
</pre>
<p>If disabled, the scrollbar will not be controllable via the mouse and all mouse events will pass through the scrollbar.</p> <dl> 
<dt><b>scrollbar_jump_on_click</b></dt> 

</dl>
<pre>scrollbar_jump_on_click yes
</pre>
<p>When enabled clicking in the scrollbar track will cause the scroll position to jump to the clicked location, otherwise the scroll position will only move towards the position by a single screenful, which is how traditional scrollbars behave.</p> <dl> 
<dt><b>scrollbar_width</b></dt> 

</dl>
<pre>scrollbar_width 0.5
</pre>
<p>The width of the scroll bar in units of cell width.</p> <dl> 
<dt><b>scrollbar_hover_width</b></dt> 

</dl>
<pre>scrollbar_hover_width 1
</pre>
<p>The width of the scroll bar when the mouse is hovering over it, in units of cell width.</p> <dl> 
<dt><b>scrollbar_handle_opacity</b></dt> 

</dl>
<pre>scrollbar_handle_opacity 0.5
</pre>
<p>The opacity of the scrollbar handle, 0 being fully transparent and 1 being full opaque.</p> <dl> 
<dt><b>scrollbar_radius</b></dt> 

</dl>
<pre>scrollbar_radius 0.3
</pre>
<p>The radius (curvature) of the scrollbar handle in units of cell width. Should be less than <b>scrollbar_width</b>.</p> <dl> 
<dt><b>scrollbar_gap</b></dt> 

</dl>
<pre>scrollbar_gap 0.1
</pre>
<p>The gap between the scrollbar and the window edge in units of cell width.</p> <dl> 
<dt><b>scrollbar_min_handle_height</b></dt> 

</dl>
<pre>scrollbar_min_handle_height 1
</pre>
<p>The minimum height of the scrollbar handle in units of cell height. Prevents the handle from becoming too small when there is a lot of scrollback.</p> <dl> 
<dt><b>scrollbar_hitbox_expansion</b></dt> 

</dl>
<pre>scrollbar_hitbox_expansion 0.25
</pre>
<p>The extra area around the handle to allow easier grabbing of the scollbar in units of cell width.</p> <dl> 
<dt><b>scrollbar_track_opacity</b></dt> 

</dl>
<pre>scrollbar_track_opacity 0
</pre>
<p>The opacity of the scrollbar track, 0 being fully transparent and 1 being full opaque.</p> <dl> 
<dt><b>scrollbar_track_hover_opacity</b></dt> 

</dl>
<pre>scrollbar_track_hover_opacity 0.1
</pre>
<p>The opacity of the scrollbar track when the mouse is over the scrollbar, 0 being fully transparent and 1 being full opaque.</p> <dl> 
<dt><b>scrollbar_handle_color</b></dt> 

</dl>
<pre>scrollbar_handle_color foreground
</pre>
<p>The color of the scrollbar handle. A value of <b>foreground</b> means to use the current foreground text color, a value of <b>selection_background</b> means to use the current selection background color. Also, you can use an arbitrary color, such as <b>#12af59</b> or <b>red</b>.</p> <dl> 
<dt><b>scrollbar_track_color</b></dt> 

</dl>
<pre>scrollbar_track_color foreground
</pre>
<p>The color of the scrollbar track. A value of <b>foreground</b> means to use the current foreground text color, a value of <b>selection_background</b> means to use the current selection background color. Also, you can use an arbitrary color, such as <b>#12af59</b> or <b>red</b>.</p> <dl> 
<dt><b>progress_bar</b></dt> 

</dl>
<pre>progress_bar top
</pre>
<p>When a program uses the OSC 9;4 escape sequence to report progress, draw a progress bar in the specified position of the window. The bar uses the same style and color settings as the scrollbar .</p> <dl> 
<dt><b><b>left</b></b></dt> 
<dd>a vertical progress bar on the left edge</dd> 
<dt><b><b>right</b></b></dt> 
<dd>a vertical progress bar on the right edge</dd> 
<dt><b><b>top</b></b></dt> 
<dd>a horizontal progress bar on the top edge</dd> 
<dt><b><b>bottom</b></b></dt> 
<dd>a horizontal progress bar on the bottom edge</dd> 
<dt><b><b>hidden</b></b></dt> 
<dd>dont show the progress bar</dd>
</dl><dl> 
<dt><b>scrollback_pager</b></dt> 

</dl>
<pre>scrollback_pager less --chop-long-lines --RAW-CONTROL-CHARS +INPUT_LINE_NUMBER
</pre>
<p>Program with which to view scrollback in a new window. The scrollback buffer is passed as STDIN to this program. If you change it, make sure the program you use can handle ANSI escape sequences for colors and text formatting. INPUT_LINE_NUMBER in the command line above will be replaced by an integer representing which line should be at the top of the screen. Similarly CURSOR_LINE and CURSOR_COLUMN will be replaced by the current cursor position or set to 0 if there is no cursor, for example, when showing the last command output.</p>
<p>If you would rather use neovim to view the scrollback, use something like this:</p> 
<pre>scrollback_pager nvim --cmd 'set eventignore=FileType' +'nnoremap q ZQ' +'call nvim_open_term(0, {})' +'set nomodified nolist' +'$' -
</pre>
<p>The above works for neovim 0.12 and newer. There is also a dedicated plugin kitty-scrollback.nvim &lt;https://github.com/mikesmithgh/kitty-scrollback.nvim&gt; you can use with more features that works with older neovim as well.</p> <dl> 
<dt><b>scrollback_pager_history_size</b></dt> 

</dl>
<pre>scrollback_pager_history_size 0
</pre>
<p>Separate scrollback history size (in MB), used only for browsing the scrollback buffer with pager. This separate buffer is not available for interactive scrolling but will be piped to the pager program when viewing scrollback buffer in a separate window. The current implementation stores the data in UTF-8, so approximately 10000 lines per megabyte at 100 chars per line, for pure ASCII, unformatted text. A value of zero or less disables this feature. The maximum allowed size is 4GB. Note that on config reload if this is changed it will only affect newly created windows, not existing ones.</p> <dl> 
<dt><b>scrollback_fill_enlarged_window</b></dt> 

</dl>
<pre>scrollback_fill_enlarged_window no
</pre>
<p>Fill new space with lines from the scrollback buffer after enlarging a window.</p> <dl> 
<dt><b>wheel_scroll_multiplier</b></dt> 

</dl>
<pre>wheel_scroll_multiplier 5.0
</pre>
<p>Multiplier for the number of lines scrolled by the mouse wheel. Note that this is only used for low precision scrolling devices, not for high precision scrolling devices on platforms such as macOS and Wayland. Use negative numbers to change scroll direction. See also <b>wheel_scroll_min_lines</b>.</p> <dl> 
<dt><b>wheel_scroll_min_lines</b></dt> 

</dl>
<pre>wheel_scroll_min_lines 1
</pre>
<p>The minimum number of lines scrolled by the mouse wheel. The <b>scroll</b> <b>multiplier</b> only takes effect after it reaches this number. Note that this is only used for low precision scrolling devices like wheel mice that scroll by very small amounts when using the wheel. With a negative number, the minimum number of lines will always be added.</p> <dl> 
<dt><b>touch_scroll_multiplier</b></dt> 

</dl>
<pre>touch_scroll_multiplier 1.0
</pre>
<p>Multiplier for the number of lines scrolled by a touchpad. Note that this is only used for high precision scrolling devices on platforms such as macOS and Wayland. Use negative numbers to change scroll direction.</p> <dl> 
<dt><b>pixel_scroll</b></dt> 

</dl>
<pre>pixel_scroll yes
</pre>
<p>Enable per-pixel scrolling, in the kitty scrollback buffer, when using high precision input devices (for example touchpads). When enabled, kitty's own scrollback will move by sub-line increments instead of only whole lines. This does not affect applications running inside the terminal (for example full-screen TUIs) that handle scrolling themselves.</p> <dl> 
<dt><b>momentum_scroll</b></dt> 

</dl>
<pre>momentum_scroll 0.96
</pre>
<p>The amount of friction to apply to slow down momentum (inertial) scrolling. A number from 0 to 1, with 0 meaning no momentum scrolling and 1 meaning infinite scrolling. Note that this setting only applies on platforms such as Wayland, that do not provide native momentum scrolling. On macOS, the native OS based momentum scrolling is used. Also, momentum scrolling only applies to &quot;finger&quot; based devices such as touchpads and touchscreens. Changes to this setting only take effect after a kitty restart.</p> <h2>Mouse</h2> <dl> 
<dt><b>mouse_hide_wait</b></dt> 

</dl>
<pre>mouse_hide_wait 3.0
</pre>
<p>Hide mouse cursor after the specified number of seconds of the mouse not being used. Set to zero to disable mouse cursor hiding. Set to a negative value to hide the mouse cursor immediately when typing text. Disabled by default on macOS as getting it to work robustly with the ever-changing sea of bugs that is Cocoa is too much effort.</p>
<p>By default, once the cursor is hidden, it is immediately unhidden on any further mouse events.</p> <dl> 
<dt><b>Two formats are supported:</b></dt> 

</dl> <ul> <li><b>&lt;hide-wait&gt;</b></li> <li><b>&lt;hide-wait&gt; &lt;unhide-wait&gt; &lt;unhide-threshold&gt; &lt;scroll-unhide&gt;</b></li>
</ul>
<p>To change the unhide behavior, the optional parameters <b>&lt;unhide-wait&gt;</b>, <b>&lt;unhide-threshold&gt;</b>, and <b>&lt;scroll-unhide&gt;</b> may be set.</p> <dl> 
<dt><b><b>&lt;unhide-wait&gt;</b></b></dt> 
<dd>Waits for the specified number of seconds after mouse events before unhiding the mouse cursor. Set to zero to unhide mouse cursor immediately on mouse activity. This is useful to prevent the mouse cursor from unhiding on accidental swipes on the trackpad.</dd> 
<dt><b><b>&lt;unhide-threshold&gt;</b></b></dt> 
<dd>Sets the threshold of mouse activity required to unhide the mouse cursor, when the &lt;unhide-wait&gt; option is non-zero. When &lt;unhide-wait&gt; is zero, this has no effect. <p>For example, if <b>&lt;unhide-threshold&gt;</b> is 40 and <b>&lt;unhide-wait&gt;</b> is 2.5, when kitty detects a mouse event, it records the number of mouse events in the next 2.5 seconds, and checks if that exceeds 40 * 2.5 = 100. If it does, then the mouse cursor is unhidden, otherwise nothing happens.</p> </dd> 
<dt><b><b>&lt;scroll-unhide&gt;</b></b></dt> 
<dd>Controls what mouse events may unhide the mouse cursor. If enabled, both scroll and movement events may unhide the cursor. If disabled, only mouse movements can unhide the cursor.</dd> 
<dt><b>Examples of valid values:</b></dt> 

</dl> <ul> <li><b>0.0</b></li> <li><b>1.0</b></li> <li><b>-1.0</b></li> <li><b>0.1 3.0 40 yes</b></li>
</ul>
<dl> 
<dt><b>url_color, url_style</b></dt> 

</dl>
<pre>url_color #0087bd
url_style curly
</pre>
<p>The color and style for highlighting URLs on mouse-over. <b>url_style</b> can be one of: <b>none</b>, <b>straight</b>, <b>double</b>, <b>curly</b>, <b>dotted</b>, <b>dashed</b>.</p> <dl> 
<dt><b>open_url_with</b></dt> 

</dl>
<pre>open_url_with default
</pre>
<p>The program to open clicked URLs. The special value <b>default</b> will first look for any URL handlers defined via the Scripting the mouse click facility and if non are found, it will use the Operating System's default URL handler (<b>open</b> on macOS and <b>xdg-open</b> on Linux).</p> <dl> 
<dt><b>url_prefixes</b></dt> 

</dl>
<pre>url_prefixes file ftp ftps gemini git gopher http https irc ircs kitty mailto news sftp ssh
</pre>
<p>The set of URL prefixes to look for when detecting a URL under the mouse cursor.</p> <dl> 
<dt><b>detect_urls</b></dt> 

</dl>
<pre>detect_urls yes
</pre>
<p>Detect URLs under the mouse. Detected URLs are highlighted with an underline and the mouse cursor becomes a hand over them. Even if this option is disabled, URLs are still clickable. See also the <b>underline_hyperlinks</b> option to control how hyperlinks (as opposed to plain text URLs) are displayed.</p> <dl> 
<dt><b>url_excluded_characters</b></dt> 

</dl><p>Additional characters to be disallowed from URLs, when detecting URLs under the mouse cursor. By default, all characters that are legal in URLs are allowed. Additionally, newlines are allowed (but stripped). This is to accommodate programs such as mutt that add hard line breaks even for continued lines. <b>\n</b> can be added to this option to disable this behavior. Special characters can be specified using backslash escapes, to specify a backslash use a double backslash.</p> <dl> 
<dt><b>show_hyperlink_targets</b></dt> 

</dl>
<pre>show_hyperlink_targets never
</pre>
<p>When the mouse hovers over a terminal hyperlink, show the actual URL that will be activated when the hyperlink is clicked. Set to <b>ctrl</b>, <b>cmd</b>, <b>alt</b> or <b>shift</b> to show only while the corresponding modifier key is pressed (<b>Ctrl</b>, <b>Super</b> (macOS <b>Cmd</b>), <b>Shift</b>). If multiple modifiers are pressed, the URL is shown as long as the configured modifier is among them. <b>always</b> to always show, or <b>never</b> to never show.</p> <dl> 
<dt><b>underline_hyperlinks</b></dt> 

</dl>
<pre>underline_hyperlinks hover
</pre>
<p>Control how hyperlinks are underlined. They can either be underlined on mouse <b>hover</b>, <b>always</b> (i.e. permanently underlined) or <b>never</b> which means that kitty will not apply any underline styling to hyperlinks. Note that the value of <b>always</b> only applies to real (OSC 8) hyperlinks not text that is detected to be a URL on mouse hover. Uses the <b>url_style</b> and <b>url_color</b> settings for the underline style. Note that reloading the config and changing this value to/from <b>always</b> will only affect text subsequently received by kitty.</p> <dl> 
<dt><b>copy_on_select</b></dt> 

</dl>
<pre>copy_on_select no
</pre>
<p>Copy to clipboard or a private buffer on select. With this set to <b>clipboard</b>, selecting text with the mouse will cause the text to be copied to clipboard. Useful on platforms such as macOS that do not have the concept of primary selection. You can instead specify a name such as <b>a1</b> to copy to a private kitty buffer. Map a shortcut with the <b>paste_from_buffer</b> action to paste from this private buffer. For example:</p> 
<pre>copy_on_select a1
map shift+cmd+v paste_from_buffer a1
</pre>
<p>Note that copying to the clipboard is a security risk, as all programs, including websites open in your browser can read the contents of the system clipboard.</p> <dl> 
<dt><b>clear_selection_on_clipboard_loss</b></dt> 

</dl>
<pre>clear_selection_on_clipboard_loss no
</pre>
<p>When the contents of the clipboard no longer reflect the current selection, clear it. This is primarily useful on platforms such as Linux where selecting text automatically copies it to a special &quot;primary selection&quot; clipboard or if you have <b>copy_on_select</b> set to <b>clipboard</b>.</p>
<p>Note that on macOS the system does not provide notifications when the clipboard owner is changed, so there, copying to clipboard in a non-kitty application will not clear selections even if <b>copy_on_select</b> is enabled.</p> <dl> 
<dt><b>paste_actions</b></dt> 

</dl>
<pre>paste_actions quote-urls-at-prompt,confirm
</pre>
<p>A comma separated list of actions to take when pasting or dropping text into the terminal. The supported paste actions are:</p> <dl> 
<dt><b><b>quote-urls-at-prompt</b>:</b></dt> 
<dd>If the text being pasted is a URL and the cursor is at a shell prompt, automatically quote the URL (needs <b>shell_integration</b>).</dd> 
<dt><b><b>replace-dangerous-control-codes</b></b></dt> 
<dd>Replace dangerous control codes from pasted text, without confirmation.</dd> 
<dt><b><b>replace-newline</b></b></dt> 
<dd>Replace the newline character from pasted text, without confirmation.</dd> 
<dt><b><b>confirm</b>:</b></dt> 
<dd>Confirm the paste if the text to be pasted contains any terminal control codes as this can be dangerous, leading to code execution if the shell/program running in the terminal does not properly handle these.</dd> 
<dt><b><b>confirm-if-large</b></b></dt> 
<dd>Confirm the paste if it is very large (larger than 16KB) as pasting large amounts of text into shells can be very slow.</dd> 
<dt><b><b>filter</b>:</b></dt> 
<dd>Run the filter_paste() function from the file <b>paste-actions.py</b> in the kitty config directory on the pasted text. The text returned by the function will be actually pasted.</dd> 
<dt><b><b>no-op</b>:</b></dt> 
<dd>Has no effect.</dd>
</dl><dl> 
<dt><b>strip_trailing_spaces</b></dt> 

</dl>
<pre>strip_trailing_spaces never
</pre>
<p>Remove spaces at the end of lines when copying to clipboard. A value of <b>smart</b> will do it when using normal selections, but not rectangle selections. A value of <b>always</b> will always do it.</p> <dl> 
<dt><b>select_by_word_characters</b></dt> 

</dl>
<pre>select_by_word_characters @-./_~?&amp;=%+#
</pre>
<p>Characters considered part of a word when double clicking. In addition to these characters any character that is marked as an alphanumeric character in the Unicode database will be matched.</p> <dl> 
<dt><b>select_by_word_characters_forward</b></dt> 

</dl><p>Characters considered part of a word when extending the selection forward on double clicking. In addition to these characters any character that is marked as an alphanumeric character in the Unicode database will be matched.</p>
<p>If empty (default) <b>select_by_word_characters</b> will be used for both directions.</p> <dl> 
<dt><b>click_interval</b></dt> 

</dl>
<pre>click_interval -1.0
</pre>
<p>The interval between successive clicks to detect double/triple clicks (in seconds). Negative numbers will use the system default instead, if available, or fallback to 0.5.</p> <dl> 
<dt><b>focus_follows_mouse</b></dt> 

</dl>
<pre>focus_follows_mouse no
</pre>
<p>Set the active window to the window under the mouse when the mouse crosses into a different window. The active window does not change while the mouse moves around within a single window, so an accidental mouse bump will not undo a keyboard-driven window switch. Setting it to <b>drop</b> means focus will only be changed when a drag and drop happens in a window. On macOS, this will also cause the OS Window under the mouse to be focused automatically when the mouse enters it, as long as the kitty application is the active application.</p> <dl> 
<dt><b>pointer_shape_when_grabbed</b></dt> 

</dl>
<pre>pointer_shape_when_grabbed arrow
</pre>
<p>The shape of the mouse pointer when the program running in the terminal grabs the mouse.</p> <dl> 
<dt><b>default_pointer_shape</b></dt> 

</dl>
<pre>default_pointer_shape beam
</pre>
<p>The default shape of the mouse pointer.</p> <dl> 
<dt><b>pointer_shape_when_dragging</b></dt> 

</dl>
<pre>pointer_shape_when_dragging beam crosshair
</pre>
<p>The default shape of the mouse pointer when dragging across text. The optional second value sets the shape when dragging in rectangular selection mode.</p> <dl> 
<dt><b>drag_threshold</b></dt> 

</dl>
<pre>drag_threshold 5
</pre>
<p>The threshold distance the mouse must move to start a drag and drop. Dragging works for tabs and windows. You can drag tabs to re-order them, detach them into new OS Windows or move them to another OS Window. Similarly, by dragging the titlebar of a window (see <b>toggle_window_title_bars</b>) you can re-order it in its layout, detach it or move it to another tab. A value of zero disables all dragging.</p>
<p>Note that on Wayland, because of poor design &lt;https://gitlab.freedesktop.org/wayland/wayland/-/issues/140&gt; cancelling a drag will detach the tab. This is worked around for compositors that support xdg-toplevel-drag &lt;https://wayland.app/protocols/xdg-toplevel-drag-v1&gt;.</p> <h3>Mouse actions</h3>
<p>Mouse buttons can be mapped to perform arbitrary actions. The syntax is:</p> 
<pre>mouse_map button-name event-type modes action
</pre>
<p>Where <b>button-name</b> is one of <b>left</b>, <b>middle</b>, <b>right</b>, <b>b1</b> ... <b>b8</b> with added keyboard modifiers. For example: <b>ctrl+shift+left</b> refers to holding the <b>Ctrl</b>+<b>Shift</b> keys while clicking with the left mouse button. The value <b>b1</b> ... <b>b8</b> can be used to refer to up to eight buttons on a mouse.</p>
<p><b>event-type</b> is one of <b>press</b>, <b>release</b>, <b>doublepress</b>, <b>triplepress</b>, <b>click</b>, <b>doubleclick</b>. <b>modes</b> indicates whether the action is performed when the mouse is grabbed by the program running in the terminal, or not. The values are <b>grabbed</b> or <b>ungrabbed</b> or a comma separated combination of them. <b>grabbed</b> refers to when the program running in the terminal has requested mouse events. Note that the click and double click events have a delay of <b>click_interval</b> to disambiguate from double and triple presses.</p>
<p>You can run kitty with the <b>kitty --debug-input</b> command line option to see mouse events. See the builtin actions below to get a sense of what is possible.</p>
<p>If you want to unmap a button, map it to nothing. For example, to disable opening of URLs with a plain click:</p> 
<pre>mouse_map left click ungrabbed
</pre>
<p>See all the mappable actions including mouse actions here.</p>
<p><b>Note:</b></p> <p>Once a selection is started, releasing the button that started it will automatically end it and no release event will be dispatched.</p><dl> 
<dt><b>clear_all_mouse_actions</b></dt> 

</dl>
<pre>clear_all_mouse_actions no
</pre>
<p>Remove all mouse action definitions up to this point. Useful, for instance, to remove the default mouse actions.</p> <dl> 
<dt><b>Click the link under the mouse or move the cursor</b></dt> 

</dl>
<pre>mouse_map left click ungrabbed mouse_handle_click selection link prompt
</pre>
<p>First check for a selection and if one exists do nothing. Then check for a link under the mouse cursor and if one exists, click it. Finally check if the click happened at the current shell prompt and if so, move the cursor to the click location. Note that this requires shell integration to work.</p> <dl> 
<dt><b>Click the link under the mouse or move the cursor even when grabbed</b></dt> 

</dl>
<pre>mouse_map shift+left click grabbed,ungrabbed mouse_handle_click selection link prompt
</pre>
<p>Same as above, except that the action is performed even when the mouse is grabbed by the program running in the terminal.</p> <dl> 
<dt><b>Click the link under the mouse cursor</b></dt> 

</dl>
<pre>mouse_map ctrl+shift+left release grabbed,ungrabbed mouse_handle_click link
</pre>
<p>Variant with <b>Ctrl</b>+<b>Shift</b> is present because the simple click based version has an unavoidable delay of <b>click_interval</b>, to disambiguate clicks from double clicks.</p> <dl> 
<dt><b>Discard press event for link click</b></dt> 

</dl>
<pre>mouse_map ctrl+shift+left press grabbed discard_event
</pre>
<p>Prevent this press event from being sent to the program that has grabbed the mouse, as the corresponding release event is used to open a URL.</p> <dl> 
<dt><b>Paste from the primary selection</b></dt> 

</dl>
<pre>mouse_map middle release ungrabbed paste_from_selection
</pre>
<dl> 
<dt><b>Start selecting text</b></dt> 

</dl>
<pre>mouse_map left press ungrabbed mouse_selection normal
</pre>
<p>If you would like to drag and drop hyperlinks or detected URLs, instead of <b>normal</b> use <b>drag_or_normal_select</b>, then if a hyperlink is under the mouse it will be dragged based on <b>drag_threshold</b> otherwise a normal selection will be performed.</p> <dl> 
<dt><b>Start selecting text in a rectangle</b></dt> 

</dl>
<pre>mouse_map ctrl+alt+left press ungrabbed mouse_selection rectangle
</pre>
<dl> 
<dt><b>Select a word</b></dt> 

</dl>
<pre>mouse_map left doublepress ungrabbed mouse_selection word
</pre>
<dl> 
<dt><b>Select a line</b></dt> 

</dl>
<pre>mouse_map left triplepress ungrabbed mouse_selection line
</pre>
<dl> 
<dt><b>Select line from first cell</b></dt> 

</dl>
<pre>mouse_map alt+left triplepress ungrabbed mouse_selection line_from_begin
</pre>
<dl> 
<dt><b>Select line from point</b></dt> 

</dl>
<pre>mouse_map ctrl+alt+left triplepress ungrabbed mouse_selection line_from_point
</pre>
<p>Select from the clicked point to the end of the line. If you would like to select the word at the point and then extend to the rest of the line, change <i>line_from_point</i> to <i>word_and_line_from_point</i>.</p> <dl> 
<dt><b>Extend the current selection</b></dt> 

</dl>
<pre>mouse_map right press ungrabbed mouse_selection extend
</pre>
<p>If you want only the end of the selection to be moved instead of the nearest boundary, use <b>move-end</b> instead of <b>extend</b>.</p> <dl> 
<dt><b>Extend the current selection with shift</b></dt> 

</dl>
<pre>mouse_map shift+left press ungrabbed mouse_selection extend
</pre>
<p>If you want only the end of the selection to be moved instead of the nearest boundary, use <b>move-end</b> instead of <b>extend</b>.</p> <dl> 
<dt><b>Paste from the primary selection even when grabbed</b></dt> 

</dl>
<pre>mouse_map shift+middle release ungrabbed,grabbed paste_selection
mouse_map shift+middle press grabbed discard_event
</pre>
<dl> 
<dt><b>Start selecting text even when grabbed</b></dt> 

</dl>
<pre>mouse_map shift+left press grabbed mouse_selection normal
</pre>
<dl> 
<dt><b>Start selecting text in a rectangle even when grabbed</b></dt> 

</dl>
<pre>mouse_map ctrl+shift+alt+left press ungrabbed,grabbed mouse_selection rectangle
</pre>
<dl> 
<dt><b>Select a word even when grabbed</b></dt> 

</dl>
<pre>mouse_map shift+left doublepress ungrabbed,grabbed mouse_selection word
</pre>
<dl> 
<dt><b>Select a line even when grabbed</b></dt> 

</dl>
<pre>mouse_map shift+left triplepress ungrabbed,grabbed mouse_selection line
</pre>
<dl> 
<dt><b>Select line from first cell even when grabbed</b></dt> 

</dl>
<pre>mouse_map shift+alt+left triplepress ungrabbed,grabbed mouse_selection line_from_begin
</pre>
<dl> 
<dt><b>Select line from point even when grabbed</b></dt> 

</dl>
<pre>mouse_map ctrl+shift+alt+left triplepress ungrabbed,grabbed mouse_selection line_from_point
</pre>
<p>Select from the clicked point to the end of the line even when grabbed. If you would like to select the word at the point and then extend to the rest of the line, change <i>line_from_point</i> to <i>word_and_line_from_point</i>.</p> <dl> 
<dt><b>Extend the current selection even when grabbed</b></dt> 

</dl>
<pre>mouse_map shift+right press ungrabbed,grabbed mouse_selection extend
</pre>
<dl> 
<dt><b>Show clicked command output in pager</b></dt> 

</dl>
<pre>mouse_map ctrl+shift+right press ungrabbed mouse_show_command_output
</pre>
<p>Requires shell integration to work.</p> <h2>Performance tuning</h2> <dl> 
<dt><b>repaint_delay</b></dt> 

</dl>
<pre>repaint_delay 10
</pre>
<p>Delay between screen updates (in milliseconds). Decreasing it, increases frames-per-second (FPS) at the cost of more CPU usage. The default value yields ~100 FPS which is more than sufficient for most uses. Note that to actually achieve 100 FPS, you have to either set <b>sync_to_monitor</b> to <b>no</b> or use a monitor with a high refresh rate. Also, to minimize latency when there is pending input to be processed, this option is ignored.</p> <dl> 
<dt><b>input_delay</b></dt> 

</dl>
<pre>input_delay 3
</pre>
<p>Delay before input from the program running in the terminal is processed (in milliseconds). Note that decreasing it will increase responsiveness, but also increase CPU usage and might cause flicker in full screen programs that redraw the entire screen on each loop, because kitty is so fast that partial screen updates will be drawn. This setting is ignored when the input buffer is almost full.</p> <dl> 
<dt><b>sync_to_monitor</b></dt> 

</dl>
<pre>sync_to_monitor yes
</pre>
<p>Sync screen updates to the refresh rate of the monitor. This prevents screen tearing &lt;https://en.wikipedia.org/wiki/Screen_tearing&gt; when scrolling. However, it limits the rendering speed to the refresh rate of your monitor. With a very high speed mouse/high keyboard repeat rate, you may notice some slight input latency. If so, set this to <b>no</b>.</p> <h2>Terminal bell</h2> <dl> 
<dt><b>enable_audio_bell</b></dt> 

</dl>
<pre>enable_audio_bell yes
</pre>
<p>The audio bell. Useful to disable it in environments that require silence.</p> <dl> 
<dt><b>visual_bell_duration</b></dt> 

</dl>
<pre>visual_bell_duration 0.0
</pre>
<p>The visual bell duration (in seconds). Flash the screen when a bell occurs for the specified number of seconds. Set to zero to disable. The flash is animated, fading in and out over the specified duration. The easing function used for the fading can be controlled. For example, <b>2.0 linear</b> will casuse the flash to fade in and out linearly. The default if unspecified is to use <b>ease-in-out</b> which fades slowly at the start, middle and end. You can specify different easing functions for the fade-in and fade-out parts, like this: <b>2.0 ease-in linear</b>. kitty supports all the CSS easing functions &lt;https://developer.mozilla.org/en-US/docs/Web/CSS/easing-function&gt;.</p> <dl> 
<dt><b>visual_bell_color</b></dt> 

</dl>
<pre>visual_bell_color none
</pre>
<p>The color used by visual bell. Set to <b>none</b> will fall back to selection background color. If you feel that the visual bell is too bright, you can set it to a darker color.</p> <dl> 
<dt><b>window_alert_on_bell</b></dt> 

</dl>
<pre>window_alert_on_bell yes
</pre>
<p>Request window attention on bell. Makes the dock icon bounce on macOS or the taskbar flash on Linux.</p> <dl> 
<dt><b>bell_on_tab</b></dt> 

</dl>
<pre>bell_on_tab &quot;🔔 &quot;
</pre>
<p>Some text or a Unicode symbol to show on the tab if a window in the tab that does not have focus has a bell. If you want to use leading or trailing spaces, surround the text with quotes. See <b>tab_title_template</b> for how this is rendered.</p>
<p>For backwards compatibility, values of <b>yes</b>, <b>y</b> and <b>true</b> are converted to the default bell symbol and <b>no</b>, <b>n</b>, <b>false</b> and <b>none</b> are converted to the empty string.</p> <dl> 
<dt><b>command_on_bell</b></dt> 

</dl>
<pre>command_on_bell none
</pre>
<p>Program to run when a bell occurs. The environment variable <b>KITTY_CHILD_CMDLINE</b> can be used to get the program running in the window in which the bell occurred.</p> <dl> 
<dt><b>macos_dock_badge_on_bell</b></dt> 

</dl>
<pre>macos_dock_badge_on_bell yes
</pre>
<p>Show a badge on kitty's dock icon when a bell occurs and kitty is not the active application (macOS only). The badge is automatically cleared when kitty regains focus.</p> <dl> 
<dt><b>bell_path</b></dt> 

</dl>
<pre>bell_path none
</pre>
<p>Path to a sound file to play as the bell sound. If set to <b>none</b>, the system default bell sound is used. Must be in a format supported by the operating systems sound API, such as WAV or OGA on Linux (libcanberra) or AIFF, MP3 or WAV on macOS (NSSound). Relative paths are resolved with respect to the kitty config directory.</p> <dl> 
<dt><b>linux_bell_theme</b></dt> 

</dl>
<pre>linux_bell_theme __custom
</pre>
<p>The XDG Sound Theme kitty will use to play the bell sound. On Wayland, when the compositor supports it, it is asked to play the system default bell sound, and this setting has no effect. Note that Hyprland claims to support this protocol, but does not actually play a sound &lt;https://github.com/hyprwm/Hyprland/issues/10488&gt;. This setting defaults to the custom theme name specified in the XDG Sound theme specification &lt;https://specifications.freedesktop.org/sound-theme-spec/latest/sound_lookup.html&gt; with the contents:</p> <p>[Sound Theme]</p><p>Inherits=name-of-the-sound-theme-you-want-to-use</p>
<p>Replace <b>name-of-the-sound-theme-you-want-to-use</b> with the actual theme name. Now all compliant applications should use sounds from this theme.</p> <h2>Window layout</h2> <dl> 
<dt><b>remember_window_size, initial_window_width, initial_window_height</b></dt> 

</dl>
<pre>remember_window_size  yes
initial_window_width  640
initial_window_height 400
</pre>
<p>If enabled, the OS Window size will be remembered so that new instances of kitty will have the same size as the previous instance. If disabled, the OS Window will initially have size configured by initial_window_width/height, in pixels. You can use a suffix of &quot;c&quot; on the width/height values to have them interpreted as number of cells instead of pixels. Note that on Wayland, whether initial window sizes specified in cells works when using fractional scaling is compositor dependent.</p> <dl> 
<dt><b>remember_window_position</b></dt> 

</dl>
<pre>remember_window_position no
</pre>
<p>If enabled, the OS Window position will be remembered so that new instances of kitty will have the same position as the previous instance. If disabled, the OS Window will be placed by the window manager. Note that remembering of position only works if the underlying desktop environment/window manager supports it. It never works on Wayland. See also <b>kitty --position</b> to specify the position when launching kitty.</p> <dl> 
<dt><b>enabled_layouts</b></dt> 

</dl>
<pre>enabled_layouts *
</pre>
<p>The enabled window layouts. A comma separated list of layout names. The special value <b>all</b> means all layouts. The first listed layout will be used as the startup layout. Default configuration is all layouts in alphabetical order. For a list of available layouts, see the Layouts.</p> <dl> 
<dt><b>window_resize_step_cells, window_resize_step_lines</b></dt> 

</dl>
<pre>window_resize_step_cells 2
window_resize_step_lines 2
</pre>
<p>The step size (in units of cell width/cell height) to use when resizing kitty windows in a layout with the shortcut <b>ctrl+shift+r</b>. The cells value is used for horizontal resizing, and the lines value is used for vertical resizing.</p> <dl> 
<dt><b>window_border_width</b></dt> 

</dl>
<pre>window_border_width 0.5pt
</pre>
<p>The width of window borders. Can be either in pixels (px) or pts (pt). Values in pts will be rounded to the nearest number of pixels based on screen resolution. If not specified, the unit is assumed to be pts. Note that borders are displayed only when more than one window is visible. They are meant to separate multiple windows.</p> <dl> 
<dt><b>draw_minimal_borders</b></dt> 

</dl>
<pre>draw_minimal_borders yes
</pre>
<p>Draw only the minimum borders needed. This means that only the borders that separate the window from a neighbor are drawn. Note that setting a non-zero <b>window_margin_width</b> overrides this and causes all borders to be drawn.</p> <dl> 
<dt><b>draw_window_borders_for_single_window</b></dt> 

</dl>
<pre>draw_window_borders_for_single_window no
</pre>
<p>Draw borders around a window even when there is only a single window visible. When enabled and there is only a single window, full borders are drawn around it (as if <b>draw_minimal_borders</b> is false). The border will show in the active color when the window is focused and the OS window has focus, and in the inactive color when the OS window loses focus. This provides a clear visual indicator of whether the kitty window is focused. When there are multiple windows visible, this option has no effect and normal border drawing rules apply.</p> <dl> 
<dt><b>window_margin_width</b></dt> 

</dl>
<pre>window_margin_width 0
</pre>
<p>The window margin (in pts) (blank area outside the border). A single value sets all four sides. Two values set the vertical and horizontal sides. Three values set top, horizontal and bottom. Four values set top, right, bottom and left.</p> <dl> 
<dt><b>single_window_margin_width</b></dt> 

</dl>
<pre>single_window_margin_width -1
</pre>
<p>The window margin to use when only a single window is visible (in pts). Negative values will cause the value of <b>window_margin_width</b> to be used instead. A single value sets all four sides. Two values set the vertical and horizontal sides. Three values set top, horizontal and bottom. Four values set top, right, bottom and left.</p> <dl> 
<dt><b>window_padding_width</b></dt> 

</dl>
<pre>window_padding_width 0
</pre>
<p>The window padding (in pts) (blank area between the text and the window border). A single value sets all four sides. Two values set the vertical and horizontal sides. Three values set top, horizontal and bottom. Four values set top, right, bottom and left.</p> <dl> 
<dt><b>single_window_padding_width</b></dt> 

</dl>
<pre>single_window_padding_width -1
</pre>
<p>The window padding to use when only a single window is visible (in pts). Negative values will cause the value of <b>window_padding_width</b> to be used instead. A single value sets all four sides. Two values set the vertical and horizontal sides. Three values set top, horizontal and bottom. Four values set top, right, bottom and left.</p> <dl> 
<dt><b>placement_strategy</b></dt> 

</dl>
<pre>placement_strategy center
</pre>
<p>When the window size is not an exact multiple of the cell size, the cell area of the terminal window will have some extra padding on the sides. You can control how that padding is distributed with this option. Using a value of <b>center</b> means the cell area will be placed centrally. A value of <b>top-left</b> means the padding will be only at the bottom and right edges. The value can be one of: <b>top-left</b>, <b>top</b>, <b>top-right</b>, <b>left</b>, <b>center</b>, <b>right</b>, <b>bottom-left</b>, <b>bottom</b>, <b>bottom-right</b>.</p> <dl> 
<dt><b>active_border_color</b></dt> 

</dl>
<pre>active_border_color #00ff00
</pre>
<p>The color for the border of the active window. Set this to <b>none</b> to not draw borders around the active window.</p> <dl> 
<dt><b>inactive_border_color</b></dt> 

</dl>
<pre>inactive_border_color #cccccc
</pre>
<p>The color for the border of inactive windows.</p> <dl> 
<dt><b>bell_border_color</b></dt> 

</dl>
<pre>bell_border_color #ff5a00
</pre>
<p>The color for the border of inactive windows in which a bell has occurred.</p> <dl> 
<dt><b>inactive_text_alpha</b></dt> 

</dl>
<pre>inactive_text_alpha 1.0
</pre>
<p>Fade the text in inactive windows by the specified amount. This must be a number between -1 and 1. The absolute value controls the actual opacity, with zero being fully faded and one being fully opaque. When a positive number is used the text is faded even if only a single window is visible when the OS window is not focused. Negative numbers means that text is only faded when more than one kitty window is visible in an OS Window. Fading happens in all but the active window, even if the OS Window is not focused. Thus this is useful if you want to rely on the window manager to indicate OS Window focus and this feature to indicate which kitty window is active insidethe OS Window.</p> <dl> 
<dt><b>hide_window_decorations</b></dt> 

</dl>
<pre>hide_window_decorations no
</pre>
<p>Hide the window decorations (title-bar and window borders) with <b>yes</b>. On macOS, <b>titlebar-only</b> and <b>titlebar-and-corners</b> can be used to only hide the titlebar and the rounded corners.</p>
<p>On Wayland, <b>titlebar-only</b> can be used to hide the titlebar while keeping the window shadow for resizing. On compositors that have server-side decorations (such as anything but GNOME), both <b>yes</b> and <b>titlebar-only</b> force client-side decoration mode.</p>
<p>Whether this works and exactly what effect it has depends on the window manager/operating system. Note that the effects of changing this option when reloading config are undefined. When using <b>titlebar-only</b> on macOS, it is useful to also set <b>window_margin_width</b> and <b>placement_strategy</b> to prevent the rounded corners from clipping text. Or use <b>titlebar-and-corners</b>.</p> <dl> 
<dt><b>window_logo_path</b></dt> 

</dl>
<pre>window_logo_path none
</pre>
<p>Path to a logo image. Must be in PNG/JPEG/WEBP/GIF/TIFF/BMP format. Relative paths are interpreted relative to the kitty config directory. The logo is displayed in a corner of every kitty window. The position is controlled by <b>window_logo_position</b>. Individual windows can be configured to have different logos either using the <b>launch</b> action or the remote control facility.</p> <dl> 
<dt><b>window_logo_position</b></dt> 

</dl>
<pre>window_logo_position bottom-right
</pre>
<p>Where to position the window logo in the window. The value can be one of: <b>top-left</b>, <b>top</b>, <b>top-right</b>, <b>left</b>, <b>center</b>, <b>right</b>, <b>bottom-left</b>, <b>bottom</b>, <b>bottom-right</b>.</p> <dl> 
<dt><b>window_logo_alpha</b></dt> 

</dl>
<pre>window_logo_alpha 0.5
</pre>
<p>The amount the logo should be faded into the background. With zero being fully faded and one being fully opaque.</p> <dl> 
<dt><b>window_logo_scale</b></dt> 

</dl>
<pre>window_logo_scale 0
</pre>
<p>The percentage (0-100] of the window size to which the logo should scale. Using a single number means the logo is scaled to that percentage of the shortest window dimension, while preserving aspect ratio of the logo image.</p>
<p>Using two numbers means the width and height of the logo are scaled to the respective percentage of the window's width and height.</p>
<p>Using zero as the percentage disables scaling in that dimension. A single zero (the default) disables all scaling of the window logo.</p> <dl> 
<dt><b>resize_debounce_time</b></dt> 

</dl>
<pre>resize_debounce_time 0.1 0.5
</pre>
<p>The time to wait (in seconds) before asking the program running in kitty to resize and redraw the screen during a live resize of the OS window, when no new resize events have been received, i.e. when resizing is either paused or finished. On platforms such as macOS, where the operating system sends events corresponding to the start and end of a live resize, the second number is used for redraw-after-pause since kitty can distinguish between a pause and end of resizing. On such systems the first number is ignored and redraw is immediate after end of resize. On other systems only the first number is used so that kitty is &quot;ready&quot; quickly after the end of resizing, while not also continuously redrawing, to save energy.</p> <dl> 
<dt><b>resize_in_steps</b></dt> 

</dl>
<pre>resize_in_steps no
</pre>
<p>Resize the OS window in steps as large as the cells, instead of with the usual pixel accuracy. Combined with <b>initial_window_width</b> and <b>initial_window_height</b> in number of cells, this option can be used to keep the margins as small as possible when resizing the OS window. Note that this does not currently work on Wayland.</p> <dl> 
<dt><b>visual_window_select_characters</b></dt> 

</dl>
<pre>visual_window_select_characters 1234567890ABCDEFGHIJKLMNOPQRSTUVWXYZ
</pre>
<p>The list of characters for visual window selection. For example, for selecting a window to focus on with <b>ctrl+shift+f7</b>. The value should be a series of unique numbers or alphabets, case insensitive, from the set <b>0-9A-Z`-=[];',./\</b>. Specify your preference as a string of characters.</p> <dl> 
<dt><b>confirm_os_window_close</b></dt> 

</dl>
<pre>confirm_os_window_close -1
</pre>
<p>Ask for confirmation when closing an OS window or a tab with at least this number of kitty windows in it by window manager (e.g. clicking the window close button or pressing the operating system shortcut to close windows) or by the <b>close_tab</b> action. A value of zero disables confirmation. This confirmation also applies to requests to quit the entire application (all OS windows, via the <b>quit</b> action). Negative values are converted to positive ones, however, with <b>shell_integration</b> enabled, using negative values means windows sitting at a shell prompt are not counted, only windows where some command is currently running. You can also have backgrounded jobs prevent closing, by adding <b>count-background</b> to the setting, for example: <b>-1 count-background</b>. Note that if you want confirmation when closing individual windows, you can map the <b>close_window_with_confirmation</b> action.</p> <dl> 
<dt><b>window_drag_tolerance</b></dt> 

</dl>
<pre>window_drag_tolerance 2
</pre>
<p>Control dragging window borders to resize kitty windows. This is the tolerance in pts for the region around window borders where pressing the left mouse button will start the dragging of window borders. Use a large negative value such as -200 to disable dragging of borders. Note that because kitty uses layouts, dragging borders does not actually resize the window itself, but instead, the layout row/column/slot, which can result in multiple windows getting resized.</p> <dl> 
<dt><b>window_title_bar</b></dt> 

</dl>
<pre>window_title_bar top
</pre>
<p>Control the position of the window title bar relative to the window content. Use <b>window_title_bar_min_windows</b> to control when title bars are shown. Use <b>window_title_template</b> to format the displayed window title.</p> <dl> 
<dt><b>window_title_bar_min_windows</b></dt> 

</dl>
<pre>window_title_bar_min_windows 0
</pre>
<p>The minimum number of visible windows in a tab before window title bars are shown. A value of <b>0</b> means never show. <b>1</b> means always show. <b>2</b> or more means show only when at least that many windows are visible. Similar to <b>tab_bar_min_tabs</b> for the tab bar.</p> <dl> 
<dt><b>window_title_template</b></dt> 

</dl>
<pre>window_title_template &quot;{fmt.fg.red}{bell_symbol}{activity_symbol}{fmt.fg.window}{progress_percent}{title}&quot;
</pre>
<p>A template to render the window title bar text. Uses the same template syntax as <b>tab_title_template</b>. Available variables include: <b>{title}</b>, <b>{bell_symbol}</b>, <b>{activity_symbol}</b>, <b>{progress_percent}</b>, <b>{custom}</b>, <b>{fmt}</b>, <b>{is_active}</b>. You can also provide a custom <b>draw_window_title(data)</b> function in <b>window_title_bar.py</b> in the kitty config directory, exposed as <b>{custom}</b>.</p> <dl> 
<dt><b>active_window_title_template</b></dt> 

</dl>
<pre>active_window_title_template none
</pre>
<p>Template to use for the active window title bar. If not set (the value <b>none</b>), the <b>window_title_template</b> is used.</p> <dl> 
<dt><b>window_title_bar_active_foreground</b></dt> 

</dl>
<pre>window_title_bar_active_foreground none
</pre>
<p>Foreground color for the active window title bar. Defaults to the corresponding tab bar color (<b>active_tab_foreground</b>) when set to <b>none</b>.</p> <dl> 
<dt><b>window_title_bar_active_background</b></dt> 

</dl>
<pre>window_title_bar_active_background none
</pre>
<p>Background color for the active window title bar. Defaults to the corresponding tab bar color (<b>active_tab_background</b>) when set to <b>none</b>.</p> <dl> 
<dt><b>window_title_bar_inactive_foreground</b></dt> 

</dl>
<pre>window_title_bar_inactive_foreground none
</pre>
<p>Foreground color for inactive window title bars. Defaults to the corresponding tab bar color (<b>inactive_tab_foreground</b>) when set to <b>none</b>.</p> <dl> 
<dt><b>window_title_bar_inactive_background</b></dt> 

</dl>
<pre>window_title_bar_inactive_background none
</pre>
<p>Background color for inactive window title bars. Defaults to the corresponding tab bar color (<b>inactive_tab_background</b>) when set to <b>none</b>.</p> <dl> 
<dt><b>window_title_bar_align</b></dt> 

</dl>
<pre>window_title_bar_align center
</pre>
<p>Horizontal alignment of the text in window title bars.</p> <h2>Tab bar</h2> <dl> 
<dt><b>tab_bar_edge</b></dt> 

</dl>
<pre>tab_bar_edge bottom
</pre>
<p>The edge to show the tab bar on, <b>top</b>, <b>bottom</b>, <b>left</b> or <b>right</b>.</p> <dl> 
<dt><b>tab_bar_margin_width</b></dt> 

</dl>
<pre>tab_bar_margin_width 0.0
</pre>
<p>The margin perpendicular to the tab bar edge (in pts). For tab bars on the top or bottom this is the margin to the left and right. For tab bars on the left or right this is the margin above and below.</p> <dl> 
<dt><b>tab_bar_margin_height</b></dt> 

</dl>
<pre>tab_bar_margin_height 0.0 0.0
</pre>
<p>The margin along the tab bar edge (in pts). The first number is the margin between the edge of the OS Window and the tab bar. The second number is the margin between the tab bar and the contents of the current tab.</p> <dl> 
<dt><b>tab_bar_style</b></dt> 

</dl>
<pre>tab_bar_style fade
</pre>
<p>The tab bar style, can be one of:</p> <dl> 
<dt><b><b>fade</b></b></dt> 
<dd>Each tab's edges fade into the background color. (See also <b>tab_fade</b>)</dd> 
<dt><b><b>slant</b></b></dt> 
<dd>Tabs look like the tabs in a physical file.</dd> 
<dt><b><b>separator</b></b></dt> 
<dd>Tabs are separated by a configurable separator. (See also <b>tab_separator</b>)</dd> 
<dt><b><b>powerline</b></b></dt> 
<dd>Tabs are shown as a continuous line with &quot;fancy&quot; separators. (See also <b>tab_powerline_style</b>)</dd> 
<dt><b><b>custom</b></b></dt> 
<dd>A user-supplied Python function called draw_tab is loaded from the file <b>tab_bar.py</b> in the kitty config directory. For examples of how to write such a function, see the functions named <b>draw_tab_with_*</b> in kitty's source code: <b>kitty/tab_bar.py</b>. See also this discussion &lt;https://github.com/kovidgoyal/kitty/discussions/4447&gt; for examples from kitty users.</dd> 
<dt><b><b>hidden</b></b></dt> 
<dd>The tab bar is hidden. If you use this, you might want to create a mapping for the <b>select_tab</b> action which presents you with a list of tabs and allows for easy switching to a tab.</dd>
</dl><dl> 
<dt><b>tab_bar_filter</b></dt> 

</dl><p>A search expression. Only tabs that match this expression will be shown in the tab bar. The currently active tab is always shown, regardless of whether it matches or not. When using this option, the tab bar may be displayed with less tabs than specified in <b>tab_bar_min_tabs</b>, as evaluating the filter is expensive and is done only at display time. This is most useful when using sessions. An expression of <b>session:~ or session:^$</b> will show only tabs that belong to the current session or no session. The various tab navigation actions such as <b>goto_tab</b>, <b>next_tab</b>, <b>previous_tab</b>, etc. are automatically restricted to work only on matching tabs.</p> <dl> 
<dt><b>tab_bar_align</b></dt> 

</dl>
<pre>tab_bar_align start
</pre>
<p>The alignment of the tab bar, can be one of: <b>start</b>, <b>center</b>, <b>end</b>, <b>left</b>, <b>right</b>. The values <b>left</b> and <b>right</b> are aliases for <b>start</b> and <b>end</b> respectively.</p> <dl> 
<dt><b>tab_bar_show_new_tab_button</b></dt> 

</dl>
<pre>tab_bar_show_new_tab_button no
</pre>
<p>When set to <b>yes</b>, a <b>+</b> button is always shown at the end of the tab bar as a clickable shortcut to open a new tab. When set to <b>no</b> (the default), the button is hidden at rest but still appears temporarily while a window is being dragged, so it can be used as a drop target to open the window in a new tab.</p> <dl> 
<dt><b>tab_bar_min_tabs</b></dt> 

</dl>
<pre>tab_bar_min_tabs 2
</pre>
<p>The minimum number of tabs that must exist before the tab bar is shown.</p> <dl> 
<dt><b>tab_switch_strategy</b></dt> 

</dl>
<pre>tab_switch_strategy previous
</pre>
<p>The algorithm to use when switching to a tab when the current tab is closed. The default of <b>previous</b> will switch to the last used tab. A value of <b>left</b> will switch to the tab to the left of the closed tab. A value of <b>right</b> will switch to the tab to the right of the closed tab. A value of <b>last</b> will switch to the right-most tab.</p> <dl> 
<dt><b>tab_fade</b></dt> 

</dl>
<pre>tab_fade 0.25 0.5 0.75 1
</pre>
<p>Control how each tab fades into the background when using <b>fade</b> for the <b>tab_bar_style</b>. Each number is an alpha (between zero and one) that controls how much the corresponding cell fades into the background, with zero being no fade and one being full fade. You can change the number of cells used by adding/removing entries to this list.</p> <dl> 
<dt><b>tab_separator</b></dt> 

</dl>
<pre>tab_separator &quot; ┇&quot;
</pre>
<p>The separator between tabs in the tab bar when using <b>separator</b> as the <b>tab_bar_style</b>.</p> <dl> 
<dt><b>tab_powerline_style</b></dt> 

</dl>
<pre>tab_powerline_style angled
</pre>
<p>The powerline separator style between tabs in the tab bar when using <b>powerline</b> as the <b>tab_bar_style</b>, can be one of: <b>angled</b>, <b>slanted</b>, <b>round</b>.</p> <dl> 
<dt><b>tab_activity_symbol</b></dt> 

</dl>
<pre>tab_activity_symbol none
</pre>
<p>Some text or a Unicode symbol to show on the tab if a window in the tab that does not have focus has some activity. If you want to use leading or trailing spaces, surround the text with quotes. See <b>tab_title_template</b> for how this is rendered.</p> <dl> 
<dt><b>tab_title_max_length</b></dt> 

</dl>
<pre>tab_title_max_length 0
</pre>
<p>The maximum number of cells that can be used to render the text in a tab. A value of zero means that no limit is applied. For vertical tab bars, kitty uses a default sidebar width sized for about twenty title cells when this is left unset.</p> <dl> 
<dt><b>tab_title_template</b></dt> 

</dl>
<pre>tab_title_template &quot;{fmt.fg.red}{bell_symbol}{activity_symbol}{secure_input_symbol}{fmt.fg.tab}{tab.last_focused_progress_percent}{title}&quot;
</pre>
<p>A template to render the tab title. The default just renders the title with optional symbols for bell and activity. If you wish to include the tab-index as well, use something like: <b>{index}:{title}</b>. Useful if you have shortcuts mapped for <b>goto_tab N</b>. If you prefer to see the index as a superscript, use <b>{sup.index}</b>. All data available is:</p> <dl> 
<dt><b><b>title</b></b></dt> 
<dd>The current tab title.</dd> 
<dt><b><b>index</b></b></dt> 
<dd>The tab index usable with <b>goto_tab N</b> shortcuts.</dd> 
<dt><b><b>layout_name</b></b></dt> 
<dd>The current layout name.</dd> 
<dt><b><b>session_name</b></b></dt> 
<dd>The name of the kitty session file from which this tab was created, if any.</dd> 
<dt><b><b>active_session_name</b></b></dt> 
<dd>The name of the kitty session file from which the active window in this tab was created, if any.</dd> 
<dt><b><b>num_windows</b></b></dt> 
<dd>The number of windows in the tab.</dd> 
<dt><b><b>num_window_groups</b></b></dt> 
<dd>The number of window groups (a window group is a window and all of its overlay windows) in the tab.</dd> 
<dt><b><b>secure_input_symbol</b></b></dt> 
<dd>A key symbol when secure input is enabled on macOS and the tab is the active tab, empty otherwise.</dd> 
<dt><b><b>tab.active_wd</b></b></dt> 
<dd>The working directory of the currently active window in the tab (expensive, requires syscall). Use <b>tab.active_oldest_wd</b> to get the directory of the oldest foreground process rather than the newest.</dd> 
<dt><b><b>tab.active_exe</b></b></dt> 
<dd>The name of the executable running in the foreground of the currently active window in the tab (expensive, requires syscall). Use <b>tab.active_oldest_exe</b> for the oldest foreground process.</dd> 
<dt><b><b>max_title_length</b></b></dt> 
<dd>The maximum title length available.</dd> 
<dt><b><b>keyboard_mode</b></b></dt> 
<dd>The name of the current keyboard mode or the empty string if no keyboard mode is active.</dd> 
<dt><b><b>tab.last_focused_progress_percent</b></b></dt> 
<dd>If a command running in a window reports the progress for a task, show this progress as a percentage from the most recently focused window in the tab. Empty string if no progress is reported.</dd> 
<dt><b><b>tab.progress_percent</b></b></dt> 
<dd>If a command running in a window reports the progress for a task, show this progress as a percentage from all windows in the tab, averaged. Empty string is no progress is reported.</dd> 
<dt><b><b>tab.children_mem_usage</b></b></dt> 
<dd>The current memory usage of all child process of the tab and their descendants</dd> 
<dt><b><b>custom</b></b></dt> 
<dd>This will call a function named <b>draw_title(data)</b> from the file <b>tab_bar.py</b> placed in the kitty config directory. The function will be passed a dictionary of data, the same data that can be used in this template. It can then perform arbitrarily complex processing and return a string. For example: <b>tab_title_template &quot;{custom}&quot;</b> will use the output of the function as the tab title. Any print statements in the <b>draw_title()</b> will print to the STDOUT of the kitty process, useful for debugging.</dd>
</dl><p>Note that formatting is done by Python's string formatting machinery, so you can use, for instance, <b>{layout_name[:2].upper()}</b> to show only the first two letters of the layout name, upper-cased. If you want to style the text, you can use styling directives, for example: <b>{fmt.fg.red}red{fmt.fg.tab}normal{fmt.bg._00FF00}greenbg{fmt.bg.tab}</b>. Similarly, for bold and italic: <b>{fmt.bold}bold{fmt.nobold}normal{fmt.italic}italic{fmt.noitalic}</b>. The 256 eight terminal colors can be used as <b>fmt.fg.color0</b> through <b>fmt.fg.color255</b>. Note that for backward compatibility, if <b>{bell_symbol}</b> or <b>{activity_symbol}</b> are not present in the template, they are prepended to it.</p> <dl> 
<dt><b>active_tab_title_template</b></dt> 

</dl>
<pre>active_tab_title_template none
</pre>
<p>Template to use for active tabs. If not specified falls back to <b>tab_title_template</b>.</p> <dl> 
<dt><b>active_tab_foreground, active_tab_background, active_tab_font_style, inactive_tab_foreground, inactive_tab_background, inactive_tab_font_style</b></dt> 

</dl>
<pre>active_tab_foreground   #000
active_tab_background   #eee
active_tab_font_style   bold-italic
inactive_tab_foreground #444
inactive_tab_background #999
inactive_tab_font_style normal
</pre>
<p>Tab bar colors and styles.</p> <dl> 
<dt><b>tab_bar_background</b></dt> 

</dl>
<pre>tab_bar_background none
</pre>
<p>Background color for the tab bar. Defaults to using the terminal background color.</p> <dl> 
<dt><b>tab_bar_margin_color</b></dt> 

</dl>
<pre>tab_bar_margin_color none
</pre>
<p>Color for the tab bar margin area. Defaults to using the terminal background color for margins above and below the tab bar. For side margins the default color is chosen to match the background color of the neighboring tab, unless the window is translucent, in which case the default background is used as it looks better.</p> <h2>Color scheme</h2> <dl> 
<dt><b>foreground, background</b></dt> 

</dl>
<pre>foreground #dddddd
background #000000
</pre>
<p>The foreground and background colors.</p> <dl> 
<dt><b>background_opacity</b></dt> 

</dl>
<pre>background_opacity 1.0
</pre>
<p>The opacity of the terminal background color. A number between zero and one, where one is opaque and zero is fully transparent. This will only work if supported by the OS (for instance, when using a compositor under X11). Note that it only sets the background color's opacity in cells that have the same background color as the default terminal background, so that things like the status bar in vim, powerline prompts, etc. still look good. But it means that if you use a color theme with a background color in your editor, it will not be rendered as transparent. Instead you should change the default background color in your kitty config and not use a background color in the editor color scheme. Or use the escape codes to set the terminals default colors in a shell script to launch your editor. See also <b>transparent_background_colors</b>. Be aware that using a value less than 1.0 is a (possibly significant) performance hit. When using a low value for this setting, it is desirable that you set the <b>background</b> color to a color the matches the general color of the desktop background, for best text rendering. Note also, that this setting does not apply to the <b>background_image</b>, if any. The background image can itself have transparency via its alpha channel if desired, and that will be respected.</p>
<p>If you want to dynamically change transparency of windows, set <b>dynamic_background_opacity</b> to <b>yes</b> (this is off by default as it has a performance cost). Changing this option when reloading the config will only work if <b>dynamic_background_opacity</b> was enabled in the original config.</p> <dl> 
<dt><b>background_blur</b></dt> 

</dl>
<pre>background_blur 0
</pre>
<p>Set to a positive value to enable background blur (blurring of the visuals behind a transparent window) on platforms that support it. Only takes effect when <b>background_opacity</b> is less than one. On macOS, this will also control the blur radius (amount of blurring). Setting it to too high a value will cause severe performance issues and/or rendering artifacts. Usually, values up to 64 work well. Note that this might cause performance issues, depending on how the platform implements it, so use with care. Currently supported on macOS and Wayland, when the compositor supports the background blur extension.</p> <dl> 
<dt><b>transparent_background_colors</b></dt> 

</dl><p>A space separated list of upto 7 colors, with opacity. When the background color of a cell matches one of these colors, it is rendered semi-transparent using the specified opacity.</p>
<p>Useful in more complex UIs like editors where you could want more than a single background color to be rendered as transparent, for instance, for a cursor highlight line background or a highlighted block. Terminal applications can set this color using The kitty color control escape code.</p>
<p>The syntax for specifying colors is: <b>color@opacity</b>, where the <b>@opacity</b> part is optional. When unspecified, the value of <b>background_opacity</b> is used. For example:</p> 
<pre>transparent_background_colors red@0.5 #00ff00@0.3
</pre>
<p>Note that you must also set <b>background_opacity</b> to something less than 1 for this setting to work properly.</p> <dl> 
<dt><b>dynamic_background_opacity</b></dt> 

</dl>
<pre>dynamic_background_opacity no
</pre>
<p>Allow changing of the <b>background_opacity</b> dynamically, using either keyboard shortcuts (<b>ctrl+shift+a&gt;m</b> and <b>ctrl+shift+a&gt;l</b>) or the remote control facility. Changing this option by reloading the config is not supported.</p> <dl> 
<dt><b>background_image</b></dt> 

</dl>
<pre>background_image none
</pre>
<p>Glob pattern matching one or more background images. Must be in PNG/JPEG/WEBP/TIFF/GIF/BMP format. The first one is used as the default image. Multiple images are stored in GPU VRAM (on demand) so that transitioning between them is instant. In order to move between images in the list of background images, use the remote control command <b>set-background-image</b>, see <i>kitten set-background-image --help</i> for details. You can map the command to a key like this: <b>map f1 remote_control set-background-image +1</b>. Note that when using Change color themes automatically when the OS switches between light and dark this option is overridden by the color scheme file and must be set inside it to take effect.</p> <dl> 
<dt><b>background_image_layout</b></dt> 

</dl>
<pre>background_image_layout tiled
</pre>
<p>Whether to tile, scale or clamp the background image. The value can be one of <b>tiled</b>, <b>mirror-tiled</b>, <b>scaled</b>, <b>clamped</b>, <b>centered</b> or <b>cscaled</b>. The <b>scaled</b> and <b>cscaled</b> values scale the image to the window size, with <b>cscaled</b> preserving the image aspect ratio. Note that when using Change color themes automatically when the OS switches between light and dark this option is overridden by the color scheme file and must be set inside it to take effect.</p> <dl> 
<dt><b>background_image_linear</b></dt> 

</dl>
<pre>background_image_linear no
</pre>
<p>When background image is scaled, whether linear interpolation should be used. Note that when using Change color themes automatically when the OS switches between light and dark this option is overridden by the color scheme file and must be set inside it to take effect.</p> <dl> 
<dt><b>background_tint</b></dt> 

</dl>
<pre>background_tint 0.0
</pre>
<p>How much to tint the background image by the background color. This option makes it easier to read the text. Tinting is done using the current background color for each window. This option applies only if <b>background_image</b> is set. Note that when using Change color themes automatically when the OS switches between light and dark this option is overridden by the color scheme file and must be set inside it to take effect.</p> <dl> 
<dt><b>background_tint_gaps</b></dt> 

</dl>
<pre>background_tint_gaps 1.0
</pre>
<p>How much to tint the background image at the window gaps by the background color, after applying <b>background_tint</b>. Since this is multiplicative with <b>background_tint</b>, it can be used to lighten the tint over the window gaps for a <i>separated</i> look. Note that when using Change color themes automatically when the OS switches between light and dark this option is overridden by the color scheme file and must be set inside it to take effect.</p> <dl> 
<dt><b>dim_opacity</b></dt> 

</dl>
<pre>dim_opacity 0.4
</pre>
<p>How much to dim text that has the DIM/FAINT attribute set. One means no dimming and zero means fully dimmed (i.e. invisible).</p> <dl> 
<dt><b>selection_foreground, selection_background</b></dt> 

</dl>
<pre>selection_foreground #000000
selection_background #fffacd
</pre>
<p>The foreground and background colors for text selected with the mouse. Setting both of these to <b>none</b> will cause a &quot;reverse video&quot; effect for selections, where the selection will be the cell text color and the text will become the cell background color. Setting only selection_foreground to <b>none</b> will cause the foreground color to be used unchanged. Note that these colors can be overridden by the program running in the terminal.</p> <dl> 
<dt><b>palette_generate</b></dt> 

</dl>
<pre>palette_generate fixed
</pre>
<p>How to fill in any colors that are unset (set to <b>none</b>) in the 256-color palette. By default, for legacy compatibility, these are set to the fixed set of values used by historic terminals.</p>
<p>Instead, you can have kitty generate them based on the first 16 colors &lt;https://gist.github.com/jake-stewart/0a8ea46159a7da2c808e5be2177e1783&gt;.</p>
<p>The value <b>semantic</b> means use an algorithm that gives good readability in light themes but changes the meaning of some colors compared to the fixed color encoding. The value <b>legacy</b> gives worse readability in light themes but less deviation from the fixed color encoding.</p> <h3>The color table</h3>
<p>The 256 terminal colors. There are 8 basic colors, each color has a dull and bright version, for the first 16 colors. You can set the remaining 240 colors as color16 to color255.</p> <dl> 
<dt><b>color0, color8</b></dt> 

</dl>
<pre>color0 #000000
color8 #767676
</pre>
<p>black</p> <dl> 
<dt><b>color1, color9</b></dt> 

</dl>
<pre>color1 #cc0403
color9 #f2201f
</pre>
<p>red</p> <dl> 
<dt><b>color2, color10</b></dt> 

</dl>
<pre>color2  #19cb00
color10 #23fd00
</pre>
<p>green</p> <dl> 
<dt><b>color3, color11</b></dt> 

</dl>
<pre>color3  #cecb00
color11 #fffd00
</pre>
<p>yellow</p> <dl> 
<dt><b>color4, color12</b></dt> 

</dl>
<pre>color4  #0d73cc
color12 #1a8fff
</pre>
<p>blue</p> <dl> 
<dt><b>color5, color13</b></dt> 

</dl>
<pre>color5  #cb1ed1
color13 #fd28ff
</pre>
<p>magenta</p> <dl> 
<dt><b>color6, color14</b></dt> 

</dl>
<pre>color6  #0dcdcd
color14 #14ffff
</pre>
<p>cyan</p> <dl> 
<dt><b>color7, color15</b></dt> 

</dl>
<pre>color7  #dddddd
color15 #ffffff
</pre>
<p>white</p> <dl> 
<dt><b>mark1_foreground</b></dt> 

</dl>
<pre>mark1_foreground black
</pre>
<p>Color for marks of type 1</p> <dl> 
<dt><b>mark1_background</b></dt> 

</dl>
<pre>mark1_background #98d3cb
</pre>
<p>Color for marks of type 1 (light steel blue)</p> <dl> 
<dt><b>mark2_foreground</b></dt> 

</dl>
<pre>mark2_foreground black
</pre>
<p>Color for marks of type 2</p> <dl> 
<dt><b>mark2_background</b></dt> 

</dl>
<pre>mark2_background #f2dcd3
</pre>
<p>Color for marks of type 2 (beige)</p> <dl> 
<dt><b>mark3_foreground</b></dt> 

</dl>
<pre>mark3_foreground black
</pre>
<p>Color for marks of type 3</p> <dl> 
<dt><b>mark3_background</b></dt> 

</dl>
<pre>mark3_background #f274bc
</pre>
<p>Color for marks of type 3 (violet)</p> <h3>Wide gamut color formats</h3>
<p>kitty supports modern wide gamut color formats including OKLCH and CIE LAB for precise color specification. These formats can be used anywhere a color value is accepted (foreground, background, color0-color255, etc.).</p>
<p>For detailed documentation on wide gamut color formats, syntax, and examples, see Wide gamut color formats.</p> <h2>Advanced</h2> <dl> 
<dt><b>shell</b></dt> 

</dl>
<pre>shell .
</pre>
<p>The shell program to execute. The default value of <b>.</b> means to use the value of of the <b>SHELL</b> environment variable or if unset, whatever shell is set as the default shell for the current user. Note that on macOS if you change this, you might need to add <b>--login</b> and <b>--interactive</b> to ensure that the shell starts in interactive mode and reads its startup rc files. Environment variables are expanded in this setting.</p> <dl> 
<dt><b>editor</b></dt> 

</dl>
<pre>editor .
</pre>
<p>The terminal based text editor (such as <b>vim</b> or <b>nano</b>) to use when editing the kitty config file or similar tasks.</p>
<p>The default value of <b>.</b> means to use the environment variables <b>VISUAL</b> and <b>EDITOR</b> in that order. If these variables aren't set, kitty will run your <b>shell</b> (<b>$SHELL -l -i -c env</b>) to see if your shell startup rc files set <b>VISUAL</b> or <b>EDITOR</b>. If that doesn't work, kitty will cycle through various known editors (<b>vim</b>, <b>emacs</b>, etc.) and take the first one that exists on your system.</p> <dl> 
<dt><b>close_on_child_death</b></dt> 

</dl>
<pre>close_on_child_death no
</pre>
<p>Close the window when the child process (usually the shell) exits. With the default value <b>no</b>, the terminal will remain open when the child exits as long as there are still other processes outputting to the terminal (for example disowned or backgrounded processes). When enabled with <b>yes</b>, the window will close as soon as the child process exits. Note that setting it to <b>yes</b> means that any background processes still using the terminal can fail silently because their stdout/stderr/stdin no longer work.</p> <dl> 
<dt><b>remote_control_password</b></dt> 

</dl><p>Allow other programs to control kitty using passwords. This option can be specified multiple times to add multiple passwords. If no passwords are present kitty will ask the user for permission if a program tries to use remote control with a password. A password can also <i>optionally</i> be associated with a set of allowed remote control actions. For example:</p> 
<pre>remote_control_password &quot;my passphrase&quot; get-colors set-colors focus-window focus-tab
</pre>
<p>Only the specified actions will be allowed when using this password. Glob patterns can be used too, for example:</p> 
<pre>remote_control_password &quot;my passphrase&quot; set-tab-* resize-*
</pre>
<p>To get a list of available actions, run:</p> 
<pre>kitten @ --help
</pre>
<p>A set of actions to be allowed when no password is sent can be specified by using an empty password. For example:</p> 
<pre>remote_control_password &quot;&quot; *-colors
</pre>
<p>Finally, the path to a python module can be specified that provides a function <b>is_cmd_allowed</b> that is used to check every remote control command. For example:</p> 
<pre>remote_control_password &quot;my passphrase&quot; my_rc_command_checker.py
</pre>
<p>Relative paths are resolved from the kitty configuration directory. See Customizing authorization with your own program for details.</p> <dl> 
<dt><b>allow_remote_control</b></dt> 

</dl>
<pre>allow_remote_control no
</pre>
<p>Allow other programs to control kitty. If you turn this on, other programs can control all aspects of kitty, including sending text to kitty windows, opening new windows, closing windows, reading the content of windows, etc. Note that this even works over SSH connections. The default setting of <b>no</b> prevents any form of remote control. The meaning of the various values are:</p> <dl> 
<dt><b><b>password</b></b></dt> 
<dd>Remote control requests received over both the TTY device and the socket are confirmed based on passwords, see <b>remote_control_password</b>.</dd> 
<dt><b><b>socket-only</b></b></dt> 
<dd>Remote control requests received over a socket are accepted unconditionally. Requests received over the TTY are denied. See <b>listen_on</b>.</dd> 
<dt><b><b>socket</b></b></dt> 
<dd>Remote control requests received over a socket are accepted unconditionally. Requests received over the TTY are confirmed based on password.</dd> 
<dt><b><b>no</b></b></dt> 
<dd>Remote control is completely disabled.</dd> 
<dt><b><b>yes</b></b></dt> 
<dd>Remote control requests are always accepted.</dd>
</dl><dl> 
<dt><b>listen_on</b></dt> 

</dl>
<pre>listen_on none
</pre>
<p>Listen to the specified socket for remote control connections. Note that this will apply to all kitty instances. It can be overridden by the <b>kitty</b> <b>--listen-on</b> command line option. For UNIX sockets, such as <b>unix:${TEMP}/mykitty</b> or <b>unix:@mykitty</b> (on Linux). Environment variables are expanded and relative paths are resolved with respect to the temporary directory. If <b>{kitty_pid}</b> is present, then it is replaced by the PID of the kitty process, otherwise the PID of the kitty process is appended to the value, with a hyphen. For TCP sockets such as <b>tcp:localhost:0</b> a random port is always used even if a non-zero port number is specified. See the help for <b>kitty --listen-on</b> for more details. Note that this will be ignored unless <b>allow_remote_control</b> is set to either: <b>yes</b>, <b>socket</b> or <b>socket-only</b>. Changing this option by reloading the config is not supported.</p> <dl> 
<dt><b>env</b></dt> 

</dl><p>Specify the environment variables to be set in all child processes. Using the name with an equal sign (e.g. <b>env VAR=</b>) will set it to the empty string. Specifying only the name (e.g. <b>env VAR</b>) will remove the variable from the child process' environment. Note that environment variables are expanded recursively, for example:</p> 
<pre>env VAR1=a
env VAR2=${HOME}/${VAR1}/b
</pre>
<p>The value of <b>VAR2</b> will be <b>&lt;path to home directory&gt;/a/b</b>.</p>
<p>Use the special value <b>read_from_shell</b> to have kitty read the specified variables from your <b>login shell</b> configuration. Useful if your shell startup files setup a bunch of environment variables that you want available to kitty and in kitty session files. Each variable name is treated as a glob pattern to match. For example: <b>env read_from_shell=PATH LANG LC_* XDG_* EDITOR VISUAL</b>. Note that these variables are only read after the configuration is fully processed, thus they are not available for recursive expansion and they will override any variables set by other <b>env</b> directives.</p> <dl> 
<dt><b>filter_notification</b></dt> 

</dl><p>Specify rules to filter out notifications sent by applications running in kitty. Can be specified multiple times to create multiple filter rules. A rule specification is of the form <b>field:regexp</b>. A filter rule can match on any of the fields: <b>title</b>, <b>body</b>, <b>app</b>, <b>type</b>. The special value of <b>all</b> filters out all notifications. Rules can be combined using Boolean operators. Some examples:</p> 
<pre>filter_notification title:hello or body:&quot;abc.*def&quot;
# filter out notification from vim except for ones about updates, (?i)
# makes matching case insensitive.
filter_notification app:&quot;[ng]?vim&quot; and not body:&quot;(?i)update&quot;
# filter out all notifications
filter_notification all
</pre>
<p>The field <b>app</b> is the name of the application sending the notification and <b>type</b> is the type of the notification. Not all applications will send these fields, so you can also match on the title and body of the notification text. More sophisticated programmatic filtering and custom actions on notifications can be done by creating a notifications.py file in the kitty config directory (<b>~/.config/kitty</b>). An annotated sample is available &lt;https://github.com/kovidgoyal/kitty/blob/master/docs/notifications.py&gt;.</p> <dl> 
<dt><b>watcher</b></dt> 

</dl><p>Path to python file which will be loaded for Watching launched windows. Can be specified more than once to load multiple watchers. The watchers will be added to every kitty window. Relative paths are resolved relative to the kitty config directory. Note that reloading the config will only affect windows created after the reload.</p> <dl> 
<dt><b>exe_search_path</b></dt> 

</dl><p>Control where kitty finds the programs to run. The default search order is: First search the system wide <b>PATH</b>, then <b>~/.local/bin</b> and <b>~/bin</b>. If still not found, the <b>PATH</b> defined in the login shell after sourcing all its startup files is tried. Finally, if present, the <b>PATH</b> specified by the <b>env</b> option is tried.</p>
<p>This option allows you to prepend, append, or remove paths from this search order. It can be specified multiple times for multiple paths. A simple path will be prepended to the search order. A path that starts with the <b>+</b> sign will be append to the search order, after <b>~/bin</b> above. A path that starts with the <b>-</b> sign will be removed from the entire search order. For example:</p> 
<pre>exe_search_path /some/prepended/path
exe_search_path +/some/appended/path
exe_search_path -/some/excluded/path
</pre>
<dl> 
<dt><b>update_check_interval</b></dt> 

</dl>
<pre>update_check_interval 24
</pre>
<p>The interval to periodically check if an update to kitty is available (in hours). If an update is found, a system notification is displayed informing you of the available update. The default is to check every 24 hours, set to zero to disable. Update checking is only done by the official binary builds. Distro packages or source builds do not do update checking. Changing this option by reloading the config is not supported.</p> <dl> 
<dt><b>auto_reload_config</b></dt> 

</dl>
<pre>auto_reload_config 0.1
</pre>
<p>Automatically reload configuration files when they are changed. The setting is the number of seconds to wait before reloading the config files. This allows multiple changes to be debounced. Use a negative value to disable automatic reload. You can manually reload with <b>ctrl+shift+f5</b>. Note that automatic reload works only if the <b>kitty.conf</b> already exists when kitty is started. Changes to this setting by reloading configuration are ignored.</p> <dl> 
<dt><b>startup_session</b></dt> 

</dl>
<pre>startup_session none
</pre>
<p>Path to a session file to use for all kitty instances. Can be overridden by using the <b>kitty --session</b> <b>=none</b> command line option for individual instances. See Sessions in the kitty documentation for details. Note that relative paths are interpreted with respect to the kitty config directory. Environment variables in the path are expanded. Changing this option by reloading the config is not supported. Note that if kitty is invoked with command line arguments specifying a command to run, this option is ignored.</p> <dl> 
<dt><b>clipboard_control</b></dt> 

</dl>
<pre>clipboard_control write-clipboard write-primary read-clipboard-ask read-primary-ask
</pre>
<p>Allow programs running in kitty to read and write from the clipboard. You can control exactly which actions are allowed. The possible actions are: <b>write-clipboard</b>, <b>read-clipboard</b>, <b>write-primary</b>, <b>read-primary</b>, <b>read-clipboard-ask</b>, <b>read-primary-ask</b>. The default is to allow writing to the clipboard and primary selection and to ask for permission when a program tries to read from the clipboard. Note that disabling the read confirmation is a security risk as it means that any program, even the ones running on a remote server via SSH can read your clipboard. See also <b>clipboard_max_size</b>.</p> <dl> 
<dt><b>clipboard_max_size</b></dt> 

</dl>
<pre>clipboard_max_size 512
</pre>
<p>The maximum size (in MB) of data from programs running in kitty that will be stored for writing to the system clipboard. A value of zero means no size limit is applied. See also <b>clipboard_control</b>.</p> <dl> 
<dt><b>file_transfer_confirmation_bypass</b></dt> 

</dl><p>The password that can be supplied to the file transfer kitten to skip the transfer confirmation prompt. This should only be used when initiating transfers from trusted computers, over trusted networks or encrypted transports, as it allows any programs running on the remote machine to read/write to the local filesystem, without permission.</p> <dl> 
<dt><b>allow_hyperlinks</b></dt> 

</dl>
<pre>allow_hyperlinks yes
</pre>
<p>Process hyperlink escape sequences (OSC 8). If disabled OSC 8 escape sequences are ignored. Otherwise they become clickable links, that you can click with the mouse or by using the hints kitten. The special value of <b>ask</b> means that kitty will ask before opening the link when clicked.</p> <dl> 
<dt><b>shell_integration</b></dt> 

</dl>
<pre>shell_integration enabled
</pre>
<p>Enable shell integration on supported shells. This enables features such as jumping to previous prompts, browsing the output of the previous command in a pager, etc. on supported shells. Set to <b>disabled</b> to turn off shell integration, completely. It is also possible to disable individual features, set to a space separated list of these values: <b>no-rc</b>, <b>no-cursor</b>, <b>no-title</b>, <b>no-cwd</b>, <b>no-prompt-mark</b>, <b>no-complete</b>, <b>no-sudo</b>. See Shell integration for details.</p> <dl> 
<dt><b>allow_cloning</b></dt> 

</dl>
<pre>allow_cloning ask
</pre>
<p>Control whether programs running in the terminal can request new windows to be created. The canonical example is clone-in-kitty. By default, kitty will ask for permission for each clone request. Allowing cloning unconditionally gives programs running in the terminal (including over SSH) permission to execute arbitrary code, as the user who is running the terminal, on the computer that the terminal is running on.</p> <dl> 
<dt><b>clone_source_strategies</b></dt> 

</dl>
<pre>clone_source_strategies venv,conda,env_var,path
</pre>
<p>Control what shell code is sourced when running <b>clone-in-kitty</b> in the newly cloned window. The supported strategies are:</p> <dl> 
<dt><b><b>venv</b></b></dt> 
<dd>Source the file <b>$VIRTUAL_ENV/bin/activate</b>. This is used by the Python stdlib venv module and allows cloning venvs automatically.</dd> 
<dt><b><b>conda</b></b></dt> 
<dd>Run <b>conda activate $CONDA_DEFAULT_ENV</b>. This supports the virtual environments created by <b>conda</b>.</dd> 
<dt><b><b>env_var</b></b></dt> 
<dd>Execute the contents of the environment variable <b>KITTY_CLONE_SOURCE_CODE</b> with <b>eval</b>.</dd> 
<dt><b><b>path</b></b></dt> 
<dd>Source the file pointed to by the environment variable <b>KITTY_CLONE_SOURCE_PATH</b>.</dd>
</dl><p>This option must be a comma separated list of the above values. Only the first valid match, in the order specified, is sourced.</p> <dl> 
<dt><b>notify_on_cmd_finish</b></dt> 

</dl>
<pre>notify_on_cmd_finish never
</pre>
<p>Show a desktop notification when a long-running command finishes (needs <b>shell_integration</b>). The possible values are:</p> <dl> 
<dt><b><b>never</b></b></dt> 
<dd>Never send a notification.</dd> 
<dt><b><b>unfocused</b></b></dt> 
<dd>Only send a notification when the window does not have keyboard focus.</dd> 
<dt><b><b>invisible</b></b></dt> 
<dd>Only send a notification when the window both is unfocused and not visible to the user, for example, because it is in an inactive tab or its OS window is not currently visible (on platforms that support OS window visibility querying this considers an OS Window visible iff it is active).</dd> 
<dt><b><b>always</b></b></dt> 
<dd>Always send a notification, regardless of window state.</dd>
</dl><p>There are two optional arguments:</p>
<p>First, the minimum duration for what is considered a long running command. The default is 5 seconds. Specify a second argument to set the duration. For example: <b>invisible 15</b>. Do not set the value too small, otherwise a command that launches a new OS Window and exits will spam a notification.</p>
<p>Second, the action to perform. The default is <b>notify</b>. The possible values are:</p> <dl> 
<dt><b><b>notify</b></b></dt> 
<dd>Send a desktop notification. The subsequent arguments are optional and specify when the notification is automatically cleared. The set of possible events when the notification is cleared are: <b>focus</b> and <b>next</b>. <b>focus</b> means that when the notification policy is <b>unfocused</b> or <b>invisible</b> the notification is automatically cleared when the window regains focus. The value of <b>next</b> means that the previous notification is cleared when the next notification is shown. The default when no arguments are specified is: <b>focus next</b>.</dd> 
<dt><b><b>bell</b></b></dt> 
<dd>Ring the terminal bell.</dd> 
<dt><b><b>notify-bell</b></b></dt> 
<dd>Send a desktop notification and ring the terminal bell. The arguments are the same as for <i>notify</i>.</dd> 
<dt><b><b>command</b></b></dt> 
<dd>Run a custom command. All subsequent arguments are the cmdline to run.</dd>
</dl><p>Some more examples:</p> 
<pre># Send a notification when a command takes more than 5 seconds in an unfocused window
notify_on_cmd_finish unfocused
# Send a notification when a command takes more than 10 seconds in a invisible window
notify_on_cmd_finish invisible 10.0
# Ring a bell when a command takes more than 10 seconds in a invisible window
notify_on_cmd_finish invisible 10.0 bell
# Run 'notify-send' when a command takes more than 10 seconds in a invisible window
# Here %c is replaced by the current command line and %s by the job exit code
notify_on_cmd_finish invisible 10.0 command notify-send &quot;job finished with status: %s&quot; %c
# Do not clear previous notification when next command finishes or window regains focus
notify_on_cmd_finish invisible 5.0 notify
</pre>
<dl> 
<dt><b>term</b></dt> 

</dl>
<pre>term xterm-kitty
</pre>
<p>The value of the <b>TERM</b> environment variable to set. Changing this can break many terminal programs, only change it if you know what you are doing, not because you read some advice on &quot;Stack Overflow&quot; to change it. The <b>TERM</b> variable is used by various programs to get information about the capabilities and behavior of the terminal. If you change it, depending on what programs you run, and how different the terminal you are changing it to is, various things from key-presses, to colors, to various advanced features may not work. Changing this option by reloading the config will only affect newly created windows.</p> <dl> 
<dt><b>terminfo_type</b></dt> 

</dl>
<pre>terminfo_type path
</pre>
<p>The value of the <b>TERMINFO</b> environment variable to set. This variable is used by programs running in the terminal to search for terminfo databases. The default value of <b>path</b> causes kitty to set it to a filesystem location containing the kitty terminfo database. A value of <b>direct</b> means put the entire database into the env var directly. This can be useful when connecting to containers, for example. But, note that not all software supports this. A value of <b>none</b> means do not touch the variable.</p> <dl> 
<dt><b>forward_stdio</b></dt> 

</dl>
<pre>forward_stdio no
</pre>
<p>Forward STDOUT and STDERR of the kitty process to child processes. This is useful for debugging as it allows child processes to print to kitty's STDOUT directly. For example, <b>echo hello world &gt;&amp;$KITTY_STDIO_FORWARDED</b> in a shell will print to the parent kitty's STDOUT. Sets the <b>KITTY_STDIO_FORWARDED=fdnum</b> environment variable so child processes know about the forwarding. Note that on macOS this prevents the shell from being run via the login utility so getlogin() will not work in programs run in this session.</p> <dl> 
<dt><b>menu_map</b></dt> 

</dl><p>Specify entries for various menus in kitty. Currently only the global menubar on macOS is supported. For example:</p> 
<pre>menu_map global &quot;Actions::Launch something special&quot; launch --hold --type=os-window sh -c &quot;echo hello world&quot;
</pre>
<p>This will create a menu entry named &quot;Launch something special&quot; in an &quot;Actions&quot; menu in the macOS global menubar. Sub-menus can be created by adding more levels separated by the <b>::</b> characters.</p> <h2>Os specific tweaks</h2> <dl> 
<dt><b>wayland_titlebar_color</b></dt> 

</dl>
<pre>wayland_titlebar_color system
</pre>
<p>The color of the kitty window's titlebar on Wayland systems with client side window decorations such as GNOME. A value of <b>system</b> means to use the default system colors, a value of <b>background</b> means to use the background color of the currently active kitty window and finally you can use an arbitrary color, such as <b>#12af59</b> or <b>red</b>.</p> <dl> 
<dt><b>macos_titlebar_color</b></dt> 

</dl>
<pre>macos_titlebar_color system
</pre>
<p>The color of the kitty window's titlebar on macOS. A value of <b>system</b> means to use the default system color, <b>light</b> or <b>dark</b> can also be used to set it explicitly. A value of <b>background</b> means to use the background color of the currently active window and finally you can use an arbitrary color, such as <b>#12af59</b> or <b>red</b>.</p>
<p>Note that when using Change color themes automatically when the OS switches between light and dark this option is overridden by the color scheme file and must be set inside it to take effect.</p> <dl> 
<dt><b>macos_option_as_alt</b></dt> 

</dl>
<pre>macos_option_as_alt no
</pre>
<p>Use the <b>Option</b> key as an <b>Alt</b> key on macOS. With this set to <b>no</b>, kitty will use the macOS native <b>Option</b>+<b>Key</b> to enter Unicode character behavior. This will break any <b>Alt</b>+<b>Key</b> keyboard shortcuts in your terminal programs, but you can use the macOS Unicode input technique. You can use the values: <b>left</b>, <b>right</b> or <b>both</b> to use only the left, right or both <b>Option</b> keys as <b>Alt</b>, instead. Note that kitty itself always treats <b>Option</b> the same as <b>Alt</b>. This means you cannot use this option to configure different kitty shortcuts for <b>Option</b>+<b>Key</b> vs. <b>Alt</b>+<b>Key</b>. Also, any kitty shortcuts using <b>Option/Alt</b>+<b>Key</b> will take priority, so that any such key presses will not be passed to terminal programs running inside kitty. Changing this option by reloading the config is not supported.</p> <dl> 
<dt><b>macos_hide_from_tasks</b></dt> 

</dl>
<pre>macos_hide_from_tasks no
</pre>
<p>Hide the kitty window from running tasks on macOS (<b>⌘</b>+<b>Tab</b> and the Dock). Changing this option by reloading the config is not supported.</p> <dl> 
<dt><b>macos_quit_when_last_window_closed</b></dt> 

</dl>
<pre>macos_quit_when_last_window_closed no
</pre>
<p>Have kitty quit when all the top-level windows are closed on macOS. By default, kitty will stay running, even with no open windows, as is the expected behavior on macOS.</p> <dl> 
<dt><b>macos_window_resizable</b></dt> 

</dl>
<pre>macos_window_resizable yes
</pre>
<p>Disable this if you want kitty top-level OS windows to not be resizable on macOS.</p> <dl> 
<dt><b>macos_thicken_font</b></dt> 

</dl>
<pre>macos_thicken_font 0
</pre>
<p>Draw an extra border around the font with the given width, to increase legibility at small font sizes on macOS. For example, a value of <b>0.75</b> will result in rendering that looks similar to sub-pixel antialiasing at common font sizes. Note that in modern kitty, this option is obsolete (although still supported). Consider using <b>text_composition_strategy</b> instead.</p> <dl> 
<dt><b>macos_traditional_fullscreen</b></dt> 

</dl>
<pre>macos_traditional_fullscreen no
</pre>
<p>Use the macOS traditional full-screen transition, that is faster, but less pretty.</p> <dl> 
<dt><b>macos_fullscreen_ignore_safe_area_insets</b></dt> 

</dl>
<pre>macos_fullscreen_ignore_safe_area_insets no
</pre>
<p>When using <b>macos_traditional_fullscreen</b>, ignore the safe area insets on displays such as MacBook screens with a notch. This allows kitty to use the full display frame instead of leaving space for the notch area.</p> <dl> 
<dt><b>macos_use_physical_screen_frame</b></dt> 

</dl>
<pre>macos_use_physical_screen_frame no
</pre>
<p>Use the physical screen frame instead of the visible frame when placing macOS desktop panels such as those created by <b>kitty +kitten panel</b>. This allows panels to draw in areas normally reserved for the native menu bar or Dock. See also <b>macos_ns_window_layer</b>.</p> <dl> 
<dt><b>macos_ns_window_layer</b></dt> 

</dl>
<pre>macos_ns_window_layer unset
</pre>
<p>Set the macOS NSWindow level for newly created panel OS windows such as with the panel kitten. The default value <b>unset</b> leaves normal level handling unchanged. Values can be integer window levels, AppKit/CoreGraphics window-level constant names, or simple arithmetic expressions combining them with integers. For example: <b>NSFloatingWindowLevel</b>, <b>kCGBackstopMenuLevel</b>, <b>NSPopUpMenuWindowLevel - 1</b>. See also :macos_use_physical_screen_frame`.</p> <dl> 
<dt><b>macos_show_window_title_in</b></dt> 

</dl>
<pre>macos_show_window_title_in all
</pre>
<p>Control where the window title is displayed on macOS. A value of <b>window</b> will show the title of the currently active window at the top of the macOS window. A value of <b>menubar</b> will show the title of the currently active window in the macOS global menu bar, making use of otherwise wasted space. A value of <b>all</b> will show the title in both places, and <b>none</b> hides the title. See <b>macos_menubar_title_max_length</b> for how to control the length of the title in the menu bar.</p> <dl> 
<dt><b>macos_menubar_title_max_length</b></dt> 

</dl>
<pre>macos_menubar_title_max_length 0
</pre>
<p>The maximum number of characters from the window title to show in the macOS global menu bar. Values less than one means that there is no maximum limit.</p> <dl> 
<dt><b>macos_custom_beam_cursor</b></dt> 

</dl>
<pre>macos_custom_beam_cursor no
</pre>
<p>Use a custom mouse cursor for macOS that is easier to see on both light and dark backgrounds. Nowadays, the default macOS cursor already comes with a white border. WARNING: this might make your mouse cursor invisible on dual GPU machines. Changing this option by reloading the config is not supported.</p> <dl> 
<dt><b>macos_colorspace</b></dt> 

</dl>
<pre>macos_colorspace srgb
</pre>
<p>The colorspace in which to interpret terminal colors. The default of <b>srgb</b> will cause colors to match those seen in web browsers. The value of <b>default</b> will use whatever the native colorspace of the display is. The value of <b>displayp3</b> will use Apple's special snowflake display P3 color space, which will result in over saturated (brighter) colors with some color shift. Reloading configuration will change this value only for newly created OS windows.</p> <dl> 
<dt><b>linux_display_server</b></dt> 

</dl>
<pre>linux_display_server auto
</pre>
<p>Choose between Wayland and X11 backends. By default, an appropriate backend based on the system state is chosen automatically. Set it to <b>x11</b> or <b>wayland</b> to force the choice. Changing this option by reloading the config is not supported.</p> <dl> 
<dt><b>wayland_enable_ime</b></dt> 

</dl>
<pre>wayland_enable_ime yes
</pre>
<p>Enable Input Method Extension on Wayland. This is typically used for inputting text in East Asian languages. However, its implementation in Wayland is often buggy and introduces latency into the input loop, so disable this if you know you dont need it. Changing this option by reloading the config is not supported, it will not have any effect.</p> <h2>Keyboard shortcuts</h2>
<p>Keys are identified simply by their lowercase Unicode characters. For example: <b>a</b> for the <b>A</b> key, <b>[</b> for the left square bracket key, etc. For functional keys, such as <b>Enter</b> or <b>Escape</b>, the names are present at Functional key definitions. For modifier keys, the names are <b>ctrl</b> (<b>control</b>, <b>⌃</b>), <b>shift</b> (<b>⇧</b>), <b>alt</b> (<b>opt</b>, <b>option</b>, <b>⌥</b>), <b>super</b> (<b>cmd</b>, <b>command</b>, <b>⌘</b>).</p>
<p>Simple shortcut mapping is done with the <b>map</b> directive. For full details on advanced mapping including modal and per application maps, see Making your keyboard dance. Some quick examples to illustrate common tasks:</p> 
<pre># unmap a keyboard shortcut, passing it to the program running in kitty
map kitty_mod+space
# completely ignore a keyboard event
map ctrl+alt+f1 discard_event
# combine multiple actions
map kitty_mod+e combine : new_window : next_layout
# multi-key shortcuts
map ctrl+x&gt;ctrl+y&gt;z action
</pre>
<p>For non-Latin keyboard layouts (Russian, Arabic, etc.), the <b>--allow-fallback</b> option controls physical key fallback. Values: <b>shifted</b> (default — shifted key fallback), <b>ascii</b> (alternate key / physical position fallback, only for non-ASCII keys), <b>none</b> (disable all fallback), or a comma-separated combination. All default shortcuts use <b>--allow-fallback=shifted,ascii</b>:</p> 
<pre>map --allow-fallback=shifted,ascii kitty_mod+c copy_to_clipboard
</pre>
<p>You can browse and trigger these actions by pressing <b>ctrl+shift+f3</b> to run the command palette. The full list of actions that can be mapped to key presses is available here.</p> <dl> 
<dt><b>kitty_mod</b></dt> 

</dl>
<pre>kitty_mod ctrl+shift
</pre>
<p>Special modifier key alias for default shortcuts. You can change the value of this option to alter all default shortcuts that use <b>kitty_mod</b>.</p> <dl> 
<dt><b>clear_all_shortcuts</b></dt> 

</dl>
<pre>clear_all_shortcuts no
</pre>
<p>Remove all shortcut definitions up to this point. Useful, for instance, to remove the default shortcuts.</p> <dl> 
<dt><b>map_timeout</b></dt> 

</dl>
<pre>map_timeout 0.0
</pre>
<p>The default timeout (in seconds) for multi-key mappings and modal keyboard modes. If you press the first key(s) of a multi-key mapping and don't press the next key within this timeout, the mapping is cancelled and the mode is exited. A value of zero disables the timeout. This can be overridden for specific modes using the <b>--timeout</b> option when creating a keyboard mode with <b>--new-mode</b>. For example:</p> 
<pre># 2 second timeout for all mappings
map_timeout 2.0
# This mode will have a 5 second timeout (overrides the global 2 second timeout)
map --new-mode resize --timeout 5.0 kitty_mod+r
</pre>
<dl> 
<dt><b>action_alias</b></dt> 

</dl><p>Has no default values. Example values are shown below:</p> 
<pre>action_alias launch_tab launch --type=tab --cwd=current
</pre>
<p>Define action aliases to avoid repeating the same options in multiple mappings. Aliases can be defined for any action and will be expanded recursively. For example, the above alias allows you to create mappings to launch a new tab in the current working directory without duplication:</p> 
<pre>map f1 launch_tab vim
map f2 launch_tab emacs
</pre>
<p>Similarly, to alias kitten invocation:</p> 
<pre>action_alias hints kitten hints --hints-offset=0
</pre>
<dl> 
<dt><b>kitten_alias</b></dt> 

</dl><p>Has no default values. Example values are shown below:</p> 
<pre>kitten_alias hints hints --hints-offset=0
</pre>
<p>Like <b>action_alias</b> above, but specifically for kittens. Generally, prefer to use <b>action_alias</b>. This option is a legacy version, present for backwards compatibility. It causes all invocations of the aliased kitten to be substituted. So the example above will cause all invocations of the hints kitten to have the <b>--hints-offset=0</b> option applied.</p> <h3>Clipboard</h3> <dl> 
<dt><b>Copy to clipboard</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+c copy_to_clipboard
</pre>
<p>There is also a <b>copy_or_interrupt</b> action that can be optionally mapped to <b>Ctrl</b>+<b>C</b>. It will copy only if there is a selection and send an interrupt otherwise. Similarly, <b>copy_and_clear_or_interrupt</b> will copy and clear the selection or send an interrupt if there is no selection. The <b>copy_or_noop</b> action will copy if there is a selection and pass the key through to the application running in the terminal if there is no selection.</p> <dl> 
<dt><b>Copy to clipboard or pass through</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii cmd+c copy_or_noop 🍎
</pre>
<dl> 
<dt><b>Paste from clipboard</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+v paste_from_clipboard
map --allow-fallback=shifted,ascii cmd+v paste_from_clipboard 🍎
</pre>
<dl> 
<dt><b>Paste from selection</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+s paste_from_selection
map shift+insert paste_from_selection
</pre>
<dl> 
<dt><b>Pass selection to program</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+o pass_selection_to_program
</pre>
<p>You can also pass the contents of the current selection to any program with <b>pass_selection_to_program</b>. By default, the system's open program is used, but you can specify your own, the selection will be passed as a command line argument to the program. For example:</p> 
<pre>map kitty_mod+o pass_selection_to_program firefox
</pre>
<p>You can pass the current selection to a terminal program running in a new kitty window, by using the <b>@selection</b> placeholder:</p> 
<pre>map kitty_mod+y new_window less @selection
</pre>
<h3>Scrolling</h3> <dl> 
<dt><b>Scroll line up</b></dt> 

</dl>
<pre>map ctrl+shift+up scroll_line_up smooth
map --allow-fallback=shifted,ascii ctrl+shift+k scroll_line_up smooth
map opt+cmd+page_up scroll_line_up smooth 🍎
map cmd+up scroll_line_up smooth 🍎
</pre>
<dl> 
<dt><b>Scroll line down</b></dt> 

</dl>
<pre>map ctrl+shift+down scroll_line_down smooth
map --allow-fallback=shifted,ascii ctrl+shift+j scroll_line_down smooth
map opt+cmd+page_down scroll_line_down smooth 🍎
map cmd+down scroll_line_down smooth 🍎
</pre>
<dl> 
<dt><b>Scroll page up</b></dt> 

</dl>
<pre>map ctrl+shift+page_up scroll_page_up
map cmd+page_up scroll_page_up 🍎
</pre>
<dl> 
<dt><b>Scroll page down</b></dt> 

</dl>
<pre>map ctrl+shift+page_down scroll_page_down
map cmd+page_down scroll_page_down 🍎
</pre>
<dl> 
<dt><b>Scroll to top</b></dt> 

</dl>
<pre>map ctrl+shift+home scroll_home
map cmd+home scroll_home 🍎
</pre>
<dl> 
<dt><b>Scroll to bottom</b></dt> 

</dl>
<pre>map ctrl+shift+end scroll_end
map cmd+end scroll_end 🍎
</pre>
<dl> 
<dt><b>Scroll to previous shell prompt</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+z scroll_to_prompt -1
</pre>
<p>Use a parameter of <b>0</b> for <b>scroll_to_prompt</b> to scroll to the last jumped to or the last clicked position. Requires shell integration to work.</p> <dl> 
<dt><b>Scroll to next shell prompt</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+x scroll_to_prompt 1
</pre>
<dl> 
<dt><b>Browse scrollback buffer in pager</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+h show_scrollback
</pre>
<p>You can pipe the contents of the current screen and history buffer as <b>STDIN</b> to an arbitrary program using <b>launch --stdin-source</b>. For example, the following opens the scrollback buffer in less in an overlay window:</p> 
<pre>map f1 launch --stdin-source=@screen_scrollback --stdin-add-formatting --type=overlay less +G -R
</pre>
<p>For more details on piping screen and buffer contents to external programs, see The launch command.</p> <dl> 
<dt><b>Browse output of the last shell command in pager</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+g show_last_command_output
</pre>
<p>You can also define additional shortcuts to get the command output. For example, to get the first command output on screen:</p> 
<pre>map f1 show_first_command_output_on_screen
</pre>
<p>To get the command output that was last accessed by a keyboard action or mouse action:</p> 
<pre>map f1 show_last_visited_command_output
</pre>
<p>You can pipe the output of the last command run in the shell using the <b>launch</b> action. For example, the following opens the output in less in an overlay window:</p> 
<pre>map f1 launch --stdin-source=@last_cmd_output --stdin-add-formatting --type=overlay less +G -R
</pre>
<p>To get the output of the first command on the screen, use <b>@first_cmd_output_on_screen</b>. To get the output of the last jumped to command, use <b>@last_visited_cmd_output</b>.</p>
<p>Requires shell integration to work.</p> <dl> 
<dt><b>Search the scrollback within a pager</b></dt> 

</dl>
<pre>map ctrl+shift+/ search_scrollback
map --allow-fallback=shifted,ascii cmd+f search_scrollback 🍎
</pre>
<p>Search for currently selected text in the scrollback using the configured <b>scrollback_pager</b>. Assumes that pressing the <b>/</b> key triggers search mode in the pager. If you want to create a manual mapping with a special pager for this, you can use something like:</p> <p>map f1 combine : launch &lt;--stdin-source=@screen_scrollback&gt; --stdin-add-formatting --type=overlay mypager : send_key /</p><p>For more sophisticated control, such as using the current selection, use <b>remote_control_script</b>.</p> <h3>Window management</h3> <dl> 
<dt><b>New window</b></dt> 

</dl>
<pre>map ctrl+shift+enter new_window
map cmd+enter new_window 🍎
</pre>
<p>You can open a new kitty window running an arbitrary program, for example:</p> 
<pre>map kitty_mod+y launch mutt
</pre>
<p>You can open a new window with the current working directory set to the working directory of the current window using:</p> 
<pre>map ctrl+alt+enter launch --cwd=current
</pre>
<p>You can open a new window that is allowed to control kitty via the kitty remote control facility with <b>launch --allow-remote-control</b>. Any programs running in that window will be allowed to control kitty. For example:</p> 
<pre>map ctrl+enter launch --allow-remote-control some_program
</pre>
<p>You can open a new window next to the currently active window or as the first window, with:</p> 
<pre>map ctrl+n launch --location=neighbor
map ctrl+f launch --location=first
</pre>
<p>For more details, see The launch command.</p> <dl> 
<dt><b>New OS window</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+n new_os_window
map --allow-fallback=shifted,ascii cmd+n new_os_window 🍎
</pre>
<p>Works like <b>new_window</b> above, except that it opens a top-level OS window. In particular you can use <b>new_os_window_with_cwd</b> to open a window with the current working directory.</p> <dl> 
<dt><b>Close window</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+w close_window
map --allow-fallback=shifted,ascii shift+cmd+d close_window 🍎
</pre>
<dl> 
<dt><b>Next window</b></dt> 

</dl>
<pre>map ctrl+shift+] next_window
</pre>
<dl> 
<dt><b>Previous window</b></dt> 

</dl>
<pre>map ctrl+shift+[ previous_window
</pre>
<dl> 
<dt><b>Move window forward</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+f move_window_forward
</pre>
<dl> 
<dt><b>Move window backward</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+b move_window_backward
</pre>
<dl> 
<dt><b>Move window to top</b></dt> 

</dl>
<pre>map ctrl+shift+` move_window_to_top
</pre>
<dl> 
<dt><b>Start resizing window</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+r start_resizing_window
map --allow-fallback=shifted,ascii cmd+r start_resizing_window 🍎
</pre>
<dl> 
<dt><b>First window</b></dt> 

</dl>
<pre>map ctrl+shift+1 first_window
map cmd+1 first_window 🍎
</pre>
<dl> 
<dt><b>Second window</b></dt> 

</dl>
<pre>map ctrl+shift+2 second_window
map cmd+2 second_window 🍎
</pre>
<dl> 
<dt><b>Third window</b></dt> 

</dl>
<pre>map ctrl+shift+3 third_window
map cmd+3 third_window 🍎
</pre>
<dl> 
<dt><b>Fourth window</b></dt> 

</dl>
<pre>map ctrl+shift+4 fourth_window
map cmd+4 fourth_window 🍎
</pre>
<dl> 
<dt><b>Fifth window</b></dt> 

</dl>
<pre>map ctrl+shift+5 fifth_window
map cmd+5 fifth_window 🍎
</pre>
<dl> 
<dt><b>Sixth window</b></dt> 

</dl>
<pre>map ctrl+shift+6 sixth_window
map cmd+6 sixth_window 🍎
</pre>
<dl> 
<dt><b>Seventh window</b></dt> 

</dl>
<pre>map ctrl+shift+7 seventh_window
map cmd+7 seventh_window 🍎
</pre>
<dl> 
<dt><b>Eighth window</b></dt> 

</dl>
<pre>map ctrl+shift+8 eighth_window
map cmd+8 eighth_window 🍎
</pre>
<dl> 
<dt><b>Ninth window</b></dt> 

</dl>
<pre>map ctrl+shift+9 ninth_window
map cmd+9 ninth_window 🍎
</pre>
<dl> 
<dt><b>Tenth window</b></dt> 

</dl>
<pre>map ctrl+shift+0 tenth_window
</pre>
<dl> 
<dt><b>Visually select and focus window</b></dt> 

</dl>
<pre>map ctrl+shift+f7 focus_visible_window
</pre>
<p>Display overlay numbers and alphabets on the window, and switch the focus to the window when you press the key. When there are only two windows, the focus will be switched directly without displaying the overlay. You can change the overlay characters and their order with option <b>visual_window_select_characters</b>.</p> <dl> 
<dt><b>Visually swap window with another</b></dt> 

</dl>
<pre>map ctrl+shift+f8 swap_with_window
</pre>
<p>Works like <b>focus_visible_window</b> above, but swaps the window.</p> <h3>Tab management</h3> <dl> 
<dt><b>Next tab</b></dt> 

</dl>
<pre>map ctrl+shift+right next_tab
map shift+cmd+] next_tab 🍎
map ctrl+tab next_tab
</pre>
<dl> 
<dt><b>Previous tab</b></dt> 

</dl>
<pre>map ctrl+shift+left previous_tab
map shift+cmd+[ previous_tab 🍎
map ctrl+shift+tab previous_tab
</pre>
<dl> 
<dt><b>New tab</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+t new_tab
map --allow-fallback=shifted,ascii cmd+t new_tab 🍎
</pre>
<dl> 
<dt><b>Close tab</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+q close_tab
map --allow-fallback=shifted,ascii cmd+w close_tab 🍎
</pre>
<dl> 
<dt><b>Close OS window</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii shift+cmd+w close_os_window 🍎
</pre>
<dl> 
<dt><b>Move tab forward</b></dt> 

</dl>
<pre>map ctrl+shift+. move_tab_forward
</pre>
<dl> 
<dt><b>Move tab backward</b></dt> 

</dl>
<pre>map ctrl+shift+, move_tab_backward
</pre>
<dl> 
<dt><b>Set tab title</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+alt+t set_tab_title
map --allow-fallback=shifted,ascii shift+cmd+i set_tab_title 🍎
</pre>
<p>You can also create shortcuts to go to specific tabs, with <b>1</b> being the first tab, <b>2</b> the second tab and <b>-1</b> being the previously active tab, <b>-2</b> being the tab active before the previously active tab and so on. Any number larger than the number of tabs goes to the last tab and any number less than the number of previously used tabs in the history goes to the oldest previously used tab in the history:</p> 
<pre>map ctrl+alt+1 goto_tab 1
map ctrl+alt+2 goto_tab 2
</pre>
<p>Just as with <b>new_window</b> above, you can also pass the name of arbitrary commands to run when using <b>new_tab</b> and <b>new_tab_with_cwd</b>. Finally, if you want the new tab to open next to the current tab rather than at the end of the tabs list, use:</p> 
<pre>map ctrl+t new_tab !neighbor [optional cmd to run]
</pre>
<h3>Layout management</h3> <dl> 
<dt><b>Next layout</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+l next_layout
</pre>
<p>You can also create shortcuts to switch to specific layouts:</p> 
<pre>map ctrl+alt+t goto_layout tall
map ctrl+alt+s goto_layout stack
</pre>
<p>Similarly, to switch back to the previous layout:</p> 
<pre>map ctrl+alt+p last_used_layout
</pre>
<p>There is also a <b>toggle_layout</b> action that switches to the named layout or back to the previous layout if in the named layout. Useful to temporarily &quot;zoom&quot; the active window by switching to the stack layout:</p> 
<pre>map ctrl+alt+z toggle_layout stack
</pre>
<h3>Font sizes</h3>
<p>You can change the font size for all top-level kitty OS windows at a time or only the current one.</p> <dl> 
<dt><b>Increase font size</b></dt> 

</dl>
<pre>map ctrl+shift+equal change_font_size all +2.0
map ctrl+shift+plus change_font_size all +2.0
map ctrl+shift+kp_add change_font_size all +2.0
map cmd+plus change_font_size all +2.0 🍎
map cmd+equal change_font_size all +2.0 🍎
map shift+cmd+equal change_font_size all +2.0 🍎
</pre>
<dl> 
<dt><b>Decrease font size</b></dt> 

</dl>
<pre>map ctrl+shift+minus change_font_size all -2.0
map ctrl+shift+kp_subtract change_font_size all -2.0
map cmd+minus change_font_size all -2.0 🍎
map shift+cmd+minus change_font_size all -2.0 🍎
</pre>
<dl> 
<dt><b>Reset font size</b></dt> 

</dl>
<pre>map ctrl+shift+backspace change_font_size all 0
map cmd+0 change_font_size all 0 🍎
</pre>
<p>To setup shortcuts for specific font sizes:</p> 
<pre>map kitty_mod+f6 change_font_size all 10.0
</pre>
<p>To setup shortcuts to change only the current OS window's font size:</p> 
<pre>map kitty_mod+f6 change_font_size current 10.0
</pre>
<p>To setup shortcuts to multiply/divide the font size:</p> 
<pre>map kitty_mod+f6 change_font_size all *2.0
map kitty_mod+f6 change_font_size all /2.0
</pre>
<h3>Select and act on visible text</h3>
<p>Use the hints kitten to select text and either pass it to an external program or insert it into the terminal or copy it to the clipboard.</p> <dl> 
<dt><b>Open URL</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+e open_url_with_hints
</pre>
<p>Open a currently visible URL using the keyboard. The program used to open the URL is specified in <b>open_url_with</b>.</p> <dl> 
<dt><b>Insert selected path</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+p&gt;f kitten hints --type path --program -
</pre>
<p>Select a path/filename and insert it into the terminal. Useful, for instance to run <b>git</b> commands on a filename output from a previous <b>git</b> command.</p> <dl> 
<dt><b>Open selected path</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+p&gt;shift+f kitten hints --type path
</pre>
<p>Select a path/filename and open it with the default open program.</p> <dl> 
<dt><b>Insert chosen file</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+p&gt;c kitten choose-files
</pre>
<p>Select a file using the choose-files kitten and insert it into the terminal.</p> <dl> 
<dt><b>Insert chosen directory</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+p&gt;d kitten choose-files --mode=dir
</pre>
<p>Select a directory using the choose-files kitten and insert it into the terminal.</p> <dl> 
<dt><b>Insert selected line</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+p&gt;l kitten hints --type line --program -
</pre>
<p>Select a line of text and insert it into the terminal. Useful for the output of things like: <b>ls -1</b>.</p> <dl> 
<dt><b>Insert selected word</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+p&gt;w kitten hints --type word --program -
</pre>
<p>Select words and insert into terminal.</p> <dl> 
<dt><b>Insert selected hash</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+p&gt;h kitten hints --type hash --program -
</pre>
<p>Select something that looks like a hash and insert it into the terminal. Useful with <b>git</b>, which uses SHA1 hashes to identify commits.</p> <dl> 
<dt><b>Open the selected file at the selected line</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+p&gt;n kitten hints --type linenum
</pre>
<p>Select something that looks like <b>filename:linenum</b> and open it in your default editor at the specified line number.</p> <dl> 
<dt><b>Open the selected hyperlink</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+p&gt;y kitten hints --type hyperlink
</pre>
<p>Select a hyperlink (i.e. a URL that has been marked as such by the terminal program, for example, by <b>ls --hyperlink=auto</b>).</p>
<p>The hints kitten has many more modes of operation that you can map to different shortcuts. For a full description see hints kitten.</p> <h3>Miscellaneous</h3> <dl> 
<dt><b>Show documentation</b></dt> 

</dl>
<pre>map ctrl+shift+f1 show_kitty_doc overview
</pre>
<dl> 
<dt><b>Command palette</b></dt> 

</dl>
<pre>map ctrl+shift+f3 command_palette
</pre>
<dl> 
<dt><b>Toggle fullscreen</b></dt> 

</dl>
<pre>map ctrl+shift+f11 toggle_fullscreen
map --allow-fallback=shifted,ascii ctrl+cmd+f toggle_fullscreen 🍎
</pre>
<dl> 
<dt><b>Toggle maximized</b></dt> 

</dl>
<pre>map ctrl+shift+f10 toggle_maximized
</pre>
<dl> 
<dt><b>Toggle macOS secure keyboard entry</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii opt+cmd+s toggle_macos_secure_keyboard_entry 🍎
</pre>
<dl> 
<dt><b>macOS Cycle through OS Windows</b></dt> 

</dl>
<pre>map cmd+` macos_cycle_through_os_windows 🍎
</pre>
<dl> 
<dt><b>macOS Cycle through OS Windows backwards</b></dt> 

</dl>
<pre>map cmd+shift+` macos_cycle_through_os_windows_backwards 🍎
</pre>
<dl> 
<dt><b>Unicode input</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+u kitten unicode_input
map ctrl+cmd+space kitten unicode_input 🍎
</pre>
<dl> 
<dt><b>Edit config file</b></dt> 

</dl>
<pre>map ctrl+shift+f2 edit_config_file
map cmd+, edit_config_file 🍎
</pre>
<dl> 
<dt><b>Open the kitty command shell</b></dt> 

</dl>
<pre>map ctrl+shift+escape kitty_shell window
</pre>
<p>Open the kitty shell in a new <b>window</b> / <b>tab</b> / <b>overlay</b> / <b>os_window</b> to control kitty using commands.</p> <dl> 
<dt><b>Increase background opacity</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+a&gt;m set_background_opacity +0.1
</pre>
<dl> 
<dt><b>Decrease background opacity</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+a&gt;l set_background_opacity -0.1
</pre>
<dl> 
<dt><b>Make background fully opaque</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+a&gt;1 set_background_opacity 1
</pre>
<dl> 
<dt><b>Reset background opacity</b></dt> 

</dl>
<pre>map --allow-fallback=shifted,ascii ctrl+shift+a&gt;d set_background_opacity default
</pre>
<dl> 
<dt><b>Reset the terminal</b></dt> 

</dl>
<pre>map ctrl+shift+delete clear_terminal reset active
map opt+cmd+r clear_terminal reset active 🍎
</pre>
<p>You can create shortcuts to clear/reset the terminal. For example:</p> 
<pre># Reset the terminal
map f1 clear_terminal reset active
# Clear the terminal screen by erasing all contents
map f1 clear_terminal clear active
# Clear the terminal scrollback by erasing it
map f1 clear_terminal scrollback active
# Scroll the contents of the screen into the scrollback
map f1 clear_terminal scroll active
# Clear everything on screen up to the line with the cursor or the start of the current prompt (needs shell integration)
map f1 clear_terminal to_cursor active
# Same as above except cleared lines are moved into scrollback
map f1 clear_terminal to_cursor_scroll active
# Erase the last command and its output (needs shell integration to work)
map f1 clear_terminal last_command active
</pre>
<p>If you want to operate on all kitty windows instead of just the current one, use all instead of active.</p>
<p>Some useful functions that can be defined in the shell rc files to perform various kinds of clearing of the current window:</p> 
<pre>clear-only-screen() {
    printf &quot;\e[H\e[2J&quot;
}
clear-screen-and-scrollback() {
    printf &quot;\e[H\e[3J&quot;
}
clear-screen-saving-contents-in-scrollback() {
    printf &quot;\e[H\e[22J&quot;
}
</pre>
<p>For instance, using these escape codes, it is possible to remap <b>Ctrl</b>+<b>L</b> to both scroll the current screen contents into the scrollback buffer and clear the screen, instead of just clearing the screen. For ZSH, in <b>~/.zshrc</b>, add:</p> 
<pre>ctrl_l() {
    builtin print -rn -- $'\r\e[0J\e[H\e[22J' &gt;&quot;$TTY&quot;
    builtin zle .reset-prompt
    builtin zle -R
}
zle -N ctrl_l
bindkey '^l' ctrl_l
</pre>
<p>Alternatively, you can just add <b>map ctrl+l clear_terminal to_cursor_scroll active</b> to <b>kitty.conf</b> which works with no changes to the shell rc files, but only clears up to the prompt, it does not clear any text at the prompt itself.</p> <dl> 
<dt><b>Clear to start</b></dt> 

</dl>
<pre>map cmd+k clear_terminal to_cursor active 🍎
</pre>
<dl> 
<dt><b>Clear scrollback</b></dt> 

</dl>
<pre>map option+cmd+k clear_terminal scrollback active 🍎
</pre>
<dl> 
<dt><b>Clear the last command</b></dt> 

</dl>
<pre>map cmd+l clear_terminal last_command active 🍎
</pre>
<dl> 
<dt><b>Clear screen</b></dt> 

</dl>
<pre>map cmd+ctrl+l clear_terminal to_cursor_scroll active 🍎
</pre>
<dl> 
<dt><b>Reload kitty.conf</b></dt> 

</dl>
<pre>map ctrl+shift+f5 load_config_file
map ctrl+cmd+, load_config_file 🍎
</pre>
<p>Reload <b>kitty.conf</b>, applying any changes since the last time it was loaded. Note that a handful of options cannot be dynamically changed and require a full restart of kitty. Particularly, when changing shortcuts for actions located on the macOS global menu bar, a full restart is needed. You can also map a keybinding to load a different config file, for example:</p> 
<pre>map f5 load_config /path/to/alternative/kitty.conf
</pre>
<p>Note that all options from the original <b>kitty.conf</b> are discarded, in other words the new configuration <i>replace</i> the old ones.</p> <dl> 
<dt><b>Debug kitty configuration</b></dt> 

</dl>
<pre>map ctrl+shift+f6 debug_config
map opt+cmd+, debug_config 🍎
</pre>
<p>Show details about exactly what configuration kitty is running with and its host environment. Useful for debugging issues.</p> <dl> 
<dt><b>Send arbitrary text on key presses</b></dt> 

</dl><p>You can tell kitty to send arbitrary (UTF-8) encoded text to the client program when pressing specified shortcut keys. For example:</p> 
<pre>map ctrl+alt+a send_text all Special text
</pre>
<p>This will send &quot;Special text&quot; when you press the <b>Ctrl</b>+<b>Alt</b>+<b>A</b> key combination. The text to be sent decodes ANSI C escapes &lt;https://www.gnu.org/software/bash/manual/html_node/ANSI_002dC-Quoting.html&gt; so you can use escapes like <b>\e</b> to send control codes or <b>\u21fb</b> to send Unicode characters (or you can just input the Unicode characters directly as UTF-8 text). You can use <b>kitten show-key</b> to get the key escape codes you want to emulate.</p>
<p>The first argument to <b>send_text</b> is the keyboard modes in which to activate the shortcut. The possible values are <b>normal</b>, <b>application</b>, <b>kitty</b> or a comma separated combination of them. The modes <b>normal</b> and <b>application</b> refer to the DECCKM cursor key mode for terminals, and <b>kitty</b> refers to the kitty extended keyboard protocol. The special value <b>all</b> means all of them.</p>
<p>Some more examples:</p> 
<pre># Output a word and move the cursor to the start of the line (like typing and pressing Home)
map ctrl+alt+a send_text normal Word\e[H
map ctrl+alt+a send_text application Word\eOH
# Run a command at a shell prompt (like typing the command and pressing Enter)
map ctrl+alt+a send_text normal,application some command with arguments\r
</pre>
<dl> 
<dt><b>Open kitty Website</b></dt> 

</dl>
<pre>map shift+cmd+/ open_url https://sw.kovidgoyal.net/kitty/ 🍎
</pre>
<dl> 
<dt><b>Hide macOS kitty application</b></dt> 

</dl>
<pre>map cmd+h hide_macos_app 🍎
</pre>
<dl> 
<dt><b>Hide macOS other applications</b></dt> 

</dl>
<pre>map opt+cmd+h hide_macos_other_apps 🍎
</pre>
<dl> 
<dt><b>Minimize macOS window</b></dt> 

</dl>
<pre>map cmd+m minimize_macos_window 🍎
</pre>
<dl> 
<dt><b>Quit kitty</b></dt> 

</dl>
<pre>map cmd+q quit 🍎
</pre>
<h2>Sample kitty.conf</h2>
<p>You can edit a fully commented sample kitty.conf by pressing the <b>ctrl+shift+f2</b> shortcut in kitty. This will generate a config file with full documentation and all settings commented out. If you have a pre-existing <b>kitty.conf</b>, then that will be used instead, delete it to see the sample file.</p>
<p>A default configuration file can also be generated by running:</p> 
<pre>kitty +runpy 'from kitty.config import *; print(commented_out_default_config())'
</pre>
<p>This will print the commented out default config file to <b>STDOUT</b>.</p> <h2>All mappable actions</h2>
<p>See the list of all the things you can make |kitty| can do.</p> <h3>Mappable actions</h3>
<p>The actions described below can be mapped to any key press or mouse action using the <b>map</b> and <b>mouse_map</b> directives in <b>kitty.conf</b>. For configuration examples, see the default shortcut links for each action. To read about keyboard mapping in more detail, see Making your keyboard dance.</p>
<p>You can also browse and trigger these actions by pressing <b>ctrl+shift+f3</b> to run the Command palette.</p> <h3>Copy/paste</h3> <dl> 
<dt><b>clear_selection</b></dt> 

</dl><p>Clear the current selection</p> <dl> 
<dt><b>copy_and_clear_or_interrupt</b></dt> 

</dl><p>Copy the selected text from the active window to the clipboard and clear selection, if no selection, send SIGINT (aka <b>ctrl</b>+<b>c</b>)</p> <dl> 
<dt><b>copy_ansi_to_clipboard</b></dt> 

</dl><p>Copy the selected text from the active window to the clipboard with ANSI formatting codes</p> <dl> 
<dt><b>copy_last_command_output</b></dt> 

</dl><p>Copy the last non-empty output from a shell command to the clipboard</p>
<p>Requires Shell integration to work</p> <dl> 
<dt><b>copy_or_interrupt</b></dt> 

</dl><p>Copy the selected text from the active window to the clipboard, if no selection, send SIGINT (aka <b>ctrl</b>+<b>c</b>)</p> <dl> 
<dt><b>copy_or_noop</b></dt> 

</dl><p>Copy the selected text from the active window to the clipboard, if no selection, pass the key through to the application running in the terminal.</p>
<p>Default shortcuts using this action: <b>cmd+c</b></p> <dl> 
<dt><b>copy_selection_or_last_command_output</b></dt> 

</dl><p>Copy the selected text from the active window to the clipboard, if no selection, copy the last command output (requires shell integration to work)</p> <dl> 
<dt><b>copy_to_clipboard</b></dt> 

</dl><p>Copy the selected text from the active window to the clipboard</p>
<p>Default shortcuts using this action: <b>ctrl+shift+c</b></p> <dl> 
<dt><b>pass_selection_to_program</b></dt> 

</dl><p>Pass the selected text from the active window to the specified program</p>
<p>Default shortcuts using this action: <b>ctrl+shift+o</b></p> <dl> 
<dt><b>paste</b></dt> 

</dl><p>Paste the specified text into the current window. ANSI C escapes are decoded.</p> <dl> 
<dt><b>copy_to_buffer</b></dt> 

</dl><p>Copy the selection from the active window to the specified buffer</p>
<p>See Multiple copy/paste buffers for details.</p> <dl> 
<dt><b>paste_from_buffer</b></dt> 

</dl><p>Paste from the specified buffer to the active window</p>
<p>See Multiple copy/paste buffers for details.</p> <dl> 
<dt><b>paste_from_clipboard</b></dt> 

</dl><p>Paste from the clipboard to the active window</p>
<p>Default shortcuts using this action: <b>ctrl+shift+v</b></p> <dl> 
<dt><b>paste_from_selection</b></dt> 

</dl><p>Paste from the primary selection, if present, otherwise the clipboard to the active window</p>
<p>Default shortcuts using this action: <b>ctrl+shift+s</b></p> <h3>Debugging</h3> <dl> 
<dt><b>dump_lines_with_attrs</b></dt> 

</dl><p>Show a dump of the current lines in the scrollback + screen with their line attributes</p> <dl> 
<dt><b>close_shared_ssh_connections</b></dt> 

</dl><p>Close all shared SSH connections</p>
<p>See <b>share_connections</b> for details.</p> <dl> 
<dt><b>debug_config</b></dt> 

</dl><p>Show the effective configuration kitty is running with</p>
<p>Default shortcuts using this action: <b>ctrl+shift+f6</b></p> <dl> 
<dt><b>show_kitty_env_vars</b></dt> 

</dl><p>Show the environment variables that the kitty process sees</p> <dl> 
<dt><b>simulate_color_scheme_preference_change</b></dt> 

</dl><p>Simulate a change in OS color scheme preference</p> <dl> 
<dt><b>test_dragging</b></dt> 

</dl><p>Start a test drag operation, for use with mouse_map</p> <h3>Font sizes</h3> <dl> 
<dt><b>change_font_size</b></dt> 

</dl><p>Change the font size for the current or all OS Windows</p>
<p>See Font sizes for details.</p>
<p>Default shortcuts using this action: <b>ctrl+shift+minus</b>, <b>ctrl+shift+equal</b>, <b>ctrl+shift+backspace</b></p> <h3>Layouts</h3> <dl> 
<dt><b>goto_layout</b></dt> 

</dl><p>Switch to the named layout</p>
<p>In case there are multiple layouts with the same name and different options, specify the full layout definition or a unique prefix of the full definition.</p>
<p>For example:</p> 
<pre>map f1 goto_layout tall
map f2 goto_layout fat:bias=20
</pre>
<dl> 
<dt><b>last_used_layout</b></dt> 

</dl><p>Go to the previously used layout</p> <dl> 
<dt><b>layout_action</b></dt> 

</dl><p>Perform a layout specific action. See Arrange windows for details</p> <dl> 
<dt><b>next_layout</b></dt> 

</dl><p>Go to the next enabled layout. Can optionally supply an integer to jump by the specified number.</p>
<p>Default shortcuts using this action: <b>ctrl+shift+l</b></p> <dl> 
<dt><b>toggle_layout</b></dt> 

</dl><p>Toggle the named layout</p>
<p>Switches to the named layout if another layout is current, otherwise switches to the last used layout. Useful to &quot;zoom&quot; a window temporarily by switching to the stack layout. See also <b>scrollback_fill_enlarged_window</b> if you would like content from the scrollback buffer to scroll down into the zoomed window. For example:</p> 
<pre>map f1 toggle_layout stack
</pre>
<h3>Marks</h3> <dl> 
<dt><b>remove_marker</b></dt> 

</dl><p>Remove a previously created marker</p> <dl> 
<dt><b>scroll_to_mark</b></dt> 

</dl><p>Scroll to the next or previous mark of the specified type</p> <dl> 
<dt><b>toggle_marker</b></dt> 

</dl><p>Toggle the current marker on/off</p> <dl> 
<dt><b>create_marker</b></dt> 

</dl><p>Create a new marker</p> <h3>Miscellaneous</h3> <dl> 
<dt><b>send_key</b></dt> 

</dl><p>Send the specified keys to the active window.</p>
<p>Note that the key will be sent only if the current keyboard mode of the program running in the terminal supports it. Both key press and key release are sent. First presses for all specified keys and then releases in reverse order. To send a pattern of press and release for multiple keys use the <b>combine</b> action. For example:</p> 
<pre>map f1 send_key ctrl+x alt+y
map f1 combine : send_key ctrl+x : send_key alt+y
</pre>
<dl> 
<dt><b>send_text</b></dt> 

</dl><p>Send the specified text to the active window</p>
<p>See <b>send_text</b> for details.</p>
<p>Default shortcuts using this action: <b>ctrl+shift+alt+h</b></p> <dl> 
<dt><b>show_kitty_doc</b></dt> 

</dl><p>Display the specified kitty documentation, preferring a local copy, if found.</p>
<p>For example:</p> 
<pre># show the config docs
map f1 show_kitty_doc conf
# show the ssh kitten docs
map f1 show_kitty_doc kittens/ssh
</pre>
<p>Default shortcuts using this action: <b>ctrl+shift+f1</b></p> <dl> 
<dt><b>signal_child</b></dt> 

</dl><p>Send the specified SIGNAL to the foreground process in the active window</p>
<p>For example:</p> 
<pre>map f1 signal_child SIGTERM
</pre>
<dl> 
<dt><b>clear_terminal</b></dt> 

</dl><p>Clear the terminal</p>
<p>See <b>reset_terminal</b> for details. For example:</p> 
<pre># Reset the terminal
map f1 clear_terminal reset active
# Clear the terminal screen by erasing all contents
map f1 clear_terminal clear active
# Clear the terminal scrollback by erasing it
map f1 clear_terminal scrollback active
# Scroll the contents of the screen into the scrollback
map f1 clear_terminal scroll active
# Clear everything on screen up to the line with the cursor or the start of the current prompt (needs shell integration)
# Useful for clearing the screen up to the shell prompt and moving the shell prompt to the top of the screen.
map f1 clear_terminal to_cursor active
# Same as above except cleared lines are moved into scrollback
map f1 clear_terminal to_cursor_scroll active
# Erase the last command and its output (needs shell integration to work)
map f1 clear_terminal last_command active
</pre>
<p>Default shortcuts using this action: <b>cmd+l</b>, <b>cmd+ctrl+l</b>, <b>option+cmd+k</b>, <b>cmd+k</b>, <b>ctrl+shift+delete</b></p> <dl> 
<dt><b>combine</b></dt> 

</dl><p>Combine multiple actions and map to a single keypress</p>
<p>The syntax is:</p> 
<pre>map key combine &lt;separator&gt; action1 &lt;separator&gt; action2 &lt;separator&gt; action3 ...
</pre>
<p>For example:</p> 
<pre>map kitty_mod+e combine : new_window : next_layout
map kitty_mod+e combine | new_tab | goto_tab -1
</pre>
<dl> 
<dt><b>command_palette</b></dt> 

</dl><p>Browse and trigger keyboard shortcuts and actions in a searchable overlay (Command palette)</p>
<p>Default shortcuts using this action: <b>ctrl+shift+f3</b></p> <dl> 
<dt><b>disable_ligatures_in</b></dt> 

</dl><p>Turn on/off ligatures in the specified window</p>
<p>See <b>disable_ligatures</b> for details</p> <dl> 
<dt><b>discard_event</b></dt> 

</dl><p>Discard this event completely ignoring it</p> <dl> 
<dt><b>edit_config_file</b></dt> 

</dl><p>Edit the kitty.conf config file in your favorite text editor</p>
<p>Default shortcuts using this action: <b>ctrl+shift+f2</b></p> <dl> 
<dt><b>grab_keyboard</b></dt> 

</dl><p>Grab the keyboard. This means global shortcuts defined in the OS will be passed to kitty instead. Useful if</p>
<p>you want to create an OS modal window. How well this works depends on the OS/window manager/desktop environment. On Wayland it works only if the compositor implements the inhibit-keyboard-shortcuts protocol &lt;https://wayland.app/protocols/keyboard-shortcuts-inhibit-unstable-v1&gt;. On macOS Apple doesn't allow applications to grab the keyboard without special permissions, so it doesn't work.</p> <dl> 
<dt><b>hide_macos_app</b></dt> 

</dl><p>Hide macOS kitty application</p>
<p>Default shortcuts using this action: <b>cmd+h</b></p> <dl> 
<dt><b>hide_macos_other_apps</b></dt> 

</dl><p>Hide macOS other applications</p>
<p>Default shortcuts using this action: <b>opt+cmd+h</b></p> <dl> 
<dt><b>input_unicode_character</b></dt> 

</dl><p>Input an arbitrary unicode character. See Unicode input for details.</p> <dl> 
<dt><b>kitten</b></dt> 

</dl><p>Run the specified kitten. See Custom kittens for details</p>
<p>Default shortcuts using this action:</p> <ul> <li>Selecting files, fast - <b>ctrl+shift+p&gt;d</b> Insert chosen directory</li> <li>Selecting files, fast - <b>ctrl+shift+p&gt;c</b> Insert chosen file</li> <li>Hints - <b>ctrl+shift+p&gt;h</b> Insert selected hash</li> <li>Hints - <b>ctrl+shift+p&gt;l</b> Insert selected line</li> <li>Hints - <b>ctrl+shift+p&gt;f</b> Insert selected path</li> <li>Hints - <b>ctrl+shift+p&gt;w</b> Insert selected word</li> <li>Hints - <b>ctrl+shift+p&gt;shift+f</b> Open selected path</li> <li>Hints - <b>ctrl+shift+p&gt;n</b> Open the selected file at the selected line</li> <li>Hints - <b>ctrl+shift+p&gt;y</b> Open the selected hyperlink</li> <li>Unicode input - <b>ctrl+shift+u</b> Unicode input</li>
</ul><dl> 
<dt><b>kitty_shell</b></dt> 

</dl><p>Run the kitty shell to control kitty with commands</p>
<p>Default shortcuts using this action: <b>ctrl+shift+escape</b></p> <dl> 
<dt><b>launch</b></dt> 

</dl><p>Launch the specified program in a new window/tab/etc.</p>
<p>See The launch command for details</p> <dl> 
<dt><b>load_config_file</b></dt> 

</dl><p>Reload the config file</p>
<p>If mapped without arguments reloads the default config file, otherwise loads the specified config files, in order. Loading a config file <i>replaces</i> all config options. For example:</p> 
<pre>map f5 load_config_file /path/to/some/kitty.conf
</pre>
<p>Default shortcuts using this action: <b>ctrl+shift+f5</b></p> <dl> 
<dt><b>macos_cycle_through_os_windows</b></dt> 

</dl><p>Cycle through OS windows on macOS</p>
<p>Default shortcuts using this action: <b>cmd+`</b></p> <dl> 
<dt><b>macos_cycle_through_os_windows_backwards</b></dt> 

</dl><p>Cycle through OS windows backwards on macOS</p>
<p>Default shortcuts using this action: <b>cmd+shift+`</b></p> <dl> 
<dt><b>minimize_macos_window</b></dt> 

</dl><p>Minimize macOS window</p>
<p>Default shortcuts using this action: <b>cmd+m</b></p> <dl> 
<dt><b>open_url</b></dt> 

</dl><p>Open the specified URL</p>
<p>Default shortcuts using this action: <b>shift+cmd+/</b></p> <dl> 
<dt><b>open_url_with_hints</b></dt> 

</dl><p>Click a URL using the keyboard</p>
<p>Default shortcuts using this action: <b>ctrl+shift+e</b></p> <dl> 
<dt><b>pop_keyboard_mode</b></dt> 

</dl><p>End the current keyboard mode switching to the previous mode.</p> <dl> 
<dt><b>push_keyboard_mode</b></dt> 

</dl><p>Switch to the specified keyboard mode, pushing it onto the stack of keyboard modes.</p> <dl> 
<dt><b>remote_control</b></dt> 

</dl><p>Run a remote control command without needing to allow remote control</p>
<p>For example:</p> 
<pre>map f1 remote_control set-spacing margin=30
</pre>
<p>See Mapping key presses to remote control commands for details.</p> <dl> 
<dt><b>remote_control_script</b></dt> 

</dl><p>Run a remote control script without needing to allow remote control</p>
<p>For example:</p> 
<pre>map f1 remote_control_script /path/to/script arg1 arg2 ...
</pre>
<p>See Mapping key presses to remote control commands for details. Relative paths are resolved with respect to the kitty config directory.</p> <dl> 
<dt><b>set_colors</b></dt> 

</dl><p>Change colors in the specified windows</p>
<p>For details, see kitten @ set-colors. For example:</p> 
<pre>map f5 set_colors --configured /path/to/some/config/file/colors.conf
</pre>
<dl> 
<dt><b>show_error</b></dt> 

</dl><p>Show an error message with the specified title and text</p> <dl> 
<dt><b>sleep</b></dt> 

</dl><p>Sleep for the specified time period. Suffix can be s for seconds, m, for minutes, h for hours and d for days. The time can be fractional.</p> <dl> 
<dt><b>toggle_macos_secure_keyboard_entry</b></dt> 

</dl><p>Toggle macOS secure keyboard entry</p>
<p>Default shortcuts using this action: <b>opt+cmd+s</b></p> <dl> 
<dt><b>ungrab_keyboard</b></dt> 

</dl><p>Ungrab the keyboard if it was previously grabbed</p> <dl> 
<dt><b>no_op</b></dt> 

</dl><p>Unbind a shortcut</p>
<p>Mapping a shortcut to no_op causes kitty to not intercept the key stroke anymore, instead passing it to the program running inside it.</p> <h3>Mouse actions</h3> <dl> 
<dt><b>mouse_click_url</b></dt> 

</dl><p>Click the URL under the mouse</p> <dl> 
<dt><b>mouse_click_url_or_select</b></dt> 

</dl><p>Click the URL under the mouse only if the screen has no selection</p> <dl> 
<dt><b>mouse_handle_click</b></dt> 

</dl><p>Handle a mouse click</p>
<p>Try to perform the specified actions one after the other till one of them is successful. Supported actions are:</p> 
<pre>selection - check for a selection and if one exists abort processing
link - if a link exists under the mouse, click it
prompt - if the mouse click happens at a shell prompt move the cursor to the mouse location
</pre>
<p>For examples, see Mouse actions</p> <dl> 
<dt><b>mouse_select_command_output</b></dt> 

</dl><p>Select clicked command output</p>
<p>Requires Shell integration to work</p> <dl> 
<dt><b>mouse_selection</b></dt> 

</dl><p>Manipulate the selection based on the current mouse position</p>
<p>For examples, see Mouse actions</p> <dl> 
<dt><b>mouse_show_command_output</b></dt> 

</dl><p>Show clicked command output in a pager like less</p>
<p>Requires Shell integration to work</p> <dl> 
<dt><b>paste_selection</b></dt> 

</dl><p>Paste the current primary selection</p> <dl> 
<dt><b>paste_selection_or_clipboard</b></dt> 

</dl><p>Paste the current primary selection or the clipboard if no selection is present</p> <h3>Scrolling</h3> <dl> 
<dt><b>scroll_end</b></dt> 

</dl><p>Scroll to the bottom of the scrollback buffer when in main screen</p>
<p>Default shortcuts using this action: <b>ctrl+shift+end</b></p> <dl> 
<dt><b>scroll_home</b></dt> 

</dl><p>Scroll to the top of the scrollback buffer when in main screen</p>
<p>Default shortcuts using this action: <b>ctrl+shift+home</b></p> <dl> 
<dt><b>scroll_line_down</b></dt> 

</dl><p>Scroll down by one line when in main screen. To scroll by different amounts, you can map the remote_control</p>
<p>scroll-window action. Pass the <b>smooth</b> argument to have the scrolling be animated. For example:</p> 
<pre>map kitty_mod+down scroll_line_down smooth
</pre>
<p>Default shortcuts using this action: <b>ctrl+shift+down</b></p> <dl> 
<dt><b>scroll_line_up</b></dt> 

</dl><p>Scroll up by one line when in main screen. To scroll by different amounts, you can map the remote_control</p>
<p>scroll-window action. Pass the <b>smooth</b> argument to have the scrolling be animated. For example:</p> 
<pre>map kitty_mod+up scroll_line_up smooth
</pre>
<p>Default shortcuts using this action: <b>ctrl+shift+up</b></p> <dl> 
<dt><b>scroll_page_down</b></dt> 

</dl><p>Scroll down by one page when in main screen. To scroll by different amounts, you can map the remote_control scroll-window action.</p>
<p>Default shortcuts using this action: <b>ctrl+shift+page_down</b></p> <dl> 
<dt><b>scroll_page_up</b></dt> 

</dl><p>Scroll up by one page when in main screen. To scroll by different amounts, you can map the remote_control scroll-window action.</p>
<p>Default shortcuts using this action: <b>ctrl+shift+page_up</b></p> <dl> 
<dt><b>scroll_prompt_to_bottom</b></dt> 

</dl><p>Scroll prompt to the bottom of the screen, filling in extra lines from the scrollback buffer, when in main screen</p> <dl> 
<dt><b>scroll_prompt_to_top</b></dt> 

</dl><p>Scroll prompt to the top of the screen, filling screen with empty lines, when in main screen. To avoid putting the lines above the prompt into the scrollback use scroll_prompt_to_top y</p> <dl> 
<dt><b>scroll_to_prompt</b></dt> 

</dl><p>Scroll to the previous/next shell command prompt</p>
<p>Allows easy jumping from one command to the next. Requires working Shell integration. Takes two optional numbers as arguments:</p>
<p>The first is the number of prompts to jump; negative values jump up and positive values jump down. A value of zero will jump to the last prompt visited by this action. Defaults to -1</p>
<p>The second is the number of lines to show above the prompt that was jumped to. This is somewhat like <i>less</i>'s <i>--jump-target</i> option or vim's <i>scrolloff</i> setting. Defaults to 0.</p>
<p>For example:</p> 
<pre>map ctrl+p scroll_to_prompt -1 3  # jump to previous, showing 3 lines prior
map ctrl+n scroll_to_prompt 1     # jump to next
map ctrl+o scroll_to_prompt 0     # jump to last visited
</pre>
<p>Default shortcuts using this action: <b>ctrl+shift+x</b>, <b>ctrl+shift+z</b></p> <dl> 
<dt><b>search_scrollback</b></dt> 

</dl><p>Search scrollback in a pager like less. If there is selected text, it is automatically searched for.</p>
<p>Note that this assumes that pressing the / key triggers search mode in the page configured as the scrollback pager.</p>
<p>Default shortcuts using this action: <b>ctrl+shift+/</b></p> <dl> 
<dt><b>show_first_command_output_on_screen</b></dt> 

</dl><p>Show output from the first shell command on screen in a pager like less</p>
<p>Requires Shell integration to work</p> <dl> 
<dt><b>show_last_command_output</b></dt> 

</dl><p>Show output from the last shell command in a pager like less</p>
<p>Requires Shell integration to work</p>
<p>Default shortcuts using this action: <b>ctrl+shift+g</b></p> <dl> 
<dt><b>show_last_non_empty_command_output</b></dt> 

</dl><p>Show the last non-empty output from a shell command in a pager like less</p>
<p>Requires Shell integration to work</p> <dl> 
<dt><b>show_last_visited_command_output</b></dt> 

</dl><p>Show the first command output below the last scrolled position via scroll_to_prompt</p>
<p>or the last mouse clicked command output in a pager like less</p>
<p>Requires Shell integration to work</p> <dl> 
<dt><b>show_scrollback</b></dt> 

</dl><p>Show scrollback in a pager like less</p>
<p>Default shortcuts using this action: <b>ctrl+shift+h</b></p> <h3>Sessions</h3> <dl> 
<dt><b>close_session</b></dt> 

</dl><p>Close a session, that is, close all windows that belong to the session.</p> <dl> 
<dt><b>Examples::</b></dt> 
<dd># Ask for the session to close map f1 close_session # Close the currently active session map f1 close_session . # Close session by name map f1 close_session &quot;my session&quot; # Close session by path to session file map f1 close_session &quot;/path/to/session/file.kitty-session&quot;</dd>
</dl><dl> 
<dt><b>goto_session</b></dt> 

</dl><p>Switch to the specified session, creating it if not already present. See Creating/Switching to sessions with a keypress.</p> <dl> 
<dt><b>save_as_session</b></dt> 

</dl><p>Save the current kitty state as a session file. See The save_as_session action.</p> <h3>Tab management</h3> <dl> 
<dt><b>close_other_tabs_in_os_window</b></dt> 

</dl><p>Close all the tabs in the current OS window other than the currently active tab</p> <dl> 
<dt><b>close_tab</b></dt> 

</dl><p>Close the current tab</p>
<p>Default shortcuts using this action: <b>ctrl+shift+q</b></p> <dl> 
<dt><b>detach_tab</b></dt> 

</dl><p>Detach a tab, moving it to another OS Window. You can also use drag and drop to detach tabs.</p>
<p>See detaching windows for details.</p> <dl> 
<dt><b>goto_tab</b></dt> 

</dl><p>Go to the specified tab, by number, starting with 1</p>
<p>Zero and negative numbers go to previously active tabs. Use the <b>select_tab</b> action to interactively select a tab to go to.</p> <dl> 
<dt><b>move_tab_backward</b></dt> 

</dl><p>Move the active tab backward. You can also use drag and drop to re-arrange tabs.</p>
<p>Default shortcuts using this action: <b>ctrl+shift+,</b></p> <dl> 
<dt><b>move_tab_forward</b></dt> 

</dl><p>Move the active tab forward. You can also use drag and drop to re-arrange tabs.</p>
<p>Default shortcuts using this action: <b>ctrl+shift+.</b></p> <dl> 
<dt><b>new_tab</b></dt> 

</dl><p>Create a new tab</p>
<p>Default shortcuts using this action: <b>ctrl+shift+t</b></p> <dl> 
<dt><b>new_tab_with_cwd</b></dt> 

</dl><p>Create a new tab with working directory for the window in it set to the same as the active window.</p>
<p>The tab is added to the currently active session, if any.</p> <dl> 
<dt><b>next_tab</b></dt> 

</dl><p>Make the next tab active</p>
<p>Default shortcuts using this action: <b>ctrl+shift+right</b></p> <dl> 
<dt><b>previous_tab</b></dt> 

</dl><p>Make the previous tab active</p>
<p>Default shortcuts using this action: <b>ctrl+shift+left</b></p> <dl> 
<dt><b>select_tab</b></dt> 

</dl><p>Interactively select a tab to switch to</p> <dl> 
<dt><b>set_tab_title</b></dt> 

</dl><p>Change the title of the active tab interactively, by typing in the new title.</p>
<p>If you specify an argument to this action then that is used as the title instead of asking for it. Use the empty string (&quot;&quot;) to reset the title to default. Use a space (&quot; &quot;) to indicate that the prompt should not be pre-filled. For example:</p> 
<pre># interactive usage
map f1 set_tab_title
# set a specific title
map f2 set_tab_title some title
# reset to default
map f3 set_tab_title &quot;&quot;
# interactive usage without prefilled prompt
map f3 set_tab_title &quot; &quot;
</pre>
<p>Default shortcuts using this action: <b>ctrl+shift+alt+t</b></p> <h3>Window management</h3> <dl> 
<dt><b>set_window_title</b></dt> 

</dl><p>Change the title of the active window interactively, by typing in the new title.</p>
<p>If you specify an argument to this action then that is used as the title instead of asking for it. Use the empty string (&quot;&quot;) to reset the title to default. Use a space (&quot; &quot;) to indicate that the prompt should not be pre-filled. For example:</p> 
<pre># interactive usage
map f1 set_window_title
# set a specific title
map f2 set_window_title some title
# reset to default
map f3 set_window_title &quot;&quot;
# interactive usage without prefilled prompt
map f3 set_window_title &quot; &quot;
</pre>
<dl> 
<dt><b>close_other_windows_in_tab</b></dt> 

</dl><p>Close all windows in the tab other than the currently active window</p> <dl> 
<dt><b>eighth_window</b></dt> 

</dl><p>Focus the eighth window</p>
<p>Default shortcuts using this action: <b>ctrl+shift+8</b></p> <dl> 
<dt><b>fifth_window</b></dt> 

</dl><p>Focus the fifth window</p>
<p>Default shortcuts using this action: <b>ctrl+shift+5</b></p> <dl> 
<dt><b>first_window</b></dt> 

</dl><p>Focus the first window</p>
<p>Default shortcuts using this action: <b>ctrl+shift+1</b></p> <dl> 
<dt><b>focus_visible_window</b></dt> 

</dl><p>Focus a visible window by pressing the number of the window. Window numbers are displayed</p>
<p>over the windows for easy selection in this mode. See <b>visual_window_select_characters</b>.</p>
<p>Default shortcuts using this action: <b>ctrl+shift+f7</b></p> <dl> 
<dt><b>fourth_window</b></dt> 

</dl><p>Focus the fourth window</p>
<p>Default shortcuts using this action: <b>ctrl+shift+4</b></p> <dl> 
<dt><b>move_window</b></dt> 

</dl><p>Move the window in the specified direction</p>
<p>For example:</p> 
<pre>map ctrl+left move_window left
map ctrl+down move_window bottom
</pre>
<dl> 
<dt><b>move_window_backward</b></dt> 

</dl><p>Move active window backward (swap it with the previous window)</p>
<p>Default shortcuts using this action: <b>ctrl+shift+b</b></p> <dl> 
<dt><b>move_window_forward</b></dt> 

</dl><p>Move active window forward (swap it with the next window)</p>
<p>Default shortcuts using this action: <b>ctrl+shift+f</b></p> <dl> 
<dt><b>move_window_to_top</b></dt> 

</dl><p>Move active window to the top (make it the first window)</p>
<p>Default shortcuts using this action: <b>ctrl+shift+`</b></p> <dl> 
<dt><b>neighboring_window</b></dt> 

</dl><p>Focus the neighboring window in the current tab</p>
<p>For example:</p> 
<pre>map ctrl+left neighboring_window left
map ctrl+down neighboring_window bottom
</pre>
<dl> 
<dt><b>next_window</b></dt> 

</dl><p>Focus the next window in the current tab. Does not traverse overlay windows.</p>
<p>Default shortcuts using this action: <b>ctrl+shift+]</b></p> <dl> 
<dt><b>ninth_window</b></dt> 

</dl><p>Focus the ninth window</p>
<p>Default shortcuts using this action: <b>ctrl+shift+9</b></p> <dl> 
<dt><b>nth_window</b></dt> 

</dl><p>Focus the nth window if positive or the previously active windows if negative. When the number is larger</p>
<p>than the number of windows focus the last window. For example:</p> 
<pre># focus the previously active window
map ctrl+p nth_window -1
# focus the first window
map ctrl+1 nth_window 0
</pre>
<dl> 
<dt><b>previous_window</b></dt> 

</dl><p>Focus the previous window in the current tab. Does not traverse overlay windows.</p>
<p>Default shortcuts using this action: <b>ctrl+shift+[</b></p> <dl> 
<dt><b>reset_window_sizes</b></dt> 

</dl><p>Reset window sizes undoing any dynamic resizing of windows</p> <dl> 
<dt><b>resize_window</b></dt> 

</dl><p>Resize the active window by the specified amount</p>
<p>See Resizing windows for details.</p> <dl> 
<dt><b>second_window</b></dt> 

</dl><p>Focus the second window</p>
<p>Default shortcuts using this action: <b>ctrl+shift+2</b></p> <dl> 
<dt><b>seventh_window</b></dt> 

</dl><p>Focus the seventh window</p>
<p>Default shortcuts using this action: <b>ctrl+shift+7</b></p> <dl> 
<dt><b>sixth_window</b></dt> 

</dl><p>Focus the sixth window</p>
<p>Default shortcuts using this action: <b>ctrl+shift+6</b></p> <dl> 
<dt><b>swap_with_window</b></dt> 

</dl><p>Swap the current window with another window in the current tab, selected visually. See <b>visual_window_select_characters</b></p>
<p>Default shortcuts using this action: <b>ctrl+shift+f8</b></p> <dl> 
<dt><b>tenth_window</b></dt> 

</dl><p>Focus the tenth window</p>
<p>Default shortcuts using this action: <b>ctrl+shift+0</b></p> <dl> 
<dt><b>third_window</b></dt> 

</dl><p>Focus the third window</p>
<p>Default shortcuts using this action: <b>ctrl+shift+3</b></p> <dl> 
<dt><b>close_os_window</b></dt> 

</dl><p>Close the currently active OS Window</p>
<p>Default shortcuts using this action: <b>shift+cmd+w</b></p> <dl> 
<dt><b>close_other_os_windows</b></dt> 

</dl><p>Close all other OS Windows other than the OS Window containing the currently active window</p> <dl> 
<dt><b>close_window</b></dt> 

</dl><p>Close the currently active window</p>
<p>Default shortcuts using this action: <b>ctrl+shift+w</b></p> <dl> 
<dt><b>close_window_with_confirmation</b></dt> 

</dl><p>Close window with confirmation</p>
<p>Asks for confirmation before closing the window. If you don't want the confirmation when the window is sitting at a shell prompt (requires Shell integration), use:</p> 
<pre>map f1 close_window_with_confirmation ignore-shell
</pre>
<dl> 
<dt><b>detach_window</b></dt> 

</dl><p>Detach a window, moving it to another tab or OS Window</p>
<p>See detaching windows for details.</p> <dl> 
<dt><b>new_os_window</b></dt> 

</dl><p>New OS Window</p>
<p>Default shortcuts using this action: <b>ctrl+shift+n</b></p> <dl> 
<dt><b>new_os_window_with_cwd</b></dt> 

</dl><p>New OS Window with the same working directory as the currently active window.</p>
<p>The new OS Window is added to the currently active session, if any.</p> <dl> 
<dt><b>new_window</b></dt> 

</dl><p>Create a new window</p>
<p>Default shortcuts using this action: <b>ctrl+shift+enter</b></p> <dl> 
<dt><b>new_window_with_cwd</b></dt> 

</dl><p>Create a new window with working directory same as that of the active window.</p>
<p>The new window will belong to the active session if any.</p> <dl> 
<dt><b>nth_os_window</b></dt> 

</dl><p>Focus the nth OS window if positive or the previously active OS windows if negative. When the number is larger</p>
<p>than the number of OS windows focus the last OS window. A value of zero will refocus the currently focused OS window, this is useful if focus is not on any kitty OS window at all, however, it will only work if the window manager allows applications to grab focus. For example:</p> 
<pre># focus the previously active kitty OS window
map ctrl+p nth_os_window -1
# focus the current kitty OS window (grab focus)
map ctrl+0 nth_os_window 0
# focus the first kitty OS window
map ctrl+1 nth_os_window 1
# focus the last kitty OS window
map ctrl+1 nth_os_window 999
</pre>
<dl> 
<dt><b>quit</b></dt> 

</dl><p>Quit, closing all windows</p>
<p>Default shortcuts using this action: <b>cmd+q</b></p> <dl> 
<dt><b>set_background_opacity</b></dt> 

</dl><p>Set the background opacity for the active OS Window</p>
<p>For example:</p> 
<pre>map f1 set_background_opacity +0.1
map f2 set_background_opacity -0.1
map f3 set_background_opacity 0.5
</pre>
<p>Default shortcuts using this action: <b>ctrl+shift+a&gt;l</b>, <b>ctrl+shift+a&gt;1</b>, <b>ctrl+shift+a&gt;m</b>, <b>ctrl+shift+a&gt;d</b></p> <dl> 
<dt><b>start_resizing_window</b></dt> 

</dl><p>Resize the active window interactively</p>
<p>See Resizing windows for details.</p>
<p>Default shortcuts using this action: <b>ctrl+shift+r</b></p> <dl> 
<dt><b>toggle_fullscreen</b></dt> 

</dl><p>Toggle the fullscreen status of the active OS Window</p>
<p>Default shortcuts using this action: <b>ctrl+shift+f11</b></p> <dl> 
<dt><b>toggle_maximized</b></dt> 

</dl><p>Toggle the maximized status of the active OS Window</p>
<p>Default shortcuts using this action: <b>ctrl+shift+f10</b></p> <dl> 
<dt><b>toggle_tab</b></dt> 

</dl><p>Toggle to the tab matching the specified expression</p>
<p>Switches to the matching tab if another tab is current, otherwise switches to the last used tab. Useful to easily switch to and back from a tab using a single shortcut. Note that toggling works only between tabs in the same OS window. See Matching windows and tabs for details on the match expression. For example:</p> 
<pre>map f1 toggle_tab title:mytab
</pre>
<dl> 
<dt><b>toggle_window_title_bars</b></dt> 

</dl><p>Temporarily show window title bars to allow drag-to-reorder</p>
<p>When window title bars are hidden (because <b>window_title_bar_min_windows</b> is not met), this action forces them temporarily visible so that they can be dragged to reorder windows. After any drag operation completes, the bars are automatically hidden again. Press again to cancel before dragging.</p>
<p>Has no effect on tabs where title bars are already naturally visible.</p>
<p>Map an action to this, then press it before dragging a window title bar.</p> <h3>Wide gamut color formats</h3>
<p>kitty supports modern wide gamut color formats for precise color specification. These formats can be used anywhere a color value is accepted in the configuration (foreground, background, color0-color255, etc.).</p> <h3>OKLCH Colors</h3>
<p>OKLCH is a perceptually uniform color space, ideal for creating color themes. The format is:</p> 
<pre>foreground oklch(0.9 0.05 140)
color1     oklch(0.7 0.25 25)
</pre>
<p>Parameters:</p> <ul> <li><b>L</b> (Lightness): 0 to 1, where 0 is black and 1 is white</li> <li><b>C</b> (Chroma): 0 to approximately 0.4, represents color saturation</li> <li><b>H</b> (Hue): 0 to 360 degrees (0=red, 120=green, 240=blue)</li>
</ul><p>Benefits:</p> <ul> <li>Perceptually uniform - equal changes produce equal perceived differences</li> <li>Adjusting lightness preserves hue (unlike HSL)</li> <li>Industry standard for modern color design</li>
</ul><p>Example:</p> 
<pre>foreground oklch(0.9 0.05 140)
color1     oklch(0.65 0.25 29)    # Vibrant red-orange
color2     oklch(0.65 0.25 142)   # Vibrant green
color3     oklch(0.70 0.19 90)    # Warm yellow
</pre>
<h3>CIE LAB Colors</h3>
<p>CIE LAB is a device-independent color space designed to approximate human vision.</p>
<p>The format is:</p> 
<pre>background lab(20 5 -10)
color4     lab(50 0 -50)
</pre>
<p>Parameters:</p> <ul> <li><b>L</b>: Lightness, 0 to 100 (0 = black, 100 = white)</li> <li><b>a</b>: Green (-) to red (+), typically -100 to +100</li> <li><b>b</b>: Blue (-) to yellow (+), typically -100 to +100</li>
</ul><p>Example:</p> 
<pre>background lab(10 0 0)           # Very dark neutral gray
foreground lab(90 0 0)           # Very light neutral gray
color1     lab(50 60 40)         # Red
color4     lab(50 0 -50)         # Blue
</pre>
<h3>Gamut Mapping</h3>
<p>When you specify colors in OKLCH or CIE LAB formats that are outside the sRGB color gamut, kitty automatically converts them using the CSS Color Module Level 4 gamut mapping algorithm:</p> <ul> <li>Preserves the original lightness and hue as much as possible</li> <li>Reduces chroma (saturation) until the color fits within the displayable range</li> <li>Uses perceptual color difference (deltaE OK) to minimize visible changes</li> <li>Maximizes color saturation while staying in gamut</li>
</ul><p>This ensures that wide gamut colors gracefully degrade on standard sRGB displays while taking full advantage of wide gamut displays when available. The mapping happens automatically - you don't need to do anything special.</p>
<p>For example, <b>oklch(0.7 0.4 25)</b> might be too saturated for sRGB but will be automatically adjusted to fit while preserving the perceived hue and lightness.</p> <h3>References</h3> <ul> <li>CSS Color Module Level 4 &lt;https://www.w3.org/TR/css-color-4/&gt;</li> <li>OKLCH Color Space &lt;https://bottosson.github.io/posts/oklab/&gt;</li>
</ul><h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>2026, Kovid Goyal</p>
