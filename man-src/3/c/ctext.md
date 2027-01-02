---
title: "ctext(3)"
name: "ctext"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ctext/"
description: "ctext – Ctext a text widget with highlighting support"
---

<p>ctext – Ctext a text widget with highlighting support</p> <h2>SYNOPSIS</h2>
<p>package require Tk</p><p>package require ctext ?3.3?</p><p>ctext pathName ?options?</p><p>::ctext::addHighlightClass pathName class color keywordlist</p><p>::ctext::addHighlightClassWithOnlyCharStart pathName class color char</p><p>::ctext::addHighlightClassForSpecialChars pathName class color charstring</p><p>::ctext::addHighlightClassForRegexp pathName class color pattern</p><p>::ctext::clearHighlightClasses pathName</p><p>::ctext::getHighlightClasses pathName</p><p>::ctext::deleteHighlightClass pathName class</p><p>::ctext::enableComments enable</p><p>::ctext::disableComments enable</p><p>pathName highlight startIndex endIndex</p><p>pathName fastdelete index1 ?index2?</p><p>pathName fastinsert</p><p>pathName copy</p><p>pathName cut</p><p>pathName paste</p><p>pathName append</p><p>pathName configure option value ?...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>ctext</b> package provides the ctext widget which is an enhanced text widget with support for configurable syntax highlighting and some extra commands.</p>
<p>Ctext overloads the text widget and provides new commands, named <b>highlight</b>, <b>copy</b>, <b>paste</b>,<b>cut</b>, <b>append</b>, and <b>edit</b>. It also provides several commands that allow you to define classes. Each class corresponds to a tag in the widget.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>ctext</b> <i>pathName</i> ?<i>options</i>?</dt> 
<dd>Creates and configures a ctext widget.</dd>
</dl> <h2>HIGHLIGHTING</h2>
<p>Highlighting is controlled with text widget tags, that are called highlight classes. The <i>class</i> is a tag name and can be configured like any text widget tag. Four types of highlight classes are supported. All highlight classes are automatically used by the <b>highlight</b> method of the widget.</p>
<dl> 
<dt><b>::ctext::addHighlightClass</b> <i>pathName</i> <i>class</i> <i>color</i> <i>keywordlist</i></dt> 
<dd>Add a highlighting class <i>class</i> to the ctext widget <i>pathName</i>. The highlighting will be done with the color <i>color</i>. All words in the <i>keywordlist</i> will be highlighted.</dd>
</dl> <pre>	# highlight some tcl keywords
	::ctext::addHighlightClass .t tclkeywords red [list set info interp uplevel upvar]
