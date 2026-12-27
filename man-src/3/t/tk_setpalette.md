---
title: "tk_setPalette(3)"
name: "tk_setpalette"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_setpalette/"
description: "tk_setPalette, tk_bisque – Modify the Tk color palette"
---

<p>tk_setPalette, tk_bisque – Modify the Tk color palette</p> <h2>SYNOPSIS</h2>
<p>tk_setPalette background</p><p>tk_setPalette name value ?name value ...?</p><p>tk_bisque</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>tk_setPalette</b> procedure changes the color scheme for Tk. It does this by modifying the colors of existing widgets and by changing the option database so that future widgets will use the new color scheme. If <b>tk_setPalette</b> is invoked with a single argument, the argument is the name of a color to use as the normal background color; <b>tk_setPalette</b> will compute a complete color palette from this background color. Alternatively, the arguments to <b>tk_setPalette</b> may consist of any number of <i>name</i>-<i>value</i> pairs, where the first argument of the pair is the name of an option in the Tk option database and the second argument is the new value to use for that option. The following database names are currently supported:</p> <pre><b>activeBackground</b>	<b>foreground</b>	<b>selectColor</b>
<b>activeForeground</b>	<b>highlightBackground</b>	<b>selectBackground</b>
<b>background</b>	<b>highlightColor</b>	<b>selectForeground</b>
<b>disabledForeground</b>	<b>insertBackground</b>	<b>troughColor</b></pre> <p><b>tk_setPalette</b> tries to compute reasonable defaults for any options that you do not specify. You can specify options other than the above ones and Tk will change those options on widgets as well. This feature may be useful if you are using custom widgets with additional color options.</p>
<p>Once it has computed the new value to use for each of the color options, <b>tk_setPalette</b> scans the widget hierarchy to modify the options of all existing widgets. For each widget, it checks to see if any of the above options is defined for the widget. If so, and if the option's current value is the default, then the value is changed; if the option has a value other than the default, <b>tk_setPalette</b> will not change it. The default for an option is the one provided by the widget (<b>[lindex [$w configure $option] 3]</b>) unless <b>tk_setPalette</b> has been run previously, in which case it is the value specified in the previous invocation of <b>tk_setPalette</b>.</p>
<p>After modifying all the widgets in the application, <b>tk_setPalette</b> adds options to the option database to change the defaults for widgets created in the future. The new options are added at priority <b>widgetDefault</b>, so they will be overridden by options from the .Xdefaults file or options specified on the command-line that creates a widget.</p>
<p>The procedure <b>tk_bisque</b> is provided for backward compatibility: it restores the application's colors to the light brown (“bisque”) color scheme used in Tk 3.6 and earlier versions.</p> <h2>KEYWORDS</h2>
<p>bisque, color, palette</p>
