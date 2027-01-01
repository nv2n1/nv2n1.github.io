---
title: "pw-link(1)"
name: "pw-link"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pw-link/"
description: "pw-link – The PipeWire Link Command"
---

<p>pw-link – The PipeWire Link Command</p>
 <h2>SYNOPSIS</h2>
<p>pw-link [options] -o|-i|-l|-t [out-pattern] [in-pattern]</p><p>pw-link [options] output input</p><p>pw-link [options] -d output input</p><p>pw-link [options] -d link-id</p><h2>DESCRIPTION</h2>
<p>List, create and destroy links between PipeWire ports.</p>
 <h2>COMMON OPTIONS</h2>
<p><b>-r | --remote=NAME</b></p>
<p>The name the <i>remote</i> instance to monitor. If left unspecified, a connection is made to the default PipeWire instance.</p>
<p><b>-h | --help</b></p>
<p>Show help.</p>
<p><b>--version</b></p>
<p>Show version information.</p> <h2>LISTING PORTS AND LINKS</h2>
<p>Specify one of -o, -i or -l to list the matching optional input and output ports and their links.</p>

<p><b>-o | --output</b></p>
<p>List output ports</p>
<p><b>-i | --input</b></p>
<p>List input ports</p>
<p><b>-l | --links</b></p>
<p>List links</p>
<p><b>-t | --latency</b></p>
<p>List port latencies</p>
<p><b>-m | --monitor</b></p>
<p>Monitor links and ports. <b>pw-link</b> will not exit but monitor and print new and destroyed ports or links.</p>
<p><b>-I | --id</b></p>
<p>List IDs. Also list the unique link and port ids.</p>
<p><b>-v | --verbose</b></p>
<p>Verbose port properties. Also list the port-object-path and the port-alias.</p> <h2>CONNECTING PORTS</h2>
<p>Without any list option (-i, -o or -l), the given ports will be linked. Valid port specifications are:</p>

<p><i>port-id</i></p>

<p>As obtained with the -I option when listing ports.</p>

<p><i>node-name:port-name</i></p>

<p>As obtained when listing ports.</p>

<p><i>port-object-path</i></p>

<p>As obtained from the first alternative name for the port when listing them with the -v option.</p>

<p><i>port-alias</i></p>

<p>As obtained from the second alternative name for the ports when listing them with the -v option.</p>

<p>Extra options when linking can be given:</p>

<p><b>-L | --linger</b></p>
<p>Linger. Will create a link that exists after <b>pw-link</b> is destroyed. This is the default behaviour, unless the -m option is given.</p>
<p><b>-P | --passive</b></p>
<p>Passive link. A passive link will keep both nodes it links inactive unless another non-passive link is activating the nodes. You can use this to link a sink to a filter and have them both suspended when nothing else is linked to either of them.</p>
<p><b>-p | --props=PROPS</b></p>
<p>Properties as JSON object. Give extra properties when creaing the link.</p> <h2>DISCONNECTING PORTS</h2>
<p>When the -d option is given, an existing link between port is destroyed.</p>

<p>To disconnect port, a single <i>link-id</i>, as obtained when listing links with the -I option, or two port specifications can be given. See the connecting ports section for valid port specifications.</p>

<p><b>-d | --disconnect</b></p>
<p>Disconnect ports</p> <h2>EXAMPLES</h2>
<p><b>pw-link</b> -iol</p>

<p>List all port and their links.</p>

<p><b>pw-link</b> -lm</p>

<p>List all links and monitor changes until <b>pw-link</b> is stopped.</p>

<p><b>pw-link</b> paplay:output_FL alsa_output.pci-0000_00_1b.0.analog-stereo:playback_FL</p>

<p>Link the given output port to the input port.</p>

<p><b>pw-link</b> -lI</p>

<p>List links and their Id.</p>

<p><b>pw-link</b> -d 89</p>

<p>Destroy the link with id 89.</p>
 <h2>AUTHORS</h2>
<p>The PipeWire Developers &lt;https://gitlab.freedesktop.org/pipewire/pipewire/issues&gt;; PipeWire is available from &lt;https://pipewire.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pipewire/">pipewire</a>(1)</b>, <b><a href="/docs/linux/man/1-pw-cli/">pw-cli</a>(1)</b></p>
