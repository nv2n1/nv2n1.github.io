---
title: "bluealsa-cli(1)"
name: "bluealsa-cli"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bluealsa-cli/"
description: "bluealsa-cli – a simple command line interface for the BlueALSA D-Bus API"
---

<p>bluealsa-cli - a simple command line interface for the BlueALSA D-Bus API</p> <h2>SYNOPSIS</h2>
<pre><code>bluealsa-cli [OPTION]... [COMMAND [ARG]...]</code></pre><h2>DESCRIPTION</h2>
<p><b>bluealsa-cli</b> provides command-line access to the BlueALSA D-Bus API &quot;org.bluealsa.Manager1&quot; and &quot;org.bluealsa.PCM1&quot; interfaces and thus allows introspection and some control of BlueALSA PCMs while they are running.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Output a usage message. When used before the <i>COMMAND</i> prints a list of options and commands. When used as a <i>COMMAND</i> <i>ARG</i> prints help specific to that <i>COMMAND</i></dd> 
<dt><b>-V<i>,</i><b> --version</b></b></dt> 
<dd>Output the version number.</dd> 
<dt><b>-B</b><i> NAME,<b></b></i><b><b> --dbus</b><b>=</b></b><i><b>NAME</b></i></dt> 
<dd>BlueALSA service name suffix. For more information see <b>--dbus</b> option of <b>bluealsa(8)</b> service daemon.</dd> 
<dt><b>-q<b>,</b><b> --quiet</b></b></dt> 
<dd>Do not print any error messages.</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>Include extra information in normal output - see COMMANDS for details. This option can be used multiple times to increase verbosity.</dd>
</dl><h2>COMMANDS</h2>
<p>If no <i>COMMAND</i> is given, the default is <b>status</b>.</p>
<p>All commands may be given the <i>ARG</i> <b>--help</b>, other <i>ARGs</i> are described against each command below.</p>
<p>The <i>PCM_PATH</i> command argument, where required, must be a BlueALSA PCM D-Bus path. Use the command <b>list-pcms</b> to obtain a list of valid PCM D-Bus paths.</p> <dl> 
<dt><b>status</b></dt> 
<dd>Print properties of the service: service name, build version, in-use Bluetooth adapters, available profiles and codecs. Example output:</dd>
</dl> 
<pre>Service: org.bluealsa
Version: v4.1.1
Adapters: hci0 hci1
Profiles:
  A2DP-source : SBC AAC
  HFP-AG      : CVSD mSBC
  HSP-AG      : CVSD
