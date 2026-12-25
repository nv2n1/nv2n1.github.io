---
title: "alacritty(5)"
name: "alacritty"
section: "5"
letter: "a"
url: "/docs/linux/man/5-alacritty/"
description: "alacritty – TOML configuration file format."
---

<p>Alacritty – TOML configuration file format.</p> <h2>SYNTAX</h2>
<p>Alacritty's configuration file uses the TOML format. The format's specification can be found at <i>https://toml.io/en/v1.0.0</i>.</p> <h2>LOCATION</h2>
<p>Alacritty doesn't create the config file for you, but it looks for one in the following locations on UNIX systems:</p>

<dl> 
<dt>1.</dt> 
<dd><i>$XDG_CONFIG_HOME/alacritty/alacritty.toml</i></dd> 
<dt>2.</dt> 
<dd><i>$XDG_CONFIG_HOME/alacritty.toml</i></dd> 
<dt>3.</dt> 
<dd><i>$HOME/.config/alacritty/alacritty.toml</i></dd> 
<dt>4.</dt> 
<dd><i>$HOME/.alacritty.toml</i></dd> 
<dt>5.</dt> 
<dd><i>/etc/alacritty/alacritty.toml</i></dd>
</dl>
<p>On Windows, the config file will be looked for in:</p>

<dl> 
<dt>1.</dt> 
<dd><i>%APPDATA%\alacritty\alacritty.toml</i></dd>
</dl> <h2>GENERAL</h2>
<p>This section documents the <b>[general]</b> table of the configuration file.</p>
<p><b>import</b> = [<i>&quot;&lt;string&gt;&quot;</i>,]</p>

<p>Import additional configuration files.</p><p>Imports are loaded in order, skipping all missing files, with the importing file being loaded last. If a field is already present in a previous import, it will be replaced.</p>
<p>All imports must either be absolute paths starting with <i>/</i>, paths relative to the user's home directory starting with <i>~/</i>, or paths relative from the current config file.</p>
<p>Example:</p>
<p>import = [
<br/>
<i>&quot;~/.config/alacritty/base16-dark.toml&quot;</i>,
<br/>
<i>&quot;~/.config/alacritty/keybindings.toml&quot;</i>,
<br/>
<i>&quot;alacritty-theme/themes/gruvbox_dark.toml&quot;</i>,
<br/>
]</p> <p><b>working_directory</b> = <i>&quot;&lt;string&gt;&quot;</i> | <i>&quot;None&quot;</i></p>

<p>Directory the shell is started in. When this is unset, or <i>&quot;None&quot;</i>, the working directory of the parent process will be used.</p><p>Default: <i>&quot;None&quot;</i></p> <p><b>live_config_reload</b> = <i>true</i> | <i>false</i></p>

<p>Live config reload (changes require restart)</p><p>Default: <i>true</i></p> <p><b>ipc_socket</b> = <i>true</i> | <i>false</i> # <i>(unix only)</i></p>

<p>Offer IPC using <i>alacritty msg</i></p><p>Default: <i>true</i></p> <h2>ENV</h2>
<p>All key-value pairs in the <b>[env]</b> section will be added as environment variables for any process spawned by Alacritty, including its shell. Some entries may override variables set by alacritty itself.</p>
<p>Example:</p>
<p><b>[env]</b>
<br/>
WINIT_X11_SCALE_FACTOR = <i>&quot;1.0&quot;</i></p> <h2>WINDOW</h2>
<p>This section documents the <b>[window]</b> table of the configuration file.</p>
<p><b>dimensions</b> = { columns = <i>&lt;integer&gt;</i>, lines = <i>&lt;integer&gt;</i> }</p>

<p>Window dimensions (changes require restart).</p><p>Number of lines/columns (not pixels) in the terminal. Both lines and columns must be non-zero for this to take effect. The number of columns must be at least <i>2</i>, while using a value of <i>0</i> for columns and lines will fall back to the window manager's recommended size</p>
<p>Default: { columns = <i>0</i>, lines = <i>0</i> }</p> <p><b>position</b> = <i>&quot;None&quot;</i> | { x = <i>&lt;integer&gt;</i>, y = <i>&lt;integer&gt;</i> } # <i>(has no effect on Wayland)</i></p>

<p>Window startup position.</p><p>Specified in number of pixels.</p>
<p>If the position is <i>&quot;None&quot;</i>, the window manager will handle placement.</p>
<p>Default: <i>&quot;None&quot;</i></p> <p><b>padding</b> = { x = <i>&lt;integer&gt;</i>, y = <i>&lt;integer&gt;</i> }</p>

<p>Blank space added around the window in pixels. This padding is scaled by DPI and the specified value is always added at both opposing sides.</p><p>Default: { x = <i>0</i>, y = <i>0</i> }</p> <p><b>dynamic_padding</b> = <i>true</i> | <i>false</i></p>

<p>Spread additional padding evenly around the terminal content.</p><p>Default: <i>false</i></p> <p><b>decorations</b> = <i>&quot;Full&quot;</i> | <i>&quot;None&quot;</i> | <i>&quot;Transparent&quot;</i> | <i>&quot;Buttonless&quot;</i></p>

<p>Window decorations.</p><p><b>Full</b></p>
<p>Borders and title bar.</p><p><b>None</b></p><p>Neither borders nor title bar.</p><p><b>Transparent</b> <i>(macOS only)</i></p><p>Title bar, transparent background and title bar buttons.</p><p><b>Buttonless</b> <i>(macOS only)</i></p><p>Title bar, transparent background and no title bar buttons.</p>
<p>Default: <i>&quot;Full&quot;</i></p> <p><b>opacity</b> = <i>&lt;float&gt;</i></p>

<p>Background opacity as a floating point number from <i>0.0</i> to <i>1.0</i>. The value <i>0.0</i> is completely transparent and <i>1.0</i> is opaque.</p><p>Default: <i>1.0</i></p> <p><b>blur</b> = <i>true</i> | <i>false</i> # <i>(works on macOS/KDE Wayland)</i></p>

<p>Request compositor to blur content behind transparent windows.</p><p>Default: <i>false</i></p> <p><b>startup_mode</b> = <i>&quot;Windowed&quot;</i> | <i>&quot;Maximized&quot;</i> | <i>&quot;Fullscreen&quot;</i> | <i>&quot;SimpleFullscreen&quot;</i></p>

