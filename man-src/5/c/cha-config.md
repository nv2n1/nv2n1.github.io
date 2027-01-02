---
title: "cha-config(5)"
name: "cha-config"
section: "5"
letter: "c"
url: "/docs/linux/man/5-cha-config/"
description: "cha-config"
---

<h2>Configuration of Chawan</h2>
<p>Chawan supports configuration of various options like keybindings, user stylesheets, site preferences, etc. The configuration format is similar to toml, with the following exceptions:</p>
<ul> <li>Regular tables ([table]) and inline tables (table = {}) have different semantics. The first is additive, meaning default values are not removed. The second is destructive, and clears all default definitions in the table specified.</li> <li>[[table-array]] is sugar for [table-array.n], where n is the number of declared table arrays. For example, you can declare anonymous siteconfs using the syntax [[siteconf]].</li>
</ul>
<p>The canonical configuration file path is ~/.chawan/config.toml, but the search path accommodates XDG basedirs as well:</p>
<dl> 
<dt>1.</dt> 
<dd>config file specified through -C switch -&gt; use that</dd> 
<dt>2.</dt> 
<dd>$CHA_DIR is set -&gt; use $CHA_DIR/config.toml</dd> 
<dt>3.</dt> 
<dd>${XDG_CONFIG_HOME:-~/.config}/chawan/config.toml exists -&gt; use that</dd> 
<dt>4.</dt> 
<dd>~/.chawan/config.toml exists -&gt; use that</dd>
</dl>
<p>See the <i>Path handling</i> section for details on how the config directory can be accessed.</p>
<p>For a configuration template, see bonus/config.toml in the source distribution.</p> <h3>Start</h3>
<p>Start-up options are to be placed in the [start] section.</p>
<p>Following is a list of start-up options:</p>
<dl> 
<dt>visual-home = “about:chawan”</dt> 
<dd><b>URL</b></dd>
</dl>
<p>Page opened when Chawan is called with the -V option and no other pages are passed as arguments.</p>
<dl> 
<dt>startup-script = “”</dt> 
<dd><b>JavaScript code</b></dd>
</dl>
<p>Script Chawan runs on start-up. Pages will not be loaded until this function exits. (Note however that asynchronous functions like setTimeout do not block loading.)</p>
<dl> 
<dt>headless = false</dt> 
<dd><b>boolean</b> / <b>“dump”</b></dd>
</dl>
<p>When set to true or “dump”, the browser does not take input; instead, it prints a rendered version of all buffers in order, then exits. The difference between true and “dump” is that true first waits for all scripts and network requests to run to completion, while “dump” does not. This means that true may never exit when scripting is enabled (e.g. if a script sets setInterval.) Piping cha to an external program or passing the -d switch has the same effect as setting this option to “dump”.</p>
<dl> 
<dt>console-buffer = true</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>Whether Chawan should open a console buffer in non-headless mode. Warning: this is only useful for debugging. Disabling this option without manually redirecting standard error will result in error messages randomly appearing on your screen.</p> <h3>Buffer</h3>
<p>Buffer options are to be placed in the [buffer] section.</p>
<p>These options are global to all buffers. For more granular filtering, use [[siteconf]].</p>
<p>Example:</p>
<dl> 
 
<dd> <pre><b>[buffer]</b>
<i># show images on all websites</i>
images = true
<i># disable website CSS</i>
styling = false
<i># Specify user styles.</i>
user-style = '''
/* you can import external UA styles like this: */
@import 'user.css';
/* or just insert the style inline as follows. */
/* enforce the default text-decoration for links (i.e. underline). */
a[href] { text-decoration: revert !important }
@media (monochrome) { /* only in color-mode &quot;monochrome&quot; (or -M) */
	/* disable UA style of bold font (no need for important here) */
	a[href]:hover { font-weight: initial }
	/* ...and italicize the font on hover instead.
	 * here we use important because we don't want websites to
	 * override the value. */
	a[href]:hover { font-style: italic !important }
}
'''
<i># You *can* set scripting to true here, but I strongly recommend using</i>
<i># [[siteconf]] to enable it on a per-site basis instead.</i>
    </pre> </dd>
