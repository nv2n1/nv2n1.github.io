---
title: "pibootctl(1)"
name: "pibootctl"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pibootctl/"
description: "pibootctl – pibootctl manual"
---

<p>pibootctl – pibootctl manual</p> <h2>SYNOPSIS</h2>
<pre><code>pibootctl [-h] [--version] command ...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pibootctl</b> utility exists to query and manipulate the boot configuration of the Raspberry Pi. It also permits easy storage and retrieval of boot configurations. Each of the commands provided by the utility are listed in the following section.</p> <h2>COMMANDS</h2> <dl> 
<dt><b>diff</b></dt> 
<dd>Display the differences between the specified boot configuration and the current one, or another specified configuration.</dd> 
<dt><b>get</b></dt> 
<dd>Retrieve the value of specified setting(s).</dd> 
<dt><b>help</b></dt> 
<dd>The default command, which describes the specified command or configuration setting.</dd> 
<dt><b>list</b></dt> 
<dd>List the stored boot configurations.</dd> 
<dt><b>load</b></dt> 
<dd>Restore the named boot configuration to be used at the next boot.</dd> 
<dt><b>remove</b></dt> 
<dd>Delete the specified boot configuration.</dd> 
<dt><b>rename</b></dt> 
<dd>Rename the specified boot configuration.</dd> 
<dt><b>save</b></dt> 
<dd>Save the current boot configuration to the specified name.</dd> 
<dt><b>set</b></dt> 
<dd>Modify or reset the specified configuration setting(s).</dd> 
<dt><b>show</b></dt> 
<dd>Show the specified stored configuration.</dd> 
<dt><b>status</b></dt> 
<dd>Output the current boot configuration; by default this only prints modified settings.</dd>
</dl><h2>USAGE</h2>
<p>Typically, the status command is the first used, to determine the current boot configuration:</p> 
<pre>$ pibootctl status
+------------------------+-------+
| Name                   | Value |
|------------------------+-------|
| i2c.enabled            | on    |
| spi.enabled            | on    |
| video.overscan.enabled | off   |
+------------------------+-------+
</pre>
<p>After which the save command might be used to take a backup of the configuration before editing it with the set command:</p> 
<pre>$ sudo pibootctl save default
$ sudo pibootctl set camera.enabled=on gpu.mem=128
$ sudo pibootctl save cam
</pre>
<p><b>NOTE:</b></p> <p>Note that commands which modify the content of the boot partition (e.g. save and set) are executed with <b>sudo</b> as root privileges are typically required.</p><p>The configuration of <b>pibootctl</b> itself dictates where the stored configurations are placed on disk. By default this is under a &quot;pibootctl&quot; directory on the boot partition, but this can be changed in the <b>pibootctl</b> configuration. The application attempts to read its configuration from the following locations on startup:</p> <ul> <li><b>/lib/pibootctl/pibootctl.conf</b></li> <li><b>/etc/pibootctl.conf</b></li> <li><b>$XDG_CONFIG_HOME/pibootctl.conf</b></li>
</ul><p>The final location is only intended for developers working on <b>pibootctl</b> itself. The others should be used by packages providing pibootctl on your chosen OS.</p>
<p>Stored boot configurations are simply <i>PKZIP</i> &lt;<b>https://en.wikipedia.org/wiki/Zip_(file_format)</b>&gt; files containing the files that make up the boot configuration (sometimes this is just the <b>config.txt</b> file, and sometimes other files may be included).</p>
<p><b>NOTE:</b></p> <p>In the event that your system is unable to boot (e.g. because of mis-configuration), you can restore a stored boot configuration simply by unzipping the stored configuration back into the root of the boot partition.</p><p>In other words, you can simply place your Pi's SD card in a Windows or MAC OS X computer which should automatically mount the boot partition (which is the only partition that these OS' will understand on the card), find the &quot;pibootctl&quot; folder and under there you should see all your stored configurations as .zip files. Unzip one of these into the folder above &quot;pibootctl&quot;, overwriting files as necessary and you have restored your boot configuration.</p>
<p>The diff command can be used to discover the differences between boot configurations:</p> 
<pre>$ pibootctl diff default
+------------------------+---------------+-------------+
| Name                   | &lt;Current&gt;     | default     |
|------------------------+---------------+-------------|
| boot.firmware.filename | 'start_x.elf' | 'start.elf' |
| boot.firmware.fixup    | 'fixup_x.dat' | 'fixup.dat' |
| camera.enabled         | on            | off         |
| gpu.mem                | 128 (Mb)      | 64 (Mb)     |
+------------------------+---------------+-------------+
</pre>
<p><b>NOTE:</b></p> <p>Some settings indirectly affect others. Even though we did not explicitly set <b>boot.firmware.filename</b>, setting <b>camera.enabled</b> affected its default value.</p><p>The help command can be used to display the help screen for each sub-command:</p> 
<pre>$ pibootctl help save
usage: pibootctl save [-h] [-f] name
Store the current boot configuration under a given name.
positional arguments:
  name         The name to save the current boot configuration under; can
               include any characters legal in a filename
optional arguments:
  -h, --help   show this help message and exit
  -f, --force  Overwrite an existing configuration, if one exists
</pre>
<p>Additionally, help will accept setting names to display information about the defaults and underlying commands each setting represents:</p> 
<pre>$ pibootctl help camera.enabled
      Name: camera.enabled
   Default: off
Command(s): start_x, start_debug, start_file, fixup_file
Enables loading the Pi camera module firmware. This implies that
start_x.elf (or start4x.elf) will be loaded as the GPU firmware rather than
the default start.elf (and the corresponding fixup file).
Note: with the camera firmware loaded, gpu.mem must be 64Mb or larger
(128Mb is recommended for most purposes; 256Mb may be required for complex
processing pipelines).
</pre>
<p>The list command can be used to display the content of the configuration store, and load to restore previously saved configurations:</p> 
<pre>$ pibootctl list
+---------+--------+---------------------+
| Name    | Active | Timestamp           |
|---------+--------+---------------------|
| cam     | x      | 2020-03-11 21:29:56 |
| default |        | 2020-03-11 21:29:13 |
+---------+--------+---------------------+
$ sudo pibootctl load default
</pre>
<h2>AUTHOR</h2>
<p>Dave Jones</p> <h2>COPYRIGHT</h2>
<p>2019-2020 Dave Jones</p>
