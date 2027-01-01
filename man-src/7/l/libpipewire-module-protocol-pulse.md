---
title: "libpipewire-module-protocol-pulse(7)"
name: "libpipewire-module-protocol-pulse"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-protocol-pulse/"
description: "libpipewire-module-protocol-pulse – Protocol Pulse"
---

<p>libpipewire-module-protocol-pulse – Protocol Pulse</p> <h2>DESCRIPTION</h2>
<p>This module implements a complete PulseAudio server on top of PipeWire.</p>

<p>This is only the server implementation, client are expected to use the original PulseAudio client library. This provides a high level of compatibility with existing applications; in fact, all usual PulseAudio tools such as pavucontrol, pactl, pamon, paplay should continue to work as they did before.</p>

<p>This module is usually loaded as part of a standalone pipewire process, called pipewire-pulse, with the pipewire-pulse.conf config file.</p>

<p>The pulse server implements a sample cache that is otherwise not available in PipeWire.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-protocol-pulse</p>
 <h2>MODULE OPTIONS</h2>
<p>The module arguments can be the contents of the pulse.properties but it is recommended to make a separate pulse.properties section in the config file so that overrides can be done.</p>
 <h2>PULSE.PROPERTIES</h2>
<p>A config section with server properties can be given.</p>

<pre># ~/.config/pipewire/pipewire-pulse.conf.d/custom.conf
pulse.properties = {
    # the addresses this server listens on
    server.address = [
        &quot;unix:native&quot;
        #&quot;unix:/tmp/something&quot;              # absolute paths may be used
        #&quot;tcp:4713&quot;                         # IPv4 and IPv6 on all addresses
        #&quot;tcp:[::]:9999&quot;                    # IPv6 on all addresses
        #&quot;tcp:127.0.0.1:8888&quot;               # IPv4 on a single address
        #
        #{ address = &quot;tcp:4713&quot;             # address
        #  max-clients = 64                 # maximum number of clients
        #  listen-backlog = 32              # backlog in the server listen queue
        #  client.access = &quot;restricted&quot;     # permissions for clients
        #}
    ]
    #server.dbus-name       = &quot;org.pulseaudio.Server&quot;
    #pulse.allow-module-loading = true
    #pulse.min.req          = 256/48000     # 5.3ms
    #pulse.default.req      = 960/48000     # 20 milliseconds
    #pulse.min.frag         = 256/48000     # 5.3ms
    #pulse.default.frag     = 96000/48000   # 2 seconds
    #pulse.default.tlength  = 96000/48000   # 2 seconds
    #pulse.min.quantum      = 256/48000     # 5.3ms
    #pulse.default.format   = F32
    #pulse.default.position = [ FL FR ]
    #pulse.idle.timeout     = 0
}
pulse.properties.rules = [
    {   matches = [ { cpu.vm.name = !null } ]
        actions = {
            update-props = {
                # These overrides are only applied when running in a vm.
                pulse.min.quantum = 1024/48000      # 22ms
            }
        }
    }
]</pre> <h3>Connection options</h3>
<pre>...
server.address = [
    &quot;unix:native&quot;
    # &quot;tcp:4713&quot;
]
...</pre>
<p>The addresses the server listens on when starting. Uncomment the tcp:4713 entry to also make the server listen on a tcp socket. This is equivalent to loading libpipewire-module-native-protocol-tcp.</p>

<p>There is also a slightly more verbose syntax with more options:</p>

