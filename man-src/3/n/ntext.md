---
title: "ntext(3)"
name: "ntext"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ntext/"
description: "ntext – Alternative Bindings for the Text Widget"
---

<p>ntext – Alternative Bindings for the Text Widget</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5-</p><p>package require Tk 8.5-</p><p>package require ntext ?1.0?</p><p>::ntext::new_textCopy pathName</p><p>::ntext::new_textCut pathName</p><p>::ntext::new_textPaste pathName</p><p>::ntext::syncIndentColor pathName</p><p>::ntext::syncTabColor pathName</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The purpose of the <b>ntext</b> package is to make the text widget behave more like other text-editing applications. It makes the text widget more useful for implementing a text editor, and makes it behave in a way that will be more familiar to most users.</p>
<p>The package provides a binding tag named <i>Ntext</i> for use by text widgets in place of the default <i>Text</i> binding tag.</p>
<p>Package <b>ntext</b> 's functions and variables are contained entirely in the <b>::ntext</b> namespace; its other code is contained in the binding tag <i>Ntext</i>. <b>ntext</b> has no exports to the global or other namespaces, and no new widget commands. It uses modified copies of the <b>Tk</b> code, leaving the original code, and the <i>Text</i> binding tag, unchanged.</p>
<p>The differences between the <i>Ntext</i> binding tag and the default <i>Text</i> binding tag are in three categories:</p>
<ul> <li>Some <i>Text</i> bindings behave differently from most text-editing applications. <i>Ntext</i> gives these bindings more familiar behaviour. For details see <i>ntextBindings</i>.</li> <li>When a logical line with leading whitespace is word-wrapped onto more than one display line, the wrapped display lines begin further to the left than the first display line, which can make the text layout untidy and difficult to read. <i>Ntext</i> can indent the wrapped lines to match the leading whitespace of the first display line (this facility is switched off by default). For details see <i>ntextIndent</i>.</li> <li>When the user navigates or selects text, <b>Tcl/Tk</b> sometimes needs to detect word boundaries. <i>Ntext</i> provides improved rules for word boundary detection. For details see <i>ntextWordBreak</i>.</li>
</ul>
<p>The remainder of this page describes the basic use and configuration of all three aspects of <i>Ntext</i>. For more detailed information on the different facilities of <i>Ntext</i>, see the pages <i>ntextBindings</i>, <i>ntextIndent</i>, and <i>ntextWordBreak</i>.</p>
<p>See Section <b>EXAMPLE</b> for how to apply the <i>Ntext</i> binding tag in place of the <i>Text</i> binding tag.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::ntext::new_textCopy</b> <i>pathName</i></dt> 
<dd>Replacement for ::tk_textCopy.</dd> 
<dt><b>::ntext::new_textCut</b> <i>pathName</i></dt> 
<dd>Replacement for ::tk_textCut that also maintains <i>Ntext</i> indentation (see <i>ntextIndent</i>).</dd> 
<dt><b>::ntext::new_textPaste</b> <i>pathName</i></dt> 
<dd>Replacement for ::tk_textPaste that also maintains <i>Ntext</i> indentation (see <i>ntextIndent</i>).</dd> 
<dt><b>::ntext::syncIndentColor</b> <i>pathName</i></dt> 
<dd>Command to apply the current value of the variable <b>::ntext::indentColor</b> to existing lines in a text widget. This command is useful if a text widget has been created, text has been inserted in the widget, <i>and then</i> the value of <b>::ntext::indentColor</b> is changed (see <i>ntextIndent</i>).</dd> 
<dt><b>::ntext::syncTabColor</b> <i>pathName</i></dt> 
<dd>Command to apply the current values of the variables <b>::ntext::tabColor</b> and <b>::ntext::tabSelColor</b> to tab spaces in a text widget. This command is useful if a text widget has been created, text has been inserted in the widget, <i>and then</i> the value of <b>::ntext::tabColor</b> or <b>::ntext::tabSelColor</b> is changed.  </dd>
</dl> <h2>CONFIGURATION OPTIONS</h2>
<p><i>Ntext</i> provides alternatives to a number of behaviours of the classic <i>Text</i> binding tag. Where there is an option, the <i>Ntext</i> behaviour (except for display-line indentation) is switched on by default.</p>
<p>The behaviour of <i>Ntext</i> may be configured application-wide by setting the values of a number of namespace variables:</p>
<p><b>::ntext::classicAnchor</b></p>
<ul> <li><b>0</b> - (default value) selects <i>Ntext</i> behaviour, i.e. the anchor point is fixed</li> <li><b>1</b> - selects classic <i>Text</i> behaviour, i.e. the anchor point is variable</li> <li>For more information see <i>ntextBindings</i></li>
</ul>
<p><b>::ntext::classicExtras</b></p>
<ul> <li><b>0</b> - (default value) selects <i>Ntext</i> behaviour, i.e. several traditional <i>Text</i> bindings are de-activated</li> <li><b>1</b> - selects classic <i>Text</i> behaviour, i.e. all <i>Text</i> bindings are activated</li> <li>For more information see <i>ntextBindings</i></li>
</ul>
<p><b>::ntext::classicMouseSelect</b></p>
<ul> <li><b>0</b> - (default value) selects <i>Ntext</i> behaviour, i.e. the anchor point for mouse selection operations is moved by keyboard navigation</li> <li><b>1</b> - selects classic <i>Text</i> behaviour</li> <li>For more information see <i>ntextBindings</i></li>
</ul>
<p><b>::ntext::classicParagraphs</b></p>
<ul> <li><b>0</b> - (default value) on macOS Aqua, certain keyboard bindings are made to behave in the same way as the Mac application TextEdit. The bindings involve vertical scrolling of the screen and are &lt;?Shift-?Option-(Up|Down)&gt;.</li> <li><b>1</b> - on macOS Aqua, certain keyboard bindings are made to behave in the same way as classic <i>Text</i>, ignoring the conventions of Aqua. The bindings involve vertical scrolling of the screen and are &lt;?Shift-?Option-(Up|Down)&gt;.</li> <li>For more information see <i>ntextBindings</i></li>
</ul>
<p><b>::ntext::classicSelection</b></p>
<ul> <li><b>0</b> - (default value on macOS Aqua) selects Mac-like behaviour, i.e. when a navigation keystroke cancels a selection, the insert mark first moves to the end of the selection determined by the navigation direction of the keystroke, and then the keystroke is applied.</li> <li><b>1</b> - (default value except on macOS Aqua) selects PC-like behaviour (the same as classic <i>Text</i>), i.e. when a navigation keystroke cancels a selection, the insert mark is not moved before the keystroke is applied.</li> <li>For more information see <i>ntextBindings</i></li>
</ul>
<p><b>::ntext::classicWordBreak</b></p>
<ul> <li><b>0</b> - (default value) selects <i>Ntext</i> behaviour, i.e. platform-independent, two classes of word characters and one class of non-word characters.</li> <li><b>1</b> - selects classic <i>Text</i> behaviour, i.e. platform-dependent, one class of word characters and one class of non-word characters</li> <li>After changing this value, the matching patterns should be recalculated. See <i>ntextWordBreak</i> for details and advanced configuration options.</li>
</ul>
<p><b>::ntext::classicWrap</b></p>
<ul> <li><b>0</b> - selects <i>Ntext</i> behaviour, i.e. display lines of text widgets in <i>-wrap</i> <i>word</i> mode are indented to match the initial whitespace of the first display line of a logical line. If the widget already holds text when this value is set, a function call may be necessary. See <i>ntextIndent</i> for detailed instructions on the use of <i>Ntext</i> 's indentation.</li> <li><b>1</b> - (default value) selects classic <i>Text</i> behaviour, i.e. no indentation</li> <li>For more information see <i>ntextIndent</i></li>
</ul>
<p><b>::ntext::indentColor</b></p>
<ul> <li><b>{}</b> - if the value is the empty string, then the indent of wrapped display lines has the same color as the widget background.</li> <li><i>color</i> - a valid <b>Tk</b> color to use for the indent of wrapped display lines (default value <i>#d9d9d9</i>). <p>Coloring is implemented with the text widget tag option <i>-lmargincolor</i>, which is available from <b>Tk</b> 8.6.6 onwards. <i>Ntext</i> indent coloring has no effect in earlier versions of <b>Tk</b>.</p> <p>The value of <b>::ntext::indentColor</b> will often be set at startup. If the value is changed when text widgets already exist and contain text, those widgets can be updated by calling command <b>::ntext::syncIndentColor</b>.</p> </li> <li>For more information see <i>ntextIndent</i></li>
</ul>
<p><b>::ntext::overwrite</b></p>
<ul> <li><b>0</b> - (initial value) text typed at the keyboard is inserted into the widget</li> <li><b>1</b> - text typed at the keyboard overwrites text already in the widget</li> <li>The value is toggled by the <i>Insert</i> key (except on macOS Aqua where there is no such key).</li> <li>For more information see <i>ntextBindings</i></li>
</ul>
<p><b>::ntext::tabColor</b></p>
<ul> <li><b>{}</b> - if the value is the empty string, then the tab spaces have the same color as the widget background.</li> <li><i>color</i> - a valid <b>Tk</b> color to use for tab spaces (default value <i>#ffffaa</i>). <p>The value of <b>::ntext::tabColor</b> will often be set at startup. If the value is changed when text widgets already exist and contain text, those widgets can be updated by calling command <b>::ntext::syncTabColor</b>.</p> </li>
</ul>
<p><b>::ntext::tabSelColor</b></p>
<ul> <li><b>{}</b> - if the value is the empty string, then the color of tab spaces in the selection defaults to the same color as unselected tabs (see <b>::ntext::tabColor</b>), and <i>not</i> to the widget <i>-selectbackground</i> color.</li> <li><i>color</i> - a valid <b>Tk</b> color to use for tab spaces in the selection (default value <i>#418bd4</i>). <p>The value of <b>::ntext::tabSelColor</b> will often be set at startup. If the value is changed when text widgets already exist and contain text, those widgets can be updated by calling command <b>::ntext::syncTabColor</b>.</p> </li>
</ul>
<p><b>::ntext::useBlockCursor</b></p>
<ul> <li><b>0</b> - the block cursor will not be used. When the widget is in <i>overwrite</i> mode (see <b>::ntext::overwrite</b>), the ordinary cursor will change color instead.</li> <li><b>1</b> - the block cursor will be used when the widget is in <i>overwrite</i> mode (see <b>::ntext::overwrite</b>).</li> <li>The default value depends on the version of <b>Tk</b>. In versions of <b>Tk</b> earlier than <b>8.5.12</b>, the sizing of the block cursor had a bug, and <b>::ntext::useBlockCursor</b> defaults to <b>0</b>. From <b>8.5.12</b> onwards the bug is fixed, and <b>::ntext::useBlockCursor</b> defaults to <b>1</b>.</li> <li>For more information see <i>ntextBindings</i></li>
</ul> <h2>BUGS</h2>
<p>This version of <b>ntext</b> is intended to be compatible with all releases of <b>Tk</b> 8.5, 8.6, and 8.7, and with the branches <i>core-8-5-branch</i>, <i>core-8-6-branch</i>, and <i>trunk</i> in the source code repository for <b>Tk</b>. Any incompatibility with any of these versions, for any <b>Tk</b> windowing system, should be reported as a bug. Please report such in the category <i>ntext</i> of the <i>Tklib Trackers</i> [https://core.tcl-lang.org/tklib/reportlist].</p> <h2>EXAMPLE</h2>
<p>To create a text widget .t and use the <i>Ntext</i> bindings:</p> <pre>package require ntext
text .t
bindtags .t {.t Ntext . all}
</pre><p>See <b>bindtags</b> for more information.</p><h2>SEE ALSO</h2>
<p>bindtags, ntextBindings, ntextIndent, ntextWordBreak, re_syntax, regexp, text</p> <h2>KEYWORDS</h2>
<p>bindtags, re_syntax, regexp, text</p>
