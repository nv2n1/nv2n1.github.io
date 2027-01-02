---
title: "usual(3)"
name: "usual"
section: "3"
letter: "u"
url: "/docs/linux/man/3-usual/"
description: "usual – access default option-handling commands for a mega-widget component"
---

<p>usual – access default option-handling commands <br/> for a mega-widget component</p> <h2>SYNOPSIS</h2>
<p>usual ?tag? ?commands?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>usual</b> command is used outside of an <b>[incr Tcl]</b> class definition to define the usual set of option-handling commands for a component widget. Option-handling commands are used when a component is registered with the <b>Archetype</b> base class via the &quot;<b>itk_component add</b>&quot; method. They specify how the component's configuration options should be integrated into the composite option list for the mega-widget. Options can be kept, renamed, or ignored, as described in the <b>Archetype</b> man page.</p>
<p>It is tedious to include the same declarations again and again whenever components are added. The <b>usual</b> command allows a standard code fragment to be registered for each widget class, which is used by default to handle the options. All of the standard Tk widgets have <b>usual</b> declarations defined in the <b>[incr Tk]</b> library. Similar <b>usual</b> declarations should be created whenever a new mega-widget class is conceived. Only the most-generic options should be included in the <b>usual</b> declaration.</p>
<p>The <i>tag</i> name is usually the name of a widget class, which starts with a capital letter; however, any string registered here can be used later with the <b>usual</b> command described on the <b>Archetype</b> man page.</p>
<p>If the <i>commands</i> argument is specified, it is associated with the <i>tag</i> string, and can be accessed later via <b>itk_component add</b>.</p>
<p>If only the <i>tag</i> argument is specified, this command looks for an existing <i>tag</i> name and returns the commands associated with it. If there are no commands associated with <i>tag</i>, this command returns the null string.</p>
<p>If no arguments are specified, this command returns a list of all <i>tag</i> names previously registered.</p>
 <h2>EXAMPLE</h2>
<p>Following is the <b>usual</b> declaration for the standard Tk button widget:</p> <pre>itk::usual Button {
    keep -background -cursor -foreground -font
    keep -activebackground -activeforeground -disabledforeground
    keep -highlightcolor -highlightthickness
    rename -highlightbackground -background background Background
}</pre><p>Only the options that would be common to all buttons in a single mega-widget are kept or renamed. Options like &quot;-text&quot; that would be unique to a particular button are ignored.</p> <h2>KEYWORDS</h2>
<p>itk, Archetype, component, mega-widget</p>
