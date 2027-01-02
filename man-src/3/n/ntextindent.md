---
title: "ntextIndent(3)"
name: "ntextindent"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ntextindent/"
description: "ntextIndent – ntext Indentation for the Text Widget"
---

<p>ntextIndent – ntext Indentation for the Text Widget</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5-</p><p>package require Tk 8.5-</p><p>package require ntext ?1.0?</p><p>::ntext::new_textCopy pathName</p><p>::ntext::new_textCut pathName</p><p>::ntext::new_textPaste pathName</p><p>::ntext::syncIndentColor pathName</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>ntext</b> package provides a binding tag named <i>Ntext</i> for use by text widgets in place of the default <i>Text</i> binding tag.</p>
<p>Tk's text widget may be configured to wrap lines of text that are longer than the width of the text area, a feature that is familiar from text editors and word processors. A complete line of text (delimited by newlines, or by the beginning or end of the document) is called a &quot;logical line&quot;. When a logical line is wrapped onto more than one line of the display area, these fragments of the logical line are called &quot;display lines&quot;.</p>
<p>If a logical line begins with whitespace, then wrapped display lines begin further to the left than the first display line, which can make the text layout untidy and difficult to read. The <i>Ntext</i> binding tag provides facilities so that a text widget in <i>-wrap</i> <i>word</i> mode will automatically indent display lines (other than the first) to match the initial whitespace of the first display line.</p>
<p>This indentation is available to text widgets only in <i>-wrap</i> <i>word</i> mode.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::ntext::new_textCopy</b> <i>pathName</i></dt> 
<dd>Replacement for ::tk_textCopy.</dd> 
<dt><b>::ntext::new_textCut</b> <i>pathName</i></dt> 
<dd>Replacement for ::tk_textCut that also maintains <i>Ntext</i> indentation.</dd> 
<dt><b>::ntext::new_textPaste</b> <i>pathName</i></dt> 
<dd>Replacement for ::tk_textPaste that also maintains <i>Ntext</i> indentation.</dd> 
<dt><b>::ntext::syncIndentColor</b> <i>pathName</i></dt> 
<dd>Command to apply the current value of the variable <b>::ntext::indentColor</b> to existing lines in a text widget. This command is useful if a text widget has been created, text has been inserted in the widget, <i>and then</i> the value of <b>::ntext::indentColor</b> is changed.</dd>
</dl> <h2>CONFIGURATION OPTIONS</h2>
<p>The behavior of <i>Ntext</i> may be configured application-wide by setting the values of a number of namespace variables:</p>
<p><b>::ntext::classicWrap</b></p>
<ul> <li><b>0</b> - selects <i>Ntext</i> behaviour, i.e. display lines are indented to match the initial whitespace of the first display line of a logical line. <p>No other action is required if this option, and the text widget's <i>-wrap</i> option, are set before any text is entered in the widget, and if text is entered and edited only by the mouse and keyboard. If, instead, text is manipulated by the script, or if the text widget's <i>-wrap</i> option or the value of <b>::ntext::classicWrap</b> are changed while the widget holds text, then calls to <i>ntext</i> functions are needed to alter the indentation. See the section <b>INDENTING DISPLAY LINES</b> for detailed instructions.</p> </li> <li><b>1</b> - (default value) selects classic <i>Text</i> behaviour, i.e. no indentation.</li>
</ul>
<p><b>::ntext::indentColor</b></p>
<ul> <li><b>{}</b> - if the value is the empty string, then the indent of wrapped display lines has the same color as the widget background.</li> <li><i>color</i> - a valid Tk color to use for the indent of wrapped display lines (default value <i>#d9d9d9</i>). <p>Coloring is implemented with the text widget tag option <i>-lmargincolor</i>, which is available from <b>Tk</b> 8.6.6 onwards. <i>Ntext</i> indent coloring has no effect in earlier versions of <b>Tk</b>.</p> <p>The value of <b>::ntext::indentColor</b> will often be set at startup. If the value is changed when text widgets already exist and contain text, those widgets can be updated by calling command <b>::ntext::syncIndentColor</b>.</p> </li>
</ul>
<p><i>Advanced Use</i></p>
<p><b>::ntext::newWrapRegexp</b></p>
<dl> 
<dt>•</dt> 
<dd>the value is a regexp pattern that determines the character of a logical line to which display lines other than the first will be aligned. The default value, <b>[^[:space:]]</b>, ensures alignment with the first non-whitespace character.</dd>
</dl> <h2>INDENTING DISPLAY LINES</h2>
<p>To use <i>Ntext</i> 's display line indentation:</p>
<dl> 
<dt>[1]</dt> 
<dd>Set the variable <b>::ntext::classicWrap</b> to <b>0</b> (default value is <b>1</b>). This enables bindings that will preserve indentation whenever the user modifies the widget contents using the keyboard and mouse. If the widget already holds text, call <b>::ntext::wrapIndent</b> to initialise indentation. <p>Further instructions apply if the program changes the widget's contents, wrap configuration, or indent configuration.</p> </dd> 
<dt>[2]</dt> 
<dd>The program can change the text contents, e.g. by the .text insert command. Such a change does not trigger a window binding, so the program should explicitly call function <b>::ntext::wrapIndent</b> after inserting text.</dd> 
<dt>[3]</dt> 
<dd>Auto-indentation occurs only if the widget is in <i>-wrap</i> <i>word</i> mode. If the program changes to or from <i>-wrap</i> <i>word</i> when the widget is not empty, it should call <b>::ntext::wrapIndent</b> to format the widget's text.</dd> 
<dt>[4]</dt> 
<dd>If indentation is used, and then switched off by setting <b>::ntext::classicWrap</b> to <b>1</b>, call <b>::ntext::wrapIndent</b> to remove indentation.</dd>
</dl> <h2>FUNCTIONS</h2>
<p><b>::ntext::wrapIndent</b> <i>textWidget</i> ?index1? ?index2?</p>
<dl> 
<dt>•</dt> 
<dd>Adjust the indentation of a text widget. Different cases are discussed below.</dd>
</dl>
<p><b>::ntext::wrapIndent</b> <i>textWidget</i></p>
<dl> 
<dt>•</dt> 
<dd>Adjust the indentation of all the text in text widget <i>textWidget</i>.</dd>
</dl>
<p><b>::ntext::wrapIndent</b> <i>textWidget</i> <i>index1</i></p>
<dl> 
<dt>•</dt> 
<dd>Adjust the indentation of a single logical line of a text widget - the line of <i>textWidget</i> that contains the index <i>index1</i>.</dd>
</dl>
<p><b>::ntext::wrapIndent</b> <i>textWidget</i> <i>index1</i> <i>index2</i></p>
<dl> 
<dt>•</dt> 
<dd>Adjust the indentation of a range of logical lines of a text widget - the lines of <i>textWidget</i> that contain indices <i>index1</i> to <i>index2</i>.</dd>
</dl>
<p><i>Usage</i></p>
<ul> <li><b>::ntext::wrapIndent</b> should be called only if the script changes the widget's contents or display properties. If the contents of the widget have been modified by the keyboard or mouse, it is not necessary for the script to call <b>::ntext::wrapIndent</b> because the appropriate calls are made automatically by the <i>Ntext</i> bindings.</li> <li>The script should normally call <b>::ntext::wrapIndent</b> if, for example, the script changes one of the following when the widget is not empty: the value of <b>::ntext::classicWrap</b>, or the widget's <i>-wrap</i> status, or the widget's tab spacing, or the font size, or the widget's contents.</li> <li>A call of the form <b>::ntext::wrapIndent</b> <i>textWidget</i> will always suffice, but if changes are needed only to certain lines, it is more efficient to specify those lines with the optional arguments ?index1?, ?index2?.</li> <li>If the widget is in <i>-word</i> <i>wrap</i> mode, and if <b>::ntext::classicWrap</b> is set to <b>0</b>, <b>::ntext::wrapIndent</b> will apply indentation to the logical lines within the range specified by the function's arguments.</li> <li>In other cases, i.e. if the widget is in <i>-word</i> <i>char</i> or <i>-word</i> <i>none</i> mode, or if <b>::ntext::classicWrap</b> is set to <b>1</b>, <b>::ntext::wrapIndent</b> will remove the indentation of the logical lines within the range specified by the function's arguments.</li>
</ul> <h2>BUGS</h2>
<p>This version of <b>ntext</b> is intended to be compatible with all releases of <b>Tk</b> 8.5, 8.6, and 8.7, and with the branches <i>core-8-5-branch</i>, <i>core-8-6-branch</i>, and <i>trunk</i> in the source code repository for <b>Tk</b>. Any incompatibility with any of these versions, for any <b>Tk</b> windowing system, should be reported as a bug. Please report such in the category <i>ntext</i> of the <i>Tklib Trackers</i> [https://core.tcl-lang.org/tklib/reportlist].</p> <h2>EXAMPLES</h2>
<p>To switch on <i>Ntext</i> 's indentation and use it in widget .t, using the default indent color <i>#d9d9d9</i>:</p> <pre>package require ntext
set ::ntext::classicWrap 0
text .t -wrap word
bindtags .t {.t Ntext . all}
</pre><p>To switch on <i>Ntext</i> 's indentation and use it in widget .t, without colored indents:</p><pre>package require ntext
set ::ntext::classicWrap 0
set ::ntext::indentColor {}
text .t -wrap word
bindtags .t {.t Ntext . all}
</pre><p>To switch on <i>Ntext</i> 's indentation and use it in widget .t, coloring the indents black:</p><pre>package require ntext
set ::ntext::classicWrap 0
set ::ntext::indentColor black
text .t -wrap word
bindtags .t {.t Ntext . all}
</pre><p>To decide later to switch off <i>Ntext</i> 's indentation:</p><pre>set ::ntext::classicWrap 1
::ntext::wrapIndent .t
</pre><p>To decide later to switch <i>Ntext</i> 's indentation back on:</p><pre>set ::ntext::classicWrap 0
::ntext::wrapIndent .t 1.0 end
</pre><p>To inject some text into the widget:</p><pre>set foo [.t index end]
.t insert end {This line was added by the script, not the keyboard!}
::ntext::wrapIndent .t $foo end
</pre><p>To change the indentation color when a widget .t already holds text:</p><pre>set ::ntext::indentColor black
::ntext::syncIndentColor .t
</pre><p>To switch to <i>-wrap</i> <i>char</i> mode:</p><pre>.t configure -wrap char
::ntext::wrapIndent .t
</pre> <h2>SEE ALSO</h2>
<p>bindtags, ntext, re_syntax, regexp, text</p> <h2>KEYWORDS</h2>
<p>bindtags, re_syntax, regexp, text</p>
