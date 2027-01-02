---
title: "RkMapPhonogram(3)"
name: "rkmapphonogram"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkmapphonogram/"
description: "RkMapPhonogram – perform Romaji-kana conversion by using a specified Romaji-kana conversion table"
---

<p><b><i>RkMapPhonogram</i></b> - perform Romaji-kana conversion by using a specified Romaji-kana conversion table</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;canna/RK.h&gt;
int RkMapPhonogram(romaji, dst, maxdst, src, srclen, flags, ulen, 
                  dlen, tlen, rule)
struct RkRxDic *romaji;
unsigned char *dst;
int maxdst;
unsigned char *src;
int srclen;
int flags;
int *ulen;
int *dlen;
int *tlen;
int *rule;</code></pre><h2>DESCRIPTION</h2>
<p><i>RkMapPhonogram</i> performs Romaji-kana conversion by using a specified Romaji-kana conversion table. <i>romaji</i> specifies a pointer to the Romaji-kana conversion table that has been returned by <i>RkOpenRoma(3)</i>. <i>RkMapPhonogram</i> interprets the <i>srclen</i> bytes of contiguous data starting at the area <i>src</i> as a Romaji character string and searches through the Romaji-kana conversion table for the rule of Romaji-kana conversion that matches the beginning of the Romaji character string. If the corresponding conversion rule is found, the area <i>dst</i> is loaded with the corresponding kana character string, with <i>dlen</i> being set to its byte length. The resulting character string is truncated when its byte length exceeds <i>maxdst</i> -1.</p>
<p><i>flags</i> is a combination of the following Romaji-kana conversion flags connected by or:</p>
 <dl> 
<dt>RK_SOKUON</dt> 
<dd>Enables gemination, in which a sequence of two occurrences of the same character, xx, is converted to small kana character &quot;tsu&quot; only if it is not defined in the Romaji-kana conversion table file. This process provides for situations in which an obsolete Romaji-kana conversion table is used.</dd> 
<dt>RK_FLUSH</dt> 
<dd>Converts all Romaji characters compulsorily. Useful for handling n appearing at the end of a character string.</dd>
</dl> <p><i>ulen</i>, <i>dlen</i>, and <i>tlen</i> are used to manage the progress of Romaji-kana conversion.</p>
<p>For example, if the character string &quot;tt&quot; is given to <i>RkMapPhonogram</i>, the first &quot;t&quot; is submitted to Romaji-kana conversion, with <i>dst</i> being set to small kana character &quot;tsu&quot;. The remaining &quot;t&quot; is put to reuse for Romaji-kana conversion. When &quot;a&quot; is entered subsequently, it is combined with the &quot;t&quot; left from the previous run of <i>RkMapPhonogram</i> to generate kana character &quot;ta&quot;.</p>
<p><i>ulen</i> is set to the byte length of the characters from <i>src</i> used for Romaji-kana conversion.</p>
<p><i>dlen</i> is set to the byte length of the kana characters derived from Romaji-kana conversion.</p>
<p><i>tlen</i> is set to the byte length of the character string to be used in the next run of Romaji-kana conversion. The character string led by <i>tlen</i> is placed after the character string resulting from Romaji-kana conversion in the <i>dst</i> buffers.</p>
<p>If null pointers are specified in <i>ulen</i>, <i>dlen</i>, and <i>tlen</i>, these parameters do not return any values and are simply ignored.</p>
<p><i>rule</i> is used to exchange information about the <i>rule</i> of Romaji-kana conversion. When calling <i>RkMapPhonogram</i> for the first time, specify a pointer to a variable loaded with 0. Upon return from the first call to <i>RkMapPhonogram</i>, that variable is loaded with internal information about the rule of Romaji-kana conversion, in place of 0. To continue Romaji-kana conversion, specify the same pointer to the variable to <i>RkMapPhonogram</i>.</p> <h2>RETURN VALUE</h2>
<p>This function returns information about whether the character string set in <i>dst</i> has been converted by using a rule existing in the Romaji-kana conversion table or not. The function returns 1 if a rule existing in the Romaji-kana conversion table has been used; otherwise, it returns 0.</p>
