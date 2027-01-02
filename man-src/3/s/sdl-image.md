---
title: "SDL::Image(3)"
name: "sdl-image"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-image/"
description: "SDL::Image – Bindings for the SDL_Image library"
---

<p>SDL::Image – Bindings for the SDL_Image library</p> <h2>DESCRIPTION</h2>
<p>SDL::Image allows you to load many different format of images into memory as an SDL::Surface.</p> <h2>CATEGORY</h2>
<p>Image</p> <h2>SUPPORTED FORMATS</h2>
<p>The following types are supported:</p>
<dl> 
<dt>TGA</dt> 
<dd>TrueVision Targa (MUST have .tga)</dd> 
<dt>BMP</dt> 
<dd>Windows Bitmap(.bmp)</dd> 
<dt>PNM</dt> 
<dd>Portable Anymap (.pnm) .pbm = Portable BitMap (mono) .pgm = Portable GreyMap (256 greys) .ppm = Portable PixMap (full color)</dd> 
<dt>XPM</dt> 
<dd>X11 Pixmap (.xpm) can be #included directly in code This is NOT the same as XBM(X11 Bitmap) format, which is for monocolor images.</dd> 
<dt>XCF</dt> 
<dd>GIMP native (.xcf) (XCF = eXperimental Computing Facility?) This format is always changing, and since there's no library supplied by the GIMP project to load XCF, the loader may frequently fail to load much of any image from an XCF file. It's better to load this in GIMP and convert to a better supported image format.</dd> 
<dt>PCX</dt> 
<dd>ZSoft IBM PC Paintbrush (.pcx)</dd> 
<dt>GIF</dt> 
<dd>CompuServe Graphics Interchange Format (.gif)</dd> 
<dt>JPG</dt> 
<dd>Joint Photographic Experts Group JFIF format (.jpg or .jpeg)</dd> 
<dt>TIF</dt> 
<dd>Tagged Image File Format (.tif or .tiff)</dd> 
<dt>LBM</dt> 
<dd>Interleaved Bitmap (.lbm or .iff) FORM : ILBM or PBM(packed bitmap), HAM6, HAM8, and 24bit types are not supported.</dd> 
<dt>PNG</dt> 
<dd>Portable Network Graphics (.png)</dd> 
<dt>XV</dt> 
 
<dt>ICO</dt> 
 
<dt>CUR</dt> 

</dl> <h2>LOADING METHODS</h2> <h3>load</h3>
<pre> my $surface = SDL::Image::load( $file );
</pre>
<p>$file Image file name to load a surface from.</p>
<p>Load file for use as an image in a new SDL::Surface. This actually calls SDL::Image::load_typed_rw, with the file extension used as the type string. This can load all supported image files, including TGA as long as the filename ends with &quot;.tga&quot;. It is best to call this outside of event loops, and rather keep the loaded images around until you are really done with them, as disk speed and image conversion to a surface is not that speedy.</p>
<p><b>Note</b>: If the image format loader requires initialization, it will attempt to do that the first time it is needed if you have not already called SDL::Image::init to load support for your image format.</p>
<p><b>Note</b>: If the image format supports a transparent pixel, SDL::Image will set the colorkey for the surface. You can enable RLE acceleration on the surface afterwards by calling:</p>
<p>SDL::Video::set_color_key</p>

<pre>  my $image = SDL::Image::load( $some_png_file );
  SDL::Video::set_color_key($image, SDL_RLEACCEL, $image-&gt;format-&gt;colorkey);
</pre>
<p><i>Return</i></p>
<p>An image as a SDL::Surface. NULL is returned on errors, such as no support built for the image, or a file reading error. Use SDL::get_error to get cause of error.</p> <h3>load_typed_rw</h3>
<pre>  SDL::Image::load_typed_rw($src, $freesrc, $type);
</pre>
<dl> 
<dt>src</dt> 
<dd>The source SDL::RWops as a pointer. The image is loaded from this.</dd> 
<dt>freesrc</dt> 
<dd>A non-zero value mean is will automatically close/free the src for you. Since SDL Perl cannot handle the memory inside this function you would most likely want 1 here.</dd> 
<dt>type</dt> 
<dd>A string that indicates which format type to interpret the image as. <p>Here is a list of the currently recognized strings (case is not important):</p> </dd>
</dl> <dl> 
<dt>&quot;BMP&quot;</dt> 
 
<dt>&quot;CUR&quot;</dt> 
 
<dt>&quot;GIF&quot;</dt> 
 
<dt>&quot;ICO&quot;</dt> 
 
