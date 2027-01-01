---
title: "Tk::Popup(3)"
name: "tk-popup"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-popup/"
description: "Tk::Wm::Popup – popup dialog windows."
---

<p>Tk::Wm::Popup – popup dialog windows.</p> <h2>SYNOPSIS</h2>
<pre><code> $dialog-&gt;Popup(qw/
     -popover    =&gt; 'cursor' | $widget | undef,
     -overanchor =&gt; c | n | ne | e | se | s | sw | w | nw,
     -popanchor  =&gt; c | n | ne | e | se | s | sw | w | nw,
 /);</code></pre><h2>DESCRIPTION</h2>
<p>You've probably had occasion to use a Dialog (or DialogBox) widget. These widgets are derived from a Toplevel (which is a subclass of Tk::Wm, the window manager) and spend most of their time in a withdrawn state. It's also common to use Toplevels as containers for custom built popup windows. Menus, too, are dialogs derived from the window manager class. For this discussion, we'll use the simple term <i>dialog</i> to refer any widget that pops up and awaits user interaction, whether it be a Menu, a special purpose Toplevel, or any of the dialog-type widgets, including, but not limited to, ColorEditor, Dialog, DialogBox, ErrorDialog, FileSelect, FBox, getOpenFile and getSaveFile.</p>
<p>When it's time to display these dialogs, we call the Perl/Tk window manager <b>Popup</b> method. <b>Popup</b> accepts three special purpose options that specify placement information in high-level terms rather than numerical coordinates. It is <b>Popup</b>'s responsibility to take our human specifications and turn them into actual screen coordinates before displaying the dialog.</p>
<p>We can direct the dialog to appear in two general locations, either over another window (e.g. the root window (screen) or a particular widget), or over the cursor. This is called the <i>popover</i> <i>location</i>. Once we've made this decision we can further refine the exact placement of the dialog relative to the popover location by specifying the intersection of two <i>anchor points</i>. The <i>popanchor</i> <i>point</i> is associated with the dialog and the <i>overanchor point</i> is associated with the popover location (whether it be a window or the cursor). The point where the two anchor points coincide is the <i>popup</i> <i>locus</i>. Anchor points are string values and can be <i>c</i> (for center), or any of the eight cardinal compass points: <i>n</i>, <i>ne</i>, <i>e</i>, <i>se</i>, <i>s</i>, <i>sw</i>, <i>w</i> or <i>nw</i>.</p>
<p>For example, if <i>-popover</i> specifies a widget, <i>-popanchor</i> is <i>sw</i>, and <i>-overanchor</i> is <i>ne</i>, the the dialog's southwest corner pops up at the widget's northeast corner.</p> <h2>OPTIONS</h2>
<p>The options recognized by <b>Popup</b> are as follows:</p>
<dl> 
<dt><b>-popover</b></dt> 
<dd>Specifies whether the dialog &quot;pops over&quot; a window or the cursor. It may be the string <i>cursor</i>, a widget reference, or undef for the root window.</dd> 
<dt><b>-popanchor</b></dt> 
<dd>Specifies the anchor point of the dialog. For instance, if <i>e</i> is specified, the right side of the dialog is the anchor.</dd> 
<dt><b>-overanchor</b></dt> 
<dd>Specifies where the dialog should anchor relative to the popover location. For instance, if <i>e</i> is specified the dialog appears over the right side of the popover location and if it's <i>ne</i> the the dialog is positioned at the upper-right corner of the popover location.</dd>
</dl> <h2>AUTHOR</h2>
<p>Nick Ing-Simmons, Steve Lidie</p>
<p>This code is distributed under the same terms as Perl.</p>
