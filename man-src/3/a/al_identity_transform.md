---
title: "al_identity_transform(3)"
name: "al_identity_transform"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_identity_transform/"
description: "al_identity_transform – Allegro 5 API"
---

<p>al_identity_transform – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_identity_transform(ALLEGRO_TRANSFORM *trans)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sets the transformation to be the identity transformation. This is the default transformation. Use al_use_transform(3alleg5) on an identity transformation to return to the default.</p>
<dl> 
 
<dd> <pre>ALLEGRO_TRANSFORM t;
al_identity_transform(&amp;t);
al_use_transform(&amp;t);
    </pre> </dd>
</dl>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>trans - Transformation to alter</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_translate_transform(3alleg5), al_rotate_transform(3alleg5), al_scale_transform(3alleg5)</p>
