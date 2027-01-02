---
title: "rofi-actions(5)"
name: "rofi-actions"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rofi-actions/"
description: "rofi-actions – Custom commands following interaction with rofi menus"
---

<p><b>rofi-actions</b> - Custom commands following interaction with rofi menus</p> <h2>DESCRIPTION</h2>
<p><b>rofi</b> allows to set custom commands or scripts to be executed when some actions are performed in the menu, such as changing selection, accepting an entry or canceling.</p>
<p>This makes it possible for example to play sound effects or read aloud menu entries on selection.</p> <h2>USAGE</h2>
<p>Following is the list of rofi flags for specifying custom commands or scripts to execute on supported actions:</p>
<dl> 
<dt><b>-on-selection-changed</b> <i>cmd</i></dt> 
<dd>Command or script to run when the current selection changes. Selected text is forwarded to the command replacing the pattern <i>{entry}</i>.</dd> 
<dt><b>-on-entry-accepted</b> <i>cmd</i></dt> 
<dd>Command or script to run when a menu entry is accepted. Accepted text is forwarded to the command replacing the pattern <i>{entry}</i>.</dd> 
<dt><b>-on-mode-changed</b> <i>cmd</i></dt> 
<dd>Command or script to run when the menu mode (e.g. drun,window,ssh...) is changed.</dd> 
<dt><b>-on-menu-canceled</b> <i>cmd</i></dt> 
<dd>Command or script to run when the menu is canceled.</dd> 
<dt><b>-on-menu-error</b> <i>cmd</i></dt> 
<dd>Command or script to run when an error menu is shown (e.g. <b>rofi -e</b> <b>&quot;error message&quot;</b>). Error text is forwarded to the command replacing the pattern <i>{error}</i>.</dd> 
<dt><b>-on-screenshot-taken</b> <i>cmd</i></dt> 
<dd>Command or script to run when a screenshot of rofi is taken. Screenshot path is forwarded to the command replacing the pattern <i>{path}</i>.</dd>
</dl> <h3>Example usage</h3>
<p>Rofi command line:</p>
<dl> 
 
<dd> <pre>rofi -on-selection-changed &quot;/path/to/select.sh {entry}&quot; \
     -on-entry-accepted &quot;/path/to/accept.sh {entry}&quot; \
     -on-menu-canceled &quot;/path/to/exit.sh&quot; \
     -on-mode-changed &quot;/path/to/change.sh&quot; \
     -on-menu-error &quot;/path/to/error.sh {error}&quot; \
     -on-screenshot-taken &quot;/path/to/camera.sh {path}&quot; \
     -show drun
    </pre> </dd>
</dl>
<p>Rofi config file:</p>
<dl> 
 
<dd> <pre>configuration {
    on-selection-changed: &quot;/path/to/select.sh {entry}&quot;;
    on-entry-accepted: &quot;/path/to/accept.sh {entry}&quot;;
    on-menu-canceled: &quot;/path/to/exit.sh&quot;;
    on-mode-changed: &quot;/path/to/change.sh&quot;;
    on-menu-error: &quot;/path/to/error.sh {error}&quot;;
    on-screenshot-taken: &quot;/path/to/camera.sh {path}&quot;;
}
    </pre> </dd>
</dl> <h3>Play sound effects</h3>
<p>Here’s an example bash script that plays a sound effect using <b>aplay</b> when the current selection is changed:</p>
<dl> 
 
<dd> <pre>#!/bin/bash
coproc aplay -q $HOME/Music/selecting_an_item.wav
    </pre> </dd>
</dl>
<p>The use of <b>coproc</b> for playing sounds is suggested, otherwise the rofi process will wait for sounds to end playback before exiting.</p> <h3>Read aloud</h3>
<p>Here’s an example bash script that reads aloud currently selected entries using <b>espeak</b>:</p>
<dl> 
 
<dd> <pre>#!/bin/bash
killall espeak
echo &quot;selected: $@&quot; | espeak
    </pre> </dd>
</dl>
