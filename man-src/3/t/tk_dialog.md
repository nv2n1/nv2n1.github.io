---
title: "tk_dialog(3)"
name: "tk_dialog"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_dialog/"
description: "tk_dialog – Create modal dialog and wait for response"
---

<p>tk_dialog – Create modal dialog and wait for response</p> <h2>SYNOPSIS</h2>
<p>tk_dialog window title text bitmap default string string ...</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This procedure is part of the Tk script library. It is largely <i>deprecated</i> by the <b>tk_messageBox</b>. Its arguments describe a dialog box:</p>
<dl> 
<dt><i>window</i></dt> 
<dd>Name of top-level window to use for dialog. Any existing window by this name is destroyed.</dd> 
<dt><i>title</i></dt> 
<dd>Text to appear in the window manager's title bar for the dialog.</dd> 
<dt><i>text</i></dt> 
<dd>Message to appear in the top portion of the dialog box.</dd> 
<dt><i>bitmap</i></dt> 
<dd>If non-empty, specifies a bitmap (in a form suitable for Tk_GetBitmap) to display in the top portion of the dialog, to the left of the text. If this is an empty string then no bitmap is displayed in the dialog.</dd> 
<dt><i>default</i></dt> 
<dd>If this is an integer greater than or equal to zero, then it gives the index of the button that is to be the default button for the dialog (0 for the leftmost button, and so on). If less than zero or an empty string then there will not be any default button.</dd> 
<dt><i>string</i></dt> 
<dd>There will be one button for each of these arguments. Each <i>string</i> specifies text to display in a button, in order from left to right.</dd>
</dl>
<p>After creating a dialog box, <b>tk_dialog</b> waits for the user to select one of the buttons either by clicking on the button with the mouse or by typing return to invoke the default button (if any). Then it returns the index of the selected button: 0 for the leftmost button, 1 for the button next to it, and so on. If the dialog's window is destroyed before the user selects one of the buttons, then -1 is returned.</p>
<p>While waiting for the user to respond, <b>tk_dialog</b> sets a local grab. This prevents the user from interacting with the application in any way except to invoke the dialog box.</p> <h2>EXAMPLE</h2> <pre>set reply [<b>tk_dialog</b> .foo &quot;The Title&quot; &quot;Do you want to say yes?&quot; \
        questhead 0 Yes No &quot;I'm not sure&quot;]</pre> <h2>SEE ALSO</h2>
<p>tk_messageBox(3tk)</p> <h2>KEYWORDS</h2>
<p>bitmap, dialog, modal</p>
