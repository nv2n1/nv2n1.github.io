---
title: "CryptoContext.h(3)"
name: "cryptocontext-h"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cryptocontext-h/"
description: "CryptoContext.h"
---

<p>CryptoContext.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;commoncpp/config.h&gt;
#include &lt;ccrtp/rtppkt.h&gt;
#include &lt;stdint.h&gt;</code></pre><h3>Classes</h3><p>class CryptoContext The implementation for a SRTP cryptographic context.</p><h3>Macros</h3><pre><code>#define REPLAY_WINDOW_SIZE 64</code></pre><h3>Variables</h3><p>const int SrtpAuthenticationNull = 0 const int SrtpAuthenticationSha1Hmac = 1 const int SrtpAuthenticationSkeinHmac = 2 const int SrtpEncryptionNull = 0 const int SrtpEncryptionAESCM = 1 const int SrtpEncryptionAESF8 = 2 const int SrtpEncryptionTWOCM = 3 const int SrtpEncryptionTWOF8 = 4</p><h2>Macro Definition Documentation</h2> <h3>#define REPLAY_WINDOW_SIZE 64</h3> <h2>Variable Documentation</h2> <h3>const int SrtpAuthenticationNull = 0</h3> <h3>const int SrtpAuthenticationSha1Hmac = 1</h3> <h3>const int SrtpAuthenticationSkeinHmac = 2</h3> <h3>const int SrtpEncryptionAESCM = 1</h3> <h3>const int SrtpEncryptionAESF8 = 2</h3> <h3>const int SrtpEncryptionNull = 0</h3> <h3>const int SrtpEncryptionTWOCM = 3</h3> <h3>const int SrtpEncryptionTWOF8 = 4</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