<p>Startup mode (changes require restart)</p><p><b>Windowed</b></p>
<p>Regular window.</p><p><b>Maximized</b></p><p>The window will be maximized on startup.</p><p><b>Fullscreen</b></p><p>The window will be fullscreened on startup.</p><p><b>SimpleFullscreen</b> <i>(macOS only)</i></p><p>Same as <i>Fullscreen</i>, but you can stack windows on top.</p>
<p>Default: <i>&quot;Windowed&quot;</i></p> <p><b>title</b> = <i>&quot;&lt;string&gt;&quot;</i></p>

<p>Window title.</p><p>Default: <i>&quot;Alacritty&quot;</i></p> <p><b>dynamic_title</b> = <i>true</i> | <i>false</i></p>

<p>Allow terminal applications to change Alacritty's window title.</p><p>Default: <i>true</i></p> <p><b>class</b> = { instance = <i>&quot;&lt;string&gt;&quot;</i>, general = <i>&quot;&lt;string&gt;&quot;</i> } # <i>(Linux/BSD only)</i></p>

<p>Window class.</p><p>On Wayland, <b>general</b> is used as <i>app_id</i> and <b>instance</b> is ignored.</p>
<p>Default: { instance = <i>&quot;Alacritty&quot;</i>, general = <i>&quot;Alacritty&quot;</i> }</p> <p><b>decorations_theme_variant</b> = <i>&quot;Dark&quot;</i> | <i>&quot;Light&quot;</i> | <i>&quot;None&quot;</i></p>

<p>Override the variant of the System theme/GTK theme/Wayland client side decorations. Set this to <i>&quot;None&quot;</i> to use the system's default theme variant.</p><p>Default: <i>&quot;None&quot;</i></p> <p><b>resize_increments</b> = <i>true</i> | <i>false</i> # <i>(works on macOS/X11)</i></p>

<p>Prefer resizing window by discrete steps equal to cell dimensions.</p><p>Default: <i>false</i></p> <p><b>option_as_alt</b> = <i>&quot;OnlyLeft&quot;</i> | <i>&quot;OnlyRight&quot;</i> | <i>&quot;Both&quot;</i> | <i>&quot;None&quot;</i> # <i>(macOS only)</i></p>

<p>Make <i>Option</i> key behave as <i>Alt</i>.</p><p>Default: <i>&quot;None&quot;</i></p> <p><b>level</b> = <i>&quot;Normal&quot;</i> | <i>&quot;AlwaysOnTop&quot;</i></p>

<p>Sets window level.</p><p><b>Normal</b></p>
<p>Window adheres to system's default z-order.</p><p><b>AlwaysOnTop</b></p><p>Window is a toplevel window.</p>
<p>Default: <i>&quot;Normal&quot;</i></p> <p>Example:</p>
<p><b>[window]</b>
<br/>
padding = { x = <i>3</i>, y = <i>3</i> }
<br/>
dynamic_padding = <i>true</i>
<br/>
opacity = <i>0.9</i></p> <h2>SCROLLING</h2>
<p>This section documents the <b>[scrolling]</b> table of the configuration file.</p>
<p><b>history</b> = <i>&lt;integer&gt;</i></p>

<p>Maximum number of lines in the scrollback buffer.
<br/>
Specifying <i>0</i> will disable scrolling.
<br/>
Limited to <i>100000</i>.</p><p>Default: <i>10000</i></p> <p><b>multiplier</b> = <i>&lt;integer&gt;</i></p>

<p>Number of line scrolled for every input scroll increment.</p><p>Default: <i>3</i></p> <h2>FONT</h2>
<p>This section documents the <b>[font]</b> table of the configuration file.</p>
<p><b>normal</b> = { family = <i>&quot;&lt;string&gt;&quot;</i>, style = <i>&quot;&lt;string&gt;&quot;</i> }</p>

<p>Default:</p><p>Linux/BSD: { family = <i>&quot;monospace&quot;</i>, style = <i>&quot;Regular&quot;</i> }
<br/>
Windows: { family = <i>&quot;Consolas&quot;</i>, style = <i>&quot;Regular&quot;</i> }
<br/>
macOS: { family = <i>&quot;Menlo&quot;</i>, style = <i>&quot;Regular&quot;</i> }</p> <p><b>bold</b> = { family = <i>&quot;&lt;string&gt;&quot;</i>, style = <i>&quot;&lt;string&gt;&quot;</i> }</p>

<p>If the family is not specified, it will fall back to the value specified for the normal font.</p><p>Default: { style = <i>&quot;Bold&quot;</i> }</p> <p><b>italic</b> = { family = <i>&quot;&lt;string&gt;&quot;</i>, style = <i>&quot;&lt;string&gt;&quot;</i> }</p>

<p>If the family is not specified, it will fall back to the value specified for the normal font.</p><p>Default: { style = <i>&quot;Italic&quot;</i> }</p> <p><b>bold_italic</b> = { family = <i>&quot;&lt;string&gt;&quot;</i>, style = <i>&quot;&lt;string&gt;&quot;</i> }</p>

<p>If the family is not specified, it will fall back to the value specified for the normal font.</p><p>Default: { style = <i>&quot;Bold Italic&quot;</i> }</p> <p><b>size</b> = <i>&lt;float&gt;</i></p>

<p>Font size in points.</p><p>Default: <i>11.25</i></p> <p><b>offset</b> = { x = <i>&lt;integer&gt;</i>, y = <i>&lt;integer&gt;</i> }</p>

<p>Offset is the extra space around each character. <i>y</i> can be thought of as modifying the line spacing, and <i>x</i> as modifying the letter spacing.</p><p>Default: { x = <i>0</i>, y = <i>0</i> }</p> <p><b>glyph_offset</b> = { x = <i>&lt;integer&gt;</i>, y = <i>&lt;integer&gt;</i> }</p>

<p>Glyph offset determines the locations of the glyphs within their cells with the default being at the bottom. Increasing <i>x</i> moves the glyph to the right, increasing <i>y</i> moves the glyph upward.</p>
<p><b>builtin_box_drawing</b> = <i>true</i> | <i>false</i></p>

