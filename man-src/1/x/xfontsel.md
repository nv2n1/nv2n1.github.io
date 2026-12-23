---

title: "xfontsel(1)"
name: "xfontsel"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xfontsel/"
description: "xfontsel – point and click selection of X11 font names"
---

<p>xfontsel – point and click selection of X11 font names</p> <h2>SYNTAX</h2>
<pre><b>xfontsel</b> [-<i>toolkitoption</i> ...] [<b>-help</b>] [<b>-pattern</b> <i>fontname</i>] [<b>-print</b>]
         [<b>-sample</b> <i>text</i>] [<b>-sample16</b> <i>text16</i>] [<b>-sampleUCS</b> <i>textUCS</i>]
         [<b>-scaled</b>] [<b>-version</b>]</pre> <h2>DESCRIPTION</h2>
<p>The <i>xfontsel</i> application provides a simple way to display the fonts known to your X server, examine samples of each, and retrieve the X Logical Font Description (&quot;XLFD&quot;) full name for a font.</p>
<p>If <b>-pattern</b> is not specified, all fonts with XLFD 14-part names will be selectable. To work with only a subset of the fonts, specify <b>-pattern</b> followed by a partially or fully qualified font name; e.g., ``-pattern *medium*'' will select that subset of fonts which contain the string ``medium'' somewhere in their font name. Be careful about escaping wildcard characters in your shell.</p>
<p>If <b>-print</b> is specified on the command line the selected font specifier will be written to standard output when the <i>quit</i> button is activated. Regardless of whether or not <b>-print</b> was specified, the font specifier may be made the PRIMARY (text) selection by activating the <i>select</i> button.</p>
<p>The <b>-sample</b> option specifies the sample text to be used to display the selected font if the font is linearly indexed, overriding the default.</p>
<p>The <b>-sample16</b> option specifies the sample text to be used to display the selected font if the font is matrix encoded, overriding the default.</p>
<p>The <b>-sampleUCS</b> option specifies the sample text encoded in the UTF-8 form to be used to display the selected font if the font has a CHARSET_REGISTRY of ISO10646, overriding the default.</p>
<p>The <b>-scaled</b> option enables the ability to select scaled fonts at arbitrary pixel or point sizes.</p>
<p>The <b>-help</b> option specifies that <i>xfontsel</i> should print a usage message and exit.</p>
<p>The <b>-version</b> option specifies that <i>xfontsel</i> should print version info and exit.</p> <h2>INTERACTIONS</h2>
<p>Clicking any pointer button in one of the XLFD field names will pop up a menu of the currently-known possibilities for that field. If previous choices of other fields were made, only values for fonts which matched the previously selected fields will be selectable; to make other values selectable, you must deselect some other field(s) by choosing the ``*'' entry in that field. Unselectable values may be omitted from the menu entirely as a configuration option; see the <b>ShowUnselectable</b> resource, below. Whenever any change is made to a field value, <i>xfontsel</i> will assert ownership of the PRIMARY_FONT selection. Other applications (see, e.g., <i>xterm</i>) may then retrieve the selected font specification.</p>
<p>Scalable fonts come back from the server with zero for the pixel size, point size, and average width fields. Selecting a font name with a zero in these positions results in an implementation-dependent size. Any pixel or point size can be selected to scale the font to a particular size. Any average width can be selected to anamorphically scale the font (although you may find this challenging given the size of the average width menu).</p>
<p>Clicking the left pointer button in the <i>select</i> widget will cause the currently selected font name to become the PRIMARY text selection as well as the PRIMARY_FONT selection. This then allows you to paste the string into other applications. The <b>select</b> button remains highlighted to remind you of this fact, and de-highlights when some other application takes the PRIMARY selection away. The <i>select</i> widget is a toggle; pressing it when it is highlighted will cause <i>xfontsel</i> to release the selection ownership and de-highlight the widget. Activating the <i>select</i> widget twice is the only way to cause <i>xfontsel</i> to release the PRIMARY_FONT selection.</p> <h2>RESOURCES</h2>
<p>The application class is <b>XFontSel</b>. Most of the user-interface is configured in the app-defaults file; if this file is missing a warning message will be printed to standard output and the resulting window will be nearly incomprehensible.</p>
<p>Most of the significant parts of the widget hierarchy are documented in <i>/etc/X11/app-defaults/XFontSel</i>,</p>
<p>Application specific resources:</p>
<dl> 
<dt><b>cursor (<b>class</b><b> Cursor)</b></b></dt> 
<dd>Specifies the cursor for the application window.</dd> 
<dt><b>pattern (<b>class</b><b> Pattern)</b></b></dt> 
<dd>Specifies the font name pattern for selecting a subset of available fonts. Equivalent to the <b>-pattern</b> option. Most useful patterns will contain at least one field delimiter; e.g. ``*-m-*'' for monospaced fonts.</dd> 
<dt><b>pixelSizeList (<b>class</b><b> PixelSizeList)</b></b></dt> 
<dd>Specifies a list of pixel sizes to add to the pixel size menu, so that scalable fonts can be selected at those pixel sizes. The default pixelSizeList contains 7, 30, 40, 50, and 60.</dd> 
<dt><b>pointSizeList (<b>class</b><b> PointSizeList)</b></b></dt> 
<dd>Specifies a list of point sizes (in units of tenths of points) to add to the point size menu, so that scalable fonts can be selected at those point sizes. The default pointSizeList contains 250, 300, 350, and 400.</dd> 
<dt><b>printOnQuit (<b>class</b><b> PrintOnQuit)</b></b></dt> 
<dd>If <i>True</i> the currently selected font name is printed to standard output when the quit button is activated. Equivalent to the <b>-print</b> option.</dd> 
<dt><b>sampleText (<b>class</b><b> Text)</b></b></dt> 
<dd>The sample 1-byte text to use for linearly indexed fonts. Each glyph index is a single byte, with newline separating lines.</dd> 
<dt><b>sampleText16 (<b>class</b><b> Text16)</b></b></dt> 
<dd>The sample 2-byte text to use for matrix-encoded fonts. Each glyph index is two bytes, with a 1-byte newline separating lines.</dd> 
<dt><b>scaledFonts (<b>class</b><b> ScaledFonts)</b></b></dt> 
<dd>If <i>True</i> then selection of arbitrary pixel and point sizes for scalable fonts is enabled.</dd>
</dl>
<p>Widget specific resources:</p>
<dl> 
<dt><b>showUnselectable (<i>class</i><b> ShowUnselectable)</b></b></dt> 
<dd>Specifies, for each field menu, whether or not to show values that are not currently selectable, based upon previous field selections. If shown, the unselectable values are clearly identified as such and do not highlight when the pointer is moved down the menu. The full name of this resource is <b>fieldN.menu.options.showUnselectable</b>, class <b>MenuButton.SimpleMenu.Options.ShowUnselectable</b>; where N is replaced with the field number (starting with the left-most field numbered 0). The default is True for all but field 11 (average width of characters in font) and False for field 11. If you never want to see unselectable entries, '*menu.options.showUnselectable:False' is a reasonable thing to specify in a resource file.</dd>
</dl> <h2>FILES</h2><p> $XFILESEARCHPATH/XFontSel</p> <h2>SEE ALSO</h2>
<p>xrdb(1), <a href="/docs/linux/man/1-xfd/">xfd</a>(1)</p> <h2>BUGS</h2>
<p>Sufficiently ambiguous patterns can be misinterpreted and lead to an initial selection string which may not correspond to what the user intended and which may cause the initial sample text output to fail to match the proffered string. Selecting any new field value will correct the sample output, though possibly resulting in no matching font.</p>
<p>Should be able to return a FONT for the PRIMARY selection, not just a STRING.</p>
<p>Any change in a field value will cause <i>xfontsel</i> to assert ownership of the PRIMARY_FONT selection. Perhaps this should be parameterized.</p>
<p>When running on a slow machine, it is possible for the user to request a field menu before the font names have been completely parsed. An error message indicating a missing menu is printed to stderr but otherwise nothing bad (or good) happens.</p>
<p>The average-width menu is too large to be useful.</p> <h2>AUTHOR</h2>
<p>Ralph R. Swick, Digital Equipment Corporation/MIT Project Athena</p>
<p>Mark Leisher &lt;mleisher@crl.nmsu.edu&gt; added the support for the UTF-8 sample text.</p>
