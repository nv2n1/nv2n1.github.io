---
title: "Imager::Transformations(3)"
name: "imager-transformations"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-transformations/"
description: "Imager::Transformations – Simple transformations of one image into another."
---

<p>Imager::Transformations – Simple transformations of one image into another.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Imager;
  $newimg = $img-&gt;copy();
  $newimg = $img-&gt;scale(xpixels=&gt;400, qtype =&gt; 'mixing');
  $newimg = $img-&gt;scale(xpixels=&gt;400, ypixels=&gt;400);
  $newimg = $img-&gt;scale(xpixels=&gt;400, ypixels=&gt;400, type=&gt;'min');
  $newimg = $img-&gt;scale(scalefactor=&gt;0.25);
  $newimg = $img-&gt;scaleX(pixels=&gt;400);
  $newimg = $img-&gt;scaleX(scalefactor=&gt;0.25);
  $newimg = $img-&gt;scaleY(pixels=&gt;400);
  $newimg = $img-&gt;scaleY(scalefactor=&gt;0.25);
  $newimg = $img-&gt;crop(left=&gt;50, right=&gt;100, top=&gt;10, bottom=&gt;100); 
  $newimg = $img-&gt;crop(left=&gt;50, top=&gt;10, width=&gt;50, height=&gt;90);
  $dest-&gt;paste(left=&gt;40,top=&gt;20,img=&gt;$logo);
  $img-&gt;rubthrough(src=&gt;$srcimage,tx=&gt;30, ty=&gt;50);
  $img-&gt;rubthrough(src=&gt;$srcimage,tx=&gt;30, ty=&gt;50,
                   src_minx=&gt;20, src_miny=&gt;30,
                   src_maxx=&gt;20, src_maxy=&gt;30);
  $img-&gt;compose(src =&gt; $src, tx =&gt; 30, ty =&gt; 20, combine =&gt; 'color');
  $img-&gt;compose(src =&gt; $src, tx =&gt; 30, ty =&gt; 20, combine =&gt; 'color');
                mask =&gt; $mask, opacity =&gt; 0.5);
  $img-&gt;flip(dir=&gt;"h");       # horizontal flip
  $img-&gt;flip(dir=&gt;"vh");      # vertical and horizontal flip
  $newimg = $img-&gt;copy-&gt;flip(dir=&gt;"v"); # make a copy and flip it vertically
  my $rot20 = $img-&gt;rotate(degrees=&gt;20);
  my $rotpi4 = $img-&gt;rotate(radians=&gt;3.14159265/4);
  # Convert image to gray
  $new = $img-&gt;convert(preset=&gt;'grey');          
  # Swap red/green channel  
  $new = $img-&gt;convert(matrix=&gt;[ [ 0, 1, 0 ],
                                 [ 1, 0, 0 ],
                                 [ 0, 0, 1 ] ]);
  # build an image using channels from multiple input images
  $new = $img-&gt;combine(src =&gt; [ $im1, $im2, $im3 ]);
  $new = $img-&gt;combine(src =&gt; [ $im1, $im2, $im3 ],
                       channels =&gt; [ 2, 1, 0 ]);
  # limit the range of red channel from 0..255 to 0..127
  @map = map { int( $_/2 } 0..255;
  $img-&gt;map( red=&gt;\@map );
  # Apply a Gamma of 1.4
  my $gamma = 1.4;
  my @map = map { int( 0.5 + 255*($_/255)**$gamma ) } 0..255;
  $img-&gt;map(all=&gt;\@map);  # inplace conversion</code></pre><h2>DESCRIPTION</h2>
<p>The methods described in Imager::Transformations fall into two categories. Either they take an existing image and modify it in place, or they return a modified copy.</p>
<p>Functions that modify inplace are flip(), paste(), rubthrough() and compose(). If the original is to be left intact it's possible to make a copy and alter the copy:</p>

<pre>  $flipped = $img-&gt;copy()-&gt;flip(dir=&gt;'h');
</pre> <h3>Image copying/resizing/cropping/rotating</h3>
<p>A list of the transformations that do not alter the source image follows:</p>
<dl> 
<dt><b>copy()</b></dt> 
<dd>To create a copy of an image use the copy() method. This is useful if you want to keep an original after doing something that changes the image.  <pre>  $newimg = $orig-&gt;copy();
    </pre> </dd> 
<dt><b>scale()</b></dt> 
<dd>To scale an image so proportions are maintained use the &quot;$img-&gt;scale()&quot; method. if you give either a &quot;xpixels&quot; or &quot;ypixels&quot; parameter they will determine the width or height respectively. If both are given the one resulting in a larger image is used, unless you set the &quot;type&quot; parameter to 'min'. example: $img is 700 pixels wide and 500 pixels tall.  <pre>  $newimg = $img-&gt;scale(xpixels=&gt;400); # 400x285
  $newimg = $img-&gt;scale(ypixels=&gt;400); # 560x400
  $newimg = $img-&gt;scale(xpixels=&gt;400,ypixels=&gt;400); # 560x400
  $newimg = $img-&gt;scale(xpixels=&gt;400,ypixels=&gt;400,type=&gt;'min'); # 400x285
  $newimg = $img-&gt;scale(xpixels=&gt;400, ypixels=&gt;400),type=&gt;'nonprop'); # 400x400
  $newimg = $img-&gt;scale(scalefactor=&gt;0.25); 175x125 
  $newimg = $img-&gt;scale(); # 350x250
    </pre> <p>If you want to create low quality previews of images you can pass &quot;qtype=&gt;'preview'&quot; to scale and it will use nearest neighbor sampling instead of filtering. It is much faster but also generates worse looking images - especially if the original has a lot of sharp variations and the scaled image is by more than 3-5 times smaller than the original.</p> </dd>
