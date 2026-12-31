---
title: "virtualbindings(3)"
name: "virtualbindings"
section: "3"
letter: "v"
url: "/docs/linux/man/3-virtualbindings/"
description: "VirtualBindings – Bindings for virtual mouse and key events \"VirtualBindings\" \"default bindings\" \"VirtualBindings\""
---

<p><b>VirtualBindings</b> – Bindings for virtual mouse and key events &quot;VirtualBindings&quot; &quot;default bindings&quot; &quot;VirtualBindings&quot;</p> <h2>DESCRIPTION</h2>
<p>The Motif reference pages describe key translations in terms of <i>virtual bindings</i>, based on those described in the <i>Motif Style Guide</i>.</p> <h3>Bindings for osf Keysyms</h3>
<p>Keysym strings that begin with <b>&lt;osf&gt;</b> are not part of the X server's keyboard mapping. Instead, these keysyms are produced on the client side at run time. They are interpreted by the routine <b>XmTranslateKey</b>, and are used by the translation manager when the server delivers an actual key event. For each application, a mapping is maintained between <b>&lt;osf&gt;</b> keysyms and keysyms that correspond to actual keys. This mapping is based on information obtained at application startup from one of the following sources, listed in order of precedence:</p>
<dl> 
<dt> •</dt> 
<dd>The <b>XmNdefaultVirtualBindings</b> resource from Display.</dd> 
<dt> •</dt> 
<dd>A property on the root window, which can be set by <b>mwm</b> on startup, or by the <b>xmbind</b> client, or on prior startup of a Motif application.</dd> 
<dt> •</dt> 
<dd>The file <b>.motifbind</b> in the user's home directory.</dd> 
<dt> •</dt> 
<dd>A set of bindings based on the vendor string and optionally the vendor release of the X server. Motif searches for these bindings in the following steps:</dd>
</dl> <dl> 
<dt> 0.</dt> 
<dd>If the file <b>xmbind.alias</b> exists in the user's home directory, Motif searches this file for a pathname associated with the vendor string or with the vendor string and vendor release. If it finds such a pathname and if that file exists, Motif loads the bindings contained in that file.</dd> 
<dt> 1.</dt> 
<dd>If it has found no bindings, Motif next looks for the file <b>xmbind.alias</b> in the directory specified by the environment variable <b>XMBINDDIR</b>, if <b>XMBINDDIR</b> is set, or in the directory <b>/usr/lib/Xm/bindings</b> if <b>XMBINDDIR</b> is not set. If this file exists Motif searches it for a pathname associated with the vendor string or with the vendor string and vendor release. If it finds such a pathname and if that file exists, Motif loads the bindings contained in that file.</dd> 
<dt> 2.</dt> 
<dd>If it still has found no bindings, Motif loads a set of hard-coded fallback bindings.</dd>
</dl> <p>The <b>xmbind.alias</b> file contains zero or more lines of the following form:</p>

<pre>&quot;<i>vendor_string</i>[ <i>vendor_release</i>]&quot;    <i>bindings_file</i></pre>
<p>where <i>vendor_string</i> is the X server vendor name as returned by the X client <b>xdpyinfo</b> or the Xlib function <b>XServerVendor</b>, and must appear in double quotes. If <i>vendor_release</i> is included, it is the X server vendor release number as returned by the X client <b>xdpyinfo</b> or the Xlib function <b>XVendorRelease</b>, and must also be contained within the double quotes separated by one space from <i>vendor_string</i>. The <i>vendor_release</i> argument is provided to allow support of changes in keyboard hardware from a vendor, assuming that the vendor increments the release number to flag such changes. Alternatively, the vendor may simply use a unique vendor string for each different keyboard.</p>
<p>The <i>bindings_file</i> argument is the pathname of the file containing the bindings themselves. It can be a relative or absolute pathname. If it it is a relative pathname, it is relative to the location of the <b>xmbind.alias</b> file.</p>
<p>Comment lines in the <b>xmbind.alias</b> file begin with ! (exclamation point).</p>
<p>The bindings found in either the <b>.motifbind</b> file or the vendor mapping are placed in a property on the root window. This property is used to determine the bindings for subsequent Motif applications.</p>
<p>On startup <b>mwm</b> attempts to load the file <b>.motifbind</b> in the user's home directory. If this is unsuccessful, it loads the vendor bindings as described previously. It places the bindings it loads in a property on the root window for use by subsequent Motif applications.</p>
<p>The <b>xmbind</b> function loads bindings from a file if that file is specified on the command line. If no file is specified on the command line, it attempts to load the file <b>.motifbind</b> in the user's home directory. If this fails, it loads the vendor bindings as described previously. It places the bindings it loads in a property on the root window for use by subsequent Motif applications.</p>
<p>The format of the specification for mapping <b>&lt;osf&gt;</b> keysyms to actual keysyms is similar to that of a specification for an event translation. (See below) The syntax is specified (and below) here in EBNF notation using the following conventions:</p>

