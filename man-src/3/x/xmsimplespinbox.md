---
title: "xmsimplespinbox(3)"
name: "xmsimplespinbox"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmsimplespinbox/"
description: "XmSimpleSpinBox – a simple SpinBox widget class"
---

<p><b>XmSimpleSpinBox</b> – a simple SpinBox widget class</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/SSpinB.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The XmSimpleSpinBox widget is a user interface control to increment and decrement an arbitrary TextField. For example, it can be used to cycle through the months of the year or days of the month.</p>
<p>Widget subclassing is not supported for the XmSimpleSpinBox widget class.</p> <h3>Classes</h3>
<p>The XmSimpleSpinBox widget inherits behavior and resources from the <b>Core</b>, <b>Composite</b> and <b>XmManager</b> classes.</p>
<p>The class pointer is <b>XmSimpleSpinBoxWidgetClass</b>.</p>
<p>The class name is <b>XmSimpleSpinBoxWidget</b>.</p> <h3>New Resources</h3>
<p>The following table defines a set of widget resources used by the application to specify data. The application can also set the resource values for the inherited classes to set attributes for this widget. To reference a resource by name or by class in a <b>.Xdefaults</b> file, the application must remove the <b>XmN</b> or <b>XmC</b> prefix and use the remaining letters. To specify one of the defined values for a resource in a <b>.Xdefaults</b> file, the application must remove the <b>Xm</b> prefix and use the remaining letters (in either lower case or upper case, but including any underscores between words). The codes in the access column indicate if the given resource can be set at creation time (C), set by using <b>XtSetValues</b> (S), retrieved by using <b>XtGetValues</b> (G), or is not applicable (N/A).</p>
<table> <tr> <td><b>XmSimpleSpinBox Resource</b></td> </tr> <tr> <td>Set</td> </tr> <tr> <td><b>Name</b></td> <td><b>Class</b></td> <td><b>Type</b></td> <td><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td><b>XmNarrowLayout</b></td> <td><b>XmCArrowLayout</b></td> <td><b>unsigned char</b></td> <td>XmARROWS_END</td> <td>CSG</td> </tr> <tr> <td><b>XmNarrowSensitivity</b></td> <td><b>XmCArrowSensitivity</b></td> <td><b>unsigned char</b></td> <td>XmARROWS-_SENSITIVE</td> <td>CSG</td> </tr> <tr> <td><b>XmNcolumns</b></td> <td><b>XmCColumn</b></td> <td><b>short</b></td> <td>20</td> <td>CSG</td> </tr> <tr> <td><b>XmNdecimalPoints</b></td> <td><b>XmCDecimalPoints</b></td> <td><b>short</b></td> <td>0</td> <td>CSG</td> </tr> <tr> <td><b>XmNeditable</b></td> <td><b>XmCEditable</b></td> <td><b>Boolean</b></td> <td>True</td> <td>CSG</td> </tr> <tr> <td><b>XmNincrementValue</b></td> <td><b>XmCIncrementValue</b></td> <td><b>int</b></td> <td>1</td> <td>CSG</td> </tr> <tr> <td><b>XmNinitialDelay</b></td> <td><b>XmCInitialDelay</b></td> <td><b>unsigned int</b></td> <td>250</td> <td>CSG</td> </tr> <tr> <td><b>XmNmaximumValue</b></td> <td><b>XmCMaximumValue</b></td> <td><b>int</b></td> <td>10</td> <td>CSG</td> </tr> <tr> <td><b>XmNminimumValue</b></td> <td><b>XmCMinimumValue</b></td> <td><b>int</b></td> <td>0</td> <td>CSG</td> </tr> <tr> <td><b>XmNmodifyVerifyCallback</b></td> <td><b>XmCCallback</b></td> <td><b>XtCallbackList</b></td> <td>NULL</td> <td>C</td> </tr> <tr> <td><b>XmNnumValues</b></td> <td><b>XmCNumValues</b></td> <td><b>int</b></td> <td>0</td> <td>CSG</td> </tr> <tr> <td><b>XmNposition</b></td> <td><b>XmCPosition</b></td> <td><b>int</b></td> <td>0</td> <td>CSG</td> </tr> <tr> <td><b>XmNrepeatDelay</b></td> <td><b>XmCRepeatDelay</b></td> <td><b>unsigned int</b></td> <td>200</td> <td>CSG</td> </tr> <tr> <td><b>XmNspinBoxChildType</b></td> <td><b>XmCSpinBoxChildType</b></td> <td><b>unsigned char</b></td> <td>XmSTRING</td> <td>CG</td> </tr> <tr> <td><b>XmNtextField</b></td> <td><b>XmCTextField</b></td> <td><b>Widget</b></td> <td>dynamic</td> <td>G</td> </tr> <tr> <td><b>XmNvalueChangedCallback</b></td> <td><b>XmCCallback</b></td> <td><b>XtCallbackList</b></td> <td>NULL</td> <td>C</td> </tr> <tr> <td><b>XmNvalues</b></td> <td><b>XmCValues</b></td> <td><b>XmStringTable</b></td> <td>NULL</td> <td>CSG</td> </tr>
</table>
<dl> 
<dt><b>XmNarrowLayout</b></dt> 
<dd>Specifies the style and position of the SpinBox arrows. The following values are supported:</dd>
</dl> <dl> 
<dt>XmARROWS_FLAT_BEGINNING</dt> 
<dd>The arrows are placed side by side to the right of the TextField.</dd> 
<dt>XmARROWS_FLAT_END</dt> 
<dd>The arrows are placed side by side to the left of the TextField.</dd> 
<dt>XmARROWS_SPLIT</dt> 
<dd>The down arrow is on the left and the up arrow is on the right of the TextField.</dd> 
<dt>XmARROWS_BEGINNING</dt> 
<dd>The arrows are stacked and placed on the left of the TextField.</dd> 
<dt>XmARROWS_END</dt> 
<dd>The arrows are stacked and placed on the right of the TextField.</dd>
</dl> <dl> 
<dt><b>XmNarrowSensitivity</b></dt> 
<dd>Specifies the sensitivity of the arrows in the XmSimpleSpinBox. The following values are supported:</dd>
</dl> <dl> 
<dt>XmARROWS_SENSITIVE</dt> 
<dd>Both arrows are active to user selection.</dd> 
<dt>XmARROWS_DECREMENT_SENSITIVE</dt> 
<dd>The down arrow is active and the up arrow is inactive to user selection.</dd> 
<dt>XmARROWS_INCREMENT_SENSITIVE</dt> 
<dd>The up arrow is active and the down arrow is inactive to user selection.</dd> 
<dt>XmARROWS_INSENSITIVE</dt> 
<dd>Both arrows are inactive to user selection.</dd>
</dl> <dl> 
<dt><b>XmNcolumns</b></dt> 
<dd>Specifies the number of columns of the text field.</dd> 
<dt><b>XmNdecimalPoints</b></dt> 
<dd>Specifies the position of the radix character within the numeric value when <b>XmNspinBoxChildType</b> is <b>XmNUMERIC</b>. This resource is used to allow for floating point values in the XmSimpleSpinBox widget.</dd> 
<dt><b>XmNeditable</b></dt> 
<dd>Specifies whether the text field can take input.</dd> 
 
