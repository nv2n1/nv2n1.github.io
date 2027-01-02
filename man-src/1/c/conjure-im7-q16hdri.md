---
title: "conjure-im7.q16hdri(1)"
name: "conjure-im7-q16hdri"
section: "1"
letter: "c"
url: "/docs/linux/man/1-conjure-im7-q16hdri/"
description: "conjure – interprets and executes scripts written in the Magick Scripting Language (MSL)."
---

<p>conjure – interprets and executes scripts written in the Magick Scripting Language (MSL).</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>magick-im7.q16hdri conjure</b> [<i>options</i>] <i>script.msl</i></dt> 

</dl><h2>OVERVIEW</h2>
<p>The <b>conjure-im7.q16hdri</b> program is a member of the ImageMagick-ims7.q16hdri(1) suite of tools. Use it to process a Magick Scripting Language (MSL) script. The Magick scripting language (MSL) will primarily benefit those that want to accomplish custom image processing tasks but do not wish to program, or those that do not have access to a Perl interpreter or a compiler.</p>
<p>For more information about the conjure command, point your browser to file:///usr/share/doc/imagemagick-7-common/html/www/conjure.html (on debian system you may install the imagemagick-7 package) or https://www.imagemagick.org/script/conjure.php.</p> <h2>DESCRIPTION</h2>
<p>Image Settings: <br/> -monitor monitor progress <br/> -quiet suppress all warning messages <br/> -regard-warnings pay attention to warning messages <br/> -seed value seed a new sequence of pseudo-random numbers <br/> -verbose print detailed information about the image</p>
<p>Miscellaneous Options: <br/> -debug events display copious debugging information <br/> -help print program options <br/> -log format format of debugging information <br/> -list type print a list of supported option arguments <br/> -version print version information</p>
<p>In addition, define any key value pairs required by your script. For example,</p>
<p> <br/> conjure -size 100x100 -color blue -foo bar script.msl</p> <h2>SEE ALSO</h2>
<p>ImageMagick-im7.q16hdri(1)</p>
 <h2>COPYRIGHT</h2>
<p><b>Copyright (C) 1999 ImageMagick Studio LLC. Additional copyrights and licenses apply to this software, see file:///usr/share/doc/imagemagick-7-common/html/www/license.html (on debian system you may install the imagemagick-7 package) or https://www.imagemagick.org/script/license.php</b></p>
