---
title: "Widget(3)"
name: "widget"
section: "3"
letter: "w"
url: "/docs/linux/man/3-widget/"
description: "Widget – base class for mega-widgets within a frame"
---

<p>Widget – base class for mega-widgets within a frame</p> <h2>INHERITANCE</h2>
<p>itk::Archetype &lt;- itk::Widget</p> <h2>STANDARD OPTIONS</h2>
<pre><b>background</b>	<b>cursor</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p>

 <h2>DESCRIPTION</h2>
<p>The <b>Widget</b> class inherits everything from the <b>Archetype</b> class, and adds a Tk frame called the &quot;hull&quot; component to represent the body of the mega-widget. The window class name for the hull is set to the most-specific class name for the mega-widget. The protected variable <b>itk_interior</b> contains the window path name for the &quot;hull&quot; component. Derived classes specialize this widget by packing other widget components into the hull.</p>
<p>Since the hull for the <b>Widget</b> class is implemented with a Tk frame, mega-widgets in the <b>Widget</b> class can be packed into other frames and toplevels.</p>
 <h2>COMPONENTS</h2>
<pre>Name:	<b>hull</b>
Class:	<b>Frame</b></pre>
<dl> 
 
<dd>The &quot;hull&quot; component acts as the body for the entire mega-widget. Other components are packed into the hull to further specialize the widget.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>The following example implements a simple <b>TextDisplay</b> mega-widget. It creates a read-only display of text with a text widget and a scrollbar.</p> <pre>option add *TextDisplay.wrap none widgetDefault
option add *TextDisplay.textBackground ivory widgetDefault
option add *TextDisplay.width 40 widgetDefault
option add *TextDisplay.height 10 widgetDefault
itcl::class TextDisplay {
    inherit itk::Widget
    constructor {args} {
        itk_component add text {
            text $itk_interior.info -state disabled                 -yscrollcommand [code $itk_interior.sbar set]
        } {
            usual
            keep -tabs -wrap -width -height
            rename -background -textbackground textBackground Background
        }
        pack $itk_component(text) -side left -expand yes -fill both
        itk_component add scrollbar {
            scrollbar $itk_interior.sbar                 -command [code $itk_interior.info yview]
        }
        pack $itk_component(scrollbar) -side right -fill y
        eval itk_initialize $args
    }
    public method display {info}
    public method append {info}
}
itcl::body TextDisplay::display {info} {
    $itk_component(text) configure -state normal
    $itk_component(text) delete 1.0 end
    $itk_component(text) insert 1.0 $info
    $itk_component(text) configure -state disabled
}
itcl::body TextDisplay::append {info} {
    $itk_component(text) configure -state normal
    $itk_component(text) insert end $info
    $itk_component(text) configure -state disabled
}
itk::usual TextDisplay {
    keep -background -cursor -foreground -font
    keep -activebackground -activerelief
    keep -highlightcolor -highlightthickness
    keep -insertbackground -insertborderwidth -insertwidth
    keep -insertontime -insertofftime
    keep -selectbackground -selectborderwidth -selectforeground
    keep -textbackground -troughcolor
}
#
# EXAMPLE:  Display the /etc/passwd file
#
TextDisplay .file -background red
pack .file
.file display [exec cat /etc/passwd]</pre>  <h2>KEYWORDS</h2>
<p>itk, Archetype, Widget, mega-widget</p>