<dd>When <b>XmNeditable</b> is used on a widget it sets the dropsite to <b>XmDROP_SITE_ACTIVE</b>.</dd> 
<dt><b>XmNincrementValue</b></dt> 
<dd>Specifies the amount to increment or decrement the <b>XmNposition</b> when the <b>XmNspinBoxChildType</b> is <b>XmNUMERIC</b>. When the Up action is activated, the <b>XmNincrementValue</b> is added to the <b>XmNposition</b> value; when the Down action is activated, the <b>XmNincrementValue</b> is subtracted from the <b>XmNposition</b> value. When <b>XmNspinBoxChildType</b> is <b>XmSTRING</b>, this resource is ignored.</dd> 
<dt><b>XmNinitialDelay</b></dt> 
<dd>Specifies the amount of time in milliseconds before the Arrow buttons will begin to spin continuously.</dd> 
<dt><b>XmNnumValues</b></dt> 
<dd>Specifies the number of items in the <b>XmNvalues</b> list when the <b>XmNspinBoxChildType</b> resource is <b>XmSTRING</b>. The value of this resource must be a positive integer. The <b>XmNnumValues</b> is maintained by the XmSimpleSpinBox widget when items are added or deleted from the <b>XmNvalues</b> list. When <b>XmNspinBoxChildType</b> is not <b>XmSTRING</b>, this resource is ignored.</dd> 
<dt><b>XmNvalues</b></dt> 
<dd>Supplies the list of strings to cycle through when the <b>XmNspinButtonChildType</b> resource is <b>XmSTRING</b>. When <b>XmNspinBoxChildType</b> is not <b>XmSTRING</b>, this resource is ignored.</dd> 
<dt><b>XmNmaximumValue</b></dt> 
<dd>Specifies the upper bound on the XmSimpleSpinBox's range when <b>XmNspinBoxChildType</b> is <b>XmNUMERIC</b>.</dd> 
<dt><b>XmNminimumValue</b></dt> 
<dd>Specifies the lower bound on the XmSimpleSpinBox's range when <b>XmNspinBoxChildType</b> is <b>XmNUMERIC</b>.</dd> 
<dt><b>XmNmodifyVerifyCallback</b></dt> 
<dd>Specifies the callback to be invoked just before the XmSimpleSpinBox position changes. The application can use this callback to implement new application-related logic (including setting new position spinning to, or canceling the impending action). For example, this callback can be used to stop the spinning just before wrapping at the upper and lower position boundaries. If the application sets the <i>doit</i> member of the <b>XmSimpleSpinBoxCallbackStruct</b> to False, nothing happens. Otherwise, the position changes. Reasons sent by the callback are <b>XmCR_SPIN_NEXT</b>, or <b>XmCR_SPIN_PRIOR</b>.</dd> 
<dt><b>XmNposition</b></dt> 
<dd>The <b>XmNposition</b> resource has a different value based on the <b>XmNspinBoxChildType</b> resource. When <b>XmNspinBoxChildType</b> is <b>XmSTRING</b>, the <b>XmNposition</b> is the index into the <b>XmNvalues</b> list for the current item. When the <b>XmNspinBoxChildType</b> resource is <b>XmNUMERIC</b>, the <b>XmNposition</b> is the integer value of the XmSimpleSpinBox that falls within the range of <b>XmNmaximumValue</b> and <b>XmNminimumValue</b>.</dd> 
<dt><b>XmNrepeatDelay</b></dt> 
<dd>Specifies the number of milliseconds between repeated calls to the <b>XmNvalueChangedCallback</b> while the user is spinning the XmSimpleSpinBox.</dd> 
<dt><b>XmNspinBoxChildType</b></dt> 
<dd>Specifies the style of the XmSimpleSpinBox. The following values are supported:</dd>
</dl> <dl> 
<dt>XmSTRING</dt> 
<dd>The child is a string value that is specified through the <b>XmNvalues</b> resource and incremented and decremented by changing the <b>XmNposition</b> resource.</dd> 
<dt>XmNUMERIC</dt> 
<dd>The child is a numeric value that is specified through the <b>XmNposition</b> resource and incremented according to the <b>XmNincrementValue</b> resource.</dd>
</dl> <dl> 
<dt><b>XmtextField</b></dt> 
<dd>Specifies the textfield widget.</dd> 
<dt><b>XmNvalueChangedCallback</b></dt> 
<dd>Specifies the callback to be invoked whenever the value of the <b>XmNposition</b> resource is changed through the use of the spinner arrows. The <b>XmNvalueChangedCallback</b> passes the <b>XmSimpleSpinBoxCallbackStruct</b> <i>call_data</i> structure.</dd>
</dl> <h3>Inherited Resources</h3>
<p>The XmSimpleSpinBox widget inherits behavior and resources from the following named superclasses. For a complete description of each resource, see the man page for that superclass.</p>
<table> <tr> <td><b>XmManager Resource</b></td> </tr> <tr> <td>Set</td> </tr> <tr> <td><b>Name</b></td> <td><b>Class</b></td> <td><b>Type</b></td> <td><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td><b>XmNbottomShadowColor</b></td> <td><b>XmCBottomShadowColor</b></td> <td><b>Pixel</b></td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td><b>XmNbottomShadowPixmap</b></td> <td><b>XmCBottomShadowPixmap</b></td> <td><b>Pixmap</b></td> <td><b>XmUNSPECIFIED_PIXMAP</b></td> <td>CSG</td> </tr> <tr> <td><b>XmNforeground</b></td> <td><b>XmCForeground</b></td> <td><b>Pixel</b></td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td><b>XmNhelpCallback</b></td> <td><b>XmCCallback</b></td> <td><b>XtCallbackList</b></td> <td>NULL</td> <td>C</td> </tr> <tr> <td><b>XmNhighlightColor</b></td> <td><b>XmCHighlightColor</b></td> <td><b>Pixel</b></td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td><b>XmNhighlightPixmap</b></td> <td><b>XmCHighlightPixmap</b></td> <td><b>Pixmap</b></td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td><b>XmNinitialFocus</b></td> <td><b>XmCInitialFocus</b></td> <td><b>Widget</b></td> <td>NULL</td> <td>CSG</td> </tr> <tr> <td><b>XmNnavigationType</b></td> <td><b>XmCNavigationType</b></td> <td><b>XmNavigationType</b></td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td><b>XmNshadowThickness</b></td> <td><b>XmCShadowThickness</b></td> <td><b>Dimension</b></td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td><b>XmNstringDirection</b></td> <td><b>XmCStringDirection</b></td> <td><b>XmStringDirection</b></td> <td>dynamic</td> <td>CG</td> </tr> <tr> <td><b>XmNtopShadowColor</b></td> <td><b>XmCTopShadowColor</b></td> <td><b>Pixel</b></td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td><b>XmNtopShadowPixmap</b></td> <td><b>XmCTopShadowPixmap</b></td> <td><b>Pixmap</b></td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td><b>XmNtraversalOn</b></td> <td><b>XmCTraversalOn</b></td> <td><b>Boolean</b></td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td><b>XmNunitType</b></td> <td><b>XmCUnitType</b></td> <td><b>unsigned char</b></td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td><b>XmNuserData</b></td> <td><b>XmCUserData</b></td> <td><b>XtPointer</b></td> <td>NULL</td> <td>CSG</td> </tr>
</table>
<table> <tr> <td><b>Composite Resource</b></td> </tr> <tr> <td>Set</td> </tr> <tr> <td><b>Name</b></td> <td><b>Class</b></td> <td><b>Type</b></td> <td><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td><b>XmNchildren</b></td> <td><b>XmCReadOnly</b></td> <td><b>WidgetList</b></td> <td>NULL</td> <td>G</td> </tr> <tr> <td><b>XmNinsertPosition</b></td> <td><b>XmCInsertPosition</b></td> <td><b>XtOrderProc</b></td> <td>default procedure</td> <td>CSG</td> </tr> <tr> <td><b>XmNnumChildren</b></td> <td><b>XmCReadOnly</b></td> <td><b>Cardinal</b></td> <td>0</td> <td>G</td> </tr>
</table>
<table> <tr> <td><b>Core Resource Set</b></td> </tr> <tr> <td><b>Name</b></td> <td><b>Class</b></td> <td><b>Type</b></td> <td><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td><b>XmNaccelerators</b></td> <td><b>XmCAccelerators</b></td> <td><b>XtAccelerators</b></td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td><b>XmNancestorSensitive</b></td> <td><b>XmCSensitive</b></td> <td><b>Boolean</b></td> <td>dynamic</td> <td>G</td> </tr> <tr> <td><b>XmNbackground</b></td> <td><b>XmCBackground</b></td> <td><b>Pixel</b></td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td><b>XmNbackgroundPixmap</b></td> <td><b>XmCPixmap</b></td> <td><b>Pixmap</b></td> <td><b>XmUNSPECIFIED_PIXMAP</b></td> <td>CSG</td> </tr> <tr> <td><b>XmNborderColor</b></td> <td><b>XmCBorderColor</b></td> <td><b>Pixel</b></td> <td>XtDefaultForeground</td> <td>CSG</td> </tr> <tr> <td><b>XmNborderPixmap</b></td> <td><b>XmCPixmap</b></td> <td><b>Pixmap</b></td> <td><b>XmUNSPECIFIED_PIXMAP</b></td> <td>CSG</td> </tr> <tr> <td><b>XmNborderWidth</b></td> <td><b>XmCBorderWidth</b></td> <td><b>Dimension</b></td> <td>0</td> <td>CSG</td> </tr> <tr> <td><b>XmNcolormap</b></td> <td><b>XmCColormap</b></td> <td><b>Colormap</b></td> <td>dynamic</td> <td>CG</td> </tr> <tr> <td><b>XmNdepth</b></td> <td><b>XmCDepth</b></td> <td><b>int</b></td> <td>dynamic</td> <td>CG</td> </tr> <tr> <td><b>XmNdestroyCallback</b></td> <td><b>XmCCallback</b></td> <td><b>XtCallbackList</b></td> <td>NULL</td> <td>C</td> </tr> <tr> <td><b>XmNheight</b></td> <td><b>XmCHeight</b></td> <td><b>Dimension</b></td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td><b>XmNinitialResourcesPersistent</b></td> <td><b>XmCInitialResourcesPersistent</b></td> <td><b>Boolean</b></td> <td>True</td> <td>C</td> </tr> <tr> <td><b>XmNmappedWhenManaged</b></td> <td><b>XmCMappedWhenManaged</b></td> <td><b>Boolean</b></td> <td>True</td> <td>CSG</td> </tr> <tr> <td><b>XmNscreen</b></td> <td><b>XmCScreen</b></td> <td><b>Screen *</b></td> <td>dynamic</td> <td>CG</td> </tr> <tr> <td><b>XmNsensitive</b></td> <td><b>XmCSensitive</b></td> <td><b>Boolean</b></td> <td>True</td> <td>CSG</td> </tr> <tr> <td><b>XmNtranslations</b></td> <td><b>XmCTranslations</b></td> <td><b>XtTranslations</b></td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td><b>XmNwidth</b></td> <td><b>XmCWidth</b></td> <td><b>Dimension</b></td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td><b>XmNx</b></td> <td><b>XmCPosition</b></td> <td><b>Position</b></td> <td>0</td> <td>CSG</td> </tr> <tr> <td><b>XmNy</b></td> <td><b>XmCPosition</b></td> <td><b>Position</b></td> <td>0</td> <td>CSG</td> </tr>
</table> <h3>Callback Information</h3>
<p>A pointer to the following structure is passed to each XmSimpleSpinBox callback:</p>