</dl>
<p>Following is a list of buffer options:</p>
<dl> 
<dt>styling = true</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>Enable/disable author style sheets. Note that disabling this does not affect user styles.</p>
<dl> 
<dt>scripting = false</dt> 
<dd><b>boolean</b> / <b>“app”</b></dd>
</dl>
<p>Enable/disable JavaScript in <i>all</i> buffers. &quot;app&quot; also enables JavaScript APIs that can be used to fingerprint users (e.g. querying the window’s size). This may achieve better compatibility with websites that behave like applications, at the cost of reduced privacy. For security and performance reasons, users are encouraged to selectively enable JavaScript with [[siteconf]] instead of using this setting.</p>
<dl> 
<dt>images = false</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>Enable/disable inline image display.</p>
<dl> 
<dt>cookie = false</dt> 
<dd><b>boolean</b> / <b>“save”</b></dd>
</dl>
<p>Enable/disable cookies on sites. If the string “save” is specified, then cookies are also saved to external.cookie-file. true still reads cookies.txt, but does not modify it. In Chawan, each website gets a separate cookie jar, so websites relying on cross-site cookies may not work as expected. You may use the [[siteconf]] &quot;share-cookie-jar&quot; setting to adjust this behavior for specific sites.</p>
<dl> 
<dt>referer-from = false</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>Enable/disable the “Referer” header. Defaults to false. For privacy reasons, users are encouraged to leave this option disabled, only enabling it for specific sites in [[siteconf]].</p>
<dl> 
<dt>autofocus = false</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>When set to true, elements with an “autofocus” attribute are focused on automatically after the buffer is loaded. If scripting is enabled, this also allows scripts to focus on elements.</p>
<dl> 
<dt>meta-refresh = “ask”</dt> 
<dd><b>“never”</b> / <b>“always”</b> / <b>“ask”</b></dd>
</dl>
<p>Whether or not http-equiv=refresh meta tags should be respected. “never” completely disables them, “always” automatically accepts all of them, “ask” brings up a pop-up menu.</p>
<dl> 
<dt>history = true</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>Whether or not browsing history should be saved to the disk.</p>
<dl> 
<dt>mark-links = false</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>Add numeric markers before links. In headless/dump mode, this also prints a list of URLs after the page.</p>
<dl> 
<dt>user-style = “”</dt> 
<dd><b>CSS stylesheet</b></dd>
</dl>
<p>A user stylesheet applied to all buffers. External stylesheets can be imported using the @import 'file.css'; syntax. Paths are relative to the configuration directory. Nested @import is not supported yet.</p> <h3>Search</h3>
<p>Search options are to be placed in the [search] section.</p>
<p>Following is a list of search options:</p>
<dl> 
<dt>wrap = true</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>Whether on-page searches should wrap around the document.</p>
<dl> 
<dt>ignore-case = “auto”</dt> 
<dd><b>“auto”</b> / <b>boolean</b></dd>
</dl>
<p>When set to true, document-wide searches are case-insensitive by default. When set to “auto”, searches are only case-sensitive when the search term includes a capital letter. Note: this can also be overridden inline in the search bar (vim-style), with the escape sequences \c (ignore case) and \C (strict case). See search mode for details.</p> <h3>Encoding</h3>
<p>Encoding options are to be placed in the [encoding] section.</p>
<p>Following is a list of encoding options:</p>
<dl> 
<dt>document-charset = [“utf-8”, “sjis”, “euc-jp”, “latin2”]</dt> 
<dd><b>array of charset label strings</b></dd>
</dl>
<p>List of character sets for loading documents. All listed character sets are enumerated until the document has been decoded without errors. In HTML, meta tags and the BOM may override this with a different charset, so long as the specified charset can decode the document correctly.</p>
<dl> 
<dt>display-charset = “auto”</dt> 
<dd><b>charset label string</b> / <b>“auto”</b></dd>
</dl>
<p>Character set for keyboard input and displaying documents. Used in dump mode as well. (This means that e.g. cha -I EUC-JP -O UTF-8 a &gt; b is roughly equivalent to iconv -f EUC-JP -t UTF-8.)</p> <h3>External</h3>
<p>External options are to be placed in the [external] section.</p>
<p>Following is a list of external options:</p>
<dl> 
<dt>tmpdir = {usually “/tmp/cha-tmp-user”}</dt> 
<dd><b>path</b></dd>
</dl>
<p>Directory used to save temporary files.</p>
<dl> 
<dt>editor = “${VISUAL:-${EDITOR:-vi}}”</dt> 
<dd><b>shell command</b></dd>
</dl>
<p>External editor command. %s is substituted for the file name, %d for the line number.</p>
<dl> 
<dt>mailcap = [“~/.mailcap”, “/etc/mailcap”, “/usr/local/etc/mailcap”]</dt> 
<dd><b>array of paths</b></dd>
</dl>
<p>Search path for mailcap files. See <b>cha-mailcap</b>(5) for details. Directories specified first have higher precedence.</p>
<dl> 
<dt>mime-types = [“~/.mime.types”, “/etc/mime.types”, “/usr/local/etc/mime.types”]</dt> 
<dd><b>array of paths</b></dd>
</dl>
<p>Search path for mime.types files. See <b>cha-mime.types</b>(5) for details.</p>
<dl> 
<dt>auto-mailcap = “$CHA_DIR/mailcap”</dt> 
<dd><b>path</b></dd>
</dl>
<p>Mailcap file for entries that are automatically executed. The “Open as” prompt also saves entries in this file. For backwards-compatibility, if this is “mailcap” and the file does not exist, Chawan will also check “auto.mailcap”.</p>
<dl> 
<dt>cgi-dir = [“$CHA_DIR/cgi-bin”, “$CHA_LIBEXEC_DIR/cgi-bin”]</dt> 
<dd><b>array of paths</b></dd>
</dl>
<p>Search path for local CGI scripts. See <b>cha-cgi</b>(5) for details.</p>
<dl> 
<dt>urimethodmap = [“$CHA_DIR/urimethodmap”, “~/.urimethodmap”, “/etc/urimethodmap”]</dt> 
<dd><b>array of paths</b></dd>
</dl>
<p>Search path for urimethodmap files. See <b>cha-urimethodmap</b>(5) for details.</p>
<dl> 
<dt>w3m-cgi-compat = false</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>Enable local CGI compatibility with w3m. In short, it redirects file:///cgi-bin/* and file:///$LIB/cgi-bin/* to cgi-bin:*. See <b>cha-cgi</b>(5) for details.</p>
<dl> 
<dt>download-dir = “${TMPDIR:-/tmp}/”</dt> 
<dd><b>path</b></dd>
</dl>
<p>Path to pre-fill for “Save to:” prompts.</p>
<dl> 
<dt>show-download-panel = true</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>Whether about:downloads should be opened after starting a download.</p>
<dl> 
<dt>copy-cmd = “xsel -bi”</dt> 
<dd><b>shell command</b></dd>
</dl>
<p>Command to use for “copy to clipboard” operations. When input.osc52-copy is set to “auto” (the default), copy-cmd is ignored if support for OSC 52 is detected.</p>
<dl> 
<dt>paste-cmd = “xsel -bo”</dt> 
<dd><b>shell command</b></dd>
</dl>
<p>Command to use for “read from clipboard” operations.</p>
<dl> 
<dt>bookmark = “$CHA_DATA_DIR/bookmark.md”</dt> 
<dd><b>path</b></dd>
</dl>
<p>Path to the bookmark.md file. (The file it points to should have a .md extension, so that its type can be correctly deduced.)</p>
<dl> 
<dt>history-file = “$CHA_DATA_DIR/history.uri”</dt> 
<dd><b>path</b></dd>
</dl>
<p>Path to the history file.</p>
<dl> 
<dt>history-size = 100</dt> 
<dd><b>number</b></dd>
</dl>
<p>Maximum length of the history file.</p>
<dl> 
<dt>cookie-file = “$CHA_DATA_DIR/cookies.txt”</dt> 
<dd><b>path</b></dd>
</dl>
<p>Path to the cookie file. The format is equivalent to curl’s “cookies.txt” format, except that a “jar@” part is prepended for cookies that belong in a different jar than the domain. Cookies from this file are used if “buffer.cookie” (or its equivalent siteconf override) is set to true or &quot;save&quot;. This means that true sets the cookie-file to a “read-only” mode.</p> <h3>Input</h3>
<p>Input options are to be placed in the [input] section.</p>
<dl> 
<dt>vi-numeric-prefix = true</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>Whether vi-style numeric prefixes to commands should be accepted. Only applies for keybindings defined in [page].</p>
<dl> 
<dt>use-mouse = “auto”</dt> 
<dd><b>boolean</b> / <b>“auto”</b></dd>
</dl>
<p>Whether Chawan is allowed to intercept mouse clicks. The current implementation imitates w3m. When set to “auto” (the default), Chawan tries to detect whether mouse support is available.</p>
<dl> 
<dt>osc52-copy = “auto”</dt> 
<dd><b>boolean</b> / <b>“auto”</b></dd>
</dl>
<p>Whether Chawan should use the OSC 52 escape sequence for copying to the clipboard directly through the terminal. When available, OSC 52 overrides external.copy-cmd. When set to “auto” (the default), Chawan tries to detect whether OSC 52 is available on launch.</p>
<dl> 
<dt>osc52-primary = “auto”</dt> 
<dd><b>boolean</b> / <b>“auto”</b></dd>
</dl>
<p>Whether Chawan should try to set the primary selection through OSC 52. This happens automatically on mouse selection, and also on all clipboard copies. When set to “auto” (the default), Chawan tries to detect whether the terminal is capable of setting the primary selection. Note that very few terminals actually implement OSC 52 correctly (to my knowledge, only XTerm and Kitty), and on other terminals this might even break copying to the clipboard selection.</p>
<dl> 
<dt>bracketed-paste = “auto”</dt> 
<dd><b>boolean</b> / <b>“auto”</b></dd>
</dl>
<p>Whether Chawan should ask for bracketed paste. When true, the terminal will (hopefully) mark pasted text with escape sequences, which a) ensures that pasting a newline character into the line editor does not submit the editor, b) allows Chawan to intercept text pasted into the pager, automatically loading it into the browser’s URL bar. When set to “auto” (the default), Chawan tries to only enable bracketed paste if the terminal is known not to misbehave when trying to do so.</p>
<dl> 
<dt>wheel-scroll = 5</dt> 
<dd><b>number</b></dd>
</dl>
<p>Number of lines to scroll for a mouse wheel event.</p>
<dl> 
<dt>side-wheel-scroll = 5</dt> 
<dd><b>number</b></dd>
</dl>
<p>Number of columns to scroll for a mouse side-wheel event.</p>
<dl> 
<dt>link-hint-chars = “abcdefghijklmnoprstuvxyz”</dt> 
<dd><b>string</b></dd>
</dl>
<p>A string of characters to use in toggleLinkHints. Any Unicode codepoint is accepted, and they are ordered as specified in this option.</p>
<p>Examples:</p>
<dl> 
 
