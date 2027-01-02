---
title: "khim(3)"
name: "khim"
section: "3"
letter: "k"
url: "/docs/linux/man/3-khim/"
description: "khim – Provides key bindings for entering international characters on a keyboard that does not support them"
---

<p>khim – Provides key bindings for entering international characters on a keyboard that does not support them</p> <h2>SYNOPSIS</h2>
<p>package require Tcl</p><p>package require khim ?1.0.3?</p><p>::khim::getOptions path</p><p>::khim::getConfig</p><p>::khim::setConfig version enabled compose map</p><p>::khim::showHelp path</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a set of key bindings to allow a user to enter arbitrary characters on a keyboard that does not support them. It works by designating some seldom-used key of the keyboard as a &quot;Compose&quot; key (this key is distinct from any key so labeled, and is often &quot;Pause,&quot; &quot;F12&quot; or &quot;L2&quot;), and having the &quot;Compose&quot; key, followed by a two-key sequence, have the effect of inserting some character in a widget. In addition, the &quot;Compose&quot; key, when struck twice in succession, brings up a dialog containing a Unicode character map, allowing arbitrary characters to be inserted.</p>
<p>The vast bulk of the package's functionality is implemented in a single bindtag, <b>KHIM</b>. An application can request that any text or entry widget use the package to allow for entry of arbitrary characters by placing this binding tag ahead of the <b>Text</b> or <b>Entry</b> binding tag for the widget:</p> <pre>text .t -width 80 -height 24
bindtags .t {.t KHIM Text . all}
</pre><p>Note that the <b>KHIM</b> tag must precede the <b>Text</b> or <b>Entry</b> class binding, or the package will not function correctly.</p><h2>PROCEDURES</h2>
<p>In addition to commands supporting the KHIM binding tag, the following commands are exported from the package:</p>
<dl> 
<dt><b>::khim::getOptions</b> <i>path</i></dt> 
<dd>Posts a top-level modal dialog with the path name <i>path</i> that prompts the user for KHIM options. The user is allowed to reconfigure the key sequences for the &quot;Compose&quot; key, change the choice of key to use for the &quot;Compose&quot; function, and enable/disable the KHIM key bindings entirely.</dd> 
<dt><b>::khim::getConfig</b></dt> 
<dd>Returns a Tcl script that restores the current configuration of KHIM: the enabled/disabled state, the choice of &quot;Compose&quot; key, and the key sequences that may be composed. This script is designed to be saved to a configuration file for use in a subsequent invocation of the same application:</dd>
</dl> <pre># Save KHIM configuration
set f [open ~/.khimrc w]
puts $f [::khim::getConfig]
close $f
# Restore KHIM configuration
source ~/.khimrc
</pre> <dl> 
<dt><b>::khim::setConfig</b> <i>version</i> <i>enabled</i> <i>compose</i> <i>map</i></dt> 
<dd>Restores an earlier saved configuration. Few, if any, applications will call this command in any other way than to evaluate it as returned from <b>::khim::getConfig</b>.</dd> 
<dt><b>::khim::showHelp</b> <i>path</i></dt> 
<dd>Displays a top-level dialog giving user-level help for KHIM; the dialog will have the path name <i>path</i>.</dd>
</dl> <h2>LOCALISATION</h2>
<p>Programmers who wish to make KHIM available in a non-English-speaking locale may do so by providing a <b>.msg</b> file with the appropriate localised text. The catalog requires the following messages:</p>
<dl> 
<dt><b>Apply</b></dt> 
<dd>Text that will appear on the &quot;Apply&quot; button in the dialog that sets KHIM options.</dd> 
<dt><b>Cancel</b></dt> 
<dd>Text that will appear on the &quot;Cancel&quot; button in several dialogs.</dd> 
<dt><b>Change</b></dt> 
<dd>Text that will appear on the &quot;Change&quot; button, which alters the binding of a pair of composed characters (creating or replacing as appropriate).</dd> 
<dt><b>Character</b></dt> 
<dd>Text that will appear on the label of the entry widget that accepts a character resulting from a composed sequence.</dd> 
<dt><b>{Compose Key}</b></dt> 
<dd>Window title for a dialog that prompts the user to strike the key that will be used for the &quot;Compose&quot; key.</dd> 
<dt><b>{Compose key:}</b></dt> 
<dd>Label that identifies a component showing the &quot;Compose&quot; key choice in the KHIM options dialog.</dd> 
<dt><b>{Composed sequence must be two characters long}</b></dt> 
<dd>Error message that is displayed if the user attempts to define a &quot;Compose&quot; sequence that is shorter or longer than two characters.</dd> 
<dt><b>Delete</b></dt> 
<dd>Text for a button that deletes a &quot;Compose&quot; sequence.</dd> 
<dt><b>Help...</b></dt> 
<dd>Text for a button that displays the KHIM user help dialog.</dd> 
<dt><b>HELPTEXT</b></dt> 
<dd>Complete text for the user-level help for KHIM. Refer to &quot;<i>en.msg</i>&quot; for the English-language version of the help.</dd> 
<dt><b>{Input key sequence}</b></dt> 
<dd>Text for a label of the entry widget that prompts the user for a two-character sequence to use with the &quot;Compose&quot; key.</dd> 
<dt><b>{Insert Character}</b></dt> 
<dd>Window title of the dialog box that displays a Unicode character map and prompts the user to select a character to insert.</dd> 
<dt><b>{Key sequences}</b></dt> 
<dd>Text for a label at the head of a listbox showing the composed sequences that are currently bound.</dd> 
<dt><b>{KHIM Controls}</b></dt> 
<dd>Window title for the dialog box that prompts for KHIM settings.</dd> 
<dt><b>{KHIM Help}</b></dt> 
<dd>Window title for the window that display help text for KHIM.</dd> 
<dt><b>OK</b></dt> 
<dd>Label for the OK button on several dialogs.</dd> 
<dt><b>Select code page:</b></dt> 
<dd>Label for a spinbox that prompts the user for a Unicode code page number.</dd> 
<dt><b>SELECT COMPOSE KEY</b></dt> 
<dd>A message, which should be composed in short lines, prompting the user to press the key that will become the &quot;Compose&quot; key in KHIM.</dd> 
<dt><b>Unicode...</b></dt> 
<dd>Text for a button that brings up the character map to select the character to which a composed sequence binds.</dd> 
<dt><b>{Use KHIM}</b></dt> 
<dd>Text for a checkbutton that asks whether the user wishes to use KHIM to manage composed key sequences.</dd>
</dl> <h2>ACKNOWLEDGMENTS</h2>
<p>KHIM was originally inspired by the key bindings that Brent Welch developed for the 'sedit' editor used in the 'exmh' mail user agent. The code for KHIM is entirely separate from that for 'sedit'.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>khim</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>character, i18n, input, international, method</p>