<p>When <i>true</i>, Alacritty will use a custom built-in font for box drawing characters (Unicode points <i>U+2500</i> - <i>U+259F</i>), legacy computing symbols (<i>U+1FB00</i> - <i>U+1FB3B</i>), and powerline symbols (<i>U+E0B0</i> - <i>U+E0B3</i>).</p><p>Default: <i>true</i></p> <h2>COLORS</h2>
<p>This section documents the <b>[colors]</b> table of the configuration file.</p>
<p>Colors are specified using their hexadecimal values with a <i>#</i> prefix: <i>#RRGGBB</i>.</p>
<p><b>primary</b></p>

<p>This section documents the <b>[colors.primary]</b> table of the configuration file.</p><p><b>foreground</b> = <i>&quot;&lt;string&gt;&quot;</i></p>

<p>Default: <i>&quot;#d8d8d8&quot;</i></p>
<p><b>background</b> = <i>&quot;&lt;string&gt;&quot;</i></p>

<p>Default: <i>&quot;#181818&quot;</i></p>
<p><b>dim_foreground</b> = <i>&quot;&lt;string&gt;&quot;</i></p>

<p>If this is not set, the color is automatically calculated based on the foreground color.</p><p>Default: <i>&quot;#828482&quot;</i></p> <p><b>bright_foreground</b> = <i>&quot;&lt;string&gt;&quot;</i></p>

<p>This color is only used when <i>draw_bold_text_with_bright_colors</i> is <i>true</i>.</p><p>If this is not set, the normal foreground will be used.</p>
<p>Default: <i>&quot;None&quot;</i></p> <p><b>cursor</b> = { text = <i>&quot;&lt;string&gt;&quot;</i>, cursor = <i>&quot;&lt;string&gt;&quot;</i> }</p>

<p>Colors which should be used to draw the terminal cursor.</p><p>Allowed values are hexadecimal colors like <i>#ff00ff</i>, or <i>CellForeground</i>/<i>CellBackground</i>, which references the affected cell.</p>
<p>Default: { text = <i>&quot;CellBackground&quot;</i>, cursor = <i>&quot;CellForeground&quot;</i> }</p> <p><b>vi_mode_cursor</b> = { text = <i>&quot;&lt;string&gt;&quot;</i>, cursor = <i>&quot;&lt;string&gt;&quot;</i> }</p>

<p>Colors for the cursor when the vi mode is active.</p><p>Allowed values are hexadecimal colors like <i>#ff00ff</i>, or <i>CellForeground</i>/<i>CellBackground</i>, which references the affected cell.</p>
<p>Default: { text = <i>&quot;CellBackground&quot;</i>, cursor = <i>&quot;CellForeground&quot;</i> }</p> <p><b>search</b></p>

<p>This section documents the <b>[colors.search]</b> table of the configuration.</p><p>Allowed values are hexadecimal colors like <i>#ff00ff</i>, or <i>CellForeground</i>/<i>CellBackground</i>, which references the affected cell.</p>
<p><b>matches</b> = { foreground = <i>&quot;&lt;string&gt;&quot;</i>, background = <i>&quot;&lt;string&gt;&quot;</i> }</p>