</pre> <dl> 
<dt><b>::ctext::addHighlightClassWithOnlyCharStart</b> <i>pathName</i> <i>class</i> <i>color</i> <i>char</i></dt> 
<dd>Add a highlighting class <i>class</i> to the ctext widget <i>pathName</i>. The highlighting will be done with the color <i>color</i>. All words starting with <i>char</i> will be highlighted.</dd>
</dl> <pre>	::ctext::addHighlightClassWithOnlyCharStart .t vars blue \$
</pre> <dl> 
<dt><b>::ctext::addHighlightClassForSpecialChars</b> <i>pathName</i> <i>class</i> <i>color</i> <i>charstring</i></dt> 
<dd>Add a highlighting class <i>class</i> to the ctext widget <i>pathName</i>. The highlighting will be done with the color <i>color</i>. All chars in <i>charstring</i> will be highlighted.</dd> 
<dt><b>::ctext::addHighlightClassForRegexp</b> <i>pathName</i> <i>class</i> <i>color</i> <i>pattern</i></dt> 
<dd>Add a highlighting class <i>class</i> to the ctext widget <i>pathName</i>. The highlighting will be done with the color <i>color</i>. All text parts matching the regexp <i>pattern</i> will be highlighted.</dd> 
<dt><b>::ctext::clearHighlightClasses</b> <i>pathName</i></dt> 
<dd>Remove all highlight classes from the widget <i>pathName</i>.</dd> 
<dt><b>::ctext::getHighlightClasses</b> <i>pathName</i></dt> 
<dd>List all highlight classes for the widget <i>pathName</i>.</dd> 
<dt><b>::ctext::deleteHighlightClass</b> <i>pathName</i> <i>class</i></dt> 
<dd>Delete the highlight class <i>class</i> from the widget <i>pathName</i></dd> 
<dt><b>::ctext::enableComments</b> <i>enable</i></dt> 
<dd>Enable C comment highlighting. The <i>class</i> for c-style comments is <b>_cComment</b>. The C comment highlighting is disabled by default.</dd> 
<dt><b>::ctext::disableComments</b> <i>enable</i></dt> 
<dd>Disable C comment highlighting.</dd>
</dl> <h2>WIDGET COMMANDS</h2>
<p>Each ctext widget created with the above command supports the following commands and options in addition to the standard text widget commands and options.</p>
<dl> 
<dt><i>pathName</i> <b>highlight</b> <i>startIndex</i> <i>endIndex</i></dt> 
<dd>Highlight the text between <i>startIndex</i> and <i>endIndex</i>.</dd> 
<dt><i>pathName</i> <b>fastdelete</b> <i>index1</i> ?<i>index2</i>?</dt> 
<dd>Delete text range without updating the highlighting. Arguments are identical to the <i>pathName</i> <b>delete</b> command inherited from the standard text widget.</dd> 
<dt><i>pathName</i> <b>fastinsert</b></dt> 
<dd>Insert text without updating the highlighting. Arguments are identical to the <i>pathName</i> <b>insert</b> command inherited from the standard text widget.</dd> 
<dt><i>pathName</i> <b>copy</b></dt> 
<dd>Call <b>tk_textCopy</b> for the ctext instance.</dd> 
<dt><i>pathName</i> <b>cut</b></dt> 
<dd>Call <b>tk_textCut</b> for the ctext instance.</dd> 
<dt><i>pathName</i> <b>paste</b></dt> 
<dd>Call <b>tk_textPaste</b> for the ctext instance.</dd> 
<dt><i>pathName</i> <b>append</b></dt> 
<dd>Append the current selection to the clipboard.</dd> 
<dt><i>pathName</i> <b>configure</b> <i>option</i> <i>value</i> ?...?</dt> 
<dd>Set the options for the ctext widget. Each option name must be followed the new value.</dd>
</dl> <h2>WIDGET OPTIONS</h2>
<pre>Command-Line Switch:	<b>-linemap</b>
Database Name:	<b></b>
Database Class:	<b></b>
</pre>
<dl> 
 
<dd>Creates (-linemap 1) or deletes (-linemap 0) a line number list on the left of the widget. The default is to have a linemap displayed.</dd>
</dl>

<pre>Command-Line Switch:	<b>-linemapfg</b>
Database Name:	<b></b>
Database Class:	<b></b>
</pre>
<dl> 
 
<dd>Changes the foreground of the linemap. The default is the same color as the main text widget.</dd>
</dl>

<pre>Command-Line Switch:	<b>-linemapbg</b>
Database Name:	<b></b>
Database Class:	<b></b>
</pre>
<dl> 
 
<dd>Changes the background of the linemap. The default is the same color as the main text widget.</dd>
</dl>

<pre>Command-Line Switch:	<b>-linemap_select_fg</b>
Database Name:	<b></b>
Database Class:	<b></b>
</pre>
<dl> 
 
<dd>Changes the selected line foreground. The default is black.</dd>
</dl>

<pre>Command-Line Switch:	<b>-linemap_select_bg</b>
Database Name:	<b></b>
Database Class:	<b></b>
</pre>
<dl> 
 
<dd>Changes the selected line background. The default is yellow.</dd>
</dl>

<pre>Command-Line Switch:	<b>-linemap_mark_command</b>
Database Name:	<b></b>
Database Class:	<b></b>
</pre>
<dl> 
 
