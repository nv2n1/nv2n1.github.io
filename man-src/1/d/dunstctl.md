---
title: "dunstctl(1)"
name: "dunstctl"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dunstctl/"
description: "dunstctl – command line control utility for dunst"
---

<p>dunstctl – command line control utility for dunst</p> <h2>SYNOPSIS</h2>
<pre><code>dunstctl COMMAND [PARAMETER]</code></pre><h2>COMMANDS</h2>
<dl> 
<dt><b>action</b> notification_position</dt> 
<dd>Performs the default action or, if not available, opens the context menu of the notification at the given position (starting count at the top, first notification being 0).</dd> 
<dt><b>close</b> [ID]</dt> 
<dd>Close the topmost notification currently being displayed. You can optionally pass an ID to close the matching notification (if present).</dd> 
<dt><b>close-all</b></dt> 
<dd>Close all notifications currently being displayed.</dd> 
<dt><b>context</b></dt> 
<dd>Open the context menu, presenting all available actions and urls for the currently open notifications.</dd> 
<dt><b>count</b> [displayed/history/waiting]</dt> 
<dd>Returns the number of displayed, shown and waiting notifications. If no argument is provided, everything will be printed.</dd> 
<dt><b>history</b></dt> 
<dd>Exports the history as JSON.</dd> 
<dt><b>history-clear</b></dt> 
<dd>Deletes all notifications from the history.</dd> 
<dt><b>history-pop</b> [ID]</dt> 
<dd>Redisplay the notification that was most recently closed. This can be called multiple times to show older notifications, up to the history limit configured in dunst. You can optionally pass an ID to history-pop, in which case the notification with the given ID will be shown.</dd> 
<dt><b>history-rm</b> ID</dt> 
<dd>Removes the notification with the given ID from the history.</dd> 
<dt><b>is-paused</b></dt> 
<dd>Check if dunst is currently running or paused. If dunst is paused notifications will be kept but not shown until it is unpaused.</dd> 
<dt><b>set-paused</b> true/false/toggle</dt> 
<dd>Set the paused status of dunst. If false, dunst is running normally, if true, dunst is paused (with maximum pause level of 100). See the is-paused command and the dunst man page for more information.</dd> 
<dt><b>get-pause-level</b></dt> 
<dd>Get current dunst's pause level, where 0 is not paused and 100 is maximally paused. <p>This can be combined with notification's override_pause_level to selectively display specific notifications while paused.</p> </dd> 
<dt><b>set-pause-level</b> [level]</dt> 
<dd>Set the pause level, where 0 is not paused and 100 is maximally paused. <p>This can be combined with notification's override_pause_level to selectively display specific notifications while paused.</p> </dd> 
<dt><b>rule</b> rule_name enable/disable/toggle</dt> 
<dd>Enables, disables or toggles the rule identified by its name. This can be used to temporarily activate or deactivate specific rules.</dd> 
<dt><b>rules</b> [--json]</dt> 
<dd>Exports all currently configured rules (optionally JSON formatted).</dd> 
<dt><b>reload</b> [dunstrc ...]</dt> 
<dd>Reload the settings of the running dunst instance. You can optionally specify which configuration files to use. Otherwise, the config specified by the first invocation of dunst will be reloaded. When dunst is reloaded all the rules are reapplied to the original notification, so modifications made by previous rules are not taken into account.</dd> 
<dt><b>debug</b></dt> 
<dd>Tries to contact dunst and checks for common faults between dunstctl and dunst. Useful if something isn't working.</dd> 
<dt><b>help</b></dt> 
<dd>Show all available commands with a brief description.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2014 Sascha Kruse</p>
<p>Copyright 2014-2026 Dunst contributors</p>
<p>Dunst is released under the BSD 3-Clause License, see LICENSE for more information.</p>
<p>If you feel that copyrights are violated, please send an email to the maintainers.</p> <h2>SEE ALSO</h2>
<p><b>dunst</b>(5), <b><a href="/docs/linux/man/1-dmenu/">dmenu</a></b>(1), <b><a href="/docs/linux/man/1-notify-send/">notify-send</a></b>(1), <b>dunstify</b>(1)</p>