<pre>[<i>a</i>]    Means either nothing or <i>a</i>
{<i>a</i>}    Means zero or more occurrences of <i>a</i>
(<i>a</i>|<i>b</i>)    Means either <i>a</i> or <i>b</i>.</pre>
<p>Terminals are enclosed in double quotation marks.</p>
<p>The syntax of an <b>&lt;osf&gt;</b> keysym binding specification is as follows:</p>

<pre>binding_spec    =       {line &quot;\n&quot;} [line]
line            =       virtual_keysym &quot;:&quot; list_of_key_event
list_of_key_event=      key_event { &quot;,&quot; key_event}
key_event       =       {modifier_name} &quot;&lt;Key&gt;&quot; actual_keysym
virtual_keysym  =       keysym
actual_keysym   =       keysym
keysym          =       A valid X11 keysym name that is
                        mapped by <b>XStringToKeysym</b></pre>
<p>As with event translations, more specific event descriptions must precede less specific descriptions. For example, an event description for a key with a modifier must precede a description for the same key without the same modifier.</p>
<p>Following is an example of a specification for the <b>defaultVirtualBindings</b> resource in a resource file:</p>

<pre>*defaultVirtualBindings: \
        osfBackSpace:       &lt;Key&gt;BackSpace       \n\
        osfInsert:       &lt;Key&gt;InsertChar      \n\
        osfDelete:       &lt;Key&gt;DeleteChar      \n\
...
        osfLeft:       &lt;Key&gt;left, Ctrl&lt;Key&gt;H</pre>
<p>The format of a <b>.motifbind</b> file or of a file containing vendor bindings is the same, except that the binding specification for each keysym is placed on a separate line. The previous example specification appears as follows in a <b>.motifbind</b> or vendor bindings file:</p>

