---
title: "foot.ini(5)"
name: "foot-ini"
section: "5"
letter: "f"
url: "/docs/linux/man/5-foot-ini/"
description: "foot.ini – configuration file for foot(1)"
---

<p>foot.ini – configuration file for <b>foot</b>(1)</p> <h2>DESCRIPTION</h2>
<p><b>foot</b> uses the standard <i>unix configuration format</i>, with section based key/value pairs. The default section is usually unnamed, i.e. not prefixed with a <i>[section]</i>. However it can also be explicitly named <i>[main]</i>, say if it needs to be reopened after any of the other sections.</p>
<p>foot will search for a configuration file in the following locations, in this order:</p>
 <ul> <li><b>XDG_CONFIG_HOME/foot/foot.ini</b> (defaulting to <b>$HOME/.config/foot/foot.ini</b> if unset)</li> <li><b>XDG_CONFIG_DIRS/foot/foot.ini</b> (defaulting to <b>/etc/xdg/foot/foot.ini</b> if unset)</li>
</ul> <p>An example configuration file containing all options with their default value commented out will usually be installed to <b>/etc/xdg/foot/foot.ini</b>.</p>
<p>Options are set using KEY=VALUE pairs:</p>

<p><b>[colors-dark]</b>
<br/>
<b>background=000000</b>
<br/>
<b>foreground=ffffff</b></p>
<p>Empty values (<b>KEY=</b>) are not supported. String options do allow the empty string to be set, but it must be quoted: <b>KEY=&quot;&quot;</b></p> <h2>SECTION: main</h2>
<p><b>shell</b></p>
<p>Executable to launch. Typically a shell. Default: <i>$SHELL</i> if set, otherwise the user's default shell (as specified in <i>/etc/passwd</i>). You can also pass arguments. For example <b>/bin/bash --norc</b>.</p>
<p><b>login-shell</b></p>
<p>Boolean. If enabled, the shell will be launched as a login shell, by prepending a '-' to argv[0]. Default: <i>no</i>.</p>
<p><b>term</b></p>
<p>Value to set the environment variable <b>TERM</b> to. Default: <i>foot</i></p>
<p><b>font</b>, <b>font-bold</b>, <b>font-italic</b>, <b>font-bold-italic</b></p>
<p>Comma separated list of fonts to use, in fontconfig format. That is, a font name followed by a list of colon-separated options. Most noteworthy is <b>:size=n</b> (or <b>:pixelsize=n</b>), which is used to set the font size. Note that the font size is also affected by the <b>dpi-aware</b> option.</p><p>Examples:</p> <ul> <li>Dina:weight=bold:slant=italic</li> <li>Courier New:size=12</li> <li>Fantasque Sans Mono:fontfeatures=ss01</li> <li>Iosevka:fontfeatures=cv01=1:fontfeatures=cv06=1</li> <li>Meslo LG S:size=12, Noto Color Emoji:size=12</li> <li>Courier New:pixelsize=8</li>
</ul> <p>Be aware that, depending on your setup, there may be global FontConfig options that overrides options set here. If an option appears to have no effect, ensure there is no global configuration file that sets the same option with <b>assign</b> or <b>assign_replace</b>; use one of the many <b>append</b> or possibly <b>prepend</b> modes.</p>
<p>For each option, the first font is the primary font. The remaining fonts are fallback fonts that will be used whenever a glyph cannot be found in the primary font.</p>
<p>The fallback fonts are searched in the order they appear. If a glyph cannot be found in any of the fallback fonts, the dynamic fallback list from fontconfig (for the primary font) is searched.</p>
<p><b>font-bold</b>, <b>font-italic</b> and <b>font-bold-italic</b> allow custom fonts to be used for bold/italic/bold+italic fonts. If left unconfigured, the bold/italic variants of the regular font(s) specified in <b>font</b> are used. <b>Note</b>: you <i>may</i> have to tweak the size(s) of the custom bold/italic fonts to match the regular font.</p>
<p>To disable bold and/or italic fonts, set e.g. <b>font-bold</b> to <i>exactly</i> the same value as <b>font</b>.</p>
<p><b></b>size<b></b> is in <i>points</i> (as defined by the FontConfig format). To set a <i>pixel</i> size, use <b></b>pixelsize<b></b> instead. Note that pixel sizes are unaffected by DPI aware rendering (see <b>dpi-aware</b>), but are affected by desktop scaling.</p>
<p>Default: <i>monospace:size=8</i> (<b>font</b>), <i>not set</i> (<b>font-bold</b>, <b>font-italic</b>, <b>font-bold-italic</b>).</p> <p><b>font-size-adjustment</b></p>
<p>Amount, in <i>points</i>, <i>pixels</i> or <i>percent</i>, to increment/decrement the font size when zooming in or out.</p><p>Examples:</p> <pre>font-size-adjustment=0.5   # Adjust by 0.5 points
font-size-adjustment=10px  # Adjust by 10 pixels
font-size-adjustment=7.5%  # Adjust by 7.5 percent</pre> <p>Default: <i>0.5</i></p> <p><b>include</b></p>
<p>Absolute path to configuration file to import.</p><p>The import file has its own section scope. I.e. the including configuration is still in the default section after the include, regardless of which section the included file ends in.</p>
 <ul> <li>The path must be an absolute path, or start with <b>~/</b>.</li> <li>Multiple include directives are allowed, but only one path per directive.</li> <li>Nested imports are allowed.</li>
</ul> <p>Default: <i>not set</i>.</p> <p><b>line-height</b></p>
<p>An absolute value, in <i>points</i>, that override line height from the font metrics.</p><p>You can specify a height in <i>pixels</i> by using the <b>px</b> suffix: e.g. <b>line-height=12px</b>.</p>
<p><b>Warning</b>: when changing the font size at runtime (i.e. zooming in or out), foot will change the line height by the same percentage. However, due to rounding, it is possible the line height will be &quot;too small&quot; for some font sizes, causing e.g. underscores to &quot;disappear&quot;.</p>
<p>See also: <b>vertical-letter-offset</b>.</p>
<p>Default: <i>not set</i>.</p> <p><b>letter-spacing</b></p>
<p>Spacing between letters, in <i>points</i>. A positive value will increase the cell size, and a negative value shrinks it.</p><p>You can specify a letter spacing in <i>pixels</i> by using the <b>px</b> suffix: e.g. <b>letter-spacing=2px</b>.</p>
<p>See also: <b>horizontal-letter-offset</b>.</p>
<p>Default: <i>0</i>.</p> <p><b>horizontal-letter-offset</b>, <b>vertical-letter-offset</b></p>
<p>Configure the horizontal and vertical offsets used when positioning glyphs within cells, in <i>points</i>, relative to the top left corner.</p><p>To specify an offset in <i>pixels</i>, append <b>px</b>: e.g. <b>horizontal-letter-offset=2px</b>.</p>
<p>Default: <i>0</i>.</p> <p><b>underline-offset</b></p>
<p>Use a custom offset for underlines. The offset is, by default, in <i>points</i> and relative to the font's baseline. A positive value positions the underline under the baseline, while a negative value positions it above the baseline.</p><p>To specify an offset in <i>pixels</i>, append <b>px</b>: <b>underline-offset=2px</b>.</p>
<p>If left unset (the default), the offset specified in the font is used, or estimated by foot if the font lacks underline positioning information.</p>
<p>Default: <i>unset</i>.</p> <p><b>underline-thickness</b></p>
<p>Use a custom thickness (height) for underlines. The thickness is, by default, in <i>points</i>.</p><p>To specify a thickness in <i>pixels</i>, append <b>px</b>: <b>underline-thickness=1px</b>.</p>
<p>If left unset (the default), the thickness specified in the font is used.</p>
<p>Default: <i>unset</i></p> <p><b>strikeout-thickness</b></p>
<p>Use a custom thickness (height) for strikeouts. The thickness is, by default, in <i>points</i>.</p><p>To specify a thickness in <i>pixels</i>, append <b>px</b>: <b>strikeout-thickness=1px</b>.</p>
<p>If left unset (the default), the thickness specified in the font is used.</p>
<p>Default: <i>unset</i></p> <p><b>gamma-correct-blending</b></p>
<p>Boolean. When enabled, foot will do gamma-correct blending in linear color space. This is how font glyphs are supposed to be rendered, but since nearly no applications or toolkits are doing it on Linux, the result may not look like you are used to.</p><p>Compared to the default (disabled), bright glyphs on a dark background will appear thicker, and dark glyphs on a light background will appear thinner.</p>
<p>FreeType can limit the effect of the latter, with a technique called stem darkening. It is only available for CFF fonts (OpenType, .otf) and disabled by default (in FreeType). You can enable it by setting the environment variable <b>FREETYPE_PROPERTIES=&quot;cff:no-stem-darkening=0&quot;</b> before starting foot.</p>
<p>Also be aware that many fonts have been developed on systems that do not do gamma-correct blending, and may therefore look thicker than intended when rendered with gamma-correct blending, since the font designer set the font weight based on incorrect rendering.</p>
<p>In order to represent colors faithfully, higher precision image buffers are required. By default, foot will use either 16-bit, or 10-bit color channels, depending on availability, when gamma-correct blending is enabled. However, the high precision buffers are slow; if you want to use gamma-correct blending, but prefer speed (throughput and input latency) over accurate colors, you can force 8-bit color channels by setting <b>tweak.surface-bit-depth=8-bit</b>.</p>
<p>Default: <i>no</i>.</p> <p><b>uppercase-regex-insert</b></p>
<p>Boolean. When enabled, inputting an uppercase hint character in <b>show-urls-copy</b> or <b>regex-copy</b> mode will insert the selected text into the prompt in addition to copying it to the clipboard.</p><p>Default: <i>yes</i></p> <p><b>box-drawings-uses-font-glyphs</b></p>
<p>Boolean. When disabled, foot generates box/line drawing characters itself. There are several advantages to doing this instead of using font glyphs:</p> <ul> <li>No antialiasing effects where e.g. line endpoints appear dimmed down, or blurred.</li> <li>Line- and box characters are guaranteed to span the entire cell, resulting in a gap-less appearance.</li> <li>No alignment issues, i.e. lines are centered when they should be.</li> <li>Many fonts lack some, or all, of the line- and box drawing characters, causing fallback fonts to be used, which results in out-of-place looking glyphs (for example, badly sized).</li>
</ul> <p>When enabled, box/line drawing characters are rendered using font glyphs. This may result in a more uniform look, in some use cases.</p>
<p>When disabled, foot will render the following Unicode codepoints by itself:</p>
 <ul> <li>U+02500 - U+0259F</li> <li>U+02800 - U+028FF</li> <li>U+1CD00 - U+1CDE5</li> <li>U+1Fb00 - U+1FB9B</li>
