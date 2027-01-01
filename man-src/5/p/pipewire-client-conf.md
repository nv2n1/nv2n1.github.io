---
title: "pipewire-client.conf(5)"
name: "pipewire-client-conf"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pipewire-client-conf/"
description: "pipewire-client.conf – client.conf"
---

<p>pipewire-client.conf – client.conf</p> <h2>DESCRIPTION</h2>
<p>The PipeWire client configuration file.</p>
 <h2>SYNOPSIS</h2>
<p>$XDG_CONFIG_HOME/pipewire/client.conf</p><p>/etc/pipewire/client.conf</p><p>/usr/share/pipewire/client.conf</p><p>/usr/share/pipewire/client.conf.d/</p><p>/etc/pipewire/client.conf.d/</p><p>$XDG_CONFIG_HOME/pipewire/client.conf.d/</p><h2>DESCRIPTION</h2>
<p>Configuration for PipeWire native clients, and for PipeWire's ALSA plugin.</p>

<p>A PipeWire native client program selects the default config to load, and if nothing is specified, it usually loads client.conf.</p>

<p>The configuration file format and lookup logic is the same as for <b><a href="/docs/linux/man/5-pipewire-conf/">pipewire.conf</a>(5)</b>.</p>

<p>Drop-in configuration files client.conf.d/*.conf can be used, and are recommended. See <b><a href="/docs/linux/man/5-pipewire-conf/">pipewire.conf</a>(5)</b>.</p> <h2>CONFIGURATION FILE SECTIONS</h2>
<p><b>stream.properties</b></p>
<p>Configures options for native client streams.</p>
<p><b>stream.rules</b></p>
<p>Configures rules for native client streams.</p>
<p><b>alsa.properties</b></p>
<p>ALSA client configuration.</p>
<p><b>alsa.rules</b></p>
<p>ALSA client match rules.</p>
<p>In addition, the PipeWire context configuration sections may also be specified, see <b><a href="/docs/linux/man/5-pipewire-conf/">pipewire.conf</a>(5)</b>.</p> <h2>STREAM PROPERTIES</h2>
<p>The client configuration files contain a stream.properties section that configures the options for client streams:</p>

<pre># ~/.config/pipewire/client.conf.d/custom.conf
stream.properties = {
    #node.latency = 1024/48000
    #node.autoconnect = true
    #resample.disable = false
    #resample.quality = 4
    #resample.window = exp # blackman kaiser
    #resample.cutoff = 0.0
    #resample.n-taps = 0
    #resample.param.exp.A = 0.0
    #resample.param.blackman.alpha = 0.0
    #resample.param.kaiser.alpha = 0.0
    #resample.param.kaiser.stopband-attenuation = 0.0
    #resample.param.kaiser.transition-bandwidth = 0.0
    #monitor.channel-volumes = false
    #channelmix.disable = false
    #channelmix.min-volume = 0.0
    #channelmix.max-volume = 10.0
    #channelmix.normalize = false
    #channelmix.lock-volume = false
    #channelmix.mix-lfe = true
    #channelmix.upmix = true
    #channelmix.upmix-method = psd  # none, simple
    #channelmix.lfe-cutoff = 150.0
    #channelmix.fc-cutoff  = 12000.0
    #channelmix.rear-delay = 12.0
    #channelmix.stereo-widen = 0.0
    #channelmix.hilbert-taps = 0
    #dither.noise = 0
    #dither.method = none # rectangular, triangular, triangular-hf, wannamaker3, shaped5
    #debug.wav-path = &quot;&quot;
}
</pre>
<p>Some of the properties refer to different aspects of the stream:</p>

<ul> <li>General stream properties to identify the stream.</li> <li>General stream properties to classify the stream.</li> <li>How it is going to be scheduled by the graph.</li> <li>How it is going to be linked by the session manager.</li> <li>How the internal processing will be done.</li> <li>Properties to configure the media format.</li>
</ul>
<p>A list of object properties that can be applied to streams can be found in <b>pipewire-props(7) Common Node Properties</b> and <b>pipewire-props(7) Audio Adapter Properties</b></p> <h2>STREAM RULES</h2>
<p>You can add <b>match rules, see <a href="/docs/linux/man/1-pipewire/">pipewire</a>(1)</b> to set properties for certain streams and filters.</p>

<p>stream.rules and filter.rules provides an update-props action that takes an object with properties that are updated on the node object of the stream and filter.</p>

<p>Add a stream.rules or filter.rules section in the config file like this:</p>

<pre># ~/.config/pipewire/client.conf.d/custom.conf
stream.rules = [
    {
        matches = [
            {
                # all keys must match the value. ! negates. ~ starts regex.
                application.process.binary = &quot;firefox&quot;
            }
        ]
        actions = {
            update-props = {
                node.name = &quot;My Name&quot;
            }
        }
    }
]</pre>
<p>Will set the node.name of Firefox to &quot;My Name&quot;.</p> <h2>ALSA CLIENT PROPERTIES</h2><p> An alsa.properties section can be added to configure client applications that connect via the PipeWire ALSA plugin.</p>

<pre># ~/.config/pipewire/client.conf.d/custom.conf
alsa.properties = {
    #alsa.deny = false
    #alsa.format = 0
    #alsa.rate = 0
    #alsa.channels = 0
    #alsa.period-bytes = 0
    #alsa.buffer-bytes = 0
    #alsa.volume-method = cubic         # linear, cubic
}</pre>
<p><b>alsa.deny </b></p>
<p>Denies ALSA access for the client. Useful in rules or PIPEWIRE_ALSA environment variable.</p>
<p><b>alsa.format </b></p>
<p>The ALSA format to use for the client. This is an ALSA format name. default 0, which is to allow all formats.</p>
<p><b>alsa.rate </b></p>
<p>The samplerate to use for the client. The default is 0, which is to allow all rates.</p>
<p><b>alsa.channels </b></p>
<p>The number of channels for the client. The default is 0, which is to allow any number of channels.</p>
<p><b>alsa.period-bytes </b></p>
<p>The number of bytes per period. The default is 0 which is to allow any number of period bytes.</p>
<p><b>alsa.buffer-bytes </b></p>
<p>The number of bytes in the alsa buffer. The default is 0, which is to allow any number of bytes.</p>
<p><b>alsa.volume-method = cubic | linear</b></p>
<p>This controls the volume curve used on the ALSA mixer. Possible values are cubic and linear. The default is to use cubic.</p> <h2>ALSA CLIENT RULES</h2><p> It is possible to set ALSA client specific properties by using <b>Match rules, see <a href="/docs/linux/man/1-pipewire/">pipewire</a>(1)</b>. You can set any of the above ALSA properties or any of the stream.properties.</p>
 <h3>Example</h3>
<pre># ~/.config/pipewire/client.conf.d/custom.conf
alsa.rules = [
    {   matches = [ { application.process.binary = &quot;resolve&quot; } ]
        actions = {
            update-props = {
                alsa.buffer-bytes = 131072
            }
        }
    }
]</pre> <h2>ENVIRONMENT VARIABLES</h2>
<p>See <b><a href="/docs/linux/man/1-pipewire/">pipewire</a>(1)</b> for common environment variables. Many of these also apply to client applications.</p>

<p>The environment variables also influence ALSA applications that are using PipeWire's ALSA plugin.</p>

<p><b>PIPEWIRE_ALSA </b></p>
<p>This can be an object with properties from alsa.properties or stream.properties that will be used to construct the client and streams.</p>
<p>For example:</p>

<pre>PIPEWIRE_ALSA='{ alsa.buffer-bytes=16384 node.name=foo }' aplay ...
</pre>
<p> <br/> Starts aplay with custom properties.</p> <p><b>PIPEWIRE_NODE </b></p>
<p>Instructs the ALSA client to link to a particular sink or source object.serial or node.name.</p>
<p>For example:</p>

<pre>PIPEWIRE_NODE=alsa_output.pci-0000_00_1b.0.analog-stereo aplay ...
</pre>
<p> <br/> Makes aplay play on the give audio sink.</p> <h2>AUTHORS</h2>
<p>The PipeWire Developers &lt;https://gitlab.freedesktop.org/pipewire/pipewire/issues&gt;; PipeWire is available from &lt;https://pipewire.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b>libpipewire-module-protocol-pulse(7)</b>, <b><a href="/docs/linux/man/5-pipewire-conf/">pipewire.conf</a>(5)</b>, <b>pipewire-pulse(1)</b>, <b>pipewire-pulse-modules(7)</b></p>
