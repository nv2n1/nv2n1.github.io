---
title: "al_compose_transform(3)"
name: "al_compose_transform"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_compose_transform/"
description: "al_compose_transform – Allegro 5 API"
---

<p>al_compose_transform – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_compose_transform(ALLEGRO_TRANSFORM *trans, const ALLEGRO_TRANSFORM *other)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Compose (combine) two transformations by a matrix multiplication.</p>
<dl> 
 
<dd> <pre>trans := trans other
    </pre> </dd>
</dl>
<p>Note that the order of matrix multiplications is important. The effect of applying the combined transform will be as if first applying trans and then applying other and not the other way around.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>trans - Transformation to alter</dd> 
<dt>•</dt> 
<dd>other - Transformation used to transform trans</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_translate_transform(3alleg5), al_rotate_transform(3alleg5), al_scale_transform(3alleg5)</p>
