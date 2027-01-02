---
title: "mobidrm(1)"
name: "mobidrm"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mobidrm/"
description: "mobidrm – Utility for decryption and encryption of MOBI format ebook files."
---

<p><code>mobidrm</code> – Utility for decryption and encryption of MOBI format ebook files.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mobidrm</code></td> <td><code>-d</code> [<code>-o</code> <var>dir</var>] [<code>-p</code> <var>pid</var>] [<code>-s</code> <var>serial</var>] <var>file</var></td> </tr>
</table><table> <tr> <td><code>mobidrm</code></td> <td><code>-e</code> [<code>-o</code> <var>dir</var>] [<code>-s</code> <var>serial</var>] [<code>-f</code> <var>date</var>] [<code>-t</code> <var>date</var>] <var>file</var></td> </tr>
</table><table> <tr> <td><code>mobidrm</code></td> <td>[<code>-hv</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The program encrypts or decrypts MOBI files with DRM schemes used on eInk devices. It is powered by <code>libmobi</code> library.</p>
<p>It may encrypt documents targeting particular device by using its serial number or applying generic DRM scheme targeting all supported readers.</p>
<p>Optionally encryption may be valid only during chosen period. Kindles require both start and end date to be set. This tool allows one to specify only one date (start or end). In such case the other date will be automatically set to respectively lowest (1970-01-01) or largest (10136-02-16) valid value.</p>
<p>In case of hybrid files mobidrm separately encrypts both enclosed parts and produces two files: mobi for legacy format and azw3 for KF8 format.</p>
<p>The program also decrypts documents. One must supply device serial number or document PID if DRM was applied for specific device.</p>
<p>Invoked without arguments prints usage summary and exits.</p>
<p>A list of flags and their descriptions.</p>
<p><b>Decryption flags</b>:</p>
<dl> 
<dt><code>-d</code></dt> 
<dd>Decrypt. This flag must be set in order to decrypt document.</dd> 
<dt><code>-p</code> <var>pid</var></dt> 
<dd>Set optional decryption <var>pid</var> (may be specified multiple times).</dd> 
<dt><code>-s</code> <var>serial</var></dt> 
<dd>Set optional device <var>serial</var> number (may be specified multiple times).</dd>
</dl>
<p><b>Encryption flags</b>:</p>
<dl> 
<dt><code>-e</code></dt> 
<dd>Encrypt. This flag must be set in order to encrypt document.</dd> 
<dt><code>-f</code> <var>date</var></dt> 
<dd>Set optional validity period <b>from</b> <var>date</var> formatted as yyyy-mm-dd. Document will not be valid before this date.</dd> 
<dt><code>-s</code> <var>serial</var></dt> 
<dd>Set optional device <var>serial</var> number. If not set document will be encrypted with generic reader key. This flag may be specified multiple times to target multiple devices.</dd> 
<dt><code>-t</code> <var>date</var></dt> 
<dd>Set optional validity period <b>to</b> <var>date</var> formatted as yyyy-mm-dd. Document will expire after this date.</dd>
</dl>
<p><b>Common flags</b>:</p>
<dl> 
<dt><code>-o</code> <var>dir</var></dt> 
<dd>Save output to <var>dir</var> folder.</dd> 
<dt><code>-h</code></dt> 
<dd>Show usage summary and exit.</dd> 
<dt><code>-v</code></dt> 
<dd>Show version and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command decrypts document using given serial number. Decrypted output will be saved to /tmp folder.</p>

<p><code>% mobidrm -d -s B001XXXXXXXXXXXX -o /tmp example.mobi</code></p>
<p>The following command decrypts document trying multiple PIDs.</p>

<p><code>% mobidrm -d -p XXXXXXXXX1 -p XXXXXXXXX2 example.mobi</code></p>
<p>The following command encrypts document targeting two devices using their serial numbers. Document will be readable only on those devices.</p>

<p><code>% mobidrm -e -s B001XXXXXXXXXX01 -s B001XXXXXXXXXX02 example.mobi</code></p>
<p>The following command encrypts document for device with given serial number. Document will only be valid within given period (inclusive).</p>

<p><code>% mobidrm -e -s B001XXXXXXXXXX01 -f 2021-01-01 -t 2021-01-31 example.mobi</code></p> <h2>RETURN VALUES</h2>
<p>The <code>mobidrm</code> utility returns 0 on success, 1 on error.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2021-2022 Bartek Fabiszewski.</p>
<p>Released under LGPL version 3 or any later (same as <code>libmobi</code>).</p> <h2>WEB SITE</h2>
<p>Visit http://www.fabiszewski.net for details.</p> <h2>DIAGNOSTICS</h2>
<p>For diagnostics <code>libmobi</code> must be configured with <code>--enable-debug</code> option.</p> <h2>SEE ALSO</h2>
<p>mobimeta(1) mobitool(1)</p>
