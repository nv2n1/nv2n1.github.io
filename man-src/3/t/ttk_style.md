---
title: "ttk_style(3)"
name: "ttk_style"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttk_style/"
description: "ttk::style – Manipulate style database"
---

<p>ttk::style – Manipulate style database</p> <h2>SYNOPSIS</h2>
<p>ttk::style option ?args?</p><pre><code></code></pre><h2>NOTES</h2>
<p>See also the Tcl'2004 conference presentation, available at https://tktable.sourceforge.net/tile/tile-tcl2004.pdf</p> <h2>DEFINITIONS</h2>
<p>Each widget is assigned a <i>style</i>, which specifies the set of elements making up the widget and how they are arranged, along with dynamic and default settings for element options. By default, the style name is the same as the widget's class; this may be overridden by the <b>-style</b> option.</p>
<p>A <i>theme</i> is a collection of elements and styles which controls the overall look and feel of an application.</p> <h2>DESCRIPTION</h2>
<p>The <b>ttk::style</b> command takes the following arguments:</p>
<dl> 
<dt><b>ttk::style configure </b><i>style</i> ?<i>-option</i> ?<i>value option value...</i>? ?</dt> 
<dd>Sets the default value of the specified option(s) in <i>style</i>.</dd> 
<dt><b>ttk::style element</b> <i>args</i></dt> 

</dl> <dl> 
<dt><b>ttk::style element create</b> <i>elementName</i> <i>type</i> ?<i>args...</i>?</dt> 
<dd>Creates a new element in the current theme of type <i>type</i>. The only cross-platform built-in element type is <i>image</i> (see <b>ttk_image</b>(3tk)) but themes may define other element types (see <b>Ttk_RegisterElementFactory</b>). On suitable versions of Windows an element factory is registered to create Windows theme elements (see <b>ttk_vsapi</b>(3tk)).</dd> 
<dt><b>ttk::style element names</b></dt> 
<dd>Returns the list of elements defined in the current theme.</dd> 
<dt><b>ttk::style element options </b><i>element</i></dt> 
<dd>Returns the list of <i>element</i>'s options.</dd>
</dl> <dl> 
<dt><b>ttk::style layout </b><i>style</i> ?<i>layoutSpec</i>?</dt> 
<dd>Define the widget layout for style <i>style</i>. See <b>LAYOUTS</b> below for the format of <i>layoutSpec</i>. If <i>layoutSpec</i> is omitted, return the layout specification for style <i>style</i>.</dd> 
<dt><b>ttk::style lookup </b><i>style</i> <i>-option </i>?<i>state </i>?<i>default</i>??</dt> 
<dd>Returns the value specified for <i>-option</i> in style <i>style</i> in state <i>state</i>, using the standard lookup rules for element options. <i>state</i> is a list of state names; if omitted, it defaults to all bits off (the “normal” state). If the <i>default</i> argument is present, it is used as a fallback value in case no specification for <i>-option</i> is found.</dd> 
<dt><b>ttk::style map </b><i>style</i> ?<i>-option</i><b> { </b><i>statespec value...</i><b> }</b>?</dt> 
<dd>Sets dynamic values of the specified option(s) in <i>style</i>. Each <i>statespec / value</i> pair is examined in order; the value corresponding to the first matching <i>statespec</i> is used.</dd> 
<dt><b>ttk::style theme</b> <i>args</i></dt> 

</dl> <dl> 
<dt><b>ttk::style theme create</b> <i>themeName</i> ?<b>-parent </b><i>basedon</i>? ?<b>-settings </b><i>script...</i> ?</dt> 
<dd>Creates a new theme. It is an error if <i>themeName</i> already exists. If <b>-parent</b> is specified, the new theme will inherit styles, elements, and layouts from the parent theme <i>basedon</i>. If <b>-settings</b> is present, <i>script</i> is evaluated in the context of the new theme as per <b>ttk::style theme settings</b>.</dd> 
<dt><b>ttk::style theme names</b></dt> 
<dd>Returns a list of all known themes.</dd> 
<dt><b>ttk::style theme settings </b><i>themeName</i> <i>script</i></dt> 
<dd>Temporarily sets the current theme to <i>themeName</i>, evaluate <i>script</i>, then restore the previous theme. Typically <i>script</i> simply defines styles and elements, though arbitrary Tcl code may appear.</dd> 
<dt><b>ttk::style theme use</b> ?<i>themeName</i>?</dt> 
<dd>Without an argument the result is the name of the current theme. Otherwise this command sets the current theme to <i>themeName</i>, and refreshes all widgets.</dd>
</dl> <h2>LAYOUTS</h2>
<p>A <i>layout</i> specifies a list of elements, each followed by one or more options specifying how to arrange the element. The layout mechanism uses a simplified version of the <b>pack</b> geometry manager: given an initial cavity, each element is allocated a parcel. Then the parcel actually used by the element is adjusted within the allocated parcel. Valid options are:</p>
<dl> 
<dt><b>-children { </b><i>sublayout...</i><b> }</b></dt> 
<dd>Specifies a list of elements to place inside the element.</dd> 
<dt><b>-expand</b> <i>boolean</i></dt> 
<dd>Specifies whether the allocated parcel is the entire cavity. If so, simultaneous specification of <b>-side</b> is ignored. Defaults to 0.</dd> 
<dt><b>-side </b><i>side</i></dt> 
<dd>Specifies which side of the cavity to place the element; one of <b>left</b>, <b>right</b>, <b>top</b>, or <b>bottom</b>. For instance, <b>-side top</b> allocates the parcel along the top of the cavity having width and height respectively the width of the cavity and the height of the element. If omitted, the allocated parcel is the entire cavity (same effect as <b>-expand</b> 1).</dd> 
<dt><b>-sticky</b> <b>[</b><i>nswe</i><b>]</b></dt> 
<dd>Specifies the actual parcel position and size inside the allocated parcel. If specified as an empty string then the actual parcel is centered in the allocated parcel. Default is <b>nswe</b>.</dd>
</dl>
<p>For example:</p> <pre>ttk::style layout Horizontal.TScrollbar {
    Scrollbar.trough -children {
        Scrollbar.leftarrow -side left
        Scrollbar.rightarrow -side right
        Horizontal.Scrollbar.thumb -side left -sticky ew
    }
}</pre> <h2>SEE ALSO</h2>
<p>ttk::intro(3tk), ttk::widget(3tk), photo(3tk), ttk_image(3tk)</p> <h2>KEYWORDS</h2>
<p>style, theme, appearance</p>
