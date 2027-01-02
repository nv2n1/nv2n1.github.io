---
title: "IMG_CreateAnimationEncoderWithProperties(3)"
name: "img_createanimationencoderwithproperties"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_createanimationencoderwithproperties/"
description: "IMG_CreateAnimationEncoderWithProperties – Create an animation encoder with the specified properties."
---

<p>IMG_CreateAnimationEncoderWithProperties – Create an animation encoder with the specified properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
IMG_AnimationEncoder * IMG_CreateAnimationEncoderWithProperties(SDL_PropertiesID props);
#define IMG_PROP_ANIMATION_ENCODER_CREATE_FILENAME_STRING                "SDL_image.animation_encoder.create.filename"
#define IMG_PROP_ANIMATION_ENCODER_CREATE_IOSTREAM_POINTER               "SDL_image.animation_encoder.create.iostream"
#define IMG_PROP_ANIMATION_ENCODER_CREATE_IOSTREAM_AUTOCLOSE_BOOLEAN     "SDL_image.animation_encoder.create.iostream.autoclose"
#define IMG_PROP_ANIMATION_ENCODER_CREATE_TYPE_STRING                    "SDL_image.animation_encoder.create.type"
#define IMG_PROP_ANIMATION_ENCODER_CREATE_QUALITY_NUMBER                 "SDL_image.animation_encoder.create.quality"
#define IMG_PROP_ANIMATION_ENCODER_CREATE_TIMEBASE_NUMERATOR_NUMBER      "SDL_image.animation_encoder.create.timebase.numerator"
#define IMG_PROP_ANIMATION_ENCODER_CREATE_TIMEBASE_DENOMINATOR_NUMBER    "SDL_image.animation_encoder.create.timebase.denominator"
#define IMG_PROP_ANIMATION_ENCODER_CREATE_AVIF_MAX_THREADS_NUMBER        "SDL_image.animation_encoder.create.avif.max_threads"
#define IMG_PROP_ANIMATION_ENCODER_CREATE_AVIF_KEYFRAME_INTERVAL_NUMBER  "SDL_image.animation_encoder.create.avif.keyframe_interval"
#define IMG_PROP_ANIMATION_ENCODER_CREATE_GIF_USE_LUT_BOOLEAN            "SDL_image.animation_encoder.create.gif.use_lut"</code></pre><h2>DESCRIPTION</h2>
<p>These animation types are currently supported:</p>
<p>• ANI</p>
<p>• APNG</p>
<p>• AVIFS</p>
<p>• GIF</p>
<p>• WEBP</p>
<p>These are the supported properties:</p>
<p>• <b>IMG_PROP_ANIMATION_ENCODER_CREATE_FILENAME_STRING</b>: the file to save, if an SDL_IOStream isn't being used. This is required if <b>IMG_PROP_ANIMATION_ENCODER_CREATE_IOSTREAM_POINTER</b> isn't set.</p>
<p>• <b>IMG_PROP_ANIMATION_ENCODER_CREATE_IOSTREAM_POINTER</b>: an SDL_IOStream that will be used to save the stream. This should not be closed until the animation encoder is closed. This is required if <b>IMG_PROP_ANIMATION_ENCODER_CREATE_FILENAME_STRING</b> isn't set.</p>
<p>• <b>IMG_PROP_ANIMATION_ENCODER_CREATE_IOSTREAM_AUTOCLOSE_BOOLEAN</b>: true if closing the animation encoder should also close the associated SDL_IOStream.</p>
<p>• <b>IMG_PROP_ANIMATION_ENCODER_CREATE_TYPE_STRING</b>: the output file type, e.g. &quot;webp&quot;, defaults to the file extension if <b>IMG_PROP_ANIMATION_ENCODER_CREATE_FILENAME_STRING</b> is set.</p>
<p>• <b>IMG_PROP_ANIMATION_ENCODER_CREATE_QUALITY_NUMBER</b>: the compression quality, in the range of 0 to 100. The higher the number, the higher the quality and file size. This defaults to a balanced value for compression and quality.</p>
<p>• <b>IMG_PROP_ANIMATION_ENCODER_CREATE_TIMEBASE_NUMERATOR_NUMBER</b>: the numerator of the fraction used to multiply the pts to convert it to seconds. This defaults to 1.</p>
<p>• <b>IMG_PROP_ANIMATION_ENCODER_CREATE_TIMEBASE_DENOMINATOR_NUMBER</b>: the denominator of the fraction used to multiply the pts to convert it to seconds. This defaults to 1000.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>props</i></dt> 
<dd>the properties of the animation encoder.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new <b>IMG_AnimationEncoder</b>, or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_CreateAnimationEncoder</b>(3), <b>IMG_CreateAnimationEncoder_IO</b>(3), <b>IMG_AddAnimationEncoderFrame</b>(3), <b>IMG_CloseAnimationEncoder</b>(3)</p>