</ul> <p>Default: <i>no</i>.</p> <p><b>dpi-aware</b></p>
<p>Boolean.</p><p>When set to <b>yes</b>, fonts are sized using the monitor's DPI, making a font of a given size have the same physical size, regardless of monitor. In other words, if you drag a foot window between different monitors, the font size remains the same.</p>
<p>In this mode, the monitor's scaling factor is ignored; doubling the scaling factor will <b>not</b> double the font size.</p>
<p>When set to <b>no</b>, the monitor's DPI is ignored. The font is instead sized using the monitor's scaling factor; doubling the scaling factor <b>does</b> double the font size.</p>
<p>Note that this option typically does not work with bitmap fonts, which only contain a pre-defined set of sizes, and cannot be dynamically scaled. Whichever size (of the available ones) that best matches the DPI or scaling factor, will be used.</p>
<p>Also note that if the font size has been specified in pixels (<b>:pixelsize=</b><i>N</i>, instead of <b>:size=</b><i>N</i>), DPI scaling (<b>dpi-aware=yes</b>) will have no effect (the specified pixel size will be used as is). But, if the monitor's scaling factor is used to size the font (<b>dpi-aware=no</b>), the font's pixel size will be multiplied with the scaling factor.</p>
<p>Default: <i>no</i></p> <p><b>pad</b></p>
<p>Padding between border and glyphs, in pixels (subject to output scaling), in the form</p> <pre>_XxY_ [center | center-when-fullscreen | center-when-maximized-and-fullscreen]</pre>
<p>or</p>
<pre>RIGHTxTOPxLEFTxBOTTOM [center | center-when-fullscreen | center-when-maximized-and-fullscreen]</pre> 
<dl> 
<dt>•</dt> 
<dd>`<i>XxY</i>` adds <i>at least</i>: - X pixels on the left and right sides. - Y pixels on the top and bottom sides.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>`LEFTxTOPxRIGHTxBOTTOM` adds <b></b>at least<b></b>: - LEFT pixels to the left - TOP pixels to the top - RIGHT pixels to the right - BOTTOM pixels to the bottom</dd>
</dl>
<p>When no centering is specified, the grid content is anchored to the top left corner. I.e. if the window manager forces an odd window size on foot, the additional pixels will be added to the right and bottom sides.</p>
<p>If <b>center</b> is specified, the grid content is instead centered. This may cause &quot;jumpiness&quot; when resizing the window.</p>
<p>With <b>center-when-fullscreen</b> and <b>center-when-maximized-and-fullscreen</b>, the grid is anchored to the top left corner, unless the window is maximized, or fullscreened.</p>
<p>Default: <i>0x0</i> center-when-maximized-and-fullscreen.</p> <p><b>resize-delay-ms</b></p>

