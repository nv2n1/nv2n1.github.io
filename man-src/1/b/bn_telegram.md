---
title: "bn_telegram(1)"
name: "bn_telegram"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bn_telegram/"
description: "bn_telegram – program to send deep learning results from MQTT to telegram"
---

<p>bn_telegram – program to send deep learning results from MQTT to telegram</p> <h2>SYNOPSIS</h2>
<p>bn_telegram --token TOKEN [--target-label TARGET_LABEL] [--broker-ip BROKER_IP] [--broker-port BROKER_PORT] [--topic [TOPIC...]] [--topic-action TOPIC_ACTION] [--topic-config TOPIC_CONFIG]</p><p>bn_telegram [{-h | --help} | {--debug}]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>bn_telegram</b> command.</p>
<p>This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>bn_telegram</b> is a program that send results to telegram.</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<p><b>--token </b><b></b><i>TOKEN</i></p>
<p>Telegram token got from BotFather, or filepath of a JSON config file with token.</p>
<p><b>--target-label </b><b></b><i>TARGET_LABEL</i></p>
<p>Send notification email if the label is in inference result.</p>
<p><b>--broker-ip </b><b></b><i>BROKER_IP</i></p>
<p>MQTT broker IP.</p>
<p><b>--broker-port </b><b></b><i>BROKER_PORT</i></p>
<p>MQTT broker port.</p>
<p><b>--topic </b><b>[</b><i>TOPIC</i>...]</p>
<p>The topic to listen, and can be indicated multiple times.</p>
<p><b>--topic-action </b><b></b><i>TOPIC_ACTION</i></p>
<p>The action for the indicated topics.</p>
<p><b>--topic-config </b><b></b><i>TOPIC_CONFIG</i></p>
<p>Path of the MQTT topic subscription JSON.</p>
<p><b>--pipeline-compatible</b></p>
<p>Change key of b64 image string in generalized result from bytes to image_blob. Note: This is an experimental parameter.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show summary of options.</p>
<p><b>--debug</b></p>
<p>Debug mode toggle.</p> <h2>BUGS</h2>
<p>The upstreams BTS can be found at <b>https://github.com/DT42/BerryNet/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b>bn_darknet</b>(1), <b>bn_camera</b>(1), <b>bn_gmail</b>(1)</p> <h2>AUTHOR</h2>
<p><b>Ying-Chun Liu</b> &lt;paulliu@debian.org&gt;</p>
<p>Wrote this manpage for the Debian system.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020 Ying-Chun Liu (PaulLiu) <br/>
</p>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-3.</p>
