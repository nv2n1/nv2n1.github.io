---
title: "bluealsa-aplay(1)"
name: "bluealsa-aplay"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bluealsa-aplay/"
description: "bluealsa-aplay – a simple bluealsa player"
---

<p>bluealsa-aplay - a simple bluealsa player</p> <h2>SYNOPSIS</h2>
<pre><code>bluealsa-aplay [OPTION]... [BT-ADDR]...</code></pre><h2>DESCRIPTION</h2>
<p>Capture audio streams from Bluetooth devices (via <b>bluealsa(8)</b>) and play them to an ALSA playback device.</p>
<p>By default <b>bluealsa-aplay</b> captures audio from all connected Bluetooth devices. It is possible to select specific Bluetooth devices by providing a list of <i>BT-ADDR</i> MAC addresses. Using the special MAC address <b>00:00:00:00:00:00</b> will disable device filtering - the same as the default behavior.</p> <h2>OPTIONS</h2> <dl> 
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
<p>If <b>bluealsa-aplay</b> was built with debug enabled, then an additional, lowest, level is available:</p> <dl> 
<dt>•</dt> 
<dd><b>debug</b> - debug messages</dd>
</dl>
<p>If this option is not given then the default is to use the lowest level (i.e., all messages are logged).</p>
<dl> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>Make the output more verbose.</dd> 
<dt><b>-l<b>,</b><b> --list-devices</b></b></dt> 
<dd>List connected Bluetooth audio devices.</dd> 
<dt><b>-L<b>,</b><b> --list-pcms</b></b></dt> 
<dd>List available Bluetooth audio PCMs on connected devices.</dd> 
<dt><b>-B</b><i> NAME,<b></b></i><b><b> --dbus</b><b>=</b></b><i><b>NAME</b></i></dt> 
<dd>BlueALSA service name suffix. For more information see <b>--dbus=NAME</b> option of <b>bluealsa(8)</b> service daemon.</dd> 
<dt><b>-D</b><i> NAME,<b></b></i><b><b> --pcm</b><b>=</b></b><i><b>NAME</b></i></dt> 
<dd>Select ALSA playback PCM device to use for audio output. The default is <b>default</b>. <p>Internally, <b>bluealsa-aplay</b> does not perform any audio transformations nor streams mixing. If multiple Bluetooth devices are connected it simply opens a new connection to the ALSA PCM device for each stream. Selected hardware parameters like sampling frequency and number of channels are taken from the audio profile of a particular Bluetooth connection. Note, that each connection can have a different setup.</p> <p>If playing multiple streams at the same time is not desired, it is possible to change that behavior by using the <b>--single-audio</b> option.</p> <p>For more information see the EXAMPLES section below.</p> </dd> 
<dt><b>--pcm-buffer-time<b>=</b></b><i><b>INT</b></i></dt> 
<dd>Set the playback PCM buffer duration time to <i>INT</i> microseconds. The default is 500000. It is recommended to choose a buffer time that is an exact multiple of the period time to avoid potential issues with some ALSA plugins (see --pcm-period-time option below). ALSA may choose the nearest available alternative if the requested value is not supported. <p>If you experience underruns on the ALSA device then a larger buffer may help. However, a larger buffer will also increase the latency. For reliable performance the buffer time should be at least 3 times the period time.</p> </dd> 
<dt><b>--pcm-period-time<b>=</b></b><i><b>INT</b></i></dt> 
<dd>Set the playback PCM period duration time to <i>INT</i> microseconds. The default is 100000. ALSA may choose the nearest available alternative if the requested value is not supported. <p>The ALSA <b>rate</b> plugin, which may be invoked by <b>plug</b>, does not always produce the exact required effective sample rate because of rounding errors in the conversion between period time and period size. This can have a significant impact on synchronization &quot;drift&quot;, especially with small period sizes, and can also result in stream underruns (if the effective rate is too fast) or dropped A2DP frames in the <b>bluealsa(8)</b> server (if the effective rate is too slow). This effect is avoided if the selected period time results in an exact integer number of frames for both the source rate (Bluetooth) and sink rate (hardware card). For example, in the case of Bluetooth stream sampled at 44100Hz playing to a hardware device that supports only 48000Hz, choosing a period time that is a multiple of 10000 microseconds will result in zero rounding error. (10000 µs at 44100Hz is 441 frames, and at 48000Hz is 480 frames).</p> <p>See also dmix in the <b>NOTES</b> section below for more information on rate calculation rounding errors.</p> </dd> 
<dt><b>--volume<b>=</b></b><i><b>TYPE</b></i></dt> 
<dd>Select the desired method of implementing remote volume control. <i>TYPE</i> may be one of four values:</dd>
</dl> <ul> <li><b>auto</b> - the volume control method is determined by the BlueALSA PCM. This is the default when this option is not given. <b>bluealsa-aplay</b> operates its configured ALSA mixer control to apply volume change requests received from the remote Bluetooth device if and only if the PCM is using native (&quot;pass-through&quot;) volume control.</li> <li><b>mixer</b> - <b>bluealsa-aplay</b> will force the BlueALSA PCM volume mode setting to native (&quot;pass-through&quot;) before starting the PCM stream, and then operate the same as for <b>auto</b> above.</li> <li><b>none</b> - <b>bluealsa-aplay</b> will force the BlueALSA PCM volume mode setting to native (&quot;pass-through&quot;) before starting the PCM stream. It will not operate its configured ALSA mixer. This can be used to effectively disable remote volume control; or it can be used to allow some other application to apply remote volume change requests.</li> <li><b>software</b> - <b>bluealsa-aplay</b> will force the BlueALSA PCM volume mode setting to soft-volume (&quot;software&quot;) and then will not operate its configured ALSA mixer. This can be used to enable remote volume control without using an ALSA mixer.</li>
</ul>
<p>See Volume control in the <b>NOTES</b> section below for more information on volume control.</p>
<dl> 
<dt><b>-M</b><i> NAME,<b></b></i><b><b> --mixer-device</b><b>=</b></b><i><b>NAME</b></i></dt> 
<dd>Select ALSA mixer device to use for controlling audio output mute state and volume level. In order to use this feature, BlueALSA PCM can not use software volume. The default is <b>default</b>.</dd> 
<dt><b>--mixer-name<b>=</b></b><i><b>NAME</b></i></dt> 
<dd>Set the name of the ALSA simple mixer control to use. The default is <b>Master</b>. <p>To work with <b>bluealsa-aplay</b> this simple control must provide decibel scaling information for the volume control. Most, but not all, modern sound cards do provide this information.</p> </dd> 
<dt><b>--mixer-index<b>=</b></b><i><b>NUM</b></i></dt> 
<dd>Set the index of the ALSA simple mixer control. The default is <b>0</b>. <p>This is required only if the simple mixer control name applies to multiple simple controls on the same card. This is most common with HDMI devices for which the index indicates the controlled HDMI PCM device.</p> </dd> 
<dt><b>--profile-a2dp</b></dt> 
<dd>Use A2DP profile (default).</dd> 
<dt><b>--profile-sco</b></dt> 
<dd>Use SCO profile. <p>Note: Only one of A2DP or SCO can be used. If both are specified, the last one given will be selected.</p> </dd> 
<dt><b>--single-audio</b></dt> 
<dd>Allow only one Bluetooth device to play audio at a time. If multiple devices are connected, only the first to start will play, the others will be paused. When that first device stops, then the next to send audio will be played. <p>Without this option, <b>bluealsa-aplay</b> plays audio from all selected Bluetooth devices. Please note that playing from all Bluetooth devices at a time requires used PCM to be able to mix audio from multiple sources (i.e., it can be opened more than once; for example the ALSA <b>dmix</b> plugin).</p> </dd>
</dl><h2>NOTES</h2> <h3>Volume control</h3>
<p>If the Bluetooth PCM is using BlueALSA soft-volume volume control, then volume adjustment will have been applied to the PCM stream within the <b>bluealsa</b> daemon; so <b>bluealsa-aplay</b> does not operate the mixer control in this case.</p>
<p>When using <b>--volume=none</b> or <b>--volume=software</b>, then the mixer options <b>--mixer-device</b>, <b>--mixer-name</b> and <b>--mixer-index</b> are ignored, and <b>bluealsa-aplay</b> will not operate any mixer controls, even if some other application changes the PCM volume mode to native while in use.</p>
<p>When using <b>--volume=auto</b> or <b>--volume=mixer</b> the ALSA mixer control will be operated only when the PCM stream is active, (i.e., the remote device is sending audio). If a connected remote device requests a volume change when no active stream is playing, then <b>bluealsa-aplay</b> will ignore that request. When the audio stream starts then <b>bluealsa-aplay</b> will change the Bluetooth volume to match the current setting of the ALSA mixer control.</p>
<p>Native Bluetooth volume control for A2DP relies on AVRCP volume control in BlueZ, which has not always been reliably implemented. It is recommended to use BlueZ release 5.65 or later to be certain that native A2DP volume control will always be available with those devices which provide it.</p>
<p>See <b>bluealsa(8)</b> for more information on native and soft-volume volume control.</p> <h3>dmix</h3>
<p>The ALSA <i>dmix</i> plugin will ignore the period and buffer times selected by the application (because it has to allow connections from multiple applications). Instead it will choose its own values, which can lead to rounding errors in the period size calculation when used with the ALSA <i>rate</i> plugin. To avoid this, it is recommended to explicitly define the hardware period size and buffer size for dmix in your ALSA configuration. For example, suppose we want a period time of 100000 µs and a buffer holding 5 periods with an Intel 'PCH' card:</p> 
<pre>defaults.dmix.PCH.period_time 100000
defaults.dmix.PCH.periods 5
</pre>
<p>Alternatively we can define a PCM with the required setting:</p> 
<pre>pcm.dmix_rate_fix {
    type plug
    slave.pcm {
        type dmix
        ipc_key 12345
        slave {
            pcm &quot;hw:0,0&quot;
            period_time 100000
            periods 5
        }
    }
}
</pre>
<h2>EXAMPLES</h2>
<p>The simplest usage of <b>bluealsa-aplay</b> is to run it with no arguments. It will play audio from all connected Bluetooth devices to the <b>default</b> ALSA playback PCM.</p> 
<pre>bluealsa-aplay
</pre>
<p>If there is more than one sound card attached one can create a setup where the audio of a particular Bluetooth device is played to a specific sound card. The setup below shows how to do this using the <b>--pcm=NAME</b> option and known Bluetooth device addresses.</p>
<p>Please note that in the following example we assume that the second card is named &quot;USB&quot; and the appropriate mixer control is named &quot;Speaker&quot;. Real names of attached sound cards can be obtained by running <b>aplay -l</b>. A list of control names for a card called &quot;USB&quot; can be obtained by running <b>amixer -c USB scontrols</b>.</p> 
<pre>bluealsa-aplay --pcm=default 94:B8:6D:AF:CD:EF F8:87:F1:B8:30:85 &amp;
bluealsa-aplay --pcm=default:USB C8:F7:33:66:F0:DE &amp;
</pre>
<p>Also, it might be desired to specify ALSA mixer device and/or control element for each ALSA playback PCM device. This will be mostly useful when BlueALSA PCM does not use software volume (for more information see <b>--volume</b> option above).</p> 
<pre>bluealsa-aplay --pcm=default 94:B8:6D:AF:CD:EF F8:87:F1:B8:30:85 &amp;
bluealsa-aplay --pcm=default:USB --mixer-device=hw:USB --mixer-name=Speaker C8:F7:33:66:F0:DE &amp;
</pre>
<p>Such setup will route <b>94:B8:6D:AF:CD:EF</b> and <b>F8:87:F1:B8:30:85</b> Bluetooth devices to the <b>default</b> ALSA playback PCM device and <b>C8:F7:33:66:F0:DE</b> device to the USB sound card. For the USB sound card the <b>Speaker</b> control element will be used as a hardware volume control knob.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2016-2023 Arkadiusz Bokowy.</p>
<p>The bluez-alsa project is licensed under the terms of the MIT license.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-amixer/">amixer</a>(1)</b>, <b><a href="/docs/linux/man/1-aplay/">aplay</a>(1)</b>, <b>bluealsa-rfcomm(1)</b>, <b>bluealsa(8)</b></p> <dl> 
<dt><b>Project web site</b></dt> 
<dd>&lt;https://github.com/arkq/bluez-alsa&gt;</dd>
</dl>