</dl> <ul> <li>&quot;xpixels&quot;, &quot;ypixels&quot; - desired size of the scaled image. The &quot;type&quot; parameter controls whether the larger or smaller of the two possible sizes is chosen, or if the image is scaled non-proportionally.</li> <li>&quot;constrain&quot; - an Image::Math::Constrain object defining the way in which the image size should be constrained.</li> <li>&quot;scalefactor&quot; - if none of &quot;xpixels&quot;, &quot;ypixels&quot;, &quot;xscalefactor&quot;, &quot;yscalefactor&quot; or &quot;constrain&quot; is supplied then this is used as the ratio to scale by. Default: 0.5.</li> <li>&quot;xscalefactor&quot;, &quot;yscalefactor&quot; - if both are supplied then the image is scaled as per these parameters, whether this is proportionally or not. New in Imager 0.54.</li> <li>&quot;type&quot; - when both &quot;xpixels&quot; and &quot;ypixels&quot; are supplied and do not scale the image proportionally &quot;type&quot; controls whether the larger or smaller of the two possible sizes is chosen, or whether the resulting image is stretched. <p>Possible values are:</p> </li>
</ul> <ul> <li>&quot;min&quot; - the smaller of the two possible sizes is chosen.</li> <li>&quot;max&quot; - the larger of the two possible sizes is chosen. This is the default.</li> <li>&quot;nonprop&quot; - allow non-proportional scaling.</li>
</ul> <p><b>scale()</b> will fail if &quot;type&quot; is set to some other value.</p>
<p>For example, if the original image is 400 pixels wide by 200 pixels high and &quot;xpixels&quot; is set to 300, and &quot;ypixels&quot; is set to 160:</p>

<pre>  # $image is 400x200
  my $scaled = $image-&gt;scale(xpixels =&gt; 300, ypixels =&gt; 160, type =&gt; $type);
</pre>
<p>then scaling to 300x160 would distort the message, making it look stretched vertically.</p>
<p>Scaling to 300 x 150, based on &quot;xpixels&quot; or 320 x 160 based on &quot;ypixels&quot; prevents any stretching, preserving a ratio of two to one for width to height.</p>
<p>When &quot;type&quot; is &quot;min&quot; the result is the smaller 300 x 150 image, when &quot;type&quot; is &quot;max&quot; the result is the larger 320 x 160 image. &quot;nonprop&quot; doesn't attempt to scale proportionally at all, producing a 300 x 160 image.</p> <dl> 
<dt>•</dt> 
<dd>&quot;qtype&quot; - defines the quality of scaling performed. Possible values are:</dd>
</dl> <ul> <li>&quot;normal&quot; - high quality scaling. This is the default.</li> <li>&quot;preview&quot; - lower quality. When scaling down this will skip input pixels, eg. scaling by 0.5 will skip every other pixel. When scaling up this will duplicate pixels.</li> <li>&quot;mixing&quot; - implements the mixing algorithm implemented by <i>pnmscale</i>. This retains more detail when scaling down than &quot;normal&quot;. When scaling down this proportionally accumulates sample data from the pixels, resulting in a proportional mix of all of the pixels. When scaling up this will mix pixels when the sampling grid crosses a pixel boundary but will otherwise copy pixel values.</li>
</ul> <p><b>scale()</b> will fail if &quot;qtype&quot; is set to some other value.</p>
<p>&quot;preview&quot; is faster than &quot;mixing&quot; which is much faster than &quot;normal&quot;.</p> <p>To scale an image on a given axis without maintaining proportions, it is best to call the <b>scaleX()</b> and <b>scaleY()</b> methods with the required dimensions. eg.</p>

<pre>  my $scaled = $img-&gt;scaleX(pixels=&gt;400)-&gt;scaleY(pixels=&gt;200);
</pre>
<p>From Imager 0.54 you can scale without maintaining proportions either by supplying both the &quot;xscalefactor&quot; and &quot;yscalefactor&quot; arguments:</p>