<pre>osfBackSpace:       &lt;Key&gt;BackSpace
osfInsert:       &lt;Key&gt;InsertChar
osfDelete:       &lt;Key&gt;DeleteChar
...
osfLeft:       &lt;Key&gt;left, Ctrl&lt;Key&gt;H</pre>
<p>The following table lists the fixed fallback default bindings for <b>&lt;osf&gt;</b> keysyms.</p>
<table style="border-style: solid;"> <tr> <td colspan="2" style="text-align: center;"><b>Fallback Default Bindings for osf Keysyms</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osf Keysym&gt;</b></td> <td><b>Fallback Default Binding</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfActivate&gt;</b><b>:</b></td> <td><b>&lt;Key&gt;KP_Enter</b>, <b>&lt;Key&gt;Execute</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfAddMode&gt;</b><b>:</b></td> <td><b>Shift&lt;Key&gt;F8</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfBackSpace&gt;</b><b>:</b></td> <td><b>&lt;Key&gt;</b><b>BackSpace</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfBeginLine&gt;</b><b>:</b></td> <td><b>&lt;Key&gt;Home</b>, <b>&lt;Key&gt;Begin</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfCancel&gt;</b><b>:</b></td> <td><b>&lt;Key&gt;Escape</b>, <b>&lt;Key&gt;Cancel</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfClear&gt;</b><b>:</b></td> <td><b>&lt;Key&gt;</b><b>Clear</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfCopy&gt;</b><b>:</b></td> <td><i>unbound</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfCut&gt;</b><b>:</b></td> <td><i>unbound</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfDelete&gt;</b><b>:</b></td> <td><b>&lt;Key&gt;</b><b>Delete</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfDeselectAll&gt;</b><b>:</b></td> <td><i>unbound</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfDown&gt;</b><b>:</b></td> <td><b>&lt;Key&gt;</b><b>Down</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfEndLine&gt;</b><b>:</b></td> <td><b>&lt;Key&gt;</b><b>End</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfHelp&gt;</b><b>:</b></td> <td><b>&lt;Key&gt;F1</b>, <b>&lt;Key&gt;Help</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfInsert&gt;</b><b>:</b></td> <td><b>&lt;Key&gt;</b><b>Insert</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfLeft&gt;</b><b>:</b></td> <td><b>&lt;Key&gt;</b><b>Left</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfLeftLine&gt;</b><b>:</b></td> <td><i>unbound</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfMenu&gt;</b><b>:</b></td> <td><b>Shift</b><b>&lt;Key&gt;F10</b>, <b>&lt;Key&gt;Menu</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfMenuBar&gt;</b><b>:</b></td> <td><b>&lt;Key&gt;F10</b>, <b>Shift&lt;Key&gt;</b><b>Menu</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfNextMinor&gt;</b><b>:</b></td> <td><i>unbound</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfPageDown&gt;</b><b>:</b></td> <td><b>&lt;Key&gt;</b><b>Next</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfPageLeft&gt;</b><b>:</b></td> <td><i>unbound</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfPageRight&gt;</b><b>:</b></td> <td><i>unbound</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfPageUp&gt;</b><b>:</b></td> <td><b>&lt;Key&gt;</b><b>Prior</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfPaste&gt;</b><b>:</b></td> <td><i>unbound</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfPrimaryPaste&gt;</b><b>:</b></td> <td><i>unbound</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfPriorMinor&gt;</b><b>:</b></td> <td><i>unbound</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfReselect&gt;</b><b>:</b></td> <td><i>unbound</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfRestore&gt;</b><b>:</b></td> <td><i>unbound</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfRight&gt;</b><b>:</b></td> <td><b>&lt;Key&gt;</b><b>Right</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfRightLine&gt;</b><b>:</b></td> <td><i>unbound</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfSelect&gt;</b><b>:</b></td> <td><b>&lt;Key&gt;</b><b>Select</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfSelectAll&gt;</b><b>:</b></td> <td><i>unbound</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfSwitchDirection&gt;</b><b>:</b></td> <td><b>Alt&lt;Key&gt;Return</b>, <b>Alt&lt;Key&gt;KP_Enter</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfUndo&gt;</b><b>:</b></td> <td><b>&lt;Key&gt;</b><b>Undo</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>&lt;osfUp&gt;</b><b>:</b></td> <td><b>&lt;Key&gt;</b><b>Up</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table> <h3>Changes in the Handling of Shifted Keys</h3>
<p>In conjunction with MIT X11R5 Patch 24, this version of Motif introduces a change in the way that keys involving the &lt;Shift&gt; modifier are processed. This change allows the numeric keypad to be used to generate numbers using the standard X mechanisms. Since the default behavior is now to honor the xmodmap keymap bindings, translations and virtual key bindings that use &lt;Shift&gt; may behave differently. A common symptom is that unshifted keypad and function keys (with or without other modifiers) produce the expected results, but shifted ones do not.</p>
<p>To obtain the old behavior you can remove the shifted interpretation from problematic keys using the <b>xmodmap</b> utility. Each entry in a <b>xmodmap</b> keymap table contains up to four keysym bindings. The second and fourth keysyms are for shifted keys. If an expression contains only two keysyms, simply remove the second keysym. If an entry contains three or more keysyms, replace the second keysym with <b>NoSymbol</b> and remove the fourth keysym.</p> <h3>Action Translations</h3>
<p>The translation table syntax used by Motif is completely specified in the X11R5 Toolkit Intrinsics Documentation. For the complete syntax description, and for general instructions about writing or modifying a translation table, please refer to this document. A brief summary of the translation table format, however, is included below.</p>
<p>The syntax is defined as in the binding syntax specification above. Informal descriptions are contained in angle brackets (&lt;&gt;).</p>

