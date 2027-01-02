---
title: "wofi(7)"
name: "wofi"
section: "7"
letter: "w"
url: "/docs/linux/man/7-wofi/"
description: "wofi – Built in modes and other features"
---

<p>wofi – Built in modes and other features</p>
 <h2>DESCRIPTION</h2>
<p>Wofi contains several built in modes as well as a lot of other features including combi which are documented here.</p>
<p>The config options documented here are stripped of mode names. Mode specific config options are placed in the config file in the format <b>mode-example_opt=val</b>. For example dmenu has an option called <b>parse_action</b> which would be placed in the config as <b>dmenu-parse_action=true</b>.</p>
 <h2>MODES</h2>
<p>Currently wofi has 3 built in modes</p>
<dl> 
<dt>1.</dt> 
<dd>run - searches $PATH for executables and allows them to be run by selecting them.</dd> 
<dt>2.</dt> 
<dd>drun - searches $XDG_DATA_HOME/applications and $XDG_DATA_DIRS/applications for desktop files and allows them to be run by selecting them.</dd> 
<dt>3.</dt> 
<dd>dmenu - reads from stdin and displays options which when selected will be output to stdout.  </dd>
</dl>
<p>In the event $XDG_DATA_HOME is not specified it defaults to ~/.local/share. If $XDG_DATA_DIRS is not specified it defaults to /usr/local/share:/usr/share.</p>
<p>Combi is not a mode however it does exist as a feature. You can use it by doing --show mode1,mode2,mode3,etc. You can mix and match any number of modes however each mode can only be loaded once so doing something like --show run,drun,run is not supported although I'm not sure why you'd do that in the first place.</p>
 <h2>DMENU CONFIG OPTIONS</h2>
<dl> 
<dt><b>parse_action=<i>BOOL</i></b></dt> 
<dd>If true the result returned by dmenu will be stripped of image escape sequences and pango markup, default is false.</dd> 
<dt><b>separator=<i>CHAR</i></b></dt> 
<dd>The character used to separate dmenu entries, default is \n.</dd> 
<dt><b>print_line_num=<i>BOOL</i></b></dt> 
<dd>When an entry is selected the number of the line the entry was on is printed instead of the entry itself. This disables caching as it's fundamentally incompatible with it.  </dd>
</dl> <h2>RUN</h2>
<p>In run mode holding ctrl while running an entry will cause arguments to be parsed even if always_parse_args=false. Holding shift will cause the entry to be run in a terminal.</p>
 <h2>RUN CONFIG OPTIONS</h2>
<dl> 
<dt><b>always_parse_args=<i>BOOL</i></b></dt> 
<dd>If true spaces will not be treated as part of the executable name but rather as an argument separator equivalent to holding control while pressing enter, default is false.</dd> 
<dt><b>show_all=<i>BOOL</i></b></dt> 
<dd>If true shows all the entries in path, this will show entries that have the same executable name, for example /bin/bash and /usr/bin/bash will be shown separately as bash instead of having one bash entry for the first one encountered, default is true.</dd> 
<dt><b>print_command=<i>BOOL</i></b></dt> 
<dd>If true the executable that would be run will be printed to stdout instead of executing it, default is false.  </dd>
</dl> <h2>DRUN CONFIG OPTIONS</h2>
<dl> 
<dt><b>print_command=<i>BOOL</i></b></dt> 
<dd>If true the command used to launch the desktop file will be printed to stdout instead of invoking it, default is false.</dd> 
<dt><b>display_generic=<i>BOOL</i></b></dt> 
<dd>If true then generic names will be displayed in () next to the application name, default is false.</dd> 
<dt><b>disable_prime=<i>BOOL</i></b></dt> 
<dd>If true then wofi will ignore the PrefersNonDefaultGPU desktop variable, specifically this prevents wofi from setting DRI_PRIME, default is false.</dd> 
<dt><b>print_desktop_file=<i>BOOL</i></b></dt> 
<dd>If true the path to the desktop file and the name of the corresponding action(if present) will be printed to stdout instead of invoking it, default is false.</dd> 
<dt><b>ignore_metadata=<i>BOOL</i></b></dt> 
<dd>If true only the application's name will be searched rather than the normal behavior of searching a large amount of metadata, including category and description, default is false.  </dd>
</dl> <h2>DRUN</h2>
<p>When images are enabled drun mode will pull icon themes however being a GTK app it's possible you'll need to run gtk-update-icon-cache to get them to apply.</p>
 <h2>LOCATIONS</h2>