<pre>  my $scaled = $img-&gt;scale(xscalefactor =&gt; 0.5, yscalefactor =&gt; 0.67);
</pre>
<p>or by supplying &quot;xpixels&quot; and &quot;ypixels&quot; and setting &quot;type&quot; to &lt;nonprop&gt;:</p>

<pre>  my $scaled = $im-&gt;scale(xpixels =&gt; 200, ypixels =&gt; 200, type =&gt; 'nonprop');
</pre>
<p>Returns a new scaled image on success. The source image is not modified.</p>
<p>Returns false on failure, check the <b>errstr()</b> method for the reason for failure.</p>
<p>A mandatory warning is produced if <b>scale()</b> is called in void context.</p>

<pre>  # setup
  my $image = Imager-&gt;new;
  $image-&gt;read(file =&gt; 'somefile.jpg')
    or die $image-&gt;errstr;
  # all full quality unless indicated otherwise
  # half the size:
  my $half = $image-&gt;scale;
  # double the size
  my $double = $image-&gt;scale(scalefactor =&gt; 2.0);
  # so a 400 x 400 box fits in the resulting image:
  my $fit400x400inside = $image-&gt;scale(xpixels =&gt; 400, ypixels =&gt; 400);
  my $fit400x400inside2 = $image-&gt;scale(xpixels =&gt; 400, ypixels =&gt; 400,
                                        type=&gt;'max');
  # fit inside a 400 x 400 box
  my $inside400x400 = $image-&gt;scale(xpixels =&gt; 400, ypixels =&gt; 400,
                              type=&gt;'min');
  # make it 400 pixels wide or high
  my $width400 = $image-&gt;scale(xpixels =&gt; 400);
  my $height400 = $image-&gt;scale(ypixels =&gt; 400);
  # low quality scales:
  # to half size
  my $low = $image-&gt;scale(qtype =&gt; 'preview');
  # mixing method scale
  my $mixed = $image-&gt;scale(qtype =&gt; 'mixing', scalefactor =&gt; 0.1);
  # using an Image::Math::Constrain object
  use Image::Math::Constrain;
  my $constrain = Image::Math::Constrain-&gt;new(800, 600);
  my $scaled = $image-&gt;scale(constrain =&gt; $constrain);
  # same as Image::Math::Constrain version
  my $scaled2 = $image-&gt;scale(xpixels =&gt; 800, ypixels =&gt; 600, type =&gt; 'min');
</pre> <dl> 
<dt><b>scaleX()</b></dt> 
<dd><b>scaleX()</b> will scale along the X dimension, return a new image with the new width:  <pre>  my $newimg = $img-&gt;scaleX(pixels=&gt;400); # 400x500
  $newimg = $img-&gt;scaleX(scalefactor=&gt;0.25) # 175x500
    </pre> </dd>
</dl> <ul> <li>&quot;scalefactor&quot; - the amount to scale the X axis. Ignored if &quot;pixels&quot; is provided. Default: 0.5.</li> <li>&quot;pixels&quot; - the new width of the image.</li>
</ul> <p>Returns a new scaled image on success. The source image is not modified.</p>
<p>Returns false on failure, check the <b>errstr()</b> method for the reason for failure.</p>
<p>A mandatory warning is produced if <b>scaleX()</b> is called in void context.</p> <dl> 
<dt><b>scaleY()</b></dt> 
<dd><b>scaleY()</b> will scale along the Y dimension, return a new image with the new height:  <pre>  $newimg = $img-&gt;scaleY(pixels=&gt;400); # 700x400
  $newimg = $img-&gt;scaleY(scalefactor=&gt;0.25) # 700x125
    </pre> </dd>
</dl> <ul> <li>&quot;scalefactor&quot; - the amount to scale the Y axis. Ignored if &quot;pixels&quot; is provided. Default: 0.5.</li> <li>&quot;pixels&quot; - the new height of the image.</li>
</ul> <p>Returns a new scaled image on success. The source image is not modified.</p>
<p>Returns false on failure, check the <b>errstr()</b> method for the reason for failure.</p>
<p>A mandatory warning is produced if <b>scaleY()</b> is called in void context.</p> <dl> 
<dt><b>scale_calculate()</b></dt> 
<dd>Performs the same calculations that the <b>scale()</b> method does to calculate the scaling factors from the parameters you pass. <p><b>scale_calculate()</b> can be called as an object method, or as a class method.</p> <p>Takes the following parameters over <b>scale()</b>:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>&quot;width&quot;, &quot;height&quot; - the image width and height to base the scaling on. Required if <b>scale_calculate()</b> is called as a class method. If called as an object method these default to the image width and height respectively.</dd>
</dl> <p>You might use <b>scale_calculate()</b> as a class method when generating an HTML &quot;IMG&quot; tag, for example.</p>
<p>Returns an empty list on failure.</p>
<p>Returns a list containing horizontal scale factor, vertical scale factor, new width, new height, on success.</p>

