---
title: "xine(5)"
name: "xine"
section: "5"
letter: "x"
url: "/docs/linux/man/5-xine/"
description: "xine – a free video player"
---

<p>xine – a free video player</p> <h2>MRL (media resource locator)</h2>
<p>MRLs are similar to URLs in your web browser. They describe the media to read from. Valid MRLs may be plain file names or one of the following (see also the notes below):</p>
<dl> 
<dt>• Filesystem:</dt> 
<dd><b>file:</b><i>&lt;path&gt;</i> <br/> <b>fifo:</b><i>&lt;path&gt;</i> <br/> <b>stdin:/</b></dd> 
<dt>• CD and DVD:</dt> 
<dd><b>dvd:/[</b><i>device_name</i><b>][/</b><i>title</i><b>[.</b><i>part</i><b>]]</b> <br/> <b>dvd:/</b><i>DVD_image_file</i><b>[/</b><i>title</i><b>[.</b><i>part</i><b>]]</b> <br/> <b>dvd:/</b><i>DVD_directory</i><b>[/</b><i>title</i><b>[.</b><i>part</i><b>]]</b> <br/> (use the path of the directory which contains VIDEO_TS) <br/> <b>vcd://[</b><i>CD_image_or_device_name</i><b>][@[</b><i>letter</i><b>]</b><i>number</i><b>]</b> <br/> <b>vcdo://</b><i>track_number</i> <br/> <b>cdda:/[</b><i>device</i><b>][/</b><i>track_number</i><b>]</b></dd> 
<dt>• Video devices:</dt> 
<dd><b>v4l://[</b><i>tuner_device</i><b>/</b><i>frequency</i><b>]</b> <br/> <b>v4l2://</b><i>tuner_device</i> <br/> <b>dvb://</b><i>channel_number</i> <br/> (nth channel in your channels.conf) <br/> <b>dvb://</b><i>channel_name</i> <br/> <b>dvbc://</b><i>channel_name</i><b>:</b><i>tuning_parameters</i> <br/> <b>dvbs://</b><i>channel_name</i><b>:</b><i>tuning_parameters</i> <br/> <b>dvbt://</b><i>channel_name</i><b>:</b><i>tuning_parameters</i> <br/> <b>dvba://</b><i>channel_name</i><b>:</b><i>tuning_parameters</i> <br/> <b>pvr:/</b><i>tmp_files_path</i><b>!</b><i>saved_files_path</i><b>!</b><i>max_page_age</i> <br/> (for WinTV PVR 250 and 350)</dd> 
<dt>• Network:</dt> 
<dd><b>http://</b><i>host...</i> <br/> <b>tcp://</b><i>host</i><b>[:</b><i>port</i><b>]</b> <br/> <b>udp://</b><i>host</i><b>[:</b><i>port</i><b>[?iface=</b><i>interface</i><b>]]</b> <br/> <b>rtp://</b><i>host</i><b>[:</b><i>port</i><b>[?iface=</b><i>interface</i><b>]]</b> <br/> (default port for tcp, udp and rtp is 7658) <br/> <b>smb://...</b> <br/> <b>mms://</b><i>host...</i> <br/> <b>pnm://</b><i>host...</i> <br/> <b>rtsp://</b><i>host...</i><b> (requires Real codecs)</b></dd>
</dl>
<p>Additional input plugins will provide additional MRL types. The ones listed above are available with stock libxine.</p>
<p><b>NOTE:</b> where a file name is required, the <i>full path must be</i> <i>provided</i> - from a shell, you can normally use <b>&quot;$PWD/file&quot;</b> or <b>&quot;$(pwd)/file&quot;</b> or <b>&quot;`pwd`/file&quot;</b> if the file is in the current directory. (Which one depends on your shell; all three work in bash. Also, normal URL encoding rules apply; `%', in particular, must be encoded as `%25'.)</p>
<p>As of xine-lib 1.1.3, the DVD title number may be 0 (select navigation) and the chapter number may be 0 (full title).</p>
 <h3>VCD MRL Syntax</h3>
<p>A simple <b>vcd:/</b> runs the default item (e.g. perhaps track 1 or entry 0) using the default VCD device (perhaps /dev/cdrom). Both the default item and default device are user-configurable.</p>
<p>It is however also possible to specify both Video CD device/filename and item explicitly in the MRL.</p>
<p>For example <b>vcd:/dev/dvd</b> specifies the default entry using device /dev/dvd which might useful if this is your DVD which is different than your CD-ROM device and your DVD drive can play CD's. And <b>vcd://test_svcd_ntsc.cue</b> specifies the cue file for CD image on disk. (test_svcd_ntsc.bin is the corresponding bin file, but using that won't work.)</p>
<p>After the optional device name or file name, you can name the kind of unit, preceded by a colon. An MRL which ends in a colon is like not adding it at all: the default entry type and number is used. Items come in 4 flavours: &quot;<b>Track</b>&quot;, &quot;<b>Entry</b>&quot;, &quot;<b>Playback</b>&quot; and &quot;<b>Segment</b>&quot;. These units are indicated with the capital first letter of each type: <b>T</b>, <b>E</b>, <b>P</b>, <b>S</b>, <b>s</b>. An uppercase <b>S</b> in the MRL display indicates a NTSC segment while a lowercase <b>s</b> indicates a PAL segment. However, when you enter an MRL, the case of these letters is insignificant.</p>
<p>Depending on the Video CD, you might not have any playable segments (<b>S</b>,<b>s</b>) or playback control (<b>P</b>). If you give a MRL that refers to a playback control entry but there is no playback control, your playback number will silently be converted into the corresponding entry number.</p>
<p>You can configure various things that affect MRLs are selected when there is some ambiguity in the MRL name. <i>media.vcd.autoplay</i> sets what kind of unit to to use in a MRL is none is given. Another configuration setting, <i>vcd.device</i>, determines what device to use if that part is not given. When you hit the VCD button, that is equivalent to entering <b>vcd:/</b> and thus these two configuration settings are used to expand the MRL.</p>
<p>Some examples of MRLs are given below. In the examples, we assume the following configuration settings:</p>

