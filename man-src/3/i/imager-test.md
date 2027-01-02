---
title: "Imager::Test(3)"
name: "imager-test"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-test/"
description: "Imager::Test – common functions used in testing Imager"
---

<p>Imager::Test – common functions used in testing Imager</p> <h2>SYNOPSIS</h2>
<pre><code>  use Imager::Test 'diff_text_with_nul';
  diff_text_with_nul($test_name, $text1, $text2, @string_options);</code></pre><h2>DESCRIPTION</h2>
<p>This is a repository of functions used in testing Imager.</p>
<p>Some functions will only be useful in testing Imager itself, while others should be useful in testing modules that use Imager.</p>
<p>No functions are exported by default.</p> <h2>FUNCTIONS</h2> <h3>Test functions</h3>
<dl> 
<dt>is_color1($color, $grey, $comment)</dt> 
<dd>Tests if the first channel of $color matches $grey.</dd> 
<dt>is_color3($color, $red, $green, $blue, $comment)</dt> 
<dd>Tests if $color matches the given ($red, $green, $blue)</dd> 
<dt>is_color4($color, $red, $green, $blue, $alpha, $comment)</dt> 
<dd>Tests if $color matches the given ($red, $green, $blue, $alpha)</dd> 
<dt>is_fcolor1($fcolor, $grey, $comment)</dt> 
 
<dt>is_fcolor1($fcolor, $grey, $epsilon, $comment)</dt> 
<dd>Tests if $fcolor's first channel is within $epsilon of ($grey). For the first form $epsilon is taken as 0.001.</dd> 
<dt>is_fcolor3($fcolor, $red, $green, $blue, $comment)</dt> 
 
<dt>is_fcolor3($fcolor, $red, $green, $blue, $epsilon, $comment)</dt> 
<dd>Tests if $fcolor's channels are within $epsilon of ($red, $green, $blue). For the first form $epsilon is taken as 0.001.</dd> 
<dt>is_fcolor4($fcolor, $red, $green, $blue, $alpha, $comment)</dt> 
 
<dt>is_fcolor4($fcolor, $red, $green, $blue, $alpha, $epsilon, $comment)</dt> 
<dd>Tests if $fcolor's channels are within $epsilon of ($red, $green, $blue, $alpha). For the first form $epsilon is taken as 0.001.</dd> 
<dt>is_image($im1, $im2, $comment)</dt> 
<dd>Tests if the 2 images have the same content. Both images must be defined, have the same width, height, channels and the same color in each pixel. The color comparison is done at 8-bits per pixel. The color representation such as direct vs paletted, bits per sample are not checked. Equivalent to is_image_similar($im1, $im2, 0, $comment).</dd> 
<dt>is_imaged($im, $im2, $comment)</dt> 
 
<dt>is_imaged($im, $im2, $epsilon, $comment)</dt> 
<dd>Tests if the two images have the same content at the double/sample level. $epsilon defaults to the platform DBL_EPSILON multiplied by four.</dd> 
<dt>is_image_similar($im1, $im2, $maxdiff, $comment)</dt> 
<dd>Tests if the 2 images have similar content. Both images must be defined, have the same width, height and channels. The sum of the squares of the differences of each sample are calculated and must be less than or equal to <i>$maxdiff</i><i></i> for the test to pass. The color comparison is done at 8-bits per pixel. The color representation such as direct vs paletted, bits per sample are not checked.</dd> 
<dt>isnt_image($im1, $im2, $comment)</dt> 
<dd>Tests that the two images are different. For regressions tests where something (like text output of &quot;0&quot;) produced no change, but should have produced a change.</dd> 
<dt>test_colorf_gpix($im, $x, $y, $expected, $epsilon, $comment)</dt> 
<dd>Retrieves the pixel ($x,$y) from the low-level image $im and compares it to the floating point color $expected, with a tolerance of epsilon.</dd> 
<dt>test_color_gpix($im, $x, $y, $expected, $comment)</dt> 
<dd>Retrieves the pixel ($x,$y) from the low-level image $im and compares it to the floating point color $expected.</dd> 
<dt>test_colorf_glin($im, $x, $y, $pels, $comment)</dt> 
<dd>Retrieves the floating point pixels ($x, $y)-[$x+@$pels, $y] from the low level image $im and compares them against @$pels.</dd> 
<dt>is_color_close3($color, $red, $green, $blue, $tolerance, $comment)</dt> 
<dd>Tests if $color's first three channels are within $tolerance of ($red, $green, $blue).</dd>
</dl> <h3>Test suite functions</h3>
<p>Functions that perform one or more tests, typically used to test various parts of Imager's implementation.</p>
<dl> 
<dt>image_bounds_checks($im)</dt> 
<dd>Attempts to write to various pixel positions outside the edge of the image to ensure that it fails in those locations. <p>Any new image type should pass these tests. Does 16 separate tests.</p> </dd> 
<dt>mask_tests($im, $epsilon)</dt> 
<dd>Perform a standard set of mask tests on the OO image $im. Does 24 separate tests.</dd> 
<dt>diff_text_with_nul($test_name, $text1, $text2, @options)</dt> 
<dd>Creates 2 test images and writes $text1 to the first image and $text2 to the second image with the <b>string()</b> method. Each call adds 3 &quot;ok&quot;/&quot;not ok&quot; to the output of the test script. <p>Extra options that should be supplied include the font and either a color or channel parameter.</p> <p>This was explicitly created for regression tests on #21770.</p> </dd> 
<dt>std_font_tests({ font =&gt; $font })</dt> 
<dd>Perform standard font interface tests.</dd> 
<dt><b>std_font_test_count()</b></dt> 
<dd>The number of tests performed by <b>std_font_tests()</b>.</dd>
</dl> <h3>Helper functions</h3>
<dl> 
<dt><b>test_image_raw()</b></dt> 
<dd>Returns a 150x150x3 Imager::ImgRaw test image.</dd> 
<dt><b>test_image()</b></dt> 
<dd>Returns a 150x150x3 8-bit/sample OO test image. Name: &quot;basic&quot;.</dd> 
<dt><b>test_image_16()</b></dt> 
<dd>Returns a 150x150x3 16-bit/sample OO test image. Name: &quot;basic16&quot;</dd> 
<dt><b>test_image_double()</b></dt> 
<dd>Returns a 150x150x3 double/sample OO test image. Name: &quot;basic_double&quot;.</dd> 
<dt><b>test_image_gray()</b></dt> 
<dd>Returns a 150x150 single channel OO test image. Name: &quot;gray&quot;.</dd> 
<dt><b>test_image_gray_16()</b></dt> 
<dd>Returns a 150x150 16-bit/sample single channel OO test image. Name: &quot;gray16&quot;.</dd> 
<dt><b>test_image_mono()</b></dt> 
<dd>Returns a 150x150 bilevel image that passes the <b>is_bilevel()</b> test. Name: &quot;mono&quot;.</dd> 
<dt>test_image_named($name)</dt> 
<dd>Return one of the other test images above based on name.</dd> 
<dt>color_cmp($c1, $c2)</dt> 
<dd>Performs an ordering of 3-channel colors (like &lt;=&gt;).</dd> 
<dt>colorf_cmp($c1, $c2)</dt> 
<dd>Performs an ordering of 3-channel floating point colors (like &lt;=&gt;).</dd>
</dl> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tony@develop-help.com&gt;</p>
