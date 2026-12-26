---
title: "fzf(1)"
name: "fzf"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fzf/"
description: "fzf – a command-line fuzzy finder"
---

<p>fzf – a command-line fuzzy finder</p>
 <h2>SYNOPSIS</h2>
<pre><code>fzf [options]</code></pre><h2>DESCRIPTION</h2>
<p>fzf is an interactive filter program for any kind of list.</p>
<p>It implements a &quot;fuzzy&quot; matching algorithm, so you can quickly type in patterns with omitted characters and still get the results you want.</p>
 <h2>OPTIONS</h2> <h3>NOTE</h3>
<dl> 
<dt>Most long options have the opposite version with <b>--no-</b> prefix.</dt> 

</dl> <h3>SEARCH</h3>
<dl> 
<dt><b>-x, --extended</b></dt> 
<dd>Extended-search mode. Enabled by default. You can disable it with <b>+x</b> or <b>--no-extended</b>.</dd> 
<dt><b>-e, --exact</b></dt> 
<dd>Enable exact-match</dd> 
<dt><b>-i, --ignore-case</b></dt> 
<dd>Case-insensitive match (default: smart-case match)</dd> 
<dt><b>+i, --no-ignore-case</b></dt> 
<dd>Case-sensitive match</dd> 
<dt><b>--smart-case</b></dt> 
<dd>Smart-case match (default). In this mode, the search is case-insensitive by default, but it becomes case-sensitive if the query contains any uppercase letters.</dd> 
<dt><b>--literal</b></dt> 
<dd>Do not normalize latin script letters for matching.</dd> 
<dt><b>--scheme=</b><i>SCHEME</i></dt> 
<dd>Choose scoring scheme tailored for different types of input.  </dd>
</dl>
<p><b>default</b></p><p>Generic scoring scheme designed to work well with any type of input.</p> 
<p><b>path</b></p><p>Additional bonus point is only given to the characters after path separator. You might want to choose this scheme over <b>default</b> if you have many files with spaces in their paths. This also sets <b>--tiebreak=pathname,length</b>, to prioritize matches occurring in the tail element of a file path.</p> 
<p><b>history</b></p><p>Scoring scheme well suited for command history or any input where chronological ordering is important. No additional bonus points are given so that we give more weight to the chronological ordering. This also sets <b>--tiebreak=index</b>.</p> 
<p>fzf chooses <b>path</b> scheme when the input is a TTY device, where fzf would start its built-in walker or run <b>$FZF_DEFAULT_COMMAND</b>, and there is no <b>reload</b> or <b>transform</b> action bound to <b>start</b> event. Otherwise, it chooses <b>default</b> scheme.</p>

<dl> 
<dt><b>--algo=</b><i>TYPE</i></dt> 
<dd>Fuzzy matching algorithm (default: v2) <p><b>v2</b> Optimal scoring algorithm (quality) <br/> <b>v1</b> Faster but not guaranteed to find the optimal result (performance)</p>  </dd> 
<dt><b>-n, --nth=</b><i>N[,..]</i></dt> 
<dd>Comma-separated list of field index expressions for limiting search scope. See <b>FIELD INDEX EXPRESSION</b> for the details. When you use this option with <b>--with-nth</b>, the field index expressions are calculated against the transformed lines (unlike in <b>--preview</b> where fields are extracted from the original lines) because fzf doesn't allow searching against the hidden fields.</dd> 
<dt><b>--with-nth=</b><i>N[,..] or TEMPLATE</i></dt> 
<dd>Transform the presentation of each line using the field index expressions. For advanced transformation, you can provide a template containing field index expressions in curly braces. When you use a template, the trailing delimiter is stripped from each expression, giving you more control over the output. <b>{n}</b> in template evaluates to the zero-based ordinal index of the line.  </dd>
</dl>
<p>e.g.
<br/> # Single expression: drop the first field
<br/> echo foo bar baz | fzf --with-nth 2..</p><p> <br/> # Use template to rearrange fields <br/> echo foo,bar,baz | fzf --delimiter , --with-nth '{n},{1},{3},{2},{1..2}'</p> <p><b>change-with-nth</b> action is only available when <b>--with-nth</b> is set. When <b>--with-nth</b> is used, fzf retains the original input lines in memory so they can be re-transformed on the fly (e.g. <b>--with-nth ..</b> to keep the original presentation). This increases memory usage, so only use <b>--with-nth</b> when you actually need field transformation.</p> <dl> 
<dt><b>--accept-nth=</b><i>N[,..] or TEMPLATE</i></dt> 
<dd>Define which fields to print on accept. The last delimiter is stripped from the output. For advanced transformation, you can provide a template containing field index expressions in curly braces. When you use a template, the trailing delimiter is stripped from each expression, giving you more control over the output. <b>{n}</b> in template evaluates to the zero-based ordinal index of the line.  </dd>
</dl>
<p>e.g.
<br/> # Single expression
<br/> echo foo bar baz | fzf --accept-nth 2</p><p> <br/> # Template <br/> echo foo bar baz | fzf --accept-nth 'Index: {n}, 1st: {1}, 2nd: {2}, 3rd: {3}'</p> <dl> 
<dt><b>+s, --no-sort</b></dt> 
<dd>Do not sort the result</dd> 
<dt><b>-d, --delimiter=</b><i>STR</i></dt> 
<dd>Field delimiter regex for <b>--nth</b>, <b>--with-nth</b>, and field index expressions (default: AWK-style)</dd> 
<dt><b>--tail=NUM</b></dt> 
<dd>Maximum number of items to keep in memory. This is useful when you want to browse an endless stream of data (e.g. log stream) with fzf while limiting memory usage.  </dd>
</dl>
<p>e.g.
<br/> <b># Interactive filtering of a log stream</b>
<br/>
<b> tail -f *.log | fzf --tail 100000 --tac --no-sort --exact</b></p>
<dl> 
<dt><b>--disabled</b></dt> 
<dd>Do not perform search. With this option, fzf becomes a simple selector interface rather than a &quot;fuzzy finder&quot;. You can later enable the search using <b>enable-search</b> or <b>toggle-search</b> action.</dd> 
<dt><b>--tiebreak=</b><i>CRI[,..]</i></dt> 
<dd>Comma-separated list of sort criteria to apply when the scores are tied. <p><b>length</b> Prefers line with shorter length <br/> <b>chunk</b> Prefers line with shorter matched chunk (delimited by whitespaces) <br/> <b>pathname</b> Prefers line with matched substring in the file name of the path <br/> <b>begin</b> Prefers line with matched substring closer to the beginning <br/> <b>end</b> Prefers line with matched substring closer to the end <br/> <b>index</b> Prefers line that appeared earlier in the input stream</p> <p>- Each criterion should appear only once in the list <br/> - <b>index</b> is only allowed at the end of the list <br/> - <b>index</b> is implicitly appended to the list when not specified <br/> - Default is <b>length</b> (or equivalently <b>length</b>,index) <br/> - If <b>end</b> is found in the list, fzf will scan each line backwards</p> </dd>
</dl> <h3>INPUT/OUTPUT</h3>
<dl> 
<dt><b>--read0</b></dt> 
<dd>Read input delimited by ASCII NUL characters instead of newline characters</dd> 
<dt><b>--print0</b></dt> 
<dd>Print output delimited by ASCII NUL characters instead of newline characters</dd> 
<dt><b>--ansi</b></dt> 
<dd>Enable processing of ANSI color codes</dd> 
<dt><b>--sync</b></dt> 
<dd>Synchronous search for multi-staged filtering. If specified, fzf will launch the finder only after the input stream is complete and the initial filtering and the associated actions (bound to any of <b>start</b>, <b>load</b>, <b>result</b>, <b>result-final</b>, or <b>focus</b>) are complete.  </dd>
</dl>
<p>e.g. <b># Avoid rendering both fzf instances at the same time</b>
<br/>
<b> fzf --multi | fzf --sync</b></p><p> <br/> # fzf will not render intermediate states <br/> (sleep 1; seq 1000000; sleep 1) | <br/> fzf --sync --query 5 --listen --bind start:up,load:up,result:up,focus:change-header:Ready</p> <dl> 
<dt><b>--no-tty-default</b></dt> 
<dd>Make fzf search for the current TTY device via standard error instead of defaulting to <b>/dev/tty</b>. This option avoids issues when launching emacsclient from within fzf. Alternatively, you can change the default TTY device by setting <b>--tty-default=DEVICE_NAME</b>.  </dd>
</dl> <h3>GLOBAL STYLE</h3>
<dl> 
<dt><b>--style=</b><i>PRESET</i></dt> 
<dd>Apply a style preset [default|minimal|full[:BORDER_STYLE]]</dd> 
<dt><b>--color=</b><i>[BASE_SCHEME][,COLOR_NAME[:ANSI_COLOR][:ANSI_ATTRIBUTES]]...</i></dt> 
<dd>Color configuration. The name of the base color scheme is followed by custom color mappings. Each entry is separated by a comma and/or whitespaces.  </dd>
</dl>
<p><b>BASE SCHEME:</b>
<br/> (default: <b>dark</b> on 256-color terminal, otherwise <b>base16</b>; If <b>NO_COLOR</b> is set, <b>bw</b>)</p><p> <br/> <b>dark </b>Color scheme for dark terminal <br/> <b>light </b>Color scheme for light terminal <br/> <b>base16 </b>Color scheme using base 16 colors (alias: <b>16</b>) <br/> <b>bw </b>No colors (equivalent to <b>--no-color</b>)</p>
<p><b>COLOR NAMES:</b> <br/> <b>fg </b>Text <br/> <b>list-fg </b>Text in the list section <br/> <b>selected-fg </b>Selected line text <br/> <b>preview-fg </b>Preview window text <br/> <b>bg </b>Background <br/> <b>list-bg </b>List section background <br/> <b>selected-bg </b>Selected line background <br/> <b>preview-bg </b>Preview window background <br/> <b>input-bg </b>Input window background <br/> <b>header-bg </b>Header window background <br/> <b>footer-bg </b>Footer window background <br/> <b>hl </b>Highlighted substrings <br/> <b>selected-hl </b>Highlighted substrings in the selected line <br/> <b>current-fg (fg+) </b>Text (current line) <br/> <b>current-bg (bg+) </b>Background (current line) <br/> <b>gutter </b>Gutter on the left <br/> <b>current-hl (hl+) </b>Highlighted substrings (current line) <br/> <b>alt-bg </b>Alternate background color to create striped lines <br/> <b>alt-gutter </b>Alternate gutter color to create the striped pattern <br/> <b>query (input-fg) </b>Query string <br/> <b>ghost </b>Ghost text (<b>--ghost</b>, <b>dim</b> applied by default) <br/> <b>disabled </b>Query string when search is disabled (<b>--disabled</b>) <br/> <b>info </b>Info line (match counters) <br/> <b>border </b>Border around the window (<b>--border</b> and <b>--preview</b>) <br/> <b>list-border </b>Border around the list section (<b>--list-border</b>) <br/> <b>scrollbar </b>Scrollbar <br/> <b>separator </b>Horizontal separator on info line <br/> <b>gap-line </b>Horizontal line on each gap <br/> <b>preview-border </b>Border around the preview window (<b>--preview</b>) <br/> <b>preview-scrollbar </b>Scrollbar <br/> <b>input-border </b>Border around the input window (<b>--input-border</b>) <br/> <b>header-border </b>Border around the header window (<b>--header-border</b>) <br/> <b>footer-border </b>Border around the footer window (<b>--footer-border</b>) <br/> <b>label </b>Border label (<b>--border-label</b>, <b>--list-label</b>, <b>--input-label</b>, and <b>--preview-label</b>) <br/> <b>list-label </b>Border label of the list section (<b>--list-label</b>) <br/> <b>preview-label </b>Border label of the preview window (<b>--preview-label</b>) <br/> <b>input-label </b>Border label of the input window (<b>--input-label</b>) <br/> <b>header-label </b>Border label of the header window (<b>--header-label</b>) <br/> <b>footer-label </b>Border label of the footer window (<b>--footer-label</b>) <br/> <b>prompt </b>Prompt <br/> <b>pointer </b>Pointer to the current line <br/> <b>marker </b>Multi-select marker <br/> <b>spinner </b>Streaming input indicator <br/> <b>header (header-fg) </b>Header <br/> <b>footer (footer-fg) </b>Footer <br/> <b>nth </b>Parts of the line specified by <b>--nth</b> (only supports attributes) <br/> <b>nomatch </b>Non-matching items in raw mode (default: <b>dim</b>)</p>
<p><b>ANSI COLORS:</b> <br/> <b>-1 </b>Default terminal foreground/background color <br/> <b> </b>(or the original color of the text) <br/> <b>0 ~ 15 </b>16 base colors <br/> <b>black</b> <br/> <b>red</b> <br/> <b>green</b> <br/> <b>yellow</b> <br/> <b>blue</b> <br/> <b>magenta</b> <br/> <b>cyan</b> <br/> <b>white</b> <br/> <b>bright-black</b> (gray | grey) <br/> <b>bright-red</b> <br/> <b>bright-green</b> <br/> <b>bright-yellow</b> <br/> <b>bright-blue</b> <br/> <b>bright-magenta</b> <br/> <b>bright-cyan</b> <br/> <b>bright-white</b> <br/> <b>16 ~ 255 </b>ANSI 256 colors <br/> <b>#rrggbb </b>24-bit colors</p>
<p><b>ANSI ATTRIBUTES: (Only applies to foreground colors)</b> <br/> <b>regular </b>Clear previously set attributes; should precede the other ones <br/> <b>strip </b>Remove colors <br/> <b>bold</b> <br/> <b>underline</b> <br/> <b>underline-double</b> <br/> <b>underline-curly</b> <br/> <b>underline-dotted</b> <br/> <b>underline-dashed</b> <br/> <b>reverse</b> <br/> <b>dim</b> <br/> <b>italic</b> <br/> <b>strikethrough</b></p>
<p><b>EXAMPLES:</b></p>
<p> <br/> <b># Seoul256 theme with 8-bit colors</b> <br/> <b> # (https://github.com/junegunn/seoul256.vim)</b> <br/> <b> fzf --color='bg:237,bg+:236,info:143,border:240,spinner:108' \</b> <br/> <b> --color='hl:65,fg:252,header:65,fg+:252' \</b> <br/> <b> --color='pointer:161,marker:168,prompt:110,hl+:108'</b></p>
<p> <br/> # Seoul256 theme with 24-bit colors <br/> fzf --color='bg:#4B4B4B,bg+:#3F3F3F,info:#BDBB72,border:#6B6B6B,spinner:#98BC99' \ <br/> --color='hl:#719872,fg:#D9D9D9,header:#719872,fg+:#D9D9D9' \ <br/> --color='pointer:#E12672,marker:#E17899,prompt:#98BEDE,hl+:#98BC99'</p>
<p> <br/> # Seoul256 light theme with 24-bit colors, each entry separated by whitespaces <br/> fzf --style full --color=' <br/> fg:#616161 fg+:#616161 <br/> bg:#ffffff bg+:#e9e9e9 alt-bg:#f1f1f1 <br/> hl:#719872 hl+:#719899 <br/> pointer:#e12672 marker:#e17899 <br/> header:#719872 <br/> spinner:#719899 info:#727100 <br/> prompt:#0099bd query:#616161 <br/> border:#e1e1e1 <br/> '</p> <dl> 
<dt><b>--no-color</b></dt> 
<dd>Disable colors</dd> 
<dt><b>--no-bold</b></dt> 
<dd>Do not use bold text</dd> 
<dt><b>--black</b></dt> 
<dd>Use black background  </dd>
</dl> <h3>DISPLAY MODE</h3>
<dl> 
<dt><b>--height=</b><i>[~][-]HEIGHT[%]</i></dt> 
<dd>Display fzf window below the cursor with the given height instead of using the full screen. <p>If a negative value is specified, the height is calculated as the terminal height minus the given value.</p> <p> <br/> fzf --height=-1</p> <p>When prefixed with <b>~</b>, fzf will automatically determine the height in the range according to the input size. You can combine <b>~</b> with a negative value.</p> <p> <br/> # Will not take up 100% of the screen <br/> seq 5 | fzf --height=~100%</p> <p> <br/> # Adapt to input size, up to terminal height minus 1 <br/> seq 5 | fzf --height=~-1</p> <p>Adaptive height has the following limitations: <br/> * Cannot be used with top/bottom margin and padding given in percent size <br/> * It will not find the right size when there are multi-line items</p>  </dd> 
<dt><b>--min-height=</b><i>HEIGHT[+]</i></dt> 
<dd>Minimum height when <b>--height</b> is given as a percentage. Add <b>+</b> to automatically increase the value according to the other layout options so that the specified number of items are visible in the list section (default: <b>10+</b>). Ignored when <b>--height</b> is not specified or set as an absolute value.</dd> 
<dt><b>--popup</b><i>[=[center|top|bottom|left|right][,SIZE[%]][,SIZE[%]][,border-native]]</i></dt> 
<dd>Start fzf in a tmux or Zellij floating pane (default <b>center,50%</b>). Requires tmux 3.3+ or Zellij 0.44+. This option is ignored if you are not running fzf inside tmux or Zellij. <b>--tmux</b> is an alias for this option. <p>On tmux 3.7 or above and on Zellij, the floating pane is not modal; you can switch to other panes and windows while fzf is running, and move and resize the pane with the mouse. The native border of the pane is the handle for moving and resizing it, so it is used by default and <b>border-native</b> is implied. On tmux, <b>--border-label</b> is set as the title of the pane, and is displayed on the border if <b>pane-border-status</b> is enabled in tmux (<b>--border-label-pos</b> is ignored).</p> <p>fzf draws its own border instead when a border style is explicitly specified with <b>--border</b>, so that it is the only border shown. <b>none</b> and <b>line</b> are treated as no border. Give <b>border-native</b> to keep the native border nonetheless. On tmux, the fzf-drawn border is shown in a modal popup, since the native border of a tmux floating pane cannot be removed; this is also the case on tmux versions below 3.7.</p> <p>e.g. <br/> <b># Popup in the center with 70% width and height</b> <br/> <b> fzf --popup 70%</b></p> <p> <br/> # Popup on the left with 40% width and 100% height <br/> fzf --popup right,40%</p> <p> <br/> # Popup on the bottom with 100% width and 30% height <br/> fzf --popup bottom,30%</p> <p> <br/> # Popup on the top with 80% width and 40% height <br/> fzf --popup top,80%,40%</p> <p> <br/> # Popup with a native tmux or Zellij border in the center with 80% width and height <br/> fzf --popup center,80%,border-native</p>  </dd>
</dl> <h3>LAYOUT</h3>
<dl> 
<dt><b>--layout=</b><i>LAYOUT</i></dt> 
<dd>Choose the layout (default: default) <p><b>default</b> Display from the bottom of the screen <br/> <b>reverse</b> Display from the top of the screen <br/> <b>reverse-list</b> Display from the top of the screen, prompt at the bottom</p>  </dd> 
<dt><b>--reverse</b></dt> 
<dd>A synonym for <b>--layout=reverse</b><b></b>  </dd> 
<dt><b>--margin=</b><i>MARGIN</i></dt> 
<dd>Comma-separated expression for margins around the finder.  </dd>
</dl>
<p><b>TRBL</b> Same margin for top, right, bottom, and left
<br/>
<b>TB,RL</b> Vertical, horizontal margin
<br/>
<b>T,RL,B</b> Top, horizontal, bottom margin
<br/>
<b>T,R,B,L</b> Top, right, bottom, left margin</p><p>Each part can be given in absolute number or in percentage relative to the terminal size with <b>%</b> suffix.</p>
<p>e.g. <br/> <b>fzf --margin 10%</b> <br/> <b> fzf --margin 1,5%</b></p> <dl> 
<dt><b>--padding=</b><i>PADDING</i></dt> 
<dd>Comma-separated expression for padding inside the border. Padding is distinguishable from margin only when <b>--border</b> option is used. <p>e.g. <br/> <b>fzf --margin 5% --padding 5% --border --preview 'cat {}' \</b> <br/> <b> --color bg:#222222,preview-bg:#333333</b></p>  </dd>
</dl>
<p><b>TRBL</b> Same padding for top, right, bottom, and left
<br/>
<b>TB,RL</b> Vertical, horizontal padding
<br/>
<b>T,RL,B</b> Top, horizontal, bottom padding
<br/>
<b>T,R,B,L</b> Top, right, bottom, left padding
</p>

