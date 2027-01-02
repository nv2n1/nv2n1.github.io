---
title: "jigl(1)"
name: "jigl"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jigl/"
description: "jigl – Generates a static html photo gallery from one or more directories of images"
---

<p>jigl – Generates a static html photo gallery from one or more directories of images</p> <h2>SYNOPSIS</h2>
<pre><code>jigl [ options ] [ directory ] [ directory ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>jigl</b> (pronounced jiggle) is a perl script that generates a static html photo gallery from one or more directories of gif/jpg/png images. It supports themes and is very customizable. It includes the ability to display comments and EXIF info for each image in a simple clean layout.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below. For further details, see the documentation in <i>/usr/share/doc/jigl/</i></p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version of program.</dd> 
<dt><b>-cg --create-gallerydat</b></dt> 
<dd>Create a gallery.dat file and exit</dd> 
<dt><b>-uec --use-exif-comment</b></dt> 
<dd>Use the comment field in the exif header (if it exists) as the slide comment. This will overwrite the description that is written in a gallery.dat file. If used in conjunction with the -cg option, the comment field will be saved in the gallery.dat file. Default is DISABLED. (can be negated).</dd> 
<dt><b>-rs --replace-spaces &lt;a|y|n&gt;</b></dt> 
<dd>Replaces spaces with underscores &quot;_&quot; in filenames. <p>a -- (default) Ask the user if they want to</p> <p>y -- replace and do no ask</p> <p>n -- do not replace and do no ask</p> </dd> 
<dt><b>-it --index-title &lt;string&gt;</b></dt> 
<dd>Sets the title and title-bar of the index.html page to string. This is meant to be used when you are not using a gallery.dat file.</dd> 
<dt><b>-iw --index-width &lt;1-255&gt;</b></dt> 
<dd>How many thumbnails per line you want on the index page. Default is 5</dd> 
<dt><b>-ir --index-row &lt;0-255&gt;</b></dt> 
<dd>The number of thumbnail rows you want on the index page before a new index page is generated. If 0, there is no limit and only one index page will be generated. Default is 0</dd> 
<dt><b>-ut --update-templates</b></dt> 
<dd>Remove the template files from the local directory and the global default theme directory. This will cause new default template files to be generated in the global default theme directory. Default is DISABLED. (can be negated).</dd> 
<dt><b>-ft --force-thumb</b></dt> 
<dd>Force thumbnail regeneration (can be negated)</dd> 
<dt><b>-fs --force-slide</b></dt> 
<dd>Force slide regeneration (can be negated)</dd> 
<dt><b>-skb --slide-kbsize</b></dt> 
<dd>Print the file size of the slide on the index page under the thumbnails. Default is ENABLED (can be negated)</dd> 
<dt><b>-sxy --slide-xysize</b></dt> 
<dd>Print the slide dimensions under the thumbnails on the index page. Default is ENABLED (can be negated)</dd> 
<dt><b>-uo --use-original</b></dt> 
<dd>Use the original images for the slides - do not generate a scaled slide image. Default is DISABLED. (can be negated)</dd> 
<dt><b>-lo --link-original</b></dt> 
<dd>Link to the original images from the slides. Default is DISABLED. (can be negated).</dd> 
<dt><b>-aro --auto-rotate-originals</b></dt> 
<dd>Do a lossless rotation of the original images. This option is only useful if your digital camera sets the Orientation field in the EXIF header. All EXIF header information will be kept and the Orientation field will be updated to reflect the rotation. Default is DISABLED. (can be negated).</dd> 
<dt><b>-gs --generate-slides</b></dt> 
<dd>Gererate slide pages and link them to the thumbnails. If this option is turned off, slides will not be generated and the info pages will be linked to the thumbnails instead. If neither slide or info pages are generated, the thumbnails will not link to anything. Default is ENABLED. (can be negated).</dd> 
<dt><b>-gi --generate-info</b></dt> 
<dd>Generate info pages and link them to the &quot;info&quot; link on the slide pages. If this option is turned off, info pages will not be generated and the &quot;info&quot; link on the slide pages will dissapear. If no slides are generated, then the info pages will be linked directly to the thumbnails. Default is ENABLED. (can be negated).</dd> 
<dt><b>-sy --slideY &lt;int&gt;</b></dt> 
<dd>Maximum size of slide image in the Y direction. If the height of the original image is greater than this value the slide will be scaled to this value. Otherwise the slide is simply a copy of the original. Default is 480 pixels</dd> 
<dt><b>-ty --thumbY &lt;int&gt;</b></dt> 
<dd>Size of the scaled thumbnail image in the Y direction Default is 75 pixels</dd> 
<dt><b>-iy --infoY &lt;int&gt;</b></dt> 
<dd>Maximum size of the info image in the Y direction. This is simply a scale of the slide image using HTML height and width tags. A new image is not generated. Default is 240 pixels</dd> 
<dt><b>-ws --watermark-slides</b></dt> 
<dd>Enable watermarking of the slide images. A watermark file must be present for this option to work. Default is DISABLED. (can be negated).</dd> 
<dt><b>-wf --watermark-file &lt;filename&gt;</b></dt> 
<dd>Name of the watermark file to use when -ws is enabled. Default is &quot;watermark.png&quot;.</dd> 
<dt><b>-wg --watermark-gravity &lt;north|south|east|west|northeast|northwest|southeast|southwest&gt;</b></dt> 
<dd>Where to display the watermark on the slide. Default is southeast.</dd> 
<dt><b>-gb --go-back</b></dt> 
<dd>Prepend a &quot;Go Back&quot; link to the header in the index.html file. If used in conjunction with -cg, the Go Back link will be added to the INDEX-HEADER tag in the newly created gallery.dat file. Default is DISABLED. (can be negated).</dd> 
<dt><b>-gbs --go-back-string &lt;string&gt;</b></dt> 
<dd>String to use for the go-back-url link. You could even make this an image to help round out a theme by making this string something like: &quot;&lt;img src=theme/myimage.gif border=0&gt;&quot; Default is &quot;Go Back&quot;.</dd> 
<dt><b>-gburl --go-back-url &lt;url&gt;</b></dt> 
<dd>URL to use when -gb is enabled. Any URL can be used. Default is '..', the previous directory.</dd> 
<dt><b>--theme &lt;themeName&gt;</b></dt> 
<dd>Name of theme to use. Themes files are defined as &quot;themeName.theme&quot;. You would just enter the &quot;themeName&quot; portion of the file. Default is &quot;default&quot;.</dd> 
<dt><b>-wd --web-dir &lt;dir&gt;</b></dt> 
<dd>Directory to put all the gallery files (html, slides, thumbnails and possibly theme files) into. Unless a fully qualified path is used, this directory will be created in the current directory. This option is not used if the -lo or -uo option is set. Default is &quot;web&quot;.</dd> 
<dt><b>-r --recurse</b></dt> 
<dd>Recurse through all directories on the command line. This option will omit all directories named &quot;slides&quot;, &quot;thumbs&quot;, &quot;theme&quot;, &quot;web&quot; and the value of -wd if that option is set. This option will ONLY be recognized from the command line to help prevent accidents. Note: Any options listed on the command line when using recursion will be applied to all directories. Default is DISABLED.</dd> 
<dt><b>-h --help</b></dt> 
<dd>Display this information and exit</dd> 
<dt><b>-v --version</b></dt> 
<dd>Display version and exit</dd> 
<dt><b>-d --debug &lt;0-5&gt;</b></dt> 
<dd>Set debug level. Default is 0</dd> 
<dt><b>[directories]</b></dt> 
<dd>Directories to process. Default is . (current).</dd> 
<dt><b>Note:</b> If an option listed says it can be negated you can prefix it with &quot;no&quot;</dt> 
<dd>and the opposite effect will happen. Useful for overriding options on the command line that are set elsewhere. e.g. -nouo | --nouse-original will NOT use the original files as slides.</dd>
</dl> <h2>SETTING OPTIONS</h2>
<p>Options can be used in any of three places: (listed ascending precedence)</p>
<p>-- A single line in the <i>$HOME/.jigl/jigl.opts</i> file in the users home directory.</p>
<p>-- After the GAL-OPTIONS tag as a single line in the <i>gallery.dat</i> file in each of the album directories.</p>
<p>-- On the command line.</p>
<p>Regardless of where they are located, they should all be listed in the same form as you would use them on the command line. Example: -lo -iw 6 -noskb</p>
<p>Theme files can be located in either the directory <b>jigl</b> is processing or in the <i>.jigl</i> directory in the user's home directory.</p> <h2>AUTHOR</h2>
<p><b>jigl</b> was written by Jason Paul &lt;jigl@xome.net&gt;. Its project page is located at <i>http://xome.net/projects/jigl/</i>.</p>
<p>This manual page was adapted from the program help text by Nicholas Breen &lt;nbreen@ofb.net&gt; for the Debian project (but may be used by others).</p>
