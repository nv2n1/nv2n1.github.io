---
title: "icewm-theme(5)"
name: "icewm-theme"
section: "5"
letter: "i"
url: "/docs/linux/man/5-icewm-theme/"
description: "icewm-theme – The theme file contains the name of the default theme."
---

<h3>NAME</h3>
<pre> icewm-theme - icewm theme configuration file
</pre> <h3>SYNOPSIS</h3>
<pre> $ICEWM_PRIVCFG/theme
 $XDG_CONFIG_HOME/icewm/theme
 $HOME/.icewm/theme
 /etc/X11/icewm/theme
 /usr/share/icewm/theme
</pre> <h3>DESCRIPTION</h3>
<p>The <i>theme</i> file contains the name of the default theme. On startup <b>icewm</b> reads this file to obtain the theme name, unless <b>icewm</b> was started with the <b>--theme</b> option. Whenever a different theme is selected from the <b>icewm</b> Menu then the theme file is overwritten with the name of the selected theme.</p> <h3>FORMAT</h3>
<p>This theme file contains the keyword &quot;Theme&quot;, followed by an equals sign, followed by a double-quoted string with the theme name. The theme name is the name of the theme directory, followed by a slash, followed by the theme file.</p>
<p>Usually the theme file is just <i>default.theme</i>, but a theme may have alternatives. Alternatives are small tweaks of a theme. These are specified in their own <i>.theme</i> file, which replaces <i>default.theme</i>.</p>
<p>If no theme file exists then <b>icewm</b> will use the default setting of &quot;Theme=&quot;icedesert/default.theme&quot;&quot;.</p> <h3>EXAMPLES</h3>
<p>Following is a <i>theme</i> file. The comments show that <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1) keeps a history of previous theme settings.</p>

<pre>    Theme=&quot;CrystalBlue/default.theme&quot;
    #Theme=&quot;icedesert/default.theme&quot;
    ##Theme=&quot;default/default.theme&quot;
</pre> <h3>FILES</h3>
<p>Locations for the <i>theme</i> file are as follows:</p>

<pre> $ICEWM_PRIVCFG/theme
 $XDG_CONFIG_HOME/icewm/theme
 $HOME/.icewm/theme
 /etc/X11/icewm/theme
 /usr/share/icewm/theme
</pre>
<p>The locations are searched in the order listed; the first file found is read and the remainder ignored.</p> <h3>SEE ALSO</h3>
<p><b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1), <b>icewm-preferences</b>(5), <b>icewm-prefoverride</b>(5).</p> <h3>AUTHOR</h3>
<p>Brian Bidulock &lt;mailto:bidulock@openss7.org&gt;.</p> <h3>LICENSE</h3>
<p><b>IceWM</b> is licensed under the GNU Library General Public License. See the <i>COPYING</i> file in the distribution.</p>
