---
title: "al_use_transform(3)"
name: "al_use_transform"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_use_transform/"
description: "al_use_transform – Allegro 5 API"
---

<p>al_use_transform – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_use_transform(const ALLEGRO_TRANSFORM *trans)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sets the transformation to be used for the the drawing operations on the target bitmap (each bitmap maintains its own transformation). Every drawing operation after this call will be transformed using this transformation. Call this function with an identity transformation to return to the default behaviour.</p>
<p>This function does nothing if there is no target bitmap.</p>
<p>The parameter is passed by reference as an optimization to avoid the overhead of stack copying. The reference will not be stored in the Allegro library so it is safe to pass references to local variables.</p>
<dl> 
 
<dd> <pre>void setup_my_transformation(void)
{
   ALLEGRO_TRANSFORM transform;
   al_translate_transform(&amp;transform, 5, 10);
   al_use_transform(&amp;transform);
}
    </pre> </dd>
</dl>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>trans - Transformation to use</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_get_current_transform(3alleg5), al_transform_coordinates(3alleg5)</p>
