---
title: "blender(3)"
name: "blender"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blender/"
description: "blender – functionality for blending of image data using diofferent algorithms libAfterImage/blender.h"
---

<p><b>blender</b> - functionality for blending of image data using diofferent algorithms libAfterImage/blender.h</p>  <h2>DESCRIPTION</h2><p>Defines implemented methods for ASScanline combining, that could be passed to merge_layers() via ASImageLayer structure. Also includes functions for colorspace conversion RGB&lt;-&gt;HSV and RGB&lt;-&gt;HLS. <br/>
</p>
 <h2>SEE ALSO</h2><p>Functions : <br/> Colorspace conversion : <br/> rgb2value(), rgb2saturation(), rgb2hue(), rgb2luminance(), <br/> rgb2hsv(), rgb2hls(), hsv2rgb(), hls2rgb().</p>
<p> <br/> merge_scanline methods : <br/> alphablend_scanlines(), allanon_scanlines(), <br/> tint_scanlines(), add_scanlines(), sub_scanlines(), <br/> diff_scanlines(), darken_scanlines(), lighten_scanlines(), <br/> screen_scanlines(), overlay_scanlines(), hue_scanlines(), <br/> saturate_scanlines(), value_scanlines(), <br/> colorize_scanlines(), dissipate_scanlines().</p>
<p> <br/> useful merging function name to function translator : <br/> blend_scanlines_name2func()</p>
<p>Other libAfterImage modules : <br/> ascmap.h asfont.h asimage.h asvisual.h blender.h export.h <br/> import.h transform.h ximage.h <br/>
</p>
 <h2>AUTHOR</h2><p>Sasha Vasko &lt;sasha at aftercode dot net&gt; <br/> libAfterImage/colorspace</p>  <h2>DESCRIPTION</h2><p>RGB colorspace: each color is represented as a combination of red, green and blue values. Each value can be in 2 formats : 8 bit and 24.8 bit. 24.8 bit makes for 32bit value with lower 8 bits used as a fraction for better calculation precision.</p>
<p>HSV colorspace: each color is represented as a combination of hue, saturation and value. Hue is generally colorizing component where value represents brightness.</p>
<p>HLS colorspace: each color is represented as a combination of hue, luminance and saturation. It is analogous to HSV with value substituted by luminance, except that luminance could be both negative and positive.</p>
<p>alpha channel could be added to any of the above colorspaces. alpha channel is generally used to define transparentness of the color. libAfterImage is using ARGB colorspace as a base colorspace, and represents most colors as ARGB32 values or ASScanline scanlines of pixels. <br/> libAfterImage/rgb2value()</p> <h2>NAMErgb2value()</h2>
<p>rgb2saturation()</p>
<p>rgb2hue()</p>
<p>rgb2luminance()</p>

 <h2>SYNOPSIS</h2>
<pre><code>CARD32 rgb2value( CARD32 red, CARD32 green, CARD32 blue ); CARD32 rgb2saturation( CARD32 red, CARD32 green, CARD32 blue ); CARD32 rgb2hue( CARD32 red, CARD32 green, CARD32 blue ); CARD32 rgb2luminance (CARD32 red, CARD32 green, CARD32 blue );</code></pre><h2>INPUTS</h2>
<dl> 
<dt>red</dt> 
<dd>- 32 bit value, 16 lower bits of which represent red channel</dd> 
<dt>green</dt> 
<dd>- 32 bit value, 16 lower bits of which represent green channel</dd> 
<dt>blue</dt> 
<dd>- 32 bit value, 16 lower bits of which represent blue channel  </dd>
</dl> <h2>RETURN VALUE</h2><p>32 bit value, 16 lower bits of which represent value, saturation, hue, or luminance respectively. <br/>
</p>
 <h2>DESCRIPTION</h2><p>This functions translate RGB color into respective coordinates of HSV and HLS colorspaces. Returned hue values are in 16bit format. To translate it to and from conventional 0-360 degree range, please use : degrees2hue16() - converts conventional hue in 0-360 range into hue16 hue162degree() - converts 16bit hue value into conventional degrees. <br/> libAfterImage/rgb2hsv()</p> <h2>NAMErgb2hsv()</h2>