<pre>....
server.address = [
  {  address = &quot;tcp:4713&quot;             # address
     max-clients = 64                 # maximum number of clients
     listen-backlog = 32              # backlog in the server listen queue
     client.access = &quot;restricted&quot;     # permissions for clients
  }
....</pre>
<p>Use client.access to use one of the access methods to restrict the permissions given to clients connected via this address.</p>

<p>By default network access is given the &quot;restricted&quot; permissions. The session manager is responsible for assigning permission to clients with restricted permissions (usually read-only permissions).</p>

<pre>server.dbus-name       = &quot;org.pulseaudio.Server&quot;</pre>
<p>The DBus name to reserve for the server. If you have multiple servers, you might want to change the name.</p>

<pre>pulse.allow-module-loading = true</pre>
<p>By default, clients are allowed to load and unload modules. You can disable this feature with this option.</p>
 <h3>Playback buffering options</h3>
<pre>pulse.min.req = 256/48000              # 5.3ms</pre>
<p>The minimum amount of data to request for clients. The client requested values will be clamped to this value. Lowering this value together with tlength can decrease latency if the client wants this, but increase CPU overhead.</p>

<pre>pulse.default.req = 960/48000          # 20 milliseconds</pre>
<p>The default amount of data to request for clients. If the client does not specify any particular value, this default will be used. Lowering this value together with tlength can decrease latency but increase CPU overhead.</p>

<pre>pulse.default.tlength = 96000/48000    # 2 seconds</pre>
<p>The target amount of data to buffer on the server side. If the client did not specify a value, this default will be used. Lower values can decrease the latency.</p>
 <h3>Record buffering options</h3>
<pre>pulse.min.frag = 256/48000             # 5.3ms</pre>
<p>The minimum allowed size of the capture buffer before it is sent to a client. The requested value of the client will be clamped to this. Lowering this value can reduce latency at the expense of more CPU usage.</p>

<pre>pulse.default.frag = 96000/48000       # 2 seconds</pre>
<p>The default size of the capture buffer before it is sent to a client. If the client did not specify any value, this default will be used. Lowering this value can reduce latency at the expense of more CPU usage.</p>
 <h3>Scheduling options</h3>
<pre>pulse.min.quantum = 256/48000          # 5.3ms</pre>
<p>The minimum quantum (buffer size in samples) to use for pulseaudio clients. This value is calculated based on the frag and req/tlength for record and playback streams respectively and then clamped to this value to ensure no pulseaudio client asks for too small quantums. Lowering this value might decrease latency at the expense of more CPU usage.</p>
 <h3>Format options</h3>
<pre>pulse.default.format = F32</pre>
<p>Some modules will default to this format when no other format was given. This is equivalent to the PulseAudio default-sample-format option in /etc/pulse/daemon.conf.</p>

<pre>pulse.default.position = [ FL FR ]</pre>
<p>Some modules will default to this channelmap (with its number of channels). This is equivalent to the PulseAudio default-sample-channels and default-channel-map options in /etc/pulse/daemon.conf.</p>
 <h3>Quirk options</h3>
<pre>pulse.fix.format = &quot;S16LE&quot;</pre>
<p>When a stream uses the FIX_FORMAT flag, fixate the format to this value. Normally the format would be fixed to the sink/source that the stream connects to. When an invalid format (null or &quot;&quot;) is set, the FIX_FORMAT flag is ignored.</p>

<pre>pulse.fix.rate = 48000</pre>
<p>When a stream uses the FIX_RATE flag, fixate the sample rate to this value. Normally the rate would be fixed to the sink/source that the stream connects to. When a 0 rate is set, the FIX_RATE flag is ignored.</p>

<pre>pulse.fix.position = &quot;[ FL FR ]&quot;</pre>
<p>When a stream uses the FIX_CHANNELS flag, fixate the channels to this value. Normally the channels would be fixed to the sink/source that the stream connects to. When an invalid position (null or &quot;&quot;) is set, the FIX_CHANNELS flag is ignored.</p>

<pre>pulse.idle.timeout = 0</pre>
<p>Some clients are not sending data when they should and cause underruns. When setting this option such clients will be set to paused if they underrun for the given amount of seconds. This makes sure that sinks can suspend and save battery power. When the client resumes, it will unpause again. A value of 0 disables this feature.</p>
 <h2>COMMAND EXECUTION</h2>
<p>As part of the server startup sequence, a set of commands can be executed. Currently, this can be used to load additional modules into the server.</p>

<pre># Extra commands can be executed here.
#   load-module : loads a module with args and flags
#      args = &quot;&lt;module-name&gt; &lt;module-args&gt;&quot;
#      ( flags = [ &quot;no-fail&quot; ] )
#      ( condition = [ { &lt;key1&gt; = &lt;value1&gt;, ... } ... ] )
# conditions will check the pulse.properties key/values.
pulse.cmd = [
    { cmd = &quot;load-module&quot; args = &quot;module-always-sink&quot; flags = [ ] }
    #{ cmd = &quot;load-module&quot; args = &quot;module-switch-on-connect&quot; condition = [ { pulse.cmd.switch-on-connect = true } ]
    #{ cmd = &quot;load-module&quot; args = &quot;module-gsettings&quot; flags = [ &quot;nofail&quot; ] }
]</pre> <h2>DYNAMIC PROPERTIES</h2>
<p>The pulse.properties can be dynamically updated with rules. It supports an update-props action. The matches will be performed on the values in context.properties.</p>

<pre>pulse.properties.rules = [
    {   matches = [ { cpu.vm.name = !null } ]
        actions = {
            update-props = {
                # These overrides are only applied when running in a vm.
                pulse.min.quantum = 1024/48000      # 22ms
            }
        }
    }
]</pre>
<p>In the above example, when running in a VM, the rule will override the properties in pulse.properties with the given values. This might be interesting because VMs usually can't support the low latency settings that are possible on real hardware.</p>
 <h2>STREAM SETTINGS AND RULES</h2>
<p>Streams created by module-protocol-pulse will use the stream.properties section and stream.rules sections as usual.</p>
 <h2>APPLICATION SETTINGS (RULES)</h2>
<p>The pulse protocol module supports generic config rules. It supports a pulse.rules section with a quirks and an update-props action. These rules operate on the client properties (not the stream properties, see above).</p>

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
                pulse.idle.timeout     = 5              # pause after 5 seconds of underrun
            }
        }
    }
]</pre> <h3>Quirks</h3>
<p>The quirks action takes an array of quirks to apply for the client.</p>

<ul> <li>force-s16-info makes the sink and source introspect code pretend that the sample format is S16 (16 bits) samples. Some application refuse the sink/source if this is not the case.</li> <li>remove-capture-dont-move Removes the DONT_MOVE flag on capture streams. Some applications set this flag so that the stream can't be moved anymore with tools such as pavucontrol.</li> <li>block-source-volume blocks the client from updating any source volumes. This can be used to disable things like automatic gain control.</li> <li>block-sink-volume blocks the client from updating any sink volumes.</li> <li>block-record-stream blocks the client from creating any record stream.</li> <li>block-playback-stream blocks the client from creating any playback stream.</li>
</ul> <h3>update-props</h3>
<p>Takes an object with the properties to update on the client. Common actions are to tweak the quantum values. You can use the stream specific keys in pulse.properties.</p>
 <h3>startup notification</h3>
<p>A newline will be written into the notification file descriptor when the server has started if the following environment variable is set:</p>

<dl> 
<dt>•</dt> 
<dd>PIPEWIRE_PULSE_NOTIFICATION_FD</dd>
</dl> <h2>EXAMPLE CONFIGURATION</h2>
<pre># ~/.config/pipewire/pipewire-pulse.conf.d/custom.conf
context.modules = [
{   name = libpipewire-module-protocol-pulse
    args = { }
}
]
pulse.properties = {
    server.address = [ &quot;unix:native&quot; ]
}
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
               pulse.idle.timeout     = 5              # pause after 5 seconds of underrun
           }
       }
   }
]</pre>
