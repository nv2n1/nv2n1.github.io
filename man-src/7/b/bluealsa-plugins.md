---
title: "bluealsa-plugins(7)"
name: "bluealsa-plugins"
section: "7"
letter: "b"
url: "/docs/linux/man/7-bluealsa-plugins/"
description: "bluealsa-plugins – Bluetooth Audio ALSA Plugins"
---

<p>bluealsa-plugins - Bluetooth Audio ALSA Plugins</p> <h2>DESCRIPTION</h2>
<p>BlueALSA permits applications to access Bluetooth audio devices using the ALSA alsa-lib API. Users of those applications can then use Bluetooth speakers, headphones, headsets and hands-free devices much as if they were local devices. This integration is achieved by two ALSA plugins, one for PCM audio streams and one for CTL volume controls.</p> <h2>PCM PLUGIN</h2>
<p>The BlueALSA ALSA PCM plugin communicates with the <b>bluealsa(8)</b> service. It can be used to define ALSA PCMs in your own configuration file (e.g. ~/.asoundrc), or you can use the predefined <b>bluealsa</b> PCM.</p> <h3>The Predefined <b>bluealsa</b> PCM</h3>
<p>The simplest way to use the PCM plugin is with the predefined ALSA PCM device <b>bluealsa</b>. The definition of this PCM device is of type <b>plug</b> so audio format conversion, if required, is done automatically by the PCM. It has parameters DEV, PROFILE, CODEC, VOL, SOFTVOL, DELAY, and SRV. All these parameters have defaults. Parameter values in an ALSA PCM name are specified using the syntax:</p> 
<pre>bluealsa:DEV=01:23:45:67:89:AB,PROFILE=a2dp,CODEC=aac,VOL=60,SOFTVOL=no,DELAY=0,SRV=org.bluealsa
</pre>
<h3>PCM Parameters</h3> <dl> 
<dt><b>DEV</b></dt> 
<dd>The device Bluetooth address in the form <i>XX:XX:XX:XX:XX:XX</i>. Device names or aliases are not valid here. The default value is <b>00:00:00:00:00:00</b> which selects the most recently connected device of the chosen profile.</dd> 
<dt><b>PROFILE</b></dt> 
<dd>May be either <b>a2dp</b> or <b>sco</b>. <b>sco</b> selects either Hands-Free (HFP) or Headset (HSP) profile, whichever is connected on the selected device. The default is <b>a2dp</b>.</dd> 
<dt><b>CODEC</b></dt> 
<dd>Specifies the codec to be used by the profile. When a connection is established between a device and a host, BlueALSA negotiates the best available codec with the device; this parameter allows the ALSA configuration to override that selection. The default value is <b>unchanged</b> which causes the PCM to use its existing codec setting. The codec name is case insensitive; so for example <b>aptX</b>, <b>aptx</b>, and <b>APTX</b> are all accepted. If the specified codec is not available the plugin issues a warning and uses the default value instead. <p>BlueALSA does not support changing the HFP codec from a HFP-HF node, only the HFP-AG node can change the HFP codec.</p> <p>oFono does not permit the audio agent to select the codec, so this parameter has no effect when BlueALSA is used with oFono for HFP support.</p> <p>For the A2DP profile it is possible to also specify a &quot;configuration&quot; for the codec by appending the configuration as a hex string separated from the codec name by a colon. The bits responsible for the number of channels and the sampling frequency are set by the plugin with the respect to options provided by the user (channel mode and sampling frequency bits act as a mask). For example:</p> </dd>
</dl> 
<pre>CODEC=SBC:FC450240
</pre>
<p>This SBC configuration limits the channel mode options to mono and dual channel. So, in case of 2 channel audio stream, the plugin will negotiate the dual channel mode instead of default (if supported) joint stereo mode.</p>
<dl> 
<dt><b>VOL</b></dt> 
<dd>Specifies the initial volume for the PCM when opened. The default value is <b>unchanged</b> which causes the PCM to use its existing volume setting. The value is an integer percentage of the maximum volume [0-100]. The mute status can also be set by appending the character '-' to mute the sound or '+' to unmute it. The volume is not restored to its original value when the PCM is closed. For example to set the initial volume to 80% and ensure that mute is disabled for this PCM:</dd>
</dl> 
<pre>VOL=80+
</pre>
<dl> 
<dt><b>SOFTVOL</b></dt> 
<dd>Enables or disables BlueALSA's software volume feature for this PCM. See the <b>bluealsa(8)</b> manual page for more information on software volume. This is a boolean option (values <b>on</b> or <b>off</b>), but also accepts the special value <b>unchanged</b> which causes the PCM to use its existing softvol value. The default value is <b>unchanged</b>.</dd> 
<dt><b>DELAY</b></dt> 
<dd>An integer number which is added to the reported delay (latency) value in order to manually adjust the audio synchronization. It is not normally required and defaults to <b>0</b>. See the <b>EXT</b> parameter of the CTL plugin in the CTL Parameters section below for a more flexible and convenient method of manually adjusting the reported delay by using a mixer control.</dd> 
<dt><b>SRV</b></dt> 
<dd>The D-Bus service name of the BlueALSA daemon. Defaults to <b>org.bluealsa</b>. See <b>bluealsa(8)</b> for more information. Not normally required.</dd>
</dl>
<h3>Setting Different Defaults</h3>
<p>The defaults can be overridden by defining the ones you want to change in your own configuration (e.g. in ~/.asoundrc.conf) for example:</p> 
<pre>defaults.bluealsa.device &quot;00:11:22:33:44:55&quot;
defaults.bluealsa.profile &quot;sco&quot;
defaults.bluealsa.codec &quot;cvsd&quot;
defaults.bluealsa.volume &quot;50+&quot;
defaults.bluealsa.softvol off
defaults.bluealsa.delay 5000
defaults.bluealsa.service &quot;org.bluealsa.source&quot;
</pre>
<p>Note that <b>volume</b> takes a string value and so the default must be enclosed in quotation marks.</p> <h3>Positional Parameters</h3>
<p>ALSA permits arguments to be given as positional parameters as an alternative to explicitly naming them. When using positional parameters it is important that the values are given in the correct sequence - <i>DEV</i>, <i>PROFILE</i>, <i>CODEC</i>, <i>VOL</i>, <i>SOFTVOL</i>, <i>DELAY</i>, <i>SRV</i>. For example:</p> 
<pre>bluealsa:01:23:45:67:89:AB,a2dp,unchanged,unchanged,unchanged,0,org.bluealsa
</pre>
<p>When using positional parameters defaults can only be implied at the end of the id string, so</p> 
<pre>bluealsa:01:23:45:67:89:AB
</pre>
<p>is equivalent to the full form above, but</p> 
<pre>bluealsa:01:23:45:67:89:AB,a2dp,,80+
</pre>
<p>is not permitted.</p> <h3>Defining BlueALSA PCMs</h3>
<p>You can define your own ALSA PCM in the ALSA configuration. To do this, create an ALSA configuration node defining a PCM with type <b>bluealsa</b>. The configuration node has the following fields:</p> 
<pre>pcm.name {
  type bluealsa     # Bluetooth PCM
  device STR        # Device address in format XX:XX:XX:XX:XX:XX
  profile STR       # Profile type (a2dp or sco)
  [codec STR]       # Preferred codec
  [volume STR]      # Initial volume for this PCM
  [softvol BOOLEAN] # Enable/disable BlueALSA's software volume
  [delay INT]       # Extra delay (frames) to be reported (default 0)
  [service STR]     # DBus name of service (default org.bluealsa)
}
</pre>
<p>The <b>device</b> and <b>profile</b> fields must be specified so that the plugin can select the correct Bluetooth transport; the other fields are optional. Note that the default values for the optional fields are not overridden automatically by the configuration <b>defaults.bluealsa.*</b> in a PCM defined this way; however the configuration defaults can be referenced by use of <b>@func refer</b> (see the <i>ALSA configuration file syntax</i> documentation for more information).</p>
<p>When choosing a name for your PCM definition, the name <b>pcm.bluealsa</b> is predefined by the bluez-alsa installation (see section <i>The Predefined</i> <i>bluealsa PCM</i> above), so it should not be used as a name for your own PCM devices as doing so will most likely have unexpected or undesirable results.</p>
<p>Note that the <b>volume</b> field is of type <b>string</b>, so the value must be enclosed in double-quotes. See the <i>PCM Parameters</i> section above for more information on each field.</p>
<p>Do not confuse the PCM type <b>bluealsa</b> with the PCM named <b>bluealsa</b>. The type does not perform any audio conversions, you will have to wrap your own defined PCMs with type <b>plug</b> to achieve that; whereas the predefined PCM <b>pcm.bluealsa</b> <i>is</i> of type <b>plug</b>.</p> <h3>Name Hints</h3>
<p>Applications that follow ALSA guidelines will obtain the list of defined PCMs by using the alsa-lib <b>namehints</b> API. To make BlueALSA PCMs visible via that API it is necessary to add a &quot;hint&quot; section to the ALSA configuration. If you have defined a new PCM, then the hint goes into the PCM configuration entry as follows:</p> 
<pre>pcm.bt-headphones {
    type plug
    slave.pcm {
        type bluealsa
        device &quot;00:11:22:33:44:55&quot;
        profile &quot;a2dp&quot;
    }
    hint {
        show on
        description &quot;My Bluetooth headphones&quot;
    }
}
</pre>
<p>Now using <b>aplay -L</b> will include the following in its output:</p> 
<pre># aplay -L
bt-headphones
    My Bluetooth headphones
