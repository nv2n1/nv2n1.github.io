---
title: "wml::sys::compat1(3)"
name: "wml-sys-compat1"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-sys-compat1/"
description: "wml::sys::compat1 – Backward Compatibility to WML 1.x"
---

<p>wml::sys::compat1 – Backward Compatibility to WML 1.x</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::sys::compat1</code></pre><h2>DESCRIPTION</h2>
<p>Meta-HTML was used for pass 2 by WML 1.x whereas newer version use mp4h. This include file provides backward compatibility defines for Meta-HTML tags which no longer exist in mp4h.</p>

<pre> Meta-HTML tag     mp4h equivalent tag
 ----------------- -------------------
 define-container  define-tag
 defsubst          define-tag
 defmacro          define-tag
 prog              group
 concat            group
 %%eval            group
 sub               substract
 mul               multiply
 mod               modulo
</pre> <h2>AUTHOR</h2>
<pre> Denis Barbier
 barbier@engelschall.com
</pre> <h2>REQUIRES</h2>
<p>P2</p> <h2>SEE ALSO</h2>
<p><b>mp4h</b>(1)</p>