<p>Time, in milliseconds, of &quot;idle time&quot; before foot performs text reflow, and sends the new window dimensions to the client application while doing an interactive resize of a foot window. Idle time in this context is a period of time where the window size is not changing.</p><p>In other words, while you are fiddling with the window size, foot does not send the updated dimensions to the client. It also does a fast &quot;truncating&quot; resize of the grid, instead of actually reflowing the contents. Only when you pause the fiddling for <b>resize-delay-ms</b> milliseconds is the client updated, and the contents properly reflowed.</p>
<p>Emphasis is on <i>while</i> here; as soon as the interactive resize ends (i.e. when you let go of the window border), the final dimensions are sent to the client, without any delays.</p>
<p>Setting it to 0 disables the delay completely.</p>
<p>Default: <i>100</i>.</p> <p><b>resize-by-cells</b></p>
<p>Boolean.</p><p>When set to <b>yes</b>, the window size will be constrained to multiples of the cell size (plus any configured padding). When set to <b>no</b>, the window size will be unconstrained, and padding may be adjusted as necessary to accommodate window sizes that are not multiples of the cell size.</p>
<p>This option only applies to floating windows. Sizes of maximized, tiled or fullscreen windows will not be constrained to multiples of the cell size.</p>
<p>Default: <i>yes</i></p> <p><b>resize-keep-grid</b></p>
<p>Boolean.</p><p>When set to <b>yes</b>, the window size will be adjusted with changes in font size to preserve the dimensions of the text grid. When set to <b>no</b>, the window size will remain constant and the text grid will be adjusted as necessary to fit the window.</p>
<p>This option only applies to floating windows.</p>
<p>Default: <i>yes</i></p> <p><b>initial-color-theme</b></p>
<p>Selects which color theme to use, <b>dark</b>, or <b>light</b>.</p><p><b>dark</b> uses the colors defined in the <b>colors-dark</b> section, while <b>light</b> uses the colors from the <b>colors-light</b> section.</p>
<p>Use the <b>color-theme-switch-dark</b>, <b>color-theme-switch-light</b> and <b>color-theme-toggle</b> key bindings to switch between the two themes at runtime, or send SIGUSR1/SIGUSR2 to the foot process (see <b>foot</b>(1) for details).</p>
<p>Default: <i>dark</i></p> <p><b>initial-window-size-pixels</b></p>
<p>Initial window width and height in <i>pixels</i> (subject to output scaling), in the form <i>WIDTHxHEIGHT</i>. The height <i>includes</i> the titlebar when using CSDs. Mutually exclusive to <b>initial-window-size-chars</b>.</p><p>Note that this option may not work as expected if fractional scaling is being used, due to the fact that many compositors do not report the correct scaling factor until after a window has been mapped.</p>
<p>Default: <i>700x500</i>.</p> <p><b>initial-window-size-chars</b></p>
<p>Initial window width and height in <i>characters</i>, in the form <i>WIDTHxHEIGHT</i>. Mutually exclusive to <b>initial-window-size-pixels</b>.</p><p>Note that if you have a multi-monitor setup, with different scaling factors, there is a possibility the window size will not be set correctly. If that is the case, use <b>initial-window-size-pixels</b> instead.</p>
<p>And, just like <b>initial-window-size-pixels</b>, this option may not work as expected if fractional scaling is being used (see <b>initial-window-size-pixels</b> for details).</p>
<p>Default: <i>not set</i>.</p> <p><b>initial-window-mode</b></p>
<p>Initial window mode for each newly spawned window: <b>windowed</b>, <b>maximized</b> or <b>fullscreen</b>. Default: <i>windowed</i>.</p>
<p><b>title</b></p>
<p>Initial window title. Default: <i>foot</i>.</p>
<p><b>locked-title</b></p>
<p>Boolean. If enabled, applications are not allowed to change the title at run-time. Default: <i>no</i>.</p>
<p><b>app-id</b></p>
<p>Value to set the <b>app-id</b> property on the Wayland window to. The compositor can use this value to e.g. group multiple windows, or apply window management rules. Default: <i>foot</i> (normal mode), or <i>footclient</i> (server mode).</p>
<p><b>toplevel-tag</b></p>
<p>Value to set the <b>toplevel-tag</b> property on the Wayland window to. The compositor can use this value for session management, window rules etc. Default: <i>not set</i></p>
<p><b>bold-text-in-bright</b></p>
<p>Semi-boolean. When enabled, bold text is rendered in a brighter color (in addition to using a bold font). The color is brightened by blending it with white.</p><p>If set to <b>palette-based</b>, rather than a simple <b>yes|true</b>, colors matching one of the 8 regular palette colors will be brightened using the corresponding bright palette color. Other colors will not be brightened.</p>
<p>Default: <i>no</i>.</p> <p><b>word-delimiters</b></p>
<p>String of characters that act as word delimiters when selecting text. Note that whitespace characters are <i>always</i> word delimiters, regardless of this setting. Default: <i>,│`|:&quot;'()[]{}&lt;&gt;</i></p>
<p><b>selection-target</b></p>
<p>Clipboard target to automatically copy selected text to. One of <b>none</b>, <b>primary</b>, <b>clipboard</b> or <b>both</b>. Default: <i>primary</i>.</p>
<p><b>workers</b></p>
<p>Number of threads to use for rendering. Set to 0 to disable multithreading. Default: the number of available logical CPUs (including SMT). Note that this is not always the best value. In some cases, the number of physical <i>cores</i> is better.</p><p>In case you have a ridiculous amount of cores and/or threads, consider limiting the number of <b>workers</b>, since foot cannot parallelize more than the number of visible rows.</p> <p><b>utmp-helper</b></p>
<p>Path to utmp logging helper binary.</p><p>When starting foot, an utmp record is created by launching the helper binary with the following arguments:</p>
 <pre>add $WAYLAND_DISPLAY</pre> <p>When foot is closed, the utmp record is removed by launching the helper binary with the following arguments:</p>
 <pre>del</pre> <p>Set to <b>none</b> to disable utmp records. Default: <i>/usr/lib/aarch64-linux-gnu/utempter/utempter</i>.</p> <h2>SECTION: environment</h2>
<p>This section is used to define environment variables that will be set in the client application, in addition to the variables inherited from the terminal process itself.</p>
<p>The format is simply:</p>
<p><b>name</b>=<i>value</i></p>
<p>Note: do not set <b>TERM</b> here; use the <b>term</b> option in the main (default) section instead.</p> <h2>SECTION: security</h2>
<p><b>osc52</b></p>

<p>Whether OSC-52 (clipboard access) is enabled or disabled. One of <b>disabled</b>, <b>copy-enabled</b>, <b>paste-enabled</b> or <b>enabled</b>.</p><p>OSC-52 gives terminal application access to the host clipboard (i.e. the Wayland clipboard). This is normally not a security issue, since all applications can access the clipboard directly over the Wayland socket.</p>
<p>However, when SSH:ing into a remote system, or accessing a container etc, the terminal applications may be untrusted, and you might consider disabling the host clipboard access.</p>

<ul> <li><b>disabled</b>: disables all clipboard access</li> <li><b>copy-enabled</b>: applications can write to the clipboard, but not read from it.</li> <li><b>paste-enabled</b>: applications can read from the clipboard, but not write to it.</li> <li><b>enabled</b>: all applications have full access to the host clipboard. This is the default.</li>
</ul>
<p>Default: <i>enabled</i></p> <h2>SECTION: bell</h2>
<p><b>system</b></p>
<p>Boolean, when set to <i>yes</i>, ring the system bell. The bell is rung independent of whether the foot window has keyboard focus or not. Exact behavior is compositor dependent.</p><p>Default: <i>yes</i></p> <p><b>urgent</b></p>
<p>Boolean, when set to <i>yes</i>, foot will signal urgency to the compositor through the XDG activation protocol whenever <b>BEL</b> is received, and the window does NOT have keyboard focus.</p><p>If the compositor does not implement this protocol, the margins will be painted in red instead.</p>
<p>Applications can enable/disable this feature programmatically with the <b>CSI ? 1042 h</b> and <b>CSI ? 1042 l</b> escape sequences.</p>
<p>Default: <i>no</i></p> <p><b>notify</b></p>
<p>Boolean, when set to <i>yes</i>, foot will emit a desktop notification using the command specified in the <b>notify</b> option whenever <b>BEL</b> is received. By default, bell notifications are shown only when the window does <b>not</b> have keyboard focus. See <i>desktop-notifications.inhibit-when-focused</i>.</p><p>Default: <i>no</i></p> <p><b>visual</b></p>
<p>Boolean, when set to <i>yes</i>, foot will flash the terminal window. Default: <i>no</i></p>
<p><b>command</b></p>
<p>When set, foot will execute this command when <b>BEL</b> is received. Default: none</p>
<p><b>command-focused</b></p>
<p>Boolean, whether to run the command on <b>BEL</b> even while focused. Default: <i>no</i></p> <h2>SECTION: desktop-notifications</h2>
<p><b>command</b></p>
<p>Command to execute to display a notification.</p><p>Template arguments</p>
<p><i>${title}</i> and <i>${body}</i> will be replaced with the notification's actual <i>title</i> and <i>body</i> (message content).</p><p><i>${app-id}</i> is replaced with the value of the command line option <i>--app-id</i>, and defaults to <b>foot</b> (normal mode), or <b>footclient</b> (server mode).</p>
<p><i>${window-title}</i> is replaced with the current window title.</p>
<p><i>${icon}</i> is replaced by the icon specified in the notification request, or the empty string if no icon was specified. Can be used with e.g. notify-send's <b>--icon</b> option, or preferably, by setting the <b>image-path</b> hint (with e.g. notify-send's <b>--hint</b> option).</p>
<p><i>${category}</i> is replaced by the notification's category. Can be used together with e.g. notify-send's <b>--category</b> option.</p>
<p><i>${urgency}</i> is replaced with the notifications urgency; <b>low</b>, <b>normal</b> or <b>critical</b>. Can be used together with e.g. notify-send's <b>--urgency</b> option.</p>
<p><i>${expire-time}</i> is replaced with the notification specified notification timeout. Can be used together with e.g. notify-send's <b>--expire-time</b> option.</p>
<p><i>${replace-id}</i> is replaced by the notification daemon assigned ID that the notification replaces/updates. For this to work, foot needs to know the externally assigned IDs of previously emitted notifications, see the 'stdout' section below. Can be used together with e.g. notify-send's <b>--replace-id</b> option.</p>
<p><i>${muted}</i> is replaced by either <b>true</b> or <b>false</b>, depending on whether the notification has requested all notification sounds be muted. It is intended to set the <b>suppress-sound</b> hint (with e.g. notify-send's <b>--hint</b> option).</p>
<p><i>${sound-name}</i> is replaced by sound-name requested by the notification. This should be a name from the freedesktop sound naming specification, but this is not something that foot enforces. It is intended to set the <b>sound-name</b> hint (with e.g. notify-send's <b>--hint</b> option).</p>
<p><i>${action-argument}</i> will be expanded to the <b>command-action-argument</b> option, for each notification action. There will always be at least one action, the &quot;default&quot; action. Foot uses this to enable window focusing, and reporting notification activation to applications that requested such events.</p>
<p>Applications can also define their own custom notification actions. See the <b>command-action-argument</b> option for details.</p> <p>Ways to trigger notifications</p>
<p>Applications can trigger notifications in the following ways:</p>
<ul> <li>OSC 777: <b>\e]777;notify;&lt;title&gt;;&lt;body&gt;\e\\</b></li> <li>OSC 99: <b>\e]99;;&lt;title&gt;\e\\</b> (this is just a bare bones example; this protocol has lots of features, see https://sw.kovidgoyal.net/kitty/desktop-notifications)</li>
</ul>
<p>By default, notifications are <b>inhibited</b> if the foot window has keyboard focus. See <i>desktop-notifications.inhibit-when-focused</i>.</p> <p>Window activation (focusing)</p>
<p>Foot can focus the window when the notification is 'activated'. It can also send an event back to the client application, notifying it that the notification has been 'activated', This typically happens when the default action is invoked, and/or when the notification is clicked, but exact behavior depends on the notification daemon in use, and how it has been configured.</p><p>For this to work, foot needs to know when the notification was activated (as opposed to just dismissed), and it needs an XDG activation token.</p>
<p>There are two parts to handle this. First, the notification must define an action. For this purpose, foot will add a &quot;default&quot; action to the notification (see the <b>command-action-argument</b> option).</p>
<p>Second, foot needs to know when the notification is activated, and it needs to get hold of the XDG activation token.</p>
<p>Both are expected to be printed on stdout.</p>
<p>Foot expects the action name (not label) to be printed on a single line. No prefix, no postfix.</p>
<p>Foot expects the activation token to be printed on a single line, prefixed with <b>xdgtoken=</b>.</p>
<p>Example:</p>
<p>default
<br/>
xdgtoken=18179adf579a7a904ce73754964b1ec3</p>
<p>The expected format of stdout may change at any time. Please read the changelog when upgrading foot.</p>
<p><b>Note</b>: notify-send does not, out of the box, support reporting the XDG activation token in any way. This means window activation will not work by default.</p> <p>Stdout</p>
<p>Foot recognizes the following things from the notification helper's stdout:</p>
<ul> <li><i>id</i>: integer in base 10, daemon assigned notification ID</li> <li><b>id=</b><i>id</i>: same as plain <i>nnn</i>.</li> <li><b>default</b>: the 'default' action was triggered</li> <li><b>action=</b><i>default</i>: same as <i>default</i></li> <li><b>action=</b><i>n</i>: application custom action <i>n</i> triggered</li> <li><i>n</i>: integer in base 10, appearing after the ID; application custom action <i>n</i> triggered</li> <li><b>xdgtoken=</b><i>xyz</i>: XDG activation token.</li>
</ul>
<p>Example #1:</p>
<p>17
<br/>
action=default
<br/>
xdgtoken=95ebdfe56e4f47ddb5bba9d7dc3a2c35</p><p>Foot recognizes this as:</p>
<ul> <li>notification has the daemon assigned ID 17</li> <li>the user triggered the default action</li> <li>the notification sent an XDG activation token</li>
</ul> <p>Example #2:</p>
<p>17
<br/>
1</p><p>Foot recognizes this as:</p>
<ul> <li>notification has the daemon assigned ID 17</li> <li>the user triggered the first custom action, &quot;1&quot;</li>
</ul> <p>Example #3:</p>
<p>id=17
<br/>
1</p><p>Foot recognizes this as:</p>
<ul> <li>notification has the daemon assigned ID 17</li> <li>the user triggered the first custom action, &quot;1&quot;</li>
</ul> <p>Default: <i>notify-send</i> <br/> --wait <br/> --app-name ${app-id} <br/> --icon ${app-id} <br/> --category ${category} <br/> --urgency ${urgency} <br/> --expire-time ${expire-time} <br/> --hint STRING:image-path:${icon} <br/> --hint BOOLEAN:suppress-sound:${muted} <br/> --hint STRING:sound-name:${sound-name} <br/> --replace-id ${replace-id} <br/> ${action-argument} <br/> --print-id <br/> -- ${title} ${body}.</p> <p><b>command-action-argument</b></p>
<p>String to use with <b>command</b> to enable passing action/button names to the notification helper.</p><p>Foot will always configure a &quot;default&quot; action that can be used to &quot;activate&quot; the notification, which in turn can cause the foot window to be focused, or an escape to be sent to the terminal application (depending on how the application generated the notification).</p>
<p>Furthermore, the OSC-99 notifications protocol allows applications to define their own actions. Foot uses a combination of the <b>command</b> option, and the <b>command-action-argument</b> option to pass the names of the actions to the notification helper.</p>
<p>This option has the following template arguments:</p>

<ul> <li><i>${action-name}</i>: the name of the action; <b>default</b> for the default action configured by foot, and <i>n</i>, where <i>n</i> is an integer &gt;= 1, for application defined actions.</li> <li><i>${action-label}</i>: <b>Activate</b> for the default action, and a free-form string for application defined actions.</li>
</ul>
<p>For each notification action (remember, there will always be at least one), <b>command-action-argument</b> will be expanded with the action's name and label.</p>
<p>Then, <i>${action-argument}</i> is expanded in <b>command</b> to the full list of actions.</p>
<p>If <b>command-action-argument</b> is set to the empty string, no actions will be passed to <b>command</b>. That is, <i>${action-argument}</i> will be replaced with the empty string.</p>
<p>Example:</p>
<p><b>command-action-argument=--action ${action-name}=${action-label}</b> <br/> <b>command=notify-send ${action-argument} ...</b></p>
<p>Assume the application defined two custom actions: <b>OK</b> and <b>Cancel</b>.</p>
<p>Given the above, foot will execute:</p>

<p>notify-send
<br/>
--action default='Click to activate'
<br/>
--action 1=OK
<br/>
--action 2=Cancel
</p>
<p>Default: <i>--action ${action-name}=${action-label}</i></p> <p><b>close</b></p>
<p>Command to execute to close an existing notification.</p><p><i>${id}</i> is expanded to the ID of the notification that should be closed. For example:</p>

<p>fyi --close ${id}</p>
<p>Closing a notification is only supported by the Kitty Desktop Notification protocol, OSC-99.</p>
<p>If set to the empty string (the default), foot will instead try to close the notification by sending SIGINT to the notification helper process. For example, <b>notify-send --wait</b> (libnotify &gt;= 0.8.0) responds to SIGINT by closing the notification.</p>
<p>Default: <i>not set</i></p> <p><b>inhibit-when-focused</b></p>
<p>Boolean. If enabled, foot will not display notifications if the terminal window has keyboard focus.</p><p>Default: <i>yes</i></p> <h2>SECTION: scrollback</h2>
<p><b>lines</b></p>
<p>Number of scrollback lines. The maximum number of allocated lines will be this value plus the number of visible lines, rounded up to the nearest power of 2. Default: <i>1000</i>.</p>
<p><b>multiplier</b></p>
<p>Amount to multiply mouse scrolling with. It is a decimal number, i.e. fractions are allowed. Default: <i>3.0</i>.</p>
<p><b>indicator-position</b></p>
<p>Configures the style of the scrollback position indicator. One of <b>none</b>, <b>fixed</b> or <b>relative</b>. <b>none</b> disables the indicator completely. <b>fixed</b> always renders the indicator near the top of the window, and <b>relative</b> renders the indicator at the position corresponding to the current scrollback position. Default: <i>relative</i>.</p>
<p><b>indicator-format</b></p>
<p>Which format to use when displaying the scrollback position indicator. Either <i>percentage</i>, <i>line</i>, or a custom fixed string. This option is ignored if <b>indicator-position=none</b>. Default: <i>empty string</i>.</p> <h2>SECTION: url</h2>
<p>Note that you can also add custom regular expressions, see the 'regex' section.</p>
<p><b>launch</b></p>
<p>Command to execute when opening URLs. <i>${url}</i> will be replaced with the actual URL. Default: <i>xdg-open ${url}</i>.</p>
<p><b>osc8-underline</b></p>
<p>When to underline OSC-8 URLs. Possible values are <b>url-mode</b> and <b>always</b>.</p><p>When set to <b>url-mode</b>, OSC-8 URLs are only highlighted in URL mode, just like auto-detected URLs.</p>
<p>When set to <b>always</b>, OSC-8 URLs are always highlighted, regardless of their other attributes (bold, italic etc). Note that this does <i>not</i> make them clickable.</p>
<p>Default: <i>url-mode</i></p> <p><b>style</b></p>
<p>The underline style to use when rendering URL underlines. This applies to both OSC-8 underlines when <b>osc8-underline=always</b>, and all detected URLs in URL mode. One of <b>none</b>, <b>single</b>, <b>double</b>, <b>curly</b>, <b>dotted</b> or <b>dashed</b>.</p><p>Default: <i>dotted</i></p> <p><b>label-letters</b></p>
<p>String of characters to use when generating key sequences for URL jump labels.</p><p>If you change this option to include the letter <b>t</b>, you should also change the default <b>[url-bindings].toggle-url-visible</b> key binding to avoid a clash.</p>
<p>Default: <i>sadfjklewcmpgh</i>.</p> <p><b>regex</b></p>
<p>Regular expression to use when auto-detecting URLs. The format is &quot;POSIX-Extended Regular Expressions&quot;. Note that the first marked subexpression is used as the URL. In other words, if you want the whole regex match to be used as an URL, surround all of it with parenthesis: <b>(regex-pattern)</b>.</p><p>Default: <i>(((https?://|mailto:|ftp://|file:|ssh:|ssh://|git://|tel:|magnet:|ipfs://|ipns://|gemini://|gopher://|news:)|www.)([0-9a-zA-Z:/?#@!$&amp;*+,;=.~_%^-]+|([][&quot;0-9a-zA-Z:/?#@!$&amp;'*+,;=.~_%^-]*)|[[()&quot;0-9a-zA-Z:/?#@!$&amp;'*+,;=.~_%^-]*]|&quot;[][()0-9a-zA-Z:/?#@!$&amp;'*+,;=.~_%^-]*&quot;|'[][()0-9a-zA-Z:/?#@!$&amp;*+,;=.~_%^-]*')+([0-9a-zA-Z/#@$&amp;*+=~_%^-]|([][&quot;0-9a-zA-Z:/?#@!$&amp;'*+,;=.~_%^-]*)|[[()&quot;0-9a-zA-Z:/?#@!$&amp;'*+,;=.~_%^-]*]|&quot;[][()0-9a-zA-Z:/?#@!$&amp;'*+,;=.~_%^-]*&quot;|'[][()0-9a-zA-Z:/?#@!$&amp;*+,;=.~_%^-]*'))</i></p> <h2>SECTION: regex</h2>
<p>Similar to the 'url' mode, but with custom defined regular expressions (and launchers).</p>
<p>To use a custom defined regular expression, you also need to add a key binding for it. This is done in the <b>key-binding</b> section, see below for details. For example, a regex to detect hash digests (e.g. git commit hashes) could look like:</p>
 <pre>[regex:hashes]
regex=([a-fA-F0-9]{7,128})
launch=path-to-script-or-application ${match}
[key-bindings]
regex-launch=[hashes] Control+Shift+q
regex-copy=[hashes] Control+Mod1+Shift+q</pre> <p><b>launch</b></p>
<p>Command to execute when &quot;launching&quot; a regex match. <i>${match}</i> will be replaced with the actual URL. Default: <i>not set</i>.</p>
<p><b>regex</b></p>
<p>Regular expression to use when matching text. The format is &quot;POSIX-Extended Regular Expressions&quot;. Note that the first marked subexpression is used as the match. In other words, if you want the whole regex match to be used, surround all of it with parenthesis: <b>(regex-pattern)</b>.</p><p>Default: <i>not set</i>.</p> <h2>SECTION: cursor</h2>
<p>This section controls the cursor style and color. Note that applications can change these at runtime.</p>
<p><b>style</b></p>
<p>Configures the default cursor style, and is one of: <b>block</b>, <b>beam</b>, <b>underline</b> or <b>hollow</b>. Note that this can be overridden by applications. Default: <i>block</i>.</p>
<p><b>unfocused-style</b></p>
<p>Configures how the cursor is rendered when the terminal window is unfocused. Possible values are:</p>
<ul> <li>unchanged: render cursor in exactly the same way as when the window has focus.</li> <li>hollow: render a block cursor, but hollowed out.</li> <li>none: do not display any cursor at all.</li>
</ul> <p><b>blink</b></p>
<p>Boolean. Enables blinking cursor. Note that this can be overridden by applications. Related option: <b>blink-rate</b>. Default: <i>no</i>.</p>
<p><b>blink-rate</b></p>
<p>The rate at which the cursor blinks, when cursor blinking has been enabled. Expressed in milliseconds between each blink. Default: <i>500</i>.</p>
<p><b>beam-thickness</b></p>
<p>Thickness (width) of the beam styled cursor. The value is in points, and its exact value thus depends on the monitor's DPI. To instead specify a thickness in pixels, use the <b>px</b> suffix: e.g. <b>beam-thickness=2px</b>. Default: <i>1.5</i></p>
<p><b>underline-thickness</b></p>
<p>Thickness (height) of the underline styled cursor. The value is in points, and its exact value thus depends on the monitor's DPI.</p><p>To instead specify a thickness in pixels, use the <b>px</b> suffix: e.g. <b>underline-thickness=2px</b>.</p>
<p>Note that if left unset, the cursor's thickness will scale with the font size, while if set, the size is fixed.</p>
<p>Default: <i>font underline thickness</i>.</p> <h2>SECTION: mouse</h2>
<p><b>hide-when-typing</b></p>
<p>Boolean. When enabled, the mouse cursor is hidden while typing. Default: <i>no</i>.</p>
<p><b>alternate-scroll-mode</b></p>
<p>Boolean. This option controls the initial value for the <i>alternate</i> <i>scroll mode</i>. When this mode is enabled, mouse scroll events are translated to <i>up</i>/<i>down</i> key events when displaying the alternate screen.</p><p>This lets you scroll with the mouse in e.g. pagers (like <i>less</i>) without enabling native mouse support in them.</p>
<p>Alternate scrolling is <b>not</b> used if the application enables native mouse support.</p>
<p>This option can be modified by applications at run-time using the escape sequences <b>CSI ? 1007 h</b> (enable) and <b>CSI ? 1007 l</b> (disable).</p>
<p>Default: <i>yes</i>.</p> <h2>SECTION: touch</h2>
<p><b>long-press-delay</b></p>
<p>Number of milliseconds to distinguish between a short press and a long press on the touchscreen.</p><p>Default: <i>400</i>.</p> <h2>SECTION: colors-dark, colors-light</h2>
<p>These two sections controls the 16 ANSI colors, the default foreground and background colors, and the extended 256 color palette. Note that applications can change these at runtime.</p>
<p>The colors are in RRGGBB format (i.e. plain old 6-digit hex values, without prefix). That is, they do <b>not</b> have an alpha component. You can configure the background transparency with the <i>alpha</i> option.</p>
<p><b>colors-dark</b> is intended to define a dark color theme, and <b>colors-light</b> is intended to define a light color theme. You can switch between them using the <b>color-theme-switch-dark</b>, <b>color-theme-switch-light</b> and <b>color-theme-toggle</b> key bindings, or by sending SIGUSR1/SIGUSR2 to the foot process.</p>
<p>The default theme used is <b>colors-dark</b>, unless <b>initial-color-theme=light</b> has been set.</p>
<p><b>cursor</b></p>
<p>Two space separated RRGGBB values (i.e. plain old 6-digit hex values, without prefix) specifying the foreground (text) and background (cursor) colors for the cursor.</p><p>Example: <b>ff0000 00ff00</b> (green cursor, red text)</p>
<p>Default: the regular foreground and background colors, reversed.</p> <p><b>foreground</b></p>
<p>Default foreground color. This is the color used when no ANSI color is being used. Default: <i>839496</i>.</p>
<p><b>background</b></p>
<p>Default background color. This is the color used when no ANSI color is being used. Default: <i>002b36</i>.</p>
<p><b>regular0</b>, <b>regular1</b> <b>..</b> <b>regular7</b></p>
<p>The eight basic ANSI colors (Black, Red, Green, Yellow, Blue, Magenta, Cyan, White). Default: <i>242424</i>, <i>f62b5a</i>, <i>47b413</i>, <i>e3c401</i>, <i>24acd4</i>, <i>f2affd</i>, <i>13c299</i>, <i>e6e6e6</i> (starlight theme, V4).</p>
<p><b>bright0</b>, <b>bright1</b> <b>..</b> <b>bright7</b></p>
<p>The eight bright ANSI colors (Black, Red, Green, Yellow, Blue, Magenta, Cyan, White). Default: <i>616161</i>, <i>ff4d51</i>, <i>35d450</i>, <i>e9e836</i>, <i>5dc5f8</i>, <i>feabf2</i>, <i>24dfc4</i>, <i>ffffff</i> (starlight theme, V4).</p>
<p><b>dim0</b>, <b>dim1</b> <b>..</b> <b>dim7</b></p>
<p>Custom colors to use with dimmed colors. Dimmed colors do not have an entry in the color palette. Applications emit them by combining a color value, and a &quot;dim&quot; attribute.</p><p>By default, foot implements this by blending the current color with black or white, depending on what the <b>dim-blend-towards</b> option is set to . This is a generic approach that applies to both colors from the 256-color palette, as well as 24-bit RGB colors.</p>
<p>You can change this behavior by setting the <b>dimN</b> options. When set, foot will match the current color against the color palette, and if it matches one of the <b>regularN</b> colors, the corresponding <b>dimN</b> color will be used.</p>
<p>If instead the current color matches one of the <b>brightN</b> colors, the corresponding <b>regularN</b> color will be used.</p>
<p>If the current color does not match any known color, it is dimmed by blending with black (i.e. the same behavior as if the <b>dimN</b> options are unconfigured). 24-bit RGB colors will typically fall into this category.</p>
<p>Note that applications can change the <b>regularN</b> and <b>brightN</b> colors at runtime. However, they have no way of changing the <b>dimN</b> colors. If an application has changed the <b>regularN</b> colors, foot will still use the corresponding <b>dimN</b> color, as configured in foot.ini.</p>
<p>Default: <i>not set</i>.</p> <p><b>0</b> <b>..</b> <b>255</b></p>
<p>Arbitrary colors in the 256-color palette. Default: for <b>0</b> <b>..</b> <b>15</b>, see regular and bright defaults above; see https://en.wikipedia.org/wiki/ANSI_escape_code#8-bit for an explanation of the remainder.</p>
<p><b>sixel0</b> <b>..</b> <b>sixel15</b></p>
<p>The default sixel color palette. Default: <i>000000</i>, <i>3333cc</i>, <i>cc2121</i>, <i>33cc33</i>, <i>cc33cc</i>, <i>33cccc</i>, <i>cccc33</i>, <i>878787</i>, <i>424242</i>, <i>545499</i>, <i>994242</i>, <i>549954</i>, <i>995499</i>, <i>549999</i>, <i>999954</i>, <i>cccccc</i>.</p>
<p><b>alpha</b></p>
<p>Background translucency. A value in the range 0.0-1.0, where 0.0 means completely transparent, and 1.0 is opaque. Default: <i>1.0</i>.</p>
<p><b>alpha-mode</b></p>
<p>Specifies when <b>alpha</b> is applied. One of <b>default</b>, <b>matching</b> or <b>all</b>.</p><p><b>default</b> applies <b>alpha</b> to cells with the default background color, excluding cells with the same RGB value as the default background color.</p>
<p><b>matching</b> is the same as <b>default</b>, but also applies <b>alpha</b> to cells with the same RGB value as the default background color.</p>
<p><b>all</b> applies <b>alpha</b> to all cells, regardless of background color.</p>
<p>Default: <i>default</i></p> <p><b>blur</b></p>
<p>Boolean. When enabled, foot will blur the background (main window only, not CSDs etc), when it is transparent. This feature requires the compositor to implement the <i>ext-background-effect-v1</i> protocol (and specifically, the <i>blur</i> effect).</p><p>Default: <i>no</i></p> <p><b>dim-blend-towards</b></p>
<p>Which color to blend towards when &quot;auto&quot; dimming a color (see <b>dim0</b>..<b>dim7</b> above). One of <b>black</b> or <b>white</b>. Blending towards black makes the text darker, while blending towards white makes it whiter (but still dimmer than normal text).</p><p>Default: <i>black</i> (<b>colors-dark</b>), <i>white</i> (<b>colors-light</b>)</p> <p><b>selection-foreground</b>, <b>selection-background</b></p>
<p>Foreground (text) and background color to use in selected text. Default: <i>inverse foreground/background</i>.</p>
<p><b>jump-labels</b></p>
<p>Two color values specifying the foreground (text) and background colors to use when rendering jump labels in URL mode. Default: <i>regular0 regular3</i>.</p>
<p><b>scrollback-indicator</b></p>
<p>Two color values specifying the foreground (text) and background (indicator itself) colors for the scrollback indicator. Default: <i>regular0 bright4</i>.</p>
<p><b>search-box-no-match</b></p>
<p>Two color values specifying the foreground (text) and background colors for the scrollback search box, when there are no matches. Default: <i>regular0 regular1</i>.</p>
<p><b>search-box-match</b></p>
<p>Two color values specifying the foreground (text) and background colors for the scrollback search box, when the search box is either empty, or there are matches. Default: <i>regular0 regular3</i>.</p>
<p><b>urls</b></p>
<p>Color to use for the underline used to highlight URLs in URL mode. Default: <i>regular3</i>.</p>
<p><b>flash</b></p>
<p>Color to use for the terminal window flash. Default: <i>7f7f00</i>.</p>
<p><b>flash-alpha</b></p>
<p>Flash translucency. A value in the range 0.0-1.0, where 0.0 means completely transparent, and 1.0 is opaque. Default: <i>0.5</i>.</p> <h2>SECTION: csd</h2>
<p>This section controls the look of the <i>CSDs</i> (Client Side Decorations). Note that the default is to <b>not</b> use CSDs, but instead to use <i>SSDs</i> (Server Side Decorations) when the compositor supports it.</p>
<p>Note that unlike the colors defined in the <i>colors</i> section, the color values here are in AARRGGBB (i.e. plain old 8-digit hex values) format. I.e. they contain an alpha component - 00 means completely transparent, and ff fully opaque.</p>
<p>Examples:</p>

<ul> <li>ffffffff: white, fully opaque</li> <li>ff000000: black, fully opaque</li> <li>7fffffff: white, semi-transparent</li> <li>ff00ff00: green, fully opaque</li>
</ul>
<p><b>preferred</b></p>
<p>Which type of window decorations to prefer: <b>client</b> (CSD), <b>server</b> (SSD) or <b>none</b>.</p><p>Note that this is only a hint to the compositor. Depending on compositor support, and how it has been configured, it may instruct foot to use CSDs even though this option has been set to <b>server</b>, or render SSDs despite <b>client</b> or <b>none</b> being set.</p>
<p>Default: <i>server</i>.</p> <p><b>size</b></p>
<p>Height, in pixels (subject to output scaling), of the titlebar. Setting it to 0 will hide the titlebar, while still showing the border (if <b>border-width</b> is set to a non-zero value). Default: <i>26</i>.</p>
<p><b>color</b></p>
<p>Titlebar color. Default: use the default <i>foreground</i> color.</p>
<p><b>font</b></p>
<p>Font to use for the title bar. This is a list of fonts, similar to the main <b>font</b> option. Note that the font will be sized using the title bar size. That is, all <b>:size</b> and <b>:pixelsize</b> attributes will be ignored. Default: <i>primary font</i>.</p>
<p><b>hide-when-maximized</b></p>
<p>Boolean. When enabled, the CSD titlebar is hidden when the window is maximized. To completely disable the titlebar, set <b>size</b> to 0 instead. Default: <i>no</i>.</p>
<p><b>double-click-to-maximize</b></p>
<p>Boolean. When enabled, double-clicking the CSD titlebar will (un)maximize the window. Default: <i>yes</i>.</p>
<p><b>border-width</b></p>
<p>Width of the border, in pixels (subject to output scaling). Note that the border encompasses the entire window, including the title bar. Default: <i>0</i>.</p>
<p><b>border-color</b></p>
<p>Color of border. By default, the title bar color is used. If the title bar color has not been set, the default foreground color (from the color scheme) is used. Default: <i>titlebar color</i>.</p>
<p><b>button-width</b></p>
<p>Width, in pixels (subject to output scaling), of the minimize/maximize/close buttons. Default: <i>26</i>.</p>
<p><b>button-color</b></p>
<p>Foreground color on the minimize/maximize/close buttons and the titlebar text. Default: use the default <i>background</i> color.</p>
<p><b>button-minimize-color</b></p>
<p>Minimize button's background color. Default: use the default <i>regular4</i> color (blue).</p>
<p><b>button-maximize-color</b></p>
<p>Maximize button's background color. Default: use the default <i>regular2</i> color (green).</p>
<p><b>button-close-color</b></p>
<p>Close button's background color. Default: use the default <i>regular1</i> color (red).</p> <h2>SECTION: key-bindings</h2>
<p>This section lets you override the default key bindings.</p>
<p>The general format is <i>action=combo1...comboN</i>. That is, each action may have one or more key combinations, space separated. Each combination is in the form <i>mod1+mod2+key</i>. The names of the modifiers and the key <b>must</b> be valid XKB key names.</p>
<p>Note that if <b>Shift</b> is one of the modifiers, the <i>key</i> <b>must not</b> be in upper case. For example, <b>Control+Shift+V</b> will never trigger, but <b>Control+Shift+v</b> will.</p>
<p>The default key bindings all use &quot;real&quot; modifiers (<b>Mod1</b>, <b>Mod4</b> etc), but &quot;virtual&quot; modifiers (<b>Alt</b>, <b>Super</b> etc) are allowed.</p>
<p><b>xkbcli interactive-wayland</b> can be useful for finding keysym names.</p>
<p>When matching key presses to key bindings, foot uses a couple of different approaches.</p>
<p>As an example, let's say you press ctrl+shift+c (assume plain us ASCII layout). XKB will tell foot <b>Control+C</b> was pressed. Note the lack of the shift modifier, and the upper case 'C'. Internally, this is called the &quot;translated&quot; form.</p>
<p>The &quot;untranslated&quot; form (<b>Control+Shift+c</b>) is derived from the translated form, and is what foot tries to match first.</p>
<p>If no &quot;untranslated&quot; key bindings can be found, foot proceeds to checking the &quot;translated&quot; variant.</p>
<p>This means you can use either form in your foot configuration, and that <b>Control+Shift+c</b> (and similar) has higher priority than <b>Control+C</b>. Also note that while foot normally detects when the same combination is assigned to multiple actions, it will not detect <b>Control+C</b> vs. <b>Control+Shift+c</b> collisions. Call it a known bug...</p>
<p>Finally, foot tries to match the raw key code. Here, the primary layout is queried for all key codes that generate a particular XKB symbol, and the pressed key's code is matched against this. For example, if you use the layouts <b>&quot;us,de(neo)&quot;</b>, the 'r' key generates the symbol 'c' in the neo layout. I.e. to get a 'c', you press 'r'. The match logic described above will only match 'c' key bindings (e.g. <b>Control+Shift+c</b>). The raw mode however, will match 'r' key bindings (e.g. <b>Control+Shift+r</b>). This is useful for non-latin layouts, where you would otherwise have to customize all key bindings.</p>
<p>A key combination can only be mapped to <b>one</b> action. Let's say you want to bind <b>Control+Shift+R</b> to <b>fullscreen</b>. Since this is the default shortcut for <b>search-start</b>, you first need to unmap the default binding. This can be done by setting <i>action=none</i>; e.g. <b>search-start=none</b>.</p>
<p><b>noop</b></p>
<p>All key combinations listed here will not be sent to the application. Default: <i>none</i>.</p>
<p><b>scrollback-up-page</b></p>
<p>Scrolls up/back one page in history. Default: <i>Shift+Page_Up</i> <i>Shift+KP_Page_Up</i>.</p>
<p><b>scrollback-up-half-page</b></p>
<p>Scrolls up/back half of a page in history. Default: <i>none</i>.</p>
<p><b>scrollback-up-line</b></p>
<p>Scrolls up/back a single line in history. Default: <i>none</i>.</p>
<p><b>scrollback-down-page</b></p>
<p>Scroll down/forward one page in history. Default: <i>Shift+Page_Down Shift+KP_Page_Down</i>.</p>
<p><b>scrollback-down-half-page</b></p>
<p>Scroll down/forward half of a page in history. Default: <i>none</i>.</p>
<p><b>scrollback-down-line</b></p>
<p>Scroll down/forward a single line in history. Default: <i>none</i>.</p>
<p><b>scrollback-home</b></p>
<p>Scroll to the beginning of the scrollback. Default: <i>none</i>.</p>
<p><b>scrollback-end</b></p>
<p>Scroll to the end (bottom) of the scrollback. Default: <i>none</i>.</p>
<p><b>clipboard-copy</b></p>
<p>Copies the current selection into the <i>clipboard</i>. Default: <i>Control+Shift+c</i> <i>XF86Copy</i>.</p>
<p><b>clipboard-paste</b></p>
<p>Pastes from the <i>clipboard</i>. Default: <i>Control+Shift+v</i> <i>XF86Paste</i>.</p>
<p><b>primary-paste</b></p>
<p>Pastes from the <i>primary selection</i>. Default: <i>Shift+Insert</i> (also defined in <b>mouse-bindings</b>).</p>
<p><b>search-start</b></p>
<p>Starts a scrollback/history search. Default: <i>Control+Shift+r</i>.</p>
<p><b>font-increase</b></p>
<p>Increases the font size by 0.5pt. Default: <i>Control+plus</i> <i>Control+equal Control+KP_Add</i> (also defined in <b>mouse-bindings</b>).</p>
<p><b>font-decrease</b></p>
<p>Decreases the font size by 0.5pt. Default: <i>Control+minus</i> <i>Control+KP_Subtract</i> (also defined in <b>mouse-bindings</b>).</p>
<p><b>font-reset</b></p>
<p>Resets the font size to the default. Default: <i>Control+0 Control+KP_0</i>.</p>
<p><b>spawn-terminal</b></p>
<p>Spawns a new terminal. If the shell has been configured to emit the OSC 7 escape sequence, the new terminal will start in the current working directory. Default: <i>Control+Shift+n</i>.</p>
<p><b>minimize</b></p>
<p>Minimizes the window. Default: <i>none</i>.</p>
<p><b>maximize</b></p>
<p>Toggle the maximized state. Default: <i>none</i>.</p>
<p><b>fullscreen</b></p>
<p>Toggles the fullscreen state. Default: <i>none</i>.</p>
<p><b>pipe-visible</b>, <b>pipe-scrollback</b>, <b>pipe-selected</b>, <b>pipe-command-output</b></p>
<p>Pipes the currently visible text, the entire scrollback, the currently selected text, or the last command's output to an external tool. The syntax for this option is a bit special; the first part of the value is the command to execute enclosed in &quot;[]&quot;, followed by the binding(s).</p><p>You can configure multiple pipes as long as the command strings are different and the key bindings are unique.</p>
<p>Note that the command is <b>not</b> automatically run inside a shell; use <b>sh -c &quot;command line&quot;</b> if you need that.</p>
<p>Example #1:</p>
<p># Extract currently visible URLs, let user choose one (via fuzzel), then launch firefox with the selected URL
<br/>
<b>pipe-visible=[sh -c &quot;xurls | uniq | tac | fuzzel | xargs -r firefox&quot;] Control+Print</b></p>
<p>Example #2:</p>
<p># Open scrollback contents in Emacs running in a new foot instance
<br/>
<b>pipe-scrollback=[sh -c &quot;f=$(mktemp) &amp;&amp; cat - &gt; $f &amp;&amp; foot emacsclient -t $f; rm $f&quot;] Control+Shift+Print</b></p>
<p>Default: <i>none</i></p> <p><b>show-urls-launch</b></p>
<p>Enter URL mode, where all currently visible URLs are tagged with a jump label with a key sequence that will open the URL (and exit URL mode). Default: <i>Control+Shift+o</i>.</p>
<p><b>show-urls-persistent</b></p>
<p>Similar to <b>show-urls-launch</b>, but does not automatically exit URL mode after activating an URL. Default: <i>none</i>.</p>
<p><b>show-urls-copy</b></p>
<p>Enter URL mode, where all currently visible URLs are tagged with a jump label with a key sequence that will place the URL in the clipboard. If the hint is completed with an uppercase character, the match will also be pasted. Default: <i>none</i>.</p>
<p><b>regex-launch</b></p>
<p>Enter regex mode. This works exactly the same as URL mode; all regex matches are tagged with a jump label with a key sequence that will &quot;launch&quot; to match (and exit regex mode).</p><p>The name of the regex section must be specified in the key binding:</p>
 <pre>[regex:hashes]
regex=([a-fA-F0-9]{7,128})
launch=path-to-script-or-application ${match}
[key-bindings]
regex-launch=[hashes] Control+Shift+q
regex-copy=[hashes] Control+Mod1+Shift+q</pre> <p>Default: <i>none</i>.</p> <p><b>regex-copy</b></p>
<p>Same as <b>regex-launch</b>, but the match is placed in the clipboard, instead of &quot;launched&quot;, upon activation. If the hint is completed with an uppercase character, the match will also be pasted. Default: <i>none</i>.</p>
<p><b>prompt-prev</b></p>
<p>Jump to the previous, currently not visible, prompt (requires shell integration, see <b>foot</b>(1)). Default: <i>Control+Shift+z</i>.</p>
<p><b>prompt-next</b></p>
<p>Jump to the next prompt (requires shell integration, see <b>foot</b>(1)). Default: <i>Control+Shift+x</i>.</p>
<p><b>unicode-input</b></p>
<p>Input a Unicode character by typing its codepoint in hexadecimal, followed by <b>Enter</b> or <b>Space</b>.</p><p>For example, to input the character <i>ö</i> (LATIN SMALL LETTER O WITH DIAERESIS, Unicode codepoint 0xf6), you would first activate this key binding, then type: <b>f</b>, <b>6</b>, <b>Enter</b>.</p>
<p>Another example: to input 😍 (SMILING FACE WITH HEART-SHAPED EYES, Unicode codepoint 0x1f60d), activate this key binding, then type: <b>1</b>, <b>f</b>, <b>6</b>, <b>0</b>, <b>d</b>, <b>Enter</b>.</p>
<p>Recognized key bindings in Unicode input mode:</p>

<ul> <li>Enter, Space: commit the Unicode character, then exit this mode.</li> <li>Escape, q, Ctrl+c, Ctrl+d, Ctrl+g: abort input, then exit this mode.</li> <li>0-9, a-f: append next digit to the Unicode's codepoint.</li> <li>Backspace: undo the last digit.</li>
</ul>
<p>Note that there is no visual feedback while in this mode. This is by design; foot's Unicode input mode is considered to be a fallback. The preferred way of entering Unicode characters, emojis etc is by using an IME.</p>
<p>Default: <i>Control+Shift+u</i>.</p> <p><b>color-theme-switch-dark</b>, <b>color-theme-switch-light</b>, <b>color-theme-toggle</b></p>
<p>Switch between the dark color theme (defined in the <b>colors-dark</b> section), and the light color theme (defined in the <b>colors-light</b> section).</p><p><b>color-theme-switch-dark</b> applies the dark color theme regardless of which color theme is currently active.</p>
<p><b>color-theme-switch-light</b> applies the light color theme regardless of which color theme is currently active.</p>
<p><b>color-theme-toggle</b> toggles between the primary and alternative color themes.</p>
<p>Note: you can also send SIGUSR1/SIGUSR2 to the foot process to change the theme (see <b>foot</b>(1) for details.)</p>
<p>Default: <i>none</i></p> <p><b>quit</b></p>
<p>Quit foot. Default: <i>none</i>.</p> <h2>SECTION: search-bindings</h2>
<p>This section lets you override the default key bindings used in scrollback search mode. The syntax is exactly the same as the regular <b></b>key-bindings<b></b>.</p>
<p><b>cancel</b></p>
<p>Aborts the search. The viewport is restored and the <i>primary</i> <i>selection</i> is <b></b>not<b></b> updated. Default: <i>Control+g Control+c</i> <i>Escape</i>.</p>
<p><b>commit</b></p>
<p>Exit search mode and copy current selection into the <i>primary</i> <i>selection</i>. Viewport is <b></b>not<b></b> restored. To copy the selection to the regular <i>clipboard</i>, use <b>Control+Shift+c</b>. Default: <i>Return</i> <i>KP_Enter</i>.</p>
<p><b>find-prev</b></p>
<p>Search <b></b>backwards<b></b> in the scrollback history for the next match. Default: <i>Control+r</i>.</p>
<p><b>find-next</b></p>
<p>Searches <b></b>forwards<b></b> in the scrollback history for the next match. Default: <i>Control+s</i>.</p>
<p><b>cursor-left</b></p>
<p>Moves the cursor in the search box one <b></b>character<b></b> to the left. Default: <i>Left Control+b</i>.</p>
<p><b>cursor-left-word</b></p>
<p>Moves the cursor in the search box one <b></b>word<b></b> to the left. Default: <i>Control+Left Mod1+b</i>.</p>
<p><b>cursor-right</b></p>
<p>Moves the cursor in the search box one <b></b>character<b></b> to the right. Default: <i>Right Control+f</i>.</p>
<p><b>cursor-right-word</b></p>
<p>Moves the cursor in the search box one <b></b>word<b></b> to the right. Default: <i>Control+Right Mod1+f</i>.</p>
<p><b>cursor-home</b></p>
<p>Moves the cursor in the search box to the beginning of the input. Default: <i>Home Control+a</i>.</p>
<p><b>cursor-end</b></p>
<p>Moves the cursor in the search box to the end of the input. Default: <i>End Control+e</i>.</p>
<p><b>delete-prev</b></p>
<p>Deletes the <b></b>character before<b></b> the cursor. Default: <i>BackSpace</i>.</p>
<p><b>delete-prev-word</b></p>
<p>Deletes the <b></b>word before<b></b> the cursor. Default: <i>Mod1+BackSpace</i> <i>Control+BackSpace</i>.</p>
<p><b>delete-next</b></p>
<p>Deletes the <b></b>character after<b></b> the cursor. Default: <i>Delete</i>.</p>
<p><b>delete-next-word</b></p>
<p>Deletes the <b></b>word after<b></b> the cursor. Default: <i>Mod1+d</i> <i>Control+Delete</i>.</p>
<p><b>delete-to-start</b></p>
<p>Deletes search input before the cursor. Default: <i>Ctrl+u</i>.</p>
<p><b>delete-to-end</b></p>
<p>Deletes search input after the cursor. Default: <i>Ctrl+k</i>.</p>
<p><b>extend-char</b></p>
<p>Extend current selection to the right, by one character. Default: <i>Shift+Right</i>.</p>
<p><b>extend-to-word-boundary</b></p>
<p>Extend current selection to the right, to the next word boundary. Default: <i>Control+w Control+Shift+Right</i>.</p>
<p><b>extend-to-next-whitespace</b></p>
<p>Extend the current selection to the right, to the next whitespace. Default: <i>Control+Shift+w</i>.</p>
<p><b>extend-line-down</b></p>
<p>Extend current selection down one line. Default: <i>Shift+Down</i>.</p>
<p><b>extend-backward-char</b></p>
<p>Extend current selection to the left, by one character. Default: <i>Shift+Left</i>.</p>
<p><b>extend-backward-to-word-boundary</b></p>
<p>Extend current selection to the left, to the next word boundary. Default: <i>Control+Shift+Left</i>.</p>
<p><b>extend-backward-to-next-whitespace</b></p>
<p>Extend the current selection to the left, to the next whitespace. Default: <i>none</i>.</p>
<p><b>extend-line-up</b></p>
<p>Extend current selection up one line. Default: <i>Shift+Up</i>.</p>
<p><b>clipboard-paste</b></p>
<p>Paste from the <i>clipboard</i> into the search buffer. Default: <i>Control+v Control+y Control+Shift+v XF86Paste</i>.</p>
<p><b>primary-paste</b></p>
<p>Paste from the <i>primary selection</i> into the search buffer. Default: <i>Shift+Insert</i>.</p>
<p><b>unicode-input</b></p>
<p>Unicode input mode. See <i>key-bindings.unicode-input</i> for details. Default: <i>none</i>.</p>
<p><b>scrollback-up-page</b></p>
<p>Scrolls up/back one page in history. Default: <i>Shift+Page_Up</i> <i>Shift+KP_Page_Up</i>.</p>
<p><b>scrollback-up-half-page</b></p>
<p>Scrolls up/back half of a page in history. Default: <i>none</i>.</p>
<p><b>scrollback-up-line</b></p>
<p>Scrolls up/back a single line in history. Default: <i>none</i>.</p>
<p><b>scrollback-down-page</b></p>
<p>Scroll down/forward one page in history. Default: <i>Shift+Page_Down Shift+KP_Page_Down</i>.</p>
<p><b>scrollback-down-half-page</b></p>
<p>Scroll down/forward half of a page in history. Default: <i>none</i>.</p>
<p><b>scrollback-down-line</b></p>
<p>Scroll down/forward a single line in history. Default: <i>none</i>.</p>
<p><b>scrollback-home</b></p>
<p>Scroll to the beginning of the scrollback. Default: <i>none</i>.</p>
<p><b>scrollback-end</b></p>
<p>Scroll to the end (bottom) of the scrollback. Default: <i>none</i>.</p> <h2>SECTION: url-bindings</h2>
<p>This section lets you override the default key bindings used in URL mode. The syntax is exactly the same as the regular <b></b>key-bindings<b></b>.</p>
<p>Be careful; do not use single-letter keys that are also used in <b>[url].label-letters</b>, as doing so will make some URLs inaccessible.</p>
<p><b>cancel</b></p>
<p>Exits URL mode without opening a URL. Default: <i>Control+g</i> <i>Control+c Control+d Escape</i>.</p>
<p><b>toggle-url-visible</b></p>
<p>By default, the jump label only shows the key sequence required to activate it. This is fine as long as the URL is visible in the original text.</p><p>But with e.g. OSC-8 URLs (the terminal version of HTML anchors, i.e. &quot;links&quot;), the text on the screen can be something completely different than the URL.</p>
<p>This action toggles between showing and hiding the URL on the jump label.</p>
<p>Default: <i>t</i>.</p> <h2>SECTION: text-bindings</h2>
<p>This section lets you remap key combinations to custom escape sequences.</p>
<p>The format is <i>text=combo1...comboN</i>. That is, the string to emit may have one or more key combinations, space separated. Each combination is in the form <i>mod1+mod2+key</i>. The names of the modifiers and the key <b>must</b> be valid XKB key names.</p>
<p>The text string specifies the characters, or bytes, to emit when the associated key combination(s) are pressed. There are two ways to specify a character:</p>

<ul> <li>Normal, printable characters are written as-is: <b>abcdef</b>.</li> <li>Bytes (e.g. ESC) are written as two-digit hexadecimal numbers, with a <b>\x</b> prefix: <b>\x1b</b>.</li>
</ul>
<p>Example: you would like to remap <i>Super+k</i> to the <i>Up</i> key.</p>
<p>The escape sequence for the Up key is <i>ESC [ A</i> (without the spaces). Thus, we need to specify this in foot.ini (<b>Mod4</b> is the XKB name for the Super/logo key):</p>
<p><b>\x1b[A = Mod4+k</b></p>
<p>Another example: to remap <i>Super+c</i> to <i>Control+c</i>:</p>
<p><b>\x03 = Mod4+c</b></p> <h2>SECTION: mouse-bindings</h2>
<p>This section lets you override the default mouse bindings.</p>
<p>The general format is <i>action=combo1...comboN</i>. That is, each action may have one or more key combinations, space separated. Each combination is in the form <i>mod1+mod2+BTN_&lt;name&gt;[-COUNT]</i>. The names of the modifiers <b>must</b> be valid XKB key names, and the button name <b>must</b> be a valid libinput name. You can find the button names using <b>libinput debug-events</b>.</p>
<p>The trailing <b>COUNT</b> (number of times the button has to be clicked) is optional and specifies the click count required to trigger the binding. The default if <b>COUNT</b> is omitted is <i>1</i>.</p>
<p>To map wheel events (i.e. scrolling), use the button names <b>BTN_WHEEL_BACK</b> (up) and <b>BTN_WHEEL_FORWARD</b> (down). Note that these events never generate a <b>COUNT</b> larger than 1. That is, <b>BTN_WHEEL_BACK+2</b>, for example, will never trigger.</p>
<p>Foot also recognizes tiltable wheels; to map these, use <b>BTN_WHEEL_LEFT</b> and <b>BTN_WHEEL_RIGHT</b>.</p>
<p>A modifier+button combination can only be mapped to <b>one</b> action. Let's say you want to bind <b>BTN_MIDDLE</b> to <b>fullscreen</b>. Since <b>BTN_MIDDLE</b> is the default binding for <b>primary-paste</b>, you first need to unmap the default binding. This can be done by setting <i>action=none</i>; e.g. <b>primary-paste=none</b>.</p>
<p><b>selection-override-modifiers</b></p>
<p>The modifiers set in this set (which may be set to any combination of modifiers, e.g. <i>mod1+mod2+mod3</i>, as well as <i>none</i>) are used to enable selecting text with the mouse irrespective of whether a client application currently has the mouse grabbed. These modifiers cannot be used as modifiers in mouse bindings. Because the order of bindings is significant, it is best to set this prior to any other mouse bindings that might use modifiers in the default set. Default: <i>Shift</i></p>
<p>The actions to which mouse combos can be bound are listed below. All actions listed under <b>key-bindings</b> can be used here as well.</p>
<p><b>scrollback-up-mouse</b></p>
<p>Normal screen: scrolls up the contents.</p><p>Alt screen: send fake <i>KeyUP</i> events to the client application, if alternate scroll mode is enabled.</p>
<p>Default: <i>BTN_WHEEL_BACK</i></p> <p><b>scrollback-down-mouse</b></p>
<p>Normal screen: scrolls down the contents.</p><p>Alt screen: send fake <i>KeyDOWN</i> events to the client application, if alternate scroll mode is enabled.</p>
<p>Default: <i>BTN_WHEEL_FORWARD</i></p> <p><b>select-begin</b></p>
<p>Begin an interactive selection. The selection is finalized, and copied to the <i>primary selection</i>, when the button is released. Default: <i>BTN_LEFT</i>.</p>
<p><b>select-begin-block</b></p>
<p>Begin an interactive block selection. The selection is finalized, and copied to the <i>primary selection</i>, when the button is released. Default: <i>Control+BTN_LEFT</i>.</p>
<p><b>select-word</b></p>
<p>Begin an interactive word-wise selection, where words are separated by whitespace and all characters defined by the <b>word-delimiters</b> option. The selection is finalized, and copied to the <i>primary selection</i>, when the button is released. Default: <i>BTN_LEFT-2</i>.</p>
<p><b>select-word-whitespace</b></p>
<p>Same as <b>select-word</b>, but the characters in the <b>word-delimiters</b> option are ignored. I.e only whitespace characters act as delimiters. The selection is finalized, and copied to the <i>primary</i> <i>selection</i>, when the button is released. Default: <i>Control+BTN_LEFT-2</i>.</p>
<p><b>select-quote</b></p>
<p>Begin an interactive &quot;quote&quot; selection. This is similar to <b>select-word</b>, except an entire quote is selected (that is, everything inside the quote, excluding the quote characters). Recognized quote characters are: <b>&quot;</b> and <b>'</b>.</p><p>If a complete quote cannot be found on the current logical row (only one quote character, or none are found), the entire row is selected.</p>
<p>The selection is finalized, and copied to the <i>primary selection</i>, when the button is released.</p>
<p>After the initial selection has been made, it behaves like a normal word, or row selection, depending on whether a quote was found or not. This affects what happens when, for example, extending the selection.</p>
<p>Notes:</p>
<ul> <li>Escaped quote characters are not supported (<b>&quot;foo \&quot;bar&quot;</b> will match <b>'foo \'</b>, not <b>'foo &quot;bar'</b>).</li> <li>Foot does not try to handle mismatched quote characters; they will simply not match.</li> <li>Nested quotes (using different quote characters) are supported.</li>
</ul>
<p>Default: <i>BTN_LEFT-3</i>.</p> <p><b>select-row</b></p>
<p>Begin an interactive row-wise selection. The selection is finalized, and copied to the <i>primary selection</i>, when the button is released. Default: <i>BTN_LEFT-4</i>.</p>
<p><b>select-extend</b></p>
<p>Interactively extend an existing selection, using the original selection mode (normal, block, word-wise or row-wise). The selection is finalized, and copied to the <i>primary selection</i>, when the button is released. Default: <i>BTN_RIGHT</i>.</p>
<p><b>select-extend-character-wise</b></p>
<p>Same as <b>select-extend</b>, but forces the selection mode to <i>normal</i> (i.e. character wise). Note that this causes subsequent <b>select-extend</b> operations to be character wise. This action is ignored for block selections. Default: <i>Control+BTN_RIGHT</i>.</p>
<p><b>primary-paste</b></p>
<p>Pastes from the <i>primary selection</i>. Default: <i>BTN_MIDDLE</i>.</p>
<p><b>font-increase</b></p>
<p>Increases the font size by 0.5pt. Default: <i>Control+BTN_WHEEL_BACK</i> (also defined in <b>key-bindings</b>).</p>
<p><b>font-decrease</b></p>
<p>Decreases the font size by 0.5pt. Default: <i>Control+BTN_WHEEL_FORWARD</i> (also defined in <b>key-bindings</b>).</p> <h2>TWEAK</h2>
<p>This section is for advanced users and describes configuration options that can be used to tweak foot's low-level behavior.</p>
<p>These options are <b>not</b> included in the example configuration. You should not change these unless you understand what they do.</p>
<p>Note that these options may change, or be removed at any time, without prior notice.</p>
<p>When reporting bugs, please mention if, and to what, you have changed any of these options.</p>
<p><b>scaling-filter</b></p>
<p>Overrides the default scaling filter used when down-scaling bitmap fonts (e.g. emoji fonts). Possible values are <b>none</b>, <b>nearest</b>, <b>bilinear</b>, <b>impulse</b>, <b>box</b>, <b>linear</b>, <b>cubic</b>, <b>gaussian</b>, <b>lanczos2</b>, <b>lanczos3</b> or <b>lanczos3-stretched</b>.</p><p>Default: <i>lanczos3</i>.</p> <p><b>overflowing-glyphs</b></p>
<p>Boolean. When enabled, glyphs wider than their cell(s) are allowed to render into one additional neighbouring cell.</p><p>One use case for this are fonts with wide italic characters that &quot;bend&quot; into the next cell. Without this option, such glyphs will appear &quot;cut off&quot;.</p>
<p>Another use case are fonts with &quot;icon&quot; characters in the Unicode private usage area, e.g. Nerd Fonts, or Powerline Fonts and legacy emoji characters like <b>WHITE FROWNING FACE</b>.</p>
<p>Note: might impact performance depending on the font used. Especially small font sizes can cause many overflowing glyphs because of subpixel rendering.</p>
<p>Default: <i>yes</i>.</p> <p><b>render-timer</b></p>
<p>Enables a frame rendering timer, that prints the time it takes to render each frame, in microseconds, either on-screen, to stderr, or both. Valid values are <b>none</b>, <b>osd</b>, <b>log</b> and <b>both</b>. Default: <i>none</i>.</p>
<p><b>box-drawing-base-thickness</b></p>
<p>Line thickness to use for <b>LIGHT</b> box drawing line characters, in points. This value is converted to pixels using the monitor's DPI, and then multiplied with the cell size. The end result is that a larger font (and thus larger cells) result in thicker lines. Default: <i>0.04</i>.</p>
<p><b>box-drawing-solid-shades</b></p>
<p>Boolean. When enabled, box drawing &quot;shades&quot; (e.g. LIGHT SHADE, MEDIUM SHADE and DARK SHADE) are rendered as solid blocks using a darker variant of the current foreground color.</p><p>When disabled, they are instead rendered as checker box pattern, using the current foreground color as is.</p>
<p>Default: <i>yes</i>.</p> <p><b>delayed-render-lower</b>, <b>delayed-render-upper</b></p>
<p>These two values control the timeouts (in nanoseconds) that are used to mitigate screen flicker caused by clients writing large, non-atomic screen updates.</p><p>If a client splits up a screen update over multiple <b><a href="/docs/linux/man/3-write/">write</a></b>(3) calls, we may end up rendering an intermediate frame, quickly followed by another frame with the final screen content. For example, the client may erase part of the screen (or scroll) in one write, and then write new content in one or more subsequent writes. Rendering the frame when the screen has been erased, but not yet filled with new content will be perceived as screen flicker.</p>
<p>The <b>real</b> solution to this is <i>Application Synchronized Updates</i> (https://gitlab.freedesktop.org/terminal-wg/specifications/-/merge_requests/2).</p>
<p>The problem with this is twofold - first, it has not yet been standardized, and thus there are not many terminal emulators that implement it (foot <b>does</b> implement it), and second, applications must be patched to use it.</p>
<p>Until this has happened, foot offers an interim workaround; an attempt to mitigate the screen flicker <b>without</b> affecting either performance or latency.</p>
<p>It is based on the fact that the screen is updated at a fixed interval (typically 60Hz). For us, this means it does not matter if we render a new frame at the <b>beginning</b> of a frame interval, or at the <b>end</b>. Thus, the goal is to introduce a delay between receiving client data and rendering the resulting state, but without causing a frame skip.</p>
<p>While it should be possible to estimate the amount of time left until the next frame, foot's algorithm is currently not that advanced, but is based on statistics I guess you could say - the delay we introduce is so small that the risk of pushing the frame over to the next frame interval is also very small.</p>
<p>Now, that was a lot of text. But what is it foot actually does?</p>
<p>When receiving client data, it schedules a timer, the <b>delayed-render-lower</b>. If we do not receive any more client data before the timer has run out, we render the frame. If however, we do receive more data, the timer is re-scheduled. That is, each time we receive client data, frame rendering is delayed another <b>delayed-render-lower</b> nanoseconds.</p>
<p>Now, while this works very well with most clients, it would be possible to construct a malicious client that keeps writing data at a slow pace. To the user, this would look like foot has frozen as we never get to render a new frame. To prevent this, an upper limit is set - <b>delayed-render-upper</b>. If this timer runs out, we render the frame regardless of what the client is doing.</p>
<p>If changing these values, note that the lower timeout <b>must</b> be set lower than the upper timeout, but that this is not verified by foot. Furthermore, both values must be less than 16ms (that is, 16000000 nanoseconds).</p>
<p>You can disable the feature altogether by setting either value to 0. In this case, frames are rendered &quot;as soon as possible&quot;.</p>
<p>Default: lower=<i>500000</i> (0.5ms), upper=<i>8333333</i> (8.3ms - half a frame interval).</p> <p><b>damage-whole-window</b></p>
<p>Boolean. When enabled, foot will 'damage' the entire window each time a frame has been rendered. This forces the compositor to redraw the entire window. If disabled, foot will only 'damage' updated rows.</p><p>There is normally <b>no</b> reason to enable this. However, it has been seen to workaround an issue with <i>fractional scaling</i> in <i>Gnome</i>.</p>
<p>Note that enabling this option is likely to increase CPU and/or GPU usage (by the compositor, not by foot), and may have a negative impact on battery life.</p>
<p>Default: <i>no</i>.</p> <p><b>grapheme-shaping</b></p>
<p>Boolean. When enabled, foot will use <i>utf8proc</i> to do grapheme cluster segmentation while parsing &quot;printed&quot; text. Then, when rendering, it will use <i>fcft</i> (if compiled with <i>HarfBuzz</i> support) to shape the grapheme clusters.</p><p>This is required to render e.g. flag (emoji) sequences, keycap sequences, modifier sequences, zero-width-joiner (ZWJ) sequences and emoji tag sequences. It might also improve rendering of composed characters, depending on font.</p>
 <ul> <li>foot must have been compiled with utf8proc support</li> <li>fcft must have been compiled with HarfBuzz support</li>
</ul> <p>This option can also be set runtime with DECSET/DECRST 2027.</p>
<p>See also: <b>grapheme-width-method</b>.</p>
<p>Default: <i>yes</i></p> <p><b>grapheme-width-method</b></p>
<p>Selects which method to use when calculating the width (i.e. number of columns) of a grapheme cluster. One of <b>wcswidth</b>, <b>double-width</b> and <b>max</b>.</p><p><b>wcswidth</b> simply adds together the individual width of all codepoints making up the cluster.</p>
<p><b>double-width</b> does the same, but limits the maximum number of columns to 2. This is more correct, but may break some applications since applications typically use <b><a href="/docs/linux/man/3-wcswidth/">wcswidth</a></b>(3) internally to calculate the width. This results in cursor de-synchronization issues.</p>
<p><b>max</b> uses the width of the largest codepoint in the cluster.</p>
<p>Default: <i>double-width</i></p> <p><b>font-monospace-warn</b></p>
<p>Boolean. When enabled, foot will use heuristics to try to verify the primary font is a monospace font, and warn if it is not.</p><p>Disable this if you still want to use the font, even if foot thinks it is not monospaced.</p>
<p>You may also want to disable it to get slightly faster startup times.</p>
<p>Default: <i>yes</i></p> <p><b>max-shm-pool-size-mb</b></p>
<p>This option controls the amount of virtual address space used by the pixmap memory to which the terminal screen content is rendered.</p><p>It does not change how much physical memory foot uses.</p>
<p>Foot uses a memory mapping trick to implement fast rendering of interactive scrolling (typically, but applies to &quot;slow&quot; scrolling in general). Example: holding down the 'up' or 'down' arrow key to scroll in a text editor.</p>
<p>For this to work, it needs a large amount of virtual address space. Again, note that this is not physical memory.</p>
<p>On a normal x64 based computer, each process has 128TB of virtual address space, and newer ones have 64PB. This is an insane amount and most applications do not use anywhere near that amount.</p>
<p>Each foot terminal window can allocate up to 2GB of virtual address space. With 128TB of address space, that means a maximum of 65536 windows in server/daemon mode (for 2GB). That should be enough, yes?</p>
<p>However, the Wayland compositor also needs to allocate the same amount of virtual address space. Thus, it has a slightly higher chance of running out of address space since it needs to host all running Wayland clients in the same way, at the same time.</p>
<p>In the off chance that this becomes a problem for you, you can reduce the amount used with this option.</p>
<p>Or, for optimal performance, you can increase it to the maximum allowed value, 2GB (but note that you most likely will not notice any difference compared to the default value).</p>
<p>Setting it to 0 disables the feature.</p>
<p>Limitations:</p> <ul> <li>only supported on 64-bit architectures</li> <li>only supported on Linux</li>
</ul> <p>Default: <i>512</i>. Maximum allowed: <i>2048</i> (2GB).</p> <p><b>min-stride-alignment</b></p>
<p>This option controls the minimum stride alignment, in bytes, when allocating SHM buffers.</p><p>In some circumstances, a compositor can import foot's SHM buffers directly to the GPU, without copying the buffer to GPU memory (typically on integrated graphics). Different drivers have different requirements for this, and one of those requirements is typically the stride alignment. At the time of writing, AMD GPUs require 256-byte alignment.</p>
<p>Note that doing a direct import typically disables immediate buffer release (if the compositor supports that), which means foot has to double buffer. This adds a performance penalty in foot, but the overall system performance should still be better.</p>
<p>If you are not using integrated graphics, or if the compositor does not support GPU direct imports, this option has close to zero impact. You can save a small amount of memory by setting this to 0.</p>
<p>Ultimately, it is up to the compositor to decide whether to do immediate buffer releases, or try to optimize GPU imports.</p>
<p>Default: <i>256</i></p> <p><b>sixel</b></p>
<p>Boolean. When enabled, foot will process sixel images. Default: <i>yes</i></p>
<p><b>dim-amount</b></p>
<p>Amount by which dimmed text is darkened. Default: <i>1.5</i>.</p>
<p><b>bold-text-in-bright-amount</b></p>
<p>Amount by which bold fonts are brightened when <b>bold-text-in-bright</b> is set to <b>yes</b> (the <b>palette-based</b> variant is not affected by this option). Default: <i>1.3</i>.</p>
<p><b>surface-bit-depth</b></p>
<p>Selects which RGB bit depth to use for image buffers. One of <b>auto</b>, <b>8-bit</b>, <b>10-bit</b> or <b>16-bit</b>.</p><p><b>auto</b> chooses bit depth depending on other settings, and availability.</p>
<p><b>8-bit</b>, uses 8 bits for each color channel, alpha included. This is the default when <b>gamma-correct-blending=no</b>.</p>
<p><b>10-bit</b> uses 10 bits for each RGB channel, and 2 bits for the alpha channel. Thus, it provides higher precision color channels, but a lower precision alpha channel.</p>
<p><b>16-bit</b> 16 bits for each color channel, alpha included. If available, this is the default when <b>gamma-correct-blending=yes</b>.</p>
<p>Note that both <b>10-bit</b> and <b>16-bit</b> are much slower than <b>8-bit</b>; if you want to use gamma-correct blending, and if you prefer speed (throughput and input latency) over accurate colors, you can set <b>surface-bit-depth=8-bit</b> explicitly.</p>
<p>Default: <i>auto</i></p> <p><b>pre-apply-damage</b></p>
<p>Boolean. When enabled, foot will attempt to &quot;pre-apply&quot; the damage from the last frame when foot is forced to double-buffer (i.e. when the compositor does not release SHM buffers immediately). All text after this assumes the compositor is not releasing buffers immediately.</p><p>When this option is disabled, each time foot needs to render a frame, it has to first copy over areas that changed in the last frame (i.e. all changes between the last two frames). This is basically a <b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3), which can be slow if the changed area is large. It is also done on the main thread, which means foot cannot do anything else at the same time; no other rendering, no VT parsing. After the changes have been brought over to the new frame, foot proceeds with rendering the cells that has changed between the last frame and the new frame.</p>
<p>When this option is enabled, the changes between the last two frames are brought over to what will become the next frame before foot starts rendering the next frame. As soon as the compositor releases the previous buffer (typically right after foot has pushed a new frame), foot kicks off a thread that copies over the changes to the newly released buffer. Since this is done in a thread, foot can continue processing input at the same time. Later, when it is time to render a new frame, the changes have already been transferred, and foot can immediately start with the actual rendering.</p>
<p>Thus, having this option enabled improves both performance (copying the last two frames' changes is threaded), and improves input latency (rendering the next frame no longer has to first bring over the changes between the last two frames).</p>
<p>Default: <i>yes</i></p> <h2>SEE ALSO</h2>
<p><b>foot</b>(1), <b>footclient</b>(1)</p>
