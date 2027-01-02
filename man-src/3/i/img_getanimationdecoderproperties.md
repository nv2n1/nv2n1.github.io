---
title: "IMG_GetAnimationDecoderProperties(3)"
name: "img_getanimationdecoderproperties"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_getanimationdecoderproperties/"
description: "IMG_GetAnimationDecoderProperties – Get the properties of an animation decoder."
---

<p>IMG_GetAnimationDecoderProperties – Get the properties of an animation decoder.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
SDL_PropertiesID IMG_GetAnimationDecoderProperties(IMG_AnimationDecoder *decoder);
#define IMG_PROP_METADATA_IGNORE_PROPS_BOOLEAN                 "SDL_image.metadata.ignore_props"
#define IMG_PROP_METADATA_DESCRIPTION_STRING                   "SDL_image.metadata.description"
#define IMG_PROP_METADATA_COPYRIGHT_STRING                     "SDL_image.metadata.copyright"
#define IMG_PROP_METADATA_TITLE_STRING                         "SDL_image.metadata.title"
#define IMG_PROP_METADATA_AUTHOR_STRING                        "SDL_image.metadata.author"
#define IMG_PROP_METADATA_CREATION_TIME_STRING                 "SDL_image.metadata.creation_time"
#define IMG_PROP_METADATA_FRAME_COUNT_NUMBER                   "SDL_image.metadata.frame_count"
#define IMG_PROP_METADATA_LOOP_COUNT_NUMBER                    "SDL_image.metadata.loop_count"</code></pre><h2>DESCRIPTION</h2>
<p>This function returns the properties of the animation decoder, which holds information about the underlying image such as description, copyright text and loop count.</p>
<p><b>IMG_PROP_METADATA_LOOP_COUNT_NUMBER</b>, if present, specifies the number of times to play the animation, with 0 meaning loop continuously.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>decoder</i></dt> 
<dd>the animation decoder.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the properties ID of the animation decoder, or 0 if there are no properties; call SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_CreateAnimationDecoder</b>(3), <b>IMG_CreateAnimationDecoder_IO</b>(3), <b>IMG_CreateAnimationDecoderWithProperties</b>(3)</p>
