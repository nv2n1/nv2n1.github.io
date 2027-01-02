---
title: "hime-setup(1)"
name: "hime-setup"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hime-setup/"
description: "hime-setup – configuration tools of hime"
---

<p>hime-setup – configuration tools of hime</p> <h2>SYNOPSIS</h2>
<pre><code>hime-setup</code></pre><h2>DESCRIPTION</h2>
<p><b>hime-setup</b> is the default configuration tool of hime. Another configuring method is writing conffiles in $HOME/.config/hime/config. See CONFFILES section for further information.</p> <h2>CONFFILES</h2>
<p>Those conffiles below will be created automatically by hime-setup, except hime-bell-volume and hime-sound-play-overlap.</p>
<p>If you want to write conffiles by yourself, please make sure you have the config directory:</p>
<p> <br/> mkdir -p $HOME/.config/hime/config</p>
<p>After that, you may try:</p>
<p> <br/> echo zo &gt; $HOME/.config/hime/config/phonetic-keyboard</p>
<p>Thus you make a <b>phonetic-keyboard</b> file with its content <b>zo</b>, which means you select the standard style with 1234 selection method.</p>
<p>All available conffiles are listed, and default options are showed <b>bold</b>.</p>
<dl> 
<dt><b>$HOME/.config/hime/config/default-input-method</b> <i>number</i></dt> 
<dd>Default input method when hime is called.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> 1 Chanjei input method, version 3 <br/> 2 Chanjei input method, version 5 <br/> 3 Bopomofo input method <br/> 4 Symbols virtual keyboard <br/> 5 Pinyin input method <br/> <b>6 Tsin intelligent Bopomofo input method</b> <br/> 7 Dayi input method <br/> 8 Array input method, 30 keys version <br/> 9 Boshiamy input method, aka Liu's input method <br/> 10 Direct input for UTF-32 (U+) or Big-5 characters <br/> 11 Simple Chanjei input method <br/> 12 Japanese anthy input method <br/> 13 Greek letters input method <br/> 14 Latin letters input method <br/> 15 Jyutping input method</p>
<dl> 
<dt><b>$HOME/.config/hime/config/hime-bell-volume</b> <i>number</i></dt> 
<dd>Volume of bell ring, between -100 to 100. Default is <b>-97</b>.</dd> 
<dt><b>$HOME/.config/hime/config/hime-capslock-lower</b> <i>boolean</i></dt> 
<dd>Input lower-case letters when Caps Lock key is ON.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> <b>1 ON</b> <br/> 0 OFF</p>
<dl> 
<dt><b>$HOME/.config/hime/config/hime-eng-phrase-enabled</b> <i>boolean</i></dt> 
<dd>Enable Alt-Shift phrases in alphabet-numeric mode.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> <b>1 ON</b> <br/> 0 OFF</p>
<dl> 
<dt><b>$HOME/.config/hime/config/hime-font-name</b> <i>string</i></dt> 
<dd>Default font.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> <b>sans Sans-serif</b> <br/> serif Serif</p>
<dl> 
<dt><b>$HOME/.config/hime/config/hime-font-size</b> <i>number</i></dt> 
<dd>Font size of character-selection area. Default is <b>16</b>.</dd> 
<dt><b>$HOME/.config/hime/config/hime-font-size-gtab-in</b> <i>number</i></dt> 
<dd>Font size of key codes input area in gtab input methods (Chanjei IM, Array IM, etc.). Default is <b>10</b>.</dd> 
<dt><b>$HOME/.config/hime/config/hime-font-size-pho-near</b> <i>number</i></dt> 
<dd>Font size of similar-phonetic character selection in Tsin IM. Default is <b>14</b>.</dd> 
<dt><b>$HOME/.config/hime/config/hime-font-size-symbol</b> <i>number</i></dt> 
<dd>Font size of symbol-selection window. Default is <b>12</b>.</dd> 
<dt><b>$HOME/.config/hime/config/hime-font-size-tsin-pho-in</b> <i>number</i></dt> 
<dd>Font size of phonetic input area in Bopomofo and Tsin IM. Default is <b>10</b>.</dd> 
<dt><b>$HOME/.config/hime/config/hime-font-size-tsin-presel</b> <i>number</i></dt> 
<dd>Font size of phrase pre-selection window in Tsin IM. Default is <b>16</b>.</dd> 
<dt><b>$HOME/.config/hime/config/hime-im-toggle-keys</b> <i>number</i></dt> 
<dd>Toggle Key for IM window ON/OFF.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> <b>0 Control-Space</b> <br/> 1 Shift-Space <br/> 2 Alt-Space <br/> 3 Windows-Space</p>
<dl> 
<dt><b>$HOME/.config/hime/config/hime-init-im-enabled</b> <i>boolean</i></dt> 
<dd>Enable input method mode without pressing toggle keys. This option is not available in XIM mode.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> 1 ON <br/> <b>0 OFF</b></p>
<dl> 
<dt><b>$HOME/.config/hime/config/hime-inner-frame</b> <i>boolean</i></dt> 
<dd>Show frame border in hime window.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> 1 ON <br/> <b>0 OFF</b></p>
<dl> 
<dt><b>$HOME/.config/hime/config/hime-input-style</b> <i>number</i></dt> 
<dd>Window style of hime.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> <b>1 OverTheSpot (Follow the cursor)</b> <br/> 2 Root (Fixed index window)</p>
<dl> 
<dt><b>$HOME/.config/hime/config/hime-pop-up-win</b> <i>boolean</i></dt> 
<dd>Dynamic pop up window.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> <b>1 ON</b> <br/> 0 OFF</p>
<dl> 
<dt><b>$HOME/.config/hime/config/hime-remote-client</b> <i>boolean</i></dt> 
<dd>Use hime in remote applications.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> 1 ON <br/> <b>0 OFF</b></p>
<dl> 
<dt><b>$HOME/.config/hime/config/hime-root-x</b> <i>number</i></dt> 
<dd>Window position in X-axis when window style is Root (Fixed index window). Default is <b>1600</b>.</dd> 
<dt><b>$HOME/.config/hime/config/hime-root-y</b> <i>number</i></dt> 
<dd>Window position in Y-axis when window style is Root (Fixed index window). Default is <b>1200</b>.</dd> 
<dt><b>$HOME/.config/hime/config/hime-sel-key-color</b> <i>hex</i></dt> 
<dd>Color of selection Key.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> #FF0000 Red <br/> #00FF00 Green <br/> <b>#0000FF Blue</b> <br/> #FFFF00 Yellow <br/> #FF00FF Magenta <br/> #00FFFF Cyan</p>
<dl> 
<dt><b>$HOME/.config/hime/config/hime-shift-space-eng-full</b> <i>boolean</i></dt> 
<dd>Toggle to double-wide English character mode with Shift-Space.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> <b>1 ON</b> <br/> 0 OFF</p>
<dl> 
<dt><b>$HOME/.config/hime/config/hime-sound-play-overlap</b> <i>boolean</i></dt> 
<dd>Play all sound when text-to-speech is enabled.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> 1 ON <br/> <b>0 OFF</b></p>
<dl> 
<dt><b>$HOME/.config/hime/config/hime-status-tray</b> <i>boolean</i></dt> 
<dd>Show hime status in system tray.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> <b>1 ON</b> <br/> 0 OFF</p>
<dl> 
<dt><b>$HOME/.config/hime/config/hime-win-color-bg</b> <i>hex</i></dt> 
<dd>Background color of hime window. Default is <b>#005BFF</b>.</dd> 
<dt><b>$HOME/.config/hime/config/hime-win-color-fg</b> <i>hex</i></dt> 
<dd>Foreground color of hime window.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> #FF0000 Red <br/> #00FF00 Green <br/> #0000FF Blue <br/> #FFFF00 Yellow <br/> #FF00FF Magenta <br/> <b>#FFFFFF White</b></p>
<dl> 
<dt><b>$HOME/.config/hime/config/hime-win-color-use</b> <i>boolean</i></dt> 
<dd>Customized colors in hime window.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> 1 ON <br/> <b>0 OFF</b></p>
<dl> 
<dt><b>$HOME/.config/hime/config/hime-win-sym-click-close</b> <i>boolean</i></dt> 
<dd>Close symbol-selection window after choosing a symbol.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> <b>1 ON</b> <br/> 0 OFF</p>
<dl> 
<dt><b>$HOME/.config/hime/config/gtab-auto-select-by_phrase</b> <i>number</i></dt> 
<dd>Auto-select according to Tsin phrase database in gtab input methods.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> <b>0 Auto-selected by definition in .gtab file.</b> <br/> 1 ON <br/> 2 OFF</p>
<dl> 
<dt><b>$HOME/.config/hime/config/gtab-disp-im-name</b> <i>boolean</i></dt> 
<dd>Display input method name in gtab input methods.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> <b>1 ON</b> <br/> 0 OFF</p>
<dl> 
<dt><b>$HOME/.config/hime/config/gtab-disp-key-codes</b> <i>boolean</i></dt> 
<dd>Show all possible key codes of character in gtab input methods.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> <b>1 ON</b> <br/> 0 OFF</p>
<dl> 
<dt><b>$HOME/.config/hime/config/gtab-disp-partial-match</b> <i>number</i></dt> 
<dd>Display partial matched characters in gtab input methods.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> 0 Auto-selected by definition in .gtab file. <br/> 1 ON <br/> <b>2 OFF</b></p>
<dl> 
<dt><b>$HOME/.config/hime/config/gtab-dup-select-bell</b> <i>boolean</i></dt> 
<dd>Bell ring when multiple selections are available in gtab input methods.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> 1 ON <br/> <b>0 OFF</b></p>
<dl> 
<dt><b>$HOME/.config/hime/config/gtab-hide-row2</b> <i>boolean</i></dt> 
<dd>Hide second row of window in gtab input methods.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> 1 ON <br/> <b>0 OFF</b></p>
<dl> 
<dt><b>$HOME/.config/hime/config/gtab-in-row1</b> <i>boolean</i></dt> 
<dd>Show key codes in first row of window in gtab input methods.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> 1 ON <br/> <b>0 OFF</b></p>
<dl> 
<dt><b>$HOME/.config/hime/config/gtab-invalid-key-in</b> <i>boolean</i></dt> 
<dd>Clear key codes input area when invalid key and Space key are pressed.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> <b>1 ON</b> <br/> 0 OFF</p>
<dl> 
<dt><b>$HOME/.config/hime/config/gtab-pho-query</b> <i>boolean</i></dt> 
<dd>Use ` to query same pronunciation characters. For gtab input methods.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> <b>1 ON</b> <br/> 0 OFF</p>
<dl> 
<dt><b>$HOME/.config/hime/config/gtab-phrase-pre-select</b> <i>boolean</i></dt> 
<dd>Show candidate phrases before pressing endkey (Space key). For gtab input methods.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> <b>1 ON</b> <br/> 0 OFF</p>
<dl> 
<dt><b>$HOME/.config/hime/config/gtab-pre-select</b> <i>number</i></dt> 
<dd>Show candidate characters before pressing endkey (Space key). For gtab input methods.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> 0 Auto-selected by definition in .gtab file. <br/> <b>1 ON</b> <br/> 2 OFF</p>
<dl> 
<dt><b>$HOME/.config/hime/config/gtab-press-full-auto-send</b> <i>number</i></dt> 
<dd>Auto-send character when key codes input area is filled in gtab input methods.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> 0 Auto-selected by definition in .gtab file. <br/> 1 ON <br/> <b>2 OFF</b></p>
<dl> 
<dt><b>$HOME/.config/hime/config/gtab-que-wild-card</b> <i>boolean</i></dt> 
<dd>Use ? as wildcard. For gtab input methods.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> 1 ON <br/> <b>0 OFF</b></p>
<dl> 
<dt><b>$HOME/.config/hime/config/gtab-que-wild-card-asterisk</b> <i>boolean</i></dt> 
<dd>Use * as wildcard. For gtab input methods.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> <b>1 ON</b> <br/> 0 OFF</p>
<dl> 
<dt><b>$HOME/.config/hime/config/gtab-shift-phrase-key</b> <i>boolean</i></dt> 
<dd>Use single Shift key to input Alt-Shift phrases in gtab input methods.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> 1 ON <br/> <b>0 OFF</b></p>
<dl> 
<dt><b>$HOME/.config/hime/config/gtab-space-auto-first</b> <i>number</i></dt> 
<dd>Function of Space Key in gtab input methods.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> <b>0 Auto-selected by definition in .gtab file.</b> <br/> 1 Send first character in Boshiamy input method. <br/> 2 Send first character in character-selection area. <br/> 4 Does not send first character. (For Array input method.)</p>
<dl> 
<dt><b>$HOME/.config/hime/config/gtab-unique-auto-send</b> <i>number</i></dt> 
<dd>Auto send characters when there is only one choice in gtab input methods.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> 0 Auto-selected by definition in .gtab file. <br/> 1 ON <br/> <b>2 OFF</b></p>
<dl> 
<dt><b>$HOME/.config/hime/config/gtab-vertical-select</b> <i>number</i></dt> 
<dd>Vertical selection window in gtab input methods.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> 0 Auto-selected by definition in .gtab file. <br/> 1 ON <br/> <b>2 OFF</b></p>
<dl> 
<dt><b>$HOME/.config/hime/config/pho-hide-row2</b> <i>boolean</i></dt> 
<dd>Hide second row of window in Bopomofo and Tsin IM.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> 1 ON <br/> <b>0 OFF</b></p>
<dl> 
<dt><b>$HOME/.config/hime/config/pho-in-row1</b> <i>boolean</i></dt> 
<dd>Show key codes in first row of window in Bopomofo IM.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> <b>1 ON</b> <br/> 0 OFF</p>
<dl> 
<dt><b>$HOME/.config/hime/config/phonetic-char-dynamic-sequence</b> <i>boolean</i></dt> 
<dd>Dynamic character sequence adjustment in Bopomofo and Tsin IM.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> <b>1 ON</b> <br/> 0 OFF</p>
<dl> 
<dt><b>$HOME/.config/hime/config/phonetic-huge-tab</b> <i>boolean</i></dt> 
<dd>Input all Traditional Chinese, Simplified Chinese, and Japanese characters provided by pho-huge.tab in Bopomofo and Tsin IM.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> 1 ON <br/> <b>0 OFF</b></p>
<dl> 
<dt><b>$HOME/.config/hime/config/phonetic-keyboard</b> <i>string</i></dt> 
<dd>Key codes arrangement style in Bopomofo, Tsin, and Japanese anthy IM.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> zo Standard style with 1234 selection method <br/> <b>zo-asdf Standard style with asdf selection method</b> <br/> et Eten style with 1234 selection method <br/> et-asdf Eten style with asdf selection method <br/> et26 Eten 26 keys style with 1234 selection method <br/> et26-asdf Eten 26 keys style with asdf selection method <br/> hsu Mr. Hsu's style (Kuo-Yin IM, Natural Bopomofo IM) <br/> pinyin Phonetic Pinyin style with 1234 selection method <br/> pinyin-asdf Phonetic Pinyin style with asdf selection method <br/> dvorak Dvorak style <br/> ibm IBM style <br/> mitac Mitac style</p>
<dl> 
<dt><b>$HOME/.config/hime/config/phonetic-speak</b> <i>boolean</i></dt> 
<dd>Enable text-to-speech. You have to install speech data for this feature.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> 1 ON <br/> <b>0 OFF</b></p>
<dl> 
<dt><b>$HOME/.config/hime/config/phonetic-speak-sel</b> <i>string</i></dt> 
<dd>Speech data filename for text-to-speech.</dd> 
<dt><b>$HOME/.config/hime/config/tsin-buffer-editing-mode</b> <i>boolean</i></dt> 
<dd>VI-like editing mode in Tsin IM.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> 1 ON <br/> <b>0 OFF</b></p>
<dl> 
<dt><b>$HOME/.config/hime/config/tsin-buffer-size</b> <i>number</i></dt> 
<dd>Size of buffer (editing area) in Tsin IM. Default is <b>40</b>.</dd> 
<dt><b>$HOME/.config/hime/config/tsin-chinese-english-toggle_key</b> <i>number</i></dt> 
<dd>Toggle key for Chinese/English mode in Tsin IM.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> <b>1 Caps Lock key</b> <br/> 2 Tab key <br/> 4 Shift key (Not available in XIM mode). <br/> 8 Left Shift key (Not available in XIM mode). <br/> 16 Right Shift key (Not available in XIM mode).</p>
<dl> 
<dt><b>$HOME/.config/hime/config/tsin-cursor-color</b> <i>hex</i></dt> 
<dd>Color of cursor in Tsin IM.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> #FF0000 Red <br/> #00FF00 Green <br/> <b>#0000FF Blue</b> <br/> #FFFF00 Yellow <br/> #FF00FF Magenta <br/> #00FFFF Cyan</p>
<dl> 
<dt><b>$HOME/.config/hime/config/tsin-phrase-line-color</b> <i>hex</i></dt> 
<dd>Color of phrase-underline in Tsin IM. Default is <b>#0000FF</b>.</dd> 
<dt><b>$HOME/.config/hime/config/tsin-phrase-pre-select</b> <i>boolean</i></dt> 
<dd>Show phrase pre-selection window in Tsin IM.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> <b>1 ON</b> <br/> 0 OFF</p>
<dl> 
<dt><b>$HOME/.config/hime/config/tsin-space-opt</b> <i>number</i></dt> 
<dd>Function of Space key in Tsin IM.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> <b>1 Select other same phonetic characters.</b> <br/> 2 Send space to buffer of Tsin IM.</p>
<dl> 
<dt><b>$HOME/.config/hime/config/tsin-tab-phrase-end</b> <i>boolean</i></dt> 
<dd>Use Escape key or Tab key to stop phrase-auto-selection in Tsin IM.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> 1 ON <br/> <b>0 OFF</b></p>
<dl> 
<dt><b>$HOME/.config/hime/config/tsin-tail-select-key</b> <i>boolean</i></dt> 
<dd>Show selection keys follows choices in Tsin IM.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> 1 ON <br/> <b>0 OFF</b></p>
<dl> 
<dt><b>$HOME/.config/hime/config/tsin-tone-char-input</b> <i>boolean</i></dt> 
<dd>Input tone sympols of Bopomofo in Tsin IM.</dd>
</dl>
<p>OPTIONS MEANINGS <br/> 1 ON <br/> <b>0 OFF</b></p> <h2>SEE ALSO</h2>
<p><b>hime</b>(1)</p>
