---
title: "Math::BigInt::LTM(3)"
name: "math-bigint-ltm"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-bigint-ltm/"
description: "Math::BigInt::LTM – Use the libtommath library for Math::BigInt routines"
---

<p>Math::BigInt::LTM – Use the libtommath library for Math::BigInt routines</p> <h2>SYNOPSIS</h2>
<pre><code> use Math::BigInt lib =&gt; 'LTM';
 ## See Math::BigInt docs for usage.</code></pre><h2>DESCRIPTION</h2>
<p><i>Since: CryptX-0.029</i></p>
<p>Provides big integer calculations using the libtommath C library.</p> <h2>METHODS</h2> <h3>api_version</h3>
<p>Returns the backend API version expected by Math::BigInt.</p>
<p>This method exists for Math::BigInt backend integration; normal application code should not need to call it directly.</p> <h2>SEE ALSO</h2>
<p>Math::BigInt, &lt;https://github.com/libtom/libtommath&gt;</p>
