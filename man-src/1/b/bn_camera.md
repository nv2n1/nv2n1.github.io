---
title: "bn_camera(1)"
name: "bn_camera"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bn_camera/"
description: "bn_camera – program to publish images from camera to MQTT"
---

<p>bn_camera – program to publish images from camera to MQTT</p> <h2>SYNOPSIS</h2>
<p>bn_camera [--mode MODE] [--stream-src STREAM_SRC] [--fps FPS] [--filepath FILEPATH] [--broker-ip BROKER_IP] [--broker-port BROKER_PORT] [--display]</p><p>bn_camera [{-h | --help} | {--debug}]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>bn_camera</b> command.</p>
<p>This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>bn_camera</b> is a program that send images captured from camera to MQTT.</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<p><b>--mode </b><b></b><i>MODE</i></p>
<p>Camera creates frame(s) from stream or file. (default: stream)</p>
<p><b>--stream-src </b><b></b><i>STREAM_SRC</i></p>
<p>Camera stream source. It can be device node ID or RTSP URL. (default: 0)</p>
<p><b>--fps </b><b></b><i>FPS</i></p>
<p>Frame per second in streaming mode. (default: 1)</p>
<p><b>--filepath </b><b></b><i>FILEPATH</i></p>
<p>Input image path in file mode. (default: empty)</p>
<p><b>--broker-ip </b><b></b><i>BROKER_IP</i></p>
<p>MQTT broker IP.</p>
<p><b>--broker-port </b><b></b><i>BROKER_PORT</i></p>
<p>MQTT broker port.</p>
<p><b>--display</b></p>
<p>Open a window and display the sent out frames. This argument is only effective in stream mode.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show summary of options.</p>
<p><b>--debug</b></p>
<p>Debug mode toggle.</p> <h2>BUGS</h2>
<p>The upstreams BTS can be found at <b>https://github.com/DT42/BerryNet/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b>bn_darknet</b>(1), <b>bn_dashboard</b>(1), <b>bn_data_collector</b>(1)</p> <h2>AUTHOR</h2>
<p><b>Ying-Chun Liu</b> &lt;paulliu@debian.org&gt;</p>
<p>Wrote this manpage for the Debian system.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018 Ying-Chun Liu (PaulLiu) <br/>
</p>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-3.</p>