<pre>  my ($x_scale, $y_scale, $new_width, $new_height) =
        Imager-&gt;scale_calculate(width =&gt; 1024, height =&gt; 768,
                                ypixels =&gt; 180, type =&gt; 'min');
  my ($x_scale, $y_scale, $new_width, $new_height) =
        $img-&gt;scale_calculate(xpixels =&gt; 200, type =&gt; 'min');
</pre> <dl> 
<dt><b>crop()</b></dt> 
<dd>Another way to resize an image is to crop it. The parameters to crop are the edges of the area that you want in the returned image, where the right and bottom edges are non-inclusive. If a parameter is omitted a default is used instead. <p><b>crop()</b> returns the cropped image and does not modify the source image.</p> <p>The possible parameters are:</p> </dd>
</dl> <ul> <li>&quot;left&quot; - the left edge of the area to be cropped. Default: 0</li> <li>&quot;top&quot; - the top edge of the area to be cropped. Default: 0</li> <li>&quot;right&quot; - the right edge of the area to be cropped. Default: right edge of image.</li> <li>&quot;bottom&quot; - the bottom edge of the area to be cropped. Default: bottom edge of image.</li> <li>&quot;width&quot; - width of the crop area. Ignored if both &quot;left&quot; and &quot;right&quot; are supplied. Centered on the image if neither &quot;left&quot; nor &quot;right&quot; are supplied.</li> <li>&quot;height&quot; - height of the crop area. Ignored if both &quot;top&quot; and &quot;bottom&quot; are supplied. Centered on the image if neither &quot;top&quot; nor &quot;bottom&quot; are supplied.</li>
</ul> <p>For example:</p>

<pre>  # these produce the same image
  $newimg = $img-&gt;crop(left=&gt;50, right=&gt;100, top=&gt;10, bottom=&gt;100); 
  $newimg = $img-&gt;crop(left=&gt;50, top=&gt;10, width=&gt;50, height=&gt;90);
  $newimg = $img-&gt;crop(right=&gt;100, bottom=&gt;100, width=&gt;50, height=&gt;90);
  # and the following produce the same image
  $newimg = $img-&gt;crop(left=&gt;50, right=&gt;100);
  $newimg = $img-&gt;crop(left=&gt;50, right=&gt;100, top=&gt;0, 
                       bottom=&gt;$img-&gt;getheight);
  # grab the top left corner of the image
  $newimg = $img-&gt;crop(right=&gt;50, bottom=&gt;50);
</pre>
<p>You can also specify width and height parameters which will produce a new image cropped from the center of the input image, with the given width and height.</p>

<pre>  $newimg = $img-&gt;crop(width=&gt;50, height=&gt;50);
</pre>
<p>If you supply &quot;left&quot;, &quot;width&quot; and &quot;right&quot; values, the &quot;right&quot; value will be ignored. If you supply &quot;top&quot;, &quot;height&quot; and &quot;bottom&quot; values, the &quot;bottom&quot; value will be ignored.</p>
<p>The edges of the cropped area default to the edges of the source image, for example:</p>

<pre>  # a vertical bar from the middle from top to bottom
  $newimg = $img-&gt;crop(width=&gt;50);
  # the right half
  $newimg = $img-&gt;crop(left=&gt;$img-&gt;getwidth() / 2);
</pre>
<p>If the resulting image would have zero width or height then <b>crop()</b> returns false and $img-&gt;errstr is an appropriate error message.</p>
<p>A mandatory warning is produced if <b>crop()</b> is called in void context.</p> <dl> 
<dt><b>rotate()</b></dt> 
<dd>Use the <b>rotate()</b> method to rotate an image. This method will return a new, rotated image. <p>To rotate by an exact amount in degrees or radians, use the 'degrees' or 'radians' parameter:</p>  <pre>  my $rot20 = $img-&gt;rotate(degrees=&gt;20);
  my $rotpi4 = $img-&gt;rotate(radians=&gt;3.14159265/4);
    </pre> <p>Exact image rotation uses the same underlying transformation engine as the <b>matrix_transform()</b> method (see Imager::Engines).</p> <p>You can also supply a &quot;back&quot; argument which acts as a background color for the areas of the image with no samples available (outside the rectangle of the source image.) This can be either an Imager::Color or Imager::Color::Float object. This is <b>not</b> mixed transparent pixels in the middle of the source image, it is <b>only</b> used for pixels where there is no corresponding pixel in the source image.</p> <p>To rotate in steps of 90 degrees, use the 'right' parameter:</p>  <pre>  my $rotated = $img-&gt;rotate(right=&gt;270);
    </pre> <p>Rotations are clockwise for positive values.</p> <p>Parameters:</p> </dd>