<pre>TranslationTable=       [ directive ] { production }
directive       =       ( &quot;#replace&quot; | &quot;#override&quot; | &quot;#augment&quot;) &quot;\n&quot;
production      =       lhs &quot;:&quot; rhs &quot;\n&quot;
lhs             =       ( event | keyseq) {&quot;,&quot; ( event | keyseq) }
keyseq          =       &quot;&quot;&quot; keychar { keychar } &quot;&quot;&quot;
keychar         =       ( &quot;^&quot; | &quot;$&quot; | &quot;\\&quot;) &lt;ISO Latin 1 character&gt;
event           =       [ modifier_list ] &quot;&lt;&quot; event_type &quot;&gt;&quot; [ count ] {detail}
modifier_list   =       ( [&quot;!&quot;][&quot;:&quot;] { modifier } | &quot;None&quot;)
modifier        =       [ &quot;~&quot; ] ( &quot;@&quot; &lt;keysym&gt; | &lt;name from table below&gt;)
count           =       &quot;(&quot; &lt;positive integer&gt; [ &quot;+&quot; ] &quot;)&quot;
rhs             =       { action_name &quot;(&quot; [params] &quot;)&quot; }
params          =       string { &quot;,&quot; string }</pre>
<p>The <i>string</i> field need not be quoted unless it includes a space or tab character, or any comma, newline, or parenthesis. The entire list of string values making up the <i>params</i> field will ba passed to the named action routine.</p>
<p>The <i>details</i> field may be used to specify a keysym that will identify a particular key event. For example, <b>&lt;Key&gt;</b> is the name of a type of event, but it must be modified by the <i>details</i> field to name a specific event, such as <b>&lt;Key&gt;</b><b>A</b>.</p>
<p><b>Modifier Names</b> The modifier list, which may be empty, consists of a list of modifier keys that must be pressed with the key sequence. The modifier keys may abbreviated with single letters, as in the following list of the familiar modifiers:</p>
<dl> 
<dt>s</dt> 
<dd>Shift</dd> 
<dt>c or ^</dt> 
<dd>Ctrl (Control)</dd> 
<dt>m or $</dt> 
<dd>Meta</dd> 
<dt>a</dt> 
<dd>Alt</dd>
</dl>
<p>Other modifiers are available, such as &quot;Mod5&quot; and &quot;Button2.&quot; These have no abbreviation (although the &quot;Button&quot; modifiers may be abbreviated in combination with events, as outlined below). If a modifier list has no entries, and is not &quot;None&quot;, it means the position of the modifier keys is irrelevant. If modifiers are listed, the designated keys must be in the specified position, but the unlisted modifier keys are irrelevant. If the list begins with an exclamation point (!), however, the unlisted modifiers may not be asserted. In addition, if a modifier name is preceded by a tilde (~), the corresponding key must <i>not</i> be pressed.</p>
<p>If a modifier list begins with a colon (:), X tries to use the standard modifiers (Shift and Lock), if present, to map the key event code into a recognized keysym.</p>
<p>Event Types These are a few of the recognized event types.</p>
<dl> 
<dt>Key or KeyDown</dt> 
<dd>A keyboard key was pressed.</dd> 
<dt>KeyUp</dt> 
<dd>A keyboard key was released.</dd> 
<dt>BtnDown</dt> 
<dd>A mouse button was pressed.</dd> 
<dt>BtnUp</dt> 
<dd>A mouse button was released.</dd> 
<dt>Motion</dt> 
<dd>The mouse pointer moved.</dd> 
<dt>Enter</dt> 
<dd>The pointer entered the widget's window.</dd> 
<dt>Leave</dt> 
<dd>The pointer left the widget's window.</dd> 
<dt>FocusIn</dt> 
<dd>The widget has received focus.</dd> 
<dt>FocusOut</dt> 
<dd>The widget has lost focus.</dd>
</dl>
<p>There are some event abbreviations available. For example, <b>&lt;Btn1Motion&gt;</b> is actually a &quot;Motion&quot; event, modified with the &quot;Button1&quot; modifier (<b>Button1&lt;Motion&gt;</b>). Similarly, <b>&lt;Btn3Up&gt;</b> is actually a &quot;BtnUp&quot; event with the &quot;Button3&quot; modifier. These abbreviations are used extensively in the Motif translation tables.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/1-xmbind/">xmbind</a></b>(1)</p>
