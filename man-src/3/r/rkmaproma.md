---
title: "RkMapRoma(3)"
name: "rkmaproma"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkmaproma/"
description: "RkMapRoma – perform Romaji-kana conversion by using a specified Romaji-kana conversion table"
---

<p><b><i>RkMapRoma</i></b> - perform Romaji-kana conversion by using a specified Romaji-kana conversion table</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkMapRoma(romaji, dst, maxdst, src, srclen, flags, status)
struct RkRxDic *romaji;
unsigned char *dst;
int maxdst;
unsigned char *src;
int srclen;
int flags;
int *status;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkMapRoma</i> performs Romaji-kana conversion by using a specified Romaji-kana conversion table. <i>romaji</i> specifies a pointer to the Romaji-kana conversion table that has been returned by <i>RkOpenRoma(3)</i>. <i>RkMapRoma</i> interprets the <i>srclen</i> bytes of contiguous data starting at the area <i>src</i> as a Romaji character string and searches through the Romaji-kana conversion table for the rule of Romaji-kana conversion that matches the beginning of the Romaji character string. If the corresponding conversion rule is found, the corresponding kana character string is stored in the area <i>dst</i>. The resulting character string is truncated when its byte length exceeds <i>maxdst</i> -1. <i>dst</i> is padded with null characters at the end if possible.</p>
<p><i>flags</i> is a combination of the following Romaji-kana conversion flags connected by or:</p>
 <dl> 
<dt>RK_SOKUON</dt> 
<dd>Enables gemination, in which a sequence of two occurrences of the same character, xx, is converted to small kana character &quot;tsu&quot; only if it is not defined in the Romaji-kana conversion table file.</dd> 
<dt>RK_FLUSH</dt> 
<dd>Converts all Romaji characters compulsorily. Useful for handling n appearing at the end of a character string.</dd>
</dl> <p>The flags listed below specify the type of characters stored in <i>src</i>. These specified code conversion to be performed on the character string derived from the Romaji-kana conversion table. These flags can use one by one.</p>
 <dl> 
<dt>RK_NFER</dt> 
<dd>No conversion</dd> 
<dt>RK_XFER</dt> 
<dd>Hiragana</dd> 
<dt>RK_HFER</dt> 
<dd>Single-byte character</dd> 
<dt>RK_KFER</dt> 
<dd>Katakana</dd> 
<dt>RK_ZFER</dt> 
<dd>Double-byte character</dd>
</dl> <p><i>status</i> is set to the byte length of the character string set in the area <i>dst</i>. A negative value means that there is no matching Romaji character string.</p> <h2>RETURN VALUE</h2>
<p>This function returns the starting byte length of the Romaji character string matched by Romaji-kana conversion.</p>
