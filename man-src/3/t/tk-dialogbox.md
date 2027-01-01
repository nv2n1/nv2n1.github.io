---
title: "Tk::DialogBox(3)"
name: "tk-dialogbox"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-dialogbox/"
description: "Tk::DialogBox – create and manipulate a dialog screen."
---

<p>Tk::DialogBox – create and manipulate a dialog screen.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tk::DialogBox
    ...
    $d = $top-&gt;DialogBox(-title =&gt; "Title", -buttons =&gt; ["OK", "Cancel"]);
    $w = $d-&gt;add(Widget, args)-&gt;pack;
    ...
    $button = $d-&gt;Show;</code></pre><h2>DESCRIPTION</h2>
<p><b>DialogBox</b> is very similar to <b>Dialog</b> except that it allows any widget in the top Frame. <b>DialogBox</b> creates two Frames, <i>top</i> and <i>bottom</i>. The bottom Frame shows all the specified Buttons, lined up from left to right. The top Frame acts as a container for all other widgets that can be added with the <b>add()</b> method.</p> <h2>OPTIONS</h2>
<p>The options recognized by <b>DialogBox</b> are as follows:</p>
<dl> 
<dt><b>-title</b></dt> 
<dd>Specify the title of the DialogBox. If this is not set, then the name of the program is used.</dd> 
<dt><b>-buttons</b></dt> 
<dd>The button names to display in the bottom Frame. This is a reference to an array of strings containing the text to put on each Button. There is no default value for this. If you do not specify any button names, no Buttons are displayed.</dd> 
<dt><b>-default_button</b></dt> 
<dd>Specifies the default Button that is considered invoked when user presses &lt;Return&gt; on the DialogBox. This Button is highlighted. If no default Button is specified, then the first element of the array whose reference is passed to the <b>-buttons</b> option is used as the default.</dd> 
<dt><b>-cancel_button</b></dt> 
<dd>Specifies the Button that is considered invoked when the user closes the DialogBox using the window manager's close button. If the <b>-cancel_button</b> option is not given, and if there's only one button configured, then this button is also used as the cancel button. Otherwise no button is considered as the cancel button; in such a case <b>Show</b> just returns &quot;undef&quot; when the user closes the DialogBox.</dd> 
<dt><b>-command</b></dt> 
<dd>A callback which is executed after invoking an action to close the DialogBox, but before restoring focus and grab information. The selected button is passed as the first argument.</dd> 
<dt><b>-focus</b></dt> 
<dd>Specify the widget to receive the initial focus after popping up the DialogBox. By default the <b>-default_button</b> widget receives the initial focus.</dd> 
<dt><b>-showcommand</b></dt> 
<dd>A callback which is executed before displaying the DialogBox and waiting for user input. The DialogBox itself is passed as the first argument.</dd>
</dl> <h2>METHODS</h2>
<p><b>DialogBox</b> supports only two methods as of now:</p>
<dl> 
<dt><b>add(</b><i>widget</i>, <i>options</i><b>)</b></dt> 
<dd>Add the widget indicated by <i>widget</i>. <i>Widget</i> can be the name of any Tk widget (standard or contributed). <i>options</i> are the options that the widget accepts. The widget is advertized as a subwidget of <b>DialogBox</b>. The name of <i>widget</i> is lower-cased and used as the advertised name. If multiple instances of <i>widget</i> are created in the <b>DialogBox</b>, then only the last one gets the advertised name. <b>add()</b> does not automatically <b>pack()</b> or <b>grid()</b> <i>widget</i> into the <b>DialogBox</b>.</dd> 
<dt><b>Show(</b><i>?-global?</i><b>)</b></dt> 
<dd>Displays the Dialog until the user invokes one of the Buttons in the bottom Frame. If the grab type <i>-global</i> is specified, then <b>Show</b> uses that grab; otherwise it defaults to a local grab. Returns the name of the Button invoked. <p>The actual Dialog is shown using the <b>Popup</b> method. Any other options supplied to <b>Show</b> are passed to <b>Popup</b>, and can be used to position the Dialog on the screen. Please read Tk::Popup for details.</p> </dd> 
<dt><b>Exit()</b></dt> 
<dd>Close the dialogbox, by emulating a click on the default button.</dd>
</dl> <h2>ADVERTISED WIDGETS</h2>
<dl> 
<dt><b>top</b></dt> 
<dd>The subwidget reference to the top half of the DialogBox widget, the Frame containing widgets added by the <b>add</b> method.</dd> 
<dt><b>bottom</b></dt> 
<dd>The subwidget reference to the bottom half of the DialogBox widget, the Frame containing the Button widgets.</dd> 
<dt><b>B_&quot;button-text&quot;</b></dt> 
<dd>Individual subwidget references to the Buttons in the DialogBox widget. The subwidget name is the string <i>B_</i> concatenated with the Button's -text value.</dd>
</dl> <h2>BUGS</h2>
<p>There is no way of removing a widget once it has been added to the top Frame, unless you access the <i>top</i> subwidget and go through the child widgets.</p>
<p>There is no control over the appearance of the Buttons in the bottom Frame nor is there any way to control the placement of the two Frames with respect to each other.</p> <h2>AUTHOR</h2>
<p><b>Rajappa Iyer</b> rsi@earthling.net</p>
<p>This code is distributed under the same terms as Perl.</p>
