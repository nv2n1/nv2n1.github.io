---
title: "bluealsa(8)"
name: "bluealsa"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bluealsa/"
description: "bluealsa – Bluetooth Audio ALSA Backend"
---

<p>bluealsa - Bluetooth Audio ALSA Backend</p> <h2>SYNOPSIS</h2>
<pre><code>bluealsa -p PROFILE [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><b>bluealsa</b> is a Linux daemon to give applications access to Bluetooth audio streams using the Bluetooth A2DP, HFP, HSP and/or BLE-MIDI profiles. It provides a D-Bus API to applications, and can be used by ALSA applications via libasound plugins (see <b>bluealsa-plugins(7)</b> for details).</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Output a usage message and exit.</dd> 
<dt><b>-V<b>,</b><b> --version</b></b></dt> 
<dd>Output the version number and exit.</dd> 
<dt><b>-S<b>,</b><b> --syslog</b></b></dt> 
<dd>Send output to system logger (<b>syslogd(8)</b>). By default, log output is sent to stderr.</dd> 
<dt><b>--loglevel<b>=</b></b><i><b>LEVEL</b></i></dt> 
<dd>Set the priority level threshold for log messages. Only messages of the given level or higher are logged. The <i>LEVELs</i> are, in decreasing order:</dd>
</dl> <ul> <li><b>error</b> - error conditions</li> <li><b>warning</b> - warning conditions</li> <li><b>info</b> - informational messages</li>
</ul>
<p>If <b>bluealsa</b> was built with debug enabled, then an additional, lowest, level is available:</p> <dl> 
<dt>•</dt> 
<dd><b>debug</b> - debug messages</dd>
</dl>
<p>If this option is not given then the default is to use the lowest level (i.e., all messages are logged).</p>
<dl> 
<dt><b>-B</b><i> NAME,<b></b></i><b><b> --dbus</b><b>=</b></b><i><b>NAME</b></i></dt> 
<dd>BlueALSA D-Bus service name suffix. Without this option, <b>bluealsa</b> registers itself as an &quot;org.bluealsa&quot; D-Bus service. For more information see the EXAMPLES below.</dd> 
<dt><b>-i</b><i> hciX,<b></b></i><b><b> --device</b><b>=</b></b><i><b>hciX</b></i></dt> 
<dd>HCI device to use. Can be specified multiple times to select more than one HCI. Because HCI numbering can change after a system reboot, this option also accepts HCI MAC address for the <i>hciX</i> value, for example: <b>--device=00:11:22:33:44:55</b> <p>Without this option, the default is to use all available HCI devices.</p> </dd> 
<dt><b>-p</b><i> NAME,<b></b></i><b><b> --profile</b><b>=</b></b><i><b>NAME</b></i></dt> 
<dd>Enable <i>NAME</i> Bluetooth profile. May be given multiple number of times to enable multiple profiles. <p>It is mandatory to enable at least one Bluetooth profile. For the list of supported profiles see Profiles in the <b>NOTES</b> section below.</p> </dd> 
<dt><b>-c</b><i> NAME,<b></b></i><b><b> --codec</b><b>=</b></b><i><b>NAME</b></i></dt> 
<dd>Enable or disable <i>NAME</i> Bluetooth audio codec. May be given multiple number of times to enable (or disable) multiple codecs. <p>In order to disable given audio codec (remove it from the list of audio codecs enabled by default), the <i>NAME</i> has to be prefixed with <b>-</b> (minus) character. It is not possible to disable SBC and CVSD codecs which are mandatory for A2DP and HFP/HSP respectively.</p> <p>By default BlueALSA enables SBC, AAC (if AAC support is compiled-in), CVSD, mSBC (if mSBC support is compiled-in) and LC3-SWB (if LC3-SWB support is compiled-in). For the list of supported audio codecs see the &quot;Available BT audio codecs&quot; section of the <b>bluealsa</b> command-line help message.</p> </dd> 
<dt><b>--initial-volume<b>=</b></b><i><b>NUM</b></i></dt> 
<dd>Set the initial volume to <i>NUM</i> % when a device is first connected. <i>NUM</i> must be an integer in the range from <b>0</b> to <b>100</b>. <p>By default the volume of all PCMs of a device is set to 100% (full volume) when the device is first connected. For some devices, particularly headphones, this can lead to an unpleasant experience. This option allows the user to choose an alternative initial volume level. Only one value can be specified and each device on first connect will have the volume level of all its PCMs set to this value. However, a device with native volume control may then immediately override this level. On subsequent connects the volume will be set to the remembered value from the last disconnection. See Volume control in the <b>NOTES</b> section below for more information.</p> </dd> 
<dt><b>--keep-alive<b>=</b></b><i><b>SEC</b></i></dt> 
<dd>Keep Bluetooth transport alive for <i>SEC</i> number of seconds after streaming was closed. <p>This option is required when using <b>bluealsa</b> with applications that close and then immediately re-open the same PCM as part of their initialization; for example applications built with the <b>portaudio</b> portability library and many other &quot;portable&quot; applications.</p> <p>It can also be useful when playing short audio files in quick succession. It will reduce the gap between playbacks caused by Bluetooth audio transport acquisition.</p> </dd> 
<dt><b>--io-rt-priority<b>=</b></b><i><b>NUM</b></i></dt> 
<dd>Set the FIFO scheduler real-time priority of the I/O threads to <i>NUM</i>. <p>By default all I/O threads run at the same priority as the main thread. This option allows the user to increase the priority of the I/O threads. This can be useful when playing audio with a low latency requirement.</p> <p>It is recommended to use this option when using the HFP profile with the mSBC codec, as the Linux kernel does not provide any buffering for the mSBC SCO socket. If the data are not read from the socket in time, the kernel will drop them. This can lead to lots of &quot;Missing mSBC packets&quot; warnings which will be audible as clicks in the audio.</p> <p>For more information about scheduling policies and priorities see <b><a href="/docs/linux/man/7-sched/">sched</a>(7)</b>.</p> </dd> 
<dt><b>--disable-realtek-usb-fix</b></dt> 
<dd>Since Linux kernel 5.14 Realtek USB adapters have required <b>bluealsa</b> to apply a fix for mSBC. This option disables that fix and may be necessary when using an earlier kernel.</dd> 
<dt><b>--a2dp-force-mono</b></dt> 
<dd>Force monophonic sound for A2DP profile.</dd> 
<dt><b>--a2dp-force-audio-cd</b></dt> 
<dd>Force 44.1 kHz sampling frequency for A2DP profile. Some Bluetooth devices can handle streams sampled at either 48kHz or 44.1kHz, in which case they normally default to using 48kHz. With this option, <b>bluealsa</b> will request such a device uses only 44.1 kHz sample rate.</dd> 
<dt><b>--a2dp-volume</b></dt> 
<dd>Enable native A2DP volume control. By default <b>bluealsa</b> will use its own internal scaling algorithm to attenuate the volume. This option disables that internal scaling and instead passes the volume change request to the A2DP device. This feature can also be controlled during runtime for individual PCMs via the BlueALSA D-Bus API or by the BlueALSA ALSA plugins; and if so the changed setting will be remembered. See Volume control in the <b>NOTES</b> section below for more information. Note that this feature might not work with all Bluetooth headsets.</dd> 
<dt><b>--sbc-quality<b>=</b></b><i><b>MODE</b></i></dt> 
<dd>Set SBC encoder quality. Default value is <b>high</b>. <p>The <i>MODE</i> can be one of:</p> </dd>
</dl> <ul> <li><b>low</b> - low audio quality (mono: 114 kbps, stereo: 213 kbps)</li> <li><b>medium</b> - medium audio quality (mono: 132 kbps, stereo: 237 kbps)</li> <li><b>high</b> - high audio quality (mono: 198 kbps, stereo: 345 kbps)</li> <li><b>xq</b> - SBC Dual Channel HD (SBC XQ) (452 kbps)</li> <li><b>xq+</b> - SBC Dual Channel HD (SBC XQ+) (551 kbps)</li>
</ul>
<dl> 
<dt><b>--mp3-algorithm<b>=</b></b><i><b>TYPE</b></i></dt> 
<dd>Select LAME encoder internal algorithm. Default value is <b>expensive</b>. <p>The <i>TYPE</i> can be one of:</p> </dd>
</dl> <ul> <li><b>fast</b> - OK quality, really fast</li> <li><b>cheap</b> - good quality, fast</li> <li><b>expensive</b> - near-best quality, not too slow</li> <li><b>best</b> - best quality, slow</li>
</ul>
<p>If CPU power consumption is not an issue, one might safely select <b>best</b> as the algorithm type. Also, please note that the true quality is determined by the selected bit rate or used VBR quality option (<b>--mp3-vbr-quality</b>).</p>
<dl> 
<dt><b>--mp3-vbr-quality<b>=</b></b><i><b>MODE</b></i></dt> 
<dd>Set variable bit rate (VBR) quality. Default value is <b>standard</b>. <p>The <i>MODE</i> can be one of:</p> </dd>
</dl> <ul> <li><b>low</b> - low audio quality (100-130 kbps)</li> <li><b>medium</b> - medium audio quality (140-185 kbps)</li> <li><b>standard</b> - standard audio quality (170-210 kbps)</li> <li><b>high</b> - high audio quality (190-250 kbps)</li> <li><b>extreme</b> - best audio quality, no low-pass filter (220-260 kbps)</li>
</ul>
<dl> 
<dt><b>--aac-afterburner</b></dt> 
<dd>Enables Fraunhofer AAC afterburner feature, which is a type of analysis by synthesis algorithm. This feature increases the audio quality at the cost of increased processing power and overall memory consumption.</dd> 
<dt><b>--aac-bitrate<b>=</b></b><i><b>BPS</b></i></dt> 
<dd>Set the target bit rate for constant bit rate (CBR) mode or the maximum peak bit rate for variable bit rate (VBR) mode. Default value is <b>220000</b> bits per second.</dd> 
<dt><b>--aac-latm-version<b>=</b></b><i><b>NUM</b></i></dt> 
<dd>Select LATM syntax version used for AAC audio transport. Default value is <b>1</b>. <p>The <i>NUM</i> can be one of:</p> </dd>
</dl> <ul> <li><b>0</b> - LATM syntax specified by ISO-IEC 14496-3 (2001), should work with all older BT devices</li> <li><b>1</b> - LATM syntax specified by ISO-IEC 14496-3 (2005), should work with newer BT devices</li>
</ul>
<dl> 
<dt><b>--aac-true-bps</b></dt> 
<dd>Enable true &quot;bit per second&quot; bit rate. <p>A2DP AAC specification requires that for the constant bit rate (CBR) mode every RTP frame has the same bit rate and for the variable bit rate (VBR) mode the maximum peak bit rate limit is also per RTP frame. However, a single RTP frame does not contain a single full second of audio. This option enables true bit rate calculation (per second), which means that per RTP frame bit rate may vary even for CBR mode. This feature is not enabled by default, because it violates A2DP AAC specification. Enabling it should result in an enhanced audio quality, but will for sure produce fragmented RTP frames. If RTP fragmentation is not supported by used A2DP sink device (e.g., headphones) one might hear clearly audible clicks in the playback audio. In such case, please do not enable this option.</p> </dd> 
<dt><b>--aac-vbr</b></dt> 
<dd>Prefer variable bit rate mode over constant bit rate mode. <p>Please note, that this option does not necessarily mean that the variable bit rate (VBR) mode will be used. Used AAC configuration depends on a remote Bluetooth device capabilities.</p> </dd> 
<dt><b>--lc3plus-bitrate<b>=</b></b><i><b>BPS</b></i></dt> 
<dd>Set LC3plus encoder bit rate for constant bit rate mode (CBR) as <i>BPS</i>. Default value is <b>396800</b> bits per second.</dd> 
<dt><b>--ldac-abr</b></dt> 
<dd>Enables LDAC adaptive bit rate, which will dynamically adjust encoder quality based on the connection stability.</dd> 
<dt><b>--ldac-quality<b>=</b></b><i><b>MODE</b></i></dt> 
<dd>Specifies LDAC encoder quality. Default value is <b>standard</b>. <p>The <i>MODE</i> can be one of:</p> </dd>
</dl> <ul> <li><b>mobile</b> - mobile quality (44.1 kHz: 303 kbps, 48 kHz: 330 kbps)</li> <li><b>standard</b> - standard quality (44.1 kHz: 606 kbps, 48 kHz: 660 kbps)</li> <li><b>high</b> - high quality (44.1 kHz: 909 kbps, 48 kHz: 990 kbps)</li>
</ul>
<dl> 
<dt><b>--midi-advertisement</b></dt> 
<dd>Advertise BLE-MIDI service using Bluetooth LE advertising.</dd> 
<dt><b>--xapl-resp-name<b>=</b></b><i><b>NAME</b></i></dt> 
<dd>Set the product name send in the XAPL response message. By default, the name is set as &quot;BlueALSA&quot;. However, some devices (reported with e.g., Sony WM-1000XM4) will not provide battery level notification unless the product name is set as &quot;iPhone&quot;.</dd>
</dl><h2>NOTES</h2> <h3>Profiles</h3>
<p><b>bluealsa</b> provides support for Bluetooth Advanced Audio Distribution Profile (A2DP), Hands-Free Profile (HFP), Headset Profile (HSP) and Bluetooth Low Energy MIDI (BLE-MIDI). A2DP profile is dedicated for streaming music (i.e., stereo, 48 kHz or more sampling frequency), while HFP and HSP for two-way voice transmission (mono, 8 kHz or 16 kHz sampling frequency). BLE-MIDI, on the other hand, is used for transmitting MIDI messages over Bluetooth LE.</p>
<p>The Bluetooth audio profiles are not peer-to-peer; they each have a source or gateway role (a2dp-source, hfp-ag, or hsp-ag) and a sink or target role (a2dp-sink, hfp-hf, hsp-hs). The source/gateway role is the audio player (e.g., mobile phone), the sink/target role is the audio renderer (e.g., headphones or speaker). The <b>bluealsa</b> daemon can perform any combination of profiles and roles, although it is most common to use it either as a source/gateway:</p> 
<pre>bluealsa -p a2dp-source -p hfp-ag -p hsp-ag
</pre>
<p>or as a sink/target:</p> 
<pre>bluealsa -p a2dp-sink -p hfp-hf -p hsp-hs
</pre>
<p>or with oFono for HFP support,</p>
<p>source/gateway:</p> 
<pre>bluealsa -p a2dp-source -p hfp-ofono -p hsp-ag
</pre>
<p>sink/target:</p> 
<pre>bluealsa -p a2dp-sink -p hfp-ofono -p hsp-hs
</pre>
<p>With A2DP, <b>bluealsa</b> always includes the mandatory SBC codec and may also include various optional codecs like AAC, aptX, and other.</p>
<p>With HFP, <b>bluealsa</b> always includes the mandatory CVSD codec and may also include the optional mSBC and LC3-SWB codecs.</p>
<p>The full list of available optional codecs, which depends on selected compilation options, will be shown with <b>bluealsa</b> command-line help message.</p>
<p>The list of profile <i>NAME</i>-s accepted by the <b>--profile=NAME</b> option:</p> <ul> <li><b>a2dp-source</b> - Advanced Audio Source (streaming audio to connected device)</li> <li><b>a2dp-sink</b> - Advanced Audio Sink (receiving audio from connected device)</li> <li><b>hfp-ofono</b> - Hands-Free AG/HF handled by oFono</li> <li><b>hfp-ag</b> - Hands-Free Audio Gateway</li> <li><b>hfp-hf</b> - Hands-Free</li> <li><b>hsp-ag</b> Headset Audio Gateway</li> <li><b>hsp-hs</b> - Headset</li> <li><b>midi</b> - Bluetooth LE MIDI</li>
</ul><p>The <b>hfp-ofono</b> and <b>midi</b> profiles are available only when <b>bluealsa</b> was compiled respectively with oFono and BLE-MIDI support.</p>
<p>Enabling HFP over oFono will automatically disable <b>hfp-hf</b> and <b>hfp-ag</b>. Also, it is important to note that BlueZ permits only one service to register the HFP profile, and that service is automatically registered with every HCI device.</p>
<p>For the A2DP profile, BlueZ allows each HCI device to be registered to a different service, so it is possible to have multiple instances of <b>bluealsa</b> offering A2DP support, each with a unique service name given with the <b>--dbus=</b> option, so long as they are registered to different HCI devices using the <b>--device=</b> option. See the EXAMPLES below.</p>
<p>A profile connection does not immediately initiate the audio stream(s); audio can only flow when the profile transport is &quot;acquired&quot;. Acquisition can only be performed by the source/gateway role. When acting as source/gateway, <b>bluealsa</b> acquires the profile transport (i.e., initiates the audio connection) when a client opens a PCM. When <b>bluealsa</b> is acting as target, a client can open a PCM as soon as the profile is connected, but the audio stream(s) will not begin until the remote source/gateway has acquired the transport.</p> <h3>Volume control</h3>
<p>The Bluetooth specifications for HFP and HSP include optional support for volume control of the target by the gateway device. For A2DP, volume control is optionally provided by the AVRCP profile. <b>bluealsa</b> provides a single, consistent, abstracted interface for volume control of PCMs. This interface can use the native Bluetooth features or alternatively <b>bluealsa</b> also implements its own internal volume control, called &quot;soft-volume&quot;. For A2DP the default is to use soft-volume, but this can be overridden to use the Bluetooth native support where available by using the <b>--a2dp-volume</b> command line option. For HFP/HSP the default is to use Bluetooth native volume control.</p>
<p>When using soft-volume, <b>bluealsa</b> scales PCM samples before encoding, and after decoding, and does not interact with the Bluetooth AVRCP volume property or HFP/HSP volume control. Volume can only be modified by local clients. (Note that Bluetooth headphones or speakers with their own volume controls will still be able to alter their own volume, but this change will not be notified to <b>bluealsa</b> local clients, they will only see the soft-volume setting).</p>
<p>When using native volume control, <b>bluealsa</b> links the PCM volume setting to the AVRCP volume property or HFP/HSP volume control. No scaling of PCM samples is applied. Volume can be modified by both local clients and the remote device. Local clients will be notified of volume changes made by controls on the remote device.</p>
<p>A2DP native volume control does not permit independent values for left and right channels, so when a client sets such values <b>bluealsa</b> will set the Bluetooth volume as the average of the two channels.</p>
<p>Volume level, mute status, and soft-volume selection can all be controlled for each PCM by using the D-Bus API (or by using ALSA plugins, see <b>bluealsa-plugins(7)</b> for more information). The current value of these settings for each PCM is stored in the filesystem so that the device can be disconnected and later re-connected without losing its volume settings.</p>
<p>When a device is connected, the volume level of its PCMs is set according to the following criteria (highest priority first):</p> <dl> 
<dt>1.</dt> 
<dd>saved value from previous connection of the device</dd> 
<dt>2.</dt> 
<dd>value set by the <b>--initial-volume</b> command line option</dd> 
<dt>3.</dt> 
<dd><b>100%</b></dd>
</dl>
<p>its mute status according to:</p> <dl> 
<dt>1.</dt> 
<dd>saved value from previous connection</dd> 
<dt>2.</dt> 
<dd><b>false</b></dd>
</dl>
<p>and its soft-volume status according to:</p> <dl> 
<dt>1.</dt> 
<dd>saved value from previous connection</dd> 
<dt>2.</dt> 
<dd><b>false</b> for SCO (i.e., use native volume control).</dd> 
<dt>3.</dt> 
<dd><b>false</b> for A2DP if the <b>--a2dp-volume</b> command line option is given</dd> 
<dt>4.</dt> 
<dd><b>true</b> for A2DP (i.e., use soft-volume control).</dd>
</dl>
<p>When native volume control is enabled, then the remote device may also modify the volume level after this initial setting. Mute and soft-volume are implemented locally by the <b>bluealsa</b> daemon and cannot be modified by the remote device.</p>
<p>Note that <b>bluealsa</b> relies on support from BlueZ to implement native volume control for A2DP using AVRCP, and BlueZ has not always provided robust support here. It is recommended to use BlueZ release 5.65 or later to be certain that native A2DP volume control will always be available with those devices which provide it.</p> <h2>FILES</h2>
<pre><b>/etc/dbus-1/system.d/bluealsa.conf</b>
<b>/usr/share/dbus-1/system.d/bluealsa.conf</b></pre>
 <p>BlueALSA service D-Bus policy file. D-Bus will deny all access to the <b>org.bluealsa</b> service (even to <i>root</i>) unless permission is granted by a policy file. The default file permits only <i>root</i> to own this service, and only members of the <i>audio</i> group to exchange messages with it. BlueALSA installs its default file into the directory <b>/usr/share/dbus-1/system.d</b>, but the distribution or local administrator may override that by placing a modified policy file into <b>/etc/dbus-1/system.d</b></p><dl> 
<dt><b>/var/lib/bluealsa/<i>XX:XX:XX:XX:XX:XX</i></b></dt> 
<dd>BlueALSA volume persistent state storage. Files are named after the Bluetooth device address to which they refer.</dd>
</dl><h2>EXAMPLES</h2>
<p>Emulate Bluetooth headset with A2DP and HSP support:</p> 
<pre>bluealsa -p a2dp-sink -p hsp-hs
</pre>
<p>On systems with more than one HCI device, it is possible to expose different profiles on different HCI devices. A system with three HCI devices might (for example) use <i>hci0</i> for an A2DP sink service named &quot;org.bluealsa.sink&quot; and both <i>hci1</i> and <i>hci2</i> for an A2DP source service named &quot;org.bluealsa.source&quot;. Such a setup might be created as follows:</p> 
<pre>bluealsa -B sink -i hci0 -p a2dp-sink &amp;
bluealsa -B source -i hci1 -i hci2 -p a2dp-source &amp;
</pre>
<p>Setup like this will also require a change to the BlueALSA D-Bus configuration file in order to allow connection with BlueALSA services with suffixed names. Please add following lines to the BlueALSA D-Bus policy:</p> 
<pre>...
&lt;allow send_destination=&quot;org.bluealsa.sink&quot; /&gt;
&lt;allow send_destination=&quot;org.bluealsa.source&quot; /&gt;
...
</pre>
<h2>COPYRIGHT</h2>
<p>Copyright (c) 2016-2024 Arkadiusz Bokowy.</p>
<p>The bluez-alsa project is licensed under the terms of the MIT license.</p> <h2>SEE ALSO</h2>
<p><b>bluealsa-aplay(1)</b>, <b>bluealsa-cli(1)</b>, <b>bluealsa-rfcomm(1)</b>, <b><a href="/docs/linux/man/1-bluetoothctl/">bluetoothctl</a>(1)</b>, <b>bluealsa-plugins(7)</b>, <b><a href="/docs/linux/man/8-bluetoothd/">bluetoothd</a>(8)</b></p> <dl> 
<dt><b>Project web site</b></dt> 
<dd>&lt;https://github.com/arkq/bluez-alsa&gt;</dd>
</dl>
