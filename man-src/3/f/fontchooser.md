---
title: "fontchooser(3)"
name: "fontchooser"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fontchooser/"
description: "fontchooser – control font selection dialog"
---

<p>fontchooser – control font selection dialog</p> <h2>SYNOPSIS</h2>
<pre><code>tk fontchooser configure ?-option value ...?
tk fontchooser show
tk fontchooser hide
</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tk fontchooser</b> command controls the Tk font selection dialog. It uses the native platform font selection dialog where available, or a dialog implemented in Tcl otherwise.</p>
<p>Unlike most of the other Tk dialog commands, <b>tk fontchooser</b> does not return an immediate result, as on some platforms (macOS) the standard font dialog is modeless while on others (Windows) it is modal. To accommodate this difference, all user interaction with the dialog will be communicated to the caller via callbacks or virtual events.</p>
<p>The <b>tk fontchooser</b> command can have one of the following forms:</p>
<dl> 
<dt><b>tk fontchooser</b> <b>configure </b>?<i>-option value ...</i>?</dt> 
<dd>Set or query one or more of the configurations options below (analogous to Tk widget configuration).</dd> 
<dt><b>tk fontchooser</b> <b>show</b></dt> 
<dd>Show the font selection dialog. Depending on the platform, may return immediately or only once the dialog has been withdrawn.</dd> 
<dt><b>tk fontchooser</b> <b>hide</b></dt> 
<dd>Hide the font selection dialog if it is visible and cause any pending <b>tk fontchooser</b> <b>show</b> command to return.</dd>
</dl> <h2>CONFIGURATION OPTIONS</h2>
<dl> 
<dt><b>-parent</b></dt> 
<dd>Specifies/returns the logical parent window of the font selection dialog (similar to the <b>-parent</b> option to other dialogs). The font selection dialog is hidden if it is visible when the parent window is destroyed.</dd> 
<dt><b>-title</b></dt> 
<dd>Specifies/returns the title of the dialog. Has no effect on platforms where the font selection dialog does not support titles.</dd> 
<dt><b>-font</b></dt> 
<dd>Specifies/returns the font that is currently selected in the dialog if it is visible, or that will be initially selected when the dialog is shown (if supported by the platform). Can be set to the empty string to indicate that no font should be selected. Fonts can be specified in any form given by the &quot;FONT DESCRIPTION&quot; section in the <b>font</b> manual page.</dd> 
<dt><b>-command</b></dt> 
<dd>Specifies/returns the command prefix to be called when a font selection has been made by the user. The command prefix is evaluated at the global level after having the specification of the selected font appended. On platforms where the font selection dialog offers the user control of further font attributes (such as color), additional key/value pairs may be appended before evaluation. Can be set to the empty string to indicate that no callback should be invoked. Fonts are specified by a list of form [3] of the &quot;FONT DESCRIPTION&quot; section in the <b>font</b> manual page (i.e. a list of the form <i>{family size style ?style ...?}</i>).</dd> 
<dt><b>-visible</b></dt> 
<dd>Read-only option that returns a boolean indicating whether the font selection dialog is currently visible. Attempting to set this option results in an error.  </dd>
</dl> <h2>VIRTUAL EVENTS</h2>
<dl> 
<dt><b>&lt;&lt;TkFontchooserVisibility&gt;&gt;</b></dt> 
<dd>Sent to the dialog parent whenever the visibility of the font selection dialog changes, both as a result of user action (e.g. disposing of the dialog via OK/Cancel button or close box) and of the <b>tk fontchooser</b> <b>show</b>/<b>hide</b> commands being called. Binding scripts can determine the current visibility of the dialog by querying the <b>-visible</b> configuration option.</dd> 
<dt><b>&lt;&lt;TkFontchooserFontChanged&gt;&gt;</b></dt> 
<dd>Sent to the dialog parent whenever the font selection dialog is visible and the selected font changes, both as a result of user action and of the <b>-font</b> configuration option being set. Binding scripts can determine the currently selected font by querying the <b>-font</b> configuration option.</dd>
</dl> <h2>NOTES</h2>
<p>Callers should not expect a result from <b>tk fontchooser</b> <b>show</b> and may not assume that the dialog has been withdrawn or closed when the command returns. All user interaction with the dialog is communicated to the caller via the <b>-command</b> callback and the <b>&lt;&lt;TkFontchooser*&gt;&gt;</b> virtual events. It is implementation dependent which exact user actions result in the callback being called resp. the virtual events being sent. Where an Apply or OK button is present in the dialog, that button will trigger the <b>-command</b> callback and <b>&lt;&lt;TkFontchooserFontChanged&gt;&gt;</b> virtual event. On some implementations other user actions may also have that effect; on macOS for instance, the standard font selection dialog immediately reflects all user choices to the caller.</p>
<p>In the presence of multiple widgets intended to be influenced by the font selection dialog, care needs to be taken to correctly handle focus changes: the font selected in the dialog should always match the current font of the widget with the focus, and the <b>-command</b> callback should only act on the widget with the focus. The recommended practice is to set font dialog <b>-font</b> and <b>-command</b> configuration options in per-widget <b>&lt;FocusIn&gt;</b> handlers (and if necessary to unset them - i.e. set to the empty string - in corresponding <b>&lt;FocusOut&gt;</b> handlers). This is particularly important for implementers of library code using the font selection dialog, to avoid conflicting with application code that may also want to use the dialog.</p>
<p>Because the font selection dialog is application-global, in the presence of multiple interpreters calling <b>tk fontchooser</b>, only the <b>-command</b> callback set by the interpreter that most recently called <b>tk fontchooser</b> <b>configure</b> or <b>tk fontchooser</b> <b>show</b> will be invoked in response to user action and only the <b>-parent</b> set by that interpreter will receive <b>&lt;&lt;TkFontchooser*&gt;&gt;</b> virtual events.</p>
<p>The font dialog implementation may only store (and return) <b>font</b> <b>actual</b> data as the value of the <b>-font</b> configuration option. This can be an issue when <b>-font</b> is set to a named font, if that font is subsequently changed, the font dialog <b>-font</b> option needs to be set again to ensure its selected font matches the new value of the named font.</p> <h2>EXAMPLE</h2> <pre>proc fontchooserDemo {} {
    wm title . &quot;Font Chooser Demo&quot;
    <b>tk fontchooser</b> <b>configure</b> -parent .
    button .b -command fontchooserToggle -takefocus 0
    fontchooserVisibility .b
    bind . <b>&lt;&lt;TkFontchooserVisibility&gt;&gt;</b> \
            [list fontchooserVisibility .b]
    foreach w {.t1 .t2} {
        text $w -width 20 -height 4 -borderwidth 1 -relief solid
        bind $w &lt;FocusIn&gt; [list fontchooserFocus $w]
        $w insert end &quot;Text Widget $w&quot;
    }
    .t1 configure -font {Courier 14}
    .t2 configure -font {Times 16}
    pack .b .t1 .t2; focus .t1
}
proc fontchooserToggle {} {
    <b>tk fontchooser</b> [expr {
            [<b>tk fontchooser</b> <b>configure</b> -visible] ?
            &quot;<b>hide</b>&quot; : &quot;<b>show</b>&quot;}]
}
proc fontchooserVisibility {w} {
    $w configure -text [expr {
            [<b>tk fontchooser</b> <b>configure</b> -visible] ?
            &quot;Hide Font Dialog&quot; : &quot;Show Font Dialog&quot;}]
}
proc fontchooserFocus {w} {
    <b>tk fontchooser</b> <b>configure</b> -font [$w cget -font] \
            -command [list fontchooserFontSelection $w]
}
proc fontchooserFontSelection {w font args} {
    $w configure -font [font actual $font]
}
fontchooserDemo</pre> <h2>SEE ALSO</h2>
<p>font(3tk), tk(3tk)</p> <h2>KEYWORDS</h2>
<p>dialog, font, font selection, font chooser, font panel</p>
