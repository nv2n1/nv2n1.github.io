---
title: "mysql_set_character_set(3)"
name: "mysql_set_character_set"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql_set_character_set/"
description: "mysql_set_character_set – Sets the default character setfor the current connection."
---

<h3>Name</h3>
<p>mysql_set_character_set - Sets the default character set for connection</p> <h3>Synopsis</h3>
<dl> 
 
<dd> <pre>#include <b>&lt;mysql.h&gt;</b>
int mysql_set_character_set(MYSQL * mysql,
                            const char * csname);
    </pre> </dd>
</dl> <h3>Description</h3>
<p>Sets the default character setfor the current connection. Returns zero on success, non-zero on failure.</p> <h3>Parameters</h3>
<dl> 
<dt>•</dt> 
<dd>mysql - a mysql handle, which was previously allocated by <b>mysql_init(3)</b> or <b>mysql_real_connect(3)</b>.</dd> 
<dt>•</dt> 
<dd>csname - character set name ### Notes</dd> 
<dt>•</dt> 
<dd>It’s strongly recommended to use mysql_set_character_set() instead of SET NAMES ... since <b>mysql_real_escape_string(3)</b> might fail or deliver unexpected results.</dd>
</dl> <h3>Return value</h3>
<p>Zero on success, non zero if an error occurred</p> <h3>Supported character sets</h3>
<p>The client library supports the following character sets:</p>

<table> <tr style="border-bottom-style: solid;"> <td>Character set</td> <td>Description</td> </tr> <tr> <td>armscii8</td> <td>8 bit character set for Armenian</td> </tr> <tr> <td>ascii</td> <td>US ASCII character set</td> </tr> <tr> <td>big5</td> <td>2 byte character set for traditional Chinese, Hongkong, Macau and Taiwan</td> </tr> <tr> <td>binary</td> <td>8 bit binary character set</td> </tr> <tr> <td>cp1250</td> <td>Windows code page 1250 character set</td> </tr> <tr> <td>cp1251</td> <td>Windows code page 1251 character set</td> </tr> <tr> <td>cp1256</td> <td>Windows code page 1256 character set</td> </tr> <tr> <td>cp1257</td> <td>Windows code page 1257 character set</td> </tr> <tr> <td>cp850</td> <td>MS-DOS Codepage 850 (Western Europe)</td> </tr> <tr> <td>cp852</td> <td>MS-DOS Codepage 852 (Middle Europe)</td> </tr> <tr> <td>cp866</td> <td>MS-DOS Codepage 866 (Russian)</td> </tr> <tr> <td>cp932</td> <td>Microsoft Codepage 932 (Extension to sjis)</td> </tr> <tr> <td>dec8</td> <td>DEC West European</td> </tr> <tr> <td>eucjpms</td> <td>UJIS for Windows Japanese</td> </tr> <tr> <td>euckr</td> <td>EUC KR-Korean</td> </tr> <tr> <td>gb2312</td> <td>GB-2312 simplified Chinese</td> </tr> <tr> <td>gbk</td> <td>GBK simplified Chinese</td> </tr> <tr> <td>geostd8</td> <td>GEOSTD8 Georgian</td> </tr> <tr> <td>greek</td> <td>ISO 8859-7 Greek</td> </tr> <tr> <td>hebrew</td> <td>ISO 8859-8 Hebrew</td> </tr> <tr> <td>hp8</td> <td>HP West European</td> </tr> <tr> <td>keybcs2</td> <td>DOS Kamenicky Czech-Slovak</td> </tr> <tr> <td>koi8r</td> <td>KOI8-R Relcom Russian</td> </tr> <tr> <td>koi8u</td> <td>KOI8-U Ukrainian</td> </tr> <tr> <td>latin1</td> <td>CP1252 Western European</td> </tr> <tr> <td>latin2</td> <td>ISO 8859-2 Central Europe</td> </tr> <tr> <td>latin5</td> <td>ISO 8859-9 Turkish</td> </tr> <tr> <td>latin7</td> <td>ISO 8859-13 Baltic</td> </tr> <tr> <td>macce</td> <td>MAC Central European</td> </tr> <tr> <td>macroman</td> <td>MAC Western European</td> </tr> <tr> <td>sjis</td> <td>SJIS for Windows Japanese</td> </tr> <tr> <td>swe7</td> <td>7-bit Swedish</td> </tr> <tr> <td>tis620</td> <td>TIS620 Thai</td> </tr> <tr> <td>ucs2</td> <td>UCS-2 Unicode</td> </tr> <tr> <td>ujis</td> <td>EUC-JP Japanese</td> </tr> <tr> <td>utf8</td> <td>UTF-8 Unicode</td> </tr> <tr> <td>utf16</td> <td>UTF-16 Unicode</td> </tr> <tr> <td>utf32</td> <td>UTF-32 Unicode</td> </tr> <tr> <td>utf8mb4</td> <td>UTF 4-byte Unicode</td> </tr>
</table> <h3>See also</h3>
<dl> 
<dt>•</dt> 
<dd><b>mysql_get_character_set_info(3)</b></dd> 
<dt>•</dt> 
<dd><b>mysql_real_escape_string(3)</b></dd>
</dl>
