---
title: "Tk::palette(3)"
name: "tk-palette"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-palette/"
description: "Tk::palette – Modify the Tk color palette"
---

<p>Tk::palette – Modify the Tk color palette</p> <h2>SYNOPSIS</h2>
<pre><code>$widget-&gt;setPalette(background)
$widget-&gt;setPalette(name=&gt;value?,name=&gt;value ...?)</code></pre><p>$widget-&gt;bisque</p><h2>DESCRIPTION</h2>
<p>The <b>setPalette</b> method changes the color scheme for Tk. It does this by modifying the colors of existing widgets and by changing the option database so that future widgets will use the new color scheme. If <b>setPalette</b> is invoked with a single argument, the argument is the name of a color to use as the normal background color; <b>setPalette</b> will compute a complete color palette from this background color. Alternatively, the arguments to <b>setPalette</b> may consist of any number of <i>name</i>-<i>value</i> pairs, where the first argument of the pair is the name of an option in the Tk option database and the second argument is the new value to use for that option. The following database names are currently supported:</p>

<pre> activeBackground       foreground      selectColor
 activeForeground       highlightBackground     selectBackground
 background     highlightColor  selectForeground
 disabledForeground     insertBackground        troughColor
</pre>
<p><b>setPalette</b> tries to compute reasonable defaults for any options that you don't specify. You can specify options other than the above ones and Tk will change those options on widgets as well. This feature may be useful if you are using custom widgets with additional color options.</p>
<p>Once it has computed the new value to use for each of the color options, <b>setPalette</b> scans the widget hierarchy to modify the options of all existing widgets. For each widget, it checks to see if any of the above options is defined for the widget. If so, and if the option's current value is the default, then the value is changed; if the option has a value other than the default, <b>setPalette</b> will not change it. The default for an option is the one provided by the widget (<b>($w-&gt;configure('option'))[3]</b>) unless <b>setPalette</b> has been run previously, in which case it is the value specified in the previous invocation of <b>setPalette</b>.</p>
<p>After modifying all the widgets in the application, <b>setPalette</b> adds options to the option database to change the defaults for widgets created in the future. The new options are added at priority <b>widgetDefault</b>, so they will be overridden by options from the .Xdefaults file or options specified on the command-line that creates a widget.</p>
<p>The method <b>bisque</b> is provided for backward compatibility: it restores the application's colors to the light brown (``bisque'') color scheme used in Tk 3.6 and earlier versions.</p> <h2>BUGS</h2>
<p>The use of option database names rather than the configure names is understandable given the mechanism (copied from Tcl/Tk), but is potentially confusing.</p>
<p>The interpolation of different 'shades' of color used for 3D effects in 'RGB' space can lead to undesirable changes in 'hue'. Interpolation in 'HSV' (as used in <b>Tk::ColorEditor</b>) would be more robust and X11R5's color support probably even more so.</p> <h2>SEE ALSO</h2>
<p>Tk::options</p> <h2>KEYWORDS</h2>
<p>bisque, color, palette</p>
