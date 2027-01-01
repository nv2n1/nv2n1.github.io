---
title: "opensc-notify(1)"
name: "opensc-notify"
section: "1"
letter: "o"
url: "/docs/linux/man/1-opensc-notify/"
description: "opensc-notify – monitor smart card events and send notifications"
---

<p>opensc-notify – monitor smart card events and send notifications</p> <h2>SYNOPSIS</h2>
<pre><code>opensc-notify [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>opensc-notify</b> utility is used to monitor smart card events and send the appropriate notification.</p> <h2>OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p>
<p>Print help and exit.</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Print version and exit.</p> <h3>Mode: customized</h3>
<p>Send customized notifications.</p>
<p><b>--title</b> [<i>STRING</i>], <b>-t</b> [<i>STRING</i>]</p>
<p>Specify the title of the notification.</p>
<p><b>--message</b> [<i>STRING</i>], <b>-m</b> [<i>STRING</i>]</p>
<p>Specify the main text of the notification.</p> <h3>Mode: standard</h3>
<p>Manually send standard notifications.</p>
<p><b>--notify-card-inserted</b>, <b>-I</b></p>
<p>See <i>notify_card_inserted</i> in opensc.conf (default=off).</p>
<p><b>--notify-card-removed</b>, <b>-R</b></p>
<p>See <i>notify_card_removed</i> in opensc.conf (default=off).</p>
<p><b>--notify-pin-good</b>, <b>-G</b></p>
<p>See <i>notify_pin_good</i> in opensc.conf (default=off).</p>
<p><b>--notify-pin-bad</b>, <b>-B</b></p>
<p>See <i>notify_pin_bad</i> in opensc.conf (default=off).</p> <h2>AUTHORS</h2>
<p><b>opensc-notify</b> was written by Frank Morgner &lt;frankmorgner@gmail.com&gt;.</p>