<dt>&quot;JPG&quot;</dt> 
 
<dt>&quot;LBM&quot;</dt> 
 
<dt>&quot;PCX&quot;</dt> 
 
<dt>&quot;PNG&quot;</dt> 
 
<dt>&quot;PNM&quot;</dt> 
 
<dt>&quot;TGA&quot;</dt> 
 
<dt>&quot;TIF&quot;</dt> 
 
<dt>&quot;XCF&quot;</dt> 
 
<dt>&quot;XPM&quot;</dt> 
 
<dt>&quot;XV&quot;</dt> 

</dl> 
<p>Load src for use as a surface. This can load all supported image formats. This method does not guarantee that the format specified by type is the format of the loaded image, except in the case when TGA format is specified (or any other non-magicable format in the future). Using SDL_RWops is not covered here, but they enable you to load from almost any source.</p>
<p><b>Note</b>: If the image format loader requires initialization, it will attempt to do that the first time it is needed if you have not already called SDL::Image::init to load support for your image format.</p>
<p><b>Note</b>: If the image format supports a transparent pixel, SDL::Image will set the colorkey for the surface. You can enable RLE acceleration on the surface afterwards by calling: SDL::Video::set_color_key</p>
<p><i>Transparency</i></p>

<pre>  use SDL;
  use SDL::RWOps;
  use SDL::Image;
  my $file2 = SDL::RWOps-&gt;new_file(&quot;test/data/menu.png&quot;, &quot;rb&quot;);
  my $image = SDL::Image::load_typed_rw($file2, 1, &quot;PNG&quot;);
  SDL::Video::set_color_key($image, SDL_RLEACCEL, $image-&gt;format-&gt;colorkey);
</pre>
<p><i>Return</i></p>
<p>The image as a new SDL::Surface. NULL is returned on errors.</p> <h3>is_[TYPE]</h3>
<p>Test for valid, supported image files:</p>
<dl> 
<dt>is_ICO</dt> 
 
<dt>is_CUR</dt> 
 
<dt>is_PNG</dt> 
 
<dt>is_BMP</dt> 
 
<dt>is_GIF</dt> 
 
<dt>is_JPG</dt> 
 
<dt>is_LBM</dt> 
 
<dt>is_PCX</dt> 
 
<dt>is_PNM</dt> 
 
<dt>is_TIF</dt> 
 
<dt>is_XCF</dt> 
 
<dt>is_XPM</dt> 
 
<dt>is_XV</dt> 

</dl>
<p>These functions take a SDL::RWOps as a parameter.</p>
<p><i>Return</i></p>
<p>1 if the image is a valid [TYPE] and the [TYPE] format support is compiled into SDL_image. 0 is returned otherwise.</p>
<p><i>Example</i></p>

<pre> use SDL::RWOps;
 use SDL::Image;
 my $file = SDL::RWOps-&gt;new_file(&quot;file&quot;, &quot;rb&quot;);
 
 print &quot;Image is BMP&quot; if ( SDL::is_BMP );
</pre> <h3>load_[TYPE]_rw</h3>
<p>Specific loader for known formats:</p>
<dl> 
<dt>load_ICO_rw</dt> 
 
<dt>load_CUR_rw</dt> 
 
<dt>load_PNG_rw</dt> 
 
<dt>load_BMP_rw</dt> 
 
<dt>load_GIF_rw</dt> 
 
<dt>load_JPG_rw</dt> 
 
<dt>load_LBM_rw</dt> 
 
<dt>load_PCX_rw</dt> 
 
<dt>load_PNM_rw</dt> 
 
<dt>load_TIF_rw</dt> 
 
<dt>load_XCF_rw</dt> 
 
<dt>load_XPM_rw</dt> 
 
<dt>load_XV_rw</dt> 

</dl>
<p>These functions take a SDL::RWop as a parameter</p>
<p><i>Return</i></p>
<p>The image as a new SDL::Surface. NULL is returned on errors, like if the [TYPE] is not supported, or a read error.</p>
<p><i>Example</i></p>

<pre> use SDL;
 use SDL::RWOps;
 use SDL::Image;
 my $file = SDL::RWOps-&gt;new_file(&quot;file.png&quot;, &quot;rb&quot;);  
 my $image = SDL::Image::load_PNG_rw($file);
 
 die SDL::get_error if (!$image);