<dd> <pre>[input]
vi-numeric-prefix = true
[page]
# Here, the arrow function will be called with the vi numbered prefix if
# one was input, and with no argument otherwise.
# The numeric prefix can never be zero, so it is safe to test for undefined
# using the ternary operator.
G = 'n =&gt; n ? pager.gotoLine(n) : pager.cursorLastLine()'
    </pre> </dd>
</dl> <h3>Network</h3>
<p>Network options are to be placed in the [network] section.</p>
<dl> 
<dt>max-redirect = 10</dt> 
<dd><b>number</b></dd>
</dl>
<p>Maximum number of redirections to follow.</p>
<dl> 
<dt>max-net-connections = 12</dt> 
<dd><b>number</b></dd>
</dl>
<p>Maximum number of simultaneous network connections allowed in one buffer. Further connections are held back until the number returns below the threshold.</p>
<dl> 
<dt>prepend-scheme = “https://”</dt> 
<dd><b>string</b></dd>
</dl>
<p>Prepend this to URLs passed to Chawan (or typed into the URL bar) without a scheme. Note that local files (file: scheme) will always be checked first; only if this fails, Chawan will retry the request with prepend-scheme set as the scheme.</p>
<dl> 
<dt>proxy = “”</dt> 
<dd><b>URL</b></dd>
</dl>
<p>Specify a proxy for all network requests Chawan makes. Currently, the formats http://user:pass@domain and socks5://user:pass@domain are accepted. Unlike in curl, socks5h is an alias of socks5, and DNS requests are always tunneled. Can be overridden by siteconf.</p>
<dl> 
<dt>default-headers = {see bonus/config.toml}</dt> 
<dd><b>table</b></dd>
</dl>
<p>Specify a table of default headers for all HTTP(S) network requests. Can be overridden by siteconf.</p>
<dl> 
<dt>allow-http-from-file = false</dt> 
<dd><b>boolean</b></dd>
</dl>
<p><b>WARNING: think twice before enabling this.</b> Allows HTTP and HTTPS requests from the file: and stream: schemes. This is a bad idea in general, because it allows local files to ping remote servers (a functionality commonly abused by HTML e-mails to track your mailbox activity). On the other hand, it allows loading images in HTML e-mails if you don’t care about the privacy implications.</p> <h3>Display</h3>
<p>Display options are to be placed in the [display] section.</p>
<p>Following is a list of display options:</p>
<dl> 
<dt>color-mode = “auto”</dt> 
<dd><b>“monochrome”</b> / <b>“ansi”</b> / <b>“eight-bit”</b> / <b>“true-color”</b> / <b>“auto”</b></dd>
</dl>
<p>Set the color mode. “auto” for automatic detection, “monochrome” for black on white, “ansi” for eight ANSI plus eight aixterm colors, “eight-bit” for 256-color mode, and “true-color” for 24-bit colors.</p>
<dl> 
<dt>format-mode = “auto”</dt> 
<dd><b>“auto”</b> / <b>[“bold”, “italic”,</b> <b>“underline”, “reverse”, “strike”, “overline”,</b> <b>“blink”]</b></dd>
</dl>
<p>Specifies allowed output formatting modes. Accepts the string “auto” or an array of specific attributes. “auto” (the default) tries to detect supported formatting modes when launched visually, and omits all formatting modes in dump mode. An empty array ([]) disables formatting even in visual mode.</p>
<dl> 
<dt>no-format-mode = [“overline”]</dt> 
<dd><b>[“bold”, “italic”, “underline”, “reverse”,</b> <b>“strike”, “overline”, “blink”]</b></dd>
</dl>
<p>Disable specific formatting modes.</p>
<dl> 
<dt>image-mode = “auto”</dt> 
<dd><b>“auto”</b> / <b>“none”</b> / <b>“sixel”</b> / <b>“kitty”</b></dd>
</dl>
<p>Specifies the image output mode. “sixel” uses sixels for output, “kitty” uses the Kitty image display protocol, “none” disables image display completely. “auto” (the default) detects sixel or kitty support automatically, and falls back to “none” when neither are available. This is expected to work on all known terminals with functional image support. Note that buffer.images must be enabled for images to load at all.</p>
<dl> 
<dt>sixel-colors = “auto”</dt> 
<dd><b>“auto”</b> / <b>2..65535</b></dd>
</dl>
<p>Only applies when display.image-mode=&quot;sixel&quot;. Setting this to a number overrides the number of sixel color registers reported by the terminal.</p>
<dl> 
<dt>alt-screen = “auto”</dt> 
<dd><b>“auto”</b> / <b>boolean</b></dd>
</dl>
<p>Enable/disable the alternative screen. “auto” (the default) tries to detect support for this feature. (However, since Chawan does not link to terminfo, you should not expect hacks which remove the respective terminfo description to work.)</p>
<dl> 
<dt>highlight-color = “-cha-ansi(bright-cyan)”</dt> 
<dd><b>CSS color</b></dd>
</dl>
<p>Set the highlight color for incremental search and marks. CSS color names, hex values, and color functions are all accepted. In monochrome mode, this setting is ignored; instead, reverse video is used.</p>
<dl> 
<dt>highlight-marks = true</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>Enable/disable highlighting of marks.</p>
<dl> 
<dt>double-width-ambiguous = false</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>Assume the terminal displays characters in the East Asian Ambiguous category as double-width characters. Useful when e.g. ○ occupies two cells.</p>
<dl> 
<dt>minimum-contrast = 100</dt> 
<dd><b>0..235</b></dd>
</dl>
<p>Specify the minimum difference between the luminance (Y) of the default terminal background and the foreground as represented in YUV. 0 disables this function (i.e. allows black letters on black background, etc). Note: in the past, this option used to apply to all colors, but since v0.3 Chawan only performs color contrast correction when either the foreground or background color is the terminal default. Also, the contrast correction algorithm is still not perfect, so future changes are to be expected.</p>
<dl> 
<dt>set-title = true</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>Set the terminal emulator’s window title to that of the current page.</p>
<dl> 
<dt>default-background-color = “auto”</dt> 
<dd><b>“auto”</b> / <b>RGB color</b></dd>
</dl>
<p>Overrides the assumed background color of the terminal. “auto” leaves background color detection to Chawan.</p>
<dl> 
<dt>default-foreground-color = “auto”</dt> 
<dd><b>“auto”</b> / <b>RGB color</b></dd>
</dl>
<p>Sets the assumed foreground color of the terminal. “auto” leaves foreground color detection to Chawan.</p>
<dl> 
<dt>columns = 80, lines = 24, pixels-per-column = 9, pixels-per-line = 18</dt> 
<dd><b>number</b></dd>
</dl>
<p>Fallback values for the number of columns, lines, pixels per column, and pixels per line for the cases where it cannot be determined automatically. (For example, these values are used in dump mode.)</p>
<dl> 
<dt>force-columns = false, force-lines = false, force-pixels-per-column = false, force-pixels-per-line = false</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>Force-set columns, lines, pixels per column, or pixels per line to the fallback values provided above.</p> <h3>Status</h3>
<p>Options concerning the status bar (last line on the screen) are to be placed in the [status] section.</p>
<p>Following is a list of status options:</p>
<dl> 
<dt>show-cursor-position = true</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>Whether or not the current line number should be displayed.</p>
<dl> 
<dt>show-hover-link = true</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>Whether or not the link under the cursor should be displayed.</p>
<dl> 
<dt>format-mode = “reverse”</dt> 
<dd><b>{see [display] section}</b></dd>
</dl>
<p>Formatting of the status bar.</p> <h3>Omnirule</h3>
<p>The omni-bar (by default opened with C-l) can be used to perform searches using omni-rules. These are to be specified as sub-keys to table [omnirule]. (The sub-key itself is ignored; you can use anything as long it doesn’t conflict with other keys.)</p>
<p>Examples:</p>
<dl> 
 
