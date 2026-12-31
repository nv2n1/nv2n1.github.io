---
title: "console-setup(5)"
name: "console-setup"
section: "5"
letter: "c"
url: "/docs/linux/man/5-console-setup/"
description: "console-setup – configuration file for setupcon"
---

<p>console-setup – configuration file for setupcon</p> <h2>DESCRIPTION</h2>
<p>The file <b>console-setup</b> specifies the encoding and the font to be used by <b><a href="/docs/linux/man/1-setupcon/">setupcon</a></b>(1) in order to setup the console. It can be used also to specify the keyboard layout but it is not recommended to do so, use <b><a href="/docs/linux/man/5-keyboard/">keyboard</a></b>(5) instead.</p>
<p>The font specification consists of three parameters - codeset, font face and font size. The codeset specifies what characters will be supported by the font. There isn't one-to-one correspondence between codeset and encoding, for example the codeset <b>Lat15</b> is suitable for ISO 8859-1, ISO 8859-9 and ISO 8859-15. The codesets are two kinds - small and big. Only small codesets are supported on FreeBSD.</p>
<p>The font face determines the general look of the font. Each font face is available in certain possible sizes. On FreeBSD only <b>8x16</b>, <b>8x14</b> and <b>8x8</b> are valid sizes. On Linux if framebuffer is not used or <b>consolechars</b>(1) is installed instead of <b>setfont</b>(1), then the permitted sizes have the form 8x<i>NUMBER</i>.</p>

<p>The console driver of FreeBSD permits fonts in different sizes to be simultaneously loaded. Which one of them will be actually used depends on the current video mode. Therefore, on this platform the font size specification will be ignored and <b><a href="/docs/linux/man/1-setupcon/">setupcon</a></b>(1) will load the selected font face in all available sizes.</p>
<p>The file <b>console-setup</b> consists of variable settings in <small>POSIX</small> format:</p>
<dl> 
 
<dd><i>VARIABLE</i>='<i>VALUE</i>'</dd>
</dl>
<p>Only one assignment is allowed per line. Comments (starting with '#') are also allowed.</p>
 <h2>OPTIONS</h2>
<p>The following variables can be set.</p>

