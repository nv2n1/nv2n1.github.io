---
title: "xmfontselector(3)"
name: "xmfontselector"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmfontselector/"
description: "XmFontSelector – The Font Selector widget"
---

<p>XmFontSelector – The Font Selector widget</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/FontS.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The Font Selector widget allows users to easily choose a font by selecting the font family and size of the font. The bold and italic attributes may also be set for any font for which they are available. Any font may be passed to the font selector by the application as the initial value shown to the user. Advanced features greatly extend the widget's functionality.</p> <h2>Basic Features</h2>
<p>The font selector widget presents the user with two combination box widgets, one with a list of choices for the font family, and the other with the choices for the font size. In addition there are two independent toggle buttons that allow the user to make the font bold or italic or bold/italic. Below the font choice area is a text widget that displays sample text of the chosen font to the user. This text area is editable, allowing the user to add or remove text to see how various characters appear in the chosen font. For the novice user this set of features allows access to all standard fonts on the system. The font selector dynamically removes choices that are inappropriate so the user is free to play around with different combinations and can always be assured that once they have selected a font that it will exist on the machine that the font selector is running on. For example if there is no Times Roman 14 point font available, and the user selects a point size of 14, then Times Roman will not be available in the family combination box. Likewise, if the user had chosen Times Roman from the family dialog box then a size of 14 would not be shown. To have all choices available simply choose a size and family of Any.</p> <h2>Advanced Features</h2>
<p>For the advanced user the font selector provides tremendous flexibility in font choices. By activating the options button an additional panel of controls is presented to the user. This allows the user to gain access to non-XLFD fonts, control the resolutions of the fonts chosen, choose from fixed or proportional fonts only, remove the use of font scaling, allow non iso8859-1 fonts to be viewed, and see the XLFD name the font selector is constructing.</p> <h2>Non XLFD Fonts</h2>
<p>By choosing the &quot;Other Fonts&quot; toggle from the option panel, the family and size lists, as well as the bold and italic toggles, are replaced with a combo box containing all non-XLFD fonts available on your system. This feature allows users to select non-XLFD fonts with the FontSelector. The text field of the combination box may be edited by the user and any string entered will be interpreted as a font name. It should be noted that XLFD names can be typed in by hand here. This feature allows the font selector to be used to get any font on the entire system.</p> <h2>Resolution Control</h2>
<p>The font selector finds which of the two standard resolutions the current display is closest to and uses that as its default. To allow a wider range of choices a user may choose to access fonts of a different resolution, or both 75 and 100 dpi resolutions.</p> <h2>Fixed or Proportional</h2>
<p>In most cases the fact that a font is fixed width or proportional is of no great interest to the user. But some applications require a fixed width font, such as terminal emulators, and most people find that proportional fonts look better. The Font selector allows users to limit the font choices to fixed width or proportional or to allow both.</p> <h2>Font Scaling</h2>
<p>The font scaling technology that is available in X11R5 uses bitmap scaling which, although useful in some cases, generally results in very ugly fonts. We noticed that users often wanted to know which fonts are scaled and which ones exist as hand crafted bitmaps. To remove the scaled fonts from the list of choices, toggle the &quot;Use Font Scaling&quot; button off. This value is resource controllable and defaults to on, which uses font scaling.</p> <h2>Encoding</h2>
<p>The programmer can specify which encidings are valid selections. These encoding choices appear in an option menu. The list of font choices is restricted to those which use the current selected coding.</p> <h2>XLFD Name Display</h2>
<p>Clicking the Show toggle displays the current font's XLFD name is shown at the bottom of the font selector.</p> <h2>Normal Resources</h2>
<table> <tr> <td>Name</td> <td>Class</td> <td>Type</td> <td>InitialValue</td> </tr> <tr> <td>100DPIstring</td> <td>100DPIString</td> <td>XmString</td> <td>&quot;100 dpi&quot;</td> </tr> <tr> <td>75DPIstring</td> <td>75DPIString</td> <td>XmString</td> <td>&quot;75 dpi&quot;</td> </tr> <tr> <td>anyLowerString</td> <td>AnyLowerString</td> <td>XmString</td> <td>&quot;any&quot;</td> </tr> <tr> <td>anyString</td> <td>AnyString</td> <td>XmString</td> <td>&quot;Any&quot;</td> </tr> <tr> <td>boldString</td> <td>BoldString</td> <td>XmString</td> <td>&quot;Bold&quot;</td> </tr> <tr> <td>bothString</td> <td>BothString</td> <td>XmString</td> <td>&quot;Both&quot;</td> </tr> <tr> <td>currentFont</td> <td>String</td> <td>String</td> <td>NULL</td> </tr> <tr> <td>defaultEncodingString</td> <td>DefaultEncodingString</td> <td>String</td> <td>&quot;iso8859-1&quot;</td> </tr> <tr> <td>encodingList</td> <td>EncodingList</td> <td>StringTable</td> <td>&quot;iso8859-1&quot;</td> </tr> <tr> <td>encodingString</td> <td>EncodingString</td> <td>XmString</td> <td>&quot;Encoding&quot;</td> </tr> <tr> <td>familyString</td> <td>BothString</td> <td>XmString</td> <td>&quot;Family&quot;</td> </tr> <tr> <td>italicString</td> <td>ItalicString</td> <td>XmString</td> <td>&quot;Italic&quot;</td> </tr> <tr> <td>marginHeight</td> <td>Margin</td> <td>Dimension</td> <td>0</td> </tr> <tr> <td>monoSpaceString</td> <td>MonoSpaceString</td> <td>XmString</td> <td>&quot;Fixed Width</td> </tr> <tr> <td></td> <td></td> <td></td> <td> Fonts&quot;</td> </tr> <tr> <td>optionString</td> <td>OptionString</td> <td>XmString</td> <td>&quot;Options ...&quot;</td> </tr> <tr> <td>otherString</td> <td>OtherString</td> <td>XmString</td> <td>&quot;Other Fonts&quot;</td> </tr> <tr> <td>propSpaceString</td> <td>PropSpaceString</td> <td>XmString</td> <td>&quot;Proportional</td> </tr> <tr> <td></td> <td></td> <td></td> <td> Fonts&quot;</td> </tr> <tr> <td>sampleText</td> <td>SampleText</td> <td>XmString</td> <td>&quot;abcdef...&quot;</td> </tr> <tr> <td>scalingString</td> <td>ScalingString</td> <td>XmString</td> <td>&quot;Use Font</td> </tr> <tr> <td></td> <td></td> <td></td> <td> Scaling&quot;</td> </tr> <tr> <td>showFontName</td> <td>ShowFontName</td> <td>Boolean</td> <td>False</td> </tr> <tr> <td>showNameString</td> <td>ShowNameString</td> <td>XmString</td> <td>&quot;Show Font</td> </tr> <tr> <td></td> <td></td> <td></td> <td> Name&quot;</td> </tr> <tr> <td>sizeString</td> <td>SizeString</td> <td>XmSring</td> <td>&quot;Size&quot;</td> </tr> <tr> <td>spacing</td> <td>Spacing</td> <td>Dimension</td> <td>2</td> </tr> <tr> <td>textRows</td> <td>TextRows</td> <td>Dimension</td> <td>8</td> </tr> <tr> <td>useScaling</td> <td>Boolean</td> <td>Boolean</td> <td>True</td> </tr> <tr> <td>valueChangedCallback</td> <td>Callback</td> <td>XtCallbackList</td> <td>NULL</td> </tr> <tr> <td>xlfdString</td> <td>XlfdString</td> <td>XmString</td> <td>&quot;Xlfd Fonts&quot;</td> </tr>
</table>
<p>All resource names begin with XmN and all resource class names begin with XmC.</p> <h2>100DPSString</h2>
<p>The label for the 100 DPI radio button.</p> <h2>75DPSString</h2>
<p>The label for the 75 DPI radio button.</p> <h2>anyLowerString</h2>
<p>The label for the any button.</p> <h2>anyString</h2>
<p>The label for the Any button.</p> <h2>boldString</h2>
<p>The label for the Bold toggle button.</p> <h2>bothString</h2>
<p>The labels for the Both radio buttons controlling both the dpi and width of the fonts displayed. The same resource is used to ensure consistent labels.</p> <h2>currentFont</h2>
<p>This resource provides the main application input and output to the font selector. If the programmer sets the value at creation time or with XtSetValues then the currently displayed family, size, bold and italic will be changed to correspond to the values shown in the current font. Otherwise, the name of the font will be shown. The Font Selector's mode will be set to correspond to the type of font passed.</p>
<p>Note: currentFont must contain 14 hyphens (-) to be considered an XLFD font. This resource is also used to retrieve the font the user has selected from the font selector. The value returned is only valid until the next time XtGetValues is called on this instance of the font selector widget.</p> <h2>defaultEncodingString</h2>
<p>This resource is the default selection from the Encoding options menu.</p> <h2>encodingList</h2>
<p>This resource is the list of encodings available from the FontSelector Encoding options menu.</p> <h2>encodingString</h2>
<p>This resource is the default selection from the Encoding options menu.</p> <h2>familyString</h2>
<p>This resource is the default selection from the Family options menu.</p> <h2>isoFontsOnly</h2>
<p>This resource controls and maintains the state of the iso8859-1 fonts only toggle button.</p> <h2>italicString</h2>
<p>This resource is the default selection from the Italic toggle button.</p> <h2>marginHeight</h2>
<p>The margin height for all subwidgets of the Font Selector.</p> <h2>monoSpaceString</h2>
<p>The label of the Fixed Width Fonts radio button.</p> <h2>optionString</h2>
<p>The label for the Options... push button.</p> <h2>otherString</h2>
<p>The label for the Other Fonts radio button.</p> <h2>propSpaceString</h2>
<p>The label for the Proportional Fonts radio button.</p> <h2>sampleText</h2>
<p>The string which appears in the sample text area.</p> <h2>scalingString</h2>
<p>The label for the Use Font Scaling toggle button.</p> <h2>showFontName</h2>
<p>This boolean resource controls and maintains the state of Show Font Name toggle button.</p> <h2>showNameString</h2>
<p>The label of the Show Font Name toggle button.</p> <h2>sizeString</h2>
<p>The label for the Size option menu.</p> <h2>spacing</h2>
<p>The space between the toggle indicator and the toggle label.</p> <h2>textRows</h2>
<p>This resource controls the number of rows that are shown in the text widget that displays sample text in the currently selected font. Since this is a scrolled text widget it will never dynamically change size, regardless of the font displayed. Unless the initial font is large this value should be at least 4 or the user interaction may be poor.</p> <h2>useScaling</h2>
<p>This resource controls and maintains the state of the Use Font Scaling toggle button.</p> <h2>valueChangedCallback</h2>
<p>The list of callbacks called when the XmNcurrentFont value is changed.</p> <h2>xlfdString</h2>
<p>The label for the Xlfd Fonts radio button.</p>  <h2>XmCreateFontSelector - Widget creation convenience routine</h2>
<pre>Widget XmCreateFontSelector( 
	Widget parent,      /* Widget id of parent for FontSelector */
	String name,        /* Name of the created widget */
	ArgList args,       /* argument list */
	Cardinal num_args   /* number of items in argument list */
	)				 
