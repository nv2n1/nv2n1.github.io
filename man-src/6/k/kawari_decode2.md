---
title: "kawari_decode2(6)"
name: "kawari_decode2"
section: "6"
letter: "k"
url: "/docs/linux/man/6-kawari_decode2/"
description: "kawari_encode, kawari_encode2, kawari_decode2 – kawari 8.0 encoder/decoder"
---

<p>kawari_encode, kawari_encode2, kawari_decode2 – kawari 8.0 encoder/decoder</p> <h2>SYNOPSIS</h2>
<p>kawari_encode [file ...]</p><p>kawari_encode2 [file ...]</p><p>kawari_decode2 [file ...]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>kawari</b> command.</p>

<p>This manual page was written for the <b>Debian</b> distribution because the original program does not have a manual page. Instead, it has documentation written in HTML format. For detailed descriptions, see <b>doc-base</b>.</p>

<p><b>kawari_encode</b> encodes kawari scripts to an encoded file. So the users for the scripts cannot easily read the content. It can be used to protect the content of Kawari scripts. It takes several text files as inputs and converts them to <b>.kaw</b> files separately.</p>

<p><b>kawari_encode2</b> is an advanced <b>kawari_encode</b>. It is able to assign a symmetric key like some encrypting systems. The key affects the encoding system. Users need the key to decode them.</p>

<p><b>kawari_decode2</b> is a decoder of the <b>.kaw</b> files. It takes several <b>.kaw</b> files and convert them back to <b>.txt</b> files. If the kaw files is encoded by <b>kawari_encode2</b>, the key must be provided correctly for decoding.</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Ying-Chun Liu (PaulLiu) &lt;grandpaul@gmail.com&gt; for the <b>Debian</b> system (but may be used by others). This manual page is in public domain and is freely reproduced, distributed, transmitted, used, modified, built upon, or otherwise exploited by anyone for any purpose, commercial or non-commercial, and in any way, including by methods that have not yet been invented or conceived.</p>
