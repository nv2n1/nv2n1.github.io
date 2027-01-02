---
title: "profanity-notify(1)"
name: "profanity-notify"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-notify/"
description: "/notify – the Profanity /notify command."
---

<p>/notify – the Profanity /notify command.</p>
 <h2>DESCRIPTION</h2>
<p>Configure desktop notifications. To configure presence update messages in the console, chat and chat room windows, see '/help presence'.</p>
 <h2>SYNOPSIS</h2>
<p>/notify chat on|off</p><p>/notify chat current on|off</p><p>/notify chat text on|off</p><p>/notify room on|off</p><p>/notify room mention on|off</p><p>/notify room mention case_sensitive|case_insensitive</p><p>/notify room mention word_whole|word_part</p><p>/notify room offline on|off</p><p>/notify room current on|off</p><p>/notify room text on|off</p><p>/notify room trigger add &lt;text&gt;</p><p>/notify room trigger remove &lt;text&gt;</p><p>/notify room trigger list</p><p>/notify room trigger on|off</p><p>/notify on|off</p><p>/notify mention on|off</p><p>/notify trigger on|off</p><p>/notify reset</p><p>/notify remind &lt;seconds&gt;</p><p>/notify typing on|off</p><p>/notify typing current on|off</p><p>/notify invite on|off</p><p>/notify sub on|off</p><h2>ARGUMENTS</h2>
<p><b>chat on|off</b></p>
<p>Notifications for regular chat messages.</p>
<p><b>chat current on|off</b></p>
<p>Whether to show regular chat message notifications when the window is focused.</p>
<p><b>chat text on|off</b></p>
<p>Show message text in regular message notifications.</p>
<p><b>room on|off</b></p>
<p>Notifications for all chat room messages.</p>
<p><b>room mention on|off</b></p>
<p>Notifications for chat room messages when your nick is mentioned.</p>
<p><b>room mention case_sensitive</b></p>
<p>Set room mention notifications as case sensitive.</p>
<p><b>room mention case_insensitive</b></p>
<p>Set room mention notifications as case insensitive.</p>
<p><b>room mention word_whole</b></p>
<p>Set room mention notifications only on whole word match, i.e. when nickname is not part of a larger word.</p>
<p><b>room mention word_part</b></p>
<p>Set room mention notifications on partial word match, i.e. nickname may be part of a larger word.</p>
<p><b>room offline on|off</b></p>
<p>Notifications for chat room messages that were sent while you were offline.</p>
<p><b>room current on|off</b></p>
<p>Whether to show all chat room messages notifications when the window is focused.</p>
<p><b>room text on|off</b></p>
<p>Show message text in chat room message notifications.</p>
<p><b>room trigger add &lt;text&gt;</b></p>
<p>Notify when specified text included in all chat room messages.</p>
<p><b>room trigger remove &lt;text&gt;</b></p>
<p>Remove chat room notification trigger.</p>
<p><b>room trigger list</b></p>
<p>List all chat room highlight triggers.</p>
<p><b>room trigger on|off</b></p>
<p>Enable or disable all chat room notification triggers.</p>
<p><b>on|off</b></p>
<p>Override the global message setting for the current chat room.</p>
<p><b>mention on|off</b></p>
<p>Override the global 'mention' setting for the current chat room.</p>
<p><b>trigger on|off</b></p>
<p>Override the global 'trigger' setting for the current chat room.</p>
<p><b>reset</b></p>
<p>Reset to global notification settings for the current chat room.</p>
<p><b>remind &lt;seconds&gt;</b></p>
<p>Notification reminder period for unread messages, use 0 to disable.</p>
<p><b>typing on|off</b></p>
<p>Notifications when contacts are typing.</p>
<p><b>typing current on|off</b></p>
<p>Whether typing notifications are triggered for the current window.</p>
<p><b>invite on|off</b></p>
<p>Notifications for chat room invites.</p>
<p><b>sub on|off</b></p>
<p>Notifications for subscription requests.</p>
 <h2>EXAMPLES</h2>
<p>/notify chat on</p>

<p>/notify chat text on</p>

<p>/notify room mention on</p>

<p>/notify room offline on</p>

<p>/notify room trigger add beer</p>

<p>/notify room trigger on</p>

<p>/notify room current off</p>

<p>/notify room text off</p>

<p>/notify remind 60</p>

<p>/notify typing on</p>

<p>/notify invite on</p>
