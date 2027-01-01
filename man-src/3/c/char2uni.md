---
title: "char2uni(3)"
name: "char2uni"
section: "3"
letter: "c"
url: "/docs/linux/man/3-char2uni/"
description: "char2uni – handling on Unicode, UTF-8 and localized 8 bit encodings libAfterImage/CHAR_SIZE"
---

<p><b>char2uni</b> - handling on Unicode, UTF-8 and localized 8 bit encodings libAfterImage/CHAR_SIZE</p> <h2>NAMECHAR_SIZE</h2>
<p>- Convenient macro so we can transparently determine the number of bytes that character spans. It assumes UTF-8 encoding when I18N is enabled.</p>
 <h2>SOURCE</h2><p> <br/> /* size of the UTF-8 encoded character is based on value of <br/> * the first byte : */ #define UTF8_CHAR_SIZE(c) ((((c)&amp;0xC0)==0xC0)? \ <br/> (((c)&amp;0x20)? \ <br/> (((c)&amp;0x10)? \ <br/> (((c)&amp;0x08)? \ <br/> (((c)&amp;0x04)?6:5):4):3):2):1) #ifdef WIN32 #define UNICODE_CHAR_SIZE(c) sizeof(UNICODE_CHAR) #endif #define CHAR_SIZE(c) 1 <br/>
</p>