<p>There are 9 possible locations which can be specified either by name or by number, the number scheme is the same as in rofi and the corresponding number is listed next to the names below, the default is center.</p>
<dl> 
<dt>1.</dt> 
<dd>center 0</dd> 
<dt>2.</dt> 
<dd>top_left 1</dd> 
<dt>3.</dt> 
<dd>top 2</dd> 
<dt>4.</dt> 
<dd>top_right 3</dd> 
<dt>5.</dt> 
<dd>right 4</dd> 
<dt>6.</dt> 
<dd>bottom_right 5</dd> 
<dt>7.</dt> 
<dd>bottom 6</dd> 
<dt>8.</dt> 
<dd>bottom_left 7</dd> 
<dt>9.</dt> 
<dd>left 8  </dd>
</dl>
<p>The x and y offsets are applied based on layer-shell anchors which means an x offset can only be applied if wofi is anchored on the x axis, i.e. you can only use an x offset with the top_left, top_right, right, bottom_right, bottom_left, and left locations. center, top, and bottom can't have x offsets as they're not anchored on the x axis. Likewise y offsets can only be applied to top_left, top, top_right, bottom_right, bottom, and bottom_left locations. center, left, and right can't have y offsets because they're not anchored to the y axis. Since center can't have offsets on either as it's not anchored to any axis any x or y offset applied while using center will override the location to top_left for backwards compatibility reasons seeing as not doing so would simply ignore the offsets anyway.</p>
 <h2>ORDER</h2>
<p>There are 2 order options currently, default and alphabetical. Default means the entries are displayed in the order they are added by the mode, for all built in modes this is cached items first, followed by other entries in no specific order. Alphabetical means entries are alphabetical sorted period. These orders only affect the order when no search has been entered. Once a search is entered the order is re-arranged based on the current matching preference and this order is ignored.</p>
 <h2>CACHING</h2>
<p>Caching cannot be disabled however the cache file can be set to /dev/null to effectively disable it.</p>
 <h2>WINDOW SWITCHER</h2>
<p>Wofi does not have the ability to do window switching on its own as there is no way to do this with wayland/wlroots protocols however if you're using sway you can use swaymsg with dmenu mode to accomplish it. The following script can be used to do window switching:</p>
<p>swaymsg -t get_tree | <br/> jq -r '.nodes[].nodes[] | if .nodes then [recurse(.nodes[])] else [] end + .floating_nodes | .[] | select(.nodes==[]) | ((.id | tostring) + &quot; &quot; + .name)' | <br/> wofi --show dmenu | { <br/> read -r id name <br/> swaymsg &quot;[con_id=$id]&quot; focus <br/> }</p>
 <h2>WIDGET LAYOUT</h2>
<p>This section is for advanced CSS which needs more control than the built in wofi CSS names/classes allow for. This widget layout is subject to change at any time and without warning so your CSS might very well break if you rely on this. Widgets have their corresponding names next to them if they have one.</p>
<p><b>window - #window</b></p>
<p><b>box - #outer-box</b></p><p><b>entry - #input</b></p><p><b>scrolledwindow - #scroll</b></p>
<p><b>viewport</b></p><p><b>box</b></p><p><b>flowbox - #inner-box</b></p><p><b>flowboxchild - #entry</b></p>
<p><b>.entry - #unselected or #selected</b> <br/> This only exists if there's ONLY 1 action. This is a WofiPropertyBox which has no CSS node and should probably not be used, the name is dependent on whether or not the entry is selected. See <b>wofi</b>(5) on #selected and #unselected for info.</p>

<p><b>image</b>
<br/>
This is only present if an image is present in the entry and might occur multiple times if multiple images are present.</p><p><b>label</b> <br/> This is only present if text is present in the entry and might occur multiple times if there are multiple text objects in a single entry.</p> <p><b>expander</b> <br/> This and its children only exist if there are multiple actions on the entry</p> <p><b>.entry - #unselected or #selected</b> <br/> The main action. This is a WofiPropertyBox which has no CSS node and should probably not be used, the name is dependent on whether or not the entry is selected. See <b>wofi</b>(5) on #selected and #unselected for info.</p>

<p><b>image</b>
<br/>
This is only present if an image is present in the entry and might occur multiple times if multiple images are present.</p><p><b>label</b> <br/> This is only present if text is present in the entry and might occur multiple times if there are multiple text objects in a single entry.</p> <p><b>list</b> <br/> This contains all the secondary actions</p>
<p><b>row - #entry</b></p><p><b>.entry - #unselected or #selected</b>
<br/>
This is a WofiPropertyBox which has no CSS node and should probably not be used, the name is dependent on whether or not the entry is selected. See <b>wofi</b>(5) on #selected and #unselected for info.</p>
<p><b>image</b>
<br/>
This is only present if an image is present in the entry and might occur multiple times if multiple images are present.</p><p><b>label</b> <br/> This is only present if text is present in the entry and might occur multiple times if there are multiple text objects in a single entry.</p> <p><b>scrollbar</b></p>
