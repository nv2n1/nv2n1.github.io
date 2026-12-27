---
title: "pskc_set_key_algparm_chall_encoding(3)"
name: "pskc_set_key_algparm_chall_encoding"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_set_key_algparm_chall_encoding/"
description: "pskc_set_key_algparm_chall_encoding – API function"
---

<p>pskc_set_key_algparm_chall_encoding – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
void pskc_set_key_algparm_chall_encoding(pskc_key_t * key, pskc_valueformat vf);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>pskc_key_t * key</dt> 
<dd>a <b>pskc_key_t</b> handle, from <b>pskc_get_keypackage()</b>.</dd> 
<dt>pskc_valueformat vf</dt> 
<dd>the <b>pskc_valueformat</b> encoding type to set.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Set the PSKC KeyPackage Key AlgorithmParameters ChallengeFormat Encoding value. This attribute defines the encoding of the challenge accepted by the device.</p> <h2>SINCE</h2>
<p>2.2.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
