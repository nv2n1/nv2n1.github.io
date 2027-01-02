---
title: "giftool(1)"
name: "giftool"
section: "1"
letter: "g"
url: "/docs/linux/man/1-giftool/"
description: "giftool – GIF transformation tool"
---

<p>giftool – GIF transformation tool</p> <h2>SYNOPSIS</h2>
<pre><code>giftool [-a aspect] [-b bgcolor] [-d delaytime] [-i interlacing] [-n imagelist] [-p left,top] [-s width,height] [-t transcolor] [-u sort-flag] [-x disposal] [-z sort-flag]</code></pre><h2>DESCRIPTION</h2>
<p>A filter for transforming GIFS. With no options, it's an expensive copy of a GIF in standard input to standard output. Options specify filtering operations and are performed in the order specified on the command line.</p>
<p>The -n option selects images, allowing the tool to act on a subset of images in a multi-image GIF. This option takes a comma-separated list of decimal integers which are interpreted as 1-origin image indices; these are the images that will be acted on. If no -n option is specified, the tool will select and transform all images.</p>
<p>The -b option takes a decimal integer argument and uses it to set the (0-origin) screen background color index.</p>
<p>The -f option accepts a printf-style format string and substitutes into it the values of image-descriptor and graphics-control fields. The string is formatted and output once for each selected image. Normal C-style escapes \b, \f, \n, \r, \t. \v, and \xNN are interpreted; also \e produces ESC (ASCII 0x1b). The following format cookies are substituted:</p>
<p>%a</p>
<p>Pixel aspect byte.</p>
<p>%b</p>
<p>Screen background color.</p>
<p>%d</p>
<p>Image delay time</p>
<p>%h</p>
<p>Image height (y dimension)</p>
<p>%n</p>
<p>Image index</p>
<p>%p</p>
<p>Image position (as an x,y pair)</p>
<p>%s</p>
<p>Screen size (as an x,y pair)</p>
<p>%t</p>
<p>Image transparent-color index</p>
<p>%u</p>
<p>Image user-input flag (boolean)</p>
<p>%v</p>
<p>GIF version string</p>
<p>%w</p>
<p>Image width (x dimension)</p>
<p>%x</p>
<p>Image GIF89 disposal mode</p>
<p>%z</p>
<p>Image's color table sort flag (boolean, false if no local color map)</p>
<p>Boolean substitutions may take a prefix to modify how they are displayed:</p>
<p>1</p>
<p>&quot;1&quot; or &quot;0&quot;</p>
<p>o</p>
<p>&quot;on&quot; or &quot;off&quot;</p>
<p>t</p>
<p>&quot;t&quot; or &quot;f&quot;</p>
<p>y</p>
<p>&quot;yes&quot; or &quot;no&quot;</p>
<p>Thus, for example, &quot;%oz&quot; displays image sort flags using the strings &quot;on&quot; and &quot;off&quot;. The default with no prefix is numeric.</p>
<p>The -a option takes an unsigned decimal integer argument and uses it to set the aspect-ratio bye in the logical screen descriptor block.</p>
<p>The -b option takes an unsigned decimal integer argument and uses it to set the background color index in the logical screen descriptor block.</p>
<p>The -d option takes a decimal integer argument and uses it to set a delay time, in hundredths of a second, on selected images.</p>
<p>The -i option sets or clears interlacing in selected images. Acceptable arguments are &quot;1&quot;, &quot;0&quot;, &quot;yes&quot;, &quot;no&quot;, &quot;on&quot;, &quot;off&quot;, &quot;t&quot;, &quot;f&quot;</p>
<p>The -p option takes a (0-origin) x,y coordinate-pair and sets it as the preferred upper-left-corner coordinates of selected images.</p>
<p>The -s option takes a (0-origin) x,y coordinate-pair and sets it as the expected display screen size.</p>
<p>The -t option takes a decimal integer argument and uses it to set the (0-origin) index of the transparency color in selected images.</p>
<p>The -u option sets or clears the user-input flag in selected images. Acceptable arguments are &quot;1&quot;, &quot;0&quot;, &quot;yes&quot;, &quot;no&quot;, &quot;on&quot;, &quot;off&quot;, &quot;t&quot;, &quot;f&quot;.</p>
<p>The -x option takes a decimal integer argument and uses it to set the GIF89 disposal mode in selected images.</p>
<p>The -z option sets or clears the color-table sort flag in selected images. Acceptable arguments are &quot;1&quot;, &quot;0&quot;, &quot;yes&quot;, &quot;no&quot;, &quot;on&quot;, &quot;off&quot;, &quot;t&quot;, &quot;f&quot;.</p>
<p>Note that the -a, -b, -p, -s, and -z options are included to complete the ability to modify all fields defined in the GIF standard, but should have no effect on how an image renders on browsers or modern viewers.</p> <h2>AUTHOR</h2>
<p>Eric S. Raymond.</p>
