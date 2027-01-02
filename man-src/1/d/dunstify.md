---
title: "dunstify(1)"
name: "dunstify"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dunstify/"
description: "dunstify – a program to send desktop notifications"
---

<p>dunstify – a program to send desktop notifications</p> <h2>SYNOPSIS</h2>
<pre><code>dunstify [OPTION...] SUMMARY [BODY]</code></pre><h2>DESCRIPTION</h2>
<p>Dunstify is a notify-send alternative that can be used to send desktop notifications from the command line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-?, --help</b></dt> 
<dd>Show help options.</dd> 
<dt><b>-a, --app-name=NAME</b></dt> 
<dd>Set the app name of the notification. Accepted legacy alias: <b>--appname</b>.</dd> 
<dt><b>-u, --urgency=URG</b></dt> 
<dd>Set the urgency level (low, normal, critical) of the notification.</dd> 
<dt><b>-h, --hint=HINT</b></dt> 
<dd>Specifies hints to pass. Valid types are BOOLEAN, INT, DOUBLE, STRING, BYTE and VARIANT. Accepted legacy alias: <b>--hints</b>.</dd> 
<dt><b>-A, --action=ACTION</b></dt> 
<dd>Specifies the actions to display to the user.</dd> 
<dt><b>-e, --transient</b></dt> 
<dd>Mark the notification as transient.</dd> 
<dt><b>-t, --expire-time=TIMEOUT</b></dt> 
<dd>The time in milliseconds until the notification expires. Accepted legacy alias: <b>--timeout</b>.</dd> 
<dt><b>-i, --icon=ICON</b></dt> 
<dd>Specifies an icon to display with the notification.</dd> 
<dt><b>-I, --raw-icon=PATH</b></dt> 
<dd>Path to the icon to be sent as raw image data. Accepted legacy alias: <b>--raw_icon</b>.</dd> 
<dt><b>-c, --category=TYPE</b></dt> 
<dd>The category of this notification.</dd> 
<dt><b>-p, --print-id</b></dt> 
<dd>Print id, which can be used to update/replace this notification. Accepted legacy alias: <b>--printid</b>.</dd> 
<dt><b>-r, --replace-id=ID</b></dt> 
<dd>Set the id of this notification to The ID of the notification to replace. Accepted legacy alias: <b>--replace</b>.</dd> 
<dt><b>-C, --close=ID</b></dt> 
<dd>Close the notification with the specified ID.</dd> 
<dt><b>-w, --wait</b></dt> 
<dd>Block until notification is closed and print close reason. Accepted legacy alias: <b>-b, --block</b>.</dd> 
<dt><b>--stack-tag=TAG</b></dt> 
<dd>Set the dunst stack tag property of the notification to TAG. A tagged notification will replace an earlier notification with the same tag. <p>The following commands are equivalent:</p>  <pre>    dunstify -h string:x-dunst-stack-tag:TAG &quot;hello&quot;
    dunstify --stack-tag TAG &quot;hello&quot;
    </pre> </dd> 
<dt><b>--capabilities</b></dt> 
<dd>Print the server capabilities and exit.</dd> 
<dt><b>--serverinfo</b></dt> 
<dd>Print server information and exit.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print dunstify version information. Not present on Dunst versions prior to v1.13.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2014 Sascha Kruse</p>
<p>Copyright 2014-2026 Dunst contributors</p>
<p>Dunst is released under the BSD 3-Clause License, see LICENSE for more information.</p>
<p>If you feel that copyrights are violated, please send an email to the maintainers.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-notify-send/">notify-send</a></b>(1), <b>dunst</b>(5), <b>dunstctl</b>(1), <b>dunst</b>(1)</p>