<dd> <pre># Search using DuckDuckGo Lite.
# (This rule is included in the default config, although C-k invokes
# Brave search.)
[omnirule.ddg]
match = '^ddg:'
substitute-url = '(x) =&gt; &quot;https://lite.duckduckgo.com/lite/?kp=-1&amp;kd=-1&amp;q=&quot; + encodeURIComponent(x.split(&quot;:&quot;).slice(1).join(&quot;:&quot;))'
# To use the above rule, open the URL bar with C-k, clear it with
# C-u, and type ddg:keyword.
# Alternatively, you can also redefine C-k like:
[page]
'C-k' = '() =&gt; pager.load(&quot;ddg:&quot;)'
# Search using Wikipedia, Firefox-style.
# The [[omnirule]] syntax introduces an anonymous omnirule; it is
# equivalent to the named one.
[[omnirule]]
match = '^@wikipedia'
substitute-url = '(x) =&gt; &quot;https://en.wikipedia.org/wiki/Special:Search?search=&quot; + encodeURIComponent(x.replace(/@wikipedia/, &quot;&quot;))'
    </pre> </dd>
</dl>
<p>As noted above, the default config includes some built-in rules, selected according to the maintainer’s preference and the minimum criterion that they must work without cookies and JavaScript. Currently, these are:</p>
<ul> <li>ddg: - DuckDuckGo Lite.</li> <li>br: - Brave Search.</li> <li>wk: - English Wikipedia.</li> <li>wd: - English Wikitionary.</li> <li>mo: - Mojeek.</li>
</ul>
<p>Omnirule options:</p>
<dl> 
<dt>match</dt> 
<dd><b>regex</b></dd>
</dl>
<p>Regular expression used to match the input string. Note that websites passed as arguments are matched as well. Note: regexes are handled according to the match mode regex handling rules.</p>
<dl> 
<dt>substitute-url</dt> 
<dd><b>JavaScript function</b></dd>
</dl>
<p>A JavaScript function Chawan will pass the input string to. If a new string is returned, it will be parsed instead of the old one.</p> <h3>Siteconf</h3>
<p>Configuration options can be specified for individual sites. Entries are to be specified as sub-keys to table [siteconf]. (The sub-key itself is ignored; you can use anything as long it doesn’t conflict with other keys.)</p>
<p>Most siteconf options can also be specified globally; see the “overrides” field.</p>
<p>Examples:</p>
<dl> 
 
