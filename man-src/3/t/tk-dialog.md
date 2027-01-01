---
title: "Tk::Dialog(3)"
name: "tk-dialog"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-dialog/"
description: "Tk::Dialog – Create modal dialog and wait for a response."
---

<p>Tk::Dialog – Create modal dialog and wait for a response.</p> <h2>SYNOPSIS</h2>
<pre><code>$dialog = $parent-&gt;Dialog(-option =&gt; value, ... );</code></pre><h2>DESCRIPTION</h2>
<p>This procedure is part of the Tk script library - its arguments describe a dialog box. After creating a dialog box, <b>Dialog</b> waits for the user to select one of the Buttons either by clicking on the Button with the mouse or by typing return to invoke the default Button (if any). Then it returns the text string of the selected Button.</p>
<p>While waiting for the user to respond, <b>Dialog</b> sets a local grab. This prevents the user from interacting with the application in any way except to invoke the dialog box. See the <b>Show()</b> method.</p> <h2>OPTIONS</h2>
<p>The following option/value pairs are supported:</p>
<dl> 
<dt><b>-title</b></dt> 
<dd>Text to appear in the window manager's title bar for the dialog.</dd> 
<dt><b>-text</b></dt> 
<dd>Message to appear in the top portion of the Dialog.</dd> 
<dt><b>-bitmap</b></dt> 
<dd>If non-empty, specifies a bitmap to display in the top portion of the Dialog, to the left of the text. If this is an empty string then no bitmap is displayed in the Dialog.</dd> 
<dt><b>-default_button</b></dt> 
<dd>Text label string of the Button that displays the default ring.</dd> 
<dt><b>-buttons</b></dt> 
<dd>A reference to a list of Button label strings. Each <i>string</i> specifies text to display in a Button, in order from left to right.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><i>$answer</i><i></i> = $dialog-&gt;<b>Show(</b>?-global?<b>)</b>;</dt> 
<dd>This method displays the Dialog, waits for the user's response, and stores the text string of the selected Button in <i>$answer</i><i></i>. If <i>-global</i> is specified a global (rather than local) grab is performed. <p>The actual Dialog is shown using the <b>Popup</b> method. Any other options supplied to <b>Show</b> are passed to <b>Popup</b>, and can be used to position the Dialog on the screen. Please read Tk::Popup for details.</p> </dd>
</dl> <h2>ADVERTISED WIDGETS</h2>
<p>Because Tk::Dialog is a subclass of Tk::DialogBox it inherits all the advertised subwidgets of its superclass: e.g. &quot;B_button-text&quot;, where 'button-text' is a Button's -text value. Additionally, Tk::Dialog advertises:</p>
<dl> 
<dt><b>message</b></dt> 
<dd>The dialog's Label widget containing the message text.</dd> 
<dt><b>bitmap</b></dt> 
<dd>The dialog's Label widget containing the bitmap image.</dd>
</dl> <h2>EXAMPLE</h2>
<p><i>$dialog</i><i></i> = <i></i><i>$mw</i><i></i>-&gt;<b>Dialog</b>(-text =&gt; 'Save File?', -bitmap =&gt; 'question', -title =&gt; 'Save File Dialog', -default_button =&gt; 'Yes', -buttons =&gt; [qw/Yes No Cancel/);</p> <h2>KEYWORDS</h2>
<p>bitmap, dialog, modal, messageBox</p>