<dl> 
<dt><b>ACTIVE_CONSOLES</b></dt> 
<dd>Specifies the device files in <i>/dev</i> of the virtual terminals to be configured. File name wild-cards (<b>*</b>, <b>?</b>) are allowed. On Linux usually you can set this to <b>/dev/tty[1-6]</b> and on FreeBSD a sensible value is <b>/dev/ttyv[0-8]</b>. You can assign to this variable also the special value <b>guess</b>. It will cause <b><a href="/docs/linux/man/1-setupcon/">setupcon</a></b>(1) to attempt to guess the active virtual consoles by looking in configuration files such as <i>/etc/inittab</i> and <i>/etc/ttys</i>. This guessing is not always reliable.  </dd> 
<dt><b>CHARMAP</b></dt> 
<dd>Specifies the desired encoding on the console. Valid values are: <b>UTF-8</b>, <b>ARMSCII-8</b>, <b>CP1251</b>, <b>CP1255</b>, <b>CP1256</b>, <b>GEORGIAN-ACADEMY</b>, <b>GEORGIAN-PS</b>, <b>IBM1133</b>, <b>ISIRI-3342</b>, <b>ISO-8859-1</b>, <b>ISO-8859-2</b>, <b>ISO-8859-3</b>, <b>ISO-8859-4</b>, <b>ISO-8859-5</b>, <b>ISO-8859-6</b>, <b>ISO-8859-7</b>, <b>ISO-8859-8</b>, <b>ISO-8859-9</b>, <b>ISO-8859-10</b>, <b>ISO-8859-11</b>, <b>ISO-8859-13</b>, <b>ISO-8859-14</b>, <b>ISO-8859-15</b>, <b>ISO-8859-16</b>, <b>KOI8-R</b>, <b>KOI8-U</b>, <b>TIS-620</b> and <b>VISCII</b>. The special value <b>guess</b> is also recognized in which case the system command <b><a href="/docs/linux/man/1-locale/">locale</a></b>(1) will be used to guess the desired encoding (currently this works reliably only with <small>GNU</small> libc).  </dd> 
<dt><b>CODESET</b></dt> 
<dd>In most cases the special value <b>guess</b> can be used here in which case a suitable codeset will be guessed. The codeset determines which symbols are supported by the font. Valid small codesets are: <b>Armenian</b>, <b>CyrAsia</b>, <b>CyrKoi</b>, <b>CyrSlav</b>, <b>Georgian</b>, <b>Greek</b>, <b>Hebrew</b>, <b>Lao</b>, <b>Lat15</b>, <b>Lat2</b>, <b>Lat38</b>, <b>Lat7</b> and <b>Thai</b>. Valid big codesets are: <b>Arabic</b>, <b>Ethiopian</b>, <b>Uni1</b>, <b>Uni2</b>, <b>Uni3</b> and <b>Vietnamese</b>. Only small codesets can be used on FreeBSD. See below the section entitled “CODESETS” for detailed description of each of these codesets.  </dd> 
<dt><b>FONTFACE</b> and <b>FONTSIZE</b></dt> 
<dd>Valid font faces are: <b>VGA</b> (sizes <b>8x8</b>, <b>8x14</b>, <b>8x16</b>, <b>16x28</b> and <b>16x32</b>), <b>Terminus</b> (sizes <b>6x12</b>, <b>8x14</b>, <b>8x16</b>, <b>10x20</b>, <b>12x24</b>, <b>14x28</b> and <b>16x32</b>), <b>TerminusBold</b> (sizes <b>8x14</b>, <b>8x16</b>, <b>10x20</b>, <b>12x24</b>, <b>14x28</b> and <b>16x32</b>), <b>TerminusBoldVGA</b> (sizes <b>8x14</b> and <b>8x16</b>), and <b>Fixed</b> (sizes <b>8x13</b>, <b>8x14</b>, <b>8x15</b>, <b>8x16</b> and <b>8x18</b>). If however <b>CODESET</b>=<b>Ethiopian</b>, then the available font faces are <b>Goha</b> and <b>GohaClassic</b>, each in sizes <b>8x12</b>, <b>8x14</b> and <b>8x16</b>. <b>DejaVu</b> and <b>DejaVuBold</b> (sizes <b>30x16</b>, <b>36x20</b>, <b>43x24</b>, <b>51x28</b>, <b>59x32</b>, <b>74x40</b>, <b>89x48</b> and <b>118x64</b>). <p>Set <b>FONTFACE</b> and <b>FONTSIZE</b> to empty strings if you want to configure only the keyboard and to leave the console font unchanged.</p>  </dd> 
<dt><b>VIDEOMODE</b></dt> 
<dd>Set <b>VIDEOMODE</b> to an empty string to avoid setting up the video mode. On FreeBSD you can run <br/> <pre>vidcontrol -i mode
    </pre> in order to see all possible video modes. On Linux <b>fbset</b>(1) is used to configure the video mode but very often this doesn't work because the default framebuffer driver (VesaFB) is rather limited and doesn't allow changes of the video mode.  </dd> 
<dt><b>FONT</b>, <b>FONT_MAP</b> and <b>CONSOLE_MAP</b></dt> 
<dd>If set, specify that a non standard font is to be used. The value of the variable <b>FONT</b> consists of one or more space separated font file names. On Linux, when the font doesn't contain embedded Unicode map, an external map can be specified with the variable <b>FONT_MAP</b>. The value of <b>CONSOLE_MAP</b> is a file that specifies a translation map from the user's 8-bit encoding to Unicode (Linux only) or directly to font positions.  </dd> 
<dt><b>SCREEN_WIDTH</b> and <b>SCREEN_HEIGHT</b></dt> 
<dd>If set, these variables specify a screen size that <b><a href="/docs/linux/man/1-setupcon/">setupcon</a></b>(1) will enforce with <b><a href="/docs/linux/man/1-stty/">stty</a></b>(1). This can be useful with some braille devices that are only 40 cells wide. The screen size can not exceed what the current screen resolution can display according to the size of the loaded font.  </dd> 
<dt><b>BEEP</b></dt> 
<dd>This variable controls the style of the system beep on the console. When unset or when <b>BEEP=default</b> no changes to the system beep will be made. Other possible values of <b>BEEP</b> are: <b>standard -</b> set a standard beep; <b>short -</b> like the standard beep but somewhat shorter; <b>shortest -</b> even more short, suitable when your work generates lots of beeps; <b>polite -</b> a very short beep with low frequency, suitable when there are other people in the room; <b>attention -</b> a very long beep, suitable when you want to warn yourself about an occurring event; <b>annoying -</b> also a long beep, suitable when you want to warn somebody else about an occurring event; and <b>off -</b> disable the system beep on the console.  </dd>
</dl> <h2>CODESETS</h2>
<p>There are two kinds of codesets - small (up to 256 symbols) and big (up to 512 symbols). Only small codesets can be used on FreeBSD. When the screen is in text mode (i.e. framebuffer is not used) then fonts covering big codesets will reduce the number of available foreground colors.</p>
 <h3>Arabic (a big codeset)</h3>
