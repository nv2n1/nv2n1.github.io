---
title: "TTF_OpenFontWithProperties(3)"
name: "ttf_openfontwithproperties"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_openfontwithproperties/"
description: "TTF_OpenFontWithProperties – Create a font with the specified properties."
---

<p>TTF_OpenFontWithProperties – Create a font with the specified properties.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
TTF_Font * TTF_OpenFontWithProperties(SDL_PropertiesID props);
#define TTF_PROP_FONT_CREATE_FILENAME_STRING            SDL_ttf.font.create.filename"
#define TTF_PROP_FONT_CREATE_IOSTREAM_POINTER           SDL_ttf.font.create.iostream"
#define TTF_PROP_FONT_CREATE_IOSTREAM_OFFSET_NUMBER     SDL_ttf.font.create.iostream.offset"
#define TTF_PROP_FONT_CREATE_IOSTREAM_AUTOCLOSE_BOOLEAN SDL_ttf.font.create.iostream.autoclose"
#define TTF_PROP_FONT_CREATE_SIZE_FLOAT                 SDL_ttf.font.create.size"
#define TTF_PROP_FONT_CREATE_FACE_NUMBER                SDL_ttf.font.create.face"
#define TTF_PROP_FONT_CREATE_HORIZONTAL_DPI_NUMBER      SDL_ttf.font.create.hdpi"
#define TTF_PROP_FONT_CREATE_VERTICAL_DPI_NUMBER        SDL_ttf.font.create.vdpi"
#define TTF_PROP_FONT_CREATE_EXISTING_FONT              SDL_ttf.font.create.existing_font"</code></pre><h2>DESCRIPTION</h2>
<p>These are the supported properties:</p>

<p>• <b>TTF_PROP_FONT_CREATE_FILENAME_STRING</b> : <br/> the font file to open, if an SDL_IOStream isn't being used. This is <br/> required if</p>
<p><b>TTF_PROP_FONT_CREATE_IOSTREAM_POINTER</b> and</p>
<p><b>TTF_PROP_FONT_CREATE_EXISTING_FONT</b> aren't set.</p>
<p>• <b>TTF_PROP_FONT_CREATE_IOSTREAM_POINTER</b> : <br/> an SDL_IOStream containing the font to be opened. This should not be <br/> closed until the font is closed. This is required if</p>
<p><b>TTF_PROP_FONT_CREATE_FILENAME_STRING</b> and</p>
<p><b>TTF_PROP_FONT_CREATE_EXISTING_FONT</b> aren't set.</p>
<p>• <b>TTF_PROP_FONT_CREATE_IOSTREAM_OFFSET_NUMBER</b> : <br/> the offset in the iostream for the beginning of the font, defaults to 0.</p>
<p>• <b>TTF_PROP_FONT_CREATE_IOSTREAM_AUTOCLOSE_BOOLEAN</b> : <br/> true if closing the font should also close the associated SDL_IOStream.</p>
<p>• <b>TTF_PROP_FONT_CREATE_SIZE_FLOAT</b> : the <br/> point size of the font. Some .fon fonts will have several sizes embedded <br/> in the file, so the point size becomes the index of choosing which size. <br/> If the value is too high, the last indexed size will be the default.</p>
<p>• <b>TTF_PROP_FONT_CREATE_FACE_NUMBER</b> : <br/> the face index of the font, if the font contains multiple font faces.</p>
<p>• <b>TTF_PROP_FONT_CREATE_HORIZONTAL_DPI_NUMBER</b> : <br/> the horizontal DPI to use for font rendering, defaults to</p>
<p><b>TTF_PROP_FONT_CREATE_VERTICAL_DPI_NUMBER</b> if set, or 72 otherwise.</p>
<p>• <b>TTF_PROP_FONT_CREATE_VERTICAL_DPI_NUMBER</b> : <br/> the vertical DPI to use for font rendering, defaults to</p>
<p><b>TTF_PROP_FONT_CREATE_HORIZONTAL_DPI_NUMBER</b> if set, or 72 otherwise.</p>
<p>• <b>TTF_PROP_FONT_CREATE_EXISTING_FONT</b> : <br/> an optional <b>TTF_Font</b> <br/> that, if set, will be used as the font <br/> data source and the initial size and style of the new font.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>props</i></dt> 
<dd>the properties to use.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>( <b>TTF_Font</b> <br/> *) Returns a valid <b>TTF_Font</b> , or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_CloseFont</b>(3)</p>
