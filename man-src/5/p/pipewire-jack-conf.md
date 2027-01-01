---
title: "pipewire-jack.conf(5)"
name: "pipewire-jack-conf"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pipewire-jack-conf/"
description: "pipewire-jack.conf – jack.conf"
---

<p>pipewire-jack.conf – jack.conf</p> <h2>DESCRIPTION</h2>
<p>The PipeWire JACK client configuration file.</p>
 <h2>SYNOPSIS</h2>
<p>$XDG_CONFIG_HOME/pipewire/jack.conf</p><p>/etc/pipewire/jack.conf</p><p>/usr/share/pipewire/jack.conf</p><p>/usr/share/pipewire/jack.conf.d/</p><p>/etc/pipewire/jack.conf.d/</p><p>$XDG_CONFIG_HOME/pipewire/jack.conf.d/</p><h2>DESCRIPTION</h2>
<p>Configuration for PipeWire JACK clients.</p>

<p>The configuration file format and lookup logic is the same as for <b><a href="/docs/linux/man/5-pipewire-conf/">pipewire.conf</a>(5)</b>.</p>

<p>Drop-in configuration files jack.conf.d/*.conf can be used, and are recommended. See <b><a href="/docs/linux/man/5-pipewire-conf/">pipewire.conf</a>(5)</b>.</p> <h2>CONFIGURATION FILE SECTIONS</h2>
<p><b>jack.properties</b></p>
<p>JACK client configuration.</p>
<p><b>jack.rules</b></p>
<p>JACK client match rules.</p>
<p>In addition, the PipeWire context configuration sections may also be specified, see <b><a href="/docs/linux/man/5-pipewire-conf/">pipewire.conf</a>(5)</b>.</p> <h2>JACK PROPERTIES</h2>
<p>The configuration file can contain an extra JACK specific section called jack.properties like this:</p>

<pre># ~/.config/pipewire/jack.conf.d/custom.conf
jack.properties = {
    #rt.prio             = 88
    #node.latency        = 1024/48000
    #node.lock-quantum   = true
    #node.force-quantum  = 0
    #jack.show-monitor   = true
    #jack.merge-monitor  = true
    #jack.show-midi      = true
    #jack.short-name     = false
    #jack.filter-name    = false
    #jack.filter-char    = &quot; &quot;
    #
    # allow:           Don't restrict self connect requests
    # fail-external:   Fail self connect requests to external ports only
    # ignore-external: Ignore self connect requests to external ports only
    # fail-all:        Fail all self connect requests
    # ignore-all:      Ignore all self connect requests
    #jack.self-connect-mode  = allow
    #jack.locked-process     = true
    #jack.default-as-system  = false
    #jack.fix-midi-events    = true
    #jack.global-buffer-size = false
    #jack.passive-links      = false
    #jack.max-client-ports   = 768
    #jack.fill-aliases       = false
    #jack.writable-input     = false
    #jack.flag-midi2         = false
}
</pre>
<p>See stream.properties in <b>pipewire-client.conf(5)</b> for an explanation of the generic node properties.</p>

<p>It is also possible to have per-client settings, see Match Rules below.</p>

<p><b>rt.prio </b></p>
<p>To limit the realtime priority that jack clients can acquire.</p>
<p><b>node.latency </b></p>
<p>To force a specific minimum buffer size for the JACK applications, configure:</p>
<pre>node.latency = 1024/48000
</pre>
<p> <br/> This configures a buffer-size of 1024 samples at 48KHz. If the graph is running at a different sample rate, the buffer-size will be adjusted accordingly.</p> <p><b>node.lock-quantum </b></p>
<p>To make sure that no automatic quantum is changes while JACK applications are running, configure:</p>
<pre>node.lock-quantum = true
</pre>
<p> <br/> The quantum can then only be changed by metadata or when an application is started with node.force-quantum. JACK Applications will also be able to use jack_set_buffersize() to override the quantum.</p> <p><b>node.force-quantum </b></p>
<p>To force the quantum to a certain value and avoid changes to it:</p>
<pre>node.force-quantum = 1024
</pre>
<p> <br/> The quantum can then only be changed by metadata or when an application is started with node.force-quantum (or JACK applications that use jack_set_buffersize() to override the quantum).</p> <p><b>jack.show-monitor </b></p>
<p>Show the Monitor client and its ports.</p>
<p><b>jack.merge-monitor </b></p>
<p>Exposes the capture ports and monitor ports on the same JACK device client. This is how JACK presents monitor ports to the clients. The default is however <i>not</i> to merge them together because this results in more user friendly user interfaces, usually. An extra client with a Monitor suffix is created that contains the monitor ports.</p>
<p>For example, this is (part of) the output of jack_lsp with the default setting (jack.merge-monitor = false):</p>

<p>Compare:</p>

<p>jack.merge-monitor = true jack.merge-monitor = false Built-in Audio Analog Stereo:playback_FL Built-in Audio Analog Stereo:playback_FL Built-in Audio Analog Stereo:monitor_FL Built-in Audio Analog Stereo Monitor:monitor_FL Built-in Audio Analog Stereo:playback_FR Built-in Audio Analog Stereo:playback_FR Built-in Audio Analog Stereo:monitor_FR Built-in Audio Analog Stereo Monitor:monitor_FR</p> <p><b>jack.show-midi </b></p>
<p>Show the MIDI clients and their ports.</p>
<p><b>jack.short-name </b></p>
<p>To use shorter names for the device client names use jack.short-name = true. Compare:</p>
<p>jack.short-name = true jack.short-name = false HDA Intel PCH:playback_FL Built-in Audio Analog Stereo:playback_FL HDA Intel PCH Monitor:monitor_FL Built-in Audio Analog Stereo Monitor:monitor_FL HDA Intel PCH:playback_FR Built-in Audio Analog Stereo:playback_FR HDA Intel PCH Monitor:monitor_FR Built-in Audio Analog Stereo Monitor:monitor_FR</p> <p><b>jack.filter-name </b></p>  <p><b>jack.filter-char </b></p>
<p>Will replace all special characters with jack.filter-char. For clients the special characters are ()[].:*$ and for ports they are ()[].*$. Use this option when a client is not able to deal with the special characters. (and older version of PortAudio was known to use the client and port names as a regex, and thus failing when there are regex special characters in the name).</p>
<p><b>jack.self-connect-mode </b></p>
<p>Restrict a client from making connections to and from itself. Possible values and their meaning are summarized as:</p>
<p>Value Behavior allow Don't restrict self connect requests. fail-external Fail self connect requests to external ports only. ignore-external Ignore self connect requests to external ports only. fail-all Fail all self connect requests. ignore-all Ignore all self connect requests.</p> <p><b>jack.locked-process </b></p>
<p>Make sure the process and callbacks can not be called at the same time. This is the normal operation but it can be disabled in case a specific client can handle this.</p>
<p><b>jack.default-as-system </b></p>
<p>Name the default source and sink as system and number the ports to maximize compatibility with JACK programs.</p>
<p>jack.default-as-system = false jack.default-as-system = true HDA Intel PCH:playback_FL system:playback_1 HDA Intel PCH Monitor:monitor_FL system:monitor_1 HDA Intel PCH:playback_FR system:playback_2 HDA Intel PCH Monitor:monitor_FR system:monitor_2</p> <p><b>jack.fix-midi-events </b></p>
<p>Fix NoteOn events with a 0 velocity to NoteOff. This is standard behaviour in JACK and is thus enabled by default to maximize compatibility. Especially LV2 plugins do not allow NoteOn with 0 velocity.</p>
<p><b>jack.global-buffer-size </b></p>
<p>When a client has this option, buffersize changes will be applied globally and permanently for all PipeWire clients using the metadata.</p>
<p><b>jack.passive-links </b></p>
<p>Makes JACK clients make passive links. This option only works when the server link-factory was configured with the allow.link.passive option.</p>
<p><b>jack.max-client-ports </b></p>
<p>Limit the number of allowed ports per client to this value.</p>
<p><b>jack.fill-aliases </b></p>
<p>Automatically set the port alias1 and alias2 on the ports.</p>
<p><b>jack.writable-input </b></p>
<p>Makes the input buffers writable. This is the default because some JACK clients write to the input buffer. This however can cause corruption in other clients when they are also reading from the buffer.</p>
<p>Set this to true to avoid buffer corruption if you are only dealing with non-buggy clients.</p> <p><b>jack.flag-midi2 </b></p>
<p>Use the new JACK MIDI2 port flag on MIDI2 (UMP) ports. This is disabled by default because most JACK apps don't know about this flag yet and refuse to show the port.</p>
<p>Set this to true for applications that know how to handle MIDI2 ports.</p> <h2>MATCH RULES</h2><p> jack.rules provides an update-props action that takes an object with properties that are updated on the client and node object of the jack client.</p>

<p>Add a jack.rules section in the config file like this:</p>

<pre># ~/.config/pipewire/jack.conf.d/custom.conf
jack.rules = [
    {
        matches = [
            {
                # all keys must match the value. ! negates. ~ starts regex.
                application.process.binary = &quot;jack_simple_client&quot;
            }
        ]
        actions = {
            update-props = {
                node.latency = 512/48000
            }
        }
    }
    {
        matches = [
            {
                client.name = &quot;catia&quot;
            }
        ]
        actions = {
            update-props = {
                jack.merge-monitor = true
            }
        }
    }
]</pre>
<p> <br/> Will set the latency of jack_simple_client to 512/48000 and makes Catia see the monitor client merged with the playback client.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>See <b><a href="/docs/linux/man/1-pipewire/">pipewire</a>(1)</b> for common environment variables. Many of these also apply to JACK client applications.</p>

<p>Environment variables can be used to control the behavior of the PipeWire JACK client library.</p>

<p><b>PIPEWIRE_NOJACK </b></p>  <p><b>PIPEWIRE_INTERNAL </b></p>
<p>When any of these variables is set, the JACK client library will refuse to open a client. The PIPEWIRE_INTERNAL variable is set by the PipeWire main daemon to avoid self connections.</p>
<p><b>PIPEWIRE_PROPS </b></p>
<p>Adds/overrides the properties specified in the jack.conf file. Check out the output of this:</p>
<pre>&gt; PIPEWIRE_PROPS='{ jack.short-name=true jack.merge-monitor=true }' jack_lsp
...
HDA Intel PCH:playback_FL
HDA Intel PCH:monitor_FL
HDA Intel PCH:playback_FR
HDA Intel PCH:monitor_FR
...
</pre> <p><b>PIPEWIRE_LATENCY </b></p> 

<pre>PIPEWIRE_LATENCY=&lt;samples&gt;/&lt;rate&gt; &lt;application&gt;
</pre>
<p> <br/> A quick way to configure the maximum buffer-size for a client. It will run this client with the specified buffer-size (or smaller).</p>

<p>PIPEWIRE_LATENCY=256/48000 jack_lsp is equivalent to PIPEWIRE_PROPS='{ node.latency=256/48000 }' jack_lsp</p>

<p>A better way to start a jack session in a specific buffer-size is to force it with:</p>

<pre>pw-metadata -n settings 0 clock.force-quantum &lt;quantum&gt;
</pre>
<p> <br/> This always works immediately and the buffer size will not change until the quantum is changed back to 0.</p> <p><b>PIPEWIRE_RATE </b></p> 

<pre>PIPEWIRE_RATE=1/&lt;rate&gt; &lt;application&gt;
</pre>
<p>A quick way to configure the rate of the graph. It will try to switch the samplerate of the graph. This can usually only be done with the graph is idle and the rate is part of the allowed sample rates.</p>

<p>PIPEWIRE_RATE=1/48000 jack_lsp is equivalent to PIPEWIRE_PROPS='{ node.rate=1/48000 }' jack_lsp</p>

<p>A better way to start a jack session in a specific rate is to force the rate with:</p>

<pre>pw-metadata -n settings 0 clock.force-rate &lt;rate&gt;
</pre>
<p> <br/> This always works and the samplerate does not need to be in the allowed rates. The rate will also not change until it is set back to 0.</p> <p><b>PIPEWIRE_QUANTUM </b></p> 

<pre>PIPEWIRE_QUANTUM=&lt;buffersize&gt;/&lt;rate&gt; &lt;application&gt;
</pre>
<p>Is similar to using PIPEWIRE_LATENCY=&lt;buffersize&gt;/&lt;rate&gt; and PIPEWIRE_RATE=1/&lt;rate&gt; (see above), except that it is not just a suggestion but it actively <i>forces</i> the graph to change the rate and quantum. It can be used to set both a buffersize and samplerate at the same time.</p>

<p>When 2 applications force a quantum, the last one wins. When the winning app is stopped, the quantum of the previous app is restored.</p> <p><b>PIPEWIRE_LINK_PASSIVE </b></p> 

<pre>PIPEWIRE_LINK_PASSIVE=true qjackctl
</pre>
<p> <br/> Make this client create passive links only. All links created by the client will be marked passive and will not keep the sink/source busy.</p>

<p>You can use this to link filters to devices. When there is no client connected to the filter, only passive links remain between the filter and the device and the device will become idle and suspended.</p> <p><b>PIPEWIRE_NODE </b></p> 

<pre>PIPEWIRE_NODE=&lt;id&gt; &lt;application&gt;
</pre>
<p> <br/> Will sort the ports so that only the ports of the node with &lt;id&gt; are listed. You can use this to force an application to only deal with the ports of a certain node, for example when auto connecting.</p> <h2>AUTHORS</h2>
<p>The PipeWire Developers &lt;https://gitlab.freedesktop.org/pipewire/pipewire/issues&gt;; PipeWire is available from &lt;https://pipewire.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b>pw-jack(1)</b>, <b><a href="/docs/linux/man/5-pipewire-conf/">pipewire.conf</a>(5)</b></p>