<p>Supported languages: Arabic, Kurdish in Iran, Pashto, Persian and Urdu.</p>
<p>Completely covered by the following font faces: <b>Fixed</b> (size <b>8x16</b>) and <b>VGA</b> (sizes <b>8x16</b> and <b>16x32</b>).</p>
 <h3>Armenian</h3>
<p>Supported language: Armenian.</p>
<p>Completely covered by the following font faces: <b>Fixed</b> (all sizes).</p>
 <h3>CyrAsia</h3>
<p>This codeset supports some of the non-Slavic Cyrillic languages - Abkhazia, Avaric, Azerbaijani, Bashkir, Buryat, Chechen, Chuvash, Inupiaq (Eskimo), Kara-Kalpak, Kazakh, Kirgiz, Komi, Kumyk, Kurdish, Lezghian, Mari (Cheremis), Mongolian, Ossetic, Selkup (Ostyak-Samoyed), Tajik, Tatar, Turkmen, Tuvinian, Uzbek and Yakut.</p>
<p>Completely supported by the following font faces: <b>Fixed</b> (all sizes).</p>
 <h3>CyrKoi</h3>
<p>Supports entirely the 8-bit encodings KOI8-R and KOI8-U. Suitable for Russian and Ukrainian when one of these two encodings is used.</p>
<p>Completely covered by the following font faces (in all sizes): <b>Fixed</b>, <b>Terminus</b>, <b>TerminusBold</b>, <b>TerminusBoldVGA</b> and <b>VGA</b>.</p>
 <h3>CyrSlav</h3>
<p>Supports entirely the 8-bit encodings ISO-8859-5 and CP1251. Suitable the Slavic Cyrillic languages - Belarusian, Bulgarian, Macedonian, Russian, Serbian and Ukrainian. For Serbian both the Cyrillic and the Latin alphabets are supported.</p>
<p>Completely covered by the following font faces: <b>Fixed</b> (all sizes), <b>Terminus</b> (all sizes), <b>TerminusBold</b> (all sizes), <b>TerminusBoldVGA</b> (all sizes), <b>VGA</b> (sizes <b>8x16</b> and <b>16x32</b>).</p>
 <h3>Ethiopian (a big codeset)</h3>
<p>Supports Amharic, Ethiopic (Geez), Tigre and Tigrinya.</p>
<p>This codeset is partially covered by the following font faces: <b>Fixed</b> (sizes <b>8x15</b> and <b>8x18</b>), <b>Goha</b> (all sizes) and <b>GohaClassic</b> (all sizes).</p>
 <h3>Georgian</h3>
<p>Supported language: Georgian.</p>
<p>Completely covered by the following font faces: <b>Fixed</b> (all sizes).</p>
 <h3>Greek</h3>
<p>Supported language: Greek.</p>
<p>Completely covered by the following font faces: <b>Fixed</b> (all sizes) and <b>VGA</b> (sizes <b>8x16</b> and <b>16x32</b>).</p>
 <h3>Hebrew</h3>
<p>Supported languages: Hebrew and Yiddish.</p>
<p>Completely covered by the following font faces: <b>Fixed</b> (sizes <b>8x13</b>, <b>8x15</b>, <b>8x16</b> and <b>8x18</b>) and <b>VGA</b> (sizes <b>8x16</b> and <b>16x32</b>).</p>
 <h3>Lao</h3>
<p>Supported languages: Lao.</p>
<p>Completely covered by the following font faces: <b>Fixed</b> (sizes <b>8x15</b> and <b>8x16</b>).</p>
 <h3>Lat15</h3>
<p>Covers entirely ISO-8859-1, ISO-8859-9 and ISO-8859-15. Suitable for the so called Latin1 and Latin5 languages - Afar, Afrikaans, Albanian, Aragonese, Asturian, Aymara, Basque, Bislama, Breton, Catalan, Chamorro, Danish, Dutch, English, Estonian, Faroese, Fijian, Finnish, French, Frisian, Friulian, Galician, German, Hiri Motu, Icelandic, Ido, Indonesian, Interlingua, Interlingue, Italian, Low Saxon, Lule Sami, Luxembourgish, Malagasy, Manx Gaelic, Norwegian Bokmal, Norwegian Nynorsk, Occitan, Oromo or Galla, Portuguese, Rhaeto-Romance (Romansch), Scots Gaelic, Somali, South Sami, Spanish, Swahili, Swedish, Tswana, Turkish, Volapuk, Votic, Walloon, Xhosa, Yapese and Zulu.</p>
<p>Completely covered by the following font faces: <b>Fixed</b> (all sizes), <b>Terminus</b> (all sizes), <b>TerminusBold</b> (all sizes), <b>TerminusBoldVGA</b> (all sizes), <b>VGA</b> (sizes <b>8x16</b> and <b>16x32</b>).</p>
 <h3>Lat2</h3>