</pre> <h2>Children</h2>
<p>The font selector is composed of many sub-widgets. As with all widgets, most values passed to this widget through the argument list at creation time or via set values are passed to each of this widget's children. Get values requests must be made on a child by child basis. The children of the font selector are listed below. The documentation for each of the children should be consulted for a list of resources for each child.</p>
<p>XiFontSelector	&lt;named by application&gt;</p>
<p>	XiPaned	topPane</p>
<p>		XmComboBox	families</p>
<p>			&lt; See XmComboBox for list of children &gt;</p>
<p>		XmSeparator	separator</p>
<p>		XiComboBox	sizes</p>
<p>			&lt; See XmComboBox for list of children &gt;</p>
<p>		XmSeparator	separator</p>
<p>		XmButtonBox	boldItalicBox</p>
<p>			XmToggleButton	boldButton</p>
<p>			XmToggleButton	italicButton</p>
<p>		XmSeparator	separator</p>
<p>		XmToggleButton	optionButton</p>
<p>	XmSeparator	separator</p>
<p>	XmPaned	middlePane</p>
<p>		XmPaned	leftPane</p>
<p>			XmButtonBox	choiceBox</p>
<p>				XmToggleButton	xlfdButton</p>
<p>				XmToggleButton	otherButton</p>
<p>			XmSeparator	separator</p>
<p>			XmButtonBox	resolutionBox</p>
<p>				XmToggleButton	dpi75Button</p>
<p>				XmToggleButton	dpi100Button</p>
<p>				XmToggleButton	anyButton</p>
<p>			XmSeparator	separator</p>
<p>		XmSeparator	separator</p>
<p>		XmButtonBox	spacingBox</p>
<p>			XmToggleButton	proportionalButton</p>
<p>			XmToggleButton	monoButton</p>
<p>			XmToggleButton	bothButton</p>
<p>		XmSeparator	separator</p>
<p>		XmButtonBox	otherChoiceBox</p>
<p>			XmToggleButton	scalingButton</p>
<p>			XmToggleButton	isoButton</p>
<p>			XmToggleButton	showNameButton</p>
<p>			XmRowColum encodingOptionMenu</p>
<p>				XmLabelGadget OptionLabel</p>
<p>				XmCascadeButtonGadget OptionButton</p>
<p>			XmMenuShell 	menuShell</p>
<p>				XmRowColum pulldownMenu</p>
<p>					&lt;dependent on XmNencoding&gt;</p>
<p>		XmSeparator	separator</p>
<p>	XmSeparator	separator</p>
<p>	XmButtonBox	box</p>
<p>		XmScrolledWindow	textSW</p>
<p>			XmScrollBar	vbar</p>
<p>			XmText	text</p>
<p>		XmSeparator	separator</p>
<p>		XmLabel	nameLabel</p>
<p>		XmSeparator	separator</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1992 by Integrated Computer Solutions, Inc.</p>