<dl> 
<dt><b>vcd://</b></dt> 
<dd>Play (navigate) default item (in this case Entry ID 0) from the default device (in this case set to /dev/cdrom)</dd> 
<dt><b>vcd://@</b></dt> 
<dd>Same as above</dd> 
<dt><b>vcd:///dev/cdrom@</b></dt> 
<dd>Same effect as above since the default device is set to /dev/cdrom.</dd> 
<dt><b>vcd:///dev/cdrom@E0</b></dt> 
<dd>Same as above. But note that this is because we have autoplay:entry which is no longer the default value.</dd> 
<dt><b>vcd:///dev/cdrom2@</b></dt> 
<dd>Play (navigate) the default item of /dev/cdrom2</dd> 
<dt><b>vcd:///dev/cdrom2</b></dt> 
<dd>should be same as above but is currently broken?</dd> 
<dt><b>vcd:///dev/cdrom2@T1</b></dt> 
<dd>Play Track 1 from /dev/cdrom2</dd> 
<dt><b>vcd:///dev/cdrom@S1</b></dt> 
<dd>Play segment 1 from /dev/cdrom. This assumes that there *is* a segment 1. Check the MRL list to see if that is the case.</dd> 
<dt><b>vcd://@P1</b></dt> 
<dd>Play playlist item 1 from default device. If there is no playback control, the MRL will be converted into vcd:/@E0. Again check the MRL list to see if there is a P1.</dd> 
<dt><b>vcd://@P1*</b></dt> 
<dd>Probably same as above.</dd> 
<dt><b>vcd:///dev/cdrom@E1</b></dt> 
<dd>Play Entry id 1 from default device.</dd> 
<dt><b>vcd://@S0</b></dt> 
<dd>Play segment 0 from default device.</dd> 
<dt><b>vcd://@3</b></dt> 
<dd>Play track 3 from default device.</dd> 
<dt><b>vcd:///dev/cdrom2:1</b></dt> 
<dd>Play track 1 from /dev/cdrom2.</dd> 
<dt><b>vcd:///tmp/ntsc.cue@</b></dt> 
<dd>Play default item (E0) of /tmp/ntsc.bin. Note trailing <b>@</b>.</dd> 
<dt><b>vcd://ntsc.cue/@E0</b></dt> 
<dd>Play entry 0 of ntsc.bin.</dd> 
<dt><b>vcd:///tmp/ntsc.nrg/@E0</b></dt> 
<dd>Play entry 0 of /tmp/ntsc.nrg (Nero file). Works for some simple Nero images.</dd>
</dl> <h3>DVB</h3>
<p>DVB MRLs require that xine-lib/channels.conf exists in $XDG_CONFIG_HOME/ or ~/.config/ and contains valid data. This can be obtained by generating a tuning file using the LinuxTV DVB apps utility &quot;scan&quot; (or &quot;dvbscan&quot; if you're using a version newer than 1.1.0):</p>
<p><b>scan -o zap /usr/share/doc/dvb-utils/examples/scan/dvb-t/uk-PontopPike &gt;~/.config/xine-lib/channels.conf</b></p>
<p>(This example is for the writer's local transmitter, using a file from the Debian dvb-utils package.)</p>
<p>For the dvbc, dvbs and dvbt MRLs, tuning parameters are expected, taking one of the following forms:</p>
<dl> 
<dt><b>DVB-S</b></dt> 
<dd>&lt;frequency&gt;:&lt;polarisation&gt;:&lt;sat-no&gt;:&lt;sym-rate&gt;:&lt;vpid&gt;:&lt;apid&gt;:&lt;service-id&gt;</dd> 
<dt><b>DVB-C</b></dt> 
<dd>&lt;frequency&gt;:&lt;inversion&gt;:&lt;sym-rate&gt;:&lt;fec&gt;:&lt;qam&gt;:&lt;vpid&gt;:&lt;apid&gt;:&lt;service-id&gt;</dd> 
<dt><b>DVB-T</b></dt> 
<dd>&lt;frequency&gt;:&lt;inversion&gt;:&lt;bw&gt;:&lt;fec-hp&gt;:&lt;fec-lp&gt;:&lt;qam&gt;:&lt;transmission-mode&gt;:&lt;guardlist&gt;:&lt;hierarchy-info&gt;:&lt;vpid&gt;:&lt;apid&gt;:&lt;service-id&gt;</dd> 
<dt><b>DVB-A</b></dt> 
<dd>&lt;frequency&gt;:&lt;qam&gt;:&lt;vpid&gt;:&lt;apid&gt;:&lt;service-id&gt;</dd>
</dl>
<p>The individual parameters are:</p>
<dl> 
<dt><b>frequency</b></dt> 
<dd>number, usually in kHz</dd> 
<dt><b>polarisation</b></dt> 
<dd>`v' or `h'</dd> 
<dt><b>sat-no</b></dt> 
<dd>unsigned long, usually 0</dd> 
<dt><b>sym-rate</b></dt> 
<dd>symbol rate in MSyms/sec</dd> 
<dt><b>inversion</b></dt> 
<dd>INVERSION_ON, INVERSION_OFF, INVERSION_AUTO</dd> 
<dt><b>fec, fec-hp, fec-lp</b></dt> 
<dd>FEC_1_2, FEC_2_3, FEC_3_4 ... FEC_8_9, FEC_AUTO, FEC_NONE</dd> 
<dt><b>qam</b></dt> 
<dd>QPSK, QAM_128, QAM_16 ...</dd> 
<dt><b>bw</b></dt> 
<dd>BANDWIDTH_6_MHZ, BANDWIDTH_7_MHZ, BANDWIDTH_8_MHZ</dd> 
<dt><b>transmission-mode</b></dt> 
<dd>TRANSMISSION_MODE_2K, TRANSMISSION_MODE_8K</dd> 
<dt><b>guardlist</b></dt> 
<dd>GUARD_INTERVAL_1_4, GUARD_INTERVAL_1_8, GUARD_INTERVAL_1_16, GUARD_INTERVAL_1_32,</dd> 
<dt><b>hierarchy-info</b></dt> 
<dd>HIERARCHY_1, HIERARCHY_2, HIERARCHY_4, HIERARCHY_NONE</dd> 
<dt><b>vpid</b></dt> 
<dd>video program ID</dd> 
<dt><b>apid</b></dt> 
<dd>audio program ID</dd> 
<dt><b>service-id</b></dt> 
<dd>service ID (needed for now/next information etc.)</dd>
</dl>
<p>The following keyboard &amp; mouse inputs may be accepted:</p>
<dl> 
<dt><b>Menu 2</b></dt> 
<dd>Start/stop recording</dd> 
<dt><b>Menu 3</b></dt> 
<dd>Toggle zoom</dd> 
<dt><b>Menu 7</b></dt> 
<dd>Toggle now/next display</dd> 
<dt><b>Previous/Next Chapter</b></dt> 
<dd>Previous/next channel</dd> 
<dt><b>Mouse wheel &amp; button 1</b></dt> 
<dd>Scroll through channel list &amp; select the highlighted channel</dd>
</dl> <h2>SUBTITLE</h2>
<p><b>external subtitle files (any mrl)</b> <br/> Text subtitle files may be appended to the MRL:.</p>
<dl> 
<dt><b>&lt;mrl&gt;#subtitle:&lt;subtitlefile&gt;</b></dt> 
<dd>This is the normal way to define the subtitle file to use. The frontend will not take any notice of the subtitle file. For example: <br/> <i>file://home/user/wibble.mpg#subtitle:/home/user/wibble.sub</i> <br/> (Note that some front ends can detect subtitles files where the name differs as shown in the example.)</dd>
</dl> <h2>STREAM OPTIONS</h2>
<p>After a delimiting <b>#</b> you can add several stream parameters:</p>
<dl> 
<dt><b>novideo</b></dt> 
<dd>Video will be ignored.</dd> 
<dt><b>noaudio</b></dt> 
<dd>Audio will be ignored.</dd> 
<dt><b>nospu</b></dt> 
<dd>Subpictures will be ignored.</dd> 
<dt><b>demux:</b><i>&lt;demux name&gt;</i></dt> 
<dd>Specify the demux plugin to use.</dd> 
<dt><b>volume:</b><i>&lt;level&gt;</i></dt> 
<dd>Set audio volume.</dd> 
<dt><b>compression:</b><i>&lt;level&gt;</i></dt> 
<dd>Set audio dynamic range compression.</dd> 
<dt><b>&lt;config entry&gt;</b><i>:</i><b>&lt;config value&gt;</b></dt> 
<dd>Assign a new value to any config entry.</dd> 
<dt><b>save:</b><i>&lt;file&gt;</i></dt> 
<dd>Save the stream (if allowed) to the named file, relative to the directory given by the option &quot;media.capture.save_dir&quot;.</dd> 
<dt><b>change configuration option 'on the fly':</b></dt> 
<dd>You can change a configuration option at any time, using the special <b>cfg:/</b> MRL style. The syntax is: <br/> cfg:/&lt;config entry&gt; : &lt;config value&gt; <br/> Unlike stream config option, you can change anything <i>before</i> playing the stream.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xine/">xine</a></b>(1), <b><a href="/docs/linux/man/1-aaxine/">aaxine</a></b>(1), <b><a href="/docs/linux/man/1-gxine/">gxine</a></b>(1), <b>toxine</b>(1), <b><a href="/docs/linux/man/1-totem/">totem</a></b>(1), <b>kaffeine</b>(1) ...</p>
<p>The programs are documented fully on the xine home page: <a href="http://www.xine-project.org/"><i>http://www.xine-project.org/</i></a></p> <h2>AUTHOR</h2>
<p>This text was extracted from the xine man page by Darren Salt &lt;dsalt@users.sourceforge.net&gt;. The xine man page was written by Siggi Langauf &lt;siggi@debian.org&gt; for the xine project. Lots of additions by Guenter Bartsch &lt;guenter@users.sourceforge.net&gt;, Daniel Caujolle-Bert &lt;f1rmb@users.sourceforge.net&gt;, Rocky Bernstein &lt;rocky@panix.com&gt;, and Philipp Hahn &lt;pmhahn@users.sourceforge.net&gt;.</p>