<p>Covers entirely ISO-8859-2. The Euro sign and the Romanian letters with comma below are also supported. Suitable for the so called Latin2 languages - Bosnian, Croatian, Czech, Hungarian, Polish, Romanian, Slovak, Slovenian and Sorbian (lower and upper).</p>
<p>Completely covered by the following font faces: <b>Fixed</b> (all sizes), <b>Terminus</b> (all sizes), <b>TerminusBold</b> (all sizes), <b>TerminusBoldVGA</b> (all sizes), <b>VGA</b> (sizes <b>8x16</b> and <b>16x32</b>).</p>
 <h3>Lat38</h3>
<p>Covers entirely ISO-8859-3 and ISO-8859-14. Suitable for Chichewa Esperanto, Irish, Maltese and Welsh.</p>
<p>Completely covered by the following font faces: <b>Fixed</b> (all sizes) and <b>VGA</b> (sizes <b>8x16</b> and <b>16x32</b>).</p>
 <h3>Lat7</h3>
<p>Covers entirely ISO-8859-13. Suitable for Lithuanian, Latvian, Maori and Marshallese.</p>
<p>Completely covered by the following font faces: <b>Fixed</b> (all sizes), <b>Terminus</b> (all sizes), <b>TerminusBold</b> (all sizes), <b>TerminusBoldVGA</b> (all sizes), <b>VGA</b> (sizes <b>8x16</b> and <b>16x32</b>).</p>
 <h3>Thai</h3>
<p>Supported language: Thai.</p>
<p>Completely covered by the following font faces: <b>Fixed</b> (all sizes).</p>
 <h3>Uni1 (a big codeset)</h3>
<p>Supports most of the Latin languages, the Slavic Cyrillic languages, Hebrew and barely Arabic.</p>
<p>Completely covered by the following font faces: <b>Fixed</b> (sizes <b>8x15</b> and <b>8x16</b>) and <b>VGA</b> (all sizes).</p>
 <h3>Uni2 (a big codeset)</h3>
<p>Supports most of the Latin languages, the Slavic Cyrillic languages and Greek.</p>
<p>Completely covered by the following font faces: <b>Fixed</b> (all sizes) and <b>VGA</b> (sizes <b>8x16</b> and <b>16x32</b>).</p>
 <h3>Uni3 (a big codeset)</h3>
<p>Supports most of the Latin and Cyrillic languages.</p>
<p>Completely covered by the following font faces: <b>Fixed</b> (all sizes).</p>
 <h3>Vietnamese (a big codeset)</h3>
<p>Supported language: Vietnamese.</p>
<p>Completely covered by the following font faces: <b>Fixed</b> (sizes <b>8x13</b>, <b>8x15</b>, <b>8x16</b> and <b>8x18</b>).</p>
 <h2>FILES</h2>
<p>The standard location of the <b>console-setup</b> configuration file is <i>/etc/default/console-setup</i>. The keyboard configuration is in <i>/etc/default/keyboard</i>. Fonts that can be used with the variable <b>FONT</b> are usually installed in <i>/usr/share/consolefonts/</i> or <i>/usr/share/syscons/fonts/</i>. Translation maps that can be used with the variable CONSOLE_MAP are usually installed in <i>/usr/share/consoletrans/</i> or <i>/usr/share/syscons/scrnmaps/</i>.</p>
 <h2>NOTES</h2>
<p>The aim of the Terminus font is to reduce the eyes-fatigue when one has to read a lot. Currently this font supports only the Latin, the Cyrillic and the Greek scripts (the <b>Lat15</b>, <b>Lat2</b>, <b>Lat7</b>, <b>CyrAsia</b>, <b>CyrKoi</b>, <b>CyrSlav</b>, <b>Greek</b>, <b>Uni2</b> and <b>Uni3</b> codesets).</p>
<p>The fonts with font face <b>TerminusBoldVGA</b> are optimized for use with regular text video modes. They should not be used with framebuffer video modes. The fonts with font face <b>TerminusBold</b> are optimized for use with the framebuffer video modes. The fonts with font face <b>Terminus</b> can be used in all video modes.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-setupcon/">setupcon</a></b>(1), <b><a href="/docs/linux/man/5-keyboard/">keyboard</a></b>(5), <b><a href="/docs/linux/man/8-setfont/">setfont</a></b>(8), <b>vidcontrol</b>(1)</p>