</pre>
<dl> 
<dt><b>list-services</b></dt> 
<dd>Print a name list of all running BlueALSA D-Bus services, one per line.</dd> 
<dt><b>list-pcms</b></dt> 
<dd>Print a list of BlueALSA PCM D-Bus paths, one per line. <p>If the <b>--verbose</b> option is given then the properties of each connected PCM are printed after each path, one per line, in the same format as the <b>info</b> command.</p> </dd> 
<dt><b>info <i>PCM_PATH</i></b></dt> 
<dd>Print the properties and available codecs of the given PCM. The properties are printed one per line, in the format 'PropertyName: Value'. Values are presented in human-readable format - for example the Volume property is printed as: <p><b>Volume: L: 127 R: 127</b></p> <p>The list of available A2DP codecs requires BlueZ SEP support (BlueZ &gt;= 5.52)</p> </dd> 
<dt><b>codec [-c NUM] [-s NUM] [--force] <i>PCM_PATH</i> [<i>CODEC</i>[:<i>CONFIG</i>]]</b></dt> 
<dd>Get or set the Bluetooth codec used by the given PCM. <p>If <i>CODEC</i> is given, change the codec to be used by the given PCM. This command will terminate the PCM if it is currently running.</p> <p>If <i>CODEC</i> is not given, print a list of additional codecs supported by the given PCM and the currently selected codec. The level of detail in the output depends on the verbosity level.</p> <p>Optionally, for A2DP codecs, one can specify A2DP codec configuration which should be selected. The <i>CONFIG</i> shall be given as a hexadecimal string. If this parameter is omitted, BlueALSA will select default configuration based on codec capabilities of connected Bluetooth device.</p> <p>Given A2DP codec configuration shall be a valid configuration in respect to the capabilities of connected Bluetooth device and the BlueALSA itself. If the given configuration is not valid, this command will fail with an error. In such case, one can use the <b>--force</b> option to force the selection of the configuration. However, this may result in a non-working connection and in the worst case it may crash remote Bluetooth device!</p> <p>Selecting an A2DP codec and listing available A2DP codecs requires BlueZ SEP support (BlueZ &gt;= 5.52).</p> <p>BlueALSA does not support changing the HFP codec from an HFP-HF node. The codec can only be changed from the HFP-AG node. Using the <b>bluealsa-cli codec</b> command to set the codec from an HFP-HF node fails, reporting an input/output error.</p> <p>Selecting the HFP codec when using oFono is not supported.</p> </dd> 
<dt><b>volume <i>PCM_PATH</i> [<i>VOLUME</i> [<i>VOLUME</i>]]</b></dt> 
<dd>Get or set the volume value of the given PCM. <p>If <i>VOLUME</i> is given, set the loudness component of the volume property of the given PCM.</p> <p>If only one value <i>VOLUME</i> is given it is applied to all channels. For stereo (2-channel) PCMs the first value <i>VOLUME</i> is applied to channel 1 (Left), and the second value <i>VOLUME</i> is applied to channel 2 (Right). For mono (1-channel) PCMs the second value <i>VOLUME</i> is ignored.</p> <p>Valid A2DP values for <i>VOLUME</i> are 0-127, valid HFP/HSP values are 0-15.</p> </dd> 
<dt><b>mute <i>PCM_PATH</i> [<i>STATE</i> [<i>STATE</i>]]</b></dt> 
<dd>Get or set the mute switch of the given PCM. <p>If <i>STATE</i> argument(s) are given, set mute component of the volume property of the given PCM. The second <i>STATE</i> argument is used for stereo PCMs as described for the <b>volume</b> command.</p> <p>The <i>STATE</i> value can be one of <b>on</b>, <b>yes</b>, <b>true</b>, <b>y</b> or <b>1</b> for mute on, or <b>off</b>, <b>no</b>, <b>false</b>, <b>n</b> or <b>0</b> for mute off.</p> </dd> 
<dt><b>soft-volume <i>PCM_PATH</i> [<i>STATE</i>]</b></dt> 
<dd>Get or set the SoftVolume property of the given PCM. <p>If the <i>STATE</i> argument is given, set the SoftVolume property for the given PCM. This property determines whether BlueALSA will make volume control internally or will delegate this task to BlueALSA PCM client or connected Bluetooth device respectively for PCM sink or PCM source.</p> <p>The <i>STATE</i> value can be one of <b>on</b>, <b>yes</b>, <b>true</b>, <b>y</b> or <b>1</b> for soft-volume on, or <b>off</b>, <b>no</b>, <b>false</b>, <b>n</b> or <b>0</b> for soft-volume off.</p> </dd> 
<dt><b>delay-adjustment <i>PCM_PATH</i> [<i>ADJUSTMENT</i>]</b></dt> 
<dd>Get or set the DelayAdjustment property of the given PCM for the current codec. <p>If the <i>ADJUSTMENT</i> argument is given, set the DelayAdjustment property for the current codec in the given PCM. This property may be used by clients to adjust the reported audio delay and may be useful with PCM devices that do not report an accurate Delay property.</p> <p>The <i>ADJUSTMENT</i> value is in milliseconds and must be a decimal number with optional sign prefix (e.g. <b>250</b>, <b>-500</b>, <b>+360.4</b>). The permitted range is [-3276.8, 3276.7].</p> </dd> 
<dt><b>monitor [-p[PROPS] | --properties[=PROPS]]</b></dt> 
<dd>Listen for D-Bus signals indicating adding/removing BlueALSA interfaces. Also detect service running and service stopped events, and optionally PCM property change events. Print a line on standard output for each one received. <p>PCM event output lines are formed as:</p> <p><b>PCMAdded PCM_PATH</b></p> <p><b>PCMRemoved PCM_PATH</b></p> <p>If the <b>--verbose</b> option is given then the properties of each added PCM are printed after the PCMAdded line, one per line, in the same format as the <b>info</b> command. In this case a blank line is printed after the last property.</p> <p>RFCOMM event output lines are formed as:</p> <p><b>RFCOMMAdded RFCOMM_PATH</b></p> <p><b>RFCOMMRemoved RFCOMM_PATH</b></p> <p>Service start/stop event lines are formed as:</p> <p><b>ServiceRunning SERVICE_NAME</b></p> <p><b>ServiceStopped SERVICE_NAME</b></p> <p>When the monitor starts, it begins by printing a <b>ServiceRunning</b> or <b>ServiceStopped</b> message according to the current state of the service.</p> <p>If the <b>-p</b> or <b>--properties</b> option is given then also detect changes to certain PCM properties. Print a line on standard output for each property change. The output lines are formed as:</p> <p><b>PropertyChanged PCM_PATH PROPERTY_NAME VALUE</b></p> <p>Property names than can be monitored are <b>Codec</b>, <b>Running</b>, <b>SoftVolume</b> and <b>Volume</b>.</p> <p>The value for Volume is a hexadecimal 16-bit encoding where data for channel 1 is stored in the upper byte, channel 2 is stored in the lower byte. The highest bit of both bytes determines whether channel is muted.</p> <p><i>PROPS</i> is an optional comma-separated list of property names to be monitored. If given, only changes to those properties listed will be printed. If this argument is not given then changes to any of the above properties are printed.</p> </dd> 
<dt><b>open [--hex] <i>PCM_PATH</i></b></dt> 
<dd>Transfer raw audio frames to or from the given PCM. For sink PCMs the frames are read from standard input and written to the PCM. For source PCMs the frames are read from the PCM and written to standard output. The format, channels and sampling rate must match the properties of the PCM, as no format conversions are performed by this tool. <p>With the <b>--hex</b> option, the data is read or written as hexadecimal strings.</p> </dd>
</dl><h2>COPYRIGHT</h2>
<p>Copyright (c) 2016-2023 Arkadiusz Bokowy.</p>
<p>The bluez-alsa project is licensed under the terms of the MIT license.</p> <h2>SEE ALSO</h2>
<p><b>bluealsa(8)</b>, <b>bluealsa-aplay(1)</b>, <b>bluealsa-rfcomm(1)</b></p> <dl> 
<dt><b>Project web site</b></dt> 
<dd>&lt;https://github.com/arkq/bluez-alsa&gt;</dd>
</dl>