<dd>Calls a procedure or command with the <i>pathName</i> of the ctext window, the <i>type</i> which is either <b>marked</b> or <b>unmarked</b>, and finally the line number selected. The proc prototype is:</dd>
</dl> <pre>proc linemark_cmd {win type line}.
</pre> <dl> 
 
<dd>See also ctext_test_interactive.tcl</dd>
</dl>

<pre>Command-Line Switch:	<b>-highlight</b>
Database Name:	<b></b>
Database Class:	<b></b>
</pre>
<dl> 
 
<dd>Takes a boolean value which defines whether or not to highlight text which is inserted or deleted. The default is 1.</dd>
</dl>

<pre>Command-Line Switch:	<b>-linemap_markable</b>
Database Name:	<b></b>
Database Class:	<b></b>
</pre>
<dl> 
 
<dd>Takes a boolean value which specifies whether or not lines in the linemap are markable with the mouse. The default is 1.</dd>
</dl> <h2>EXAMPLE</h2> <pre>	package require Tk
	package require ctext
	proc main {} {
	pack [frame .f] -fill both -expand 1
	pack [scrollbar .f.s -command {.f.t yview}] -side right -fill y
	pack [ctext .f.t -bg black -fg white -insertbackground yellow  -yscrollcommand {.f.s set}] -fill both -expand 1
	ctext::addHighlightClass .f.t widgets purple  [list ctext button label text frame toplevel  scrollbar checkbutton canvas listbox menu menubar menubutton  radiobutton scale entry message tk_chooseDir tk_getSaveFile  tk_getOpenFile tk_chooseColor tk_optionMenu]
	ctext::addHighlightClass .f.t flags orange  [list -text -command -yscrollcommand  -xscrollcommand -background -foreground -fg -bg  -highlightbackground -y -x -highlightcolor -relief -width  -height -wrap -font -fill -side -outline -style -insertwidth  -textvariable -activebackground -activeforeground -insertbackground  -anchor -orient -troughcolor -nonewline -expand -type -message  -title -offset -in -after -yscroll -xscroll -forward -regexp -count  -exact -padx -ipadx -filetypes -all -from -to -label -value -variable  -regexp -backwards -forwards -bd -pady -ipady -state -row -column  -cursor -highlightcolors -linemap -menu -tearoff -displayof -cursor  -underline -tags -tag]
	ctext::addHighlightClass .f.t stackControl red  {proc uplevel namespace while for foreach if else}
	ctext::addHighlightClassWithOnlyCharStart .f.t vars mediumspringgreen &quot;\$&quot;
	ctext::addHighlightClass .f.t variable_funcs gold {set global variable unset}
	ctext::addHighlightClassForSpecialChars .f.t brackets green {[]{}}
	ctext::addHighlightClassForRegexp .f.t paths lightblue {\.[a-zA-Z0-9\_\-]+}
	ctext::addHighlightClassForRegexp .f.t comments khaki {#[^\n\r]*}
	.f.t fastinsert end [info body main]
	pack [frame .f1] -fill x
	.f.t highlight 1.0 end
	pack [button .f1.exit -text Exit -command exit] -side left
	pack [entry .e] -side bottom -fill x
	.e insert end &quot;ctext::deleteHighlightClass .f.t &quot;
	bind .e &lt;Return&gt; {eval [.e get]}
	}
	main
</pre> <p>Further examples are in the source package for ctext.</p> <h2>THANKS</h2>
<p>Kevin Kenny, Neil Madden, Jeffrey Hobbs, Richard Suchenwirth, Johan Bengtsson, Mac Cody, Günther, Andreas Sievers, and Michael Schlenker.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>ctext</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>SEE ALSO</h2>
<p>re_syntax, text</p> <h2>KEYWORDS</h2>
<p>syntax highlighting, text, widget</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) George Peter Staplin &lt;GeorgePS@XMission.com&gt;
</pre>
