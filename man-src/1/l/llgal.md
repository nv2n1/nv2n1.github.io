---
title: "llgal(1)"
name: "llgal"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llgal/"
description: "llgal – On-line gallery generator"
---

<p>llgal – On-line gallery generator</p>

 <h2>SYNOPSIS</h2>
<pre><code>llgal [-option1 -option2 ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>llgal</b> is a quick and easy program for placing your images and movies online with just one command-line. It generates a pretty good-looking set of static HTML slides even with its default settings. To try it out just run <b>llgal</b> in a directory with <b>jpg</b>, <b>png</b>, <b>mpg</b>, etc files and check the output in a web browser. You can adjust the appearance of the image gallery with the many options listed below or (if you know a bit of HTML) by modifying the <i>llgal.css</i> files in the <i>.llgal/</i> subdirectory that appeared in your image directory, or by defining <i>indextemplate.html</i> or <i>slidetemplate.html</i> files.</p>
<p>llgal also checks for the existence of a <i>$HOME/.llgal/</i> directory where users can store their own templates, overriding the site-wide <i>/usr/share/llgal</i>. (See <b>FILES</b> for details).</p>
<p>The HTML webpages are generated from the templates by replacing several fields (See <b>TEMPLATES</b>). The layout might be configured through the list of options that are given in <b>LAYOUT</b>.</p>
<p>llgal uses all images and videos it finds in the current directory. See <b>SELECTING FILES</b> to include directories or other files and excludes some filenames.</p>
<p>The index includes thumbnails that llgal generates from original images. It is possible to provide custom thumbnails by placing them in the <i>.llgal/</i> directory with the <i>mythumb_</i> prefix. Custom thumbnails for movies have to be suffixed with an image-type extension. For instance, to enforce the thumbnail for image <i>image.jpg</i> and movie <i>movie.avi</i>, thumbnails may be named <i>mythumb_image.jpg</i> and <i>mythumb_movie.avi.jpg</i>.</p>
<p>The slide pages may include a scaled image in the <b>--sx</b> or <b>--sy</b> option is passed. Similarly, it is also possible to define custom scaled images with the <i>myscaled_</i> prefix to appear in the slides.</p>
<p>Note that all command line options (except those from <b>BEHAVIOR OPTIONS</b>), and even more, might be stored in a configuration file to help generation of multiple galleries with the same layout. See <b>CONFIGURATION</b> for details.</p>

 <h2>BEHAVIOR OPTIONS</h2>
<p>By default, llgal generates a gallery. If one of the following option is passed, it will process it and exit immediately.</p>

<dl> 
<dt><b>--clean</b></dt> 
<dd>Remove all files that llgal may have created earlier and that user did not modify since.   </dd> 
<dt><b>--cleanall</b></dt> 
<dd>Remove all files that llgal may have created earlier. This includes thumbnails, scaled down slides, all HTML files, captions file, film effect picture, indextemplate and slidetemplate and the style-sheet file.   </dd> 
<dt><b>--gc</b></dt> 
<dd>Generate slide captions in <i>.llgal/captions</i> file that you may edit. The format of this file is very simple. See <b>CAPTIONS</b> for details. These captions may then be modified by the user. The file will be automatically used next time <b>llgal</b> is invoked. <b>--gc</b> might also be used to update the <i>captions</i> file when new files were added to the working directory.   </dd> 
<dt><b>--gt</b><i> [&lt;dir&gt;]</i></dt> 
<dd>Copy template files to the directory. The special value <i>local</i> might be used for the local <i>.llgal/</i> directory, while <i>user</i> might be used for the user template directory <i>$HOME/.llgal/</i>. Any other directory is acceptable. llgal will create the target directory if it does not exist. The argument is optional. Its default value is <b>local</b>. See <b>FILES</b> for details about template files.   </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display brief help.   </dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display llgal version.     </dd>
</dl> <h2>ADDITIONAL BEHAVIOR OPTIONS</h2>
<p>llgal behavior may be modified with the following options, either when generating a gallery or not.</p>

<dl> 
<dt><b>--config</b><i> &lt;file&gt;</i></dt> 
<dd>Read the file <i>file</i> as a configuration. See <b>CONFIGURATION</b> for details. Note that <b>--config</b> may be used several times on the same command line. The corresponding configuration file option is <i>additional_configuration_file</i>.   </dd> 
<dt><b>-d</b><i> &lt;dir&gt;</i></dt> 
<dd>Operate in directory <i>&lt;dir&gt;</i> when generating the HTML files, thumbnails and scaled images. The default is the current directory.   </dd> 
<dt><b>-f</b></dt> 
<dd>Force thumbnail regeneration. Also forces medium-slide regeneration if <b>--sx</b> or <b>--sy</b> is given. Otherwise llgal will not regenerate these files if they already exist, and you may end up with stale copies. Definitely use <b>-f</b> between two runs where you've changed the value of <b>--tx</b>, <b>--ty</b>, <b>--sx</b> or <b>--sy</b>. The corresponding configuration file option is <i>force_image_regeneration</i>.   </dd> 
<dt><b>--gencfg</b><i> &lt;file&gt;</i></dt> 
<dd>Output configuration in <i>file</i> for future reutilization through <b>--config</b>. If <b>local</b> is passed as <i>file</i>, then the local <b>.llgal/llgalrc</b> file is created in each gallery that is processed (in case of recursion). See <b>CONFIGURATION</b> for details.   </dd> 
<dt><b>--option</b><i> 'variable = value'</i></dt> 
<dd>Configure using a configuration file option. See <b>CONFIGURATION</b> for details. Note that <b>--option</b> may be used several times on the same command line.   </dd> 
<dt><b>-R</b></dt> 
<dd>Enable recursive mode. llgal will be run inside subdirectories. This option might be used either to generate galleries in all subdirectories, or their captions files, or to clean recursively, etc. The corresponding configuration file option is <i>recursive</i>. <p>When generating a gallery, this option implies <b>-S</b> that means llgal will use all existing subdirectories in no captions file is defined. If a captions file is defined, only the <b>DIR:</b> entries will be entered recursively. See <b>CAPTIONS</b> for details abour</p> <p>Note that recursive behavior does only use the contents of the captions file to choose which subgalleries to enter when generating the gallery or the captions file. All other behaviors, including recursive cleaning ( <b>-R</b> used together with <b>--clean</b> or <b>--cleanall</b>), will <b>not</b> check whether a subdirectory is in the captions file. All not-dot-beginning subdirectories will be cleaned.</p>   </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Display notice messages. The corresponding configuration file option is <i>verbose</i>.     </dd>
</dl> <h2>SELECTING FILES</h2>
<dl> 
<dt><b>-A</b></dt> 
<dd>All files in the current directory will get a slides, except .html or dot-beginning files. Files are matched as images or movies first, and then reverted as simple files instead. The corresponding configuration file option is <i>add_all_files</i>. See <b>-S</b> for details about adding slides for subdirectories.   </dd> 
<dt><b>--exclude</b><i> &lt;s&gt;</i></dt> 
<dd>Exclude files whose name matches <i>&lt;s&gt;</i>. The corresponding configuration file option is <i>exclude</i>.   </dd> 
<dt><b>--include</b><i> &lt;s&gt;</i></dt> 
<dd>Include files whose name matches <i>&lt;s&gt;</i> and where previously excluded. The corresponding configuration file option is <i>include</i>.   </dd> 
<dt><b>-P</b><i> &lt;subdir&gt;</i></dt> 
<dd>Use photos in the subdirectory instead of the working directory. May be used multiple times to group multiple subdirectories in the same gallery. The path of the subdirectory must be given as a relative path (relative to <b>.</b> or to the path given to <b>-d</b>). The corresponding configuration file option is <i>section_dir</i>.   </dd> 
<dt><b>--Pall</b></dt> 
<dd>Use photos in all subdirectories all the working directory as if <b>-P</b> was used for all of them. The corresponding configuration file option is <i>recursive_sections</i>.   </dd> 
<dt><b>--Ps</b></dt> 
<dd>Add a horizontal line and the subdirectory name as a title at the beginning of each section. The corresponding configuration file options are <i>entitle_sections</i> and <i>separate_sections</i>.   </dd> 
<dt><b>-S</b></dt> 
<dd>Each subdirectory will get a dedicated slide. If a captions file exists, only the subdirectories that it defines will be processed. If no captions file exists, llgal will process all subdirectories but those whose name begins with a dot. The corresponding configuration file option is <i>add_subdirs</i>. <p>Contrary to <b>-R</b> this option will not make llgal run recursively in subdirectories. <b>-S</b> does only define the list of subdirectories that appear in the current gallery.</p>     </dd>
</dl> <h2>LAYOUT OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Write image dimensions and sizes under each thumbnail on the index page, and under each slide if <b>--sx</b> or <b>--sy</b> was passed. The corresponding configuration file options are <i>show_dimensions</i> and <i>show_size</i>. This only works if the ImageMagick command <b>identify</b> is present.   </dd> 
<dt><b>--ad</b></dt> 
<dd>Like <b>-a</b> but write only the image dimensions. The corresponding configuration file option is <i>show_dimensions</i>.   </dd> 
<dt><b>--as</b></dt> 
<dd>Like <b>-a</b> but write only the image sizes. The corresponding configuration file option is <i>show_size</i>.   </dd> 
<dt><b>--asu</b><i> &lt;s&gt;</i></dt> 
<dd>Define the unit used to show file sizes. Default is <b>&quot;kB&quot;</b>. The corresponding configuration file option is <i>show_size_unit</i>.   </dd> 
<dt><b>--cc</b><i> [&lt;s&gt;]</i></dt> 
<dd>Generates <i>captions</i> from image comment tag. If no argument is given, llgal first tries the standard comment (for instance JFIF or GIF), then tries Exif comments if the previous one is empty, and then tries Exif image description. The corresponding configuration file option is <i>make_caption_from_image_comment</i>. <p>An argument such as <i>std</i> or <i>exif</i> or <i>exifdesc</i> might be added to force the use of only standard comment, only Exif comment, or only Exif image description.</p> <p>An argument such as <i>exif,std</i> will make llgal try Exif comment first.</p> <p>An argument such as <i>std+exifdesc</i> will use the combination of standard comment and Exif description.</p> <p>Passing <b>--cc</b> without argument is thus equivalent to passing <b>--cc</b> <i>std,exif,exifdesc</i>.</p>   </dd> 
<dt><b>--cf</b></dt> 
<dd>Generates <i>captions</i> from file names (strips extension, except for directories). The corresponding configuration file option is <i>make_caption_from_filename</i>.   </dd> 
<dt><b>--ct [strftime_format]</b></dt> 
<dd>Add image timestamp tag to the generated captions, and change its format if the optional argument is given (replaces the old --ctf option). The corresponding configuration file option are <i>make_caption_from_image_timestamp</i> and <i>timestamp_format_in_caption</i>.   </dd> 
<dt><b>--codeset</b><i> codeset</i></dt> 
<dd>Change the encoding in the header of the generated HTML pages. By default, the encoding is got from the locale configuration. The corresponding configuration file option is <i>codeset</i>.   </dd> 
<dt><b>--exif</b><i> [&lt;tag1,tag2,...&gt;]</i></dt> 
<dd>Display a table of EXIF tags under each image slide. The corresponding configuration file options are <i>show_exif_tags</i> and <i>show_all_exif_tags</i>. <p>If an argument is given, it contains a comma-separated list of tags. The tag names have to be passed as shown by <b>exiftool -list</b>. If no argument is given, all available Exif tags are displayed.</p> <p>The tags are displayed using their description as given by <b>exiftool -s myimage</b>.</p>   </dd> 
<dt><b>--fe</b></dt> 
<dd>Show a film effect in the index of thumbnails. The aspect of this effect may be configured by replacing the tile file that llgal puts in <i>.llgal</i>. The corresponding configuration file option is <i>show_film_effect</i>.   </dd> 
<dt><b>-i</b><i> &lt;file&gt;</i></dt> 
<dd>Name of the main thumbnail index file. The default is <b>index</b>, as desirable for most web servers. The corresponding configuration file option is <i>index_filename</i>. <p>The default extension is <b>html</b> and might be changed with <b>--php</b> or the <i>www_extension</i> configuration option.</p>   </dd> 
<dt><b>-k</b></dt> 
<dd>Use the image captions for the HTML slide titles. The default behavior is to use the image names. The corresponding configuration file option is <i>make_slide_title_from_caption</i>.   </dd> 
<dt><b>-L</b></dt> 
<dd>Do not create thumbnails for text and links (including video, file and url), but list them as a text line between thumbnail rows in the main gallery index. Might be used when the directory only contains subgalleries and thus does not need any thumbnail. The corresponding configuration file option is <i>list_links</i>.   </dd> 
<dt><b>--lang</b><i> locale</i></dt> 
<dd>Change the locale used to translate the text that is automatically generated in the HTML pages. The corresponding configuration file option is <i>language</i>. Note that the <b>LANGUAGE</b> environment variable might prevent this option from working if set.   </dd> 
<dt><b>--li</b></dt> 
<dd>Replace link labels in slides (usually <b>Index</b>, <b>Prev</b> and <b>Next</b>) with images (usually <i>index.png</i>, <i>prev.png</i> and <i>next.png</i>). The corresponding configuration file options are <i>index_link_image</i>, <i>prev_slide_link_image</i> and <i>next_slide_link_image</i>.   </dd> 
<dt><b>--lt</b></dt> 
<dd>Replace link labels in slides (usually <b>Prev</b> and <b>Next</b>) with a thumbnail to preview previous/next slide. The corresponding configuration file options are <i>prev_slide_link_preview</i> and <i>next_slide_link_preview</i>. <p>If passed together with <b>--li</b>, thumbnail preview is used for links to previous/next slide while the image is for the link to the index is kept.</p>   </dd> 
<dt><b>-n</b></dt> 
<dd>Use the image file names for the HTML slide files. Otherwise the default behavior is to simply name your slides <i>slide_1.html</i>, <i>slide_2.html</i>, and so on. <p>The corresponding configuration file option is <i>make_slide_filename_from_filename</i>.</p>   </dd> 
<dt><b>--nc</b></dt> 
<dd>Omit the image count from the captions. The corresponding configuration file option is <i>slide_counter_format</i>.   </dd> 
<dt><b>--nf</b></dt> 
<dd>Omit the link from scaled images in slides to full unscaled images. The corresponding configuration file option is <i>slide_link_to_full_image</i>.   </dd> 
<dt><b>-p</b><i> &lt;n&gt;</i></dt> 
<dd>The cellpadding value of the thumbnail index tables. The default is <b>3</b>. The corresponding configuration file option is <i>index_cellpadding</i>.   </dd> 
<dt><b>--php</b></dt> 
<dd>Change the default extension of generated webpages from <i>html</i> to <i>php</i>. The corresponding configuration file option is <i>www_extension</i>. <p>Note that template names are not modified and keep their <i>html</i> extension even if they contain some PHP code. Note that llgal will only remove existing webpages corresponding to this extension when generating a new gallery or cleaning.</p>   </dd> 
<dt><b>--parent-gal</b></dt> 
<dd>Add links to the parent directory. The corresponding configuration file option is <i>parent_gallery_link</i>. <p>This option is used internally for recursive galleries, and thus not documented in <b>--help</b>. These links are stored as a header and a footer for the index. The text in the links might be changed through the <b>parent_gallery_link_text</b> configuration option.</p>   </dd> 
<dt><b>--Rl</b></dt> 
<dd>Add links between subgalleries. The corresponding configuration file option is <i>link_subgalleries</i>.   </dd> 
<dt><b>-s</b></dt> 
<dd>For the simplest setup, omit all HTML slides. Clicking the thumbnails on the main page will just take users to the plain image files. The corresponding configuration file option is <i>make_no_slides</i>.   </dd> 
<dt><b>--sort</b><i> [rev]&lt;name|iname|size|time|none&gt;</i></dt> 
<dd>Change sort criteria when scanning files in the working directory. Default is <b>&quot;name&quot;</b>. Setting to the empty string means <b>none</b>. <b>iname</b> is case insensitive sort by names. <b>date</b> means <b>time</b>. <b>rev</b> might be added for reverse sort. The corresponding configuration file option is <i>sort_criteria</i>.   </dd> 
<dt><b>--sx</b><i> &lt;n&gt;</i></dt> 
<dd>Instead of using the original image in the slides, insert a scaled image whose width is less than <b>&lt;n&gt;</b> pixels. The corresponding configuration file option is <i>slide_width_max</i>. Useful if your digital camera spits out large images, like 1600x1200. Clicking on the scaled copies in the HTML slides lets users see the full unscaled images. The default is <b>0</b> (width is unlimited). You must use <b>-f</b> to force regeneration of scaled images if you want to change the value of <b>--sx</b>.   </dd> 
<dt><b>--sy</b><i> &lt;n&gt;</i></dt> 
<dd>Instead of using the original image in the slides, insert a scaled image whose height is less than <b>&lt;n&gt;</b> pixels. The corresponding configuration file option is <i>slide_height_max</i>. Useful if your digital camera spits out large images, like 1600x1200. Clicking on the scaled copies in the HTML slides lets users see the full unscaled images. The default is <b>0</b> (height is unlimited). You must use <b>-f</b> to force regeneration of scaled images if you want to change the value of <b>--sy</b>.   </dd> 
<dt><b>--templates</b><i> &lt;dir&gt;</i></dt> 
<dd>Add a directory to the list of template locations. The corresponding configuration file option is <i>additional_template_dir</i>.   </dd> 
<dt><b>--title</b><i> &lt;s&gt;</i></dt> 
<dd>Substitutes the string <i>&lt;s&gt;</i> for <b>&lt;!--TITLE--&gt;</b> in the index. The default is <b>Index of Pictures</b>. It overrides the configuration file option <i>index_title_default</i>.   </dd> 
<dt><b>--tx</b><i> &lt;n&gt;</i></dt> 
<dd>Scale thumbnails so that their width is at most <i>&lt;n&gt;</i> pixels. The default is <b>113</b>. The corresponding configuration file option is <i>thumbnail_width_max</i>. If <b>0</b> is used, the width is unlimited. Changing this value does not affect the maximal height (see <b>--ty</b>). You must use <b>-f</b> to force regeneration of thumbnails if you want to change the value of <b>--tx</b>.   </dd> 
<dt><b>--ty</b><i> &lt;n&gt;</i></dt> 
<dd>Scale thumbnails so that their height is at most <i>&lt;n&gt;</i> pixels. The default is <b>75</b>. The corresponding configuration file option is <i>thumbnail_height_max</i>. Changing this value does not affect the maximal width (see <b>--tx</b>). You must use <b>-f</b> to force regeneration of thumbnails if you want to change the value of <b>--ty</b>.   </dd> 
<dt><b>-u</b></dt> 
<dd>Write image captions under each thumbnail on the index page. If you have a <i>captions</i> file, then the captions are read from there. The corresponding configuration file option is <i>show_caption_under_thumbnails</i>.   </dd> 
<dt><b>--uc</b><i> &lt;url&gt;</i></dt> 
<dd>Assume the CSS file is available on <i>&lt;url&gt;</i> and thus do not use a local one. If ending with a slash, the CSS filename will be appended. The corresponding configuration file option is <i>css_location</i>.   </dd> 
<dt><b>--ui</b><i> &lt;url&gt;</i></dt> 
<dd>Assume that the filmtile image and index/prev/next slide link images are available on <i>&lt;url&gt;</i> and thus do not use local ones. Their filename will be appended to the given location. Each image location may be also changed independently (See <b>CONFIGURATION</b> for the list of configuration options). The corresponding configuration file options are <i>filmtile_location</i>, <i>index_link_image_location</i>, <i>prev_slide_link_image_location</i> and <i>next_slide_link_image_location</i>.   </dd> 
<dt><b>-w</b><i> &lt;n&gt;</i></dt> 
<dd>Set the thumbnail rows to be <i>&lt;n&gt;</i> images wide in the main index file. Default is <b>5</b>. The corresponding configuration file option is <i>thumbnails_per_row</i>.   </dd> 
<dt><b>--wx</b><i> &lt;n&gt;</i></dt> 
<dd>Set the thumbnail rows to be <i>&lt;n&gt;</i> pixels wide at maximum. The number of thumbnails per row, given in <b>-w</b> is reduced if necessary. The corresponding configuration file option is <i>pixels_per_row</i>. Default is to honor <b>-w</b> without regard to the resulting row width.   </dd> 
<dt><b>--www</b></dt> 
<dd>Make all generated files world-readable. The corresponding configuration file option is <i>www_access_rights</i>.     </dd>
</dl> <h2>CAPTIONS</h2>
<p>When called with <b>--gc</b> llgal generates (or updates if already existing) the <i>captions</i> file in the <i>.llgal/</i> subdirectory.</p>
<p>When <b>--gc</b> is not passed, if the <i>captions</i> file exists, llgal will automatically use it to generate slide captions in the gallery. If <i>captions</i> does not exist, llgal generates captions on the fly and use them in the gallery.</p>
<p>Generating the <i>captions</i> file with <b>--gc</b> before actually using it makes it possible to modify them (especially to add comments) or change the order of the slides in the gallery</p>
<p><b>IMG: &lt;filename&gt; ---- &lt;caption&gt;</b></p>
<p>defines an image (when omitted, <b>IMG:</b> is the default type).</p><p><b>MVI: &lt;filename&gt; ---- &lt;linktext&gt; ---- &lt;caption&gt;</b></p><p>defines a movie.</p><p><b>TXT: &lt;text in slide&gt; ---- &lt;caption&gt;</b></p><p>defines a text slide.</p><p><b>LNK: &lt;url&gt; ---- &lt;linktext&gt; ---- &lt;caption&gt;</b></p><p>defines a link slide.</p><p><b>LNKNOSLIDE: &lt;url&gt; ---- &lt;linktext&gt;</b></p><p>defines a direct link to the target, without any slide.</p><p><b>FIL: &lt;url&gt; ---- &lt;linktext&gt; ---- &lt;caption&gt;</b></p><p>defines a link to another file (typically neither an image nor a movie)</p><p><b>DIR: &lt;dir&gt; ---- &lt;linktext&gt; ---- &lt;caption&gt;</b></p><p>defines a subdirectory slide.</p><p><b>BREAK</b></p><p>forces a line break in the row of thumbnails</p><p><b>LINE</b></p><p>forces a line break in the row of thumbnails and inserts a horizontal line.</p><p><b>TITLE: &lt;title&gt;</b></p><p>defines the title of the gallery.</p><p><b>INDEXHEAD: &lt;one header&gt;</b></p><p>defines a header (multiple ones are possible).</p><p><b>INDEXFOOT: &lt;one footer&gt;</b></p><p>defines a footer (multiple ones are possible).</p><p><b>PARENT: &lt;linktext&gt;</b></p><p>defines the label of the link to the parent gallery.</p><p><b>PREV: &lt;linktext&gt; ---- &lt;url&gt;</b></p><p>defines the label of the link to the previous gallery located by <i>&lt;url&gt;</i>.</p><p><b>NEXT: &lt;linktext&gt; ---- &lt;url&gt;</b></p><p>defines the label of the link to the next gallery located by <i>&lt;url&gt;</i>.</p><p><b>REPLACE: &lt;text&gt; ---- &lt;replacement&gt;</b></p><p>adds a substitution to be applied to generated HTML pages.</p>
<dl> 
<dt>Note that you can use whatever HTML syntax in the captions.</dt> 

</dl><p><br/>
Line beginning with a # are ignored.</p><p>When generating a captions file, the <i>captions.header</i> file is inserted at the top of the file to detail the syntax.</p>

 <h2>CONFIGURATION</h2>
<p>Before parsing command line options, llgal reads several configuration files. It starts with <i>/etc/llgal/llgalrc</i> then reads <i>$HOME/.llgal/llgalrc</i> and finally the <i>.llgal/llgalrc</i> file in the gallery directory.</p>
<p>Additional configuration files may also be defined with the <b>--config</b> option. These will be parsed during command-line parsing, when <b>--config</b> is met.</p>
<p>In case of recursive generation (with <b>-R</b> ) in multiple subdirectories, the system- and user-wide configuration files and those passed to <b>--config</b> are taken in account for all galleries. However, only the local <i>.llgal/llgalrc</i> file is used for each gallery. Especially, the one in the root gallery directory is only taken in account when generating the root gallery, not when generating those in subdirectories. To use a same specific configuration file for the root gallery and all subgalleries, the <b>--config</b> option may be used.</p>
<p>All these files may change llgal configuration in the same way command line options do, and even more. All following options may also be used on the command line through <b>--option</b> <i>'variable = value'</i>.</p>
<p>See also the manpage of <i>llgalrc</i> or <i>/etc/llgal/llgalrc</i> for details about these options and their default values.</p>

 <h2>THUMBNAILS AND SCALED IMAGES GENERATION</h2>
<p>By default, llgal uses convert to create thumbnails and scaled images (the ones that appear in the slides when <i>--sx</i> or <i>--sy</i> was passed). The command lines used to generate those images from your original images are defined by the following configuration options:</p>
<p><i>scaled_create_command = convert --scale &lt;MAXW&gt;x&lt;MAXH&gt; -- &lt;IN&gt; &lt;OUT&gt;</i></p>
<p><i>thumbnail_create_command = convert --scale &lt;MAXW&gt;x&lt;MAXH&gt; -- &lt;IN&gt; &lt;OUT&gt;</i></p>
<p>You may change the value of these options to change the way the generation is done. <b>&lt;IN&gt;</b> and <b>&lt;OUT&gt;</b> will be replaced by <b>llgal</b> at runtime with the filename of the original and generated target images.</p>
<p><b>&lt;MAXW&gt;</b> and <b>&lt;MAXH&gt;</b> will be replaced by the maximal width and length of the generated images. Note that one of them might not be limited (depending on other configuration variable), making it be replaced by an empty string, eventually leading to empty parameters being passed to your program. If your program does not like that, you might want to create a wrapper shell script which will take care of accepting these. Another solution would be to replace <i>unlimited</i> with <i>limited by a huge value</i> in your configuration and adapt your program to deal with it.</p>

 <h2>TEMPLATES</h2>
<p>When generation web pages, the following fields will be replaced from the templates by the associated value (computed by llgal).</p>
<p><b>&lt;!--TITLE--&gt;</b></p>
<p>The title of the index.</p><p><b>&lt;!--CSS--&gt;</b></p><p>The CSS style-sheet.</p><p><b>&lt;!--CREDITS--&gt;</b></p><p>The credits line given by <i>credits_text</i> configuration option.</p><p><b>&lt;!--VERSION--&gt;</b></p><p>The version of the program used to generate the gallery.</p><p><b>&lt;!--INDEX-FILE--&gt;</b></p><p>The filename of the index to used in &lt;a href=&quot;&quot;&gt; attributes. May also contain additional attributes to be appended after href.</p><p><b>&lt;!--INDEX-LINK-TEXT--&gt;</b></p><p>The label of the link to the index (might be an image).</p><p><b>LLGAL-CODESET</b></p><p>The character encoding, usually set to iso-8859-1 or utf-8.</p><p><b>LLGAL-OPTIONS</b></p><p>The options that were passed to llgal on the command line to generate the gallery.</p>
<p>When generating the index from template <i>indextemplate.html</i>, the following additional fields will also be replaced.</p>
<p><b>&lt;!--HEADERS--&gt;</b></p>
<p>The list of headers that are given in the captions file.</p><p><b>&lt;!--FOOTERS--&gt;</b></p><p>The list of footers that are given in the captions file.</p>
<p>When generating slides from template <i>slidetemplate.html</i>, the following additional fields will also be replaced.</p>
<p><b>&lt;!--SLIDE-TITLE--&gt;</b></p>
<p>The title of the slide.</p><p><b>&lt;!--THIS-SLIDE-STYLE--&gt;</b></p><p>The style of the slide contents (is defined in the CSS style-sheet).</p><p><b>&lt;!--SLIDE-NUMBER--&gt;</b></p><p>The index of the slide, with leading zeros.</p><p><b>&lt;!--SLIDE-TOTAL--&gt;</b></p><p>The amount of slides.</p><p><b>&lt;!--SLIDE-COUNTER--&gt;</b></p><p>The slide counter according to slide_counter_format as in the caption.</p><p><b>&lt;!--IMAGE-CAPTION--&gt;</b></p><p>The caption of the slide.</p><p><b>&lt;!--EXIF-TABLE--&gt;</b></p><p>The table of EXIF tags.</p><p><b>&lt;!--EXIF-%tag%--&gt;</b></p><p>The value of the image EXIF tag %tag%. The tag name %tag% must match the name reported by <b>exiftool -s myimage</b>. Note that a single replacement may be performed per template line.</p><p><b>&lt;!--THIS-SLIDE--&gt;</b></p><p>The actual contents of the slide (might be an image).</p><p><b>&lt;!--PREV-SLIDE--&gt;</b> and <b>&lt;!--NEXT-SLIDE--&gt;</b></p><p>The filename of the previous and next slides.</p><p><b>&lt;!--NEXT-SLIDE-LINK-TEXT--&gt;</b> and <b>&lt;!--PREV-SLIDE-LINK-TEXT--&gt;</b></p><p>The label of the link to previous and next slides (might be an image).</p>
<p>Additionally, it is possible to define use custom fields in the templates and define their replacement with some <b>REPLACE</b> entries in the captions file. See <b>CAPTIONS</b> for details.</p>
<p>When modifying the templates, beware that the HTML syntax requires double-quotes around filenames, URL, etc. These double-quotes will never be automatically added when replacing these automatic variables. So you must keep double-quotes around variables when needed, for instance:</p>
<p><b>&lt;a href=&quot;&lt;!--NEXT-SLIDE--&gt;&quot;&gt;&lt;!--NEXT-SLIDE-LINK-TEXT--&gt;&lt;/a&gt;</b></p><p>will be changed into</p><p><b>&lt;a href=&quot;slide_04.html&quot;&gt;Next slide&lt;/a&gt;</b></p>

 <h2>LANGUAGE</h2>
<p>The language that llgal uses to generate text in HTML pages is chosen from the localization configuration. If the chosen language is available in llgal translations, it will be used instead of the default english.</p>
<p>As usual with <b>gettext</b>, it is possible to override the localisation configuration by changing <b>LANG</b>, <b>LC_MESSAGES</b> or <b>LANGUAGE</b> environment variables.</p>
<p>If the desired language is not available in llgal translations, or if the user wishes to change the text values, he might create an additional configuration file (or modify the system-wide one) to update all configuration options of the <b>Text</b> section.</p>
<p>The locale configuration might be overridden with the <b>--lang</b> option or <b>language</b> configuration option. But, the <b>LANGUAGE</b> environment variable appears to prevent this from working if set.</p>

 <h2>CHARACTER ENCODING</h2>
<p>If a filename contains non-ascii characters which are not safely representable in a URL, llgal will escape them using the method RFC 2396 specifies. This may raise problems if the web server has a different notion of character encoding than the machine llgal runs on. See also <i>http://www.w3.org/TR/html4/appendix/notes.html#h-B.2</i></p>
<p>Character encoding is chosen from the locale configuration and set in the HTML headers. It may be overridden by using <b>--codeset</b> or the <b>codeset</b> configuration option.</p>

 <h2>NOTES</h2>
<p>Note that all numerical options may be reset to their default value by setting them a negative value.</p>

 <h2>FILES</h2>
<p><i>/etc/llgal/llgalrc</i>, <i>$HOME/.llgal/llgalrc</i>, <i>.llgal/llgalrc</i></p>
<p>System-wide, per-user and local configuration files. See <b>CONFIGURATION</b> for details.</p><p><i>/usr/share/llgal/captions.header</i></p><p>Captions syntax description file that is inserted at the top of generated captions file.</p><p><i>/usr/share/llgal/llgal.css</i></p><p>The default style-sheet template.</p><p><i>/usr/share/llgal/tile.png</i></p><p>The tiled image used for the film effect.</p><p><i>/usr/share/llgal/index.png</i></p><p>The link image used for the index.</p><p><i>/usr/share/llgal/prev.png</i></p><p>The link image used for the previous slide.</p><p><i>/usr/share/llgal/next.png</i></p><p>The link image used for the next slide.</p><p>All files are required on the website. llgal will copy them to the local <i>.llgal/</i> file during gallery generation.</p><p><i>/usr/share/llgal/indextemplate.html</i></p>
<p>The default index template file.</p><p><i>/usr/share/llgal/slidetemplate.html</i></p><p>The default file used to generate slides.</p><p>These files are not required on the website. But, llgal will use them to generate HTML webpages of the gallery by replacing several fields with text or images. See <b>TEMPLATES</b> for details.</p><p>The user may change all these templates by storing files with the same name in its user template directory <i>$HOME/.llgal/</i> or in the local <i>.llgal/</i> directory. The former defines user-specific templates that will be used each time the user generate a gallery. The later defines gallery-specific templates that will be used for the local gallery. A local template is used by default if it exists. A user template is used if it exists and no local template exists. Finally, system-wide templates are used if no local and user templates override them.</p>
<p>It is also possible to add custom template directories (with <b>--templates</b>) that will be used to get templates before trying in the user and in the system-wide template directories.</p>
<p>The option <b>--gt</b> might be used to get copies of template files in the local or in the user template directory.</p>

 <h2>EXAMPLES</h2>
<p>Run <b>llgal</b> in a directory with <i>jpg</i>, <i>gif</i>, <i>png</i>, <i>mpg</i> or <i>avi</i> files to see what it does. Then play with the options described above and use <b>-h</b> if you need a quick listing.</p>

 <h2>BUGS</h2>
<p>There are always some. If you find any let me know.</p>

 <h2>SEE ALSO</h2>
<p><b>llgalrc</b>(5)</p>

 <h2>AUTHOR</h2>
<p>Brice Goglin</p>