#
</pre>
<p>If you are using the predefined bluealsa PCM, then you can create a &quot;namehint&quot; entry in your ~/.asoundrc file like this:</p> 
<pre>namehint.pcm {
    mybluealsadevice &quot;bluealsa:DEV=00:11:22:33:44:55,PROFILE=a2dp|My Bluetooth headphones&quot;
}
</pre>
<p>Then <b>aplay -L</b> shows</p> 
<pre># aplay -L
bluealsa:DEV=00:11:22:33:44:55,PROFILE=a2dp
    My Bluetooth headphones
</pre>
<p>For alsa-lib versions before v1.2.3.2, a bug in the namehint parser means that a <b>namehint.pcm</b> entry has to be written as</p> 
<pre>namehint.pcm {
    mybluealsadevice &quot;bluealsa:DEV=00:11:22:33:44:55,PROFILE=a2dp|DESCMy Bluetooth headphones&quot;
}
</pre>
<p>(note the keyword <b>DESC</b> after the pipe symbol and before the description text.)</p>
<p>With that hint in place, the PCM will be listed as both a Capture and Playback device. So <b>arecord -L</b> will also list it. That is generally OK for HFP/HSP devices, but an A2DP device most often offers only Capture (e.g. a mobile phone) or only Playback (e.g. a Bluetooth speaker). It is possible to use the hint description to limit the listing to only one direction using an undocumented syntax of ALSA configuration files.</p>
<p>If the hint.description value ends with <b>|IOIDInput</b> the PCM will only show in listings of Capture devices; if it ends with <b>|IOIDOutput</b> the PCM will only show in listings of Playback devices.</p>
<p>So we can modify our example above to:</p> 
<pre>pcm.bt-headphones {
    type plug
    slave.pcm {
        type bluealsa
        device &quot;00:11:22:33:44:55&quot;
        profile &quot;a2dp&quot;
    }
    hint {
        show on
        description &quot;My Bluetooth headphones|IOIDOutput&quot;
    }
}
</pre>
<p>or</p> 
<pre>namehint.pcm {
    mybluealsadevice &quot;bluealsa:DEV=00:11:22:33:44:55,PROFILE=a2dp|My Bluetooth headphones|IOIDOutput&quot;
}
</pre>
<p>Now the <b>aplay -L</b> output will be exactly the same as before, but <b>arecord</b> <b>-L</b> will not include bt-headphones in its output.</p>
<p>When using the <b>namehint.pcm</b> method, the key (<b>mybluealsadevice</b> in the above example) must be unique but otherwise is not used. The first part of the value string, before the pipe | symbol, is the string that is to be passed to ALSA applications to identify the PCM (e.g. with <b>aplay -D ...</b>). The next section, after the pipe symbol, is the description that will be presented to the user. The optional <b>|IOID</b> section is not included in the description given to the application.</p> <h2>CTL PLUGIN</h2>
<p>The BlueALSA ALSA CTL plugin can be used to define ALSA CTLs (mixer devices) in your own configuration file (e.g. ~/.asoundrc), or you can use the predefined configuration that is included in the bluez-alsa project.</p>
<p>A BlueALSA CTL device has no associated soundcard, so <b>alsamixer</b> will not list it in its F6 menu. It can be selected either by starting <b>alsamixer</b> with</p> 
<pre>alsamixer -D bluealsa
</pre>
<p>or by selecting &quot;enter device name ..&quot; on the F6 menu then typing out &quot;bluealsa&quot; in the &quot;Device Name&quot; box.</p>
<p>The CTL has two operating modes, <b>Default</b> mode and <b>Single Device</b> mode.</p> <h3>Default Mode</h3>
<p>In this mode when a device connects, the mixer will create new controls for it, and when a device disconnects, the mixer will remove its controls. <b><a href="/docs/linux/man/1-alsamixer/">alsamixer</a>(1)</b> will show these changes dynamically.</p>
<p>Control names are constructed by combining the device Bluetooth alias with either the profile type ('A2DP' or 'SCO') of the controlled PCM or the word &quot;Battery&quot; for battery level indicators. If two or more connected devices have the same alias then an index number is added to the name to make it unique.</p>
<p>The Bluetooth &quot;alias&quot; of a device is by default the same as its &quot;name&quot;. The name is a string defined by the device manufacturer and embedded in its firmware. Typically two identical devices will have identical names. The &quot;alias&quot; is created by BlueZ and stored locally on the host computer. So the alias can be changed using a tool such as <b><a href="/docs/linux/man/1-bluetoothctl/">bluetoothctl</a>(1)</b> to make it unique if desired. As manufacturers tend to use long names for their devices the alias can also be useful to give a short &quot;nickname&quot; to a device.</p>
<p>Although this default mode works well with <b>alsamixer</b>, there are some limitations that may make it unsuitable for some applications. In particular:</p> <ul> <li>If device aliases are not unique then the index number associated with each is not easily predictable in advance; so it can be difficult to programmatically associate a PCM with its volume control.</li> <li>A consequence of the alsa-lib implementation of controls is that when one Bluetooth device connects or disconnects it is necessary to remove all controls from all devices in the mixer and create a new set. This invalidates pointers held by applications and can cause application crashes. (Hardware sound cards do not have randomly appearing and disappearing controls, so many, or even most, applications are not programmed correctly to deal with it.)</li>
</ul><h3>Single Device Mode</h3>
<p>The BlueALSA CTL also implements an alternative mode that presents controls only for one specified device. In this case the control names are simply the profile type of the controlled PCM ('A2DP' or 'SCO') or the word &quot;Battery&quot;. There is never any need for index suffixes or device alias. Immediately this overcomes the two main issues of the default mode.</p>
<p>Single device mode is achieved by including the device Bluetooth address as an argument to the ALSA device id, for example:</p> 
<pre>alsamixer -D bluealsa:00:11:22:33:44:55
</pre>
<p>A notable difference between single-device mode and the default mode is in the cases of the device not being connected when the mixer is opened, and when the device disconnects while the mixer is open.</p>
<p>For the default mode, the mixer will still open, even if no devices are connected, but will display no controls. In single device mode the open request will fail with an error message.</p>
<p>Similarly, in default mode when a device disconnects the mixer remains open but removes the set of controls and creates a new control set without the disconnected device. That new set will be empty if no devices remain. If the device then re-connects the mixer will again create a new set of controls with the newly connected device included.</p>
<p>In single device mode when its device disconnects then the mixer will close. The <b>alsamixer</b> application will continue running with no associated device or controls, but will not automatically re-open the mixer if the device re-connects. The user can use F6 to open a new device.</p>
<p>As a special case, a single device mixer can be opened with the address <b>00:00:00:00:00:00</b>. This will create a mixer with controls for the most recently connected device at the time the mixer is opened. Once created, that mixer behaves the same as if it had been opened with the actual address of the device: it does not change to a new device if another is subsequently connected.</p> <h3>The Predefined <b>bluealsa</b> CTL</h3>
<p>The <b>bluealsa</b> CTL has parameters DEV, EXT, BTT, DYN, and SRV. All the parameters have defaults.</p> <h3>CTL Parameters</h3> <dl> 
<dt><b>DEV</b></dt> 
<dd>The device Bluetooth address in the form XX:XX:XX:XX:XX:XX. Device names or aliases are not valid here. The default value is <b>FF:FF:FF:FF:FF:FF</b> which selects controls from all connected devices (see Default Mode above). Also accepts the special address <b>00:00:00:00:00:00</b> which selects the most recently connected device.</dd> 
<dt><b>EXT</b></dt> 
<dd>Causes the plugin to include extra controls. These are the controls for Bluetooth codec selection, volume mode selection, delay adjustment (sync) and/or battery level indicator. If the value is <b>yes</b> then all of these additional controls are included; if the value is <b>no</b> then none of them are included. The default is <b>no</b>. <p>This parameter can also select individual controls by using a colon (':') separated list of control names. The control names are <b>codec</b>, <b>mode</b>, <b>sync</b> and <b>battery</b>. For example:</p> </dd>
</dl> 
<pre>EXT=codec
EXT=mode:battery
</pre>
<p>See Codec switching in the <b>NOTES</b> section below for more information on the codec selection control.</p>
<p>The volume mode controls take values &quot;software&quot; and &quot;pass-through&quot;; the playback control has index 0 and capture control has index 1. See the <i>Volume control</i> section in the <b>bluealsa(8)</b> for more information on the software volume setting.</p>
<p>The delay adjustment controls are called &quot;Sync&quot;. They can be used to apply a fixed adjustment to the delay reported by the associated PCM to the application, and may be useful with applications that need to synchronize the bluetooth audio stream with some some other stream, such as a video. The values are in milliseconds from <b>-3275 ms</b> to <b>+3275 ms</b> in steps of <b>25 ms</b>. The playback control has index 0 and the capture control has index 1. Each codec supported by a PCM has its own delay adjustment value. Note that this control changes only the delay value reported to the application by ALSA, it does not affect the actual delay (latency) of the PCM stream. Values set by this control type are saved in the BlueALSA persistent state files, and so are remembered and automatically applied each time the PCM is used.</p>
<p>The read-only battery level indicator will be shown only if the device supports battery level reporting.</p>
<dl> 
<dt><b>BTT</b></dt> 
<dd>Appends Bluetooth transport type (e.g. &quot;-SNK&quot; or &quot;-HFP-AG&quot;) to the control element names. When using with the Default Mode this will reduce the number of available characters for Bluetooth device name, so the default value is <b>no</b>. <p>In some rare circumstances, when more than one A2DP or HFP/HSP profile is connected with a single Bluetooth device, it might happen that the control element names for such device will not be unique. This might be problematic for control applications which use ALSA High Level Control Interface, e.g. <b>amixer</b> or <b>alsamixer</b>. Such applications will report error or simply crash. This can be avoided by setting the BTT parameter to <b>yes</b>.</p> </dd> 
<dt><b>DYN</b></dt> 
<dd>Enables &quot;dynamic&quot; operation. The plugin will add and remove controls as profiles are connected or disconnected. This is the normal behavior, so the default value is &quot;<b>yes</b>&quot;. This argument is ignored in default mode; in that mode operation is always dynamic. There are some applications that are not programmed to handle dynamic addition or removal of controls, and can fail when such events occur. Setting this argument to <b>no</b> in single device mode with such applications can protect them from such failures. When dynamic operation is disabled, the plugin never adds or removes any controls. If a single profile is disconnected, then its associated volume control is put into an inactive state, i.e.: read-only with its value and playback/capture switch set to 0.</dd> 
<dt><b>SRV</b></dt> 
<dd>The D-Bus service name of the BlueALSA daemon. Defaults to <b>org.bluealsa</b>. See <b>bluealsa(8)</b> for more information.</dd>
</dl>
<p>The default values can be overridden in the ALSA configuration, for example:</p> 
<pre>defaults.bluealsa.ctl.device &quot;00:11:22:33:44:55&quot;
defaults.bluealsa.ctl.bttransport &quot;no&quot;
defaults.bluealsa.ctl.dynamic &quot;yes&quot;
defaults.bluealsa.ctl.extended &quot;no&quot;
</pre>
<h3>Defining BlueALSA CTLs</h3>
<p>You can define your own ALSA CTL in the ALSA configuration. To do this, create an ALSA configuration node defining a CTL with type <b>bluealsa</b>. The configuration node has the following fields:</p> 
<pre>ctl.name {
  type bluealsa     # Bluetooth PCM
  [device STR]      # Device address (default &quot;FF:FF:FF:FF:FF:FF&quot;)
  [extended STR]    # Include additional controls (default no)
  [bttransport STR] # Append BT transport to element names (yes/no, default no)
  [dynamic STR]     # Enable dynamic operation (yes/no, default yes)
  [service STR]     # D-Bus name of service (default &quot;org.bluealsa&quot;)
}
</pre>
<p>All the fields (except <b>type</b>) are optional. See the CTL Parameters section above for more information on each field. As for PCM definitions above, the default values for the optional fields are hard-coded into the plugin; they are not overridden by the configuration <b>defaults.bluealsa.</b> settings.</p> <h2>NOTES</h2> <h3>Codec selection</h3>
<p>When used on a HFP gateway node, there may be a brief delay with HFP PCMs after connection until the codec is selected. This delay is typically less than two seconds. During this time interval it is not possible to open the PCM plugin, it will fail with &quot;Resource temporarily unavailable&quot; (EAGAIN).</p> <h3>Codec switching</h3>
<p>Changing the codec used by a BlueALSA transport causes the PCM(s) running on that transport to terminate. Therefore using a Codec control can have undesirable consequences. Unfortunately the <b><a href="/docs/linux/man/1-alsamixer/">alsamixer</a>(1)</b> UI does not present a separate pick-list for enumerated types, so merely browsing the list of codecs using this control actually issues a Codec change request every time a different codec is displayed. This is not ideal, so the use of this control type with <b><a href="/docs/linux/man/1-alsamixer/">alsamixer</a>(1)</b> is not recommended. The control type does however work well with other mixer applications such as <b><a href="/docs/linux/man/1-amixer/">amixer</a>(1)</b>.</p>
<p>Note that BlueALSA does not support changing the HFP codec from a HFP-HF node, only the HFP-AG node can change the HFP codec.</p> <h3>Transport acquisition</h3>
<p>The audio connection of a profile is not established immediately that a device connects. The A2DP source device, or HFP/HSP gateway device, must first &quot;acquire&quot; the profile transport.</p>
<p>When the BlueALSA PCM plugin is used on a source A2DP or gateway HFP/HSP node, then <b>bluealsa(8)</b> will automatically acquire the transport and begin audio transfer when the plugin starts the PCM.</p>
<p>When used on an A2DP sink or HFP/HSP HF/HS node then <b>bluealsa(8)</b> must wait for the remote device to acquire the transport. During this waiting time the PCM plugin behaves as if the device &quot;clock&quot; is stopped, it does not generate any poll() events, and the application will be blocked when writing or reading to/from the PCM. For applications playing audio from a file or recording audio to a file this is not normally an issue; but when streaming between some other device and a BlueALSA device this may lead to very large latency (delay) or trigger underruns or overruns in the other device.</p> <h3>PCM drain and non-blocking operation</h3>
<p>The BlueALSA PCM plugin does not support draining of capture PCMs. For a capture PCM <i>snd_pcm_drain()</i> has the same effect as <i>snd_pcm_drop()</i>. This is a limitation of the ALSA <i>ioplug</i> external plugin API.</p>
<p>For playback PCMs, BlueALSA has support for the drain operation in both blocking and non-blocking modes. In blocking mode the drain operation will wait until the BlueALSA server has played out the final audio frame. In non-blocking mode the plugin will inform the application of drain completion as soon as the ALSA ring buffer has been flushed; this means that some audio frames at the end of the stream may be lost in non-blocking mode as the PCM may stop before the server has had time to encode and play out all the frames.</p> <h2>FILES</h2> <dl> 
<dt><b>/etc/alsa/conf.d/20-bluealsa.conf</b></dt> 
<dd>BlueALSA device configuration file. ALSA additional configuration, defines the <b>bluealsa</b> PCM and CTL devices.</dd>
</dl><h2>COPYRIGHT</h2>
<p>Copyright (c) 2016-2023 Arkadiusz Bokowy.</p>
<p>The bluez-alsa project is licensed under the terms of the MIT license.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-alsamixer/">alsamixer</a>(1)</b>, <b><a href="/docs/linux/man/1-amixer/">amixer</a>(1)</b>, <b><a href="/docs/linux/man/1-aplay/">aplay</a>(1)</b>, <b><a href="/docs/linux/man/1-bluetoothctl/">bluetoothctl</a>(1)</b>, <b>bluealsa(8)</b>, <b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b></p> <dl> 
<dt><b>Project web site</b></dt> 
<dd>&lt;https://github.com/arkq/bluez-alsa&gt;</dd> 
<dt><b>ALSA configuration file syntax</b></dt> 
<dd>&lt;https://www.alsa-project.org/alsa-doc/alsa-lib/conf.html&gt;</dd> 
<dt><b>ALSA built-in PCM plugins reference</b></dt> 
<dd>&lt;https://www.alsa-project.org/alsa-doc/alsa-lib/pcm_plugins.html&gt;</dd>
</dl>
