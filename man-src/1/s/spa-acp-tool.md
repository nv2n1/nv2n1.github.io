---
title: "spa-acp-tool(1)"
name: "spa-acp-tool"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spa-acp-tool/"
description: "spa-acp-tool – The PipeWire ALSA profile debugging utility"
---

<p>spa-acp-tool – The PipeWire ALSA profile debugging utility</p>
 <h2>SYNOPSIS</h2>
<pre><code>spa-acp-tool [OPTIONS] [COMMAND]</code></pre><h2>DESCRIPTION</h2>
<p>Debug tool for exercising the ALSA card profile probing code, without running PipeWire.</p>

<p>May be used to debug problems where PipeWire has incorrectly functioning ALSA card profiles.</p>
 <h2>OPTIONS</h2>
<p><b>-h | --help</b></p>
<p>Show help</p>
<p><b>-v | --verbose</b></p>
<p>Increase verbosity by one level</p>
<p><b>-c NUMBER | --card NUMBER</b></p>
<p>Select which card to probe</p>
<p><b>-p | --properties</b></p>
<p>Additional properties to pass to ACP, e.g. key=value ....</p> <h2>COMMANDS</h2>
<p><b>help | h</b></p>
<p>Show available commands</p>
<p><b>quit | q</b></p>
<p>Quit</p>
<p><b>card ID | c ID</b></p>
<p>Probe card</p>
<p><b>info | i</b></p>
<p>List card info</p>
<p><b>list | l</b></p>
<p>List all objects</p>
<p><b>list-verbose | lv</b></p>
<p>List all data</p>
<p><b>list-profiles [ID] | lpr [ID]</b></p>
<p>List profiles</p>
<p><b>set-profile ID | spr ID</b></p>
<p>Activate a profile</p>
<p><b>list-ports [ID] | lp [ID]</b></p>
<p>List ports</p>
<p><b>set-port ID | sp ID</b></p>
<p>Activate a port</p>
<p><b>list-devices [ID] | ld [ID]</b></p>
<p>List available devices</p>
<p><b>get-volume ID | gv ID</b></p>
<p>Get volume from device</p>
<p><b>set-volume ID VOL | v ID VOL</b></p>
<p>Set volume on device</p>
<p><b>inc-volume ID | v+ ID</b></p>
<p>Increase volume on device</p>
<p><b>dec-volume ID | v- ID</b></p>
<p>Decrease volume on device</p>
<p><b>get-mute ID | gm ID</b></p>
<p>Get mute state from device</p>
<p><b>set-mute ID VAL | sm ID VAL</b></p>
<p>Set mute on device</p>
<p><b>toggle-mute ID | m ID</b></p>
<p>Toggle mute on device</p> <h2>AUTHORS</h2>
<p>The PipeWire Developers &lt;https://gitlab.freedesktop.org/pipewire/pipewire/issues&gt;; PipeWire is available from &lt;https://pipewire.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pipewire/">pipewire</a>(1)</b></p>