<p>rgb2hls()</p>

 <h2>SYNOPSIS</h2><p>CARD32 rgb2hsv( CARD32 red, CARD32 green, CARD32 blue, <br/> CARD32 *saturation, CARD32 *value ); CARD32 rgb2hls( CARD32 red, CARD32 green, CARD32 blue, <br/> CARD32 *luminance, CARD32 *saturation ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>red</dt> 
<dd>- 32 bit value, 16 lower bits of which represent red channel</dd> 
<dt>green</dt> 
<dd>- 32 bit value, 16 lower bits of which represent green channel</dd> 
<dt>blue</dt> 
<dd>- 32 bit value, 16 lower bits of which represent blue channel  </dd>
</dl> <h2>RETURN VALUE</h2><p>32 bit value, 16 lower bits of which represent hue. 32bit value pointed to by luminance, value and saturation will be set respectively to color luminance, value and saturation. <br/>
</p>
 <h2>DESCRIPTION</h2><p>This functions translate RGB color into full set of HSV and HLS coordinates at once. These functions work faster then separate translation into each channel. <br/> libAfterImage/hsv2rgb()</p> <h2>NAMEhsv2rgb()</h2>
<p>hls2rgb()</p>

 <h2>SYNOPSIS</h2><p>void hsv2rgb( CARD32 hue, CARD32 saturation, CARD32 value, <br/> CARD32 *red, CARD32 *green, CARD32 *blue); void hls2rgb( CARD32 hue, CARD32 luminance, CARD32 saturation, <br/> CARD32 *red, CARD32 *green, CARD32 *blue); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>hue</dt> 
<dd>- 32 bit value, 16 lower bits of which represent hue.</dd> 
<dt>saturation</dt> 
<dd>- 32 bit value, 16 lower bits of which represent saturation.</dd> 
<dt>value</dt> 
<dd>- 32 bit value, 16 lower bits of which represent value.</dd> 
<dt>luminance</dt> 
<dd>- 32 bit value, 16 lower bits of which represent luminance.  </dd>
</dl> <h2>RETURN VALUE</h2><p>32bit value pointed to by red, green and blue will be set respectively to RGB color channels. <br/>
</p>
 <h2>DESCRIPTION</h2><p>This functions performs reverse translation from HSV and HSL to RGB color <br/> libAfterImage/merge_scanline</p> <h2>NAMEalphablend_scanlines()</h2>
<p>- combines top and bottom RGB components based on alpha channel value: bottom = bottom*(255-top_alpha)+top*top_alpha; allanon_scanlines() - averages each pixel between two scanlines. This method has been first implemented by Ethan Fisher aka allanon as mode 130: bottom = (bottom+top)/2; tint_scanlines() - tints bottom scanline with top scanline( with saturation to prevent overflow) : bottom = (bottom*(top/2))/32768; add_scanlines() - adds top scanline to bottom scanline with saturation to prevent overflow: bottom = bottom+top; sub_scanlines() - substrates top scanline from bottom scanline with saturation to prevent overflow: bottom = bottom-top; diff_scanlines() - for each pixel calculates absolute difference between bottom and top color value : bottom = (bottom&gt;top)?bottom-top:top-bottom; darken_scanlines() - substitutes each pixel with minimum color value of top and bottom : bottom = (bottom&gt;top)?top:bottom; lighten_scanlines() - substitutes each pixel with maximum color value of top and bottom : bottom = (bottom&gt;top)?bottom:top; screen_scanlines() - some weird merging algorithm taken from GIMP; overlay_scanlines() - some weird merging algorithm taken from GIMP; hue_scanlines() - substitute hue of bottom scanline with hue of top scanline; saturate_scanlines() - substitute saturation of bottom scanline with the saturation of top scanline; value_scanlines() - substitute value of bottom scanline with the value of top scanline; colorize_scanlines() - combine luminance of bottom scanline with hue and saturation of top scanline; dissipate_scanlines()- randomly alpha-blend bottom and top scanlines, using alpha value of top scanline as a threshold for random values.</p>
 <h2>SYNOPSIS</h2><p>void alphablend_scanlines( ASScanline *bottom, ASScanline *top, int ); void allanon_scanlines ( ASScanline *bottom, ASScanline *top, int ); void tint_scanlines ( ASScanline *bottom, ASScanline *top, int ); void add_scanlines ( ASScanline *bottom, ASScanline *top, int ); void sub_scanlines ( ASScanline *bottom, ASScanline *top, int ); void diff_scanlines ( ASScanline *bottom, ASScanline *top, int ); void darken_scanlines ( ASScanline *bottom, ASScanline *top, int ); void lighten_scanlines ( ASScanline *bottom, ASScanline *top, int ); void screen_scanlines ( ASScanline *bottom, ASScanline *top, int ); void overlay_scanlines ( ASScanline *bottom, ASScanline *top, int ); void hue_scanlines ( ASScanline *bottom, ASScanline *top, int ); void saturate_scanlines ( ASScanline *bottom, ASScanline *top, int ); void value_scanlines ( ASScanline *bottom, ASScanline *top, int ); void colorize_scanlines ( ASScanline *bottom, ASScanline *top, int ); void dissipate_scanlines ( ASScanline *bottom, ASScanline *top, int ); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>bottom</dt> 
<dd>- pointer to the ASScanline that will be overalayed</dd> 
<dt>top</dt> 
<dd>- pointer to ASScanline that will overlay bottom.  </dd>
</dl> <h2>DESCRIPTION</h2><p>This functions accept 2 scanlines as an arguments stored in ASScanline structures with data in 24.8 format. Merging operation is performed on these scanlines and result is stored in bottom ASScanline. The following are merging methods used in each function : <br/> libAfterImage/blend_scanlines_name2func()</p> <h2>NAMEblend_scanlines_name2func()</h2>
<p>list_scanline_merging()</p>

 <h2>SYNOPSIS</h2><p>merge_scanlines_func blend_scanlines_name2func( const char *name ); void list_scanline_merging(FILE* stream, const char *format); <br/>
</p>
 <h2>INPUTS</h2>
<dl> 
<dt>name</dt> 
<dd>- string, identifying scanline merging function.  </dd>
</dl> <h2>RETURN VALUE</h2><p>returns pointer to the scanline merging function on succes. NULL on failure. <br/>
</p>
 <h2>DESCRIPTION</h2><p>blend_scanlines_name2func() will strip leading whitespaces off of the supplied name, and then will attempt to match it against the list of names of merging functions. It will then return pointer to the function with matching name. list_scanline_merging() simply prints out description of implemented blending/merging methods onto the supplied stream, in supplied format. Format must include 2 string specs, like so : &quot;%s - %s&quot; where first one will be substituted to short method name, and second - description <br/>
</p>
