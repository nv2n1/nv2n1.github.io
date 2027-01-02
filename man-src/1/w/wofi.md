---
title: "wofi(1)"
name: "wofi"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wofi/"
description: "wofi – A rofi inspired launcher for wlroots compositors"
---

<p>wofi – A rofi inspired launcher for wlroots compositors</p>
 <h2>SYNOPSIS</h2>
<pre><code>wofi [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>wofi</b> is a rofi inspired menu program for wlroots compositors such as sway. It is intended to be highly customizable and flexible with the help of CSS styling and a dmenu mode that allows for endless scriptability. Wofi can be run cacheless in dmenu mode automatically by invoking it as dmenu with symlink.</p>
<p>Wofi was designed specifically for wlroots and makes use of the wlr-layer-shell protocol. If your compositor does not support this protocol or if you are in a non-wayland environment then wofi must be run with <b>--normal-window</b> or it will crash. If you wish to run wofi this way you can also place <b>normal_window=true</b> in your config file to avoid specifying the option on the command line.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Prints the help message and then exits.</dd> 
<dt><b>-f, --fork</b></dt> 
<dd>Forks the menu so the terminal running it can be closed.</dd> 
<dt><b>-c, --conf=<i>PATH</i></b></dt> 
<dd>Specifies the config file to use.</dd> 
<dt><b>-s, --style=<i>PATH</i></b></dt> 
<dd>Specifies the CSS file to use as the stylesheet.</dd> 
<dt><b>-C, --color=<i>PATH</i></b></dt> 
<dd>Specifies the colors file to use.</dd> 
<dt><b>-d, --dmenu</b></dt> 
<dd>Runs wofi in dmenu mode.</dd> 
<dt><b>-S, --show=<i>MODE</i></b></dt> 
<dd>Specifies the mode to run in. A list of modes can be found in <b>wofi</b>(7).</dd> 
<dt><b>-W, --width=<i>WIDTH</i></b></dt> 
<dd>Specifies the menu width in pixels or percent of screen size, default is 50%. Pixels are used unless the number ends with a %.</dd> 
<dt><b>-H, --height=<i>HEIGHT</i></b></dt> 
<dd>Specifies the menu height in pixels or percent of screen size, default is 40%. Pixels are used unless the number ends with a %.</dd> 
<dt><b>-p, --prompt=<i>PROMPT</i></b></dt> 
<dd>Sets the prompt to be display in the search box, default is the name of the mode.</dd> 
<dt><b>-x, --xoffset=<i>OFFSET</i></b></dt> 
<dd>Sets the x offset from the location in pixels, default is 0.</dd> 
<dt><b>-y, --yoffset=<i>OFFSET</i></b></dt> 
<dd>Sets the y offset from the location in pixels, default is 0.</dd> 
<dt><b>-n, --normal-window</b></dt> 
<dd>Runs wofi in a normal window instead of using wlr-layer-shell.</dd> 
<dt><b>-I, --allow-images</b></dt> 
<dd>Allows image escape sequences to be processed and rendered.</dd> 
<dt><b>-m, --allow-markup</b></dt> 
<dd>Allows pango markup to be processed and rendered.</dd> 
<dt><b>-k, --cache-file=<i>PATH</i></b></dt> 
<dd>Specifies the cache file to load/store cache, default is $XDG_CACHE_HOME/wofi-&lt;mode name&gt; where &lt;mode name&gt; is the name of the mode, if $XDG_CACHE_HOME is not specified ~/.cache is used.</dd> 
<dt><b>-t, --term=<i>TERM</i></b></dt> 
<dd>Specifies the term to use when running a program in a terminal. This overrides the default terminal run order which is kitty, alacritty, wezterm, foot, termite, gnome-terminal, weston-terminal in that order.</dd> 
<dt><b>-P, --password [character]</b></dt> 
<dd>Runs wofi in password mode with an optional password character to use. If no character is specified * is used by default.</dd> 
<dt><b>-e, --exec-search</b></dt> 
<dd>Activiating a search with enter will execute the search not the first result.</dd> 
<dt><b>-E, --no-custom-entry</b></dt> 
<dd>Only entries will be submitted to modes, never the content of the search box.</dd> 
<dt><b>-b, --hide-scroll</b></dt> 
<dd>Hides the scroll bars.</dd> 
<dt><b>-M, --matching=<i>MODE</i></b></dt> 
<dd>Specifies the matching mode, it can be either contains, strict-contains, multi-contains, or fuzzy, default is contains.</dd> 
<dt><b>-i, --insensitive</b></dt> 
<dd>Enables case insensitive search.</dd> 
<dt><b>-q, --parse-search</b></dt> 
<dd>Parses out image escapes and pango preventing them from being used for searching.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Prints the version and then exits.</dd> 
<dt><b>-l, --location=<i>LOCATION</i></b></dt> 
<dd>Specifies the location. See <b>wofi</b>(7) for more information, default is center.</dd> 
<dt><b>-a, --no-actions</b></dt> 
<dd>Disables multiple actions for modes that support it.</dd> 
<dt><b>-D, --define=<i>KEY=VALUE</i></b></dt> 
<dd>Sets a config option</dd> 
<dt><b>-L, --lines=<i>LINES</i></b></dt> 
<dd>Specifies the height in number of lines instead of pixels.</dd> 
<dt><b>-w, --columns=<i>COLUMNS</i></b></dt> 
<dd>Specifies the number of columns to display, default is 1.</dd> 
<dt><b>-O, --sort-order=<i>ORDER</i></b></dt> 
<dd>Specifies the default sort order. There are currently two orders, default and alphabetical. See <b>wofi</b>(7) for details.</dd> 
<dt><b>-G, --gtk-dark</b></dt> 
<dd>Instructs wofi to use the dark variant of the current GTK theme, if available.</dd> 
<dt><b>-Q, --search</b></dt> 
<dd>Specifies something to search for immediately on opening</dd> 
<dt><b>-o, --monitor</b></dt> 
<dd>Sets the monitor to open on</dd> 
<dt><b>-r, --pre-display-cmd</b></dt> 
<dd>If set, the selectable entry won't be displayed as-is, but will instead be displayed based on the output of this command, which can be anything. Suggested to use with <b>&quot;echo %s | some_cmd&quot;</b> or <b>&quot;some_cmd %s&quot;</b>, as the string gets replaced in a printf-like fashion. This will not affect the output of wofi once a selection has been done, allowing you to display something else than the original output.</dd> 
<dt><b>-j, --hide-search</b></dt> 
<dd>Hides the search bar.  </dd>
</dl> <h2>CONFIGURATION</h2>
<p>Wofi has 3 main files used for configuration. All files are completely optional.</p>
<dl> 
<dt>1.</dt> 
<dd>The config file which defaults to /usr/etc/wofi/config, followed by /etc/wofi/config, and then finally $XDG_CONFIG_HOME/wofi/config. These are loaded in order in a layered fashion where each applies on top of the previous.</dd> 
<dt>2.</dt> 
<dd>The CSS file which defaults to /usr/etc/wofi/style.css, followed by /etc/wofi/style.css, and then finally $XDG_CONFIG_HOME/wofi/style.css. These are loaded in order in a layered fashion where each applies on top of the previous.</dd> 
<dt>3.</dt> 
<dd>The colors file which defaults to the pywal cache $XDG_CACHE_HOME/wal/colors.  </dd>
</dl>
<p>All 3 of these paths can be manually specified using the respective command line flag. In the case of the last 2 they can additionally be specified in the config file.</p>
<p>When manually specified paths are used nothing is loaded from the $XDG_CONFIG_HOME location, however the system wide files are still loaded first.</p>
<p>In the event $XDG_CONFIG_HOME is not specified it defaults to ~/.config likewise if $XDG_CACHE_HOME is not specified it defaults to ~/.cache.</p>
<p>Information about the formats for these files can be found in <b>wofi(5).</b></p>
