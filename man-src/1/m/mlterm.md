---
title: "mlterm(1)"
name: "mlterm"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mlterm/"
description: "mlterm – Multi Lingual TERMinal emulator on X"
---

<p>mlterm – Multi Lingual TERMinal emulator on X</p> <h2>SYNOPSIS</h2>
<pre><code>mlterm [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mlterm</b> is a multi-lingual terminal emulator written from scratch, which supports various character sets and encodings in the world and complex characters such as double width for East Asian, combining for Thai, Vietnamese, and so on, and bi-direction for Arabic and Hebrew. Indic scripts are experimentally supported. It also supports various unique feature such as anti-alias using FreeType, multiple XIM, multiple windows, scrollbar API, scroll by mouse wheel, automatic selection of encoding, daemon mode, and so on.</p>
<p>Supported encodings are: ISO-8859-[1-11], ISO-8859-[13-16], TIS-620 (same as ISO-8859-11), KOI8-R, KOI8-U, KOI8-T, GEORGIAN-PS, TCVN5712, ISCII_(ASSAMESE|BENGALI|GUJARATI| HINDI|KANNADA|MALAYALAM|ORIYA|PUNJABI|TAMIL|TELUGU), VISCII, CP125[0-8], CP874, EUC-JP, EUC-JISX0213, Shift_JIS, Shift_JISX0213, ISO-2022-JP[1-3], EUC-KR, UHC, JOHAB, ISO-2022-KR, GB2312 (EUC-CN), GBK, GB18030, ISO-2022-CN, HZ, EUC-TW, BIG5, BIG5HKSCS, and UTF-8. If you have already set locale (for example LANG variable; see <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7) for detail) <b>mlterm</b> will automatically select proper encoding.</p> <h2>OPTIONS</h2>
<p>Note that <i>bool</i> is to be substituted by <b>true</b> or <b>false</b>.</p>
<dl> 
<dt><b>-A</b>, <b>--aa</b>(=<i>bool</i>)</dt> 
<dd>Use anti-aliased fonts. This option works only with Xft or cairo for now. The default is <b>true</b>.</dd> 
<dt><b>-B</b>, <b>--sbbg</b>=<i>color</i></dt> 
<dd>Specify a background color of a scrollbar. A valid value for <i>color</i> is a color name or a RGB value. The color name should be defined in rgb.txt or &quot;<b>color</b>&quot; configuration file. The RGB value's format should be &quot;#RRGGBB&quot;, &quot;#RRGGBBAA&quot;, &quot;rgb:RR/GG/BB&quot; or &quot;rgba:RR/GG/BB/AA&quot;.</dd> 
<dt><b>-C</b>, <b>--ctl</b>(=<i>bool</i>)</dt> 
<dd>Enable complex text layouting on UTF8 encoding to support indic scripts and RTL (right-to-left) languages such as Arabic and Hebrew. The default is <b>true</b>. (If mlterm -v outputs &quot;no-indic&quot; or &quot;no-bidi&quot;, indic scripts or RTL languages are not supported.)</dd> 
<dt><b>-E</b>, <b>--km</b>=<i>encoding</i></dt> 
<dd>Specify encoding. Valid encodings are listed in <b>DESCRIPTION</b> section above in this man page. <b>AUTO</b> makes mlterm determine the according according to the current locale (default <b>AUTO</b>).</dd> 
<dt><b>-F</b>, <b>--sbfg</b>=<i>color</i></dt> 
<dd>Specify a foreground color of a scrollbar. See <b>--sbbg</b> option for valid values.</dd> 
<dt><b>-G</b>, <b>--vertical=</b><i>mode</i></dt> 
<dd>Specify vertical writing mode. <b>cjk</b> for RTL vertical writing and <b>mongol</b> for LTR one. The default is <b>none</b> which means horizontal writing mode.</dd> 
<dt><b>-H</b>, <b>--bright=</b><i>value</i></dt> 
<dd>Brightness of background images in percent. See <b>-p</b> option for details of background images. The default is <b>100</b> (keep original).</dd> 
<dt><b>-I</b>, <b>--icon</b>=<i>name</i></dt> 
<dd>Specify a name to be used when a mlterm window is iconified. The default is &quot;<b>mlterm</b>&quot;.</dd> 
<dt><b>-J</b>, <b>--dyncomb</b>(=<i>bool</i>)</dt> 
<dd>Enable dynamic character combining. &quot;Dynamic&quot; means that combining characters are stored in without combining but they are displayed using combined form. This affects calculation of column position, i.e., a pair of base character and combining character is counted to be two columns in this mode, while it is counted to be one column in the normal mode. Under this option, a (logical) column number and a character one-to-one correspondence. even for combining characters (though not for fullwidth characters; see <b>-Z</b>/<b>--multicol</b> option for handling of fullwidth characters). Thus, this mode enables you to use combining characters with software which does not support combining characters. The default is <b>false</b>.</dd> 
<dt><b>-K</b>, <b>--metakey</b>=<i>value</i></dt> 
<dd>Specify a key to be interpreted as a META key. Valid <i>value</i>s are: <b>alt</b>, <b>meta</b>, <b>hyper</b>, <b>super</b>, <b>mod1</b>, <b>mod2</b>, <b>mod3</b>, <b>mod4</b>, and <b>none</b>. The default is <b>none</b>. <p>See <b>-k</b> option also.</p> </dd> 
<dt><b>-L</b>, <b>--ls</b>(=<i>bool</i>)</dt> 
<dd>Whether to use login shell or not. The default is <b>false</b>.</dd> 
<dt><b>-M</b>, <b>--im</b>= <i>input method</i> : <b>[</b><i> arguments</i> <b>... ]</b></dt> 
<dd>Specify an input method.  </dd>
</dl>