<dd> <pre># Enable cookies on the orange website for log-in.
[siteconf.hn]
url = 'https://news\.ycombinator\.com/.*'
cookie = true
# Redirect npr.org to text.npr.org.
[siteconf.npr]
host = '(www\.)?npr\.org'
rewrite-url = '''
(x) =&gt; {
	x.host = &quot;text.npr.org&quot;;
	const s = x.pathname.split('/');
	x.pathname = s.at(s.length &gt; 2 ? -2 : 1);
	/* No need to return; URL objects are passed by reference. */
}
'''
# Allow cookie sharing on *sr.ht domains.
[siteconf.sr-ht]
host = '(.*\.)?sr\.ht' # either 'something.sr.ht' or 'sr.ht'
cookie = true # enable cookies (read-only; use &quot;save&quot; to persist them)
share-cookie-jar = 'sr.ht' # use the cookie jar of 'sr.ht' for all matched hosts
# Use the &quot;vector&quot; skin on Wikipedia.
# The [[siteconf]] syntax introduces an anonymous siteconf; it is
# equivalent to the above ones.
[[siteconf]]
url = '^https?://[a-z]+\.wikipedia\.org/wiki/(?!.*useskin=.*)'
rewrite-url = 'x =&gt; x.searchParams.append(&quot;useskin&quot;, &quot;vector&quot;)'
# Make imgur send us images.
[siteconf.imgur]
host = '(i\.)?imgur\.com'
default-headers = {
	User-Agent = &quot;Mozilla/5.0 chawan&quot;,
	Accept = &quot;*/*&quot;,
	Accept-Encoding = &quot;gzip, deflate&quot;,
	Accept-Language = &quot;en;q=1.0&quot;,
	Pragma = &quot;no-cache&quot;,
	Cache-Control = &quot;no-cache&quot;
}
    </pre> </dd>
</dl>
<p>Siteconf options:</p>
<dl> 
<dt>url</dt> 
<dd><b>regex</b></dd>
</dl>
<p>Regular expression used to match the URL. Either this or the host option must be specified. Note: regexes are handled according to the match mode regex handling rules.</p>
<dl> 
<dt>host</dt> 
<dd><b>regex</b></dd>
</dl>
<p>Regular expression used to match the host part of the URL (i.e. domain name/ip address). Either this or the url option (but not both) must be specified. Note: regexes are handled according to the match mode regex handling rules.</p>
<dl> 
<dt>rewrite-url</dt> 
<dd><b>JavaScript function</b></dd>
</dl>
<p>A JavaScript function Chawan will pass the site’s URL object to. If a new URL is returned, or the URL object is modified in any way, Chawan will transparently redirect the user to this new URL.</p>
<dl> 
<dt>cookie = buffer.cookie</dt> 
<dd><b>boolean</b> / <b>“save”</b></dd>
</dl>
<p>Whether loading (with “save”, also saving) cookies should be allowed for this URL.</p>
<dl> 
<dt>share-cookie-jar</dt> 
<dd><b>host string</b></dd>
</dl>
<p>Cookie jar to use for this domain. Useful for e.g. sharing cookies with subdomains.</p>
<dl> 
<dt>referer-from = buffer.referer-from</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>Whether or not Chawan should send a Referer header when opening requests originating from this domain. Simplified example: if you click a link on a.com that refers to b.com, and referer-from is true, b.com is sent “a.com” as the Referer header.</p>
<dl> 
<dt>scripting = buffer.scripting</dt> 
<dd><b>boolean</b> / <b>“app”</b></dd>
</dl>
<p>Enable/disable JavaScript execution on this site. See buffer.scripting for details.</p>
<dl> 
<dt>styling = buffer.styling</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>Enable/disable author styles (CSS) on this site.</p>
<dl> 
<dt>images = buffer.images</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>Enable/disable loading of images on this site.</p>
<dl> 
<dt>document-charset = encoding.document-charset</dt> 
<dd><b>charset label string</b></dd>
</dl>
<p>Specify the default encoding for this site.</p>
<dl> 
<dt>proxy = network.proxy</dt> 
<dd><b>URL string</b></dd>
</dl>
<p>Specify a proxy for network requests fetching contents of this buffer.</p>
<dl> 
<dt>default-headers = network.default-headers</dt> 
<dd><b>table</b></dd>
</dl>
<p>Specify a list of default headers for HTTP(S) network requests to this buffer.</p>
<dl> 
<dt>insecure-ssl-no-verify = false</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>When set to true, this disables peer and hostname verification for SSL keys on this site, like curl --insecure would. Please do not use this unless you are absolutely sure you know what you are doing.</p>
<dl> 
<dt>autofocus = buffer.autofocus</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>When set to true, elements with an “autofocus” attribute are focused on automatically after the buffer is loaded. If scripting is enabled, this also allows scripts to focus on elements.</p>
<dl> 
<dt>meta-refresh = buffer.meta-refresh</dt> 
<dd><b>“never”</b> / <b>“always”</b> / <b>“ask”</b></dd>
</dl>
<p>Whether or not http-equiv=refresh meta tags and headers should be respected. “never” completely disables them, “always” automatically accepts all of them, “ask” brings up a pop-up menu.</p>
<dl> 
<dt>history = buffer.history</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>Whether or not browsing history should be saved to the disk for this URL.</p>
<dl> 
<dt>mark-links = buffer.mark-links</dt> 
<dd><b>boolean</b></dd>
</dl>
<p>Add numeric markers before links.</p>
<dl> 
<dt>user-style = buffer.user-style</dt> 
<dd><b>string</b></dd>
</dl>
<p>Specify a user style sheet specific to the site. Refer to buffer.user-style for details.</p> <h3>Keybindings</h3>
<p>Keybindings are to be placed in these sections:</p>
<ul> <li>for pager interaction: [page]</li> <li>for line editing: [line]</li>
</ul>
<p>Keybindings are configured using the syntax</p>
<dl> 
 
<dd> <pre>'&lt;keybinding&gt;' = '&lt;action&gt;'
    </pre> </dd>
</dl>
<p>Where &lt;keybinding&gt; is a combination of unicode characters using the syntax described below.</p>
<p>&lt;action&gt; is either a command defined in the [cmd] section, or a JavaScript expression. This document only describes the pre-defined actions in the default config; for a description of the API, see <b>cha-api</b>(7).</p>
<p>Examples:</p>
<dl> 
 
<dd> <pre><i># show change URL when Control, Escape and j are pressed</i>
'C-M-j' = 'load'
<i># go to the first line of the page when g is pressed twice without a preceding</i>
<i># number, or to the line when a preceding number is given.</i>
'g g' = 'gotoLineOrStart'
<i># JS functions and expressions are accepted too. Following replaces the</i>
<i># default search engine with DuckDuckGo Lite.</i>
<i># (See api.md for a list of available functions, and a discussion on how</i>
<i># to add your own &quot;namespaced&quot; commands like above.)</i>
'C-k' = '() =&gt; pager.load(&quot;ddg:&quot;)'
    </pre> </dd>
</dl> <h3>Keybinding format</h3>
<p>A keybinding is a space-separated list of keys, optionally prefixed by modifiers S- (shift), C- (control), or M- (meta).</p>
<p>In general, ASCII/Unicode keys can be written as-is. The exception is space, which is written as SPC.</p>
<p>Other supported named keys are: TAB, ESC, RET (return key), LF (enter key/line feed), Left, Up, Down, Right (cursor keys), PageUp, PageDown (page up/down), Home, End, and function keys F1 through F20.</p>
<p>For backwards-compatibility, spaces can be omitted from key sequences that do not start with an upper-case letter. For example, 'gg' and 'g g' are equivalent. However, components that start with an upper-case letter (e.g. 'Gg') are reserved for key names, so those must be space-separated (e.g. 'G g') to avoid ambiguous parsing.</p>
<p>Also, for backwards-compatibility, spaces at the beginning/end of the keybinding are translated to SPC.</p> <h3>Pager actions</h3>
<p>Default keybindings are highlighted in <b>bold</b>.</p>
<dl> 
<dt>quit</dt> 
<dd><b>q</b></dd>
</dl>
<p>Exit the browser.</p>
<dl> 
<dt>suspend</dt> 
<dd><b>C-z</b></dd>
</dl>
<p>Temporarily suspend the browser Note: this also suspends e.g. buffer processes or CGI scripts. So if you are downloading something, that will be delayed until you restart the process.</p>
<dl> 
<dt>load</dt> 
<dd><b>C-l</b></dd>
</dl>
<p>Open the current address in the URL bar.</p>
<dl> 
<dt>loadCursor</dt> 
<dd><b>M-l</b></dd>
</dl>
<p>Open the address of the link or image being hovered in the URL bar. If no link/image is under the cursor, an empty URL bar is opened.</p>
<dl> 
<dt>loadEmpty</dt> 
<dd>Open an empty address bar.</dd> 
<dt>webSearch</dt> 
<dd><b>C-k</b></dd>
</dl>
<p>Open the URL bar with an arbitrary search engine. At the moment, this is Brave Search, but this may change in the future.</p>
<dl> 
<dt>dupeBuffer</dt> 
<dd><b>M-u</b></dd>
</dl>
<p>Duplicate the current buffer. This is a shallow clone, so modifications to one buffer will affect the other.</p>
<dl> 
<dt>reloadBuffer</dt> 
<dd><b>U</b></dd>
</dl>
<p>Open a new buffer with the current buffer’s URL, replacing the current buffer.</p>
<dl> 
<dt>lineInfo</dt> 
<dd><b>C-g</b></dd>
</dl>
<p>Display information about the current line on the status line.</p>
<dl> 
<dt>toggleSource</dt> 
<dd><b>\</b></dd>
</dl>
<p>If viewing an HTML buffer, open a new buffer with its source. Otherwise, open the current buffer’s contents as HTML.</p>
<dl> 
<dt>saveScreen</dt> 
<dd><b>s s</b></dd>
</dl>
<p>Save the rendered buffer to a file.</p>
<dl> 
<dt>saveSource</dt> 
<dd><b>s S</b></dd>
</dl>
<p>Save the buffer’s source to a file.</p>
<dl> 
<dt>editScreen</dt> 
<dd><b>s e</b></dd>
</dl>
<p>Open the rendered buffer in an editor.</p>
<dl> 
<dt>editSource</dt> 
<dd><b>s E</b></dd>
</dl>
<p>Open the buffer’s source in an editor.</p>
<dl> 
<dt>discardBuffer</dt> 
<dd><b>D</b></dd>
</dl>
<p>Discard the current buffer, and move back to the previous/next buffer depending on what the previously viewed buffer was.</p>
<dl> 
<dt>discardBufferPrev, discardBufferNext</dt> 
<dd><b>d ,</b>, <b>d .</b></dd>
</dl>
<p>Discard the current buffer, and move back to the previous/next buffer, or open the link under the cursor.</p>
<dl> 
<dt>discardTree</dt> 
<dd><b>M-d</b></dd>
</dl>
<p>Discard all child buffers of the current buffer.</p>
<dl> 
<dt>nextBuffer, prevBuffer</dt> 
<dd><b>.</b>, <b>,</b></dd>
</dl>
<p>Switch to the next or previous buffer respectively.</p>
<dl> 
<dt>enterCommand</dt> 
<dd><b>M-c</b></dd>
</dl>
<p>Directly enter a JavaScript command. Note that this interacts with the pager, not the website being displayed.</p>
<dl> 
<dt>searchForward, searchBackward</dt> 
<dd>Search for a string in the current buffer, forwards or backwards.</dd> 
<dt>isearchForward, searchBackward</dt> 
<dd><b>/</b>, <b>?</b></dd>
</dl>
<p>Incremental-search for a string, highlighting the first result, forwards or backwards.</p>
<dl> 
<dt>searchNext, searchPrev</dt> 
<dd><b>n</b>, <b>N</b></dd>
</dl>
<p>Jump to the nth (or if unspecified, first) next/previous search result.</p>
<dl> 
<dt>peek</dt> 
<dd>Display a message of the current buffer’s URL on the status line.</dd> 
<dt>peekCursor</dt> 
<dd><b>u</b></dd>
</dl>
<p>Display a message of the URL or title under the cursor on the status line. Multiple calls allow cycling through the two. (i.e. by default, press u once -&gt; title, press again -&gt; URL)</p>
<dl> 
<dt>showFullAlert</dt> 
<dd><b>s u</b></dd>
</dl>
<p>Show the last alert inside the line editor. You can also view previous ones using C-p or C-n.</p>
<dl> 
<dt>copyURL</dt> 
<dd><b>M-y</b></dd>
</dl>
<p>Copy the current buffer’s URL to the system clipboard.</p>
<dl> 
<dt>copyCursorLink</dt> 
<dd><b>y u</b></dd>
</dl>
<p>Copy the link under the cursor to the system clipboard.</p>
<dl> 
<dt>copyCursorImage</dt> 
<dd><b>y I</b></dd>
</dl>
<p>Copy the URL of the image under the cursor to the system clipboard.</p>
<dl> 
<dt>gotoClipboardURL</dt> 
<dd><b>M-p</b></dd>
</dl>
<p>Go to the URL currently on the clipboard.</p>
<dl> 
<dt>openBookmarks</dt> 
<dd><b>M-b</b></dd>
</dl>
<p>Open the bookmark file.</p>
<dl> 
<dt>addBookmark</dt> 
<dd><b>M-a</b></dd>
</dl>
<p>Add the current page to your bookmarks.</p>
<dl> 
<dt>toggleLinkHints</dt> 
<dd><b>f</b></dd>
</dl>
<p>Show hints before each link (or button). After typing a hint, the cursor is placed on the respective link. The hint character set may be customized with input.link-hint-chars.</p>
<dl> 
<dt>toggleLinkHintsAutoClick</dt> 
<dd>Same as toggleLinkHints, but also click the selected link.</dd>
</dl> <h3>Buffer actions</h3>
<p>n refers to a number preceding the action. e.g. in 10gg, n is 10. If no preceding number is input, then it is left unspecified.</p>
<p>Default keybindings are highlighted in <b>bold</b>.</p>
<dl> 
<dt>cursorUp, cursorDown</dt> 
<dd><b>j</b>/<b>C-p</b>/<b>Up</b>, <b>k</b>/<b>C-n</b>/<b>Down</b></dd>
</dl>
<p>Move the cursor upwards/downwards by n lines, or if n is unspecified, by 1.</p>
<dl> 
<dt>cursorLeft, cursorRight</dt> 
<dd><b>h</b>/<b>Left</b>, <b>l</b>/<b>Right</b></dd>
</dl>
<p>Move the cursor to the left/right by n cells, or if n is unspecified, by 1.</p>
<dl> 
<dt>cursorLineBegin</dt> 
<dd><b>0</b>/<b>Home</b></dd>
</dl>
<p>Move the cursor to the first cell of the line.</p>
<dl> 
<dt>cursorLineTextStart</dt> 
<dd><b>^</b></dd>
</dl>
<p>Move the cursor to the first non-blank character of the line.</p>
<dl> 
<dt>cursorLineEnd</dt> 
<dd><b>$</b>/<b>End</b></dd>
</dl>
<p>Move the cursor to the last cell of the line.</p>
<dl> 
<dt>cursorNextWord, cursorNextViWord, cursorNextBigWord</dt> 
<dd><b>w</b>, <b>W</b></dd>
</dl>
<p>Move the cursor to the beginning of the nth next word.</p>
<dl> 
<dt>cursorPrevWord, cursorPrevViWord, cursorPrevBigWord</dt> 
<dd>Move the cursor to the end of the nth previous word.</dd> 
<dt>cursorWordEnd, cursorViWordEnd, cursorBigWordEnd</dt> 
<dd><b>e</b>, <b>E</b></dd>
</dl>
<p>Move the cursor to the end of the current word, or if already there, to the end of the nth next word.</p>
<dl> 
<dt>cursorWordBegin, cursorViWordBegin, cursorBigWordBegin</dt> 
<dd><b>b</b>, <b>B</b></dd>
</dl>
<p>Move the cursor to the beginning of the current word, or if already there, to the end of the nth previous word.</p>
<dl> 
<dt>cursorPrevLink, cursorNextLink</dt> 
<dd><b>[</b>, <b>]</b></dd>
</dl>
<p>Move the cursor to the end/beginning of the previous/next clickable element (e.g. link, input field, etc).</p>
<dl> 
<dt>cursorPrevParagraph, cursorNextParagraph</dt> 
<dd><b>{</b>, <b>}</b></dd>
</dl>
<p>Move the cursor to the end/beginning of the nth previous/next paragraph.</p>
<dl> 
<dt>cursorRevNthLink</dt> 
<dd>Move the cursor to the nth link of the document, counting backwards from the document’s last line.</dd> 
<dt>cursorNthLink</dt> 
<dd>Move the cursor to the nth link of the document.</dd> 
<dt>pageUp, pageDown, pageLeft, pageRight</dt> 
<dd><b>C-b</b>/<b>PageUp</b>, <b>C-f</b>/<b>PageDown</b>, <b>z H</b>, <b>z L</b></dd>
</dl>
<p>Scroll up/down/left/right by n pages, or if n is unspecified, by one page.</p>
<dl> 
<dt>halfPageUp, halfPageDown, halfPageLeft, halfPageUp</dt> 
<dd><b>C-u</b>, <b>C-d</b></dd>
</dl>
<p>Scroll up/down/left/right by n half pages, or if n is unspecified, by one page.</p>
<dl> 
<dt>scrollUp, scrollDown, scrollLeft, scrollRight</dt> 
<dd><b>K</b>/<b>C-y</b>, <b>J</b>/<b>C-e</b>, <b>z h</b>, <b>z l</b></dd>
</dl>
<p>Scroll up/down/left/right by n lines, or if n is unspecified, by one line.</p>
<dl> 
<dt>click</dt> 
<dd><b>RET</b>/<b>LF</b></dd>
</dl>
<p>Click the HTML element currently under the cursor. n specifies the number of clicks in JS events.</p>
<dl> 
<dt>rightClick</dt> 
<dd><b>c</b></dd>
</dl>
<p>Send a right click to the buffer. If it doesn’t catch the event (i.e. no JS context menu is shown), toggle the menu instead.</p>
<dl> 
<dt>toggleMenu</dt> 
<dd><b>C</b></dd>
</dl>
<p>Toggle the menu.</p>
<dl> 
<dt>viewImage</dt> 
<dd><b>I</b></dd>
</dl>
<p>View the image currently under the cursor in an external viewer.</p>
<dl> 
<dt>reshape</dt> 
<dd><b>R</b></dd>
</dl>
<p>Reshape the current buffer (=render the current page anew). Useful if the layout is not updating even though it should have.</p>
<dl> 
<dt>redraw</dt> 
<dd><b>r</b></dd>
</dl>
<p>Redraw screen contents. Useful if something messed up the display.</p>
<dl> 
<dt>cursorFirstLine, cursorLastLine</dt> 
<dd>Move to the beginning/end in the buffer.</dd> 
<dt>cursorTop, cursorMiddle, cursorBottom</dt> 
<dd><b>H</b>, <b>M</b>, <b>L</b></dd>
</dl>
<p>Move to the first line/line in the middle of/last line on the screen. (Equivalent to H, M, L in vi.)</p>
<dl> 
<dt>raisePage, raisePageBegin, centerLine, centerLineBegin, lowerPage, lowerPageBegin</dt> 
<dd><b>z t</b>, <b>z RET</b>, <b>z z</b>, <b>z .</b>, <b>z</b> <b>b</b>, <b>z -</b></dd>
</dl>
<p>If n is specified, move cursor to line n. Then,</p><ul> <li>raisePage scrolls down so that the cursor is on the top line of the screen. (vi z RET, vim z t.)</li> <li>centerLine shifts the screen so that the cursor is in the middle of the screen. (vi z ., vim z z.)</li> <li>lowerPage scrolls up so that the cursor is on the bottom line of the screen. (vi z -, vim z b.) The -Begin variants also move the cursor to the line’s first non-blank character, as the original keybindings in vi do.</li>
</ul> <dl> 
<dt>nextPageBegin</dt> 
<dd><b>z +</b></dd>
</dl>
<p>If n is specified, move to the screen before the nth line and raise the page. Otherwise, go to the next screen’s first line and raise the page.</p>
<dl> 
<dt>previousPageBegin</dt> 
<dd><b>z ^</b></dd>
</dl>
<p>If n is specified, move to the screen before the nth line and lower the page. Otherwise, go to the previous screen’s last line and lower the page.</p>
<dl> 
<dt>cursorLeftEdge, cursorMiddleColumn, cursorRightEdge</dt> 
<dd><b>g 0</b>, <b>g c</b>, <b>g $</b></dd>
</dl>
<p>Move to the first/middle/last column on the screen.</p>
<dl> 
<dt>centerColumn</dt> 
<dd>Center screen around the current column. (w3m Z.)</dd> 
<dt>gotoLineOrStart, gotoLineOrEnd</dt> 
<dd><b>g g</b>, <b>G</b></dd>
</dl>
<p>If n is specified, jump to line n. Otherwise, jump to the first/last line of the buffer.</p>
<dl> 
<dt>gotoColumnOrBegin, gotoColumnOrEnd</dt> 
<dd><b>|</b></dd>
</dl>
<p>If n is specified, jump to column n of the current line. Otherwise, jump to the first/last column.</p>
<dl> 
<dt>mark</dt> 
<dd><b>m</b></dd>
</dl>
<p>Wait for a character x and then set a mark with the ID x.</p>
<dl> 
<dt>gotoMark, gotoMarkY</dt> 
<dd><b>`</b>, <b>’</b></dd>
</dl>
<p>Wait for a character x and then jump to the mark with the ID x (if it exists on the page). gotoMark sets both the X and Y positions; gotoMarkY only sets the Y position.</p>
<dl> 
<dt>markURL</dt> 
<dd><b>:</b></dd>
</dl>
<p>Convert URL-like strings to anchors on the current page.</p>
<dl> 
<dt>saveLink</dt> 
<dd><b>s RET</b></dd>
</dl>
<p>Save resource from the URL pointed to by the cursor to the disk.</p>
<dl> 
<dt>saveSource</dt> 
<dd><b>s S</b></dd>
</dl>
<p>Save the source of the current buffer to the disk.</p>
<dl> 
<dt>saveImage</dt> 
<dd><b>s I</b></dd>
</dl>
<p>Save the image currently under the cursor.</p>
<dl> 
<dt>toggleImages</dt> 
<dd><b>M-i</b></dd>
</dl>
<p>Toggle display of images in the current buffer.</p>
<dl> 
<dt>toggleScripting</dt> 
<dd><b>M-j</b></dd>
</dl>
<p>Reload the current buffer with scripting enabled/disabled.</p>
<dl> 
<dt>toggleCookie</dt> 
<dd><b>M-k</b></dd>
</dl>
<p>Reload the current buffer with cookies enabled/disabled.</p>
<dl> 
<dt>cursorSearchWordForward</dt> 
<dd><b>C-a</b>, <b>*</b></dd>
</dl>
<p>Search for the word currently under the cursor.</p>
<dl> 
<dt>cursorSearchWordBackward</dt> 
<dd><b>#</b></dd>
</dl>
<p>Search for the word currently under the cursor, backwards.</p> <h3>Line-editing actions</h3>
<dl> 
<dt>line.submit</dt> 
<dd><b>RET</b>, <b>LF</b></dd>
</dl>
<p>Submit the currently entered text.</p>
<dl> 
<dt>line.cancel</dt> 
<dd><b>C-g</b></dd>
</dl>
<p>Close the editor and cancel the operation it was opened for.</p>
<dl> 
<dt>line.copyOrCancel</dt> 
<dd><b>C-c</b></dd>
</dl>
<p>If there is an active selection, copy it. Otherwise, it’s the same as line.cancel.</p>
<dl> 
<dt>line.backspace, line.delete</dt> 
<dd><b>C-h</b>, <b>C-d</b></dd>
</dl>
<p>Delete character before (backspace)/after (delete) the cursor.</p>
<dl> 
<dt>line.clear, line.kill</dt> 
<dd><b>C-u</b>/<b>C-x C-?</b>, <b>C-k</b></dd>
</dl>
<p>Delete text before (clear)/after (kill) the cursor.</p>
<dl> 
<dt>line.openEditor</dt> 
<dd><b>C-x C-e</b></dd>
</dl>
<p>Open the line editor’s contents in $EDITOR.</p>
<dl> 
<dt>line.clearWord, line.killWord</dt> 
<dd><b>C-w</b>, <b>M-d</b></dd>
</dl>
<p>Delete word before (clear)/after (kill) the cursor.</p>
<dl> 
<dt>line.backward, line.forward</dt> 
<dd><b>C-b</b>, <b>C-f</b></dd>
</dl>
<p>Move cursor backward/forward by one character.</p>
<dl> 
<dt>line.prevWord, line.nextWord</dt> 
<dd><b>M-b</b>, <b>M-f</b></dd>
</dl>
<p>Move cursor to the previous/next word by one character</p>
<dl> 
<dt>line.begin, line.end</dt> 
<dd><b>C-a</b>/<b>Home</b>, <b>C-e</b>/<b>End</b></dd>
</dl>
<p>Move cursor to the beginning/end of the line.</p>
<dl> 
<dt>line.escape</dt> 
<dd><b>C-v</b></dd>
</dl>
<p>Ignore keybindings for next character.</p>
<dl> 
<dt>line.prevHist, line.nextHist</dt> 
<dd><b>C-p</b>, <b>C-n</b></dd>
</dl>
<p>Jump to the previous/next history entry</p>
<p>Note: to facilitate URL editing, the line editor has a different definition of what a word is than the pager. For the line editor, a word is either a sequence of alphanumeric characters, or any single non-alphanumeric character. (This means that e.g. https:// consists of four words: https, :, / and /.)</p>
<dl> 
 
<dd> <pre># Control+A moves the cursor to the beginning of the line.
'C-a' = 'line.begin'
# Escape+D deletes everything after the cursor until it reaches a word-breaking
# character.
'M-d' = 'line.killWord'
    </pre> </dd>
</dl> <h3>Appendix</h3> <h3>Regex handling</h3>
<p>Regular expressions are currently handled using the libregexp library from QuickJS. This means that all regular expressions work as in JavaScript.</p>
<p>There are two different modes of regex preprocessing in Chawan: “search” mode and “match” mode. Match mode is used for configurations (meaning in all values in this document described as “regex”). Search mode is used for the on-page search function (using searchForward/isearchForward etc.)</p> <h3>Match mode</h3>
<p>Regular expressions are assumed to be exact matches, except when they start with a caret (^) sign or end with an unescaped dollar ($) sign.</p>
<p>In other words, the following transformations occur:</p>
<dl> 
 
<dd> <pre>^abcd -&gt; ^abcd (no change, only beginning is matched)
efgh$ -&gt; efgh$ (no change, only end is matched)
^ijkl$ -&gt; ^ijkl$ (no change, the entire line is matched)
mnop -&gt; ^mnop$ (changed to exact match, the entire line is matched)
    </pre> </dd>
</dl>
<p>Match mode has no way to toggle JavaScript regex flags like i.</p> <h3>Search mode</h3>
<p>For on-page search, the above transformations do not apply; the search /abcd searches for the string abcd inside all lines.</p>
<p>Search mode also has some other convenience transformations (these do not work in match mode):</p>
<ul> <li>The string \c (backslash + lower-case c) inside a search-mode regex enables case-insensitive matching.</li> <li>Conversely, \C (backslash + capital C) disables case-insensitive matching. (Useful if you have ignore-case set to true, which is the default.)</li> <li>\&lt; and \&gt; is converted to \b (as in vi, grep, etc.)</li>
</ul>
<p>Like match mode, search mode operates on individual lines. This means that search patterns do not match text wrapped over multiple lines.</p> <h3>Path handling</h3>
<p>Rules for path handling are similar to how the shell handles strings.</p>
<ul> <li>Tilde-expansion is used to determine the user’s home directory. So e.g. ~/whatever works.</li> <li>Environment variables can be used like $ENV_VAR.</li> <li>Relative paths are relative to the Chawan configuration directory (i.e. $CHA_DIR).</li>
</ul>
<p>Some environment variables are also exported by Chawan:</p>
<ul> <li>$CHA_BIN_DIR: the directory which the cha binary resides in. Symbolic links are automatically resolved to determine this path.</li> <li>$CHA_LIBEXEC_DIR: the directory for all executables Chawan uses for operation. By default, this is $CHA_BIN_DIR/../libexec/chawan.</li> <li>$CHA_DIR: the configuration directory. (This can also be set by the user; see the top section for details.)</li> <li>$CHA_DATA_DIR: if the configuration file uses XDG base directories, this is ${XDG_DATA_HOME:-$HOME/.local/share}/chawan. Otherwise, it is the same as $CHA_DIR.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Exception: if $CHA_DIR is set before cha is invoked, then $CHA_DATA_DIR is also read. This is to make nested invocations work in configurations with XDG basedirs.</dd>
</dl> <h3>Word types</h3>
<p>Word-based pager commands can operate with different definitions of words. Currently, these are:</p>
<ul> <li>w3m words</li> <li>vi words</li> <li>Big words</li>
</ul> <h3>w3m word</h3>
<p>A w3m word is a sequence of alphanumeric characters. Symbols are treated in the same way as whitespace.</p> <h3>vi word</h3>
<p>A vi word is a sequence of characters in the same character category. Currently, character categories are alphanumeric characters, symbols, han letters, hiragana, katakana, and hangul.</p>
<p>vi words may be separated by whitespace; however, vi words from separate categories do not have to be whitespace-separated. e.g. the following character sequence contains two words:</p>
<dl> 
 
<dd> <pre>hello[]+{}@`!
    </pre> </dd>
</dl> <h3>Big word</h3>
<p>A big word is a sequence of non-whitespace characters.</p>
<p>It is essentially the same as a w3m word, but with symbols being defined as non-whitespace.</p> <h3>See also</h3>
<p><b>cha</b>(1) <b>cha-api</b>(7)</p>
