---
title: "ntextBindings(3)"
name: "ntextbindings"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ntextbindings/"
description: "ntextBindings – Alternative Bindings for the Text Widget"
---

<p>ntextBindings – Alternative Bindings for the Text Widget</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5-</p><p>package require Tk 8.5-</p><p>package require ntext ?1.0?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>ntext</b> package provides a binding tag named <i>Ntext</i> for use by text widgets in place of the default <i>Text</i> binding tag.</p>
<p>The <i>Text</i> binding tag provides around one hundred bindings to the text widget (the exact number is platform-dependent). A few of these behave in a way that is different from most contemporary text-editing applications. <i>Ntext</i> aims to provide more familiar behaviour.</p>
<p>Features of the <i>Ntext</i> bindings that differ from the default <i>Text</i> bindings:</p>
<ul> <li>Clicking near the end of a (logical) line moves the cursor to the end of that line <i>(not the start of the next line)</i>. If the widget is in <i>-wrap</i> <i>word</i> mode, the same rule applies to display lines.</li> <li>Double-clicking or dragging near the end of a (logical) line will highlight/select characters from the end of that line <i>(not the next line, or the region at the end of the line where there are no characters)</i>. If the widget is in <i>-wrap</i> <i>word</i> mode, the same rule applies to display lines.</li> <li>On windowing systems other than macOS Aqua, the <i>Home</i> key implements &quot;Smart Home&quot; (successive keypresses move the cursor to the start of the display line, then to the first non-whitespace character at the start of the logical line, then toggles between the beginning and end of leading whitespace); the <i>End</i> key implements &quot;Smart End&quot; (which is similar to &quot;Smart Home&quot;). On macOS Aqua, this functionality is provided by the operations &lt;Command-Left&gt; and &lt;Command-Right&gt;.</li> <li>When a selection exists, a &quot;Paste&quot; operation (e.g. &lt;Control-v&gt;) overwrites the selection (as most editors do), and does so on all platforms.</li> <li>On windowing systems other than macOS Aqua, the <i>Insert</i> key toggles between &quot;Insert&quot; and &quot;Overwrite&quot; modes for keyboard input. <i>(In contrast, the Text binding tag uses</i> Insert <i>as a method to paste the &quot;primary selection&quot;, a task that can be accomplished instead by mouse middle-click.)</i></li> <li>The <i>Escape</i> key clears the selection.</li> <li>On the macOS Aqua windowing system, <i>Ntext</i> follows Aqua conventions for keyboard navigation. Certain bindings related to vertical scrolling can be forced to behave in the same way as for the Windows and X11 windowing systems, by setting <b>::ntext::classicParagraphs</b> to <b>1</b> (see Section <b>CONFIGURATION OPTIONS</b>).</li> <li>On the macOS Aqua windowing system, <i>Ntext</i> follows Aqua conventions for placement of the insert mark when keyboard navigation cancels a selection. This behavior can be switched off by setting <b>::ntext::classicSelection</b> to <b>1</b> (see Section <b>CONFIGURATION OPTIONS</b>).</li> <li>Selecting with &lt;Shift-Button1&gt; selects from the previous position of the insertion cursor. <i>(In the Text binding tag, the selection anchor may be the position of the previous mouse click.)</i></li> <li>&lt;Shift-Button1&gt; operations do not alter the selection anchor. <i>(In the Text binding tag, they do.)</i></li> <li>By default, the <i>Ntext</i> binding tag does not provide several of the Control-key bindings supplied by the <i>Text</i> binding tag. Modern keyboards offer alternatives, such as cursor keys for navigation; modern applications often use the Control-key bindings for other purposes (e.g. &lt;Control-p&gt; for &quot;print&quot;).</li>
</ul>
<p>In the last three cases, the behavior of <i>Text</i> is often useful, so <i>Ntext</i> gives you the option of retaining it, by setting variables defined in the ::ntext namespace to 1 (instead of their default 0). Explaining these features in more detail:</p>
<ul> <li>If the mouse is clicked at position A, then the keyboard is used to move the cursor to B, then shift is held down, and the mouse is clicked at C: the <i>Text</i> binding tag gives a selection from A to C; the <i>Ntext</i> gives a selection from B to C. If you want <i>Ntext</i> to behave like <i>Text</i> in this respect, set <b>::ntext::classicMouseSelect</b> to 1.</li> <li>The <i>Text</i> binding tag allows successive &lt;Shift-Button-1&gt; events to change both ends of the selection, by moving the selection anchor to the end of the selection furthest from the mouse click. Instead, the <i>Ntext</i> binding tag fixes the anchor, and multiple Shift-Button-1 events can only move the non-anchored end of the selection. If you want <i>Ntext</i> to behave like <i>Text</i> in this respect, set <b>::ntext::classicAnchor</b> to 1. In both <i>Text</i> and <i>Ntext</i>, keyboard navigation with the Shift key held down alters the selection and keeps the selection anchor fixed.</li> <li>The following &quot;extra&quot; <i>Text</i> bindings are switched off by default, but can be activated in <i>Ntext</i> by setting <b>::ntext::classicExtras</b> to 1: &lt;Control-a&gt;, &lt;Control-b&gt;, &lt;Control-d&gt;, &lt;Control-e&gt;, &lt;Control-f&gt;, &lt;Control-h&gt;, &lt;Control-i&gt;, &lt;Control-k&gt;, &lt;Control-n&gt;, &lt;Control-o&gt;, &lt;Control-p&gt;, &lt;Control-t&gt;, &lt;Control-space&gt;, &lt;Control-Shift-space&gt;.</li>
</ul> <h2>CONFIGURATION OPTIONS</h2>
<p><i>Ntext</i> provides alternatives to a number of behaviours of the classic <i>Text</i> binding tag. Where there is an option, the <i>Ntext</i> behaviour is switched on by default, except for display-line indentation which is discussed on a separate page at <i>ntextIndent</i>.</p>
<p>The behaviour of <i>Ntext</i> may be configured application-wide by setting the values of a number of namespace variables:</p>
<p><b>::ntext::classicAnchor</b></p>
<ul> <li><b>0</b> - (default value) selects <i>Ntext</i> behaviour, i.e. the anchor point is fixed</li> <li><b>1</b> - selects classic <i>Text</i> behaviour, i.e. the anchor point is variable</li>
</ul>
<p><b>::ntext::classicExtras</b></p>
<ul> <li><b>0</b> - (default value) selects <i>Ntext</i> behaviour, i.e. several &quot;extra&quot; <i>Text</i> bindings are de-activated</li> <li><b>1</b> - selects classic <i>Text</i> behaviour, i.e. the &quot;extra&quot; <i>Text</i> bindings are activated</li>
</ul>
<p><b>::ntext::classicMouseSelect</b></p>
<ul> <li><b>0</b> - (default value) selects <i>Ntext</i> behaviour, i.e. the anchor point for mouse selection operations is moved by keyboard navigation</li> <li><b>1</b> - selects classic <i>Text</i> behaviour</li>
</ul>
<p><b>::ntext::classicParagraphs</b></p>
<ul> <li><b>0</b> - (default value) on macOS Aqua, certain keyboard bindings are made to behave in the same way as the Mac application TextEdit. The bindings involve vertical scrolling of the screen and are &lt;?Shift-?Option-(Up|Down)&gt;.</li> <li><b>1</b> - on macOS Aqua, certain keyboard bindings are made to behave in the same way as for the Windows and X11 windowing systems and the classic <i>Text</i>, ignoring the conventions of Aqua. The bindings involve vertical scrolling of the screen and are &lt;?Shift-?Option-(Up|Down)&gt;.</li>
</ul>
<p><b>::ntext::classicSelection</b></p>
<ul> <li><b>0</b> - (default value on macOS Aqua) selects Mac-like behaviour, i.e. when a navigation keystroke cancels a selection, the insert mark first moves to the end of the selection determined by the navigation direction of the keystroke, and then the keystroke is applied.</li> <li><b>1</b> - (default value except on macOS Aqua) selects PC-like behaviour (the same as classic <i>Text</i>), i.e. when a navigation keystroke cancels a selection, the insert mark is not moved before the keystroke is applied.</li>
</ul>
<p><b>::ntext::overwrite</b></p>
<ul> <li><b>0</b> - (initial value) text typed at the keyboard is inserted into the widget</li> <li><b>1</b> - text typed at the keyboard overwrites text already in the widget</li> <li>The value is toggled by the <i>Insert</i> key.</li>
</ul>
<p><b>::ntext::useBlockCursor</b></p>
<ul> <li><b>0</b> - the block cursor will not be used. When the widget is in <i>overwrite</i> mode (see <b>::ntext::overwrite</b>), the ordinary cursor will change color instead.</li> <li><b>1</b> - the block cursor will be used when the widget is in <i>overwrite</i> mode (see <b>::ntext::overwrite</b>).</li> <li>The default value depends on the version of <b>Tk</b>. In versions of <b>Tk</b> earlier than <b>8.5.12</b>, the sizing of the block cursor had a bug, and <b>::ntext::useBlockCursor</b> defaults to <b>0</b>. From <b>8.5.12</b> onwards the bug is fixed, and <b>::ntext::useBlockCursor</b> defaults to <b>1</b>.</li>
</ul> <h2>INTERNALS</h2>
<p>In order to remain independent of the version of <b>Tk</b> (8.5 or 8.6), <b>ntext</b> defines its own virtual events. These new virtual events are used only in the <i>Ntext</i> binding tag, and therefore do not interfere with the real or virtual events used in other code.</p>
<p>These events include &lt;&lt;NtextCut&gt;&gt;, &lt;&lt;NtextCopy&gt;&gt;, &lt;&lt;NtextPaste&gt;&gt; which are used in place of &lt;&lt;Cut&gt;&gt;, &lt;&lt;Copy&gt;&gt;, &lt;&lt;Paste&gt;&gt; respectively.</p>
<p>The definition of the virtual event &lt;&lt;NtextCut&gt;&gt; (etc) is similar to that of &lt;&lt;Cut&gt;&gt; (etc) in <b>Tk</b> 8.6.</p> <h2>BUGS</h2>
<p>This version of <b>ntext</b> is intended to be compatible with all releases of <b>Tk</b> 8.5, 8.6, and 8.7, and with the branches <i>core-8-5-branch</i>, <i>core-8-6-branch</i>, and <i>trunk</i> in the source code repository for <b>Tk</b>. Any incompatibility with any of these versions, for any <b>Tk</b> windowing system, should be reported as a bug. Please report such in the category <i>ntext</i> of the <i>Tklib Trackers</i> [https://core.tcl-lang.org/tklib/reportlist].</p> <h2>EXAMPLE</h2>
<p>To use <i>Ntext</i> but keep classic <i>Text</i> 's variable-anchor feature:</p> <pre>package require ntext
text .t
set ::ntext::classicAnchor 1
bindtags .t {.t Ntext . all}
</pre> <h2>SEE ALSO</h2>
<p>bindtags, ntext, ntextIndent, text</p> <h2>KEYWORDS</h2>
<p>bindtags, text</p>
