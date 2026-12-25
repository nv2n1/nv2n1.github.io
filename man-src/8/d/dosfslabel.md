---
title: "dosfslabel(8)"
name: "dosfslabel"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dosfslabel/"
description: "fatlabel – set or get MS-DOS filesystem label or volume ID"
---

<p>fatlabel – set or get MS-DOS filesystem label or volume ID</p> <h2>SYNOPSIS</h2>
<pre><code>fatlabel [OPTIONS] DEVICE [NEW]</code></pre><h2>DESCRIPTION</h2>
<p><b>fatlabel</b> will display or change the volume label or volume ID on the MS-DOS filesystem located on <i>DEVICE</i>. By default it works in label mode. It can be switched to volume ID mode with the option <b>-i</b> or <b>--volume-id</b>.</p>
<p>If <i>NEW</i> is omitted, then the existing label or volume ID is written to the standard output. A label can't be longer than 11 bytes and should be in all upper case for best compatibility. An empty string or a label consisting only of white space is not allowed. A volume ID must be given as a hexadecimal number (no leading &quot;0x&quot; or similar) and must fit into 32 bits.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b>, <b>--volume-id</b></dt> 
<dd>Switch to volume ID mode.</dd> 
<dt><b>-r</b>, <b>--reset</b></dt> 
<dd>Remove label in label mode or generate new ID in volume ID mode.</dd> 
<dt><b>-c</b> <i>PAGE</i>, <b>--codepage</b>=<i>PAGE</i></dt> 
<dd>Use DOS codepage <i>PAGE</i> to encode/decode label. By default codepage 850 is used.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a help message and terminate.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version number and terminate.</dd>
</dl> <h2>COMPATIBILITY and BUGS</h2>
<p>For historic reasons FAT label is stored in two different locations: in the boot sector and as a special volume label entry in the root directory. MS-DOS 5.00, MS-DOS 6.22, MS-DOS 7.10, Windows 98, Windows XP and also Windows 10 read FAT label only from the root directory. Absence of the volume label in the root directory is interpreted as empty or none label, even if boot sector contains some valid label.</p>
<p>When Windows XP or Windows 10 system changes a FAT label it stores it only in the root directory — letting boot sector unchanged. Which leads to problems when a label is removed on Windows. Old label is still stored in the boot sector but is removed from the root directory.</p>
<p><b>dosfslabel</b> prior to the version 3.0.7 operated only with FAT labels stored in the boot sector, completely ignoring a volume label in the root directory.</p>
<p><b>dosfslabel</b> in versions 3.0.7–3.0.15 reads FAT labels from the root directory and in case of absence, it fallbacks to a label stored in the boot sector. Change operation resulted in updating a label in the boot sector and <i>sometimes</i> also in the root directory due to the bug. That bug was fixed in <b>dosfslabel</b> version 3.0.16 and since this version <b>dosfslabel</b> updates label in both location.</p>
<p>Since version 4.2, <b>fatlabel</b> reads a FAT label only from the root directory (like MS-DOS and Windows systems), but changes a FAT label in both locations. In version 4.2 was fixed handling of empty labels and labels which starts with a byte 0xE5. Also in this version was added support for non-ASCII labels according to the specified DOS codepage and were added checks if a new label is valid.</p>
<p>It is strongly suggested to not use <b>dosfslabel</b> prior to version 3.0.16.</p> <h2>DOS CODEPAGES</h2>
<p>MS-DOS and Windows systems use DOS (OEM) codepage for encoding and decoding FAT label. In Windows systems DOS codepage is global for all running applications and cannot be configured explicitly. It is set implicitly by option <i>Language for non-Unicode programs</i> available in <i>Regional and Language Options</i> via <i>Control Panel</i>. Default DOS codepage for fatlabel is 850. See following mapping table between DOS codepage and Language for non-Unicode programs:</p>
<table> <tr> <td style="text-align: center;"><b>Codepage</b></td> <td><b>Language</b></td> </tr> <tr> <td style="text-align: center;">437</td> <td>English (India), English (Malaysia), English (Republic of the Philippines), English (Singapore), English (South Africa), English (United States), English (Zimbabwe), Filipino, Hausa, Igbo, Inuktitut, Kinyarwanda, Kiswahili, Yoruba</td> </tr> <tr> <td style="text-align: center;">720</td> <td>Arabic, Dari, Persian, Urdu, Uyghur</td> </tr> <tr> <td style="text-align: center;">737</td> <td>Greek</td> </tr> <tr> <td style="text-align: center;">775</td> <td>Estonian, Latvian, Lithuanian</td> </tr> <tr> <td style="text-align: center;">850</td> <td>Afrikaans, Alsatian, Basque, Breton, Catalan, Corsican, Danish, Dutch, English (Australia), English (Belize), English (Canada), English (Caribbean), English (Ireland), English (Jamaica), English (New Zealand), English (Trinidad and Tobago), English (United Kingdom), Faroese, Finnish, French, Frisian, Galician, German, Greenlandic, Icelandic, Indonesian, Irish, isiXhosa, isiZulu, Italian, K'iche, Lower Sorbian, Luxembourgish, Malay, Mapudungun, Mohawk, Norwegian, Occitan, Portuguese, Quechua, Romansh, Sami, Scottish Gaelic, Sesotho sa Leboa, Setswana, Spanish, Swedish, Tamazight, Upper Sorbian, Welsh, Wolof</td> </tr> <tr> <td style="text-align: center;">852</td> <td>Albanian, Bosnian (Latin), Croatian, Czech, Hungarian, Polish, Romanian, Serbian (Latin), Slovak, Slovenian, Turkmen</td> </tr> <tr> <td style="text-align: center;">855</td> <td>Bosnian (Cyrillic), Serbian (Cyrillic)</td> </tr> <tr> <td style="text-align: center;">857</td> <td>Azeri (Latin), Turkish, Uzbek (Latin)</td> </tr> <tr> <td style="text-align: center;">862</td> <td>Hebrew</td> </tr> <tr> <td style="text-align: center;">866</td> <td>Azeri (Cyrillic), Bashkir, Belarusian, Bulgarian, Kyrgyz, Macedonian, Mongolian, Russian, Tajik, Tatar, Ukrainian, Uzbek (Cyrillic), Yakut</td> </tr> <tr> <td style="text-align: center;">874</td> <td>Thai</td> </tr> <tr> <td style="text-align: center;">932</td> <td>Japanese</td> </tr> <tr> <td style="text-align: center;">936</td> <td>Chinese (Simplified)</td> </tr> <tr> <td style="text-align: center;">949</td> <td>Korean</td> </tr> <tr> <td style="text-align: center;">950</td> <td>Chinese (Traditional)</td> </tr> <tr> <td style="text-align: center;">1258</td> <td>Vietnamese</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-fsck-fat/">fsck.fat</a></b>(8), <b><a href="/docs/linux/man/8-mkfs-fat/">mkfs.fat</a></b>(8)</p> <h2>HOMEPAGE</h2>
<p>The home for the <b>dosfstools</b> project is its <a href="https://github.com/dosfstools/dosfstools">GitHub project page</a>.</p> <h2>AUTHORS</h2>
<p><b>dosfstools</b> were written by <a href="mailto:werner.almesberger@lrc.di.epfl.ch">Werner Almesberger</a>, <a href="mailto:Roman.Hodek@informatik.uni-erlangen.de">Roman Hodek</a>, and others. Current maintainers are <a href="mailto:aeb@debian.org">Andreas Bombe</a> and <a href="mailto:pali.rohar@gmail.com">Pali Rohár</a>.</p>
