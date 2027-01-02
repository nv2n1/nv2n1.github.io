---
title: "tofi(5)"
name: "tofi"
section: "5"
letter: "t"
url: "/docs/linux/man/5-tofi/"
description: "tofi – configuration file"
---

<p>tofi – configuration file</p> <h2>DESCRIPTION</h2>
<p>The config file format is basic .ini/.cfg style. Options are set one per line, with the syntax:</p>

<p>option = value</p>
<p>Whitespace is ignored. Values starting or ending with whitespace can be given by enclosing them in double quotes like so:</p>

<p>option = &quot; value &quot;</p>
<p>Lines beginning with # or ; are treated as comments. Section headers of the form [header] are currently ignored. All options and values are case-insensitive, except where not possible (e.g. paths). Later options override earlier options, and command line options override config file options.</p> <h2>SPECIAL OPTIONS</h2>
<p><b>include</b>=<i>path</i></p>
<p>Include the contents of another config file. If <i>path</i> is a relative path, it is interpreted as relative to this config file's path (or the current directory if <b>--include</b> is passed on the command line). Inclusion happens immediately, before the rest of the current file's contents are parsed.</p> <h2>BEHAVIOUR OPTIONS</h2>
<p><b>hide-cursor</b>=<i>true|false</i></p>
<p>Hide the mouse cursor.</p><p>Default: false</p> <p><b>text-cursor</b>=<i>true|false</i></p>
<p>Show a text cursor in the input field.</p><p>Default: false</p> <p><b>history</b>=<i>true|false</i></p>
<p>Sort results by number of usages. By default, this is only effective in the run and drun modes - see the <b>history-file</b> option for more information.</p><p>Default: true</p> <p><b>history-file</b>=<i>path</i></p>
<p>Specify an alternate file to read and store history information from / to. This shouldn't normally be needed, and is intended to facilitate the creation of custom modes. The default value depends on the current mode.</p><p>Defaults:</p> <ul> <li>tofi: None (no history file)</li> <li>tofi-run: <i>$XDG_STATE_HOME/tofi-history</i></li> <li>tofi-drun: <i>$XDG_STATE_HOME/tofi-drun-history</i></li>
</ul> <p><b>fuzzy-match</b>=<i>true|false</i></p>
<p>If true, searching is performed via a simple fuzzy matching algorithm. If false, substring matching is used, weighted to favour matches closer to the beginning of the string.</p><p>Default: false</p> <p><b>require-match</b>=<i>true|false</i></p>
<p>If true, require a match to allow a selection to be made. If false, making a selection with no matches will print input to stdout. In drun mode, this is always true.</p><p>Default: true</p> <p><b>auto-accept-single</b>=<i>true|false</i></p>
<p>If true, automatically accept a result if it is the only one remaining. If there's only one result on startup, window creation is skipped altogether.</p><p>Default: false</p> <p><b>hide-input</b>=<i>true|false</i></p>
<p>If true, typed input will be hidden, and what is displayed (if anything) is determined by the <b>hidden-character</b> option.</p><p>Default: false</p> <p><b>hidden-character</b>=<i>char</i></p>
<p>Replace displayed input characters with <i>char</i>. If <i>char</i> is set to the empty string, input will be completely hidden. This option only has an effect when <b>hide-input</b> is set to true.</p><p>Default: *</p> <p><b>drun-launch</b>=<i>true|false</i></p>
<p>If true, directly launch applications on selection when in drun mode. Otherwise, just print the Exec line of the .desktop file to stdout.</p><p>Default: false</p> <p><b>terminal</b>=<i>command</i></p>
<p>The terminal to run terminal programs in when in drun mode. <i>command</i> will be prepended to the the application's command line. This option has no effect if <b>drun-launch</b> is set to true.</p><p>Default: the value of the TERMINAL environment variable</p> <p><b>drun-print-exec</b>=<i>true|false</i></p>
<p><b>WARNING</b>: This option does nothing, and may be removed in a future version of tofi.</p><p>Default: true</p> <p><b>late-keyboard-init</b>=<i>true|false</i></p>
<p>Delay keyboard initialisation until after the first draw to screen. This option is experimental, and will cause tofi to miss keypresses for a short time after launch. The only reason to use this option is performance on slow systems.</p><p>Default: false</p> <p><b>multi-instance</b>=<i>true|false</i></p>
<p>If true, allow multiple simultaneous processes. If false, create a lock file on startup to prevent multiple instances from running simultaneously.</p><p>Default: false</p> <p><b>ascii-input</b>=<i>true|false</i></p>
<p>Assume input is plain ASCII, and disable some Unicode handling functions. This is faster, but means e.g. a search for &quot;e&quot; will not match &quot;é&quot;.</p><p>Default: false</p> <h2>STYLE OPTIONS</h2>
<p><b>font</b>=<i>font</i></p>
<p>Font to use. If <i>font</i> is a path to a font file, <b>tofi</b> will not have to use Pango or Fontconfig. This greatly speeds up startup, but any characters not in the chosen font will fail to render.</p><p>If a path is not given, <i>font</i> is interpreted as a font name in Pango format.</p>
<p>Default: &quot;Sans&quot;</p> <p><b>font-size</b>=<i>pt</i></p>
<p>Point size of text.</p><p>Default: 24</p> <p><b>font-features</b>=<i>features</i></p>
<p>Comma separated list of OpenType font feature settings to apply. The format is similar to the CSS &quot;font-feature-settings&quot; property. For example, &quot;smcp, c2sc&quot; will turn all text into small caps (if supported by the chosen font).</p><p>Default: &quot;&quot;</p> <p><b>font-variations</b>=<i>variations</i></p>
<p>Comma separated list of OpenType font variation settings to apply. The format is similar to the CSS &quot;font-variation-settings&quot; property. For example, &quot;wght 900&quot; will set the weight of a variable font to 900 (if supported by the chosen font).</p><p>Default: &quot;&quot;</p> <p><b>background-color</b>=<i>color</i></p>
<p>Color of the background. See <b>COLORS</b> for more information.</p><p>Default: #1B1D1E</p> <p><b>outline-width</b>=<i>px</i></p>
<p>Width of the border outlines.</p><p>Default: 4</p> <p><b>outline-color</b>=<i>color</i></p>
<p>Color of the border outlines. See <b>COLORS</b> for more information.</p><p>Default: #080800</p> <p><b>border-width</b>=<i>px</i></p>
<p>Width of the border.</p><p>Default: 12</p> <p><b>border-color</b>=<i>color</i></p>
<p>Color of the border. See <b>COLORS</b> for more information.</p><p>Default: #F92672</p> <p><b>text-color</b>=<i>color</i></p>
<p>Color of text. See <b>COLORS</b> for more information.</p><p>Default: #FFFFFF</p> <p><b>prompt-text</b>=<i>string</i></p>
<p>Prompt text.</p><p>Default: &quot;run: &quot;</p> <p><b>prompt-padding</b>=<i>px</i></p>
<p>Extra horizontal padding between prompt and input.</p><p>Default: 0</p> <p><b>prompt-color</b>=<i>color</i></p>
<p>Color of prompt text. See <b>COLORS</b> for more information.</p><p>Default: Same as <b>text-color</b></p> <p><b>prompt-background</b>=<i>color</i></p>
<p>Background color of prompt. See <b>COLORS</b> for more information.</p><p>Default: #00000000</p> <p><b>prompt-background-padding</b>=<i>directional</i></p>
<p>Extra padding of the prompt background. See <b>DIRECTIONAL VALUES</b> for more information.</p><p>Default: 0</p> <p><b>prompt-background-corner-radius</b>=<i>px</i></p>
<p>Corner radius of the prompt background.</p><p>Default: 0</p> <p><b>placeholder-text</b>=<i>string</i></p>
<p>Placeholder input text.</p><p>Default: &quot;&quot;</p> <p><b>placeholder-color</b>=<i>color</i></p>
<p>Color of placeholder input text. See <b>COLORS</b> for more information.</p><p>Default: #FFFFFFA8</p> <p><b>placeholder-background</b>=<i>color</i></p>
<p>Background color of placeholder input text. See <b>COLORS</b> for more information.</p><p>Default: #00000000</p> <p><b>placeholder-background-padding</b>=<i>directional</i></p>
<p>Extra padding of the placeholder input text background. See <b>DIRECTIONAL VALUES</b> for more information.</p><p>Default: 0</p> <p><b>placeholder-background-corner-radius</b>=<i>px</i></p>
<p>Corner radius of the placeholder input text background.</p><p>Default: 0</p> <p><b>input-color</b>=<i>color</i></p>
<p>Color of input text. See <b>COLORS</b> for more information.</p><p>Default: Same as <b>text-color</b></p> <p><b>input-background</b>=<i>color</i></p>
<p>Background color of input. See <b>COLORS</b> for more information.</p><p>Default: #00000000</p> <p><b>input-background-padding</b>=<i>directional</i></p>
<p>Extra padding of the input background. See <b>DIRECTIONAL VALUES</b> for more information.</p><p>Default: 0</p> <p><b>input-background-corner-radius</b>=<i>px</i></p>
<p>Corner radius of the input background.</p><p>Default: 0</p> <p><b>text-cursor-style</b>=<i>bar|block|underscore</i></p>
<p>Style of the text cursor (if shown).</p><p>Default: bar</p> <p><b>text-cursor-color</b>=<i>color</i></p>
<p>Color of the text cursor.</p><p>Default: same as <b>input-color</b></p> <p><b>text-cursor-background</b>=<i>color</i></p>
<p>Color of text behind the text cursor when <b>text-cursor-style</b>=block.</p><p>Default: same as <b>background-color</b></p> <p><b>text-cursor-corner-radius</b>=<i>px</i></p>
<p>Corner radius of the text cursor.</p><p>Default: 0</p> <p><b>text-cursor-thickness</b>=<i>px</i></p>
<p>Thickness of the bar and underscore text cursors.</p><p>Default: font-dependent when <b>text-cursor-style</b>=underscore, 2 otherwise.</p> <p><b>default-result-color</b>=<i>color</i></p>
<p>Default color of result text. See <b>COLORS</b> for more information.</p><p>Default: Same as <b>text-color</b></p> <p><b>default-result-background</b>=<i>color</i></p>
<p>Default background color of results. See <b>COLORS</b> for more information.</p><p>Default: #00000000</p> <p><b>default-result-background-padding</b>=<i>directional</i></p>
<p>Default extra padding of result backgrounds. See <b>DIRECTIONAL VALUES</b> for more information.</p><p>Default: 0</p> <p><b>default-result-background-corner-radius</b>=<i>px</i></p>
<p>Default corner radius of result backgrounds.</p><p>Default: 0</p> <p><b>alternate-result-color</b>=<i>color</i></p>
<p>Color of alternate (even-numbered) result text. See <b>COLORS</b> for more information.</p><p>Default: same as <b>default-result-color</b></p> <p><b>alternate-result-background</b>=<i>color</i></p>
<p>Background color of alternate (even-numbered) results. See <b>COLORS</b> for more information.</p><p>Default: same as <b>default-result-background</b></p> <p><b>alternate-result-background-padding</b>=<i>directional</i></p>
<p>Extra padding of alternate (even-numbered) result backgrounds. See <b>DIRECTIONAL VALUES</b> for more information.</p><p>Default: same as <b>default-result-background-padding</b></p> <p><b>alternate-result-background-corner-radius</b>=<i>px</i></p>
<p>Corner radius of alternate (even-numbered) result backgrounds.</p><p>Default: same as <b>default-result-background-corner-radius</b></p> <p><b>num-results</b>=<i>n</i></p>
<p>Maximum number of results to display. If <i>n</i> = 0, tofi will draw as many results as it can fit in the window.</p><p>Default: 0</p> <p><b>selection-color</b>=<i>color</i></p>
<p>Color of selected result. See <b>COLORS</b> for more information.</p><p>Default: #F92672</p> <p><b>selection-match-color</b>=<i>color</i></p>
<p>Color of the matching portion of the selected result. This will not always be shown if the <b>fuzzy-match</b> option is set to true. Any color that is fully transparent (alpha = 0) will disable this highlighting. See <b>COLORS</b> for more information.</p><p>Default: #00000000</p> <p><b>selection-padding</b>=<i>px</i></p>
<p><b>WARNING</b>: This option is deprecated, and will be removed in a future version of tofi. You should use the <b>selection-background-padding</b> option instead.</p><p>Extra horizontal padding of the selection background. If <i>px</i> = -1, the padding will fill the whole window width.</p>
<p>Default: 0</p> <p><b>selection-background</b>=<i>color</i></p>
<p>Background color of selected result. See <b>COLORS</b> for more information.</p><p>Default: #00000000</p> <p><b>selection-background-padding</b>=<i>directional</i></p>
<p>Extra padding of the selected result background. See <b>DIRECTIONAL</b> <b>VALUES</b> for more information.</p><p>Default: 0</p> <p><b>selection-background-corner-radius</b>=<i>px</i></p>
<p>Corner radius of the selected result background. Default: 0</p>
<p><b>result-spacing</b>=<i>px</i></p>
<p>Spacing between results. Can be negative.</p><p>Default: 0</p> <p><b>min-input-width</b>=<i>px</i></p>
<p>Minimum width of input in horizontal mode.</p><p>Default: 0</p> <p><b>width</b>=<i>px|%</i></p>
<p>Width of the window. See <b>PERCENTAGE VALUES</b> for more information.</p><p>Default: 1280</p> <p><b>height</b>=<i>px|%</i></p>
<p>Height of the window. See <b>PERCENTAGE VALUES</b> for more information.</p><p>Default: 720</p> <p><b>corner-radius</b>=<i>px</i></p>
<p>Radius of the window corners.</p><p>Default: 0</p> <p><b>anchor</b>=<i>position</i></p>
<p>Location on screen to anchor the window. Supported values are <i>top-left</i>, <i>top</i>, <i>top-right</i>, <i>right</i>, <i>bottom-right</i>, <i>bottom</i>, <i>bottom-left</i>, <i>left</i>, and <i>center</i>.</p><p>Default: center</p> <p><b>exclusive-zone</b>=<i>-1|px|%</i></p>
<p>Set the size of the exclusive zone. A value of -1 means ignore exclusive zones completely. A value of 0 will move tofi out of the way of other windows' exclusive zones. A value greater than 0 will set that much space as an exclusive zone. Values greater than 0 are only meaningful when tofi is anchored to a single edge.</p><p>Default: -1</p> <p><b>output</b>=<i>name</i></p>
<p>The name of the output to appear on, if multiple outputs are present. If empty, the compositor will choose which output to display the window on (usually the currently focused output).</p><p>Default: &quot;&quot;</p> <p><b>scale</b>=<i>true|false</i></p>
<p>Scale the window by the output's scale factor.</p><p>Default: true</p> <p><b>margin-top</b>=<i>px|%</i></p>
<p>Offset from top of screen. See <b>PERCENTAGE VALUES</b> for more information. Only has an effect when anchored to the top of the screen.</p><p>Default: 0</p> <p><b>margin-bottom</b>=<i>px|%</i></p>
<p>Offset from bottom of screen. See <b>PERCENTAGE VALUES</b> for more information. Only has an effect when anchored to the bottom of the screen.</p><p>Default: 0</p> <p><b>margin-left</b>=<i>px|%</i></p>
<p>Offset from left of screen. See <b>PERCENTAGE VALUES</b> for more information. Only has an effect when anchored to the left of the screen.</p><p>Default: 0</p> <p><b>margin-right</b>=<i>px|%</i></p>
<p>Offset from right of screen. See <b>PERCENTAGE VALUES</b> for more information. Only has an effect when anchored to the right of the screen.</p><p>Default: 0</p> <p><b>padding-top</b>=<i>px|%</i></p>
<p>Padding between top border and text. See <b>PERCENTAGE VALUES</b> for more information.</p><p>Default: 8</p> <p><b>padding-bottom</b>=<i>px|%</i></p>
<p>Padding between bottom border and text. See <b>PERCENTAGE VALUES</b> for more information.</p><p>Default: 8</p> <p><b>padding-left</b>=<i>px|%</i></p>
<p>Padding between left border and text. See <b>PERCENTAGE VALUES</b> for more information.</p><p>Default: 8</p> <p><b>padding-right</b>=<i>px|%</i></p>
<p>Padding between right border and text. See <b>PERCENTAGE VALUES</b> for more information.</p><p>Default: 8</p> <p><b>clip-to-padding</b>=<i>true|false</i></p>
<p>Whether to clip text drawing to be within the specified padding. This is mostly important for allowing text to be inset from the border, while still allowing text backgrounds to reach right to the edge.</p><p>Default: true</p> <p><b>horizontal</b>=<i>true|false</i></p>
<p>List results horizontally.</p><p>Default: false</p> <p><b>hint-font</b>=<i>true|false</i></p>
<p>Perform font hinting. Only applies when a path to a font has been specified via <b>font</b>. Disabling font hinting speeds up text rendering appreciably, but will likely look poor at small font pixel sizes.</p><p>Default: true</p> <h2>COLORS</h2>
<p>Colors can be specified in the form <i>RGB</i>, <i>RGBA</i>, <i>RRGGBB</i> or <i>RRGGBBAA</i>, optionally prefixed with a hash (#).</p> <h2>PERCENTAGE VALUES</h2>
<p>Some pixel values can optionally have a % suffix, like so:</p>

<p>width = 50%</p>
<p>This will be interpreted as a percentage of the screen resolution in the relevant direction.</p> <h2>DIRECTIONAL VALUES</h2>
<p>The background box padding of a type of text can be specified by one to four comma separated values, with meanings similar to the CSS padding property:</p>

<ul> <li>One value sets all edges.</li> <li>Two values set (top &amp; bottom), (left &amp; right) edges.</li> <li>Three values set (top), (left &amp; right), (bottom) edges.</li> <li>Four values set (top), (right), (bottom), (left) edges.</li>
</ul>
<p>Specifying -1 for any of the values will pad as far as possible in that direction.</p> <h2>AUTHORS</h2>
<p>Philip Jones &lt;philj56@gmail.com&gt;</p> <h2>SEE ALSO</h2>
<p><b>tofi</b>(1), <b><a href="/docs/linux/man/1-dmenu/">dmenu</a></b>(1) <b>rofi</b>(1)</p>