<p><b>Examples:</b></p><dl> 
<dt>--im=xim</dt> 
<dd>Use XIM with the default XIM server specified by standard way (i.e., <b>XMODIFIERS</b> environmental variable).</dd> 
<dt>--im=xim:Ami</dt> 
<dd>Use XIM with Ami on the system locale.</dd> 
<dt>--im=xim:kinput2:ja_JP.EUC-JP</dt> 
<dd>Use XIM with kinput2 on ja_JP.EUC-JP locale.</dd> 
<dt>--im=kbd:arabic</dt> 
<dd>Use keyboard mapping input method in Arabic.</dd> 
<dt>--im=kbd:hide:arabic</dt> 
<dd>Use keyboard mapping input method without showing the status screen. <p>&quot;kbd&quot; input method converts US keyboard characters to other keyboard layouts. It is assumed to be used in environments with limited functionality, such as older OSs that support few keyboard layouts. Available values for &quot;kbd&quot; input method argument are &quot;arabic&quot;, &quot;hebrew&quot;, &quot;de&quot;, &quot;fr&quot;, &quot;es&quot;, &quot;pt&quot;, &quot;jp106&quot;, &quot;isciiassamese&quot;, &quot;isciibengali&quot;, &quot;isciigujarati&quot;, &quot;isciihindi&quot;, &quot;isciikannada&quot;, &quot;isciimalayalam&quot;, &quot;isciioriya&quot;, &quot;isciipunjabi&quot;, &quot;isciitamil&quot; and &quot;isciitelugu&quot;.</p> </dd> 
<dt>--im=uim</dt> 
<dd>Use uim with the default conversion engine.</dd> 
<dt>--im=uim:prime</dt> 
<dd>Use uim with prime conversion engine.</dd> 
<dt>--im=m17nlib:ru</dt> 
<dd>Use m17n library in Russian.</dd> 
<dt>--im=m17nlib:or:itrans</dt> 
<dd>Use m17n library in Oriya using ITRANS method.</dd> 
<dt>--im=scim</dt> 
<dd>Use SCIM.</dd> 
<dt>--im=ibus</dt> 
<dd>Use IBus with the default conversion engine.</dd> 
<dt>--im=ibus:anthy</dt> 
<dd>Use IBus with anthy conversion engine.</dd> 
<dt>--im=fcitx</dt> 
<dd>Use Fcitx.</dd> 
<dt>--im=canna</dt> 
<dd>Use Canna.</dd> 
<dt>--im=wnn</dt> 
<dd>Use Freewnn.</dd> 
<dt>--im=wnn:foo.bar</dt> 
<dd>Use Freewnn with jserver at foo.bar host. (JSERVER environmental variable is also available.)</dd> 
<dt>--im=skk</dt> 
<dd>Use SKK.</dd> 
<dt>--im=skk:dict=foo.bar:utf8,sskey=\x3b</dt> 
<dd>Use SKK with the use of utf8 skk server at foo.bar host and semicolon key as sticky shift key. (SKK_DICTIONARY and SKK_STICKY_SHIFT_KEY environmental variable are also available.)</dd> 
<dt>--im=iiimf</dt> 
<dd>Use IIIMF in the system language.</dd> 
<dt>--im=iiimf:ar</dt> 
<dd>Use IIIMF in Arabic.</dd> 
<dt>--im=iiimf:ja:CannaLE</dt> 
<dd>Use IIIMF in Japanese using CannaLE language engine.</dd> 
<dt>--im=none</dt> 
<dd>Don't use input method.</dd>
</dl> <dl> 
<dt><b>-N</b>, <b>--name</b>=<i>name</i></dt> 
<dd>Specify application name. (WM_CLASS property) The default is &quot;<b>mlterm</b>&quot;.</dd> 
<dt><b>--role</b>=<i>role</i></dt> 
<dd>Specify application role. (WM_WINDOW_ROLE property) The default is undefined.</dd> 
<dt><b>-O</b>, <b>--sbmod</b>=<i>value</i></dt> 
<dd>Specify the side to show a scrollbar. <b>left</b> for left side and <b>right</b> for right side. <b>none</b> turns off a scrollbar. <b>autohide</b> shows a scrollbar only if mouse pointer is at the right edge of the screen. The default is <b>left</b>.</dd> 
<dt><b>-Q</b>, <b>--vcur</b>(=<i>bool</i>)</dt> 
<dd>Change interpretation of cursor keys to be natural in vertical writing mode. This means that up and down arrow keys are treated as backward (left arrow in horizontal LTR) and forward (right arrow in horizontal LTR), respectively. In <b>cjk</b> <b>-G</b>/<b>--vertical</b> mode, left and right arrow keys are also treated as next line (down arrow in horizontal LTR) and previous line (up arrow in horizontal LTR), respectively, while vice versa in <b>mongol</b> mode. The default is <b>true</b>.</dd> 
<dt><b>-R</b>, <b>--fsrange</b>=<i>range</i></dt> 
<dd>Set acceptable range of font size. The format is &quot;<i>minsize</i>-<i>maxsize</i>&quot;, where <i>minsize</i> and <i>maxsize</i> are font sizes in pixel (default <b>1-10000</b>). The GUI configurator and other means for setting fontsize should honor the range.</dd> 
<dt><b>-S</b>, <b>--sbview</b>=<i>name</i></dt> 
<dd>Select a type of scrollbar. See <b>SCROLLBAR</b> section below for details. The default is &quot;<b>simple</b>&quot; which means the built-in simple scrollbar.</dd> 
<dt><b>-T</b>, <b>--title</b>=<i>name</i></dt> 
<dd>Specify a title for a mlterm window. The default is &quot;<b>mlterm</b>&quot;.</dd> 
<dt><b>--locktitle</b>(=<i>bool</i>)</dt> 
<dd>Lock the title for a mlterm window. If a title is locked then OSC 0, 1 and 2 esc sequences to change it are ignored. The default is <b>false</b>.</dd> 
<dt><b>-U</b>, <b>--viaucs</b>(=<i>bool</i>)</dt> 
<dd>Force to convert a selection (i.e., copy-and-paste strings) whose type is not UTF8_STRING to the current mlterm encoding via Unicode. See <b>SELECTION</b> section below for detail. The default is <b>false</b>.</dd> 
<dt><b>-V</b>, <b>--varwidth</b>(=<i>bool</i>)</dt> 
<dd>Use variable column width. You may want to use this option when you use proportional fonts. The default is <b>false</b>.</dd> 
<dt><b>-W</b>, <b>--sep</b>=<i>characterlist</i></dt> 
<dd>Delimiter characters used for word selection, which are consulted when you double-clicked mlterm, to define what is a word. The default is &quot;<b> ,.:;/|@()[]{}</b>&quot;)</dd> 
<dt><b>-X</b>, <b>--alpha</b>=<i>value</i></dt> 
<dd>Alpha in pseudo or true transparent. The default is <b>255</b>.</dd> 
<dt><b>-Y</b>, <b>--decsp</b>(=<i>bool</i>)</dt> 
<dd>Use dynamically composed line drawing character set of DEC special. The default is <b>false</b>. This overrides DEC_SPECIAL in &quot;font&quot; configuration file, while DEC_SPECIAL in &quot;aafont&quot; (for Xft or cairo) is always overridden.</dd> 
<dt><b>-Z</b>, <b>--multicol</b>(=<i>bool</i>)</dt> 
<dd>Treat fullwidth characters (east Asian characters in most cases; which occupies two columns on the screen) as they occupy two logical columns. It is the de-facto standard way to handle fullwidth characters in east Asian terminal emulators (XFree86 xterm and kterm, cxterm, hanterm, rxvt, eterm) and other systems such as MS-DOS, PC-9801, and so on. In most fonts, the glyphs of fullwidth characters are designed assuming that their width are twice of normal characters and won't display correctly without this option. The default is <b>true</b>.</dd> 
<dt><b>-0</b>, <b>--crbg</b>=<i>color</i></dt> 
<dd>Specify background color for cursor (default is same to foreground color). Valid values for <i>color</i> are color names defined in rgb.txt and color rgb string whose format is &quot;#RRGGBB&quot;, &quot;#RRGGBBAA&quot;, &quot;rgb:RR/GG/BB&quot; or &quot;rgba:RR/GG/BB/AA&quot;.</dd> 
<dt><b>-1</b>, <b>--wscr</b>=<i>value</i></dt> 
<dd>Specify actual window width, by percentage against calculated value by multiplying font width by column number. This is useful when you use a proportional font which includes some glyphs with exceptionally large width, i.e., much larger &quot;maximum width&quot; than your expectation. In vertical mode this option changes actual window height. The default is <b>100</b>.</dd> 
<dt><b>-3</b>, <b>--contrast</b>=<i>value</i>)</dt> 
<dd>Contrast of background image in percent. See <b>-p</b> option for details of background image. The default is <b>100</b>.</dd> 
<dt><b>-4</b>, <b>--gamma</b>=<i>value</i>)</dt> 
<dd>Gamma of background image in percent. See <b>-p</b> option for details of background image. The default is <b>100</b>.</dd> 
<dt><b>-5</b>, <b>--big5bug</b>(=<i>bool</i>)</dt> 
<dd>Enable a workaround for Big5 CTEXT bugs (which had been existed until XFree86 4.1.0). This affects Big5 selections (i.e., copy-and-paste strings) in COMPOUND_TEXT format which <b>mlterm</b> sends. The default is <b>false</b>.</dd> 
<dt><b>-6</b>, <b>--stbs</b>(=<i>bool</i>)</dt> 
<dd>Don't exit backscroll mode when console applications output something. The default is <b>false</b>.</dd> 
<dt><b>-7</b>, <b>--bel</b>=<i>mode</i></dt> 
<dd>Behavior when BEL (0x07) is received. <b>sound</b> for beep , <b>visual</b> for blanking screen and <b>sound|visual</b> for the both. The default is <b>none</b> which ignores BEL.</dd> 
<dt><b>-8</b>, <b>--88591</b>(=<i>bool</i>)</dt> 
<dd>Use ISO8859-1 fonts for US-ASCII part of various encodings.</dd> 
<dt><b>-9</b>, <b>--crfg</b>=<i>color</i></dt> 
<dd>Specify foreground color for cursor (default is same to background color). Valid values for <i>color</i> are color names defined in rgb.txt and color rgb string whose format is &quot;#RRGGBB&quot;, &quot;#RRGGBBAA&quot;, &quot;rgb:RR/GG/BB&quot; or &quot;rgba:RR/GG/BB/AA&quot;.</dd> 
<dt><b>-$</b>, <b>--mc</b>=<i>value</i></dt> 
<dd>Doubleclick/tripleclick interval in millisecond. The default is <b>250</b>.</dd> 
<dt><b>-%</b>, <b>--logseq</b>(=<i>bool</i>)</dt> 
<dd>Enable logging. Contents of stream received by mlterm will be logged under ~/.mlterm/. This option is mainly intended to be used for debugging purposes. The default is <b>false</b>. Note that <b>%</b> should be escaped to be supplied as a command line option on most shells.</dd> 
<dt><b>-&amp;</b>, <b>--borderless</b>(=<i>bool</i>)</dt> 
<dd>Asks the window manager to use no decorations at all. Warning: You will not be able to resize the window. You probably want to use <b>--geometry</b> as well. The default is <b>false</b>.</dd> 
<dt><b>-@</b>, <b>--screens</b>=<i>value</i></dt> 
<dd>Specify number of screens (sessions) to be used in start up. The default is <b>1</b>. Note that when one of these screens are closed, sessions which were connected to the screens do not immediately killed. <p>See <b>MULTIPLE PTY</b> section for details.</p> </dd> 
<dt><b>-*</b>, <b>--type</b>=<i>value</i></dt> 
<dd>Specify the rendering engine to be used to draw fonts. <b>xcore</b> is conventional X11 core font mechanism. <b>xft</b> means Xft mechanism and <b>cairo</b> means cairo mechanism. The default is <b>cairo</b>. On platforms except X11, it is always <b>xcore</b>. (If mlterm -v outputs &quot;no-xft&quot; or &quot;no-cairo&quot;, <b>xft</b> or <b>cairo</b> is unavailable.)</dd> 
<dt><b>-#</b>, <b>--initstr</b>=<i>value</i></dt> 
<dd>Specify a string to be automatically sent after initialization of session. The <b>value</b> normally will be parsed by a shell. See <b>-e</b> option to execute other application at start-up time.</dd> 
<dt><b>-a</b>, <b>--ac</b>=<i>value</i></dt> 
<dd>Specify number of columns to be occupied by a Unicode's &quot;EastAsianAmbiguous&quot; character. The default is <b>1</b> except &quot;ja&quot; locale where the default is <b>2</b>. Some of asian people may want to specify <b>2</b>. See Unicode Standard Annex (UAX) #11 East Asian Width found at Unicode web site for details.</dd> 
<dt><b>-b</b>, <b>--bg</b>=<i>color</i></dt> 
<dd>Specify background color (default <b>white</b>). Valid values for <i>color</i> are color names defined in rgb.txt and color rgb string whose format is &quot;#RRGGBB&quot;, &quot;#RRGGBBAA&quot;, &quot;rgb:RR/GG/BB&quot; or &quot;rgba:RR/GG/BB/AA&quot;.</dd> 
<dt><b>-c</b>, <b>--cp932</b>(=<i>bool</i>)</dt> 
<dd>Use CP932 mapping table to convert from JIS X 0208 to Unicode when displaying JIS X 0208 characters using Unicode font in Xft or cairo mode. This is useful when you use proprietary Japanese true type fonts which are intended to be used with Microsoft Windows, with <b>mlterm</b> with encodings (such as EUC-JP, Shift_JIS, ISO-2022-JP, and so on) which contain JIS X 0208 as a coded character set. <p>The reason is, such proprietary fonts may have glyphs only for Unicode code points into which JIS X 0208 code points are converted using CP932 mapping table. (CP932 is a name of mapping table which is used by Microsoft to convert from Shift_JIS [plus Microsoft private extended characters] into Unicode. In Unicode's point of view, CP932 is a name of encoding which is similar to Shift_JIS and is used by Japanese version of Microsoft Windows.) If you use such fonts for encodings such as EUC-JP and Shift_JIS with JIS0208.TXT mapping table which <b>mlterm</b> adopts as the standard, a few characters are mapped into Unicode code points where the fonts don't have glyphs.</p> <p>Both of CP932.TXT and JIS0208.TXT mapping tables are supplied by Unicode Consortium, though they are regarded to be obsolete.</p> <p>The default is <b>true</b>.</p> </dd> 
<dt><b>-d</b>, <b>--display</b>=<i>string</i></dt> 
<dd>Specify X display to connect with.</dd> 
<dt><b>-e</b> <i>program</i> <b>[</b> <i>arguments</i> <b>... ]</b></dt> 
<dd>Invoke the command in the <b>mlterm</b> window. This option must be the last option on the command line.</dd> 
<dt><b>-f</b>, <b>--fg</b>=<i>color</i></dt> 
<dd>Foreground color (default <b>black</b>). Valid values for <i>color</i> are color names defined in rgb.txt and color rgb string whose format is &quot;#RRGGBB&quot;, &quot;#RRGGBBAA&quot;, &quot;rgb:RR/GG/BB&quot; or &quot;rgba:RR/GG/BB/AA&quot;.</dd> 
<dt><b>-g</b>, <b>--geometry</b>=<i>geometry</i></dt> 
<dd>Specify size and position of the window; see <b><a href="/docs/linux/man/7-x/">X</a></b>(7).</dd> 
<dt><b>-h</b>, <b>--help</b>(=<i>bool</i>)</dt> 
<dd>Show help messages.</dd> 
<dt><b>-i</b>, <b>--xim</b>(=<i>bool</i>)</dt> 
<dd>Whether to use XIM (X Input Method). Most east Asian people will want to enable this option. Other people can also safely enable this. The default is <b>true</b>. The name of the XIM server to be connected is specified by standard way (i.e., <b>XMODIFIERS</b> environmental variable).</dd> 
<dt><b>-j</b>, <b>--daemon</b>=<i>value</i></dt> 
<dd>Start as a daemon process. Note that mlclient is executed if a daemon process has already started. Possible =<i>value</i>s are &quot;blend&quot; and &quot;genuine&quot;. See the chapter of <b>DAEMON MODE</b> for details. (If mlterm -v outputs &quot;no-daemon&quot;, this option is unavailable.)</dd> 
<dt><b>-k</b>, <b>--meta</b>=<i>mode</i></dt> 
<dd>Behavior of META key. <b>esc</b> for sending ESC and <b>none</b> for ignoring META key. The default is <b>8bit</b> which sets the most significant bit. <p>See <b>-K</b> option also.</p> </dd> 
<dt><b>-l</b>, <b>--sl</b>=<i>value</i></dt> 
<dd>Specify number of lines of backlog or &quot;unlimited&quot;. Over 65535(0xffff) is regarded as &quot;unlimited&quot;. The default is <b>128</b>.</dd> 
<dt><b>-m</b>, <b>--comb</b>(=<i>bool</i>)</dt> 
<dd>Enable combining characters by overstriking glyphs (recommended for TIS-620, TCVN5712, and UTF-8). Note that fonts which contain combining characters which extend backward cannot be used, since <b>mlterm</b> does combine characters by controlling the writing positions. This option is automatically turned on when using <b>--dyncomb</b> option. The default is <b>true</b>.</dd> 
<dt><b>-n</b>, <b>--noucsfont</b>(=<i>bool</i>)</dt> 
<dd>Use non-Unicode fonts even when <b>mlterm</b> encoding is UTF-8. Useful when you don't have ISO10646-1 fonts and you want to use UTF-8 encoding. The default is <b>false</b>.</dd> 
<dt><b>-o</b>, <b>--lsp</b>(=<i>value</i>)</dt> 
<dd>Specify number of extra pixels between lines. The default is <b>0</b>.</dd> 
<dt><b>-p</b>, <b>--pic</b>=<i>path</i></dt> 
<dd>Path for a wallpaper (background) image. Note that the wallpaper cannot be used with pseudo transparent background. (If mlterm -v outputs &quot;no-image&quot;, this option is unavailable.)</dd> 
<dt><b>-r</b>, <b>--fade</b>=<i>ratio</i></dt> 
<dd>Specify fading ratio for unfocused windows. <b>100</b> means no fading and <b>0</b> means darkest. The default is <b>100</b></dd> 
<dt><b>-s</b>, <b>--mdi</b>(=<i>bool</i>)</dt> 
<dd>Whether to use multiple document interface. The default is <b>true</b>. If you disable this option, scrollbar and screen separation are unavailable.</dd> 
<dt><b>-t</b>, <b>--transbg</b>(=<i>bool</i>)</dt> 
<dd>Whether to enable pseudo transparent background. Note that pseudo transparent background cannot be used with wallpaper. The default is <b>false</b>.</dd> 
<dt><b>-u</b>, <b>--onlyucsfont</b>(=<i>bool</i>)</dt> 
<dd>Use Unicode fonts even when <b>mlterm</b> encoding is not UTF-8. Useful when you have ISO10646 fonts but you don't have other fonts and want to use non-UTF-8 encodings. Note that conversion to Unicode is lossy. i.e. if <b>mlterm</b> encoding is not a subset of Unicode like ISO-2022-JP-2 or EUC-TW, characters which are regarded as a same character in Unicode will be displayed with the same glyph and cannot be distinguished. <p>The default is <b>false</b>.</p> </dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show version information.</dd> 
<dt><b>-w</b>, <b>--fontsize</b>=<i>value</i></dt> 
<dd>Specify font size in pixel. The default is <b>16</b>.</dd> 
<dt><b>-x</b>, <b>--tw</b>=<i>value</i></dt> 
<dd>Specify tab width. The default is <b>8</b>.</dd> 
<dt><b>-y</b>, <b>--term</b>=<i>string</i></dt> 
<dd>Specify terminal type, i.e., the value of <b>TERM</b> variable. The default is <b>xterm</b>. Note that <b>mlterm</b> is deprecated.</dd> 
<dt><b>-z</b>, <b>--largesmall</b>=<i>size</i></dt> 
<dd>Specify the step of changing font size in pixel when you pushed &quot;Font size larger&quot; or &quot;Font size smaller&quot; button on GUI configurator. The default is <b>1</b>.</dd> 
<dt><b>--aafont</b>=(<i>bool</i>) (Available for mlterm-fb, mlterm-wl or mlterm-sdl2)</dt> 
<dd>Whether to use ~/.mlterm/*aafont configurations with the use of fontconfig. The default is <b>false</b> for mlterm-fb and <b>true</b> for mlterm-wl and mlterm-sdl2. (If mlterm -v doesn't output &quot;fontconfig&quot;, this option is unavailable.)</dd> 
<dt><b>--ade</b>=<i>value</i></dt> 
<dd>Specify character encodings detected automatically.</dd> 
<dt><b>--auto</b>(=<i>bool</i>)</dt> 
<dd>Automatically detect appropriate character encoding from the encodings specified by --ade option. The default is <b>false</b>.</dd> 
<dt><b>--altbuf</b>(=<i>bool</i>)</dt> 
<dd>Whether to enable alternate screen buffer. This option is similar to &quot;titeInhibit&quot; of xterm.</dd> 
<dt><b>--bc</b>(=<i>bool</i>)</dt> 
<dd>Whether to broadcast input or pasted characters to all ptys whose value of &quot;ignore_broadcasted_chars&quot; option is false. The default is <b>false</b>.</dd> 
<dt><b>--bd</b>=<i>value</i></dt> 
<dd>Specify the color to use to display bold characters.</dd> 
<dt><b>--bdfont</b>(=<i>bool</i>)</dt> 
<dd>Use bold font for characters with the bold attribute. The default is <b>true</b>.</dd> 
<dt><b>--bimode</b>=<i>value</i></dt> 
<dd>Specify bidi mode. Valid values are: <b>normal</b>, <b>left</b> and <b>right</b>. The default is <b>normal</b>. (If mlterm -v outputs &quot;no-bidi&quot;, this option is unavailable.)</dd> 
<dt><b>--bisep</b>=<i>characterlist</i></dt> 
<dd>Specify separator characters to render bidi text. (If mlterm -v outputs &quot;no-bidi&quot;, this option is unavailable.)</dd> 
<dt><b>--bl</b>=<i>value</i></dt> 
<dd>Specify the color to use to display blinking characters.</dd> 
<dt><b>--blink</b>(=<i>bool</i>)</dt> 
<dd>Blink cursor. The default is <b>false</b>.</dd> 
<dt><b>--blpos</b>=<i>value</i></dt> 
<dd>Specify the position (offset from the default baseline) of baseline. The default is <b>0</b>.</dd> 
<dt><b>--border</b>=<i>value</i><b>[</b><i>,value2</i><b>]</b></dt> 
<dd>Specify inner border width. The default is <b>2</b>. If only <b>value</b> is specified, it sets both the horizontal and vertical border width. If <b>value2</b> is specified, <b>value</b> sets the horizontal border width and <b>value2</b> sets the vertical border width. The maximum value is <b>224</b>.</dd> 
<dt><b>--boxdraw</b>=<i>value</i></dt> 
<dd>Use either unicode font or DEC Special font forcibly to draw box-drawing characters. <b>unicode</b> for unicode font and <b>decsp</b> for DEC special font. The default is <b>noconv</b> which draw them as they are.</dd> 
<dt><b>--chsel</b>(=<i>bool</i>) (Available for platforms except x11 and wayland)</dt> 
<dd>Whether to enable to change selection just after selecting text by mouse. The default is <b>true</b>.</dd> 
<dt><b>--ciphlist</b>=<i>value</i></dt> 
<dd>Specify ciphers (comma separated list) for encrypting the ssh session. (If mlterm -v doesn't output &quot;ssh&quot;, this option is unavailable.)</dd> 
<dt><b>--clp</b>(=<i>bool</i>)</dt> 
<dd>Whether to use clipping to keep from producing dots outside the text drawing area. The default is <b>false</b>.</dd> 
<dt><b>--ckm</b>=<i>encoding</i> (Available for mlterm-con)</dt> 
<dd>Specify encoding of the console where mlterm-con works. Valid encodings are listed in <b>DESCRIPTION</b> section above in this man page. <b>AUTO</b> makes mlterm determine the according according to the current locale (default <b>AUTO</b>).</dd> 
<dt><b>--co</b>=<i>value</i></dt> 
<dd>Specify the color to use to display crossed-out characters.</dd> 
<dt><b>--colors</b>(=<i>bool</i>)</dt> 
<dd>Whether to recognize ANSI color change escape sequences. The default is <b>true</b>.</dd> 
<dt><b>--conpty</b>(=<i>bool</i>) (Available for win32)</dt> 
<dd>Whether to use ConPTY. The default is <b>true</b>.</dd> 
<dt><b>--csc</b>=<i>value</i> (Available for mlterm-con)</dt> 
<dd>Specify the number of sixel graphics colors of the console where mlterm-con works. A valid value is 16, 256 or full. The default is <b>16</b>.</dd> 
<dt><b>--csp</b>=<i>value</i></dt> 
<dd>Specify number of extra pixels between lines. (Negative value is available.) If you specify <b>--V</b> option, this option is ignored. The default is <b>0</b>.</dd> 
<dt><b>--csz</b>=<i>value</i> (Available for mlterm-con)</dt> 
<dd>Specify cell width and height in pixel which mlterm-con uses if it doesn't get them. The default is <b>8,16</b>.</dd> 
<dt><b>--da1</b>=<i>value</i></dt> 
<dd>Specify primary device attributes string. The default is <b>63;1;2;3;4;7;29</b>.</dd> 
<dt><b>--da2</b>=<i>value</i></dt> 
<dd>Specify secondary device attributes string. The default is <b>24;279;0</b>.</dd> 
<dt><b>--depth</b>=<i>value</i></dt> 
<dd>Specify visual depth. (8,16,24,32) If depth is 32, you can enable semi-transparency by specifying opacity as the value of --alpha option or &quot;rgba:RR/GG/BB/AA&quot; as the value of --bg option.</dd> 
<dt><b>--deffont</b>=<i>value</i></dt> 
<dd>DEFAULT in ~/.mlterm/*font.</dd> 
<dt><b>--emoji</b>=<i>value</i></dt> 
<dd>Specify path of a directory where emoji image files exist or a open type emoji font to show unicode emoji characters. The default is <b>~/.mlterm/emoji</b>.</dd> 
<dt><b>--emojifmt</b>=<i>value</i></dt> 
<dd>Specify filename format of emoji image files in the directory specified by --emoji option. The value is &quot;[Format1](,[Format2])&quot;. [Format1] is for singleton emoji consisting of 1 code point, and [Format2] is for emoji sequence consisting of 2 code points. If you omit [Format2], [Format1 except file suffix]-[Format1] is automatically used for emoji sequence. Emoji sequence consisting of 3 or more code points is not supported for now. The default is <b>%.4x.png,%.4x-%.4x.png</b>.</dd> 
<dt><b>--exitbs</b>(=<i>bool</i>)</dt> 
<dd>Whether to exit backscroll mode on receiving data from pty. The default is <b>false</b>.</dd> 
<dt><b>--fk</b>(=<i>bool</i>)</dt> 
<dd>Whether to send modified keys as parameter for CSI u. (Equivalent to &quot;formatOtherKeys&quot; of xterm) The default is <b>false</b>.</dd> 
<dt><b>--fullwidth</b>=<i>value</i></dt> 
<dd>Force full width regardless of EastAsianWidth.txt. <p>e.g.) --fullwidth=U+1234-5678,U+0123-4567</p> </dd> 
<dt><b>--halfwidth</b>=<i>value</i></dt> 
<dd>Force half width regardless of EastAsianWidth.txt. <p>e.g.) --halfwidth=U+1234-5678,U+0123-4567</p> </dd> 
<dt><b>--ibc</b>(=<i>bool</i>)</dt> 
<dd>Whether to ignore broadcasted characters. The default is <b>false</b>.</dd> 
<dt><b>--iconpath</b>=<i>path</i></dt> 
<dd>Specify the file to be used as a window icon.</dd> 
<dt><b>--it</b>=<i>value</i></dt> 
<dd>Specify the color to use to display italic characters.</dd> 
<dt><b>--itfont</b>(=<i>bool</i>)</dt> 
<dd>Use italic font for characters with the italic attribute. The default is <b>true</b>.</dd> 
<dt><b>--keepalive</b>=<i>value</i></dt> 
<dd>Specify interval seconds to send keepalive message to ssh server. The default is <b>0</b>. (If mlterm -v doesn't output &quot;ssh&quot;, this option is unavailable.)</dd> 
<dt><b>--lborder</b>=<i>value</i><b>[</b><i>,value2</i><b>]</b></dt> 
<dd>Specify inner border width of a layout manager. The default is <b>0</b>. If only <b>value</b> is specified, it sets both the horizontal and vertical border width. If <b>value2</b> is specified, <b>value</b> sets the horizontal border width and <b>value2</b> sets the vertical border width. The maximum value is <b>224</b>.</dd> 
<dt><b>--ldd</b>(=<i>bool</i>)</dt> 
<dd>Embold glyphs by drawing doubly at 1 pixel leftward instead of rightward. The default is <b>false</b>.</dd> 
<dt><b>--lew</b>=<i>value</i></dt> 
<dd>Specify time (msec) to keep local echo mode. The default is <b>250</b>.</dd> 
<dt><b>--locale</b>=<i>value</i></dt> 
<dd>Specify locale. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>--logmsg</b>(=<i>bool</i>)</dt> 
<dd>Enable logging messages of mlterm to ~/.mlterm/msg.log. The default is <b>true</b>.</dd> 
<dt><b>--loecho</b>(=<i>bool</i>)</dt> 
<dd>Whether to use local echo mode or not. The default is <b>false</b>.</dd> 
<dt><b>--maxptys</b>=<i>value</i></dt> 
<dd>Specify maximum number of ptys (sessions) to be opened simultaneously. It should be multiple of 32. The default is <b>32</b>. <p>See <b>MULTIPLE PTY</b> section for detail.</p> </dd> 
<dt><b>--metaprefix</b>=<i>value</i></dt> 
<dd>Specify prefix characters in pressing meta key if mod_meta_mode = esc. The default is <b>\x1b</b>.</dd> 
<dt><b>--multivram</b>(=<i>bool</i>) (Available for mlterm-fb on NetBSD/x68k)</dt> 
<dd>Whether to draw the wall picture on Text VRAM instead of Graphic VRAM to improve the performance of scrolling. The default is <b>true</b>.</dd> 
<dt><b>--norepkey</b>=<i>value</i></dt> 
<dd>Specify modifier keys to stop mouse reporting. Valid <i>value</i>s are: <b>shift</b>, <b>control</b>, <b>mod1</b>, <b>mod2</b>, <b>mod3</b>, <b>mod4</b>, <b>mod5</b>, <b>mod</b> and <b>alt</b>. The default is <b>shift,control</b>.</dd> 
<dt><b>--noul</b>(=<i>bool</i>)</dt> 
<dd>Don't draw underline. The default is <b>false</b>.</dd> 
<dt><b>--oft</b>=<i>value</i></dt> 
<dd>Specify features of glyph substitution. The default is <b>fliga,clig,dlig,hlig,rlig</b>.</dd> 
<dt><b>--osc52</b>(=<i>bool</i>)</dt> 
<dd>Allow access to clipboard(selection) by OSC 52 sequence. The default is <b>false</b>.</dd> 
<dt><b>--ost</b>=<i>value</i></dt> 
<dd>Specify script of glyph substitution. The default is <b>latn</b>.</dd> 
<dt><b>--otl</b>(=<i>bool</i>)</dt> 
<dd>Whether to show substituting glyphs in open type fonts with the use of libotf or harfbuzz. Don't specify --ctl=false if you want to use substituting glyphs. --ctl option disables automatic search of alternative glyphs in other fonts on cairo/xlib and freetype+fontconfig/{wayland|framebuffer}. The default is <b>false</b>. (If mlterm -v doesn't output &quot;otl&quot;, this option is unavailable.)</dd> 
<dt><b>--parent</b>=<i>value</i></dt> 
<dd>Specify parent Window ID. The default is <b>0</b>.</dd> 
<dt><b>--point</b>(=<i>bool</i>)</dt> 
<dd>Treat the value of -w option as point instead of pixel. Note that this option works on xft, cairo or win32. The default is <b>false</b>.</dd> 
<dt><b>--pubkey</b>=<i>value</i></dt> 
<dd>Specify public key file for ssh connection. The default is <b>~/.ssh/id_rsa.pub</b>(<b>%HOMEPATH%termid_rsa.pub</b> in win32). (If mlterm -v doesn't output &quot;ssh&quot;, this option is unavailable.)</dd> 
<dt><b>--privkey</b>=<i>value</i></dt> 
<dd>Specify private key file for ssh connection. The default is <b>~/.ssh/id_rsa</b>(<b>%HOMEPATH%termid_rsa</b> in win32). (If mlterm -v doesn't output &quot;ssh&quot;, this option is unavailable.)</dd> 
<dt><b>--rcn</b>(=<i>bool</i>)</dt> 
<dd>Reconnect to ssh server automatically in unexpected disconnection. The default is <b>false</b>. (If mlterm -v doesn't output &quot;ssh&quot;, this option is unavailable.)</dd> 
<dt><b>--recvdir</b>=<i>value</i></dt> 
<dd>Specify the directory to save received files via zmodem or scp. The default is <b>~/.mlterm/recv</b>.</dd> 
<dt><b>--restart</b>=<i>value</i></dt> 
<dd>Whether to restart mlterm with all opened ptys except ssh if SIGSEGV, SIGBUS, SIGFPE or SIGILL is received. The default is <b>true</b>.</dd> 
<dt><b>--rv</b>=<i>value</i></dt> 
<dd>Specify the color to use to display reverse characters.</dd> 
<dt><b>--rz</b>=<i>value</i></dt> 
<dd>Specify the way to display text on the screen when it is resized. Valid values are: <b>none</b>, <b>scroll</b> and <b>wrap</b>. The default is <b>wrap</b>.</dd> 
<dt><b>--scp</b>(=<i>bool</i>)</dt> 
<dd>Allow OSC 5379 scp. The default is <b>false</b>. Even if allow_scp = false, it is possible to transfer a file to &quot;.&quot; directory (~/.mlterm/scp).</dd> 
<dt><b>--sdpr</b>=<i>value</i></dt> 
<dd>Specify device pixel ratio to determine the width of &quot;simple&quot; scrollbar. The default is <b>1</b>.</dd> 
<dt><b>--seqfmt</b>=<i>value</i></dt> 
<dd>Specify the format of logging vt100 sequence. <b>raw</b> for logging as it is and <b>ttyrec</b> for logging by ttyrec format. The default is <b>raw</b>.</dd> 
<dt><b>--serv</b>=<i>value</i></dt> 
<dd>Specify a host you want to connect via ssh etc. This option is enabled only if mlterm is built with MinGW or --enable-ssh2 option. <p>Value format: (&lt;protocol&gt;://)(&lt;user&gt;@)&lt;server&gt;(:&lt;port&gt;)(:&lt;encoding&gt;)</p> <p>e.g.) mlterm --serv ssh://user@host:22:eucjp <br/> mlterm --serv mosh://user@host:22:utf8</p> </dd> 
<dt><b>--shortcut</b>(=<i>bool</i>)</dt> 
<dd>Whether to allow dynamic change of shortcut keys by OSC 5379 set_shortcut sequence. The default is <b>false</b>.</dd> 
<dt><b>--slp</b>(=<i>bool</i>) (Available for Android or win32)</dt> 
<dd>Whether to start mlterm with local pty instead of ssh connection. The default is <b>false</b>.</dd> 
<dt><b>--trim</b>(=<i>bool</i>)</dt> 
<dd>Whether to trim new line characters at the end in pasting text. The default is <b>false</b>.</dd> 
<dt><b>--ul</b>=<i>value</i></dt> 
<dd>Specify the color to use to display underlined characters.</dd> 
<dt><b>--ulpos</b>=<i>value</i></dt> 
<dd>Specify the position (offset from the baseline) of underline. The default is <b>0</b>.</dd> 
<dt><b>--ucsnoconv</b>=<i>value</i></dt> 
<dd>Use unicode fonts partially regardless of -n option. <p>e.g.) --ucsnoconv=U+1234-5678,U+0123-4567</p> </dd> 
<dt><b>--urgent</b>(=<i>bool</i>)</dt> 
<dd>Draw the user's attention when making a bell sound in the unfocused window. The default is <b>false</b>.</dd> 
<dt><b>--uriword</b>(=<i>bool</i>)</dt> 
<dd>Select URI by double clicking it regardless of <b>-W</b> option. The default is <b>false</b>.</dd> 
<dt><b>--vtcolor</b>=<i>mode</i></dt> 
<dd>Set vt color mode. <b>256</b> for pseudo color, <b>high</b> for high color and <b>true</b> for true color. The default is <b>high</b>.</dd> 
<dt><b>--winsize</b>(=<i>bool</i>) (Available for win32)</dt> 
<dd>Output XTWINOPS sequence when the screen is resized unless --conpty option is specified. The default is <b>false</b>.</dd> 
<dt><b>--working-directory</b>=<i>value</i></dt> 
<dd>Working directory.</dd> 
<dt><b>--x11</b>(=<i>bool</i>)</dt> 
<dd>Enable x11 forwarding for ssh connection. The default is <b>false</b>. (If mlterm -v doesn't output &quot;ssh&quot;, this option is unavailable.)  </dd>
</dl> <h2>GUI CONFIGURATOR</h2>
<p>Pushing control key and mouse button 3 invokes GUI configurator (<b>mlconfig</b>). It can modify encoding, foreground and background color, tab size, backlog size, font size, usage of combining character, and so on.</p>
<p>GUI configurator has six pages (Encoding, Font, Background, Color, Scrollbar, and Others), OK/Apply/Cancel buttons, and four special buttons.</p>
<p>Note this feature needs GTK+ 2.x or later.</p> <h3>Encoding page</h3>
<p>Encoding-related configurations are located in this page. Note that configurations will be enabled when you push Apply button.</p>
<dl> 
<dt>Encoding</dt> 
<dd>Specify encoding. (<b>-E</b>, <b>--km</b>)</dd> 
<dt>Auto detect</dt> 
<dd>Whether to detect appropriate character encoding automatically. (<b>--auto</b>)</dd> 
<dt>Encoding list</dt> 
<dd>Specify character encodings detected automatically. (<b>--ade</b>)</dd> 
<dt>Input Method</dt> 
<dd>Specify which input method to be used. (<b>-M</b>, <b>--im</b>)</dd>
</dl>

<p><b>XIM:</b></p><dl> 
<dt>XIM Server</dt> 
<dd>Specify the name of XIM server to be connected. You can input from your keyboard or you can choose one of registered XIM servers. This doesn't have equivalent command option. See the section of <b>XIM Configuration File</b> for registration of XIM servers.</dd> 
<dt>XIM locale</dt> 
<dd>Specify the name of the locale to be used for connection to the XIM server. Popular XIM servers usually have acceptable locales to be used for connection. If you choose registered XIM server in <b>Input Method</b>, this will be set automatically. You can also input the locale name from your keyboard.</dd>
</dl>
<p><b>keyboard:</b></p>
<dl> 
<dt>Option</dt> 
<dd>Specify the name of key mapping table. When using ISCII encoding, Indic key mapping is used automatically. In other encodings, this will be automatically selected according to the current locale.</dd>
</dl>
<p><b>uim:</b></p>
<dl> 
<dt>Option</dt> 
<dd>Specify the name of the conversion engine to be used. If you choose auto, the conversion engine will be automatically selected according to the current locale.</dd>
</dl>
<p>Note this feature needs uim library.</p>
<p><b>m17n library:</b></p>
<dl> 
<dt>Option</dt> 
<dd>Specify the language and the input method to be used. If you choose auto, the language and input method will be automatically selected according to the current locale.</dd>
</dl>
<p>Note this feature needs m17n library and m17n-db.</p>
<p><b>SCIM:</b></p>
<dl> 
<dt>No option</dt> 

</dl>
<p><b>iBus:</b></p>
<dl> 
<dt>No option</dt> 

</dl>
<p><b>Fcitx:</b></p>
<dl> 
<dt>No option</dt> 

</dl>
<p><b>Freewnn:</b></p>
<dl> 
<dt>Option</dt> 
<dd>Specify the address of the host where jserver works.</dd>
</dl>
<p><b>Canna:</b></p>
<dl> 
<dt>No option</dt> 

</dl>
<p><b>SKK:</b></p>
<dl> 
<dt>Option</dt> 
<dd>Specify the place of skk dictionary (server or file) and the key used as sticky shift key.</dd>
</dl>
<p><b>IIIMF:</b></p>
<dl> 
<dt>Option</dt> 
<dd>Specify the language id (RFC1766) and the language engine to be used. If you choose auto, the language id/engine will be automatically selected according to the current locale.</dd>
</dl>
<p>Note this feature needs IIIMCF library.</p> <dl> 
<dt>Complex Text Layout</dt> 
<dd>Whether to enable complex text layouting on UTF8 encoding to support indic scripts and RTL (right-to-left) languages such as Arabic and Hebrew. (<b>-C</b>, <b>--ctl</b>)</dd> 
<dt>Combining</dt> 
<dd>Whether to support combining characters by overstriking. (<b>-m</b>, <b>--comb</b>)</dd> 
<dt>Combining = 1 (or 0) logical column(s)</dt> 
<dd>Processing combining characters as if it occupies one column logically while it occupies zero column on the screen. (<b>-J</b>, <b>--dyncomb</b>)</dd> 
<dt>Process received strings via Unicode</dt> 
<dd>When you paste some strings into <b>mlterm</b>, the strings are converted into Unicode and then to <b>mlterm</b> encoding. (<b>-U</b>, <b>--viaucs</b>)</dd> 
<dt>OpenType Layout</dt> 
<dd>Whether to show substituting glyphs in open type fonts with the use of libotf or harfbuzz. (<b>--otl</b>)</dd> 
<dt>Ambiguouswidth = fullwidth (UTF8 only)</dt> 
<dd>Processing Unicode characters with EastAsianAmbiguous property as fullwidth. (<b>-a</b>, <b>--ac</b>)</dd> 
<dt>Fullwidth = 2 (or 1) logical column(s)</dt> 
<dd>Processing CJK fullwidth characters as it occupies two columns logically since it occupies two columns on the screen. (<b>-Z</b>, <b>--multicol</b>)</dd>
</dl> <h3>Font page</h3>
<p>Configurations related to appearance (or look&amp;feel) are located in this page.</p>
<dl> 
<dt>Font size</dt> 
<dd>Font size in pixel. (<b>-w</b>, <b>--fontsize</b>)</dd> 
<dt>Foreground color</dt> 
<dd>Foreground color for letters. (<b>-f</b>, <b>--fg</b>)</dd> 
<dt>Xft</dt> 
<dd>Use xft for rendering engine. (<b>-*</b>, <b>--type</b>)</dd> 
<dt>Cairo</dt> 
<dd>Use cairo for rendering engine. (<b>-*</b>, <b>--type</b>)</dd> 
<dt>Anti Alias</dt> 
<dd>Use anti-alias fonts by using Xft or cairo. (<b>-A</b>, <b>--aa</b>)</dd> 
<dt>Variable column width</dt> 
<dd>Use variable column width. (<b>-V</b>, <b>--varwidth</b>)</dd> 
<dt>Vertical mode</dt> 
<dd>Vertical writing mode. (<b>-G</b>, <b>--vertical</b>)</dd> 
<dt>Font name</dt> 
<dd>Specify XLFD, Xft or cairo font for character sets. &quot;Select&quot; button shows a dialog to choose it.</dd> 
<dt>Font policy</dt> 
<dd>Whether to use unicode fonts (or non-unicode fonts) all the time regardless of a selected encoding. (<b>-u</b>, <b>--onlyucsfont</b>) (<b>-n</b>, <b>--noucsfont</b>)</dd> 
<dt>Unicode areas you won't convert to other charsets</dt> 
<dd>Specify code point areas which are shown by unicode fonts regardless of -n option. (<b>--ucsnoconv</b>)</dd> 
<dt>Box drawing</dt> 
<dd>Whether to use a unicode font or (a dec special font) all the time to draw box drawing characters. (<b>--boxdraw</b>)</dd> 
<dt>Line space</dt> 
<dd>Specify number of extra dots between lines. (<b>-o</b>, <b>--lsp</b>)</dd> 
<dt>Letter space</dt> 
<dd>Specify number of extra dots between characters. (<b>--csp</b>)</dd> 
<dt>Underline position</dt> 
<dd>Specify the position (offset from the baseline) of underline. (<b>--ulpos</b>)</dd> 
<dt>Baseline position</dt> 
<dd>Specify the position (offset from the default baseline) of baseline. (<b>--blpos</b>)</dd> 
<dt>Screen size ratio against font size</dt> 
<dd>Specify actual screen width (screen height in vertical mode). (<b>-1</b>, <b>--wscr</b>)</dd>
</dl> <h3>Background page</h3>
<p>Configurations related to background are located in this page.</p>
<dl> 
<dt>Background color</dt> 
<dd>Background color. (<b>-b</b>, <b>--bg</b>)</dd> 
<dt>Picture</dt> 
<dd>Specify the image file to be used for background image. (<b>-p</b>, <b>--pic</b>)</dd> 
<dt>Pseudo Transparent</dt> 
<dd>Pseudo transparent background. (<b>-t</b>, <b>--transbg</b>)</dd> 
<dt>Picture/Transparent Brightness, Contrast, Gamma and Alpha.</dt> 
<dd>Brightness, contrast, gamma alpha of the background image. (<b>-H</b>, <b>--bright</b>) (<b>-3</b>, <b>--contrast</b>) (<b>-4</b>, <b>--gamma</b>) (<b>-X</b>, <b>--alpha</b>)</dd> 
<dt>Fade ratio on unfocus</dt> 
<dd>Fading ratio when window is unfocused. (<b>-r</b>, <b>--fade</b>)</dd>
</dl> <h3>Color page</h3>
<p>Configurations related to color are located in this page.</p>
<dl> 
<dt>Cursor color</dt> 
<dd>Specify color to show cursor. (<b>-9</b>, <b>--crfg</b>) (<b>-0</b>, <b>--crbg</b>)</dd> 
<dt>Substituting color</dt> 
<dd>Specify color to show instead of bold, underlined, italic, blinking or crossed-out attribute. (<b>--bd</b>) (<b>--ul</b>) (<b>--it</b>) (<b>--bl</b>) (<b>--co</b>)</dd> 
<dt>VT basic 16 colors</dt> 
<dd>Customize VT basic 16 text colors.</dd>
</dl> <h3>Scrollbar page</h3>
<p>Configurations related to scrollbar are located in this page.</p>
<dl> 
<dt>Position</dt> 
<dd>Specify scrollbar position. (<b>-O</b>, <b>--sbmod</b>)</dd> 
<dt>View</dt> 
<dd>Specify name of scrollbar. (<b>-S</b>, <b>--sbview</b>)</dd> 
<dt>Foreground color</dt> 
<dd>Specify foreground color of scrollbar. (<b>-F</b>, <b>--sbfg</b>)</dd> 
<dt>Background color</dt> 
<dd>Specify background color of scrollbar. (<b>-B</b>, <b>--sbbg</b>)</dd>
</dl> <h3>Others page</h3>
<p>Other configurations are located in this page.</p>
<dl> 
<dt>Tab width</dt> 
<dd>Column number of tab. (<b>-x</b>, <b>--tw</b>)</dd> 
<dt>Backlog size</dt> 
<dd>Number of lines of backlog. (<b>-l</b>, <b>--sl</b>)</dd> 
<dt>Columns/Rows</dt> 
<dd>Number of columns and rows of the screen. (<b>-g</b>, <b>--geometry</b>)</dd> 
<dt>Word separators</dt> 
<dd>Delimiter characters used for word selection, which are consulted when you double-clicked mlterm, to define what is a word. (<b>-W</b>, <b>--sep</b>)</dd> 
<dt>Double click interval (msec)</dt> 
<dd>Doubleclick/tripleclick interval in millisecond. (<b>-$</b>, <b>--mc</b>)</dd> 
<dt>Meta key outputs</dt> 
<dd>Behavior of META key. (<b>-k</b>, <b>--meta</b>)</dd> 
<dt>Bell mode</dt> 
<dd>Behavior when <b>mlterm</b> receives BEL (0x07) code. (<b>-7</b>, <b>--bel</b>)</dd> 
<dt>Save log</dt> 
<dd>Whether to log sequence received from pty in ~/.mlterm/[pty].log in raw or ttyrec format. (<b>--logseq</b>) (<b>--seqfmt</b>)</dd> 
<dt>Local echo</dt> 
<dd>Whether to use local echo mode. (<b>--loecho</b>)</dd> 
<dt>Blink cursor</dt> 
<dd>Whether to blink cursor. (<b>--blink</b>)</dd> 
<dt>Don't scroll automatically in scrolling back.</dt> 
<dd>Don't exit backscroll mode when console applications output something. (<b>-6</b>, <b>--stbs</b>)</dd> 
<dt>Select URI by double click</dt> 
<dd>Select URI by double clicking it regardless of <b>-W</b> option. (<b>--uriword</b>)</dd> 
<dt>Send keys to all windows</dt> 
<dd>Whether to broadcast input or pasted characters to all ptys whose value of &quot;ignore_broadcasted_chars&quot; option is false. (<b>--bc</b>)</dd> 
<dt>Trim trailing CR/LF in pasting</dt> 
<dd>Whether to trim new line characters at the end in pasting text. (<b>--trim</b>)</dd>
</dl> <h3>Buttons</h3>
<p>There are buttons which is independent from OK/Apply/Cancel buttons.</p>
<dl> 
<dt>Save&amp;Exit / Apply&amp;Exit / Apply / Cancel</dt> 
<dd>Save&amp;Exit button applies the modified configuration to the current mlterm session, saves it to &quot;<b>~/.mlterm/main</b>&quot; configuration file, and quits the GUI Configurator. Apply button just applies the modified configuration to the current <b>mlterm</b> session.</dd> 
<dt>Font size (Larger and Smaller)</dt> 
<dd>Change font size.</dd> 
<dt>Full reset</dt> 
<dd>Reset internal status.</dd> 
<dt>Snapshot</dt> 
<dd>Snapshot the screen and save it to ~/.mlterm/*.snp.</dd> 
<dt>SCP</dt> 
<dd>Transfer a file via SCP.</dd> 
<dt>PTY List</dt> 
<dd>One process of <b>mlterm</b> may have multiple sessions and screens. The sessions may or may not have corresponding screen, i.e., the number of sessions can be more than the number of screens. Such situation can be achieved by closing a part of multiple screens from <b>-@</b>/<b>--screens</b> option. In such case, the screen-less session can be designated to one of screens by choosing the session (pty) from this list and push &quot;select&quot; button.</dd>
</dl> <h2>CONFIGURABLE MENU</h2>
<p>Pushing control key and mouse button 1 invokes configurable menu displayer (<b>mlterm-menu</b>). It displays a menu with items such as &quot;Larger Font&quot; or &quot;UTF-8 encoding&quot;. Though a default menu definition is supplied, you can freely define menu items by writing a menu configuration file. See <b>Menu Configuration File</b> section for detail.</p>
<p>Note this feature needs GTK+ 2.x or later.</p> <h2>MULTIPLE XIM</h2>
<p><b>mlterm</b> can use multiple XIM (X Input Method) servers. The current XIM is specified by the GUI configurator. Using this feature you can input multiple complex languages such as Japanese and Korean. Locale to be used for communication with XIM can also be specified for each XIM. In the GUI configurator, you can choose one of registered pair of XIM and its locale or you can input your favorite XIM and its locale.</p>
<p>The locale for XIM is only used for communication with the XIM and is not related to the current <b>mlterm</b> locale. You have to properly configure the XIM locale only when your XIM has preference on the locale of XIM client (i.e., <b>mlterm</b> in this case). <b>mlterm</b> automatically convert the inputed string into proper encoding and you don't have to care about it.</p>
<p>Of course the initial XIM is chosen by using standard configuration, i.e., using <b>XMODIFIERS</b> environmental variable. See <b><a href="/docs/linux/man/7-x/">X</a></b>(7) for detail on XIM and <b>XMODIFIERS</b> variable.</p> <h2>DAEMON MODE</h2>
<p>When invoked with <b>-j</b>/<b>--daemon</b> command line option, mlterm starts to listen on a unix domain socket and accept requests from mlclient.</p>
<p>With <b>blend</b> mlterm will exit when the final terminal window is closed. But with <b>genuine</b>, mlterm will disconnect from X server windows and continues to work. In latter case, it's possible to stop and restart a X server and revive the lasting sessions on mlterm.</p>
 <h2>SCROLLBAR</h2>
<p><b>mlterm</b> supports scrollbar API so that users can develop scrollbar libraries with arbitrary look and feel. The scrollbar libraries can be used by putting the libraries at the specified directory (determined on the compilation process) and invoke <b>mlterm</b> with <b>-s -S </b><i>name</i> option. Scrollbar libraries named &quot;<b>sample</b>&quot;, &quot;<b>sample3</b>&quot;, &quot;<b>athena</b>&quot;, &quot;<b>motif</b>&quot;, &quot;<b>mozmodern</b>&quot;, and &quot;<b>next</b>&quot; are supplied.</p> <h2>ANTI-ALIAS</h2>
<p><b>mlterm</b> can use True Type fonts using -A option via FreeType library when it has been compiled with anti-alias option.</p>
<p>Note this feature needs XFree86 4.0.2 or above and FreeType 2.0.2 or above.</p> <h2>WALLPAPER</h2>
<p><b>mlterm</b> can use background image (as known as wallpaper), by using <b>-p</b>/<b>--pic</b> option. You can also specify the brightness of the image by using <b>-H</b>/<b>--bright</b> option.</p>
<p>Note this feature needs gdk-pixbuf.</p> <h2>MULTIPLE PTY</h2>
<p>This is one of most unique features of <b>mlterm</b>. The number of windows can be specified using -P option. Typing control + F1 opens another window which shares the same process. The maximum number of windows can be specified using --maxptys option.</p> <h2>BACKSCROLL MODE</h2>
<p><b>mlterm</b> enters into backscroll mode by typing Shift + up or Shift + PageUp key. In the mode, you can use the following keys.</p>
<dl> 
<dt><b>j</b> or <b>Down</b></dt> 
<dd>Scroll down one line.</dd> 
<dt><b>k</b> or <b>Up</b></dt> 
<dd>Scroll up one line.</dd> 
<dt><b>u</b> or <b>PageUp</b></dt> 
<dd>Scroll up one page.</dd> 
<dt><b>d</b> or <b>PageDown</b></dt> 
<dd>Scroll down one page.</dd> 
<dt>keys defined in <b>key</b> configuration file</dt> 
<dd>Shortcut keys work the same way as in normal mode. (<b>INSERT_SELECTION</b>, <b>INSERT_CLIPBOARD</b>, <b>RESET</b> and <b>COPY_MODE</b> exit from the backscroll mode.)</dd> 
<dt>other keys</dt> 
<dd>Exit from the backscroll mode.</dd>
</dl> <h2>SELECTION</h2>
<p>Selection is a mechanism to be used for copy-and-paste in X Window System. Thus, this section describes on so-called copy-and-paste.</p>
<p>There are many encodings in the world. Though copy-and-paste needs sender and receiver and each of them can use one of various encodings, <b>mlterm</b> is designed to be able to receive characters from various encodings as much as possible.</p>
<p>There are two internationalized types of selection. One is <b>COMPOUND_TEXT</b> is the another is <b>UTF8_STRING</b>. COMPOUND_TEXT is ISO2022-based and can distinguish character sets which a character belongs to. However, the character sets which COMPOUND_TEXT supports are limited to ISO8859-* and East Asian character sets. On the other hand, UTF8_STRING is Unicode-based and can express all characters from Unicode character set. However, it cannot distinguish characters from different character sets which share one codepoint in Unicode, which can be a problem especially for CJK Han Ideogram (in other words, Kanji, Hanji, or Hanja). Note that UTF8_STRING is rather new and can be used only with XFree86.</p>
<p>Though the receiver of copy-and-paste can request the preferable type of selection, the sender may not support the requested type. Thus <b>mlterm</b> has to be able to process both of COMPOUND_TEXT and UTF8_STRING.</p>
<p>On the other hand, encodings supported by <b>mlterm</b> (see <b>DESCRIPTION</b> section for detail) are classified into four categories;</p>
<dl> 
<dt>(a) Unicode itself</dt> 
<dd>UTF-8.</dd> 
<dt>(b) subset of Unicode and ISO-2022-compliant</dt> 
<dd>&quot;Subset of Unicode&quot; means that Unicode supports round-trip compatibility for the encoding, i.e., the conversion of the encoding --&gt; Unicode --&gt; the encoding doesn't lose any information. &quot;ISO-2022-compliant&quot; means that the encoding can be regarded as a subset of ISO-2022 where a part of ISO-2022 control codes and escape sequences are not supported. Many popular encodings belong to this category such as ISO-8859-*, EUC-*, ISO-2022-KR, TIS-620, TCVN5712, and so on.</dd> 
<dt>(c) subset of Unicode and non-ISO-2022-compliant</dt> 
<dd>Some of popular encodings such as Shift_JIS, Big5, GBK, GB18030, Johab, and so on belongs to this category.</dd> 
<dt>(d) not subset of Unicode</dt> 
<dd>ISO-2022-JP, ISO-2022-JP-2, ISO-2022-JP-3, EUC-TW, and so on. All of them are ISO-2022-compliant.</dd>
</dl>
<p>Now the behavior of <b>mlterm</b> can be explained.</p>

<pre>-------------------------------------------------------
encoding received selection  how to process?
-------------------------------------------------------
   a     COMPOUND_TEXT       convert to Unicode
   a     UTF8_STRING         no need for conversion
   b     COMPOUND_TEXT       user preference *1
   b     UTF8_STRING         convert to the encoding *2
   c     COMPOUND_TEXT       user preference *1
   c     UTF8_STRING         convert to the encoding *2
   d     COMPOUND_TEXT       no need for conversion *3
   d     UTF8_STRING         convert to the encoding *2
-------------------------------------------------------</pre>
<p>*1 Characters from unsupported character sets (i.e., characters which cannot be expressed in the <b>mlterm</b> encoding) may appear in the selection (received copy-and-paste string). If you want to receive characters which are equivalent to characters which are supported in the current <b>mlterm</b> encoding (i.e., characters which share the same codepoint in Unicode), you can use <b>-U</b> (or <b>--viaucs</b>) option. Otherwise, these characters are pasted into <b>mlterm</b> using ISO-2022 escape sequence (when <b>mlterm</b> encoding is category b). Note such ISO-2022 escape sequences are illegal in the current <b>mlterm</b> encoding and the application software will need special feature to treat them properly, though it is displayed well in <b>mlterm</b>. When <b>mlterm</b> encoding is category c, such characters are simply ignored (when <b>-U</b> option is not enabled).</p>
<p>*2 Characters which cannot be converted into <b>mlterm</b> encoding are simply ignored.</p>
<p>*3 Characters from unsupported character sets will be pasted into <b>mlterm</b> using ISO-2022 escape sequence.</p> <h2>COPY MODE</h2>
<p><b>mlterm</b> enters into copy mode by typing Shift + Control + Return key. In the mode, you can move in the screen including backlog, select region and copy it by the following keys.</p>
<dl> 
<dt><b>j</b> or <b>Down</b></dt> 
<dd>Scroll down one line.</dd> 
<dt><b>k</b> or <b>Up</b></dt> 
<dd>Scroll up one line.</dd> 
<dt><b>l</b> or <b>Right</b></dt> 
<dd>Move right.</dd> 
<dt><b>h</b> or <b>Left</b></dt> 
<dd>Move left.</dd> 
<dt><b>u</b> or <b>PageUp</b></dt> 
<dd>Scroll up one page.</dd> 
<dt><b>d</b> or <b>PageDown</b></dt> 
<dd>Scroll down one page.</dd> 
<dt><b>/</b></dt> 
<dd>Input search string. (forward)</dd> 
<dt><b>?</b></dt> 
<dd>Input search string. (backward)</dd> 
<dt><b>Control+g</b></dt> 
<dd>Cancel search string.</dd> 
<dt><b>Space</b> or <b>Return</b></dt> 
<dd>Start or finish selection.</dd> 
<dt><b>Mod+Space</b> or <b>Mod+Return</b></dt> 
<dd>Start rectangle selection.</dd> 
<dt><b>Escape</b> or <b>q</b></dt> 
<dd>Exit from the copy mode.</dd> 
<dt><b>Any other keys</b></dt> 
<dd>Stop selection.</dd>
</dl> <h2>CONFIGURATION</h2>
<p><b>mlterm</b> loads configuration files of &quot;<b>main</b>&quot;, &quot;<b>font</b>&quot;, &quot;<b>vfont</b>&quot;, &quot;<b>tfont</b>&quot;, &quot;<b>aafont</b>&quot;, &quot;<b>vaafont</b>&quot;, &quot;<b>taafont</b>&quot;, &quot;<b>color</b>&quot;, &quot;<b>key</b>&quot;, &quot;<b>termcap</b>&quot;, and &quot;<b>xim</b>&quot; on start up. &quot;<b>menu</b>&quot; configuration file is loaded by the configurable menu displayer (<b>mlterm-menu</b>). See the section of <b>CONFIGURABLE</b> <b>MENU</b> for detail.</p>
<p>Configuration files for one user are to be located in &quot;<b>~/.mlterm/</b>&quot; directory, while location for configuration files for all users depends on the compilation option. Possible locations are &quot;<b>/etc/</b>&quot;, &quot;<b>/etc/X11/</b>&quot;, &quot;<b>/usr/X11R6/lib/X11/mlterm/</b>&quot;, and so on.</p>
<p>The names and the roles of configuration files are:</p>
<dl> 
<dt><b>main</b></dt> 
<dd>Main configuration items which can be overridden by command line options.</dd> 
<dt><b>font</b></dt> 
<dd>Configurations for ordinary X fonts.</dd> 
<dt><b>vfont</b></dt> 
<dd>Configurations for ordinary X fonts of variable column width.</dd> 
<dt><b>tfont</b></dt> 
<dd>Configurations for ordinary X fonts of vertical writing.</dd> 
<dt><b>aafont</b></dt> 
<dd>Configurations for Xft or cairo fonts.</dd> 
<dt><b>vaafont</b></dt> 
<dd>Configurations for Xft or cairo fonts of variable column width.</dd> 
<dt><b>taafont</b></dt> 
<dd>Configurations for Xft or cairo fonts of vertical writing.</dd> 
<dt><b>color</b></dt> 
<dd>Designate concrete RGB values for color names.</dd> 
<dt><b>key</b></dt> 
<dd>Key definitions for special features of <b>mlterm</b>.</dd> 
<dt><b>termcap</b></dt> 
<dd>Define <b>mlterm</b>'s behaviors which affects terminfo and termcap definition.</dd> 
<dt><b>xim</b></dt> 
<dd>Define preset locales for X Input Methods which are shown in the GUI configurator. Of course you can input XIM names and locales for the GUI configurator which are not listed in this configuration file.</dd> 
<dt><b>menu</b></dt> 
<dd>Define menu items which is displayed by configurable menu displayer.</dd>
</dl>
<p>The contents of these configuration files (other than <b>menu</b>) consist of lines of &quot;<i>key</i>=<i>value</i>&quot; format. Lines beginning with &quot;<b>#</b>&quot; are ignored.</p>
<p>Note that the configuration files are changed since version 1.9.44.</p> <h3>Main Configuration File</h3>
<p>This file contains main configuration items which can be overridden by command line options. The main configuration file &quot;<b>main</b>&quot; has the following keys. Parentheses show the corresponding command-line options. See the explanation on these command-line options for detail.</p>
<dl> 
<dt><b>auto_detect_encodings=</b><i>value</i> (<b>--ade</b>)</dt> 
<dd>Specify character encodings detected automatically.</dd> 
<dt><b>allow_osc52=</b><i>bool</i> (<b>--osc52</b>)</dt> 
<dd>Allow access to clipboard(selection) by OSC 52 sequence.</dd> 
<dt><b>allow_scp=</b><i>bool</i> (<b>--scp</b>)</dt> 
<dd>Allow OSC 5379 scp.</dd> 
<dt><b>allow_change_shortcut=</b><i>bool</i> (<b>--shortcut</b>)</dt> 
<dd>Allow dynamic change of shortcut keys by OSC 5379 set_shortcut sequence.</dd> 
<dt><b>alpha=</b><i>name</i> (<b>-X</b>, <b>--alpha</b>)</dt> 
<dd>Alpha in pseudo or true transparent.</dd> 
<dt><b>app_name=</b><i>name</i> (<b>-N</b>, <b>--name</b>)</dt> 
<dd>Application name. (WM_CLASS property) <b>auto_restart=</b><i>bool</i> (<b>--restart</b>) Restart mlterm with all opened ptys except ssh if SIGSEGV, SIGBUS, SIGFPE or SIGILL is received. If you want to get core image, specify &quot;false&quot;.</dd> 
<dt><b>baseline_offset=</b><i>value</i> (<b>--blpos</b>)</dt> 
<dd>Specify the position of baseline. The default is <b>0</b>.</dd> 
<dt><b>bel_mode=</b><i>mode</i> (<b>-7</b>, <b>--bel</b>)</dt> 
<dd>Behavior when BEL (0x07) is received.</dd> 
<dt><b>bd_color=</b><i>value</i> (<b>--bd</b>)</dt> 
<dd>Specify the color to use to display bold characters.</dd> 
<dt><b>bl_color=</b><i>value</i> (<b>--bl</b>)</dt> 
<dd>Specify the color to use to display blinking characters.</dd> 
<dt><b>bg_color=</b><i>color</i> (<b>-b</b>, <b>--bg</b>)</dt> 
<dd>Background color.</dd> 
<dt><b>bidi_mode=</b><i>mode</i> (<b>--bimode</b>)</dt> 
<dd>Specify bidi mode.</dd> 
<dt><b>bidi_separators=</b><i>characterlist</i> (<b>--bisep</b>)</dt> 
<dd>Specify separator characters (\x00-\xFF is also available) to render bidi text.</dd> 
<dt><b>big5_buggy=</b><i>bool</i> (<b>-5</b>, <b>--big5bug</b>)</dt> 
<dd>Support Big5 CTEXT bugs (which exist in XFree86 4.1.0 or before).</dd> 
<dt><b>blink_cursor=</b><i>bool</i> (<b>--blink</b>)</dt> 
<dd>Blink cursor.</dd> 
<dt><b>box_drawing_font=</b><i>value</i> (<b>--boxdraw</b>)</dt> 
<dd>Use either unicode font or DEC Special font forcibly to draw box-drawing characters.</dd> 
<dt><b>borderless=</b><i>bool</i> (<b>-&amp;</b>, <b>--borderless</b>)</dt> 
<dd>Don't draw window decorations.</dd> 
<dt><b>brightness=</b><i>value</i> (<b>-H</b>, <b>--brightness</b>)</dt> 
<dd>Specify the amount of darkening or lightening the background image.</dd> 
<dt><b>broadcast=</b><i>bool</i> (<b>-H</b>, <b>--bc</b>)</dt> 
<dd>Whether to broadcast input or pasted characters to all ptys whose value of &quot;ignore_broadcasted_chars&quot; option is false.</dd> 
<dt><b>change_selection_immediately=</b><i>bool</i> (--chsel) (Available for platforms except x11 and wayland)</dt> 
<dd>Whether to enable to change selection just after selecting text by mouse.</dd> 
<dt><b>cipher_list</b>=<i>value</i> (<b>--ciphlist</b>)</dt> 
<dd>Specify ciphers (comma separated list) for encrypting the ssh session.</dd> 
<dt><b>co_color=</b><i>value</i> (<b>--co</b>)</dt> 
<dd>Specify the color to use to display crossed-out characters.</dd> 
<dt><b>col_size_of_width_a=</b><i>value</i> (<b>-a</b>, <b>--ac</b>)</dt> 
<dd>Number of columns of Unicode characters with EastAsianAmbiguous property.</dd> 
<dt><b>compose_dec_special_font=</b><i>bool</i> (<b>-Y</b>, <b>--decsp</b>)</dt> 
<dd>Compose line drawing character set.</dd> 
<dt><b>console_encoding=</b><i>encoding</i> (<b>--ckm</b>) (Available for mlterm-con)</dt> 
<dd>Specify encoding of the console where mlterm-con works.</dd> 
<dt><b>console_sixel_colors=</b><i>value</i> (<b>--csc</b>) (Available for mlterm-con)</dt> 
<dd>Specify the number of sixel graphics colors of the console where mlterm-con works.</dd> 
<dt><b>contrast=</b><i>value</i> (<b>-3</b>, <b>--contrast</b>)</dt> 
<dd>Contrast of background image in percent.</dd> 
<dt><b>cursor_bg_color=</b><i>color</i> (<b>-0</b>, <b>--crbg</b>)</dt> 
<dd>Specify background color for cursor.</dd> 
<dt><b>cursor_fg_color=</b><i>color</i> (<b>-9</b>, <b>--crfg</b>)</dt> 
<dd>Specify foreground color for cursor.</dd> 
<dt><b>daemon_mode=</b><i>mode</i> (<b>-j</b>, <b>--daemon</b>)</dt> 
<dd>Start as a daemon process.</dd> 
<dt><b>default_cell_size=</b><i>value</i> (<b>--csz</b>) (Available for mlterm-con)</dt> 
<dd>Specify cell width and height in pixel which mlterm-con uses if it doesn't get them.</dd> 
<dt><b>default_server=</b><i>value</i> (<b>--serv</b>)</dt> 
<dd>Specify a host you want to connect via ssh etc.</dd> 
<dt><b>depth</b>=<i>value</i> (<b>--depth</b>)</dt> 
<dd>Specify visual depth.</dd> 
<dt><b>display=</b><i>value</i> (<b>-d</b>, <b>--display</b>)</dt> 
<dd>Specify X server to connect.</dd> 
<dt><b>emoji_path=</b><i>value</i> (<b>--emoji</b>)</dt> 
<dd>Specify path of a directory where emoji image files exist or a open type emoji font to show unicode emoji characters.</dd> 
<dt><b>emoji_file_format=</b><i>value</i> (<b>--emojifmt</b>)</dt> 
<dd>Specify filename format of emoji image files in the directory specified by --emoji option.</dd> 
<dt><b>encoding=</b><i>encoding</i> (<b>-E</b>, <b>--km</b>)</dt> 
<dd>Specify encoding.</dd> 
<dt><b>exit_backscroll_by_pty=</b><i>bool</i> (<b>--exitbs</b>)</dt> 
<dd>Exit backscroll mode on receiving data from pty.</dd> 
<dt><b>format_other_keys=</b><i>bool</i> (<b>--fk</b>)</dt> 
<dd>Send modified keys as parameter for CSI u. (Equivalent to &quot;formatOtherKeys&quot; of xterm)</dd> 
<dt><b>fade_ratio=</b><i>ratio</i> (<b>-r</b>, <b>--fade_ratio</b>)</dt> 
<dd>Specify fading ratio when window is unfocused.</dd> 
<dt><b>fb_resolution=</b><i>ratio</i> (Available for mlterm-fb on NetBSD/x68k or OpenBSD)</dt> 
<dd>Specify the screen resolution and depth. (e.g. 768x512x4)</dd> 
<dt><b>fg_color=</b><i>color</i> (<b>-f</b>, <b>--fg</b>)</dt> 
<dd>Foreground color.</dd> 
<dt><b>fontsize=</b><i>value</i> (<b>-w</b>, <b>--fontsize</b>)</dt> 
<dd>Font size in pixel.</dd> 
<dt><b>font_size_range=</b><i>range</i> (<b>-R</b>, <b>--fsrange</b>)</dt> 
<dd>Range of size of usable fonts.</dd> 
<dt><b>gamma=</b><i>value</i> (<b>-4</b>, <b>--gamma</b>)</dt> 
<dd>Gamma of background image in percent.</dd> 
<dt><b>geometry=</b><i>value</i> (<b>-g</b>, <b>--geometry</b>)</dt> 
<dd>Specify size and position of the window; see <b><a href="/docs/linux/man/7-x/">X</a></b>(7).</dd> 
<dt><b>hide_underline=</b><i>bool</i> (<b>--noul</b>)</dt> 
<dd>Don't draw underline.</dd> 
<dt><b>icon_name=</b><i>name</i> (<b>-I</b>, <b>--icon</b>)</dt> 
<dd>Icon name.</dd> 
<dt><b>icon_path=</b><i>path</i></dt> 
<dd>Path for the image file to be used as window icon.</dd> 
<dt><b>ignore_broadcasted_chars=</b><i>bool</i> (<b>--ibc</b>)</dt> 
<dd>Whether to ignore broadcasted characters.</dd> 
<dt><b>inner_border=</b><i>value</i><b>[</b><i>,value2</i><b>]</b> (<b>--border</b>)</dt> 
<dd>Specify inner border width.</dd> 
<dt><b>input_method</b>= <i>input method</i> : <b>[</b><i> arguments</i> <b>... ]</b> (<b>-M</b>, <b>--im</b>)</dt> 
<dd>Specify input method.</dd> 
<dt><b>iso88591_font_for_usascii=</b><i>bool</i> (<b>-8</b>, <b>--88591</b>)</dt> 
<dd>Use ISO8859-1 fonts for US-ASCII part of various encodings.</dd> 
<dt><b>it_color=</b><i>value</i> (<b>--it</b>)</dt> 
<dd>Specify the color to use to display italic characters.</dd> 
<dt><b>layout_inner_border=</b><i>value</i><b>[</b><i>,value2</i><b>]</b> (<b>--lborder</b>)</dt> 
<dd>Specify inner border width of a layout manager.</dd> 
<dt><b>leftward_double_drawing=</b><i>bool</i> (<b>--ldd</b>)</dt> 
<dd>Embold glyphs by drawing doubly at 1 pixel leftward instead of rightward.</dd> 
<dt><b>letter_space=</b><i>value</i> (<b>--csp</b>)</dt> 
<dd>Specify number of extra dots between letters. (ignored if you specify <b>--V</b> option.) If you use multiple fonts whose widths are different, adjust this option.</dd> 
<dt><b>line_space=</b><i>value</i> (<b>-o</b>, <b>--lsp</b>)</dt> 
<dd>Specify number of extra dots between lines. (Negative value is available.) If you use multiple fonts whose heights are different, adjust this option.</dd> 
<dt><b>locale=</b><i>value</i> (<b>--locale</b>)</dt> 
<dd>Specify locale.</dd> 
<dt><b>local_echo_wait=</b><i>value</i> (<b>--lew</b>)</dt> 
<dd>Specify time (msec) to keep local echo mode.</dd> 
<dt><b>logging_msg=</b><i>bool</i> (<b>--logmsg</b>)</dt> 
<dd>Enable logging messages of mlterm to ~/.mlterm/msg[pid].log.</dd> 
<dt><b>logging_vt_seq=</b><i>bool</i> (<b>--logseq</b>)</dt> 
<dd>Enable logging vt100 sequences to ~/.mlterm/[device].log.</dd> 
<dt><b>logsize=</b><i>value</i> (<b>-l</b>, <b>--sl</b>)</dt> 
<dd>Specify number of lines of backlog or &quot;unlimited&quot;.</dd> 
<dt><b>max_ptys=</b><i>value</i> (<b>--maxptys</b>)</dt> 
<dd>Specify maximum number of ptys (sessions) to be opened simultaneously.</dd> 
<dt><b>meta_prefix=</b><i>value</i> (<b>--metaprefix</b>)</dt> 
<dd>Specify prefix characters in pressing meta key if mod_meta_mode = esc.</dd> 
<dt><b>mod_keys_to_stop_mouse_report=</b><i>mode</i> (<b>--norepkey</b>)</dt> 
<dd>Specify modifier keys to stop mouse reporting.</dd> 
<dt><b>mod_meta_mode=</b><i>mode</i> (<b>-k</b>, <b>--meta</b>)</dt> 
<dd>Behavior of META key.</dd> 
<dt><b>mod_meta_key=</b><i>value</i> (<b>-K</b>, <b>--metakey</b>)</dt> 
<dd>Specify a key to be regarded as META.</dd> 
<dt><b>not_use_unicode_font=</b><i>bool</i> (<b>-n</b>, <b>--noucsfont</b>)</dt> 
<dd>Use non-Unicode fonts even when <b>mlterm</b> encoding is UTF-8.</dd> 
<dt><b>only_use_unicode_font=</b><i>bool</i> (<b>-u</b>, <b>--onlyucsfont</b>)</dt> 
<dd>Use Unicode fonts even when <b>mlterm</b> encoding is not UTF-8.</dd> 
<dt><b>output_xtwinops_in_resizing=</b><i>bool</i> (<b>--winsize</b>)</dt> 
<dd>Output XTWINOPS sequence when the screen is resized unless --conpty option is specified.</dd> 
<dt><b>ot_features=</b><i>value</i> (--gft)</dt> 
<dd>Specify features of glyph substitution.</dd> 
<dt><b>ot_features=</b><i>value</i> (--gst)</dt> 
<dd>Specify script of glyph substitution.</dd> 
<dt><b>parent_window=</b><i>value</i> (<b>--parent</b>)</dt> 
<dd>Specify parent Window ID.</dd> 
<dt><b>primary_da=</b><i>value</i> (<b>--da1</b>)</dt> 
<dd>Specify primary device attributes string.</dd> 
<dt><b>receive_directory=</b><i>value</i> (<b>--recvdir</b>)</dt> 
<dd>Specify the directory to save received files via zmodem or scp.</dd> 
<dt><b>receive_string_via_ucs=</b><i>bool</i> (<b>-U</b>, <b>--viaucs</b>)</dt> 
<dd>If the received selection (i.e., copy-and-paste strings) or strings received from XIM is not UTF8_STRING type, convert it into Unicode and then to the current mlterm encoding, in order to identify equivalent characters (i.e., characters which share the same codepoint in Unicode) from various character sets. See <b>SELECTION</b> section below for detail.</dd> 
<dt><b>regard_uri_as_word=</b><i>bool</i> (<b>--uriword</b>)</dt> 
<dd>Select URI by double clicking it regardless of --W option.</dd> 
<dt><b>resize_mode=</b><i>value</i> (<b>--rz</b>)</dt> 
<dd>Specify the way to display text on the screen when it is resized.</dd> 
<dt><b>rv_color=</b><i>value</i> (<b>--rv</b>)</dt> 
<dd>Specify the color to use to display reverse characters.</dd> 
<dt><b>sb_bg_color=</b><i>color</i> (<b>-B</b>, <b>--sbbg</b>)</dt> 
<dd>Background color for scrollbar.</dd> 
<dt><b>sb_fg_color=</b><i>color</i> (<b>-F</b>, <b>--sbfg</b>)</dt> 
<dd>Foreground color for scrollbar.</dd> 
<dt><b>screen_width_ratio=</b><i>value</i> (<b>-1</b>, <b>--wscr</b>)</dt> 
<dd>Specify actual screen width (screen height in vertical mode).</dd> 
<dt><b>scrollbar_mode=</b><i>mode</i> (<b>-O</b>, <b>--sbmod</b>)</dt> 
<dd>Specify scrollbar position.</dd> 
<dt><b>scrollbar_view_name=</b><i>name</i> (<b>-S</b>, <b>--sbview</b>)</dt> 
<dd>Specify name of scrollbar.</dd> 
<dt><b>secondary_da=</b><i>value</i> (<b>--da2</b>)</dt> 
<dd>Specify secondary device attributes string.</dd> 
<dt><b>separate_wall_picture=</b><i>bool</i> (<b>--multivram</b>) (Available for mlterm-fb on NetBSD/x68k)</dt> 
<dd>Draw the wall picture on Text VRAM instead of Graphic VRAM to improve the performance of scrolling.</dd> 
<dt><b>simple_scrollbar_dpr</b>=<i>value</i> (<b>--sdpr</b>)</dt> 
<dd>Specify device pixel ratio to determine the width of &quot;simple&quot; scrollbar.</dd> 
<dt><b>ssh_auto_reconnect</b>=<i>bool</i> (<b>--rcn</b>)</dt> 
<dd>Reconnect to ssh server automatically in unexpected disconnection.</dd> 
<dt><b>ssh_keepalive_interval</b>=<i>value</i> (<b>--keepalive</b>)</dt> 
<dd>Specify interval seconds to send keepalive message to ssh server.</dd> 
<dt><b>ssh_public_key</b>=<i>value</i> (<b>--pubkey</b>)</dt> 
<dd>Specify public key file for ssh connection.</dd> 
<dt><b>ssh_private_key</b>=<i>value</i> (<b>--privkey</b>)</dt> 
<dd>Specify private key file for ssh connection.</dd> 
<dt><b>ssh_x11_forwarding</b>=<i>bool</i> (<b>--x11</b>)</dt> 
<dd>Enable x11 forwarding for ssh connection.</dd> 
<dt><b>start_with_local_pty</b> (<b>--slp</b>) (Available for Android or win32)</dt> 
<dd>Start mlterm with local pty instead of ssh connection.</dd> 
<dt><b>step_in_changing_font_size</b> (<b>-z</b>, <b>--largesmall</b>)</dt> 
<dd>Specify changing size when font size becomes larger or smaller.</dd> 
<dt><b>tabsize=</b><i>value</i> (<b>-x</b>, <b>--tw</b>)</dt> 
<dd>Specify tab width.</dd> 
<dt><b>termtype=</b><i>string</i> (<b>-y</b>, <b>--term</b>)</dt> 
<dd>Terminal type.</dd> 
<dt><b>title=</b><i>name</i> (<b>-T</b>, <b>--title</b>)</dt> 
<dd>Title name.</dd> 
<dt><b>trim_trailing_newline_in_pasting=</b><i>bool</i> (<b>--trim</b>)</dt> 
<dd>Trim new line characters at the end in pasting text.</dd> 
<dt><b>type_engine=</b><i>value</i> (<b>-*</b>, <b>--type</b>)</dt> 
<dd>Rendering engine for drawing fonts.</dd> 
<dt><b>ul_color=</b><i>value</i> (<b>--ul</b>)</dt> 
<dd>Specify the color to use to display underlined characters.</dd> 
<dt><b>underline_offset=</b><i>value</i> (<b>--ulpos</b>)</dt> 
<dd>Specify the position (offset from the baseline) of underline. The default is <b>0</b>.</dd> 
<dt><b>unicode_full_width_areas</b>=<i>value</i> (<b>--fullwidth</b>)</dt> 
<dd>Force full width regardless of EastAsianWidth.txt.</dd> 
<dt><b>unicode_half_width_areas</b>=<i>value</i> (<b>--halfwidth</b>)</dt> 
<dd>Force half width regardless of EastAsianWidth.txt.</dd> 
<dt><b>unicode_noconv_areas</b>=<i>value</i> (<b>--ucsnoconv</b>)</dt> 
<dd>Use unicode fonts partially regardless of -n option.</dd> 
<dt><b>use_aafont=</b><i>bool</i> (<b>--aafont</b>) (Available for mlterm-fb, mlterm-wl or mlterm-sdl2)</dt> 
<dd>Use ~/.mlterm/*aafont configurations with the use of fontconfig.</dd> 
<dt><b>use_auto_detect=</b><i>bool</i> (<b>--auto</b>)</dt> 
<dd>Automatically detect appropriate character encoding from the encodings specified by auto_detect_encodings option.</dd> 
<dt><b>use_alt_buffer=</b><i>bool</i> (<b>--altbuf</b>)</dt> 
<dd>Use alternate screen buffer.</dd> 
<dt><b>use_ansi_colors=</b><i>bool</i> (<b>--colors</b>)</dt> 
<dd>Recognize ANSI color change escape sequences.</dd> 
<dt><b>use_anti_alias=</b><i>bool</i> (<b>-A</b>, <b>--aa</b>)</dt> 
<dd>Use anti alias font.</dd> 
<dt><b>use_bold_font=</b><i>bool</i> (<b>--bdfont</b>)</dt> 
<dd>Use bold font for characters with the bold attribute.</dd> 
<dt><b>use_clipping=</b><i>bool</i> (<b>--clp</b>)</dt> 
<dd>Use clipping to keep from producing dots outside the text drawing area.</dd> 
<dt><b>use_combining=</b><i>bool</i> (<b>-m</b>, <b>--comb</b>)</dt> 
<dd>Enable combining characters.</dd> 
<dt><b>use_conpty=</b><i>bool</i> (<b>--conpty</b>) (Available for win32)</dt> 
<dd>Use ConPTY.</dd> 
<dt><b>use_cp932_ucs_for_xft=</b><i>bool</i> (<b>-c</b>, <b>--cp932</b>)</dt> 
<dd>Use CP932 - UCS mapping for displaying JISX0208 by Xft or cairo.</dd> 
<dt><b>use_ctl=</b><i>bool</i> (<b>-C</b>, <b>--ctl</b>)</dt> 
<dd>Enable complex text layouting on UTF8 encoding.</dd> 
<dt><b>use_dynamic_comb=</b><i>bool</i> (<b>-J</b>, <b>--dyncomb</b>)</dt> 
<dd>Enable dynamic character combining.</dd> 
<dt><b>use_italic_font=</b><i>bool</i> (<b>--itfont</b>)</dt> 
<dd>Use italic font for characters with the italic attribute.</dd> 
<dt><b>use_local_echo=</b><i>bool</i> (<b>--loecho</b>)</dt> 
<dd>Use local echo mode.</dd> 
<dt><b>use_locked_title=</b><i>bool</i> (<b>--locktitle</b>)</dt> 
<dd>Lock the title for a mlterm window. If a title is locked then OSC 0, 1 and 2 esc sequences to change it are ignored.</dd> 
<dt><b>use_login_shell=</b><i>bool</i> (<b>-L</b>, <b>--ls</b>)</dt> 
<dd>Whether to use login shell or not.</dd> 
<dt><b>use_multi_column_char=</b><i>bool</i> (<b>-Z</b>, <b>--multicol</b>)</dt> 
<dd>Process full width characters.</dd> 
<dt><b>use_ot_layout=</b><i>bool</i> (--otl)</dt> 
<dd>Whether to show substituting glyphs in open type fonts with the use of libotf or harfbuzz.</dd> 
<dt><b>use_point_size=</b><i>bool</i> (<b>--point</b>)</dt> 
<dd>Treat the value of -w option as point instead of pixel.</dd> 
<dt><b>use_mdi=</b><i>bool</i> (<b>-s</b>, <b>--mdi</b>)</dt> 
<dd>Use multiple document interface.</dd> 
<dt><b>use_transbg=</b><i>bool</i> (<b>-t</b>, <b>--transbg</b>)</dt> 
<dd>Use pseudo transparent background.</dd> 
<dt><b>use_urgent_bell=</b><i>bool</i> (<b>--urgent</b>)</dt> 
<dd>Draw the user's attention when making a bell sound in the unfocused window.</dd> 
<dt><b>use_variable_column_width=</b><i>bool</i> (<b>-V</b>, <b>--varwidth</b>)</dt> 
<dd>Use variable column width.</dd> 
<dt><b>use_vertical_cursor=</b><i>value</i> (<b>-Q</b>, <b>--vcur</b>)</dt> 
<dd>Use cursor movement for vertical writing.</dd> 
<dt><b>use_xim=</b><i>bool</i> (<b>-i</b>, <b>--xim</b>)</dt> 
<dd>Use XIM (X Input Method).</dd> 
<dt><b>vt_color_mode=</b><i>mode</i> (<b>--vtcolor</b>)</dt> 
<dd>Set vt color mode.</dd> 
<dt><b>vertical_mode=</b><i>value</i> (<b>-G</b>, <b>--vertical</b>)</dt> 
<dd>Use vertical writing.</dd> 
<dt><b>wall_picture=</b><i>path</i> (<b>-p</b>, <b>--pic</b>)</dt> 
<dd>Path for wallpaper image.</dd> 
<dt><b>word_separators=</b><i>characterlist</i> (<b>-W</b>, <b>--sep</b>)</dt> 
<dd>Delimiter characters (\xNN is also available) used for word selection.</dd> 
<dt><b>working_directory=</b><i>value</i> (<b>--working-directory</b>)</dt> 
<dd>Working directory.</dd> 
<dt><b>static_backscroll_mode=</b><i>bool</i> (<b>-6</b>, <b>--stbs</b>)</dt> 
<dd>Don't exit backscroll mode when console applications output something.</dd> 
<dt><b>vt_seq_format=</b><i>value</i> (<b>--seqfmt</b>)</dt> 
<dd>Specify the format of logging vt100 sequence.</dd> 
<dt><b>wm_role=</b><i>value</i> (<b>--role</b>)</dt> 
<dd>Specify application role. (WM_WINDOW_ROLE property)</dd>
</dl> <h3>Font Configuration Files</h3>
<p>The font configuration files &quot;<b>font</b>&quot;, &quot;<b>vfont</b>&quot;, &quot;<b>tfont</b>&quot;, &quot;<b>aafont</b>&quot;, &quot;<b>vaafont</b>&quot;, and &quot;<b>taafont</b>&quot; have the following keys.</p>

<pre><b>DEFAULT=</b><i>font</i>
<b>DEC_SPECIAL=</b><i>font</i>
<b>ISO8859_</b><i>n</i><b>=</b><i>font</i>
<b>TIS620=</b><i>font</i>
<b>ISCII_HINDI=</b><i>font</i>
<b>ISCII_MALAYALAM=</b><i>font</i>
<b>ISCII_ASSAMESE=</b><i>font</i>
<b>ISCII_BENGALI=</b><i>font</i>
<b>ISCII_GUJARATI=</b><i>font</i>
<b>ISCII_KANNADA=</b><i>font</i>
<b>ISCII_MALAYALAM=</b><i>font</i>
<b>ISCII_ORIYA=</b><i>font</i>
<b>ISCII_PUNJABI=</b><i>font</i>
<b>ISCII_TAMIL=</b><i>font</i>
<b>ISCII_TELUGU=</b><i>font</i>
<b>VISCII=</b><i>font</i>
<b>KOI8_R=</b><i>font</i>
<b>KOI8_U=</b><i>font</i>
<b>TCVN5712=</b><i>font</i>
<b>JISX0201_ROMAN=</b><i>font</i>
<b>JISX0201_KATA=</b><i>font</i>
<b>JISX0208_1978=</b><i>font</i>
<b>JISX0208_1983=</b><i>font</i>
<b>JISX0208_1990=</b><i>font</i>
<b>JISX0213_2000_1=</b><i>font</i>
<b>JISX0213_2000_2=</b><i>font</i>
<b>KSX1001_1997=</b><i>font</i>
<b>UHC=</b><i>font</i> (not used)
<b>JOHAB=</b><i>font</i> (not used)
<b>GB2312_80=</b><i>font</i>
<b>GBK=</b><i>font</i>
<b>BIG5=</b><i>font</i>
<b>HKSCS=</b><i>font</i>
<b>CNS11643_1992_</b><i>n</i><b>=</b><i>font</i>
<b>ISO10646_UCS4_1=</b><i>font</i>
<b>ISO10646_UCS4_1_FULLWIDTH=</b><i>font</i>
<b>U+XXXX-XXXX=</b><i>font</i></pre>
<p>Specify fonts for corresponding character sets. The format is different between &quot;<b>font</b>&quot;, &quot;<b>vfont</b>&quot; &quot;<b>tfont</b>&quot; files and &quot;<b>aafont</b>&quot;, &quot;<b>vaafont</b>&quot; &quot;<b>taafont</b>&quot; files.</p><p>In &quot;<b>font</b>&quot;, &quot;<b>vfont</b>&quot;, &quot;<b>tfont</b>&quot; files, &quot;<i>font</i>&quot; is specified in &quot;<i>NAME</i>:<i>PERCENT</i>&quot; format where &quot;<i>SIZE</i>&quot; is font size in pixel, and &quot;<i>NAME</i>&quot; is XLFD or alias names of X fonts. If &quot;<i>NAME</i>&quot; contains &quot;%d&quot;, it is replaced by an appropriate font size number. &quot;:<i>PERCENT</i>&quot; is multiplied by font size and decides character width of a font. If &quot;:<i>PERCENT</i>&quot; is omitted, max font width is used for it.</p>
<p>In &quot;<b>aafont</b>&quot;, &quot;<b>vaafont</b>&quot;, &quot;<b>taafont</b>&quot; files, &quot;<i>font</i>&quot; is specified in &quot;<i>FAMILY WEIGHT SLANT SIZE</i>:<i>PERCENT</i>&quot; format. &quot;:<i>PERCENT</i>&quot; is multiplied by font size and decides character width of a font. If &quot;:<i>PERCENT</i>&quot; is omitted, 'M' width is used for it.</p>
<p><b>mlfc</b> command generates ~/.mlterm/aafont automatically.</p> <dl> 
<dt><i>charset</i><b>_BOLD=</b><i>font</i></dt> 
<dd>Specify boldface fonts.</dd> 
<dt><i>charset</i><b>_ITALIC=</b><i>font</i></dt> 
<dd>Specify italic fonts.</dd> 
<dt><i>charset</i><b>_BOLD_ITALIC=</b><i>font</i></dt> 
<dd>Specify bold-italic fonts.</dd> 
<dt><i>U+XXXX-XXXX=</i><i>font</i></dt> 
<dd>Specify which fonts to use for unicode ranges except U+00-7f.</dd>
</dl> <h3>Color Configuration File</h3>
<p>The color configuration file &quot;<b>color</b>&quot; has the following key.</p>
<dl> 
<dt><i>COLORNAME</i>=<i>RGB</i></dt> 
<dd>Assign a concrete color for the name <i>COLORNAME</i>. Default colors used by mlterm are <b>black</b>, <b>red</b>, <b>green</b>, <b>yellow</b>, <b>blue</b>, <b>magenta</b>, <b>cyan</b>, and <b>white</b>. and can be overridden here. <p>For highlighted colors, a name with &quot;hl_&quot; prefix will be automatically searched. i.e. for bold red characters, &quot;hl_red&quot; is searched instead of &quot;red&quot;.</p> <p><b>17</b> - <b>230</b> and <b>232</b> - <b>255</b> in 256 colors can be also overridden.</p> <p>The format of <i>RGB</i> is either &quot;<i>RRRR</i><b>-</b><i>GGGG</i><b>-</b><i>BBBB</i>&quot; (where <i>RRRR</i>, <i>GGGG</i>, and <i>BBBB</i> are hexadecimal value from 0 to ffff), &quot;<b>#</b><i>RRGGBB</i>&quot;, &quot;<b>#</b><i>RRGGBBAA</i>&quot;, &quot;<i>rgb:RR/GG/BB</i>&quot; or &quot;<i>rgba:RR/GG/BB/AA</i>&quot;(where <i>RR</i>, <i>GG</i>, and <i>BB</i> are hexadecimal value from 00 to ff).</p> <p>If mlterm failed to parse a entry, the color will be regarded as black.</p> </dd>
</dl> <h3>XIM Configuration File</h3>
<p>The X Input Methods configuration file &quot;<b>xim</b>&quot; has the following format</p>
<p><i>XIM</i>=<i>locale</i></p>
<p>where <i>XIM</i> is XIM name and <i>locale</i> is locale name used for communication with the XIM server. For example,</p>
<pre>kinput2=ja_JP.eucJP
Ami=ko_KR.eucKR
xcin-zh_CN.GB2312=zh_CN.GB2312</pre><p>These settings are used to create list of XIMs by the GUI configurator. Though a XIM which is not listed in this file can't be selected from the list, it can be selected by specifying its name directly.</p><h3>Feature Key Configuration File</h3>
<p>The feature key configuration file &quot;<b>key</b>&quot; has the following format.</p>
<p><i>KEY</i>=<i>FEATURE</i></p>
<p>Here, the format for <i>KEY</i> is &quot;<i>(MASK</i><b>+</b><i>)KEY</i>&quot;, where <i>MASK</i> is one of <b>Control</b>, <b>Shift</b>, <b>Mod1</b>, <b>Mod2</b>, <b>Mod3</b>, <b>Mod4</b>, <b>Mod5</b>, <b>Mod</b> and <b>Alt</b>. You can specify multiple &quot;<i>MASK</i><b>+</b>&quot;s. You can search spellings of <i>KEY</i> by using <b><a href="/docs/linux/man/1-xev/">xev</a></b>(1) command or searching keysym macros from <b>/usr/X11R6/include/X11/keysymdefs.h</b> (or the equivalent file in your X11 include directory) and omit the prefix <b>XK_</b>. Double quotation marks are not needed. You can specify Button1, Button2, Button3, Button4 or Button5 as <i>KEY</i>.</p>
<p><i>FEATURE</i> is one of <b>IM_HOTKEY</b>, <b>EXT_KBD</b>, <b>OPEN_SCREEN</b>, <b>NEW_PTY</b>, <b>OPEN_PTY</b>, <b>NEXT_PTY</b>, <b>PREV_PTY</b>, <b>VSPLIT_SCREEN</b>, <b>HSPLIT_SCREEN</b>, <b>CLOSE_SCREEN</b>, <b>NEXT_SCREEN</b>, <b>PREV_SCREEN</b>, <b>HEXPAND_SCREEN</b>, <b>VEXPAND_SCREEN</b>, <b>PAGE_UP</b>, <b>SCROLL_UP</b>, <b>SCROLL_UP_TO_MARK</b>, <b>SCROLL_DOWN_TO_MARK</b>, <b>SET_MARK</b>, <b>INSERT_SELECTION</b>, <b>INSERT_CLIPBOARD</b>, <b>COPY_CLIPBOARD</b>, <b>RESET</b>, <b>COPY_MODE</b>, <b>&quot;</b><i>STRING</i><b>&quot;</b>, or <b>&quot;proto:</b><i>STRING</i><b>&quot;</b>.</p>
<dl> 
<dt><b>IM_HOTKEY</b></dt> 
<dd>Switch conversion mode of m17n library and kdb input methods. (default <b>UNUSED</b>)</dd> 
<dt><b>EXT_KBD</b></dt> 
<dd>Activate or deactivate kbd input method. (This feature was obsoleted by IM_HOTKEY)</dd> 
<dt><b>OPEN_SCREEN</b></dt> 
<dd>Open new pty in new screen (default <b>Ctrl+F1</b>).</dd> 
<dt><b>NEW_PTY</b></dt> 
<dd>Same as OPEN_SCREEN (obsoleted).</dd> 
<dt><b>OPEN_PTY</b></dt> 
<dd>Open new pty in current screen (default <b>Ctrl+F2</b>).</dd> 
<dt><b>NEXT_PTY</b></dt> 
<dd>Switch to a next free pty (default <b>Ctrl+F3</b>).</dd> 
<dt><b>PREV_PTY</b></dt> 
<dd>Switch to a previous free pty (default <b>Ctrl+F4</b>).</dd> 
<dt><b>HSPLIT_SCREEN</b></dt> 
<dd>Open new pty in horizontally split screen (default <b>Shift+F1</b>). (If mlterm -v outputs &quot;no-split&quot;, this shortcut key is unavailable.)</dd> 
<dt><b>VSPLIT_SCREEN</b></dt> 
<dd>Open new pty in vertically split screen (default <b>Shift+F2</b>). (If mlterm -v outputs &quot;no-split&quot;, this shortcut key is unavailable.)</dd> 
<dt><b>NEXT_SCREEN</b></dt> 
<dd>Switch to a next unfocused screen (default <b>Shift+F3</b>).</dd> 
<dt><b>PREV_SCREEN</b></dt> 
<dd>Switch to a previous unfocused screen (default <b>Shift+F4</b>).</dd> 
<dt><b>CLOSE_SCREEN</b></dt> 
<dd>Close current screen (default <b>Shift+F5</b>).</dd> 
<dt><b>HEXPAND_SCREEN</b></dt> 
<dd>Expand current screen horizontally (default <b>Shift+F6</b>). (If mlterm -v outputs &quot;no-split&quot;, this shortcut key is unavailable.)</dd> 
<dt><b>VEXPAND_SCREEN</b></dt> 
<dd>Expand current screen vertically (default <b>Shift+F7</b>). (If mlterm -v outputs &quot;no-split&quot;, this shortcut key is unavailable.)</dd> 
<dt><b>PAGE_UP</b></dt> 
<dd>Start backscroll mode and scroll up one page (default <b>Shift+Prior</b>).</dd> 
<dt><b>SCROLL_UP</b></dt> 
<dd>Start backscroll mode and scroll up by one line (default <b>Shift+Up</b>).</dd> 
<dt><b>SCROLL_UP_TO_MARK</b></dt> 
<dd>Start backscroll mode and scroll up to the next marked line (default <b>Control+Shift+Up</b>).</dd> 
<dt><b>SCROLL_DOWN_TO_MARK</b></dt> 
<dd>Scroll down to the next marked line (default <b>Control+Shift+Down</b>).</dd> 
<dt><b>SET_MARK</b></dt> 
<dd>Set mark to the current line (default <b>Control+Shift+m</b>).</dd> 
<dt><b>INSERT_SELECTION</b></dt> 
<dd>Insert selection (default <b>Shift+Insert</b>).</dd> 
<dt><b>INSERT_CLIPBOARD</b></dt> 
<dd>Insert clipboard (default <b>Shift+Control+v</b>).</dd> 
<dt><b>COPY_CLIPBOARD</b></dt> 
<dd>Copy selected text to clipboard (default <b>Shift+Control+c</b>).</dd> 
<dt><b>RESET</b></dt> 
<dd>Reset terminal (default <b>Pause</b>).</dd> 
<dt><b>COPY_MODE</b></dt> 
<dd>Enter copy mode which enables you to select and copy region by keyboard (default <b>Control+Shift+Return</b>).</dd> 
<dt><b>&quot;</b><i>STRING</i><b>&quot;</b></dt> 
<dd>The specified string is issued when the <i>KEY</i> key is pressed. Double quotation marks are required around the <i>STRING</i>. Note that you cannot control the status of mlterm by sending terminal control codes such as <b>&quot;\x1b]5379;encoding=utf8\x0a&quot;</b> because the code sequence will be caught by your shell (or something running on it). To deliver control sequences to mlterm directly, use <b>&quot;proto:</b><i>STRING</i><b>&quot;</b> instead.</dd> 
<dt><b>&quot;proto:</b><i>STRING</i><b>&quot;</b></dt> 
<dd>The specified string is assumed to <b>mlterm</b>'s original control sequence. A list of sequences should be found in <b>doc/en/PROTOCOL</b>. For example, <b>&quot;proto:encoding=utf8&quot;</b> means changing the current character encoding to UTF-8. If you want to show issued <i>STRING</i> in the screen in pressing shortcut keys, prepend <b>&quot;(echo)&quot;</b> to <i>STRING</i>. For example, <b>&quot;proto:(echo)encoding=utf8&quot;</b> shows &quot;Config: encoding=utf8&quot;.</dd> 
<dt><b>&quot;exesel:</b><i>STRING</i><b>&quot;</b></dt> 
<dd>The specified string is assumed to a command to be executed with selected strings as arguments. &quot;%s&quot; in a command string is replaced by selected strings. For example, <b>&quot;exesel:mlclient -e w3m&quot;</b> means executing &quot;mlclient -e w3m [selected text]&quot;.</dd> 
<dt><b>&quot;menu:</b><i>STRING</i><b>&quot;</b></dt> 
<dd>The specified string is assumed to a configuration program to be executed. For example, <b>&quot;menu:mlterm-menu&quot;</b> means executing mlterm-menu.</dd>
</dl> <h3>Terminal Behavior Configuration File</h3>
<p>This configuration file determines the behaviors of <b>mlterm</b> that should match the definition of terminfo and termcap. In principle, this file should not be edited and, instead, you should choose a proper value for <b>TERM</b> variable (i.e., proper terminfo/termcap definition) which meets <b>mlterm</b>'s behavior. (Since <b>mlterm</b>' can behave as a xterm/kterm to some extent, <b>TERM=kterm</b> / <b>TERM=xterm</b> should give acceptable results.) However, sometimes you may not want to edit your terminfo and termcap. Your software may don't understand terminfo nor termcap, or your terminfo/termcap entry is shared by several terminal emulators and changing it will break other terminals. In such cases, you can configure <b>mlterm</b> so that it works well on existing terminfo/termcap definitions on your systems. This is also useful for distributors of operating systems (like Debian) with strict policy of terminal emulators' behaviors.</p>
<p>You can define the behaviors of <b>mlterm</b> for each value of <b>TERM</b> variable, so that you don't need to edit <b>termcap</b> file each time you login into other systems and use different value of <b>TERM</b> variable by <b>-y</b> option. You can also specify the default behavior when <b>TERM</b> variable is different from all of specified TERM names in the <b>termcap</b> file.</p>
<p>The grammar of this configuration file is resemble to the grammar of termcap entries. First, one or more name(s) of TERM is written. Multiple names are connected with vertical line character '|'. Special name '*' is for default. Then colon ':' comes, and keys are written separated by colons. Configuration(s) for other TERM will follow after new line.</p>
<p>Followings are available keys for each TERM value.</p>
<dl> 
<dt><b>kD=</b><i>sequence</i></dt> 
<dd>Specify sequence to be outputted when Delete key is pushed (default <b>\E[3~</b>).</dd> 
<dt><b>kb=</b><i>sequence</i></dt> 
<dd>Specify sequence to be outputted when BackSpace key is pushed (default <b>^H</b>).</dd> 
<dt><b>kh=</b><i>sequence</i></dt> 
<dd>Specify sequence to be outputted when HOME key is pushed in application cursor key mode. (default <b>\EOH</b>).</dd> 
<dt><b>@7=</b><i>sequence</i></dt> 
<dd>Specify sequence to be outputted when END key is pushed in application cursor key mode. (default <b>\EOF</b>).</dd> 
<dt><b>k1=</b><i>sequence</i></dt> 
<dd>Specify sequence to be outputted when F1 key is pushed (default <b>\EOP</b>).</dd> 
<dt><b>k2=</b><i>sequence</i></dt> 
<dd>Specify sequence to be outputted when F2 key is pushed (default <b>\EOQ</b>).</dd> 
<dt><b>k3=</b><i>sequence</i></dt> 
<dd>Specify sequence to be outputted when F3 key is pushed (default <b>\EOR</b>).</dd> 
<dt><b>k4=</b><i>sequence</i></dt> 
<dd>Specify sequence to be outputted when F4 key is pushed (default <b>\EOS</b>).</dd> 
<dt><b>k5=</b><i>sequence</i></dt> 
<dd>Specify sequence to be outputted when F5 key is pushed (default <b>\E[15~</b>).</dd> 
<dt><b>ut</b></dt> 
<dd>Specify the way how the screen is erased by control codes. If <b>ut</b> is written in the <b>termcap</b> file, charcells are painted by the current background color when erased; otherwise the charcells are painted by the initial background color. Default is non-<b>ut</b> behavior.</dd>
</dl>
<p>The following special characters can be used to specify <i>sequence</i> in keys of <b>kD</b>/<b>kb</b>/<b>kh</b>/<b>@7</b>.</p>
<dl> 
<dt><b>\E</b></dt> 
<dd>ESC code (0x1b).</dd> 
<dt><b>^?</b></dt> 
<dd>DEL code (0x7f).</dd> 
<dt><b>^A</b>, <b>^B</b>,...</dt> 
<dd>Corresponding control code (0x01 - 0x1a).</dd>
</dl> <h3>Menu Configuration File</h3>
<p>This configuration file defines the menu displayed by the configurable menu displayer <b>mlterm-menu</b>. See <b>CONFIGURABLE MENU</b> section for detail.</p> <h2>SEE ALSO</h2>
<p>Manual pages of <b>mlclient</b>(1), <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7), <b><a href="/docs/linux/man/7-charsets/">charsets</a></b>(7), <b><a href="/docs/linux/man/7-utf-8/">UTF-8</a></b>(7), and <b><a href="/docs/linux/man/7-x/">X</a></b>(7).</p>
<p><b>PROTOCOL</b> (https://github.com/arakiken/mlterm/blob/master/doc/en/PROTOCOL) for mlterm's original control escape sequences which enable you to change configurations dynamically.</p>
<p>e.g.) echo -en &quot;\x1b]5379;encoding=eucjp\x07&quot;</p>
<p><b>README.android</b> (https://github.com/arakiken/mlterm/blob/master/doc/en/README.android) for mlterm on Android.</p>
<p><b>README.beos</b> (https://github.com/arakiken/mlterm/blob/master/doc/en/README.beos) for mlterm on BeOS (Haiku).</p>
<p><b>README.brltty</b> (https://github.com/arakiken/mlterm/blob/master/doc/en/README.brltty) for accessibility with the use of brlapi. (https://brl.thefreecat.org).</p>
<p><b>README.cocoa</b> (https://github.com/arakiken/mlterm/blob/master/doc/en/README.cocoa) for mlterm on MacOSX/Cocoa.</p>
<p><b>README.cocoatouch</b> (https://github.com/arakiken/mlterm/blob/master/doc/en/README.cocoatouch) for mlterm on iOS/Cocoa Touch.</p>
<p><b>README.console</b> (https://github.com/arakiken/mlterm/blob/master/doc/en/README.console) for mlterm on Console.</p>
<p><b>README.fb</b> (https://github.com/arakiken/mlterm/blob/master/doc/en/README.fb) for mlterm on framebuffer.</p>
<p><b>README.indic</b> (https://github.com/arakiken/mlterm/blob/master/doc/en/README.indic) for indic scripts.</p>
<p><b>README.sb</b> (https://github.com/arakiken/mlterm/blob/master/doc/en/README.sb) for development of scrollbar library.</p>
<p><b>README.sdl2</b> (https://github.com/arakiken/mlterm/blob/master/doc/en/README.sdl2) for mlterm on SDL2.</p>
<p><b>README.ssh</b> (https://github.com/arakiken/mlterm/blob/master/doc/en/README.ssh) for ssh connection with the use of libssh2 (https://www.libssh2.org).</p>
<p><b>README.wayland</b> (https://github.com/arakiken/mlterm/blob/master/doc/en/README.wayland) for mlterm on Wayland.</p>
<p><b>README.win32</b> (https://github.com/arakiken/mlterm/blob/master/doc/en/README.win32) for mlterm on Win32 GDI.</p>
<p>Mapping tables between Unicode and local character sets (and encodings) are found at Unicode Consortium web site (https://www.unicode.org/Public/MAPPINGS/). Note that mapping tables for East Asian character sets and encodings are moved to OBSOLETE/EASTASIA directory of the site since August 2001.</p>
<p>For BIG5 and BIG5HKSCS encodings, mapping tables for Unicode is taken from ftp://xcin.linux.org.tw/pub/xcin/i18n/charset/.</p>
<p><b>Unicode Standard Annex (UAX) #11 East Asian Width</b>, which explains East Asian Width properties, and <b>EastAsianWidth.txt</b>, which defines EastAsianAmbiguous characters in Unicode, are supplied by Unicode Consortium (https://www.unicode.org).</p> <h2>FILES</h2>
<dl> 
<dt>&quot;<i>main</i>&quot;, &quot;<i>font</i>&quot;, &quot;<i>vfont</i>&quot;, &quot;<i>tfont</i>&quot;, &quot;<i>aafont</i>&quot;, &quot;<i>vaafont</i>&quot;, &quot;<i>taafont</i>&quot;, &quot;<i>color</i>&quot;, &quot;<i>key</i>&quot;, &quot;<i>termcap</i>&quot;, &quot;<i>xim</i>&quot;, and &quot;<i>menu</i>&quot;</dt> 
<dd>Configuration files.</dd>
</dl> <h2>CONTACT</h2>
<p>Subscribe mlterm-dev-en ML (https://lists.sourceforge.net/lists/listinfo/mlterm-dev-en).</p>
<p>Attach ~/.mlterm/msg.log, backtrace log and related files to your report if at all possible.</p>
