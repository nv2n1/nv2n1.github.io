---

title: "cdrwtool(1)"
name: "cdrwtool"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdrwtool/"
description: "cdrwtool – perform various actions on a CD-R, CD-RW, and DVD-R"
---

<p>cdrwtool – perform various actions on a CD-R, CD-RW, and DVD-R</p>
 <h2>SYNOPSIS</h2>
<p>cdrwtool -d device -i | -g</p><p>cdrwtool -d device -s [ write-parameters ]</p><p>cdrwtool -d device -q [ write-parameters ]</p><p>cdrwtool -d device -m offset [ write-parameters ]</p><p>cdwrtool -d device -u blocks [ write-parameters ]</p><p>cdrwtool -d device -b b_mode [ write-parameters ]</p><p>cdrwtool -d device -c blocks [ write-parameters ]</p><p>cdwrtool -d device -f filename [ write-parameters ]</p><p>cdwrtool -d device -r track [ write-parameters ]</p><p>cdrwtool -h</p><h2>DESCRIPTION</h2>
<p>The <b>cdwrtool</b> command can perform certain actions on a CD-R, CD-RW, or DVD-R device. Mainly these are blanking the media, formatting it for use with the packet-cd device, and applying an UDF filesystem.</p>
<p>The most common usage is probably the `quick setup' option:</p>
<dl> 
 
<dd><b>cdrwtool -d </b><i>device</i><b> -q</b></dd>
</dl>
<p>which will blank the disc, format it as one large track, and write the UDF filesystem structures.</p>
<p>Other options get and set various parameters of how the device is set up, and provide for different offsets, modes and settings from the defaults.</p>
<p>The usefulness of most of the options is not explained.</p>
 <h2>OPTIONS</h2>
<p>Main directives:</p>
<dl> 
<dt><b>-d </b><i>device</i><b></b></dt> 
<dd>Specify the device to use. eg. <i>/dev/sr0</i>  </dd> 
<dt><b>-i</b></dt> 
<dd>Print disc track info.  </dd> 
<dt><b>-g</b></dt> 
<dd>Print write parameters.  </dd> 
<dt><b>-u </b><i>length</i><b></b></dt> 
<dd>Make a UDF filesystem using <i>length</i> number of blocks.  </dd> 
<dt><b>-q</b></dt> 
<dd>`Quick setup': blank the disc, format it as one large track and write a UDF filesystem.  </dd> 
<dt><b>-m </b><i>offset</i><b></b></dt> 
<dd>Format the disc at <i>offset</i> number of blocks.  </dd> 
<dt><b>-b </b><i>mode</i><b></b></dt> 
<dd>Blank the disk using a <i>mode</i> of `full' or `fast'.  </dd> 
<dt><b>-f </b><i>filename</i><b></b></dt> 
<dd>Write file.  </dd> 
<dt><b>-c </b><i>track</i><b></b></dt> 
<dd>Close track.</dd> 
<dt><b>-r </b><i>track</i><b></b></dt> 
<dd>Reserve track.  </dd> 
<dt><b>-z </b><i>length</i><b></b></dt> 
<dd>Fixed packet length.   </dd> 
<dt><b>-s</b></dt> 
<dd>Set write parameters determined by <b>-l</b>,<b> -w</b>, and<b> -p</b> options for the disc.  </dd> 
<dt><b>-v </b><i>version</i><b></b></dt> 
<dd>Specify the udf revision to use. Valid revisions are 0x0201, 0x0200 and 0x0150. If omitted, <b>mkudffs</b> udf-version is 0x0150.  </dd> 
<dt><b>-h</b></dt> 
<dd>Prints a sparse help message.</dd>
</dl>
<p>Write parameters:</p>
<dl> 
<dt><b>-t </b><i>speed</i><b></b></dt> 
<dd>Set write speed. (Defaults to 12x ?)</dd> 
<dt><b>-l </b><i>type</i><b></b></dt> 
<dd>Set multi-session field. Either `0' (default), `1', or `3', corresponding to `No B0 pointer. Next Session not allowed', `B0 pointer = FF:FF:FF. Next session not allowed', and `Next session allowed. B0 pointer = next possible program area' respectively.</dd> 
<dt><b>-w </b><i>mode</i><b></b></dt> 
<dd>Set write mode. Either `mode1' or `mode2' (default).</dd> 
<dt><b>-p </b><i>type</i><b></b></dt> 
<dd>Set packet type. Either `0' or `1' (default), corresponding to variable and fixed packet sizes respectively.</dd> 
<dt><b>-o </b><i>offset</i><b></b></dt> 
<dd>Set write offset.  </dd>
</dl> <h2>BUGS</h2>
<p>Many modern drives refuse on the preparations to format new, blanked, or appendable CD-RW media. This causes a message like</p>
<dl> 
 
<dd><b>Command failed: 55 ... - sense ...</b></dd>
</dl>
<p>The remedy is to use a CD-capable burn program for writing a session and closing the medium. For example by using any of &quot;cdrecord&quot;, &quot;wodim&quot;, &quot;cdrskin&quot;, or &quot;xorriso -as cdrecord&quot; as content of variable <b>prog</b> in:</p>

<pre>prog=&quot;xorriso -as cdrecord&quot;
drive=&quot;/dev/sr0&quot;
dd if=/dev/zero bs=1M count=10 | $prog -v -eject dev=&quot;$drive&quot; -
</pre> <h2>AUTHORS</h2>
<pre>Jens Axboe &lt;axboe@suse.de&gt;
Ben Fennema
Some additions by Richard Atterer &lt;atterer@debian.org&gt;
BUGS note about closing medium by Thomas Schmitt &lt;scdbackup@gmx.net&gt;</pre>
 <h2>AVAILABILITY</h2>
<p><b>cdrwtool</b> is part of the udftools package and is available from https://github.com/pali/udftools/.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-pktsetup/">pktsetup</a></b>(8), <b>cdrecord</b>(1), <b><a href="/docs/linux/man/1-wodim/">wodim</a></b>(1), <b><a href="/docs/linux/man/1-cdrskin/">cdrskin</a></b>(1), <b>xorriso</b>(1)</p>
