---
title: "pipewire-pulse.conf(5)"
name: "pipewire-pulse-conf"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pipewire-pulse-conf/"
description: "pipewire-pulse.conf – pipewire-pulse.conf"
---

<p>pipewire-pulse.conf – pipewire-pulse.conf</p> <h2>DESCRIPTION</h2>
<p>The PipeWire Pulseaudio server configuration file</p>
 <h2>SYNOPSIS</h2>
<p>$XDG_CONFIG_HOME/pipewire/pipewire-pulse.conf</p><p>/etc/pipewire/pipewire-pulse.conf</p><p>/usr/share/pipewire/pipewire-pulse.conf</p><p>/usr/share/pipewire/pipewire-pulse.conf.d/</p><p>/etc/pipewire/pipewire-pulse.conf.d/</p><p>$XDG_CONFIG_HOME/pipewire/pipewire-pulse.conf.d/</p><h2>DESCRIPTION</h2>
<p>Configuration for PipeWire's PulseAudio-compatible daemon.</p>

<p>The configuration file format and lookup logic is the same as for <b><a href="/docs/linux/man/5-pipewire-conf/">pipewire.conf</a>(5)</b>.</p>

<p>Drop-in configuration files pipewire-pulse.conf.d/*.conf can be used, and are recommended. See <b><a href="/docs/linux/man/5-pipewire-conf/">pipewire.conf</a>(5)</b>.</p> <h2>CONFIGURATION FILE SECTIONS</h2>
<p><b>stream.properties</b></p>
<p>Dictionary. These properties configure the PipeWire Pulseaudio server properties.</p>
<p><b>stream.rules</b></p>
<p>Dictionary. These properties configure the PipeWire Pulseaudio server properties.</p>
<p><b>pulse.properties</b></p>
<p>Dictionary. These properties configure the PipeWire Pulseaudio server properties.</p>
<p><b>pulse.cmd</b></p>
<p>Array of dictionaries. A set of commands to be executed on startup.</p>
<p><b>pulse.rules</b></p>
<p>Array of dictionaries. A set of match rules and actions to apply to clients.</p>
<p>See <b>libpipewire-module-protocol-pulse(7)</b> for the detailed description.</p>

<p>In addition, the PipeWire context configuration sections may also be specified, see <b><a href="/docs/linux/man/5-pipewire-conf/">pipewire.conf</a>(5)</b>.</p> <h2>STREAM PROPERTIES</h2>
<p>The stream.properties section contains properties for streams created by the pipewire-pulse server.</p>

<p>Available options are described in <b>pipewire-client.conf(5) stream.properties</b>.</p>

<p>Some of these properties map to the PulseAudio /etc/pulse/default.pa config entries as follows:</p>

<p>PulseAudio PipeWire Notes remixing-use-all-sink-channels channelmix.upmix remixing-produce-lfe channelmix.lfe-cutoff Set to &gt; 0 to enable remixing-consume-lfe channelmix.mix-lfe lfe-crossover-freq channelmix.lfe-cutoff</p>
 <h3>Example</h3>
<pre># ~/.config/pipewire/pipewire-pulse.conf.d/custom.conf
stream.properties = {
    #node.latency = 1024/48000
    #node.autoconnect = true
    #resample.disable = false
    #resample.quality = 4
    #monitor.channel-volumes = false
    #channelmix.disable = false
    #channelmix.min-volume = 0.0
    #channelmix.max-volume = 10.0
    #channelmix.normalize = false
    #channelmix.mix-lfe = true
    #channelmix.upmix = true
    #channelmix.upmix-method = psd  # none, simple
    #channelmix.lfe-cutoff = 150.0
    #channelmix.fc-cutoff = 12000.0
    #channelmix.rear-delay = 12.0
    #channelmix.stereo-widen = 0.0
    #channelmix.hilbert-taps = 0
    #dither.noise = 0
    #dither.method = none # rectangular, triangular, triangular-hf, wannamaker3, shaped5
    #debug.wav-path = &quot;&quot;
}</pre> <h2>STREAM RULES</h2>
<p>The stream.rules section works the same as <b>pipewire-client.conf(5) stream.rules</b>.</p> <h2>PULSEAUDIO PROPERTIES</h2><p> For pulse.properties section, see <b>libpipewire-module-protocol-pulse(7)</b> for available options.</p> <h2>PULSEAUDIO RULES</h2><p> For each client, a set of rules can be written in pulse.rules section to configure quirks of the client or to force some pulse specific stream configuration.</p>

<p>The general look of this section is as follows and follows the layout of <b>match rules, see <a href="/docs/linux/man/1-pipewire/">pipewire</a>(1)</b>.</p>

<p>See <b>libpipewire-module-protocol-pulse(7)</b> for available options.</p>
 <h3>Example</h3>
<pre># ~/.config/pipewire/pipewire-pulse.conf.d/custom.conf
pulse.rules = [
    {
        # skype does not want to use devices that don't have an S16 sample format.
        matches = [
             { application.process.binary = &quot;teams&quot; }
             { application.process.binary = &quot;teams-insiders&quot; }
             { application.process.binary = &quot;skypeforlinux&quot; }
        ]
        actions = { quirks = [ force-s16-info ] }
    }
    {
        # speech dispatcher asks for too small latency and then underruns.
        matches = [ { application.name = &quot;~speech-dispatcher*&quot; } ]
        actions = {
            update-props = {
                pulse.min.req          = 1024/48000     # 21ms
                pulse.min.quantum      = 1024/48000     # 21ms
            }
        }
    }
]</pre> <h2>PULSEAUDIO COMMANDS</h2>
<p>As part of the server startup procedure you can execute some additional commands with the pulse.cmd section in pipewire-pulse.conf.</p>

<pre># ~/.config/pipewire/pipewire-pulse.conf.d/custom.conf
pulse.cmd = [
    { cmd = &quot;load-module&quot; args = &quot;module-always-sink&quot; flags = [ ] }
    { cmd = &quot;load-module&quot; args = &quot;module-switch-on-connect&quot; }
    { cmd = &quot;load-module&quot; args = &quot;module-gsettings&quot; flags = [ &quot;nofail&quot; ] }
]
...</pre>
<p>Additional commands can also be run via the <b>context.exec section, see <a href="/docs/linux/man/5-pipewire-conf/">pipewire.conf</a>(5)</b>.</p>

<p>Supported commands:</p>

<p><b>load-module </b></p>
<p>Load the specified Pulseaudio module on startup, as if using <b><a href="/docs/linux/man/1-pactl/">pactl</a>(1)</b> to load the module.</p> <h2>PULSEAUDIO MODULES</h2>
<p>For contents of section pulse.modules, see <b>pipewire-pulse-modules(7)</b>.</p>
 <h2>AUTHORS</h2>
<p>The PipeWire Developers &lt;https://gitlab.freedesktop.org/pipewire/pipewire/issues&gt;; PipeWire is available from &lt;https://pipewire.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b>libpipewire-module-protocol-pulse(7)</b>, <b><a href="/docs/linux/man/5-pipewire-conf/">pipewire.conf</a>(5)</b>, <b>pipewire-pulse(1)</b>, <b>pipewire-pulse-modules(7)</b></p>