<p>Default: { foreground = <i>&quot;#181818&quot;</i>, background = <i>&quot;#ac4242&quot;</i> }</p>
<p><b>focused_match</b> = { foreground = <i>&quot;&lt;string&gt;&quot;</i>, background = <i>&quot;&lt;string&gt;&quot;</i> }</p>

<p>Default: { foreground = <i>&quot;#181818&quot;</i>, background = <i>&quot;#f4bf75&quot;</i> }</p> <p><b>hints</b></p>

<p>This section documents the <b>[colors.hints]</b> table of the configuration.</p><p><b>start</b> = { foreground = <i>&quot;&lt;string&gt;&quot;</i>, background = <i>&quot;&lt;string&gt;&quot;</i> }</p>

<p>First character in the hint label.</p><p>Allowed values are hexadecimal colors like <i>#ff00ff</i>, or <i>CellForeground</i>/<i>CellBackground</i>, which references the affected cell.</p>
<p>Default: { foreground = <i>&quot;#181818&quot;</i>, background = <i>&quot;#f4bf75&quot;</i> }</p> <p><b>end</b> = { foreground = <i>&quot;&lt;string&gt;&quot;</i>, background = <i>&quot;&lt;string&gt;&quot;</i> }</p>

<p>All characters after the first one in the hint label.</p><p>Allowed values are hexadecimal colors like <i>#ff00ff</i>, or <i>CellForeground</i>/<i>CellBackground</i>, which references the affected cell.</p>
<p>Default: { foreground = <i>&quot;#181818&quot;</i>, background = <i>&quot;#ac4242&quot;</i> }</p> <p><b>line_indicator</b> = { foreground = <i>&quot;&lt;string&gt;&quot;</i>, background = <i>&quot;&lt;string&gt;&quot;</i> }</p>

<p>Color used for the indicator displaying the position in history during search and vi mode.</p><p>Setting this to <i>&quot;None&quot;</i> will use the opposing primary color.</p>
<p>Default: { foreground = <i>&quot;None&quot;</i>, background = <i>&quot;None&quot;</i> }</p> <p><b>footer_bar</b> = { foreground = <i>&quot;&lt;string&gt;&quot;</i>, background = <i>&quot;&lt;string&gt;&quot;</i> }</p>

<p>Color used for the footer bar on the bottom, used by search regex input, hyperlink URI preview, etc.</p><p>Default: { foreground = <i>&quot;#181818&quot;</i>, background = <i>&quot;#d8d8d8&quot;</i> }</p> <p><b>selection</b> = { text = <i>&quot;&lt;string&gt;&quot;</i>, background = <i>&quot;&lt;string&gt;&quot;</i> }</p>

<p>Colors used for drawing selections.</p><p>Allowed values are hexadecimal colors like <i>#ff00ff</i>, or <i>CellForeground</i>/<i>CellBackground</i>, which references the affected cell.</p>
<p>Default: { text = <i>&quot;CellBackground&quot;</i>, background = <i>&quot;CellForeground&quot;</i> }</p> <p><b>normal</b></p>

<p>This section documents the <b>[colors.normal]</b> table of the configuration.</p><p><b>black</b> = <i>&quot;&lt;string&gt;&quot;</i></p>
<p>Default: <i>&quot;#181818&quot;</i></p><p><b>red</b> = <i>&quot;&lt;string&gt;&quot;</i></p><p>Default: <i>&quot;#ac4242&quot;</i></p><p><b>green</b> = <i>&quot;&lt;string&gt;&quot;</i></p><p>Default: <i>&quot;#90a959&quot;</i></p><p><b>yellow</b> = <i>&quot;&lt;string&gt;&quot;</i></p><p>Default: <i>&quot;#f4bf75&quot;</i></p><p><b>blue</b> = <i>&quot;&lt;string&gt;&quot;</i></p><p>Default: <i>&quot;#6a9fb5&quot;</i></p><p><b>magenta</b> = <i>&quot;&lt;string&gt;&quot;</i></p><p>Default: <i>&quot;#aa759f&quot;</i></p><p><b>cyan</b> = <i>&quot;&lt;string&gt;&quot;</i></p><p>Default: <i>&quot;#75b5aa&quot;</i></p><p><b>white</b> = <i>&quot;&lt;string&gt;&quot;</i></p><p>Default: <i>&quot;#d8d8d8&quot;</i></p> <p><b>bright</b></p>

<p>This section documents the <b>[colors.bright]</b> table of the configuration.</p><p><b>black</b> = <i>&quot;&lt;string&gt;&quot;</i></p>
<p>Default: <i>&quot;#6b6b6b&quot;</i></p><p><b>red</b> = <i>&quot;&lt;string&gt;&quot;</i></p><p>Default: <i>&quot;#c55555&quot;</i></p><p><b>green</b> = <i>&quot;&lt;string&gt;&quot;</i></p><p>Default: <i>&quot;#aac474&quot;</i></p><p><b>yellow</b> = <i>&quot;&lt;string&gt;&quot;</i></p><p>Default: <i>&quot;#feca88&quot;</i></p><p><b>blue</b> = <i>&quot;&lt;string&gt;&quot;</i></p><p>Default: <i>&quot;#82b8c8&quot;</i></p><p><b>magenta</b> = <i>&quot;&lt;string&gt;&quot;</i></p><p>Default: <i>&quot;#c28cb8&quot;</i></p><p><b>cyan</b> = <i>&quot;&lt;string&gt;&quot;</i></p><p>Default: <i>&quot;#93d3c3&quot;</i></p><p><b>white</b> = <i>&quot;&lt;string&gt;&quot;</i></p><p>Default: <i>&quot;#f8f8f8&quot;</i></p> <p><b>dim</b></p>

<p>This section documents the <b>[colors.dim]</b> table of the configuration.</p><p>If the dim colors are not set, they will be calculated automatically based on the <i>normal</i> colors.</p>
<p><b>black</b> = <i>&quot;&lt;string&gt;&quot;</i></p>
<p>Default: <i>&quot;#0f0f0f&quot;</i></p><p><b>red</b> = <i>&quot;&lt;string&gt;&quot;</i></p><p>Default: <i>&quot;#712b2b&quot;</i></p><p><b>green</b> = <i>&quot;&lt;string&gt;&quot;</i></p><p>Default: <i>&quot;#5f6f3a&quot;</i></p><p><b>yellow</b> = <i>&quot;&lt;string&gt;&quot;</i></p><p>Default: <i>&quot;#a17e4d&quot;</i></p><p><b>blue</b> = <i>&quot;&lt;string&gt;&quot;</i></p><p>Default: <i>&quot;#456877&quot;</i></p><p><b>magenta</b> = <i>&quot;&lt;string&gt;&quot;</i></p><p>Default: <i>&quot;#704d68&quot;</i></p><p><b>cyan</b> = <i>&quot;&lt;string&gt;&quot;</i></p><p>Default: <i>&quot;#4d7770&quot;</i></p><p><b>white</b> = <i>&quot;&lt;string&gt;&quot;</i></p><p>Default: <i>&quot;#8e8e8e&quot;</i></p> <p><b>indexed_colors</b> = [{ index = <i>&lt;integer&gt;</i>, color = <i>&quot;&lt;string&gt;&quot;</i> },]</p>

<p>The indexed colors include all colors from 16 to 256. When these are not set, they're filled with sensible defaults.</p><p>Default: <i>[]</i></p> <p><b>transparent_background_colors</b> = <i>true</i> | <i>false</i></p>

<p>Whether or not <i>window.opacity</i> applies to all cell backgrounds, or only to the default background. When set to <i>true</i> all cells will be transparent regardless of their background color.</p><p>Default: <i>false</i></p> <p><b>draw_bold_text_with_bright_colors</b> = <i>true</i> | <i>false</i></p>

<p>When <i>true</i>, bold text is drawn using the bright color variants.</p><p>Default: <i>false</i></p> <h2>BELL</h2>
<p>This section documents the <b>[bell]</b> table of the configuration file.</p>
<p><b>animation</b> = <i>&quot;Ease&quot;</i> | <i>&quot;EaseOut&quot;</i> | <i>&quot;EaseOutSine&quot;</i> | <i>&quot;EaseOutQuad&quot;</i> | <i>&quot;EaseOutCubic&quot;</i> | <i>&quot;EaseOutQuart&quot;</i> | <i>&quot;EaseOutQuint&quot;</i> | <i>&quot;EaseOutExpo&quot;</i> | <i>&quot;EaseOutCirc&quot;</i> | <i>&quot;Linear&quot;</i></p>

<p>Visual bell animation effect for flashing the screen when the visual bell is rung.</p><p>Default: <i>&quot;Linear&quot;</i></p> <p><b>duration</b> = <i>&lt;integer&gt;</i></p>

<p>Duration of the visual bell flash in milliseconds. A `duration` of `0` will disable the visual bell animation.</p><p>Default: <i>0</i></p> <p><b>color</b> = <i>&quot;&lt;string&gt;&quot;</i></p>

<p>Visual bell animation color.</p><p>Default: <i>&quot;#ffffff&quot;</i></p> <p><b>command</b> = <i>&quot;&lt;string&gt;&quot;</i> | { program = <i>&quot;&lt;string&gt;&quot;</i>, args = [<i>&quot;&lt;string&gt;&quot;</i>,] }</p>

<p>This program is executed whenever the bell is rung.</p><p>When set to <i>&quot;None&quot;</i>, no command will be executed.</p>
<p>Default: <i>&quot;None&quot;</i></p> <h2>SELECTION</h2>
<p>This section documents the <b>[selection]</b> table of the configuration file.</p>
<p><b>semantic_escape_chars</b> = <i>&quot;&lt;string&gt;&quot;</i></p>

<p>This string contains all characters that are used as separators for &quot;semantic words&quot; in Alacritty.</p><p>Default: <i>&quot;,│`|:\&quot;' ()[]{}&lt;&gt;\t&quot;</i></p> <p><b>save_to_clipboard</b> = <i>true</i> | <i>false</i></p>

<p>When set to <i>true</i>, selected text will be copied to the primary clipboard.</p><p>Default: <i>false</i></p> <h2>CURSOR</h2>
<p>This section documents the <b>[cursor]</b> table of the configuration file.</p>
<p><b>style</b> = { <b>&lt;shape&gt;</b>, <b>&lt;blinking&gt;</b> }</p>

<p><b>shape</b> = <i>&quot;Block&quot;</i> | <i>&quot;Underline&quot;</i> | <i>&quot;Beam&quot;</i></p>
<p>Default: <i>&quot;Block&quot;</i></p>
<p><b>blinking</b> = <i>&quot;Never&quot;</i> | <i>&quot;Off&quot;</i> | <i>&quot;On&quot;</i> | <i>&quot;Always&quot;</i></p>

<p><b>Never</b></p><p>Prevent the cursor from ever blinking</p><p><b>Off</b></p><p>Disable blinking by default</p><p><b>On</b></p><p>Enable blinking by default</p><p><b>Always</b></p><p>Force the cursor to always blink</p>
<p>Default: <i>&quot;Off&quot;</i></p> <p><b>vi_mode_style</b> = { <b>&lt;shape&gt;</b>, <b>&lt;blinking&gt;</b> } | <i>&quot;None&quot;</i></p>

<p>If the vi mode cursor style is <i>&quot;None&quot;</i> or not specified, it will fall back to the active value of the normal cursor.</p><p>Default: <i>&quot;None&quot;</i></p> <p><b>blink_interval</b> = <i>&lt;integer&gt;</i></p>

<p>Cursor blinking interval in milliseconds.</p><p>Default: <i>750</i></p> <p><b>blink_timeout</b> = <i>&lt;integer&gt;</i></p>

<p>Time after which cursor stops blinking, in seconds.</p><p>Specifying <i>0</i> will disable timeout for blinking.</p>
<p>Default: <i>5</i></p> <p><b>unfocused_hollow</b> = <i>true</i> | <i>false</i></p>

<p>When this is <i>true</i>, the cursor will be rendered as a hollow box when the window is not focused.</p><p>Default: <i>true</i></p> <p><b>thickness</b> = <i>&lt;float&gt;</i></p>

<p>Thickness of the cursor relative to the cell width as floating point number from <i>0.0</i> to <i>1.0</i>.</p><p>Default: <i>0.15</i></p> <h2>TERMINAL</h2>
<p>This section documents the <b>[terminal]</b> table of the configuration file.</p>
<p><b>shell</b> = <i>&quot;&lt;string&gt;&quot;</i> | { program = <i>&quot;&lt;string&gt;&quot;</i>, args = [<i>&quot;&lt;string&gt;&quot;</i>,] }</p>

<p>You can set <i>shell.program</i> to the path of your favorite shell, e.g. <i>/bin/zsh</i>. Entries in <i>shell.args</i> are passed as arguments to the shell.</p><p>Default:</p>
<p>Linux/BSD/macOS: <i>$SHELL</i> or the user's login shell, if <i>$SHELL</i> is unset
<br/>
Windows: <i>&quot;powershell&quot;</i></p>
<p>Example:</p>
<p><b>shell</b> = { program = <i>&quot;/bin/zsh&quot;</i>, args = [<i>&quot;-l&quot;</i>] }</p> <p><b>osc52</b> = <i>&quot;Disabled&quot;</i> | <i>&quot;OnlyCopy&quot;</i> | <i>&quot;OnlyPaste&quot;</i> | <i>&quot;CopyPaste&quot;</i></p>

<p>Controls the ability to write to the system clipboard with the <i>OSC 52</i> escape sequence. While this escape sequence is useful to copy contents from the remote server, allowing any application to read from the clipboard can be easily abused while not providing significant benefits over explicitly pasting text.</p><p>Default: <i>&quot;OnlyCopy&quot;</i></p> <h2>MOUSE</h2>
<p>This section documents the <b>[mouse]</b> table of the configuration file.</p>
<p><b>hide_when_typing</b> = <i>true</i> | <i>false</i></p>

<p>When this is <i>true</i>, the cursor is temporarily hidden when typing.</p><p>Default: <i>false</i></p> <p><b>bindings</b> = [{ <b>&lt;mouse&gt;</b>, <b>&lt;mods&gt;</b>, <b>&lt;mode&gt;</b>, <b>&lt;command&gt;</b> | <b>&lt;chars&gt;</b> | <b>&lt;action&gt;</b> },]</p>

<p>See <i>keyboard.bindings</i> for full documentation on <i>mods</i>, <i>mode</i>, <i>command</i>, <i>chars</i>, and <i>action</i>.</p><p>When an application running within Alacritty captures the mouse, the `Shift` modifier can be used to suppress mouse reporting. If no action is found for the event, actions for the event without the `Shift` modifier are triggered instead.</p>
<p><b>mouse</b> = <i>&quot;Middle&quot;</i> | <i>&quot;Left&quot;</i> | <i>&quot;Right&quot;</i> | <i>&quot;Back&quot;</i> | <i>&quot;Forward&quot;</i> | <i>&lt;integer&gt;</i></p>

<p>Mouse button which needs to be pressed to trigger this binding.</p>
<p><b>action</b> = <b>&lt;keyboard.bindings.action&gt;</b> | <i>&quot;ExpandSelection&quot;</i></p>

<p><b>ExpandSelection</b></p><p>Expand the selection to the current mouse cursor location.</p> <p>Example:</p>
<p><b>[mouse]</b>
<br/>
bindings = [
<br/>
{ mouse = <i>&quot;Right&quot;</i>, mods = <i>&quot;Control&quot;</i>, action = <i>&quot;Paste&quot;</i> },
<br/>
]</p> <h2>HINTS</h2>
<p>This section documents the <b>[hints]</b> table of the configuration file.</p>
<p>Terminal hints can be used to find text or hyperlinks in the visible part of the terminal and pipe it to other applications.</p>
<p><b>alphabet</b> = <i>&quot;&lt;string&gt;&quot;</i></p>

<p>Keys used for the hint labels.</p><p>Default: <i>&quot;jfkdls;ahgurieowpq&quot;</i></p> <p><b>enabled</b> = [{ <b>&lt;regex&gt;</b>, <b>&lt;hyperlinks&gt;</b>, <b>&lt;post_processing&gt;</b>, <b>&lt;persist&gt;</b>, <b>&lt;action&gt;</b>, <b>&lt;command&gt;</b>, <b>&lt;binding&gt;</b>, <b>&lt;mouse&gt;</b> },]</p>
<p>Array with all available hints.</p>
<p>Each hint must have at least one of <i>regex</i> or <i>hyperlinks</i> and either an <i>action</i> or a <i>command</i>.</p>

<p><b>regex</b> = <i>&quot;&lt;string&gt;&quot;</i></p>
<p>Regex each line will be compared against.</p>
<p><b>hyperlinks</b> = <i>true</i> | <i>false</i></p>

<p>When this is <i>true</i>, all OSC 8 escape sequence hyperlinks will be included in the hints.</p>
<p><b>post_processing</b> = <i>true</i> | <i>false</i></p>

<p>When this is <i>true</i>, heuristics will be used to shorten the match if there are characters likely not to be part of the hint (e.g. a trailing <i>.</i>). This is most useful for URIs and applies only to <i>regex</i> matches.</p>
<p><b>persist</b> = <i>true</i> | <i>false</i></p>

<p>When this is <i>true</i>, hints remain persistent after selection.</p>
<p><b>action</b> = <i>&quot;Copy&quot;</i> | <i>&quot;Paste&quot;</i> | <i>&quot;Select&quot;</i> | <i>&quot;MoveViModeCursor&quot;</i></p>

<p><b>Copy</b></p><p>Copy the hint's text to the clipboard.</p><p><b>Paste</b></p><p>Paste the hint's text to the terminal or search.</p><p><b>Select</b></p><p>Select the hint's text.</p><p><b>MoveViModeCursor</b></p><p>Move the vi mode cursor to the beginning of the hint.</p> <p><b>command</b> = <i>&quot;&lt;string&gt;&quot;</i> | { program = <i>&quot;&lt;string&gt;&quot;</i>, args = [<i>&quot;&lt;string&gt;&quot;</i>,] }</p>

<p>Command which will be executed when the hint is clicked or selected with the <i>binding</i>.</p><p>The hint's text is always attached as the last argument.</p> <p><b>binding</b> = { key = <i>&quot;&lt;string&gt;&quot;</i>, mods = <i>&quot;&lt;string&gt;&quot;</i>, mode = <i>&quot;&lt;string&gt;&quot;</i> }</p>

<p>See <i>keyboard.bindings</i> for documentation on available values.</p><p>This controls which key binding is used to start the keyboard hint selection process.</p> <p><b>mouse</b> = { mods = <i>&quot;&lt;string&gt;&quot;</i>, enabled = <i>true</i> | <i>false</i> }</p>

<p>See <i>keyboard.bindings</i> for documentation on available <i>mods</i>.</p><p>The <i>enabled</i> field controls if the hint should be underlined when hovering over the hint text with all <i>mods</i> pressed.</p> <p>Default:</p>
<p><b>[[hints.enabled]]</b>
<br/>
command = <i>&quot;xdg-open&quot;</i> # On Linux/BSD
<br/>
# command = <i>&quot;open&quot;</i> # On macOS
<br/>
# command = { program = <i>&quot;cmd&quot;</i>, args = [ <i>&quot;/c&quot;</i>, <i>&quot;start&quot;</i>, <i>&quot;&quot;</i> ] } # On Windows
<br/>
hyperlinks = <i>true</i>
<br/>
post_processing = <i>true</i>
<br/>
persist = <i>false</i>
<br/>
mouse.enabled = <i>true</i>
<br/>
binding = { key = <i>&quot;O&quot;</i>, mods = <i>&quot;Control|Shift&quot;</i> }
<br/>
regex =</p><p><i>&quot;(ipfs:|ipns:|magnet:|mailto:|gemini://|gopher://|https://|http://|news:|file:|git://|ssh:|ftp://)[^\u0000-\u001F\u007F-\u009F&lt;&gt;\&quot;\\s{-}\\^⟨⟩`\\\\]+&quot;</i></p><h2>KEYBOARD</h2>
<p>This section documents the <b>[keyboard]</b> table of the configuration file.</p>
<p><b>bindings</b> = [{ <b>&lt;key&gt;</b>, <b>&lt;mods&gt;</b>, <b>&lt;mode&gt;</b>, <b>&lt;command&gt;</b> | <b>&lt;chars&gt;</b> | <b>&lt;action&gt;</b> },]</p>

<p>To unset a default binding, you can use the action <i>&quot;ReceiveChar&quot;</i> to remove it or <i>&quot;None&quot;</i> to inhibit any action.</p><p>Multiple keybindings can be triggered by a single key press and will be executed in the order they are defined in.</p>
<p><b>key</b> = <i>&quot;&lt;string&gt;&quot;</i></p>

<p>The regular keys like <i>&quot;A&quot;</i>, <i>&quot;0&quot;</i>, and <i>&quot;Я&quot;</i> can be mapped directly without any special syntax. Full list of named keys like <i>&quot;F1&quot;</i> and the syntax for dead keys can be found here:</p><p><i>https://docs.rs/winit/latest/winit/keyboard/enum.NamedKey.html</i> <br/> <i>https://docs.rs/winit/latest/winit/keyboard/enum.Key.html#variant.Dead</i></p>
<p>Numpad keys are prefixed by <i>Numpad</i>: <i>&quot;NumpadEnter&quot;</i> | <i>&quot;NumpadAdd&quot;</i> | <i>&quot;NumpadComma&quot;</i> | <i>&quot;NumpadDecimal&quot;</i> | <i>&quot;NumpadDivide&quot;</i> | <i>&quot;NumpadEquals&quot;</i> | <i>&quot;NumpadSubtract&quot;</i> | <i>&quot;NumpadMultiply&quot;</i> | <i>&quot;Numpad[0-9]&quot;</i>.</p>
<p>The <i>key</i> field also supports using scancodes, which are specified as a decimal number.</p> <p><b>mods</b> = <i>&quot;Command&quot;</i> | <i>&quot;Control&quot;</i> | <i>&quot;Option&quot;</i> | <i>&quot;Super&quot;</i> | <i>&quot;Shift&quot;</i> | <i>&quot;Alt&quot;</i></p>

<p>Multiple modifiers can be combined using <i>|</i>, like this: <i>&quot;Control |</i> <i>Shift&quot;</i>.</p>
<p><b>mode</b> = <i>&quot;AppCursor&quot;</i> | <i>&quot;AppKeypad&quot;</i> | <i>&quot;Search&quot;</i> | <i>&quot;Alt&quot;</i> | <i>&quot;Vi&quot;</i></p>

<p>This defines a terminal mode which must be active for this binding to have an effect.</p><p>Prepending <i>~</i> to a mode will require the mode to <b>not</b> = be active for the binding to take effect.</p>
<p>Multiple modes can be combined using <i>|</i>, like this: <i>&quot;~Vi|Search&quot;</i>.</p> <p><b>command</b> = <i>&quot;&lt;string&gt;&quot;</i> | { program = <i>&quot;&lt;string&gt;&quot;</i>, args = [<i>&quot;&lt;string&gt;&quot;</i>,] }</p>

<p>Fork and execute the specified command.</p>
<p><b>chars</b> = <i>&quot;&lt;string&gt;&quot;</i></p>

<p>Writes the specified string to the terminal.</p>
<p><b>action</b></p>

<p><b>ReceiveChar</b></p><p>Allow receiving char input.</p><p><b>None</b></p><p>No action.</p><p><b>Paste</b></p><p>Paste contents of system clipboard.</p><p><b>Copy</b></p><p>Store current selection into clipboard.</p><p><b>IncreaseFontSize</b></p><p>Increase font size.</p><p><b>DecreaseFontSize</b></p><p>Decrease font size.</p><p><b>ResetFontSize</b></p><p>Reset font size to the config value.</p><p><b>ScrollPageUp</b></p><p>Scroll exactly one page up.</p><p><b>ScrollPageDown</b></p><p>Scroll exactly one page down.</p><p><b>ScrollHalfPageUp</b></p><p>Scroll half a page up.</p><p><b>ScrollHalfPageDown</b></p><p>Scroll half a page down.</p><p><b>ScrollLineUp</b></p><p>Scroll one line up.</p><p><b>ScrollLineDown</b></p><p>Scroll one line down.</p><p><b>ScrollToTop</b></p><p>Scroll all the way to the top.</p><p><b>ScrollToBottom</b></p><p>Scroll all the way to the bottom.</p><p><b>ClearHistory</b></p><p>Clear the display buffer(s) to remove history.</p><p><b>Hide</b></p><p>Hide the Alacritty window.</p><p><b>Minimize</b></p><p>Minimize the Alacritty window.</p><p><b>Quit</b></p><p>Quit Alacritty.</p><p><b>ClearLogNotice</b></p><p>Clear warning and error notices.</p><p><b>SpawnNewInstance</b></p><p>Spawn a new instance of Alacritty.</p><p><b>CreateNewWindow</b></p><p>Create a new Alacritty window.</p><p><b>ToggleFullscreen</b></p><p>Toggle fullscreen.</p><p><b>ToggleMaximized</b></p><p>Toggle maximized.</p><p><b>ClearSelection</b></p><p>Clear active selection.</p><p><b>ToggleViMode</b></p><p>Toggle vi mode.</p><p><b>SearchForward</b></p><p>Start a forward buffer search.</p><p><b>SearchBackward</b></p><p>Start a backward buffer search.</p>
<p><i>Vi mode actions:</i></p>
<p><b>Up</b></p>
<p>Move up.</p><p><b>Down</b></p><p>Move down.</p><p><b>Left</b></p><p>Move left.</p><p><b>Right</b></p><p>Move right.</p><p><b>First</b></p><p>First column, or beginning of the line when already at the first column.</p><p><b>Last</b></p><p>Last column, or beginning of the line when already at the last column.</p><p><b>FirstOccupied</b></p><p>First non-empty cell in this terminal row, or first non-empty cell of the line when already at the first cell of the row.</p><p><b>High</b></p><p>Move to top of screen.</p><p><b>Middle</b></p><p>Move to center of screen.</p><p><b>Low</b></p><p>Move to bottom of screen.</p><p><b>SemanticLeft</b></p><p>Move to start of semantically separated word.</p><p><b>SemanticRight</b></p><p>Move to start of next semantically separated word.</p><p><b>SemanticLeftEnd</b></p><p>Move to end of previous semantically separated word.</p><p><b>SemanticRightEnd</b></p><p>Move to end of semantically separated word.</p><p><b>WordLeft</b></p><p>Move to start of whitespace separated word.</p><p><b>WordRight</b></p><p>Move to start of next whitespace separated word.</p><p><b>WordLeftEnd</b></p><p>Move to end of previous whitespace separated word.</p><p><b>WordRightEnd</b></p><p>Move to end of whitespace separated word.</p><p><b>Bracket</b></p><p>Move to opposing bracket.</p><p><b>ParagraphUp</b></p><p>Move above the current paragraph.</p><p><b>ParagraphDown</b></p><p>Move below the current paragraph.</p><p><b>ToggleNormalSelection</b></p><p>Toggle normal vi selection.</p><p><b>ToggleLineSelection</b></p><p>Toggle line vi selection.</p><p><b>ToggleBlockSelection</b></p><p>Toggle block vi selection.</p><p><b>ToggleSemanticSelection</b></p><p>Toggle semantic vi selection.</p><p><b>SearchNext</b></p><p>Jump to the beginning of the next match.</p><p><b>SearchPrevious</b></p><p>Jump to the beginning of the previous match.</p><p><b>SearchStart</b></p><p>Jump to the next start of a match to the left of the origin.</p><p><b>SearchEnd</b></p><p>Jump to the next end of a match to the right of the origin.</p><p><b>Open</b></p><p>Launch the URL below the vi mode cursor.</p><p><b>CenterAroundViCursor</b></p><p>Centers the screen around the vi mode cursor.</p><p><b>InlineSearchForward</b></p><p>Search forward within the current line.</p><p><b>InlineSearchBackward</b></p><p>Search backward within the current line.</p><p><b>InlineSearchForwardShort</b></p><p>Search forward within the current line, stopping just short of the character.</p><p><b>InlineSearchBackwardShort</b></p><p>Search backward within the current line, stopping just short of the character.</p><p><b>InlineSearchNext</b></p><p>Jump to the next inline search match.</p><p><b>InlineSearchPrevious</b></p><p>Jump to the previous inline search match.</p><p><b>SemanticSearchForward</b></p><p>Search forward for selection or word under the cursor.</p><p><b>SemanticSearchBackward</b></p><p>Search backward for selection or word under the cursor.</p>
<p><i>Search actions:</i></p>
<p><b>SearchFocusNext</b></p>
<p>Move the focus to the next search match.</p><p><b>SearchFocusPrevious</b></p><p>Move the focus to the previous search match.</p><p><b>SearchConfirm</b></p><p>Confirm the active search.</p><p><b>SearchCancel</b></p><p>Cancel the active search.</p><p><b>SearchClear</b></p><p>Reset the search regex.</p><p><b>SearchDeleteWord</b></p><p>Delete the last word in the search regex.</p><p><b>SearchHistoryPrevious</b></p><p>Go to the previous regex in the search history.</p><p><b>SearchHistoryNext</b></p><p>Go to the next regex in the search history.</p>
<p><i>macOS exclusive:</i></p>
<p><b>ToggleSimpleFullscreen</b></p>
<p>Enter fullscreen without occupying another space.</p><p><b>HideOtherApplications</b></p><p>Hide all windows other than Alacritty.</p><p><b>CreateNewTab</b></p><p>Create new window in a tab.</p><p><b>SelectNextTab</b></p><p>Select next tab.</p><p><b>SelectPreviousTab</b></p><p>Select previous tab.</p><p><b>SelectTab1</b></p><p>Select the first tab.</p><p><b>SelectTab2</b></p><p>Select the second tab.</p><p><b>SelectTab3</b></p><p>Select the third tab.</p><p><b>SelectTab4</b></p><p>Select the fourth tab.</p><p><b>SelectTab5</b></p><p>Select the fifth tab.</p><p><b>SelectTab6</b></p><p>Select the sixth tab.</p><p><b>SelectTab7</b></p><p>Select the seventh tab.</p><p><b>SelectTab8</b></p><p>Select the eighth tab.</p><p><b>SelectTab9</b></p><p>Select the ninth tab.</p><p><b>SelectLastTab</b></p><p>Select the last tab.</p>
<p><i>Linux/BSD exclusive:</i></p>
<p><b>CopySelection</b></p>
<p>Copy from the selection buffer.</p><p><b>PasteSelection</b></p><p>Paste from the selection buffer.</p> <p>Default: See <b>alacritty-bindings</b>(5)</p>
<p>Example:</p>
<p><b>[keyboard]</b>
<br/>
bindings = [
<br/>
{ key = <i>&quot;N&quot;</i>, mods = <i>&quot;Control|Shift&quot;</i>, action = <i>&quot;CreateNewWindow&quot;</i> },
<br/>
{ key = <i>&quot;L&quot;</i>, mods = <i>&quot;Control|Shift&quot;</i>, chars = <i>&quot;l&quot;</i> },
<br/>
]</p> <h2>DEBUG</h2>
<p>This section documents the <b>[debug]</b> table of the configuration file.</p>
<p>Debug options are meant to help troubleshoot issues with Alacritty. These can change or be removed entirely without warning, so their stability shouldn't be relied upon.</p>
<p><b>render_timer</b> = <i>true</i> | <i>false</i></p>

<p>Display the time it takes to draw each frame.</p><p>Default: <i>false</i></p> <p><b>persistent_logging</b> = <i>true</i> | <i>false</i></p>

<p>Keep the log file after quitting Alacritty.</p><p>Default: <i>false</i></p> <p><b>log_level</b> = <i>&quot;Off&quot;</i> | <i>&quot;Error&quot;</i> | <i>&quot;Warn&quot;</i> | <i>&quot;Info&quot;</i> | <i>&quot;Debug&quot;</i> | <i>&quot;Trace&quot;</i></p>

<p>Default: <i>&quot;Warn&quot;</i></p><p>To add extra libraries to logging <i>ALACRITTY_EXTRA_LOG_TARGETS</i> variable can be used.</p>
<p>Example:</p>
<p><i>ALACRITTY_EXTRA_LOG_TARGETS=&quot;winit;vte&quot; alacritty -vvv</i></p> <p><b>renderer</b> = <i>&quot;glsl3&quot;</i> | <i>&quot;gles2&quot;</i> | <i>&quot;gles2pure&quot;</i> | <i>&quot;None&quot;</i></p>

<p>Force use of a specific renderer, <i>&quot;None&quot;</i> will use the highest available one.</p><p>Default: <i>&quot;None&quot;</i></p> <p><b>print_events</b> = <i>true</i> | <i>false</i></p>

<p>Log all received window events.</p><p>Default: <i>false</i></p> <p><b>highlight_damage</b> = <i>true</i> | <i>false</i></p>

<p>Highlight window damage information.</p><p>Default: <i>false</i></p> <p><b>prefer_egl</b> = <i>true</i> | <i>false</i></p>

<p>Use EGL as display API if the current platform allows it. Note that transparency may not work with EGL on Linux/BSD.</p><p>Default: <i>false</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-alacritty/">alacritty</a></b>(1), <b><a href="/docs/linux/man/1-alacritty-msg/">alacritty-msg</a></b>(1), <b>alacritty-bindings</b>(5)</p> <h2>BUGS</h2>
<p>Found a bug? Please report it at <i>https://github.com/alacritty/alacritty/issues</i>.</p> <h2>MAINTAINERS</h2>
<ul> <li>Christian Duerr &lt;contact@christianduerr.com&gt;</li> <li>Kirill Chibisov &lt;contact@kchibisov.com&gt;</li>
</ul>
