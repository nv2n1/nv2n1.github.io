---
title: "rofi-theme-selector(1)"
name: "rofi-theme-selector"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rofi-theme-selector/"
description: "rofi-theme-selector – Preview and apply themes for rofi"
---

<p><b>rofi-theme-selector</b> - Preview and apply themes for <b>rofi</b></p> <h2>DESCRIPTION</h2>
<p><b>rofi-theme-selector</b> is a bash/rofi script to preview and apply themes for <b>rofi</b>. It’s part of any installation of <b>rofi</b>.</p> <h2>USAGE</h2> <h3>Running rofi-theme-selector</h3>
<p><b>rofi-theme-selector</b> shows a list of all available themes in a <b>rofi</b> window. It lets you preview each theme with the Enter key and apply the theme to your <b>rofi</b> configuration file with Alt+a.</p> <h2>Theme directories</h2>
<p><b>rofi-theme-selector</b> searches the following directories for themes:</p>
<dl> 
<dt>•</dt> 
<dd>${PREFIX}/share/rofi/themes</dd> 
<dt>•</dt> 
<dd>$XDG_CONFIG_HOME/rofi/themes</dd> 
<dt>•</dt> 
<dd>$XDG_DATA_HOME/share/rofi/themes</dd>
</dl>
<p>${PREFIX} reflects the install location of rofi. In most cases this will be “/usr”. $XDG_CONFIG_HOME is normally unset. Default path is “$HOME/.config”. $XDG_DATA_HOME is normally unset. Default path is “$HOME/.local/share”.</p> <h2>SEE ALSO</h2>
<p>rofi(1)</p> <h2>AUTHORS</h2>
<p>Qball Cow qball@gmpclient.org Rasmus Steinke rasi@xssn.at</p>
