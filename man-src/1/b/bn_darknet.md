---
title: "bn_darknet(1)"
name: "bn_darknet"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bn_darknet/"
description: "bn_darknet – program to analyse images from MQTT by darknet"
---

<p>bn_darknet – program to analyse images from MQTT by darknet</p> <h2>SYNOPSIS</h2>
<p>bn_darknet [--service_name SERVICE_NAME] [{-m | --model} MODEL] [{-l | --label} LABEL] [{-p | --model_package} MODEL_PACKAGE] [--draw]</p><p>bn_darknet [{-h | --help} | {--debug}]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>bn_darknet</b> command.</p>
<p>This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>bn_darknet</b> is a program that analyse images from MQTT by darknet engine.</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<p><b>--service_name </b><b></b><i>SERVICE_NAME</i></p>
<p>Human-readable service name for service management.</p>
<p><b>-m </b><b></b><i>MODEL</i>, <b>--model </b><b></b><i>MODEL</i></p>
<p>Model file path</p>
<p><b>-l </b><b></b><i>LABEL</i>, <b>--label </b><b></b><i>LABEL</i></p>
<p>Label file path</p>
<p><b>-p </b><b></b><i>MODEL_PACKAGE</i>, <b>--model_package </b><b></b><i>MODEL_PACKAGE</i></p>
<p>Model package name. Find model and label file paths automatically.</p>
<p><b>--draw</b></p>
<p>Draw bounding boxes on image in result</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show summary of options.</p>
<p><b>--debug</b></p>
<p>Debug mode toggle.</p> <h2>BUGS</h2>
<p>The upstreams BTS can be found at <b>https://github.com/DT42/BerryNet/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b>bn_camera</b>(1), <b>bn_dashboard</b>(1), <b>bn_data_collector</b>(1)</p> <h2>AUTHOR</h2>
<p><b>Ying-Chun Liu</b> &lt;paulliu@debian.org&gt;</p>
<p>Wrote this manpage for the Debian system.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018 Ying-Chun Liu (PaulLiu) <br/>
</p>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-3.</p>