<pre>typedef struct {
        int             <i>reason</i>;
        XEvent          *<i>event</i>;
        Widget          <i>widget</i>;
        Boolean <i>doit</i>;
        int             <i>position</i>;
        XmString        <i>value</i>;
        Boolean <i>crossed_boundary</i>;
} XmSimpleSpinBoxCallbackStruct;</pre>
<p>The <i>reason</i> argument indicates why the callback was invoked. There are three possible reasons for this callback to be issued. The reason is <b>XmCR_OK</b> when this is the first call to the callback at the beginning of a spin or if it is a single activation of the spin arrows. If the XmSimpleSpinBox is in the process of being continuously spun, then the reason will be <b>XmCR_SPIN_NEXT</b> or <b>XmCR_SPIN_PRIOR</b>, depending on the arrow that is spinning.</p>
<p>The <i>event</i> argument points to the <b>XEvent</b> that triggered the callback. It can be <b>NULL</b> when the XmSimpleSpinBox is continuously spinning.</p>
<p>The <i>widget</i> argument is the widget identifier for the simple spin box widget that has been affected by this callback.</p>
<p>The <i>doit</i> argument is set only when the <i>call_data</i> comes from the <b>XmNmodifyVerifyCallback</b>. It indicates that the action that caused the callback to be called should be performed. The action is not performed if <i>doit</i> is set to False.</p>
<p>The <i>position</i> argument is the new value of the <b>XmNposition</b> resource as a result of the spin.</p>
<p>The <i>value</i> argument is the new <b>XmString</b> value displayed in the Text widget as a result of the spin. The application must copy this string if it is used beyond the scope of the <i>call_data</i> structure.</p>
<p>The <i>crossed_boundary</i> argument is True when the spinbox cycles. This is the case when a <b>XmNspinBoxChildType</b> of <b>XmSTRING</b> wraps from the first item to the last or the last item to the first. In the case of the <b>XmNspinBoxChildType</b> of <b>XmNUMERIC</b>, the boundary is crossed when the XmSimpleSpinBox cycles from the maximum value to the minimum or vice versa.</p> <h2>ERRORS/WARNINGS</h2>
<p>The toolkit will display a warning if the application tries to set the value of the <b>XmNtextField</b> resource, which is read-only (marked G in the resource table).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xmspinbox/">XmSpinBox</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatesimplespinbox/">XmCreateSimpleSpinBox</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatespinbox/">XmCreateSpinBox</a></b>(3), <b><a href="/docs/linux/man/3-xmsimplespinboxadditem/">XmSimpleSpinBoxAddItem</a></b>(3), <b><a href="/docs/linux/man/3-xmsimplespinboxdeletepos/">XmSimpleSpinBoxDeletePos</a></b>(3), <b><a href="/docs/linux/man/3-xmsimplespinboxsetitem/">XmSimpleSpinBoxSetItem</a></b>(3), <b><a href="/docs/linux/man/3-composite/">Composite</a></b>(3), <b><a href="/docs/linux/man/3-core/">Core</a></b>(3), <b><a href="/docs/linux/man/3-xmmanager/">XmManager</a></b>(3), <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3), <b><a href="/docs/linux/man/3-xtgetvalues/">XtGetValues</a></b>(3), <b><a href="/docs/linux/man/3-xtsetvalues/">XtSetValues</a></b>(3), <b><a href="/docs/linux/man/3-xmvacreatesimplespinbox/">XmVaCreateSimpleSpinBox</a></b>(3), and <b><a href="/docs/linux/man/3-xmvacreatemanagedsimplespinbox/">XmVaCreateManagedSimpleSpinBox</a></b>(3).</p>
