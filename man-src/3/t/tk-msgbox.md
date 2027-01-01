---
title: "Tk::MsgBox(3)"
name: "tk-msgbox"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-msgbox/"
description: "Tk::MsgBox – create and manipulate a message dialog"
---

<p>Tk::MsgBox – create and manipulate a message dialog</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tk::MsgBox
    ...
    $d = $top-&gt;MsgBox(-title =&gt; "Title", -type =&gt; "okcancel");
    ...
    $button = $d-&gt;Show;</code></pre><h2>DESCRIPTION</h2>
<p><b>MsgBox</b> is a simple dialog with predefined buttons.</p> <h2>OPTIONS</h2>
<p>The options recognized by <b>MsgBox</b> are as follows:</p>
<dl> 
<dt><b>-icon</b></dt> 
<dd>Specify the icon of the MsgBox. Valid values are <b>error</b>, <b>info</b>, <b>question</b>, or <b>warning</b>.</dd> 
<dt><b>-type</b></dt> 
<dd>Specify the type of the MsgBox. Valid values are <b>abortretryignore</b>, <b>ok</b>, <b>okcancel</b>, <b>retrycancel</b>, <b>yesno</b>, or <b>yesnocancel</b>. The type determines the buttons to be shown.</dd> 
<dt><b>-default</b></dt> 
<dd>Specify the default button. This must be one of <b>abort</b>, <b>retry</b>, <b>ignore</b>, <b>ok</b>, <b>cancel</b>, <b>yes</b>, or <b>no</b>, depending on the type of the MsgBox previously specified.</dd> 
<dt><b>-detail</b></dt> 
<dd>Specify text for the detail region of the MsgBox.</dd> 
<dt><b>-message</b></dt> 
<dd>Specify the message text of the MsgBox.</dd> 
<dt><b>-title</b></dt> 
<dd>Specify the title of the MsgBox.</dd>
</dl> <h2>METHODS</h2>
<p><b>MsgBox</b> supports only one method as of now:</p>
<dl> 
<dt><b>Show()</b></dt> 
<dd>Displays the MsgBox until the user invokes one of the buttons. Returns the name of the button invoked.</dd>
</dl> <h2>AUTHOR</h2>
<p>Translated from Tcl/Tk by <b>Slaven Rezic</b> srezic@cpan.org</p>
<p>This code is distributed under the same terms as Perl.</p> <h2>SEE ALSO</h2>
<p>Tk::messageBox, Tk::DialogBox, Tk::Dialog.</p>