<dl> 
<dt><b>--border</b><i>[=STYLE]</i></dt> 
<dd>Draw border around the finder <p><b>rounded</b> Border with rounded corners (default) <br/> <b>sharp</b> Border with sharp corners <br/> <b>bold</b> Border with bold lines <br/> <b>double</b> Border with double lines <br/> <b>dashed</b> Border with dashed lines and rounded corners <br/> <b>block</b> Border using block elements; suitable when using different background colors <br/> <b>thinblock</b> Border using legacy computing symbols; may not be displayed on some terminals <br/> <b>horizontal</b> Horizontal lines above and below the finder <br/> <b>vertical</b> Vertical lines on each side of the finder <br/> <b>line</b> Single line border (position automatically determined) <br/> <b>top</b> (up) <br/> <b>bottom</b> (down) <br/> <b>left</b> <br/> <b>right</b> <br/> <b>none</b></p> <p>If you use a terminal emulator where each box-drawing character takes 2 columns, try setting <b>--ambidouble</b>. If the border is still not properly rendered, set <b>--no-unicode</b>.</p> <p><b>line</b> style draws a single separator line at the top when <b>--height</b> is used.</p>  </dd> 
<dt><b>--border-label</b><i>[=LABEL]</i></dt> 
<dd>Label to print on the horizontal border line. Should be used with one of the following <b>--border</b> options. <p><b>* rounded</b> <br/> <b>* sharp</b> <br/> <b>* bold</b> <br/> <b>* double</b> <br/> <b>* horizontal</b> <br/> <b>* top</b> (up) <br/> <b>* bottom</b> (down)</p> <p>e.g. <br/> <b># ANSI color codes are supported</b> <br/> <b> # (with https://github.com/busyloop/lolcat)</b> <br/> <b> label=$(curl -s http://metaphorpsum.com/sentences/1 | lolcat -f)</b></p> <p> <br/> # Border label at the center <br/> fzf --height=10 --border --border-label=&quot;╢ $label ╟&quot; --color=label:italic:black</p> <p> <br/> # Left-aligned (positive integer) <br/> fzf --height=10 --border --border-label=&quot;╢ $label ╟&quot; --border-label-pos=3 --color=label:italic:black</p> <p> <br/> # Right-aligned (negative integer) on the bottom line (:bottom) <br/> fzf --height=10 --border --border-label=&quot;╢ $label ╟&quot; --border-label-pos=-3:bottom --color=label:italic:black</p>  </dd> 
<dt><b>--border-label-pos</b><i>[=N[:top|bottom]]</i></dt> 
<dd>Position of the border label on the border line. Specify a positive integer as the column position from the left. Specify a negative integer to right-align the label. Label is printed on the top border line by default, add <b>:bottom</b> to put it on the border line on the bottom. The default value <b>0 (or </b><b>center</b>) will put the label at the center of the border line.  </dd>
</dl> <h3>LIST SECTION</h3>
<dl> 
<dt><b>-m, --multi</b><i>[=MAX]</i></dt> 
<dd>Enable multi-select with tab/shift-tab. It optionally takes an integer argument which denotes the maximum number of items that can be selected.</dd> 
<dt><b>+m, --no-multi</b></dt> 
<dd>Disable multi-select</dd> 
<dt><b>--highlight-line</b></dt> 
<dd>Highlight the whole current line</dd> 
<dt><b>--cycle</b></dt> 
<dd>Enable cyclic scroll</dd> 
<dt><b>--wrap</b><i>[=MODE]</i></dt> 
<dd>Enable line wrap. <i>MODE</i> can be <b>char</b> (default) or <b>word</b>. <b>word</b> mode wraps lines at word boundaries (spaces and tabs) instead of at arbitrary character positions. <b>--wrap-word</b> is a synonym for <b>--wrap=word</b>.</dd> 
<dt><b>--wrap-sign</b><i>=INDICATOR</i></dt> 
<dd>Indicator for wrapped lines. The default is '↳ ' or '&gt; ' depending on <b>--no-unicode</b>.</dd> 
<dt><b>--no-multi-line</b></dt> 
<dd>Disable multi-line display of items when using <b>--read0</b></dd> 
<dt><b>--raw</b></dt> 
<dd>Enable raw mode where non-matching items are also displayed in a dimmed color.</dd> 
<dt><b>--track</b></dt> 
<dd>Make fzf track the current selection when the result list is updated. This can be useful when browsing logs using fzf with sorting disabled. It is not recommended to use this option with <b>--tac</b> as the resulting behavior can be confusing. <p>When <b>--id-nth</b> is also set, fzf enables field-based tracking across <b>reload</b>s. See <b>--id-nth</b> for details.</p> <p>Without <b>--id-nth</b>, <b>--track</b> uses index-based tracking that does not persist across reloads.</p>  </dd>
</dl>
<p>e.g.
<br/> <b># Index-based tracking (does not persist across reloads)</b>
<br/>
<b> git log --oneline --graph --color=always | nl |</b>
<br/>
<b> fzf --ansi --track --no-sort --layout=reverse-list</b></p><p> <br/> <b># Track by first field (e.g. pod name) across reloads</b> <br/> <b> kubectl get pods | fzf --track --id-nth 1 --header-lines=1 \</b> <br/> <b> --bind 'ctrl-r:reload:kubectl get pods'</b></p> <dl> 
<dt><b>--id-nth=</b><i>N[,..]</i></dt> 
<dd>Define item identity fields for cross-reload operations. When set, fzf uses the specified fields to identify items across <b>reload</b> and <b>reload-sync</b>. <p>With <b>--track</b>, fzf extracts the tracking key from the current item using the nth expression and searches for a matching item in the reloaded list. While searching, the UI is blocked (query input and cursor movement are disabled, and the prompt is dimmed). With <b>reload</b>, the blocked state clears as soon as the match is found in the stream. With <b>reload-sync</b>, the blocked state persists until the entire stream is complete. Press <b>Escape</b> or <b>Ctrl-C</b> to cancel the blocked state without quitting fzf.</p> <p>The info line shows <b>+T*</b> (or <b>+t*</b> for one-off tracking) while the search is in progress.</p> <p>With <b>--multi</b>, selected items are preserved across <b>reload-sync</b> by matching their identity fields in the reloaded list.</p>  </dd>
</dl>
<p>e.g.
<br/> <b># Track and preserve selections by pod name across reloads</b>
<br/>
<b> kubectl get pods | fzf --multi --track --id-nth 1 --header-lines=1 \</b>
<br/>
<b> --bind 'ctrl-r:reload-sync:kubectl get pods'</b></p>
<dl> 
<dt><b>--tac</b></dt> 
<dd>Reverse the order of the input  </dd>
</dl>
<p>e.g.
<br/> <b>history | fzf --tac --no-sort</b></p>
<dl> 
<dt><b>--gap</b><i>[=N]</i></dt> 
<dd>Render empty lines between each item</dd> 
<dt><b>--gap-line</b><i>[=STR]</i></dt> 
<dd>The given string will be repeated to draw a horizontal line on each gap (default: '┈' or '-' depending on <b>--no-unicode</b>).</dd> 
<dt><b>--freeze-left=</b><i>N</i></dt> 
<dd>Number of fields to freeze on the left.</dd> 
<dt><b>--freeze-right=</b><i>N</i></dt> 
<dd>Number of fields to freeze on the right.</dd> 
<dt><b>--keep-right</b></dt> 
<dd>Keep the right end of the line visible when it's too long. Effective only when the query string is empty. Use <b>--freeze-right=1</b> instead if you want the last field to be always visible even with a non-empty query.</dd> 
<dt><b>--scroll-off=</b><i>LINES</i></dt> 
<dd>Number of screen lines to keep above or below when scrolling to the top or to the bottom (default: 3).</dd> 
<dt><b>--no-hscroll</b></dt> 
<dd>Disable horizontal scroll</dd> 
<dt><b>--hscroll-off=</b><i>COLS</i></dt> 
<dd>Number of screen columns to keep to the right of the highlighted substring (default: 10). Setting it to a large value will cause the text to be positioned on the center of the screen.</dd> 
<dt><b>--jump-labels=</b><i>CHARS</i></dt> 
<dd>Label characters for <b>jump</b> mode.</dd> 
<dt><b>--gutter=</b><i>CHAR</i></dt> 
<dd>Character used for the gutter column (default: '▌' unless <b>--no-unicode</b> is given)</dd> 
<dt><b>--gutter-raw=</b><i>CHAR</i></dt> 
<dd>Character used for the gutter column in raw mode (default: '▖' unless <b>--no-unicode</b> is given)</dd> 
<dt><b>--pointer=</b><i>STR</i></dt> 
<dd>Pointer to the current line (default: '▌' or '&gt;' depending on <b>--no-unicode</b>)</dd> 
<dt><b>--marker=</b><i>STR</i></dt> 
<dd>Multi-select marker (default: '┃' or '&gt;' depending on <b>--no-unicode</b>)</dd> 
<dt><b>--marker-multi-line=</b><i>STR</i></dt> 
<dd>Multi-select marker for multi-line entries. 3 elements for top, middle, and bottom. (default: '╻┃╹' or '.|'' depending on <b>--no-unicode</b>)</dd> 
<dt><b>--ellipsis=</b><i>STR</i></dt> 
<dd>Ellipsis to show when line is truncated (default: '··')</dd> 
<dt><b>--tabstop=</b><i>SPACES</i></dt> 
<dd>Number of spaces for a tab character (default: 8)</dd> 
<dt><b>--scrollbar=</b><i>CHAR1[CHAR2]</i></dt> 
<dd>Use the given character to render scrollbar. (default: '│' or ':' depending on <b>--no-unicode</b>). The optional <b>CHAR2</b> is used to render scrollbar of the preview window.  </dd> 
<dt><b>--no-scrollbar</b></dt> 
<dd>Do not display scrollbar. A synonym for <b>--scrollbar=''</b><b></b>  </dd> 
<dt><b>--list-border</b><i>[=STYLE]</i></dt> 
<dd>Draw border around the list section. <b>line</b> style is not supported for this border.  </dd> 
<dt><b>--list-label</b><i>[=LABEL]</i></dt> 
<dd>Label to print on the list border  </dd> 
<dt><b>--list-label-pos</b><i>[=N[:top|bottom]]</i></dt> 
<dd>Position of the list label  </dd>
</dl> <h3>INPUT SECTION</h3>
<dl> 
<dt><b>--no-input</b></dt> 
<dd>Disable and hide the input section. You can no longer type in queries. To trigger a search, use <b>search</b> action. You can later show the input section using <b>show-input</b> or <b>toggle-input</b> action, and hide it again using <b>hide-input</b>, or <b>toggle-input</b>.  </dd> 
<dt><b>--prompt=</b><i>STR</i></dt> 
<dd>Input prompt (default: '&gt; ')</dd> 
<dt><b>--info=</b><i>STYLE</i></dt> 
<dd>Determines the display style of the finder info. (e.g. match counter, loading indicator, etc.) <p><b>default</b> On the left end of the horizontal separator <br/> <b>right</b> On the right end of the horizontal separator <br/> <b>hidden</b> Do not display finder info <br/> <b>inline</b> After the prompt with the default prefix ' &lt; ' <br/> <b>inline:PREFIX</b> After the prompt with a non-default prefix <br/> <b>inline-right</b> On the right end of the prompt line <br/> <b>inline-right:PREFIX</b> On the right end of the prompt line with a custom prefix</p>  </dd> 
<dt><b>--info-command=</b><i>COMMAND</i></dt> 
<dd>Command to generate the finder info line. The command runs synchronously and blocks the UI until completion, so make sure that it's fast. ANSI color codes are supported. <b>$FZF_INFO</b> variable is set to the original info text. For additional environment variables available to the command, see the section ENVIRONMENT VARIABLES EXPORTED TO CHILD PROCESSES. <p>e.g. <br/> <b># Prepend the current cursor position in yellow</b> <br/> <b> fzf --info-command='printf &quot;\x1b[33;1m$FZF_POS\x1b[m/$FZF_INFO 💛&quot;'</b></p>  </dd> 
<dt><b>--no-info</b></dt> 
<dd>A synonym for <b>--info=hidden</b><b></b>  </dd> 
<dt><b>--separator=</b><i>STR</i></dt> 
<dd>The given string will be repeated to form the horizontal separator on the info line (default: '─' or '-' depending on <b>--no-unicode</b>). <p>Unless explicitly specified, the separator is not displayed if the input section is already visually separated from the list section by a border line (e.g. <b>--input-border</b> or <b>--header-border</b>).</p> <p>ANSI color codes are supported.</p>  </dd> 
<dt><b>--no-separator</b></dt> 
<dd>Do not display horizontal separator on the info line. A synonym for <b>--separator=''</b><b></b>  </dd> 
<dt><b>--ghost=</b><i>TEXT</i></dt> 
<dd>Ghost text to display when the input is empty  </dd> 
<dt><b>--filepath-word</b></dt> 
<dd>Make word-wise movements and actions respect path separators. The following actions are affected: <p><b>backward-kill-word</b> <br/> <b>backward-word</b> <br/> <b>forward-word</b> <br/> <b>kill-word</b></p> </dd> 
<dt><b>--input-border</b><i>[=STYLE]</i></dt> 
<dd>Draw border around the input section. <b>line</b> style draws a single separator line between the input section and the list section.  </dd> 
<dt><b>--input-label</b><i>[=LABEL]</i></dt> 
<dd>Label to print on the input border  </dd> 
<dt><b>--input-label-pos</b><i>[=N[:top|bottom]]</i></dt> 
<dd>Position of the input label  </dd>
</dl> <h3>PREVIEW WINDOW</h3>
<dl> 
<dt><b>--preview=</b><i>COMMAND</i></dt> 
<dd>Execute the given command for the current line and display the result on the preview window. <b>{}</b> in the command is the placeholder that is replaced to the single-quoted string of the current line. To transform the replacement string, specify field index expressions between the braces (See <b>FIELD INDEX</b> <b>EXPRESSION</b> for the details).  </dd>
</dl>
<p>e.g.
<br/> <b>fzf --preview='head -$LINES {}'</b>
<br/>
<b> ls -l | fzf --preview=&quot;echo user={3} when={-4..-2}; cat {-1}&quot; --header-lines=1</b></p><p>fzf exports <b>$FZF_PREVIEW_LINES</b> and <b>$FZF_PREVIEW_COLUMNS</b> so that they represent the exact size of the preview window. (It also overrides <b>$LINES</b> and <b>$COLUMNS</b> with the same values but they can be reset by the default shell, so prefer to refer to the ones with <b>FZF_PREVIEW_</b> prefix.)</p>
<p>fzf also exports <b>$FZF_PREVIEW_TOP</b> and <b>$FZF_PREVIEW_LEFT</b> so that the preview command can determine the position of the preview window.</p>
<p>A placeholder expression starting with <b>+</b> flag will be replaced to the space-separated list of the selected items (or the current item if no selection was made) individually quoted.</p>
<p>e.g. <br/> <b>fzf --multi --preview='head -10 {+}'</b> <br/> <b> git log --oneline | fzf --multi --preview 'git show {+1}'</b></p>
<p>Similarly, a placeholder expression starting with <b>*</b> flag will be replaced to the space-separated list of all matched items individually quoted.</p>
<p>Each expression expands to a quoted string, so that it's safe to pass it as an argument to an external command. So you should not manually add quotes around the curly braces. But if you don't want this behavior, you can put <b>r</b> flag (raw) in the expression (e.g. <b>{r}</b>, <b>{r1}</b>, etc). Use it with caution as unquoted output can lead to broken commands.</p>
<p>When using a field index expression, leading and trailing whitespace is stripped from the replacement string. To preserve the whitespace, use the <b>s</b> flag.</p>
<p>A placeholder expression with <b>f</b> flag is replaced to the path of a temporary file that holds the evaluated list. This is useful when you pass a large number of items and the length of the evaluated string may exceed <b>ARG_MAX</b>.</p>
<p>e.g. <br/> <b># See the sum of all the matched numbers</b> <br/> <b> # This won't work properly without 'f' flag due to ARG_MAX limit.</b> <br/> <b> seq 100000 | fzf --preview &quot;awk '{sum+=\$1} END {print sum}' {*f}&quot;</b></p>
<p> <br/> <b># Use {+f} to get the selected items as a line-separated list</b> <br/> <b> seq 100 | fzf --multi --bind 'enter:become:cat {+f}'</b></p>
<p>Also,</p>
<p>* <b>{q}</b> is replaced to the current query string <br/> * <b>{q}</b> can contain field index expressions. e.g. <b>{q:1}</b>, <b>{q:2..}</b>, etc. <br/> * <b>{n}</b> is replaced to the zero-based ordinal index of the current item. <br/> Use <b>{+n}</b> if you want all index numbers when multiple lines are selected.</p>
<p>Note that you can escape a placeholder pattern by prepending a backslash.</p>
<p>Preview window will be updated even when there is no match for the current query if any of the placeholder expressions evaluates to a non-empty string or <b>{q}</b> is in the command template.</p>
<p>Since 0.24.0, fzf can render partial preview content before the preview command completes. ANSI escape sequence for clearing the display (<b>CSI 2 J</b>) is supported, so you can use it to implement preview window that is constantly updating.</p>
<p>e.g. <br/> <b>fzf --preview 'for i in $(seq 100000); do</b> <br/> <b> (( i % 200 == 0 )) &amp;&amp; printf &quot;\033[2J&quot;</b> <br/> <b> echo &quot;$i&quot;</b> <br/> <b> sleep 0.01</b> <br/> <b> done'</b></p>
<p>fzf has experimental support for Kitty graphics protocol and Sixel graphics. The following example uses https://github.com/junegunn/fzf/blob/master/bin/fzf-preview.sh script to render an image using either of the protocols inside the preview window.</p>
<p>e.g. <br/> <b>fzf --preview='fzf-preview.sh {}'</b></p>
 
<dl> 
<dt><b>--preview-border</b><i>[=STYLE]</i></dt> 
<dd>Short for <b>--preview-window=border-STYLE</b>. <b>line</b> style draws a single separator line between the preview window and the rest of the interface.  </dd> 
<dt><b>--preview-label</b><i>[=LABEL]</i></dt> 
<dd>Label to print on the horizontal border line of the preview window. Should be used with one of the following <b>--preview-window</b> options. <p><b>* border-rounded (default on non-Windows platforms)</b> <br/> <b>* border-sharp (default on Windows)</b> <br/> <b>* border-bold</b> <br/> <b>* border-double</b> <br/> <b>* border-dashed</b> <br/> <b>* border-block</b> <br/> <b>* border-thinblock</b> <br/> <b>* border-horizontal</b> <br/> <b>* border-top</b> <br/> <b>* border-bottom</b></p>  </dd> 
<dt><b>--preview-wrap-sign</b><i>=INDICATOR</i></dt> 
<dd>Indicator for wrapped lines in the preview window. If not set, the value of <b>--wrap-sign</b> is used.  </dd> 
<dt><b>--preview-label-pos</b><i>[=N[:top|bottom]]</i></dt> 
<dd>Position of the border label on the border line of the preview window. Specify a positive integer as the column position from the left. Specify a negative integer to right-align the label. Label is printed on the top border line by default, add <b>:bottom</b> to put it on the border line on the bottom. The default value 0 (or <b>center</b>) will put the label at the center of the border line.  </dd> 
<dt><b>--preview-window=</b><i>[POSITION][,SIZE[%]][,border-STYLE][,[no]wrap][,wrap-word][,[no]follow][,[no]cycle][,[no]info][,[no]hidden][,+SCROLL[OFFSETS][/DENOM]][,~HEADER_LINES][,default][,&lt;SIZE_THRESHOLD(ALTERNATIVE_LAYOUT)]</i></dt> 

</dl>
<p><b>POSITION: (default: right)</b>
<br/> <b>up</b>
<br/>
<b> </b><b>down</b>
<br/>
<b> </b><b>left</b>
<br/>
<b> </b><b>right</b>
<br/>
<b> </b><b>next</b></p><p>Determines the layout of the preview window.</p>
<p>* <b>next</b> places the preview window adjacent to the input section, on the list side: above the input in the default layout, below the input in <b>--layout=reverse</b>.</p>
<p>* If the argument contains <b>:hidden</b>, the preview window will be hidden by default until <b>toggle-preview</b> action is triggered.</p>
<p>* If size is given as 0, preview window will not be visible, but fzf will still execute the command in the background.</p>
<p>* Long lines are truncated by default. Line wrap can be enabled with <b>wrap</b> flag. <b>wrap-word</b> flag enables word-level wrapping, which breaks lines at word boundaries instead of mid-word.</p>
<p>* Preview window will automatically scroll to the bottom when <b>follow</b> flag is set, similarly to how <b>tail -f</b> works.</p>

<p>e.g.
<br/> <b>fzf --preview-window follow --preview 'for i in $(seq 100000); do</b>
<br/>
<b> echo &quot;$i&quot;</b>
<br/>
<b> sleep 0.01</b>
<br/>
<b> (( i % 300 == 0 )) &amp;&amp; printf &quot;\033[2J&quot;</b>
<br/>
<b> done'</b></p>
<p>* Cyclic scrolling is enabled with <b>cycle</b> flag.</p>
<p>* To hide the scroll offset information on the top right corner, specify <b>noinfo</b>.</p>
<p>* To change the style of the border of the preview window, specify one of the options for <b>--border</b> with <b>border-</b> prefix. e.g. <b>border-rounded</b> (border with rounded edges, default), <b>border-sharp</b> (border with sharp edges), <b>border-left</b>, <b>border-none</b>, etc.</p>
<p>* In addition to the other border styles, <b>border-line</b> style is also supported, which draws a single separator line between the preview window and the rest of the interface.</p>
<p>* <b>[:+SCROLL[OFFSETS][/DENOM]]</b> determines the initial scroll offset of the preview window.</p>
<p> <br/> - <b>SCROLL</b> can be either a numeric integer or a single-field index expression that refers to a numeric integer or {n} to refer to the zero-based ordinal index of the current item.</p>
<p> <br/> - The optional <b>OFFSETS</b> part is for adjusting the base offset. It should be given as a series of signed integers (<b>-INTEGER</b> or <b>+INTEGER</b>).</p>
<p> <br/> - The final <b>/DENOM</b> part is for specifying a fraction of the preview window height.</p>
<p>* <b>~HEADER_LINES</b> keeps the top N lines as the fixed header so that they are always visible.</p>
<p>* <b>default</b> resets all options previously set to the default.</p>

<p>e.g.
<br/> <b># Non-default scroll window positions and sizes</b>
<br/>
<b> fzf --preview=&quot;head {}&quot; --preview-window=up,30%</b>
<br/>
<b> fzf --preview=&quot;file {}&quot; --preview-window=down,1</b></p><p> <br/> # Initial scroll offset is set to the line number of each line of <br/> # git grep output *minus* 5 lines (-5) <br/> git grep --line-number '' | <br/> fzf --delimiter : --preview 'nl {1}' --preview-window '+{2}-5'</p>
<p> <br/> # Preview with bat, matching line in the middle of the window below <br/> # the fixed header of the top 3 lines <br/> # <br/> # ~3 Top 3 lines as the fixed header <br/> # +{2} Base scroll offset extracted from the second field <br/> # +3 Extra offset to compensate for the 3-line header <br/> # /2 Put in the middle of the preview area <br/> # <br/> git grep --line-number '' | <br/> fzf --delimiter : \ <br/> --preview 'bat --style=full --color=always --highlight-line {2} {1}' \ <br/> --preview-window '~3,+{2}+3/2'</p>
<p> <br/> # Display top 3 lines as the fixed header <br/> fzf --preview 'bat --style=full --color=always {}' --preview-window '~3'</p> <p>* You can specify an alternative set of options that are used only when the size <br/> of the preview window is below a certain threshold. Note that only one <br/> alternative layout is allowed.</p>

<p>e.g.
<br/> <b>fzf --preview 'cat {}' --preview-window 'right,border-left,&lt;30(up,30%,border-bottom)'</b></p>
 <h3>HEADER</h3>
<dl> 
<dt><b>--header=</b><i>STR</i></dt> 
<dd>The given string will be printed as the sticky header. The lines are displayed in the given order from top to bottom regardless of <b>--layout</b> option, and are not affected by <b>--with-nth</b>. ANSI color codes are processed even when <b>--ansi</b> is not set.</dd> 
<dt><b>--header-lines=</b><i>N</i></dt> 
<dd>The first N lines of the input are treated as the sticky header. When <b>--with-nth</b> is set, the lines are transformed just like the other lines that follow.</dd> 
<dt><b>--header-first</b></dt> 
<dd>Print header before the prompt line. When both normal header and header lines (<b>--header-lines</b>) are present, this applies only to the normal header.</dd> 
<dt><b>--header-border</b><i>[=STYLE]</i></dt> 
<dd>Draw border around the header section. <b>line</b> style draws a single separator line between the header window and the list section. <b>inline</b> style embeds the header inside the list border frame, joined to the list section by a horizontal separator; it requires a <b>--list-border</b> shape that has both top and bottom segments (rounded / sharp / bold / double / dashed / block / thinblock / horizontal) and falls back to <b>line</b> otherwise. When the list border also has side segments, the separator joins them with T-junctions; <b>horizontal</b> has no side borders, so the separator is drawn without T-junction endpoints. Takes precedence over <b>--header-first</b> (the section stays inside the list frame), and when <b>--header-lines</b> is also set <b>--header-lines-border</b> must also be <b>inline</b>.  </dd> 
<dt><b>--header-label</b><i>[=LABEL]</i></dt> 
<dd>Label to print on the header border  </dd> 
<dt><b>--header-label-pos</b><i>[=N[:top|bottom]]</i></dt> 
<dd>Position of the header label  </dd> 
<dt><b>--header-lines-border</b><i>[=STYLE]</i></dt> 
<dd>Display header from <b>--header-lines</b> with a separate border. Pass <b>none</b> to still separate the header lines but without a border. To combine two headers, use <b>--no-header-lines-border</b>. <b>line</b> style draws a single separator line between the header lines and the list section. <b>inline</b> style embeds the header lines inside the list border frame with a horizontal separator; it requires a <b>--list-border</b> shape that has both top and bottom segments, falls back to <b>line</b> otherwise.  </dd>
</dl> <h3>FOOTER</h3>
<dl> 
<dt><b>--footer=</b><i>STR</i></dt> 
<dd>The given string will be printed as the sticky footer. The lines are displayed in the given order from top to bottom regardless of <b>--layout</b> option, and are not affected by <b>--with-nth</b>. ANSI color codes are processed even when <b>--ansi</b> is not set.  </dd> 
<dt><b>--footer-border</b><i>[=STYLE]</i></dt> 
<dd>Draw border around the footer section. <b>line</b> style draws a single separator line between the footer and the list section. <b>inline</b> style embeds the footer inside the list border frame with a horizontal separator; it requires a <b>--list-border</b> shape that has both top and bottom segments and falls back to <b>line</b> otherwise.  </dd> 
<dt><b>--footer-label</b><i>[=LABEL]</i></dt> 
<dd>Label to print on the footer border  </dd> 
<dt><b>--footer-label-pos</b><i>[=N[:top|bottom]]</i></dt> 
<dd>Position of the footer label  </dd>
</dl> <h3>SCRIPTING</h3>
<dl> 
<dt><b>-q, --query=</b><i>STR</i></dt> 
<dd>Start the finder with the given query</dd> 
<dt><b>-1, --select-1</b></dt> 
<dd>If there is only one match for the initial query (<b>--query</b>), do not start interactive finder and automatically select the only match</dd> 
<dt><b>-0, --exit-0</b></dt> 
<dd>If there is no match for the initial query (<b>--query</b>), do not start interactive finder and exit immediately</dd> 
<dt><b>-f, --filter=</b><i>STR</i></dt> 
<dd>Filter mode. Do not start interactive finder. When used with <b>--no-sort</b>, fzf becomes a fuzzy-version of grep.</dd> 
<dt><b>--print-query</b></dt> 
<dd>Print query as the first line</dd> 
<dt><b>--expect=</b><i>KEY[,..]</i></dt> 
<dd>Comma-separated list of keys that can be used to complete fzf in addition to the default enter key. When this option is set, fzf will print the name of the key pressed as the first line of its output (or as the second line if <b>--print-query</b> is also used). The line will be empty if fzf is completed with the default enter key. If <b>--expect</b> option is specified multiple times, fzf will expect the union of the keys. <b>--no-expect</b> will clear the list. <p>e.g. <br/> <b>fzf --expect=ctrl-v,ctrl-t,alt-s --expect=f1,f2,~,@</b></p> <p>This option is not compatible with <b>--bind</b> on the same key and will take precedence over it. To combine the two, use <b>print</b> action.</p> <p>e.g. <br/> <b>fzf --multi \</b> <br/> <b> --bind 'enter:print()+accept,ctrl-y:select-all+print(ctrl-y)+accept'</b></p> </dd> 
<dt><b>--no-clear</b></dt> 
<dd>Do not clear finder interface on exit. If fzf was started in full screen mode, it will not switch back to the original screen, so you'll have to manually run <b>tput rmcup</b> to return. This option can be used to avoid flickering of the screen when your application needs to start fzf multiple times in order. (Note that in most cases, it is preferable to use <b>reload</b> action instead.) <p>e.g. <br/> <b>foo=$(seq 100 | fzf --no-clear) || (</b> <br/> <b> # Need to manually switch back to the main screen when cancelled</b> <br/> <b> tput rmcup</b> <br/> <b> exit 1</b> <br/> <b> ) &amp;&amp; seq &quot;$foo&quot; 100 | fzf</b></p>  </dd>
</dl> <h3>KEY/EVENT BINDING</h3>
<dl> 
<dt><b>--bind=</b><i>BINDINGS</i></dt> 
<dd>Comma-separated list of custom key/event bindings. See <b>KEY/EVENT BINDINGS</b> for the details.  </dd>
</dl> <h3>ADVANCED</h3>
<dl> 
<dt><b>--with-shell=STR</b></dt> 
<dd>Shell command and flags to start child processes with. On *nix Systems, the default value is <b>$SHELL -c</b> if <b>$SHELL</b> is set, otherwise <b>sh -c</b>. On Windows, the default value is <b>cmd /s/c</b> when <b>$SHELL</b> is not set.  </dd> 
<dt><b>--listen[=SOCKET_PATH|[ADDR:]PORT] --listen-unsafe[=[ADDR:]PORT]</b></dt> 
<dd>Start HTTP server and listen on the given address or Unix socket. It allows external processes to send actions to perform via POST method and query the program state via GET method. For the argument to be recognized as a socket path, it must have <b>.sock</b> extension. <p>- If the port number is omitted or given as 0, fzf will automatically choose a port and export it as <b>FZF_PORT</b> environment variable to the child processes.</p> <p>- If a Unix socket path is given, fzf will create a Unix domain socket at the <br/> given path. The existing file will be removed. The path to the socket file <br/> is exported as <b>FZF_SOCK</b> environment variable.</p> <p>- If <b>FZF_API_KEY</b> environment variable is set, the server would require <br/> sending an API key with the same value in the <b>x-api-key</b> HTTP header.</p> <p>- <b>FZF_API_KEY</b> is required for a non-localhost listen address.</p> <p>- To allow remote process execution, use <b>--listen-unsafe</b>.</p> <p>e.g. <br/> <b># Start HTTP server on port 6266</b> <br/> <b> fzf --listen 6266</b></p> <p> <br/> # Send action to the server <br/> curl -XPOST localhost:6266 -d 'reload(seq 100)+change-prompt(hundred&gt; )'</p> <p> <br/> # Start HTTP server on port 6266 with remote connections allowed <br/> # * Listening on non-localhost address requires using an API key <br/> export FZF_API_KEY=&quot;$(head -c 32 /dev/urandom | base64)&quot; <br/> fzf --listen 0.0.0.0:6266</p> <p> <br/> # Send an authenticated action <br/> curl -XPOST localhost:6266 -H &quot;x-api-key: $FZF_API_KEY&quot; -d 'change-query(yo)'</p> <p> <br/> # Choose port automatically and export it as $FZF_PORT to the child process <br/> fzf --listen --bind 'start:execute-silent:echo $FZF_PORT &gt; /tmp/fzf-port'</p> <p> <br/> # Get program state in JSON format (experimental) <br/> # - GET Parameters: <br/> # - limit: number of items to return (default: 100) <br/> # - offset: number of items to skip (default: 0) <br/> curl localhost:6266</p> <p> <br/> # Automatically select items with .txt extension <br/> fzf --multi --sync --listen --bind 'load:transform: <br/> pos=1 <br/> curl -s localhost:$FZF_PORT?limit=1000 | jq -r .matches[].text | while read -r text; do <br/> if [[ $text =~ \.txt$ ]]; then <br/> echo -n &quot;+pos($pos)+select&quot; <br/> fi <br/> pos=$((pos + 1)) <br/> done <br/> echo +first <br/> '</p> <p>Here is an example script that uses a Unix socket instead of a TCP port.</p> <p> <br/> <b></b> <br/> <b> fzf --listen=/tmp/fzf.sock</b></p> <p> <br/> # GET <br/> curl --unix-socket /tmp/fzf.sock http</p> <p> <br/> # POST <br/> curl --unix-socket /tmp/fzf.sock http -d up</p>  </dd> 
<dt><b>--threads=</b><i>N</i></dt> 
<dd>Number of matcher threads to use. The default value is <b>min(8 * NUM_CPU, 32)</b>.</dd> 
<dt><b>--bench=</b><i>DURATION</i></dt> 
<dd>Repeatedly run <b>--filter</b> for the given duration and print timing statistics. Must be used with <b>--filter</b>. <p>e.g. <br/> <b>cat /usr/share/dict/words | fzf --filter abc --bench 10s</b></p>  </dd>
</dl> <h3>DIRECTORY TRAVERSAL</h3>
<dl> 
<dt><b>--walker=[file][,dir][,follow][,hidden]</b></dt> 
<dd>Determines the behavior of the built-in directory walker that is used when <b>$FZF_DEFAULT_COMMAND</b> is not set. The default value is <b>file,follow,hidden</b>. <p>* <b>file</b>: Include files in the search result <br/> * <b>dir</b>: Include directories in the search result <br/> * <b>hidden</b>: Include and follow hidden directories <br/> * <b>follow</b>: Follow symbolic links</p>  </dd> 
<dt><b>--walker-root=DIR [...]</b></dt> 
<dd>List of directory names to start the built-in directory walker. The default value is the current working directory.  </dd> 
<dt><b>--walker-skip=DIRS</b></dt> 
<dd>Comma-separated list of directory names to skip during the directory walk. The default value is <b>.git,node_modules</b>.  </dd>
</dl> <h3>HISTORY</h3>
<dl> 
<dt><b>--history=</b><i>HISTORY_FILE</i></dt> 
<dd>Load search history from the specified file and update the file on completion. When enabled, <b>CTRL-N</b> and <b>CTRL-P</b> are automatically remapped to <b>next-history</b> and <b>prev-history</b>.</dd> 
<dt><b>--history-size=</b><i>N</i></dt> 
<dd>Maximum number of entries in the history file (default: 1000). The file is automatically truncated when the number of the lines exceeds the value.  </dd>
</dl>
<p>e.g. <b>gem list | fzf --with-shell 'ruby -e' --preview 'pp Gem::Specification.find_by_name({1})'</b></p>
 <h3>SHELL INTEGRATION</h3>
<dl> 
<dt><b>--bash</b></dt> 
<dd>Print script to set up Bash shell integration <p>e.g. <b>eval &quot;$(fzf --bash)&quot;</b></p>  </dd> 
<dt><b>--zsh</b></dt> 
<dd>Print script to set up Zsh shell integration <p>e.g. <b>source &lt;(fzf --zsh)</b></p>  </dd> 
<dt><b>--fish</b></dt> 
<dd>Print script to set up Fish shell integration <p>e.g. <b>fzf --fish | source</b></p>  </dd> 
<dt><b>--nushell</b></dt> 
<dd>Print script to set up Nushell shell integration <p>e.g. <b>fzf --nushell | save -f ~/.config/nushell/autoload/_fzf_integration.nu</b></p>  </dd>
</dl> <h3>OTHERS</h3>
<dl> 
<dt><b>--no-mouse</b></dt> 
<dd>Disable mouse</dd> 
<dt><b>--no-unicode</b></dt> 
<dd>Use ASCII characters instead of Unicode drawing characters to draw borders, the spinner and the horizontal separator.  </dd> 
<dt><b>--ambidouble</b></dt> 
<dd>Set this option if your terminal displays ambiguous width characters (e.g. box-drawing characters for borders) as 2 columns.  </dd>
</dl> <h3>HELP</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>Display version information and exit</dd> 
<dt><b>--help</b></dt> 
<dd>Show help message</dd> 
<dt><b>--man</b></dt> 
<dd>Show man page  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>FZF_DEFAULT_COMMAND</b></dt> 
<dd>Default command to use when input is a TTY device. On *nix systems, fzf runs the command with <b>$SHELL -c</b> if <b>SHELL</b> is set, otherwise with <b>sh</b> <b>-c</b>, so in this case make sure that the command is POSIX-compliant.</dd> 
<dt><b>FZF_DEFAULT_OPTS</b></dt> 
<dd>Default options. <br/> e.g. <b>export FZF_DEFAULT_OPTS=&quot;--layout=reverse --border --cycle&quot;</b></dd> 
<dt><b>FZF_DEFAULT_OPTS_FILE</b></dt> 
<dd>The location of the file that contains the default options. <br/> e.g. <b>export FZF_DEFAULT_OPTS_FILE=~/.fzfrc</b></dd> 
<dt><b>FZF_API_KEY</b></dt> 
<dd>Can be used to require an API key when using <b>--listen</b> option. If not set, no authentication will be required by the server. You can set this value if you need to protect against DNS rebinding and privilege escalation attacks.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>0</b> Normal exit <br/> <b>1</b> No match <br/> <b>2</b> Error <br/> <b>126</b> Permission denied error from <b>become</b> action <br/> <b>127</b> Invalid shell command for <b>become</b> action <br/> <b>130</b> Interrupted with <b>CTRL-C</b> or <b>ESC</b></p>
 <h2>FIELD INDEX EXPRESSION</h2>
<p>A field index expression can be a non-zero integer or a range expression ([BEGIN]..[END]). <b>--nth</b> and <b>--with-nth</b> take a comma-separated list of field index expressions.</p>
 <h3>Examples</h3>
<p><b>1</b> The 1st field <br/> <b>2</b> The 2nd field <br/> <b>-1</b> The last field <br/> <b>-2</b> The 2nd to last field <br/> <b>3..5</b> From the 3rd field to the 5th field <br/> <b>2..</b> From the 2nd field to the last field <br/> <b>..-3</b> From the 1st field to the 3rd to the last field <br/> <b>..</b> All the fields</p>
 <h2>ENVIRONMENT VARIABLES EXPORTED TO CHILD PROCESSES</h2>
<p>fzf exports the following environment variables to its child processes.</p>
<p><b>FZF_LINES</b> Number of lines fzf takes up excluding padding and margin <br/> <b>FZF_COLUMNS</b> Number of columns fzf takes up excluding padding and margin <br/> <b>FZF_DIRECTION</b> Direction of the list (<b>up</b> or <b>down</b>) <br/> <b>FZF_TOTAL_COUNT</b> Total number of items <br/> <b>FZF_MATCH_COUNT</b> Number of matched items <br/> <b>FZF_SELECT_COUNT</b> Number of selected items <br/> <b>FZF_POS</b> Vertical position of the cursor in the list starting from 1 <br/> <b>FZF_CURRENT_ITEM</b> Text of the current item (unset if the list is empty) <br/> <b>FZF_WRAP</b> The line wrapping mode (char, word) when enabled <br/> <b>FZF_QUERY</b> Current query string <br/> <b>FZF_INPUT_STATE</b> Current input state (enabled, disabled, hidden) <br/> <b>FZF_NTH</b> Current --nth option <br/> <b>FZF_WITH_NTH</b> Current --with-nth option <br/> <b>FZF_PROMPT</b> Prompt string <br/> <b>FZF_GHOST</b> Ghost string <br/> <b>FZF_POINTER</b> Pointer string <br/> <b>FZF_PREVIEW_LABEL</b> Preview label string <br/> <b>FZF_BORDER_LABEL</b> Border label string <br/> <b>FZF_LIST_LABEL</b> List label string <br/> <b>FZF_INPUT_LABEL</b> Input label string <br/> <b>FZF_HEADER_LABEL</b> Header label string <br/> <b>FZF_ACTION</b> The name of the last action performed <br/> <b>FZF_KEY</b> The name of the last key pressed <br/> <b>FZF_IDLE_TIME</b> Whole seconds since the last user activity <br/> <b>FZF_IDLE_TIME_MS</b> Milliseconds since the last user activity <br/> <b>FZF_PORT</b> Port number when --listen option is used <br/> <b>FZF_SOCK</b> Unix socket path when --listen option is used <br/> <b>FZF_PREVIEW_TOP</b> Top position of the preview window <br/> <b>FZF_PREVIEW_LEFT</b> Left position of the preview window <br/> <b>FZF_PREVIEW_LINES</b> Number of lines in the preview window <br/> <b>FZF_PREVIEW_COLUMNS</b> Number of columns in the preview window <br/> <b>FZF_RAW</b> Only in raw mode. 1 if the current item matches, 0 otherwise</p>

<p><b>FZF_CURRENT_ITEM</b> is omitted when the item contains a NUL byte, because exec(2) cannot pass it. It is also omitted when the item is larger than 64 KB, so that a huge item cannot overflow the environment size limit and break preview and other child commands.</p>
 <h2>EXTENDED SEARCH MODE</h2>
<p>Unless specified otherwise, fzf will start in &quot;extended-search mode&quot;. In this mode, you can specify multiple patterns delimited by spaces, such as: <b>'wild</b> <b>^music .mp3$ sbtrkt !rmx</b></p>
<p>You can prepend a backslash to a space (<b>\ </b>) to match a literal space character.</p>
 <h3>Exact-match (quoted)</h3>
<p>A term that is prefixed by a single-quote character (<b>'</b>) is interpreted as an &quot;exact-match&quot; (or &quot;non-fuzzy&quot;) term. fzf will search for the exact occurrences of the string.</p>
 <h3>Anchored-match</h3>
<p>A term can be prefixed by <b>^</b>, or suffixed by <b>$</b> to become an anchored-match term. Then fzf will search for the lines that start with or end with the given string. An anchored-match term is also an exact-match term.</p>
 <h3>Exact-boundary-match (quoted both ends)</h3>
<p>A single-quoted term is interpreted as an &quot;exact-boundary-match&quot;. fzf will search for the exact occurrences of the string with both ends at the word boundaries. Unlike in regular expressions, this also sees an underscore as a word boundary. But the words around underscores are ranked lower and appear later in the result than the other words around the other types of word boundaries.</p>
<p>1. xxx foo xxx (highest score) <br/> 2. xxx foo_xxx <br/> 3. xxx_foo xxx <br/> 4. xxx_foo_xxx (lowest score)</p>
 <h3>Negation</h3>
<p>If a term is prefixed by <b>!</b>, fzf will exclude the lines that satisfy the term from the result. In this case, fzf performs exact match by default.</p>
 <h3>Exact-match by default</h3>
<p>If you don't prefer fuzzy matching and do not wish to &quot;quote&quot; (prefixing with <b>'</b>) every word, start fzf with <b>-e</b> or <b>--exact</b> option. Note that when <b>--exact</b> is set, <b>'</b>-prefix &quot;unquotes&quot; the term.</p>
 <h3>OR operator</h3>
<p>A single bar character term acts as an OR operator. For example, the following query matches entries that start with <b>core</b> and end with either <b>go</b>, <b>rb</b>, or <b>py</b>.</p>
<p>e.g. <b>^core go$ | rb$ | py$</b></p>
 <h2>KEY/EVENT BINDINGS</h2>
<p><b>--bind</b> option allows you to bind <b>a key</b> or <b>an event</b> to one or more <b>actions</b>. You can use it to customize key bindings or implement dynamic behaviors.</p>
<p><b>--bind</b> takes a comma-separated list of binding expressions. Each binding expression is <b>KEY:ACTION</b> or <b>EVENT:ACTION</b>. You can bind actions to multiple keys and events by writing comma-separated list of keys and events before the colon. e.g. <b>KEY1,KEY2,EVENT1,EVENT2:ACTION</b>.</p>
<p>e.g. <br/> <b>fzf --bind=ctrl-j:accept,ctrl-k:kill-line</b></p>
<p> <br/> # Load 'ps -ef' output on start and reload it on CTRL-R <br/> fzf --bind 'start,ctrl-r:reload:ps -ef'</p>
 <h3>AVAILABLE KEYS: (SYNONYMS)</h3>
<p><i>ctrl-[a-z]</i> <br/> <i>ctrl-space</i> <br/> <i>ctrl-delete</i> <br/> <i>ctrl-\</i> <br/> <i>ctrl-]</i> <br/> <i>ctrl-^</i> (<i>ctrl-6</i>) <br/> <i>ctrl-/</i> (<i>ctrl-_</i>) <br/> <i>ctrl-alt-[a-z]</i> (<i>ctrl-alt-h</i> is <i>ctrl-alt-backspace</i> on non-Windows) <br/> <i>alt-[*]</i> (Any case-sensitive single character is allowed) <br/> <i>f[1-12]</i> <br/> <i>enter</i> (<i>return</i> <i>ctrl-m</i>) <br/> <i>space</i> <br/> <i>backspace</i> (<i>bspace</i> <i>bs</i>) <br/> <i>alt-up</i> <br/> <i>alt-down</i> <br/> <i>alt-left</i> <br/> <i>alt-right</i> <br/> <i>alt-home</i> <br/> <i>alt-end</i> <br/> <i>alt-backspace</i> (<i>alt-bspace</i> <i>alt-bs</i>) <br/> <i>alt-delete</i> <br/> <i>alt-page-up</i> <br/> <i>alt-page-down</i> <br/> <i>alt-enter</i> <br/> <i>alt-space</i> <br/> <i>tab</i> <br/> <i>shift-tab</i> (<i>btab</i>) <br/> <i>esc</i> <br/> <i>delete</i> (<i>del</i>) <br/> <i>up</i> <br/> <i>down</i> <br/> <i>left</i> <br/> <i>right</i> <br/> <i>home</i> <br/> <i>end</i> <br/> <i>insert</i> <br/> <i>page-up</i> (<i>pgup</i>) <br/> <i>page-down</i> (<i>pgdn</i>) <br/> <i>ctrl-up</i> <br/> <i>ctrl-down</i> <br/> <i>ctrl-left</i> <br/> <i>ctrl-right</i> <br/> <i>ctrl-home</i> <br/> <i>ctrl-end</i> <br/> <i>ctrl-backspace</i> (<i>ctrl-bspace</i> <i>ctrl-bs</i>) <br/> <i>ctrl-delete</i> <br/> <i>ctrl-page-up</i> <br/> <i>ctrl-page-down</i> <br/> <i>shift-up</i> <br/> <i>shift-down</i> <br/> <i>shift-left</i> <br/> <i>shift-right</i> <br/> <i>shift-home</i> <br/> <i>shift-end</i> <br/> <i>shift-delete</i> <br/> <i>shift-page-up</i> <br/> <i>shift-page-down</i> <br/> <i>alt-shift-up</i> <br/> <i>alt-shift-down</i> <br/> <i>alt-shift-left</i> <br/> <i>alt-shift-right</i> <br/> <i>alt-shift-home</i> <br/> <i>alt-shift-end</i> <br/> <i>alt-shift-delete</i> <br/> <i>alt-shift-page-up</i> <br/> <i>alt-shift-page-down</i> <br/> <i>ctrl-alt-up</i> <br/> <i>ctrl-alt-down</i> <br/> <i>ctrl-alt-left</i> <br/> <i>ctrl-alt-right</i> <br/> <i>ctrl-alt-home</i> <br/> <i>ctrl-alt-end</i> <br/> <i>ctrl-alt-backspace</i> (<i>ctrl-alt-bspace</i> <i>ctrl-alt-bs</i>) (<i>ctrl-alt-h</i> (non-Windows)) <br/> <i>ctrl-alt-delete</i> <br/> <i>ctrl-alt-page-up</i> <br/> <i>ctrl-alt-page-down</i> <br/> <i>ctrl-shift-up</i> <br/> <i>ctrl-shift-down</i> <br/> <i>ctrl-shift-left</i> <br/> <i>ctrl-shift-right</i> <br/> <i>ctrl-shift-home</i> <br/> <i>ctrl-shift-end</i> <br/> <i>ctrl-shift-delete</i> <br/> <i>ctrl-shift-page-up</i> <br/> <i>ctrl-shift-page-down</i> <br/> <i>ctrl-alt-shift-up</i> <br/> <i>ctrl-alt-shift-down</i> <br/> <i>ctrl-alt-shift-left</i> <br/> <i>ctrl-alt-shift-right</i> <br/> <i>ctrl-alt-shift-home</i> <br/> <i>ctrl-alt-shift-end</i> <br/> <i>ctrl-alt-shift-delete</i> <br/> <i>ctrl-alt-shift-page-up</i> <br/> <i>ctrl-alt-shift-page-down</i> <br/> <i>left-click</i> <br/> <i>right-click</i> <br/> <i>double-click</i> <br/> <i>scroll-up</i> <br/> <i>scroll-down</i> <br/> <i>preview-scroll-up</i> <br/> <i>preview-scroll-down</i> <br/> <i>shift-left-click</i> <br/> <i>shift-right-click</i> <br/> <i>shift-scroll-up</i> <br/> <i>shift-scroll-down</i> <br/> or any single character</p>
<p>Note that some terminal emulators may not support <i>ctrl-*</i> bindings.</p>
 <h3>AVAILABLE EVENTS:</h3>
<p><i>start</i></p>
<p>Triggered only once when fzf finder starts. Since fzf consumes the input stream asynchronously, the input list is not available unless you use <i>--sync</i>.</p><p>e.g. <br/> <b># Move cursor to the last item and select all items</b> <br/> <b> seq 1000 | fzf --multi --sync --bind start:last+select-all</b></p> <p><i>load</i></p>
<p>Triggered when the input stream is complete and the initial processing of the list is complete.</p><p>e.g. <br/> <b># Change the prompt to &quot;loaded&quot; when the input stream is complete</b> <br/> <b> (seq 10; sleep 1; seq 11 20) | fzf --prompt 'Loading&gt; ' --bind 'load:change-prompt:Loaded&gt; '</b></p> <p><i>resize</i></p>
<p>Triggered when the terminal size is changed.</p><p>e.g. <br/> <b>fzf --bind 'resize:transform-header:echo Resized: ${FZF_COLUMNS}x${FZF_LINES}'</b></p> <p><i>result</i></p>
<p>Triggered when the filtering for the current query is complete and the result list is ready.</p><p>e.g. <br/> <b># Put the cursor on the second item when the query string is empty</b> <br/> <b> # * Note that you can't use 'change' event in this case because the second position may not be available</b> <br/> <b> fzf --sync --bind 'result:transform:[[ -z {q} ]] &amp;&amp; echo &quot;pos(2)&quot;'</b></p> <p><i>result-final</i></p>
<p>Same as <i>result</i>, but suppressed while the input stream is still open. Use this when you want a one-shot action per query instead of one per intermediate snapshot during loading.</p><p>e.g. <br/> <b># 'result' fires per intermediate snapshot (header keeps updating during load);</b> <br/> <b> # 'result-final' fires once after the stream closes (footer shows the final count)</b> <br/> <b> (seq 100; sleep 1; seq 100) | fzf --query 1 \</b> <br/> <b> --bind 'result:transform-header(echo result: $FZF_MATCH_COUNT),result-final:transform-footer(echo final: $FZF_MATCH_COUNT)'</b></p> <p><i>change</i></p>
<p>Triggered whenever the query string is changed</p><p>e.g. <br/> <b># Move cursor to the first entry whenever the query is changed</b> <br/> <b> fzf --bind change:first</b></p><p><i>focus</i></p><p>Triggered when the focus changes due to a vertical cursor movement or a search result update.</p><p>e.g. <br/> <b>fzf --bind 'focus:transform-preview-label:echo [ {} ]' --preview 'cat {}'</b></p>
<p> <br/> # Any action bound to the event runs synchronously and thus can make the interface sluggish <br/> # e.g. lolcat isn't one of the fastest programs, and every cursor movement in <br/> # fzf will be noticeably affected by its execution time <br/> fzf --bind 'focus:transform-preview-label:echo [ {} ] | lolcat -f' --preview 'cat {}'</p>
<p> <br/> # Beware not to introduce an infinite loop <br/> seq 10 | fzf --bind 'focus:up' --cycle</p><p><i>multi</i></p><p>Triggered when the multi-selection has changed.</p>
<p><i>one</i></p>
<p>Triggered when there's only one match. <b>one:accept</b> binding is comparable to <b>--select-1</b> option, but the difference is that <b>--select-1</b> is only effective before the interactive finder starts but <b>one</b> event is triggered by the interactive finder.</p><p>e.g. <br/> <b># Automatically select the only match</b> <br/> <b> seq 10 | fzf --bind one:accept</b></p> <p><i>zero</i></p>
<p>Triggered when there's no match. <b>zero:abort</b> binding is comparable to <b>--exit-0</b> option, but the difference is that <b>--exit-0</b> is only effective before the interactive finder starts but <b>zero</b> event is triggered by the interactive finder.</p><p>e.g. <br/> <b># Reload the candidate list when there's no match</b> <br/> <b> echo $RANDOM | fzf --bind 'zero:reload(echo $RANDOM)+clear-query' --height 3</b></p> <p><i>backward-eof</i></p>
<p>Triggered when the query string is already empty and you try to delete it backward.</p><p>e.g. <br/> <b>fzf --bind backward-eof:abort</b></p> <p><i>jump</i></p>
<p>Triggered when successfully jumped to the target item in <b>jump</b> mode.</p><p>e.g. <br/> <b>fzf --bind space:jump,jump:accept</b></p> <p><i>jump-cancel</i></p>
<p>Triggered when <b>jump</b> mode is cancelled.</p><p>e.g. <br/> <b>fzf --bind space:jump,jump:accept,jump-cancel:abort</b></p> <p><i>click-header</i></p>
<p>Triggered when a mouse click occurs within the header. Sets <b>FZF_CLICK_HEADER_LINE</b> and <b>FZF_CLICK_HEADER_COLUMN</b> environment variables starting from 1. It optionally sets <b>FZF_CLICK_HEADER_WORD</b> and <b>FZF_CLICK_HEADER_NTH</b> if clicked on a word.</p><p>e.g. <br/> <b># Click on the header line to limit search scope</b> <br/> <b> ps -ef | fzf --style full --layout reverse --header-lines 1 \</b> <br/> <b> --header-lines-border bottom --no-list-border \</b> <br/> <b> --color fg:dim,nth:regular \</b> <br/> <b> --bind 'click-header:transform-nth(</b> <br/> <b> echo $FZF_CLICK_HEADER_NTH</b> <br/> <b> )+transform-prompt(</b> <br/> <b> echo &quot;$FZF_CLICK_HEADER_WORD&gt; &quot;</b> <br/> <b> )'</b></p> <p><i>click-footer</i></p>
<p>Triggered when a mouse click occurs within the footer. Sets <b>FZF_CLICK_FOOTER_LINE</b> and <b>FZF_CLICK_FOOTER_COLUMN</b> environment variables starting from 1. It optionally sets <b>FZF_CLICK_FOOTER_WORD</b> if clicked on a word.</p>
<p><i>every(N)</i></p>
<p>Triggered every <i>N</i> seconds (<i>N</i> can be a fractional number, e.g. <b>0.5</b>). The minimum interval is <b>0.01</b> seconds; values are floored to that.</p><p>Combine with the <b>FZF_IDLE_TIME</b> (whole seconds) and <b>FZF_IDLE_TIME_MS</b> (milliseconds) environment variables to build idle-based behavior without a separate event.</p>
<p>e.g. <br/> <b># Live process list, refreshed every 2 seconds.</b> <br/> <b> # --track --id-nth 2 keeps the cursor on the same PID across reloads.</b> <br/> <b> fzf --header-lines 1 --track --id-nth 2 \</b> <br/> <b> --bind 'start,every(2):reload-sync:ps -ef'</b></p>
<p> <br/> # Auto-accept after 10 seconds of inactivity, with a countdown in the footer after 5s. <br/> fzf --bind 'every(1):bg-transform: <br/> if [[ $FZF_IDLE_TIME -lt 5 ]]; then echo change-footer: <br/> elif [[ $FZF_IDLE_TIME -lt 10 ]]; then echo &quot;change-footer:auto-accept in $((10 - FZF_IDLE_TIME))s&quot; <br/> else echo accept <br/> fi'</p>  <h3>AVAILABLE ACTIONS:</h3>
<p>A key or an event can be bound to one or more of the following actions.</p>
<p> <br/> <b>ACTION: DEFAULT BINDINGS (NOTES):</b> <br/> <b> </b><b>abort</b> <i>ctrl-c ctrl-g ctrl-q esc</i> <br/> <b>accept</b> <i>enter double-click</i> <br/> <b>accept-non-empty</b> (same as <b>accept</b> except that it prevents fzf from exiting without selection) <br/> <b>accept-or-print-query</b> (same as <b>accept</b> except that it prints the query when there's no match) <br/> <b>backward-char</b> <i>ctrl-b left</i> <br/> <b>backward-delete-char</b> <i>ctrl-h ctrl-bspace bspace</i> <br/> <b>backward-delete-char/eof</b> (same as <b>backward-delete-char</b> except aborts fzf if query is empty) <br/> <b>backward-kill-subword</b> <br/> <b>backward-kill-word</b> <i>alt-bs</i> <br/> <b>backward-subword</b> <br/> <b>backward-word</b> <i>alt-b shift-left alt-left</i> <br/> <b>become(...)</b> (replace fzf process with the specified command; see below for the details) <br/> <b>beginning-of-line</b> <i>ctrl-a home</i> <br/> <b>bell</b> (ring the terminal bell) <br/> <b>best</b> (move to the best match; same as <b>first</b> if raw mode is disabled) <br/> <b>bg-cancel</b> (cancel background transform processes) <br/> <b>cancel</b> (clear query string if not empty, abort fzf otherwise) <br/> <b>change-border-label(...)</b> (change <b>--border-label</b> to the given string) <br/> <b>change-ghost(...)</b> (change ghost text to the given string) <br/> <b>change-header(...)</b> (change header to the given string; doesn't affect <b>--header-lines</b>) <br/> <b>change-header-lines(N)</b> (change the number of <b>--header-lines</b>) <br/> <b>change-header-label(...)</b> (change <b>--header-label</b> to the given string) <br/> <b>change-input-label(...)</b> (change <b>--input-label</b> to the given string) <br/> <b>change-list-label(...)</b> (change <b>--list-label</b> to the given string) <br/> <b>change-multi</b> (enable multi-select mode with no limit) <br/> <b>change-multi(...)</b> (enable multi-select mode with a limit or disable it with 0) <br/> <b>change-nth(...)</b> (change <b>--nth</b> option; rotate through the multiple options separated by '|') <br/> <b>change-with-nth(...)</b> (change <b>--with-nth</b> option; rotate through the multiple options separated by '|') <br/> <b>change-pointer(...)</b> (change <b>--pointer</b> option) <br/> <b>change-preview(...)</b> (change <b>--preview</b> option) <br/> <b>change-preview-label(...)</b> (change <b>--preview-label</b> to the given string) <br/> <b>change-preview-window(...)</b> (change <b>--preview-window</b> option; rotate through the multiple option sets separated by '|') <br/> <b>change-prompt(...)</b> (change prompt to the given string) <br/> <b>change-query(...)</b> (change query string to the given string) <br/> <b>clear-screen</b> <i>ctrl-l</i> <br/> <b>clear-multi</b> (clear multi-selection) <br/> <b>close</b> (close preview window if open, abort fzf otherwise) <br/> <b>clear-query</b> (clear query string) <br/> <b>delete-char</b> <i>del</i> <br/> <b>delete-char/eof</b> <i>ctrl-d</i> (same as <b>delete-char</b> except aborts fzf if query is empty) <br/> <b>deselect</b> <br/> <b>deselect-all</b> (deselect all matches; to also clear non-matching selections, use <b>clear-multi</b>) <br/> <b>disable-raw</b> (disable raw mode) <br/> <b>disable-search</b> (disable search functionality) <br/> <b>down</b> <i>ctrl-j down</i> <br/> <b>down-match</b> <i>ctrl-n</i> <i>alt-down</i> (move to the match below the cursor) <br/> <b>down-selected</b> (move to the selected item below the cursor) <br/> <b>enable-raw</b> (enable raw mode) <br/> <b>enable-search</b> (enable search functionality) <br/> <b>end-of-line</b> <i>ctrl-e end</i> <br/> <b>exclude</b> (exclude the current item from the result) <br/> <b>exclude-multi</b> (exclude the selected items or the current item from the result) <br/> <b>execute(...)</b> (see below for the details) <br/> <b>execute-silent(...)</b> (see below for the details) <br/> <b>first</b> (move to the first match; same as <b>pos(1)</b>) <br/> <b>forward-char</b> <i>ctrl-f right</i> <br/> <b>forward-subword</b> <br/> <b>forward-word</b> <i>alt-f shift-right alt-right</i> <br/> <b>ignore</b> <br/> <b>jump</b> (EasyMotion-like 2-keystroke movement) <br/> <b>kill-line</b> <br/> <b>kill-subword</b> <br/> <b>kill-word</b> <i>alt-d</i> <br/> <b>last</b> (move to the last match; same as <b>pos(-1)</b>) <br/> <b>next-history</b> (<i>ctrl-n</i> on <b>--history</b>) <br/> <b>next-selected</b> (synonym to <b>down-selected</b>) <br/> <b>page-down</b> <i>pgdn</i> <br/> <b>page-up</b> <i>pgup</i> <br/> <b>half-page-down</b> <br/> <b>half-page-up</b> <br/> <b>hide-header</b> <br/> <b>hide-input</b> <br/> <b>hide-preview</b> <br/> <b>offset-down</b> (similar to CTRL-E of Vim) <br/> <b>offset-up</b> (similar to CTRL-Y of Vim) <br/> <b>offset-middle</b> (place the current item is in the middle of the screen) <br/> <b>pos(...)</b> (move cursor to the numeric position; negative number to count from the end) <br/> <b>prev-history</b> (<i>ctrl-p</i> on <b>--history</b>) <br/> <b>prev-selected</b> (synonym to <b>up-selected</b>) <br/> <b>preview(...)</b> (see below for the details) <br/> <b>preview-down</b> <i>shift-down</i> <br/> <b>preview-up</b> <i>shift-up</i> <br/> <b>preview-page-down</b> <br/> <b>preview-page-up</b> <br/> <b>preview-half-page-down</b> <br/> <b>preview-half-page-up</b> <br/> <b>preview-bottom</b> <br/> <b>preview-top</b> <br/> <b>print(...)</b> (add string to the output queue and print on normal exit) <br/> <b>put</b> (put the character to the prompt) <br/> <b>put(...)</b> (put the given string to the prompt) <br/> <b>refresh-preview</b> <br/> <b>rebind(...)</b> (rebind bindings after <b>unbind</b>) <br/> <b>reload(...)</b> (see below for the details) <br/> <b>reload-sync(...)</b> (see below for the details) <br/> <b>replace-query</b> (replace query string with the current selection) <br/> <b>search(...)</b> (trigger fzf search with the given string) <br/> <b>select</b> <br/> <b>select-all</b> (select all matches) <br/> <b>show-header</b> <br/> <b>show-input</b> <br/> <b>show-preview</b> <br/> <b>toggle</b> (<i>right-click</i>) <br/> <b>toggle-all</b> (toggle all matches) <br/> <b>toggle-in</b> (<b>--layout=reverse*</b> ? <b>toggle+up</b> : <b>toggle+down</b>) <br/> <b>toggle-out</b> (<b>--layout=reverse*</b> ? <b>toggle+down</b> : <b>toggle+up</b>) <br/> <b>toggle-bind</b> <br/> <b>toggle-header</b> <br/> <b>toggle-hscroll</b> <br/> <b>toggle-input</b> <br/> <b>toggle-multi-line</b> <br/> <b>toggle-preview</b> <br/> <b>toggle-preview-wrap</b> <br/> <b>toggle-preview-wrap-word</b> <br/> <b>toggle-raw</b> (toggle raw mode for displaying non-matching items) <br/> <b>toggle-search</b> (toggle search functionality) <br/> <b>toggle-sort</b> <br/> <b>toggle-track</b> (toggle global tracking option (<b>--track</b>)) <br/> <b>toggle-track-current</b> (toggle tracking of the current item) <br/> <b>toggle-wrap</b> <br/> <b>toggle-wrap-word</b> <i>ctrl-/</i> <i>alt-/</i> <br/> <b>toggle+down</b> <i>ctrl-i (tab)</i> <br/> <b>toggle+up</b> <i>btab (shift-tab)</i> <br/> <b>track-current</b> (track the current item; automatically disabled if focus changes) <br/> <b>transform(...)</b> (transform states using the output of an external command) <br/> <b>transform-border-label(...)</b> (transform border label using an external command) <br/> <b>transform-ghost(...)</b> (transform ghost text using an external command) <br/> <b>transform-header(...)</b> (transform header using an external command) <br/> <b>transform-header-lines(...)</b> (transform the number of <b>--header-lines</b> using an external command) <br/> <b>transform-header-label(...)</b> (transform header label using an external command) <br/> <b>transform-input-label(...)</b> (transform input label using an external command) <br/> <b>transform-list-label(...)</b> (transform list label using an external command) <br/> <b>transform-nth(...)</b> (transform nth using an external command) <br/> <b>transform-with-nth(...)</b> (transform with-nth using an external command) <br/> <b>transform-pointer(...)</b> (transform pointer using an external command) <br/> <b>transform-preview-label(...)</b> (transform preview label using an external command) <br/> <b>transform-prompt(...)</b> (transform prompt string using an external command) <br/> <b>transform-query(...)</b> (transform query string using an external command) <br/> <b>transform-search(...)</b> (trigger fzf search with the output of an external command) <br/> <b>trigger(...)</b> (trigger actions bound to a comma-separated list of keys and events) <br/> <b>unbind(...)</b> (unbind bindings) <br/> <b>unix-line-discard</b> <i>ctrl-u</i> <br/> <b>unix-word-rubout</b> <i>ctrl-w</i> <br/> <b>untrack-current</b> (stop tracking the current item; no-op if global tracking is enabled) <br/> <b>wait</b> (block action execution until search completes) <br/> <b>up</b> <i>ctrl-k up</i> <br/> <b>up-match</b> <i>ctrl-p</i> <i>alt-up</i> (move to the match above the cursor) <br/> <b>up-selected</b> (move to the selected item above the cursor) <br/> <b>yank</b> <i>ctrl-y</i></p>
<p>Each <b>transform*</b> action has a corresponding <b>bg-transform*</b> variant that runs the command in the background.</p>
 <h3>ACTION COMPOSITION</h3>
<p>Multiple actions can be chained using <b>+</b> separator.</p>
<p>e.g. <br/> <b>fzf --multi --bind 'ctrl-a:select-all+accept'</b> <br/> <b>fzf --multi --bind 'ctrl-a:select-all' --bind 'ctrl-a:+accept'</b></p>
<p>Any action after a terminal action that exits fzf, such as <b>accept</b> or <b>abort</b>, is ignored.</p>
 <h3>ACTION ARGUMENT</h3>
<p>An action denoted with <b>(...)</b> suffix takes an argument.</p>
<p>e.g. <br/> <b>fzf --bind 'ctrl-a:change-prompt(NewPrompt&gt; )'</b> <br/> <b>fzf --bind 'ctrl-v:preview(cat {})' --preview-window hidden</b></p>
<p>If the argument contains parentheses, fzf may fail to parse the expression. In that case, you can use any of the following alternative notations to avoid parse errors.</p>
<p> <br/> <b>action-name[...]</b> <br/> <b>action-name{...}</b> <br/> <b>action-name&lt;...&gt;</b> <br/> <b>action-name~...~</b> <br/> <b>action-name!...!</b> <br/> <b>action-name@...@</b> <br/> <b>action-name#...#</b> <br/> <b>action-name$...$</b> <br/> <b>action-name%...%</b> <br/> <b>action-name^...^</b> <br/> <b>action-name&amp;...&amp;</b> <br/> <b>action-name*...*</b> <br/> <b>action-name;...;</b> <br/> <b>action-name/.../</b> <br/> <b>action-name|...|</b> <br/> <b>action-name:...</b></p>
<p>The last one is the special form that frees you from parse errors as it does not expect the closing character. The catch is that it should be the last one in the comma-separated list of key-action pairs.</p>
 <h3>COMMAND EXECUTION</h3>
<p>With <b>execute(...)</b> action, you can execute arbitrary commands without leaving fzf. For example, you can turn fzf into a simple file browser by binding <b>enter</b> key to <b>less</b> command like follows.</p>
<p> <br/> <b>fzf --bind &quot;enter:execute(less {})&quot;</b></p>
<p>You can use the same placeholder expressions as in <b>--preview</b>.</p>
<p>fzf switches to the alternate screen when executing a command. However, if the command is expected to complete quickly, and you are not interested in its output, you might want to use <b>execute-silent</b> instead, which silently executes the command without the switching. Note that fzf will not be responsive until the command is complete. For asynchronous execution, start your command as a background process (i.e. appending <b>&amp;</b>).</p>
<p>On *nix systems, fzf runs the command with <b>$SHELL -c</b> if <b>SHELL</b> is set, otherwise with <b>sh -c</b>, so in this case make sure that the command is POSIX-compliant.</p>
<p><b>become(...)</b> action is similar to <b>execute(...)</b>, but it replaces the current fzf process with the specified command using <b><a href="/docs/linux/man/2-execve/">execve</a>(2)</b> system call.</p>
<p> <br/> <b>fzf --bind &quot;enter:become(vim {})&quot;</b></p>
 <h3>RELOAD INPUT</h3>
<p><b>reload(...)</b> action is used to dynamically update the input list without restarting fzf. It takes the same command template with placeholder expressions as <b>execute(...)</b>.</p>
<p>See <i>https://github.com/junegunn/fzf/issues/1750</i> for more info.</p>
<p>e.g. <br/> <b># Update the list of processes by pressing CTRL-R</b> <br/> <b> ps -ef | fzf --bind 'ctrl-r:reload(ps -ef)' --header 'Press CTRL-R to reload' \</b> <br/> <b> --header-lines=1 --layout=reverse</b></p>
<p> <br/> # Integration with ripgrep <br/> RG_PREFIX=&quot;rg --column --line-number --no-heading --color=always --smart-case &quot; <br/> INITIAL_QUERY=&quot;foobar&quot; <br/> FZF_DEFAULT_COMMAND=&quot;$RG_PREFIX '$INITIAL_QUERY'&quot; \ <br/> fzf --bind &quot;change:reload:$RG_PREFIX {q} || true&quot; \ <br/> --ansi --disabled --query &quot;$INITIAL_QUERY&quot;</p>
<p><b>reload-sync(...)</b> is a synchronous version of <b>reload</b> that replaces the list only when the command is complete. This is useful when the command takes a while to produce the initial output and you don't want fzf to run against an empty list while the command is running.</p>

<p>e.g. <br/> <b># You can still filter and select entries from the initial list for 3 seconds</b> <br/> <b> seq 100 | fzf --bind 'load:reload-sync(sleep 3; seq 1000)+unbind(load)'</b></p>
 <h3>TRANSFORM ACTIONS</h3>
<p>Actions with <b>transform-</b> prefix are used to transform the states of fzf using the output of an external command. The output of these commands are expected to be a single line of text.</p>
<p>e.g. <br/> <b>fzf --bind 'focus:transform-header:file --brief {}'</b></p>
<p><b>transform(...)</b> action runs an external command that should print a series of actions to be performed. The output should be in the same format as the payload of HTTP POST request to the <b>--listen</b> server.</p>
<p>e.g. <br/> <b># Disallow selecting an empty line</b> <br/> <b> printf &quot;1. Hello\n2. Goodbye\n\n3. Exit&quot; |</b> <br/> <b> fzf --height '~100%' --reverse --header 'Select one' \</b> <br/> <b> --bind 'enter:transform:[[ -n {} ]] &amp;&amp;</b> <br/> <b> echo accept ||</b> <br/> <b> echo &quot;change-header:Invalid selection&quot;'</b> <br/> <b> </b></p>
<p>A common mistake when writing a <b>transform</b> action is not escaping placeholder expressions when passing them back to fzf. In the following example, if you don't escape <b>{}</b>, fzf will immediately replace it with the single-quoted string of the current item. This causes single quotes to appear in the header and footer, and the script will break if any item contains double-quote characters.</p>
<p> <br/> <b>fzf --bind 'focus:transform:[[ $FZF_ACTION =~ up ]] &amp;&amp;</b> <br/> <b> echo &quot;change-header()+transform-footer:echo \{}&quot; ||</b> <br/> <b> echo &quot;change-footer()+transform-header:echo \{}&quot;'</b></p>
 <h3>TRANSFORM IN THE BACKGROUND</h3>
<p>Transform actions are synchronous, meaning fzf becomes unresponsive while the command runs. To avoid this, each <b>transform*</b> action has a corresponding <b>bg-transform*</b> variant that runs in the background. Unless you need to chain multiple transform actions where later ones depend on earlier results, prefer using the <b>bg</b> variant. To cancel currently running background transform processes, use <b>bg-cancel</b> action.</p>
 <h3>WAITING FOR SEARCH COMPLETION</h3>
<p>The <b>wait</b> action blocks the execution of subsequent actions until the current search completes. This is useful when chaining query-changing actions with motion actions like <b>best</b> or <b>first</b>, ensuring that the motion action operates on the complete search results rather than stale data.</p>
<p>e.g. <br/> <b>fzf --bind 'start:change-query(foo)+wait+best'</b></p>
<p>In this example, <b>change-query(foo)</b> starts an asynchronous search for the new query, <b>wait</b> blocks until the search completes, and <b>best</b> then moves the cursor to the best match in the complete result set.</p>
<p>The initial loading of the input is also considered a search in progress, so <b>start:wait</b> can be used to block until the input is fully loaded and searched.</p>
<p>While waiting, user input is ignored, except for keys bound to <b>abort</b> or <b>cancel</b> (<i>ctrl-c</i>, <i>ctrl-g</i>, <i>ctrl-q</i>, and <i>esc</i> by default), which cancel the wait and discard the pending actions instead of performing their usual role. The remaining actions of such a binding still run, so a binding like <b>esc:cancel+first</b> is possible.</p>
<p>Asynchronous <b>bg-transform-*</b> actions are not affected; their results are applied as soon as they arrive, even while waiting. For the same reason, <b>wait</b> does not pair with them: in <b>bg-transform-query(...)+wait</b>, the background command completes only after <b>wait</b> has already been evaluated, so the search its result eventually triggers is not waited for. Use the synchronous <b>transform-query(...)</b> variant instead when chaining with <b>wait</b>.</p>
<p>If the search takes long enough, fzf indicates that it is waiting by dimming the input, hiding the cursor, and showing <b>(..)</b> on the info line. This visual feedback is debounced so that quick searches do not cause flickering.</p>
<p>Note that when searches are triggered in rapid succession (e.g. via <b>--listen</b>), <b>wait</b> may unblock on the completion of an earlier search. Also, if the input source never completes, <b>wait</b> will block until cancelled.</p>
 <h3>PREVIEW BINDING</h3>
<p>With <b>preview(...)</b> action, you can specify multiple different preview commands in addition to the default preview command given by <b>--preview</b> option.</p>
<p>e.g. <br/> # Default preview command with an extra preview binding <br/> fzf --preview 'file {}' --bind '?:preview:cat {}'</p>
<p> <br/> # A preview binding with no default preview command <br/> # (Preview window is initially empty) <br/> fzf --bind '?:preview:cat {}'</p>
<p> <br/> # Preview window hidden by default, it appears when you first hit '?' <br/> fzf --bind '?:preview:cat {}' --preview-window hidden</p>
 <h3>CHANGE PREVIEW WINDOW ATTRIBUTES</h3>
<p><b>change-preview-window</b> action can be used to change the properties of the preview window. Unlike the <b>--preview-window</b> option, you can specify multiple sets of options separated by '|' characters.</p>
<p>e.g. <br/> # Rotate through the options using CTRL-/ <br/> fzf --preview 'cat {}' --bind 'ctrl-/:change-preview-window(right,70%|down,40%,border-horizontal|hidden|right)'</p>
<p> <br/> # The default properties given by `--preview-window` are inherited, so an empty string in the list is interpreted as the default <br/> fzf --preview 'cat {}' --preview-window 'right,40%,border-left' --bind 'ctrl-/:change-preview-window(70%|down,border-top|hidden|)'</p>
<p> <br/> # This is equivalent to toggle-preview action <br/> fzf --preview 'cat {}' --bind 'ctrl-/:change-preview-window(hidden|)'</p>
 <h2>AUTHOR</h2>
<p>Junegunn Choi (<i>junegunn.c@gmail.com</i>)</p>
 <h2>SEE ALSO</h2>
<p><b>Project homepage:</b></p>
<p><i>https://github.com/junegunn/fzf</i></p>
<p><b>Extra Vim plugin:</b></p>
<p><i>https://github.com/junegunn/fzf.vim</i></p>
 <h2>LICENSE</h2>
<p>MIT</p>
