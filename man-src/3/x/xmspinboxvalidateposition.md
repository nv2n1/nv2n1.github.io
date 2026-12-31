---
title: "xmspinboxvalidateposition(3)"
name: "xmspinboxvalidateposition"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmspinboxvalidateposition/"
description: "XmSpinBoxValidatePosition – translate the current value of the specified XmSpinBox child into a valid position"
---

<p><b>XmSpinBoxValidatePosition</b> – translate the current value of the specified XmSpinBox child into a valid position</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/SpinBox.h&gt;
int XmSpinBoxValidatePosition(
Widget textfield,
int *position);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>XmSpinBoxValidatePosition</b> function is a utility that can be used by applications wanting to implement a policy for tracking user modifications to editable <b>XmSpinBox</b> children of type <b>XmNUMERIC</b>. The specifics of when and how the user's modifications take effect is left up to the application.</p>
<dl> 
<dt><i>text_field</i></dt> 
<dd>The <i>text_field</i> argument specifies the widget ID of the child of the <b>XmSpinBox</b> that is being modified. The requirement on <i>text_field</i> is that it holds the <b>accessTextual</b> trait (already a requirement for children of <b>XmSpinBox</b>). This way, <b>XmSpinBox</b> can extract the string out of the <i>text_field</i> widget (even if it is not an <b>XmTextField</b>).</dd> 
<dt><i>position</i></dt> 
<dd>The location pointed to by the position argument is assigned the result of the translation done by <b>XmSpinBoxValidatePosition</b>. <b>XmSpinBoxValidatePosition</b> first checks to make sure this is an <b>XmNUMERIC</b> <b>XmSpinBox</b> child. If it is not, <b>XSmpinBoxValidatePosition</b> sets position to the current position and returns <b>XmCURRENT_VALUE</b>.</dd>
</dl>
<p><b>XmSpinBoxValidatePosition</b> attempts to translate the input string to a floating point number. If this translation fails, <b>XmSpinBoxValidatePosition</b> sets position to the current position and returns <b>XmCURRENT_VALUE</b>.</p>
<p><b>XmSpinBoxValidatePosition</b> converts the floating point number to an integer using the <b>XmNdecimalPoints</b> resource. Extra decimal places are truncated. The resulting integer is range checked to make sure it falls within the valid range defined by <b>XmNminimumValue</b> and <b>XmNmaximumValue</b> inclusive. If the input falls outside this range, <b>XmSpinBoxValidatePosition</b> sets position to the nearest limit and returns either <b>XmMINIMUM_VALUE</b> or <b>XmMAXIMUM_VALUE</b>.</p>
<p>Finally, <b>XmSpinBoxValidatePosition</b> checks the integer to make sure it belongs to the series defined by <b>XmNminimumValue ... XmNminimumValue + ((n - 1) * XmNincrementValue)</b>. If the integer does not belong to this series, <b>XmSpinBoxValidatePosition</b> sets position to the nearest element which is less than or equal to the integer and returns <b>XmINCREMENT_VALUE</b>.</p>
<p>Otherwise, <b>XmSpinBoxValidatePosition</b> assigns the integer to position and returns <b>XmVALID_VALUE</b>.</p> <h2>RETURN VALUE</h2>
<p>The <b>XmSpinBoxValidatePosition</b> function returns the status of the validation. The set of possible values returned is as follows:</p>
<dl> 
<dt><b>XmCURRENT_VALUE</b></dt> 
<dd>Cannot convert, returning current position_value.</dd> 
<dt><b>XmMINIMUM_VALUE</b></dt> 
<dd>Less than min.</dd> 
<dt><b>XmMAXIMUM_VALUE</b></dt> 
<dd>More than max.</dd> 
<dt><b>XmINCREMENT_VALUE</b></dt> 
<dd>Not on increment.</dd> 
<dt><b>XmVALID_VALUE</b></dt> 
<dd>Okay.</dd>
</dl> <h2>EXAMPLES</h2>
<p>This first example demonstrates how the <b>XmSpinBoxValidatePosition</b> function could be used from inside an <b>XmNmodifyVerifyCallback</b> callback installed on the <b>XmSpinBox</b> or the <b>XmSimpleSpinBox</b>:</p>

<pre>/*
 * Install a callback on a spin box arrow press.
 */
  XtAddCallback(sb, XmNmodifyVerifyCallback, ModifyVerifyCB, NULL);
  XtAddCallback(simple_sb, XmNmodifyVerifyCallback, ModifyVerifyCB, NULL);</pre>
<p>with the callback doing:</p>

<pre>void ModifyVerifyCB(widget, call_data, client_data) {
    XmSpinBoxCallbackStruct *cbs = (XmSpinBoxCallbackStruct*) call_data;
    int position;
    Widget textual = NULL;
    if (XtIsSubclass(w, xmSimpleSpinBoxWidgetClass))
    {
        Arg args[1];
        XtSetArg(args[0], XmNtextField, &amp;textual);
        XtGetValues(w, args, 1);
    }
    else if (XtIsSubclass(w, xmSpinBoxWidgetClass))
      textual = cbs-&gt;widget;
    else
      textual = (Widget) NULL;
    ...
    if (XmSpinBoxValidatePosition(textual, &amp;position) == XmCURRENT_VALUE)
      XBell(XtDisplay(w), 0);
    else
      cbs-&gt;position = position;
}</pre>
<p>This second example demonstrates how the <b>XmSpinBoxValidatePosition</b> function could be used from inside an <b>XmNactivateCallback</b> callback installed on the <b>TextField</b> child of the <b>XmSpinBox</b>:</p>

<pre>/*
 * Install a callback on a spin box arrow press.
 */
XtAddCallback(tf, XmNactivateCallback, ModifyVerifyChildCB, NULL);</pre>
<p>with the callback doing:</p>

<pre>void ModifyVerifyChildCB(widget, call_data, client_data) {
    int     position;
    Widget  textual = widget;
    Arg     args[1];
    if (XmSpinBoxValidatePosition (textual, &amp;position) == XmCURRENT_VALUE)
      XBell(XtDisplay(widget), 0);
    /* Set the position constraint resource of the textfield */
    XtSetArg(args[0], XmNposition, position);
    XtSetValues(textual, args, 1);
}</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xmspinbox/">XmSpinBox</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatespinbox/">XmCreateSpinBox</a></b>(3)</p>