</pre> <h3>read_XPM_from_array</h3>
<pre> my $picture = SDL::Image::read_XPM_from_array(\@XPM, $width);
</pre>
<p>This functions takes the reference of an array in the valid @XPM format. Also the $width of the XPM image.</p>
<p><i>Return</i></p>
<p>The image as a new SDL::Surface. NULL is returned on errors, like if XPM is not supported, or a read error.</p>
<p><i>Example</i></p>

<pre>        my @XPM= (
        '30 30 9 1',
        '       c #FFFFFF',
        '.      c #EFEFEF',
        '+      c #CFCFCF',
        '@      c #9F9F9F',
        '#      c #808080',
        '$      c #505050',
        '%      c #202020',
        '&amp;      c #000000',
        '*      c #303030',
        '                              ',
        '                              ',
        '                              ',
        '                              ',
        '                              ',
        '                              ',
        '                              ',
        '                              ',
        '                              ',
        '           .+@##@+.           ',
        '          .@$%&amp;&amp;%$@.          ',
        '         .@*&amp;&amp;&amp;&amp;&amp;&amp;*@.         ',
        '         +$&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;$+         ',
        '         @%&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;%@         ',
        '         #&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;#         ',
        '         #&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;#         ',
        '         @%&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;%@         ',
        '         +$&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;$+         ',
        '         .@*&amp;&amp;&amp;&amp;&amp;&amp;*@.         ',
        '          .@$%&amp;&amp;%$@.          ',
        '           .+@##@+.           ',
        '                              ',
        '                              ',
        '                              ',
        '                              ',
        '                              ',
        '                              ',
        '                              ',
        '                              ',
        '                              ',);
        
        my $picture = SDL::Image::read_XPM_from_array(\@XPM, 30);
</pre> <h2>MISC METHODS</h2> <h3>linked_version</h3>
<p>Provides the version of linked sdl_image library.</p>
<p><i>Return</i></p>
<p>Returns a SDL::Version object</p>
<p><i>Example</i></p>

<pre>        my $version = SDL::Image::linked_version();
        print $version-&gt;major.' '.$version-&gt;minor.' '.$version-&gt;patch;
</pre> <h3>init</h3>
<p><b>For version SDL_image 1.2.10 and up</b></p>
<p><i>Flags</i></p>
<p>bitwise OR'd set of image formats to support by loading a library now. The values you may OR together to pass in are:</p>
<dl> 
<dt>IMG_INIT_JPG</dt> 
 
<dt>IMG_INIT_PNG</dt> 
 
<dt>IMG_INIT_TIF</dt> 

</dl>
<p>Initialize by loading support as indicated by the flags, or at least return success if support is already loaded. You may call this multiple times, which will actually require you to call IMG_Quit just once to clean up. You may call this function with a 0 to retrieve whether support was built-in or not loaded yet.</p>
<p><b>Note</b>: to load JPG, PNG, and/or TIF images you can call IMG_Init with the right IMG_INIT_* flags OR'd together before you program gets busy, to prevent a later hiccup while it loads the library, and to check that you do have the support that you need before you try and use it.</p>
<p><b>Note</b>: No initialization is needed nor performed when using the SDL::Image::is_JPG, SDL::Image::is_PNG, and SDL::Image::is_TIF functions.</p>
<p><b>Note</b>: this function does not always set the error string, so do not depend on SDL::Image::get_error being meaningful all the time.</p>
<p><i>Return</i></p>
<p>A bitmask of all the currently inited image loaders.</p>
<p><i>Example</i></p>

<pre>  use SDL::Image;
  my $flags = IMG_INIT_JPG | IMG_INIT_PNG | IMG_INIT_JPG;
  my $inited = SDL::Image::init($flags);
</pre> <h3>quit</h3>
<p><b>For version SDL_image 1.2.10 and up</b></p>
<p>This function cleans up all dynamically loaded library handles, freeing memory. If support is required again it will be initialized again, either by SDL::Image::init or loading an image with dynamic support required. You may call this function when SDL::Image::load functions are no longer needed for the JPG, PNG, and TIF image formats. You only need to call this function once, no matter how many times SDL::Image::init was called.</p>
<p><i>Example</i></p>

<pre> use SDL::Image;
 SDL::Image::init(IMG_INIT_JPG); #loads JPG support
 SDL::Image::load(&quot;file.png&quot;); #loads PNG support
 SDL::Image::quit(); #unloads everything
</pre> <h3>set_error</h3>
<p>Same as SDL::set_error</p> <h3>get_error</h3>
<p>Same as SDL::get_error</p> <h2>SEE ALSO</h2>
<p>SDL, SDL::Surface, SDL::Video, SDL::RWOps</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
