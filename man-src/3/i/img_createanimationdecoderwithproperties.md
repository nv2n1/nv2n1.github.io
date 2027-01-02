---
title: "IMG_CreateAnimationDecoderWithProperties(3)"
name: "img_createanimationdecoderwithproperties"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_createanimationdecoderwithproperties/"
description: "IMG_CreateAnimationDecoderWithProperties – Create an animation decoder with the specified properties."
---

<p>IMG_CreateAnimationDecoderWithProperties – Create an animation decoder with the specified properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
IMG_AnimationDecoder * IMG_CreateAnimationDecoderWithProperties(SDL_PropertiesID props);
#define IMG_PROP_ANIMATION_DECODER_CREATE_FILENAME_STRING                "SDL_image.animation_decoder.create.filename"
#define IMG_PROP_ANIMATION_DECODER_CREATE_IOSTREAM_POINTER               "SDL_image.animation_decoder.create.iostream"
#define IMG_PROP_ANIMATION_DECODER_CREATE_IOSTREAM_AUTOCLOSE_BOOLEAN     "SDL_image.animation_decoder.create.iostream.autoclose"
#define IMG_PROP_ANIMATION_DECODER_CREATE_TYPE_STRING                    "SDL_image.animation_decoder.create.type"
#define IMG_PROP_ANIMATION_DECODER_CREATE_TIMEBASE_NUMERATOR_NUMBER      "SDL_image.animation_decoder.create.timebase.numerator"
#define IMG_PROP_ANIMATION_DECODER_CREATE_TIMEBASE_DENOMINATOR_NUMBER    "SDL_image.animation_decoder.create.timebase.denominator"
#define IMG_PROP_ANIMATION_DECODER_CREATE_AVIF_MAX_THREADS_NUMBER        "SDL_image.animation_decoder.create.avif.max_threads"
#define IMG_PROP_ANIMATION_DECODER_CREATE_AVIF_ALLOW_INCREMENTAL_BOOLEAN "SDL_image.animation_decoder.create.avif.allow_incremental"
#define IMG_PROP_ANIMATION_DECODER_CREATE_AVIF_ALLOW_PROGRESSIVE_BOOLEAN "SDL_image.animation_decoder.create.avif.allow_progressive"
#define IMG_PROP_ANIMATION_DECODER_CREATE_GIF_TRANSPARENT_COLOR_INDEX_NUMBER "SDL_image.animation_encoder.create.gif.transparent_color_index"
#define IMG_PROP_ANIMATION_DECODER_CREATE_GIF_NUM_COLORS_NUMBER          "SDL_image.animation_encoder.create.gif.num_colors"</code></pre><h2>DESCRIPTION</h2>
<p>These animation types are currently supported:</p>
<p>• ANI</p>
<p>• APNG</p>
<p>• AVIFS</p>
<p>• GIF</p>
<p>• WEBP</p>
<p>These are the supported properties:</p>
<p>• <b>IMG_PROP_ANIMATION_DECODER_CREATE_FILENAME_STRING</b>: the file to load, if an SDL_IOStream isn't being used. This is required if <b>IMG_PROP_ANIMATION_DECODER_CREATE_IOSTREAM_POINTER</b> isn't set.</p>
<p>• <b>IMG_PROP_ANIMATION_DECODER_CREATE_IOSTREAM_POINTER</b>: an SDL_IOStream containing a series of images. This should not be closed until the animation decoder is closed. This is required if <b>IMG_PROP_ANIMATION_DECODER_CREATE_FILENAME_STRING</b> isn't set.</p>
<p>• <b>IMG_PROP_ANIMATION_DECODER_CREATE_IOSTREAM_AUTOCLOSE_BOOLEAN</b>: true if closing the animation decoder should also close the associated SDL_IOStream.</p>
<p>• <b>IMG_PROP_ANIMATION_DECODER_CREATE_TYPE_STRING</b>: the input file type, e.g. &quot;webp&quot;, defaults to the file extension if <b>IMG_PROP_ANIMATION_DECODER_CREATE_FILENAME_STRING</b> is set.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>props</i></dt> 
<dd>the properties of the animation decoder.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new <b>IMG_AnimationDecoder</b>, or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_CreateAnimationDecoder</b>(3), <b>IMG_CreateAnimationDecoder_IO</b>(3), <b>IMG_GetAnimationDecoderFrame</b>(3), <b>IMG_ResetAnimationDecoder</b>(3), <b>IMG_CloseAnimationDecoder</b>(3)</p>