</dl> <ul> <li>&quot;right&quot; - rotate by an exact multiple of 90 degrees, specified in degrees.</li> <li>&quot;radians&quot; - rotate by an angle specified in radians.</li> <li>&quot;degrees&quot; - rotate by an angle specified in degrees.</li> <li>&quot;back&quot; - for &quot;radians&quot; and &quot;degrees&quot; this is the color used for the areas not covered by the original image. For example, the corners of an image rotated by 45 degrees. <p>This can be either an Imager::Color object, an Imager::Color::Float object or any parameter that Imager can convert to a color object, see &quot;Color Parameters&quot; in Imager::Draw for details.</p> <p>This is <b>not</b> mixed transparent pixels in the middle of the source image, it is <b>only</b> used for pixels where there is no corresponding pixel in the source image.</p> <p>Default: transparent black.</p> </li>
</ul> 
<pre>  # rotate 45 degrees clockwise, 
  my $rotated = $img-&gt;rotate(degrees =&gt; 45);
  # rotate 10 degrees counter-clockwise
  # set pixels not sourced from the original to red
  my $rotated = $img-&gt;rotate(degrees =&gt; -10, back =&gt; 'red');
</pre> <dl> 
<dt><b>trim()</b></dt> 
<dd>Returns a cropped version of the original image cropped of border pixels based on either transparent pixels, or pixels that match any of a set of provided colors. <p>If you just want the number of pixels to be cropped on each side you can use the &quot;<b>trim_rect()</b>&quot; method.</p> <p>If the supplied parameters would result in the entire image is cropped, then a single pixel image is returned from the top left of the source image.</p> <p>To trim just on fully transparent pixels:</p>  <pre>   my $trimmed = $img-&gt;trim();
    </pre> <p>To trim pixels with less than 1% coverage:</p>  <pre>   my $trimmed = $img-&gt;trim(alpha =&gt; 0.01);
    </pre> <p>To trim based on automatically determined colors and fully transparent pixels:</p>  <pre>   my $trimmed = $img-&gt;trim(auto =&gt; 1);
    </pre> <p>To trim a black border:</p>  <pre>  my $trimmed = $img-&gt;trim(colors =&gt; [ &quot;#000&quot; ]);
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li>&quot;alpha&quot; - any pixels with less than or equal coverage to this value will be treated as part of the border to be cropped. This is always expressed as a fraction, so &quot;alpha =&quot; 1.0&gt; will treat all pixels as part of the border. Default: 0 (fully transparent pixels are part of the border).</li> <li>&quot;auto&quot; - automatically select colors to crop on. Possible values:</li>
</ul> <ul> <li>1 - a &quot;best&quot; mechanism is selected, this is currently the &quot;center&quot; method, but it subject to change.</li> <li>&quot;center&quot;, &quot;centre&quot; - the pixels at the center of each side of the image are used.</li>
</ul> 
<ul> <li>&quot;tolerance&quot; - used by the &quot;auto&quot; mechanism to control the range of pixel colors to be accepted as part of the border. Default: 0.01.</li> <li>&quot;colors&quot; - either a Imager::TrimColorList object or a reference to an array of color entries to be considered part of the border. Code like:  <pre>    my $trimmed = $img-&gt;trim(colors =&gt; [ LIST ]);
    </pre> <p>results in a temporary Imager::TrimColorList being produced like:</p>  <pre>    my $trimmed = $img-&gt;trim(colors =&gt; Imager::TrimColorList-&gt;new( LIST ));
    </pre> </li>
</ul> <p>&quot;colors&quot; and &quot;auto&quot; exclude each other, only one or the other can be supplied.</p> <dl> 
<dt><b>trim_rect()</b></dt> 
<dd>Returns a list of the number of columns and rows of that would be removed from each side if <b>trim()</b> was called.  <pre>   my ($left, $top, $right, $bottom) = $img-&gt;trim_rect();
    </pre> <p>If the entire image matches the trim parameters then $left will be the width of the image and $top will be the height of the image.</p> <p>Accepts the same parameters as &quot;<b>trim()</b>&quot;.</p> </dd>
</dl> <h3>Image pasting/flipping</h3>
<p>A list of the transformations that alter the source image follows:</p>
<dl> 
<dt><b>paste()</b></dt> 
<dd>To copy an image to onto another image use the paste() method.  <pre>  $dest-&gt;paste(left=&gt;40, top=&gt;20, src=&gt;$logo);
    </pre> <p>That copies the entire $logo image onto the $dest image so that the upper left corner of the $logo image is at (40,20).</p> <p>Parameters:</p> </dd>
</dl> <ul> <li>&quot;src&quot;, &quot;img&quot; - the source image. &quot;src&quot; added for compatibility with <b>rubthrough()</b>.</li> <li>&quot;left&quot;, &quot;top&quot; - position in output of the top left of the pasted image. Default: (0,0)</li> <li>&quot;src_minx&quot;, &quot;src_miny&quot; - the top left corner in the source image to start the paste from. Default: (0, 0)</li> <li>&quot;src_maxx&quot;, &quot;src_maxy&quot; - the bottom right in the source image of the sub image to paste. This position is <b>non</b> inclusive. Default: bottom right corner of the source image.</li> <li>&quot;width&quot;, &quot;height&quot; - if the corresponding src_maxx or src_maxy is not defined then width or height is used for the width or height of the sub image to be pasted.</li>
</ul> 
<pre>  # copy the 20x20 pixel image from (20,20) in $src_image to (10,10) in $img
  $img-&gt;paste(src=&gt;$src_image,
              left =&gt; 10, top =&gt; 10,
              src_minx =&gt; 20, src_miny =&gt; 20,
              src_maxx =&gt; 40, src_maxx =&gt; 40);
</pre>
<p>If the source image has an alpha channel and the target doesn't, then the source is treated as if composed onto a black background.</p>
<p>If the source image is color and the target is gray scale, the source is treated as if run through convert(preset=&gt;'gray').</p> <dl> 
<dt><b>rubthrough()</b></dt> 
<dd>A more complicated way of blending images is where one image is put 'over' the other with a certain amount of opaqueness. The method that does this is <b>rubthrough()</b>.  <pre>  $img-&gt;rubthrough(src=&gt;$overlay,
                   tx=&gt;30,       ty=&gt;50,
                   src_minx=&gt;20, src_miny=&gt;30,
                   src_maxx=&gt;20, src_maxy=&gt;30);
    </pre> <p>That will take the sub image defined by <i>$overlay</i><i></i> and <i>[src_minx,src_maxx)[src_miny,src_maxy)</i> and overlay it on top of <i></i><i>$img</i><i></i> with the upper left corner at (30,50). You can rub 2 or 4 channel images onto a 3 channel image, or a 2 channel image onto a 1 channel image. The last channel is used as an alpha channel. To add an alpha channel to an image see <i></i><b><i>convert()</i></b><i></i>.</p> <p>Parameters:</p> </dd>
</dl> <ul> <li>&quot;tx&quot;, &quot;ty&quot; - location in the target image ($self) to render the top left corner of the source.</li> <li>&quot;src_minx&quot;, &quot;src_miny&quot; - the top left corner in the source to transfer to the target image. Default: (0, 0).</li> <li>&quot;src_maxx&quot;, &quot;src_maxy&quot; - the bottom right in the source image of the sub image to overlay. This position is <b>non</b> inclusive. Default: bottom right corner of the source image.</li>
</ul> 
<pre>  # overlay all of $source onto $targ
  $targ-&gt;rubthrough(tx =&gt; 20, ty =&gt; 25, src =&gt; $source);
  # overlay the top left corner of $source onto $targ
  $targ-&gt;rubthrough(tx =&gt; 20, ty =&gt; 25, src =&gt; $source,
                    src_maxx =&gt; 20, src_maxy =&gt; 20);
  # overlay the bottom right corner of $source onto $targ
  $targ-&gt;rubthrough(tx =&gt; 20, ty =&gt; 30, src =&gt; $src,
                    src_minx =&gt; $src-&gt;getwidth() - 20,
                    src_miny =&gt; $src-&gt;getheight() - 20);
</pre>
<p><b>rubthrough()</b> returns true on success. On failure check &quot;$target-&gt;errstr&quot; for the reason for failure.</p> <dl> 
<dt><b>compose()</b></dt> 
<dd>Draws the source image over the target image, with the source alpha channel modified by the optional mask and the opacity.  <pre>  $img-&gt;compose(src=&gt;$overlay,
                tx=&gt;30,       ty=&gt;50,
                src_minx=&gt;20, src_miny=&gt;30,
                src_maxx=&gt;20, src_maxy=&gt;30,
                mask =&gt; $mask, opacity =&gt; 0.5);
    </pre> <p>That will take the sub image defined by <i>$overlay</i><i></i> and <i>[src_minx,src_maxx)[src_miny,src_maxy)</i> and overlay it on top of <i></i><i>$img</i><i></i> with the upper left corner at (30,50). You can rub 2 or 4 channel images onto a 3 channel image, or a 2 channel image onto a 1 channel image.</p> <p>Parameters:</p> </dd>
</dl> <ul> <li>&quot;src&quot; - the source image to draw onto the target. Required.</li> <li>&quot;tx&quot;, &quot;ty&quot; - location in the target image ($self) to render the top left corner of the source. These can also be supplied as &quot;left&quot; and &quot;right&quot;. Default: (0, 0).</li> <li>&quot;src_minx&quot;, &quot;src_miny&quot; - the top left corner in the source to transfer to the target image. Default: (0, 0).</li> <li>&quot;src_maxx&quot;, &quot;src_maxy&quot; - the bottom right in the source image of the sub image to overlay. This position is <b>non</b> inclusive. Default: bottom right corner of the source image.</li> <li>&quot;mask&quot; - a mask image. The first channel of this image is used to modify the alpha channel of the source image. This can be used to mask out portions of the source image. Where the first channel is zero none of the source image will be used, where the first channel is maximum the full alpha of the source image will be used, as further modified by the opacity.</li> <li>opacity - further modifies the alpha channel of the source image, in the range 0.0 to 1.0. Default: 1.0.</li> <li>combine - the method to combine the source pixels with the target. See the combine option documentation in Imager::Fill. Default: normal.</li>
</ul> <p>Calling <b>compose()</b> with no mask, combine set to &quot;normal&quot;, opacity set to 1.0 is equivalent to calling <b>rubthrough()</b>.</p>
<p><b>compose()</b> is intended to be produce similar effects to layers in interactive paint software.</p>

<pre>  # overlay all of $source onto $targ
  $targ-&gt;compose(tx =&gt; 20, ty =&gt; 25, src =&gt; $source);
  # overlay the top left corner of $source onto $targ
  $targ-&gt;compose(tx =&gt; 20, ty =&gt; 25, src =&gt; $source,
                    src_maxx =&gt; 20, src_maxy =&gt; 20);
  # overlay the bottom right corner of $source onto $targ
  $targ-&gt;compose(tx =&gt; 20, ty =&gt; 30, src =&gt; $src,
                    src_minx =&gt; $src-&gt;getwidth() - 20,
                    src_miny =&gt; $src-&gt;getheight() - 20);
</pre>
<p><b>compose()</b> returns true on success. On failure check $target-&gt;errstr for the reason for failure.</p> <dl> 
<dt><b>flip()</b></dt> 
<dd>An inplace horizontal or vertical flip is possible by calling the flip() method. If the original is to be preserved it's possible to make a copy first. The only parameter it takes is the &quot;dir&quot; parameter which can take the values &quot;h&quot;, &quot;v&quot;, &quot;vh&quot; and &quot;hv&quot;.  <pre>  $img-&gt;flip(dir=&gt;&quot;h&quot;);       # horizontal flip
  $img-&gt;flip(dir=&gt;&quot;vh&quot;);      # vertical and horizontal flip
  $nimg = $img-&gt;copy-&gt;flip(dir=&gt;&quot;v&quot;); # make a copy and flip it vertically
    </pre> <p><b>flip()</b> returns true on success. On failure check $img-&gt;errstr for the reason for failure.</p> </dd>
</dl> <h3>Color transformations</h3>
<dl> 
<dt><b>convert()</b></dt> 
<dd>You can use the convert method to transform the color space of an image using a matrix. For ease of use some presets are provided. <p>The convert method can be used to:</p> </dd>
</dl> <ul> <li>convert an RGB or RGBA image to gray scale.</li> <li>convert a gray scale image to RGB.</li> <li>extract a single channel from an image.</li> <li>set a given channel to a particular value (or from another channel)</li>
</ul> <p>The currently defined presets are:</p>
<ul> <li>&quot;gray&quot;, &quot;grey&quot; - converts an RGBA image into a gray scale image with alpha channel, or an RGB image into a gray scale image without an alpha channel. <p>This weights the RGB channels at 22.2%, 70.7% and 7.1% respectively.</p> </li> <li>&quot;noalpha&quot; - removes the alpha channel from a 2 or 4 channel image. An identity for other images. Warning: this removes the alpha channel without applying it.</li> <li>&quot;red&quot;, &quot;channel0&quot; - extracts the first channel of the image into a single channel image</li> <li>&quot;green&quot;, &quot;channel1&quot; - extracts the second channel of the image into a single channel image</li> <li>&quot;blue&quot;, &quot;channel2&quot; - extracts the third channel of the image into a single channel image</li> <li>&quot;alpha&quot; - extracts the alpha channel of the image into a single channel image. <p>If the image has 1 or 3 channels (assumed to be gray scale or RGB) then the resulting image will be all white.</p> </li> <li>&quot;rgb&quot; <p>converts a gray scale image to RGB, preserving the alpha channel if any</p> </li> <li>&quot;addalpha&quot; - adds an alpha channel to a gray scale or RGB image. Preserves an existing alpha channel for a 2 or 4 channel image.</li>
</ul> <p>For example, to convert an RGB image into a gray scale image:</p>

<pre>  $new = $img-&gt;convert(preset=&gt;'grey'); # or gray
</pre>
<p>or to convert a gray scale image to an RGB image:</p>

<pre>  $new = $img-&gt;convert(preset=&gt;'rgb');
</pre>
<p>The presets aren't necessary simple constants in the code, some are generated based on the number of channels in the input image.</p>
<p>If you want to perform some other color transformation, you can use the 'matrix' parameter.</p>
<p>For each output pixel the following matrix multiplication is done:</p>

<pre>  | channel[0] |   | $c00, ...,  $c0k |   | inchannel[0] |
  |    ...     | = |       ...        | x |     ...      |
  | channel[k] |   | $ck0, ...,  $ckk |   | inchannel[k] |
                                                          1
Where C&lt;k = $img-E&lt;gt&gt;getchannels()-1&gt;.
</pre>
<p>So if you want to swap the red and green channels on a 3 channel image:</p>

<pre>  $new = $img-&gt;convert(matrix=&gt;[ [ 0, 1, 0 ],
                                 [ 1, 0, 0 ],
                                 [ 0, 0, 1 ] ]);
</pre>
<p>or to convert a 3 channel image to gray scale using equal weightings:</p>

<pre>  $new = $img-&gt;convert(matrix=&gt;[ [ 0.333, 0.333, 0.334 ] ])
</pre>
<p>Convert a 2 channel image (gray scale with alpha) to an RGBA image with the gray converted to the specified RGB color:</p>

<pre>  # set (RGB) scaled on the grey scale portion and copy the alpha
  # channel as is
  my $colored = $gray-&gt;convert(matrix=&gt;[ [ ($red/255),   0 ], 
                                         [ ($green/255), 0 ], 
                                         [ ($blue/255),  0 ], 
                                         [ 0,            1 ],
                                       ]);
</pre>
<p>To convert a 3 channel image to a 4 channel image with a 50 percent alpha channel:</p>

<pre>  my $withalpha = $rgb-&gt;convert(matrix =&gt;[ [ 1, 0, 0, 0 ],
                                           [ 0, 1, 0, 0 ],
                                           [ 0, 0, 1, 0 ],
                                           [ 0, 0, 0, 0.5 ],
                                         ]);
</pre> <dl> 
<dt><b>combine()</b></dt> 
<dd>Combine channels from one or more input images into a new image. <p>Parameters:</p> </dd>
</dl> <ul> <li>&quot;src&quot; - a reference to an array of input images. There must be at least one input image. A given image may appear more than once in &quot;src&quot;.</li> <li>&quot;channels&quot; - a reference to an array of channels corresponding to the source images. If &quot;channels&quot; is not supplied then the first channel from each input image is used. If the array referenced by &quot;channels&quot; is shorter than that referenced by &quot;src&quot; then the first channel is used from the extra images.</li>
</ul> 
<pre>  # make an rgb image from red, green, and blue images
  my $rgb = Imager-&gt;combine(src =&gt; [ $red, $green, $blue ]);
  # convert a BGR image into RGB
  my $rgb = Imager-&gt;combine(src =&gt; [ $bgr, $bgr, $bgr ],
                            channels =&gt; [ 2, 1, 0 ]);
  # add an alpha channel from another image
  my $rgba = Imager-&gt;combine(src =&gt; [ $rgb, $rgb, $rgb, $alpha ],
                     channels =&gt; [ 0, 1, 2, 0 ]);
</pre> <h3>Color Mappings</h3>
<dl> 
<dt><b>map()</b></dt> 
<dd>You can use the map method to map the values of each channel of an image independently using a list of look-up tables. It's important to realize that the modification is made inplace. The function simply returns the input image again or undef on failure. <p>Each channel is mapped independently through a look-up table with 256 entries. The elements in the table should not be less than 0 and not greater than 255. If they are out of the 0..255 range they are clamped to the range. If a table does not contain 256 entries it is silently ignored.</p> <p>Single channels can mapped by specifying their name and the mapping table. The channel names are &quot;red&quot;, &quot;green&quot;, &quot;blue&quot;, &quot;alpha&quot;.</p>  <pre>  @map = map { int( $_/2 } 0..255;
  $img-&gt;map( red=&gt;\@map );
    </pre> <p>It is also possible to specify a single map that is applied to all channels, alpha channel included. For example this applies a gamma correction with a gamma of 1.4 to the input image.</p>  <pre>  $gamma = 1.4;
  @map = map { int( 0.5 + 255*($_/255)**$gamma ) } 0..255;
  $img-&gt;map(all=&gt; \@map);
    </pre> <p>The &quot;all&quot; map is used as a default channel, if no other map is specified for a channel then the &quot;all&quot; map is used instead. If we had not wanted to apply gamma to the alpha channel we would have used:</p>  <pre>  $img-&gt;map(all=&gt; \@map, alpha=&gt;[]);
    </pre> <p>Since &quot;[]&quot; contains fewer than 256 element the gamma channel is unaffected.</p> <p>It is also possible to simply specify an array of maps that are applied to the images in the RGBA order. For example to apply maps to the &quot;red&quot; and &quot;blue&quot; channels one would use:</p>  <pre>  $img-&gt;map(maps=&gt;[\@redmap, [], \@bluemap]);
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Imager, Imager::Engines</p> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;, Arnar M. Hrafnkelsson</p> <h2>REVISION</h2>
<p>$Revision$</p>
