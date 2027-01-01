---

title: "cdlabelgen(1)"
name: "cdlabelgen"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdlabelgen/"
description: "cdlabelgen – CD/DVD labels, jewel case inserts, and envelopes creator. Generates frontcards and traycards for CD cases, single-cd envelopes, DVD case inserts, as well as output suitable for direct printing on CD/DVD."
---

<p>cdlabelgen – CD/DVD labels, jewel case inserts, and envelopes creator. Generates frontcards and traycards for CD cases, single-cd envelopes, DVD case inserts, as well as output suitable for direct printing on CD/DVD.</p> <h2>SYNOPSIS</h2>
<pre><code>cdlabelgen [ -c &lt;category&gt; -s &lt;subcategory&gt; -i &lt;item1%item2%etc&gt; -f &lt;itemsfile&gt; -v &lt;num_items_cover&gt; -e &lt;cover_epsfile&gt; -S &lt;cover_eps_scaleratio&gt;[,&lt;image_x_offset&gt;,&lt;image_y_offset_inches&gt;] -E &lt;tray_epsfile&gt; -T &lt;tray_eps_scaleratio&gt;[,&lt;image_x_offset&gt;,&lt;image_y_offset_inches&gt;] -d &lt;date&gt; -D -o &lt;outputfile&gt; -t &lt;template&gt; -b -C -w -h -m -M -O -p -y &lt;page_offset_inches&gt; -l &lt;line_width_points&gt;] --create-dvd-inside --create-dvd-outside --slim-double-case --double-case --create-cdlabel --rotate-endcaps --plaque-color &lt;r,g,b&gt; --category-color &lt;r,g,b&gt; --subcategory-color &lt;r,g,b&gt; --text-color &lt;r,g,b&gt; -n &lt;volume/number in set&gt; --rows-columns &lt;row_count_for_items,column_count_for_items&gt; --tray-overlay &lt;overlay_epsfile&gt; --tray-overlay-scaleratio &lt;image_scaleratio&gt;[,&lt;x_offset&gt;,&lt;y_offset&gt;]</code></pre><h2>VERSION</h2>
<dl> 
<dt>Version 4.2.0, April 2012</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>cdlabelgen's purpose in life is twofold:</p>
<ul> <li>To be run automatically and swiftly from a shell script and automatically generate a frontcard and a traycard for a cd--usually data archive cd's. The traycard (which goes behind the CD itself) is U-shaped and the ends of the CD case bear the label of what the CD is. Inside inserts for DVDs are also supported.</li> <li>To have a minimum of dependencies--cdlabelgen only requires perl.</li>
</ul>
<p>cdlabelgen was designed to simplify the process of generating labels for CD's. It originated as a program to allow auto generation of frontcards and traycards for CD's burned via an automated mechanism (specifically for archiving data), but has now become popular for labelling CD compilations of mp3's, and copies of CDs. Note that cdlabelgen does not actually print anything--it just spits out postscript, which you can then do with as you please. It can also be combined with output from other programs such as &quot;barcodegen&quot; - to print a barcode as a tray overlay image.</p>
<p>The latest version of cdlabelgen as well as this document can be found at http://www.aczoom.com/tools/cdinsert/. The software package includes CGI scripts that can be used to serve cdlabelgen over the internet. An older version may be available at: http://www.red-bean.com/~bwf/software/cdlabelgen/.</p>
<p>cdlabelgen comes with several eps images for you to use on your labels. These images can be found in /usr/local/lib/cdlabelgen or /usr/share/cdlabelgen or /opt/lib/cdlabelgen/ or /usr/local/share/cdlabelgen, depending on your installation. Included are a Recycling icon, an mp3 icon, the Compact Disc icon (with and without 'Digital' on it), Tux the penguin, and the new Debian 'swirl' logo. Two color background images called Music Notes are also available.</p>
<p>CDs: cdlabelgen prints a 'tongue' as part of the traycard. This folds around and is viewable from the front in jewel boxes that are entirely clear (CD holder piece is not opaque). If you do not have a clear CD holder in your jewel box, you may find it easier to just cut the 'tongue' off--it's a bit easier to fold without it.</p>
<p>Paper Sizes: Normal CD cases, Slim CD cases, DVD inside inserts can be printed on a letter or A4 sized page. CD/DVD Envelopes and DVD outside inserts will not fit on a letter sized paper, a larger paper size will be needed to make it fit.</p>
<p>cdlabelgen requires Perl Version 5.003 or greater. Ghostscript is not required, but <b>is</b> recommended so that you can test out your labels without wasting paper.</p> <h2>SWITCHES</h2>
<dl> 
<dt><b>-c, --category &lt;category</b>&gt;</dt> 
<dd>Set the category (title) for the CD</dd> 
<dt><b>-s, --subcategory &lt;subcategory</b>&gt;</dt> 
<dd>Set the subcategory (subtitle) for the CD</dd> 
<dt><b>-i, --items &lt;items</b>&gt;</dt> 
<dd>'items' should be a '%' separated list of items to print on the traycard of the CD. Note that if the number of items are too many to fit on the tray card, cdlabelgen will leave out some items at the end. cdlabelgen automatically flows the items into 2, 3, 4, or 5 columns and scales the fontsize accordingly, unless the &quot;-P&quot; option is used. You can insert blank lines by inserting 2 percent signs in a row into the items list.</dd> 
<dt><b>-f, --items-from-file &lt;filename</b>&gt;</dt> 
<dd>Get item names from file named filename. Each item should be on its own line separated by carriage returns. cdlabelgen automatically flows the items into 2, 3, 4, or 5 columns and scales the fontsize or clips the items as needed. You can insert blank lines by placing blank lines between items in this file. <p>Special commands can be embedded in the file, all of these commands should be present starting at the first column of the line. The codes are used to change the font for an item, the code itself is not printed in the output.</p>  <pre> {#BI}     - make the item bold and italic
 {#I}      - make the item italic
 {#B}      - make the item bold
 {#M}      - make the item mono-spaced (Courier font)
 {#MB}     - make the item monospaced and bold (Courier-Bold font)
    </pre> <p>Example:</p>  <pre> {#MB}    Text 1 Item
would print the line &quot;    Text 1 Item&quot; in a monospaced bold font.
    </pre> </dd> 
<dt><b>-v, --cover-items &lt;number_of_items_for_cover</b>&gt;</dt> 
<dd>Normally, all the items are printed on the tray card. But if you have a large number of items, you may wish to print some items on the cover, and rest on the tray card. This option provides a way of specifying how many items should be printed on the cover. Default is 0 (i.e., print no item on the cover, print all items on the tray). The items to be printed on the cover are taken from the list of items, from the top of the list. Note that if the number of items is too many to fit on the cover, it will result in items being dropped. As of Jan 2002, around 250-300 items can be fitted on the cover or the tray, depending on whether a title/subtitle/date is used or not.</dd> 
<dt><b>-d, --date &lt;date</b>&gt;</dt> 
<dd>Set the date to be used as 'date' if not set or not overridden with the <b>-D</b> flag, today's date will be used (default is today's date). Use this option if you don't like cdlabelgen's default format of YYCC-MM-YY, for example.</dd> 
<dt><b>-D, --no-date</b></dt> 
<dd>Do not print <b>any</b> date (overrides <b>-d</b> as well)</dd> 
<dt><b>-e, --cover-image &lt;cover_epsfile</b>&gt;</dt> 
<dd>Filename of eps file to print on cover. Note that cdlabelgen requires that the eps file contain a proper '%%BoundingBox LLx LLy URx URy' declaration according to the PostScript Document Structuring Conventions. cdlabelgen uses this line to determine the dimensions of the eps graphic so that it can position it appropriately on the cover. Note that cdlabelgen first looks for this file in your working directory. If it doesn't find it there, it will look in the list of directories where the default eps files are stored (see @where_is_the_template). This makes it easy to use the images shipped with cdlabgelgen without typing miles of pathnames.</dd> 
<dt><b>-S, --cover-image-scaleratio &lt;cover_eps_scaleratio [,image_x_offset,image_y_offset_inches]</b>&gt;</dt> 
<dd>The ratio by which you want to scale the epsfile that appears on the cover. If you omit this flag, cdlabelgen assumes a scaleratio of 1.0. This flag allows you to squeeze larger graphics into the cover or expand smaller graphics to fill the cover. Scaleratio must be a number (int or float). <p>If the scale value passed is 0 (or 0.0), then the logo is used as a background image - it will be scaled as required to fit the entire cover.</p> <p>The -S option also takes optional translate arguments. Normally images are printed on the cover and the tray so that the bottom-right of the image is anchored to the bottom-right of the cover or tray. To move the images away from the bottom and right borders, use this option. For example, to leave two inches of gap between the image and the bottom border, and 0.5 inches from the left border, and use 1.0 scaleratio, use this: <b>-S 1.0,-2,0.5</b></p> <p>This offset only applies when the image is being used as a logo - i.e., image is not being used as background to fill the entire cover or tray.</p> </dd> 
<dt><b>-E, --tray-image &lt;tray_epsfile</b>&gt;</dt> 
<dd>Filename of eps file to print on traycard. Note that cdlabelgen requires that the eps file contain a proper '%%BoundingBox LLx LLy URx URy' declaration according to the PostScript Document Structuring Conventions. cdlabelgen uses this line to determine the dimensions of the eps graphic so that it can position it appropriately on the cover. Note that cdlabelgen first looks for this file in your working directory. If it doesn't find it there, it will look in the list of directories where the default eps files are stored (see @where_is_the_template). This makes it easy to use the images shipped with cdlabgelgen without typing miles of pathnames.</dd> 
<dt><b>-T, --tray-image-scaleratio &lt;tray_eps_scaleratio [,image_x_offset,image_y_offset_inches]</b>&gt;</dt> 
<dd>The ratio by which you want to scale the epsfile that appears on the traycard. If you omit this flag, cdlabelgen assumes a scaleratio of 1. This flag allows you to squeeze larger graphics into the traycard or expand smaller graphics to fill the traycard. Scaleratio must be a positive number (int or float) specifying the scale. <p>If the scale value passed is the word <b>fill1</b>, then the image is used as a background - it is scaled so that it completely fills the interior tray card region. The value <b>0</b> (or 0.0) works same as the <b>fill1</b> argument.</p> <p>If the value passed is the word <b>fill2</b>, then the image is used as a background to fill more than just the tray. For normal CD cases, the image is scaled so that it completely fills both the tray card region, and the two endcaps (but not the extreme right-hand 'tongue-cap') for normal cd cases. For Slim CD cases or DVD Inside/Outside covers, the tray image will fill both the tray and cover regions (including any spines). For directly printing on a CD (--create-cdlabel), fill2 option works like the fill1 option.</p> <p>The -T option also takes optional translate arguments. Normally images are printed on the cover and the tray so that the bottom-right of the image is anchored to the bottom-right of the cover or tray. To move the images away from the bottom and right borders, use this option. For example, to leave two inches of gap between the image and the bottom border, and 0.5 inches from the left border, and use 1.0 scaleratio, use this: <b>-T 1.0,-2,0.5</b></p> <p>This offset only applies when the image is being used as a logo - i.e., image is not being used as background to fill the entire cover or tray.</p> </dd> 
<dt><b>-o, --output-file &lt;outputfile</b>&gt;</dt> 
<dd>If the <b>-o</b> flag is used, cdlabelgen prints to outputfile instead of STDOUT.</dd> 
<dt><b>-t, --template &lt;template</b>&gt;</dt> 
<dd>Specify explicitly which template to use. This is useful if you need to debug the PostScript code in the template, use a different template, or if you have created your own template to use in lieu of the one provided with cdlabelgen.</dd> 
<dt><b>-b, --no-tray-plaque</b></dt> 
<dd>Suppresses printing of the Plaque on the traycard, thus allowing you to either fit even more items on the traycard, or to use a slightly larger font size for the items.</dd> 
<dt><b>-C, --no-cover-plaque</b></dt> 
<dd>Suppresses printing of the plaque on the front cover, thus allowing a cover image that fills the front cover, but still displaying category and sub-category information in the other usual places.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>print out the usage message</dd> 
<dt><b>-w, --tray-word-wrap</b></dt> 
<dd>Enables word wrapping of the items that print on the traycard. Note that this is *not* extensively tested and may be buggy! Make sure that you preview your label before printing it if you use this flag. <p>If there is a problem with &quot;-w&quot;, the best option right now is to split lines in the input itself, and to omit the &quot;-w&quot; option.</p> </dd> 
<dt><b>-m, --slim-case</b></dt> 
<dd>Creates covers suitable for use in slim cd-cases, this means no tray card (the tray card is now the inside front cover). This creates a two page, folding cover insert. This could also be used in normal cd cases as an inside insert. <p>Slim case option can be used with outside dvd inserts ( --create-dvd-outside ) also - in which case the outside insert is created for half-height DVD case.</p> </dd> 
<dt><b>-O, --outside-foldout</b></dt> 
<dd>Output slim cd cover cases (or dvd inserts) with the order of the pages switched so the folding line lies on the outside of a normal case. Can be used when printing either the slim-cd-case or dvd-inside inserts. <p>This option is best used along with option -m (--slim-case) or --create-dvd-inside.</p> </dd> 
<dt><b>--rotate-endcaps</b></dt> 
<dd>Endcap text is rotated by 180 degrees, to flip the text around.</dd> 
<dt><b>-M, --create-envelope</b></dt> 
<dd>Creates covers suitable for use as envelopes for a CD. Guide lines are printed, to aid in folding the printout correctly.</dd> 
<dt><b>--create-dvd-inside</b></dt> 
<dd>Creates inserts suitable for use as inside insert for a normal DVD case. Guide lines are printed, to aid in folding the printout correctly. Note: DVD inserts may not print fully on Letter or A4 sized paper printers; it may require larger paper sizes.</dd> 
<dt><b>--create-dvd-outside</b></dt> 
<dd>Creates inserts suitable for use as outside cover inserts for a normal DVD case. Guide lines are printed, to aid in folding the printout correctly. Note: DVD inserts may not print fully on Letter or A4 sized paper printers; it may require larger paper sizes. <p>Slim case option ( --slim-case ) can be used with outside dvd inserts also - in which case the outside insert is created for half-height DVD case.</p> </dd> 
<dt><b>--double-case</b></dt> 
<dd>Create covers for double-sided DVD cases that hold 6 DVDs. Only double-width DVD cases are supported, double-width CD cases are not supported. Therefore, using --double-case also implies the --create-dvd-outside option. Note: DVD inserts may not print fully on Letter or A4 sized paper printers; it may require larger paper sizes.</dd> 
<dt><b>--slim-double-case</b></dt> 
<dd>Create covers for double-sided DVD cases that hold 6 DVDs in boxes 1.5 times the depth of normal dvd cases. Only DVD cases are supported with this option, slim-double-width CD cases are not supported. Therefore, using --slim-double-case also implies the --create-dvd-outside option. Note: DVD inserts may not print fully on Letter or A4 sized paper printers; it may require larger paper sizes.</dd> 
<dt><b>--create-cdlabel</b></dt> 
<dd>For directly printing on a CD or DVD. As of January 2005, there are inkjets printers that can print on certain types of blank CD/DVD discs. Only a small number of items can be printed on the CD, and the number of characters in the title and subtitle is also limited. Always check the output visually by using PostScript viewers or printing on paper, before printing on the CD. <p>With this option, the top portion of the disc represents the &quot;cover&quot; area - so arguments related to the cover: title (--category), subtitle (--subcategory), --no-cover-plaque, --cover-items, --cover-image, etc all apply to the top area. The bottom portion of the disc represents the &quot;tray&quot; area, so arguments related to the tray: --no-tray-plaque, --tray-image, etc all apply to the bottom area. The date (--date) string, if present, is printed along the bottom curved edge of the disc.</p> <p>Background images can be specified using the --cover-image option, modified as need by the --cover-image-scaleratio. If --tray-image is also specified, note that the cover image is printed first, then the tray image overwrites the cover image. The title/items text is then finally printed over all the images.</p> <p>The --no-tray-plaque and/or --no-cover-plaque (along with --cover-items) option is also recommended with --create-cdlabel, otherwise there may be no space for any items to be printed on the disc.</p> <p>The --clip-items option is also recommended.</p> </dd> 
<dt><b>-p, --clip-items</b></dt> 
<dd>Enables clipping of items; uses fixed font size for all items. Normally, the template.ps used by cdlabelgen will try to fit an item in a given column by reducing the font size if needed. This is ok if done for one or two items, but if done too often, it makes the tray card look ugly, with text of varying font sizes. <p>Use this option to use a fixed width font for all items. If the item is too large to fit in a column, the text will be clipped instead.</p> </dd> 
<dt><b>-y, --page-offset [&lt;page_x_offset_inches,]&lt;page_y_offset_inches</b></dt> 
<dd>Use this to move the entire output up or down (y_offset), to make the output fit on appropriate sized paper. For letter sized paper, 0.8 works well, and for A4 paper, 1.5 works well. The value is in units of inches. An optional X-axis offset can also be specified. Default values: 1 inch for X-axis, 0.8 inches for Y-axis.</dd> 
<dt><b>-l, --line-width &lt;line_width_points</b>&gt;</dt> 
<dd>Specify size in points of the edge and interior lines of the cover and tray card. If this is 0, then the lines are omitted for both the cover and tray (but guide cut lines are still printed). The size is specified in points (1 point is 1/72 inch).</dd> 
<dt><b>--plaque-color &lt;r,g,b</b>&gt;</dt> 
<dd>Specify a color to fill plaque. Color must be specified using the rgb components, each value should be between 0 and 255.</dd> 
<dt><b>--category-color &lt;r,g,b</b>&gt;</dt> 
<dd>Specify a color for category. Color must be specified using the rgb components, each value should be between 0 and 255.</dd> 
<dt><b>--subcategory-color &lt;r,g,b</b>&gt;</dt> 
<dd>Specify a color for subcategory. Color must be specified using the rgb components, each value should be between 0 and 255.</dd> 
<dt><b>--text-color &lt;r,g,b</b>&gt;</dt> 
<dd>Specify a color for text - this is used for the list of items, and the date display under the plaque and in the end-caps. Color must be specified using the rgb components, each value should be between 0 and 255.</dd> 
<dt><b>-n, --number-in-set &lt;string</b>&gt;</dt> 
<dd>Append volume information to the end of the date string. This should be a single string. If used in conjunction with &quot;-D&quot;, it will be in place of the date; otherwise, it is appended to the date as &quot; - &lt;number-in-set&gt;&quot;</dd> 
<dt><b>--rows-columns &lt;row_count_for_items,column_count_for_items</b>&gt;</dt> 
<dd>The --rows-columns options forces the list of items to be printed using that many rows, and that many columns. Both numbers have to be provided, no spaces, for example: --rows-columns=11,3 <p>The list of items is laid out in top-down, left-to-right fashion. Use blank items in the input, to get appropriately aligned columns.</p> <p>--rows-columns applies to the list of items wherever they are printed - normally on the tray only, but may include cover, or the top and bottom portions of the round printouts for direct CD label printing. Same values apply to all these variations, so if you need different number of rows/columns for cover vs tray, you can use two different runs of cdlabelgen, to get two postscript files, and pick the cover from one printout, and tray from the other. This will work for jewel-case inserts, but may not work for direct CD label printing.</p> </dd> 
<dt><b>--tray-overlay overlay_epsfile</b></dt> 
<dd>Filename of eps file to print as overlay on traycard. This image is printed over the background image (tray-image) as well as the list of items. Therefore, this is useful for things like barcodes. In terms of EPS file requirements, see the --tray-image option description.</dd> 
<dt><b>--tray-overlay-scaleratio tray_overlay_image_scaleratio[,image_x_offset,image_y_offset_inches]</b></dt> 
<dd>The ratio by which you want to scale the epsfile that is used with the --tray-overlay option, and optionally to translate the overlay. Normally overlay image is printed on the tray so that the bottom-right of the image is anchored to the bottom-right of the tray. To move the images away from the bottom and right borders, use this option. For example, to leave 0.1 inches of gap between the image and the bottom border, and 0.2 inches from the right border, and use 1.0 scaleratio (no scaling), use this: <b>--tray-overlay-scaleratio 1.0,-0.2,0.1</b></dd>
</dl> <h2>EXAMPLES</h2>
<pre>    cdlabelgen -c &quot;My Filesystem&quot; 
                 -s &quot;/usr/local/foo&quot;
                 -e postscript/recycle.eps &gt; foo.ps
    cdlabelgen -c &quot;title of cd&quot;
                 -s &quot;subtitle&quot;
                 -i &quot;Item 1%and Item 2%a third item here perhaps&quot;
                 -e postscript/recycle.eps -o bar.ps
    cdlabelgen -c &quot;Fitz&quot;
                 -s &quot;home directory&quot;
                 -o qux.ps
    cdlabelgen -c &quot;Backups&quot;
                 -s &quot;home directory&quot;
                 -n &quot;4 of 5&quot;
    Direct printing on a CD or DVD, if file &quot;example5.txt&quot; has list of items:
    cdlabelgen --clip-items --no-tray-plaque --date &quot;Jan 2005&quot;
      -c &quot;Collections 12&quot; -s &quot;- english songs -&quot;
      --cover-image &quot;music2.eps&quot; --cover-image-scaleratio 0.0
      --tray-image &quot;mp3.eps&quot; --tray-image-scaleratio 0.5,-0.5,2
      --page-offset 0.5,0.5 -f example5.txt -o test.ps
</pre> <h2>CHARACTER ENCODINGS - using ogonkify</h2>
<p>cdlabelgen uses the Helvetica family of fonts for various text items, using the default encoding of ISO-Latin1.</p>
<p>To use other encodings, the &quot;ogonkify&quot; program can be used; this is a package available at http://www.pps.jussieu.fr/~jch/software/ogonkify/ The output from cdlabelgen can be piped into ogonkify, example for Latin2 encoding:</p>

<pre>   cdlabelgen &lt;args&gt;  | ogonkify -H -eL2    &gt; &lt;outputfilename&gt;
</pre>
<p>See the man page for ogonkify for other possible values for the encoding.</p>
<p>Hint: if you always work with a particular encoding, you can just run ogonkify on template.ps - and use the output as the new template.ps.</p>

<pre>   ogonkify -H -eL2 template.ps &gt; template-enc.ps
</pre>
<p>This way ogonkify has to be run only once, cdlabelgen output will contain the correctly encoded fonts from the modified template.ps. Use the -t cdlabelgen option to specify the new template-enc.ps file, or save the old template.ps and renmae template-enc.ps to template.ps.</p> <h2>PRINTING</h2>
<p>When using tools such as Adobe Acrobat to print the .ps or a .pdf file, make sure that &quot;Fit To Paper&quot; option is unchecked. Also uncheck any option that will perform scaling up or down of the cdlabelgen output file.</p>
<p>Failure to do so will result in incorrect size printouts.</p>
<p>Paper Sizes: Normal CD cases, Slim CD cases, DVD inside inserts can be printed on a letter or A4 sized page. CD/DVD Envelopes and DVD outside inserts will not fit on a letter sized paper, a larger paper size will be needed to make it fit.</p>
<p>When using different sized paper, experimentation with the <b>-y</b> (also: <b>--page-offset</b>) [&lt;page_x_offset_inches,]&lt;page_y_offset_inches&gt; option may be required to place the image in the printable region of the paper.</p> <h2>AUTHOR</h2>
<p>Avinash Chopde &lt;<i>avinash@aczoom.com</i>&gt;</p>
<p>Original author: B. W. Fitzpatrick &lt;<i>fitz@red-bean.com</i>&gt;</p> <h2>THANKS</h2>
<pre>    - Karl Fogel, for general encouragement and that free software vibe
    - Adam Di Carlo, for bug testing, help and making the .deb
    - Greg Gallagher, for bug testing, coding, and tons of suggestions
    - Goran Larsson, for feedback and date fixes
    - Jens Claussen, for the patch to allow arbitrary ISO-Latin1 characters
    - Bernard Quatermass, for contributing several excellent new features
    - Sebastian Wenzler &lt;sick@home.and.drunk.at&gt; for reports, tests, RPM ['01]
    - Peter Bieringer &lt;pb@bieringer.de&gt; for RPM .spec file ['02]
    - Ronald Rael Harvest &lt;number6@cox.net&gt; for original envelope template ['02]
    - Alessandro Dotti Contra &lt;alessandro.dotti@libero.it&gt; for color support,
        man page and other improvements ['02]
        Mathias Herberts
    - Mathias Herberts &lt;Mathias.Herberts@iroise.net&gt;, for slim cdcase foldout
    - Stephan Grund &lt;Stephan.Grund@isst.fraunhofer.de&gt;, for monospaced
      font and for rotated-end-caps text support
    - Dominique Dumont &lt;dod@debian.org&gt;
        for half-height DVD case support
        for slim-double depth DVD case support
        (patches forwarded by Juan Manuel Garcia Molina &lt;juanma@debian.org&gt;)
    - Peter Bieringer &lt;pb@bieringer.de&gt; for testing CD label printint ['05]
    - Andras Salamon &lt;asalamon@chello.hu&gt; for double-width DVD support ['08]
</pre> <h2>TODO</h2>
<pre> ** Word wrap does not work well at all. It will clip lines, or it will
    auto-reduce the font size, both of which option look bad.
 ** Ability to change the text style on a given line:
    {#B}Track#  {#P}Title   {#I} Text...
    [Workaround available: just use multi columns input, use blank
     lines to spread out input items into columns]
 ** Ability to select or specify fonts for the text/items
</pre>
