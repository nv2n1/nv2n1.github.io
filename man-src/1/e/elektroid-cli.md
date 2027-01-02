---
title: "elektroid-cli(1)"
name: "elektroid-cli"
section: "1"
letter: "e"
url: "/docs/linux/man/1-elektroid-cli/"
description: "elektroid-cli – Sample and MIDI device manager (CLI)"
---

<p>elektroid-cli – Sample and MIDI device manager (CLI)</p>
 <h2>SYNOPSIS</h2>
<pre><code>elektroid-cli [options] command</code></pre><h2>DESCRIPTION</h2>
<p><b>elektroid-cli</b> is part of Elektroid, a sample and MIDI device manager. See man elektroid for the GUI application.</p>
<p>With Elektroid you can easily upload and download audio files and manage different types of data on different MIDI devices, such as presets, projects or tunings. It can also be used to send and receive SysEx MIDI files.</p>
 <h2>SUPPORTED DEVICES</h2>
<dl> 
<dt>•</dt> 
<dd>Arturia MicroBrute</dd> 
<dt>•</dt> 
<dd>Arturia MicroFreak</dd> 
<dt>•</dt> 
<dd>Casio CZ-101</dd> 
<dt>•</dt> 
<dd>Elektron Analog Four MKI, MKII and Keys</dd> 
<dt>•</dt> 
<dd>Elektron Analog Heat MKI, MKII and +FX</dd> 
<dt>•</dt> 
<dd>Elektron Analog Rytm MKI and MKII</dd> 
<dt>•</dt> 
<dd>Elektron Digitakt I and II</dd> 
<dt>•</dt> 
<dd>Elektron Digitone I and II and Digitone Keys</dd> 
<dt>•</dt> 
<dd>Elektron Model:Cycles</dd> 
<dt>•</dt> 
<dd>Elektron Model:Samples</dd> 
<dt>•</dt> 
<dd>Elektron Syntakt</dd> 
<dt>•</dt> 
<dd>Eventide ModFactor, PitchFactor, TimeFactor, Space and H9</dd> 
<dt>•</dt> 
<dd>KORG padKONTROL</dd> 
<dt>•</dt> 
<dd>KORG Volca Sample and Volca Sample 2</dd> 
<dt>•</dt> 
<dd>Moog Little Phatty and Slim Phatty</dd> 
<dt>•</dt> 
<dd>Novation Summit and Peak</dd> 
<dt>•</dt> 
<dd>Samplers implementing MIDI SDS  </dd>
</dl> <h2>DEVICE COMMANDS</h2>
<p>Device commands operate over the device itself. For the commands that operate over the different types of data a device provides see the filesystem commands section.</p>
<dl> 
<dt>[ <b>ld</b> | <b>list-devices</b> ]</dt> 
<dd>List compatible devices</dd> 
<dt>[ <b>df</b> | <b>info-storage</b> ] device_number</dt> 
<dd>Show size and use of +Drive and RAM where available</dd> 
<dt><b>info</b> device_number</dt> 
<dd>Show device info</dd> 
<dt><b>send</b> file device_number</dt> 
<dd>Send MIDI data file to device</dd> 
<dt><b>receive</b> device_number file</dt> 
<dd>Receive MIDI data file from device</dd> 
<dt><b>upgrade</b> firmware device_number</dt> 
<dd>Upgrade the device</dd> 
<dt><b>play</b> file</dt> 
<dd>Play audio file</dd> 
<dt><b>record</b> file</dt> 
<dd>Record into file  </dd>
</dl> <h2>FILESYSTEM COMMANDS</h2>
<p>Different filesystem operations are implemented on different connectors so a command has one of the following forms:</p>
<dl> 
<dt>•</dt> 
<dd>connector, colon (':'), filesystem name, colon (':'), and the operation itself. This is the preferred way.</dd> 
<dt>•</dt> 
<dd>connector, hyphen ('-'), filesystem name, hyphen ('-'), and the operation itself. This should be avoided.</dd>
</dl>
<dl> 
<dt>Provided paths must always be prepended with the device id and a colon (':'), e.g. 0:/samples. Paths pointing to a data, sound or project file use the index of a file instead of its name.</dt> 
 
<dt>These are the available operations.</dt> 
 
<dt>[ <b>ls</b> | <b>list</b> ] device_number:path_to_directory</dt> 
<dd>List directory contents</dd> 
<dt><b>mkdir</b> device_number:path_to_directory</dt> 
<dd>Create a directory and its parent directories as needed</dd> 
<dt>[ <b>rmdir</b> | <b>rm</b> ] device_number:path_to_directory</dt> 
<dd>Delete a directory recursively</dd> 
<dt>[ <b>ul</b> | <b>upload</b> ] file device_number:path_to_file_or_directory</dt> 
<dd>Upload a file. If the path does not exist it will be created.</dd> 
<dt>[ <b>dl</b> | <b>download</b> | <b>rdownload</b> | <b>rdl</b> | <b>backup</b> ] device_number:path_to_file_or_directory [ destination ]</dt> 
<dd>Download a file into the destination directory or the current directory if not provided.</dd> 
<dt><b>mv</b> device_number:path_to_file_or_directory device_number:path_to_file_or_directory</dt> 
<dd>Move a file. If the destination path does not exist, it will be created.</dd> 
<dt><b>rm</b> device_number:path_to_file</dt> 
<dd>Delete a file</dd> 
<dt><b>cl</b> device_number:path_to_file</dt> 
<dd>Clear file</dd> 
<dt><b>cp</b> device_number:path_to_file device_number:path_to_file</dt> 
<dd>Copy a file</dd> 
<dt><b>sw</b> device_number:path_to_file device_number:path_to_file</dt> 
<dd>Swap files  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b> give verbose output. Use it more than once for more verbosity.</dt> 

</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>elektroid-cli ld</b></dt> 
<dd>lists the available devices.</dd> 
<dt><b>elektroid-cli info 0</b></dt> 
<dd>shows information about the device, including the connector and the available filesystems.</dd> 
<dt><b>elektroid-cli elektron:sample:ul square.wav 0:/waveforms</b></dt> 
<dd>uploads a sample to an Elektron device.</dd> 
<dt><b>elektroid-cli sds:mono-16b:dl 0:/1</b></dt> 
<dd>downloads a mono 16 bits sample from an SDS sampler.</dd> 
<dt><b>elektroid-cli summit:single:ls 0:/A</b></dt> 
<dd>lists Novation Summit single patches in bank A.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>The GitHub page provides some examples: &lt;https://dagargo.github.io/elektroid/&gt;</p>
 <h2>AUTHOR</h2>
<p>elektroid-cli was written by David García Goñi &lt;dagargo@gmail.com&gt;.</p>

<p>This manual page was written by Dennis Braun &lt;snd@debian.org&gt; for the Debian project (but may be used by others).</p>
