---
title: "epinfo(1)"
name: "epinfo"
section: "1"
letter: "e"
url: "/docs/linux/man/1-epinfo/"
description: "epinfo – extract technical information from digital camera generated files"
---

<p>epinfo – extract technical information from digital camera generated files</p>
 <h2>SYNOPSIS</h2>
<pre><code>epinfo [-h] [-V] [-z] [-r] [-t] [-f fmt] [-T &lt;TagName&gt;] &lt;filename&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p>This command extracts the contents of TIFF directory of Exif files or APP12 marker from JFIF files, parses it and optionally finds specific data inside it. If used without <b>-T</b>, <b>-r</b> and <b>-t</b> options, dumps the complete block data in human readable format. With <b>-r</b> and <b>-t</b> options, renames and changes timestamp of the files.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>This option produces a help screen of all options and commands.  </dd> 
<dt><b>-V</b></dt> 
<dd>This option prints software revision information.  </dd> 
<dt><b>-z</b></dt> 
<dd>This option sets no time-zone processing mode. Use this option if the camera's clock is set up shifted by the local timezone offset (as it is when you set it manually to the local time).  </dd> 
<dt><b>-r</b></dt> 
<dd>Rename files, generating new name based on the time of snapshot and <b>-f</b> option value.  </dd> 
<dt><b>-t</b></dt> 
<dd>Set timestamp of the files to the time of snapshots.  </dd> 
<dt><b>-f timeformat</b></dt> 
<dd>This option permits specifying the format for automatically generated image file names; the value is used as the format string for <a href="/docs/linux/man/3-strftime/">strftime</a>(3) function. By default, names of the format &quot;MMDD_NNN.jpg&quot; are generated, where MM is a month, DD is a day, and NNN is a count starting from 001. A good starting point for the timeformat value could be &quot;%Y_%m_%d-%H_%M_%S.jpg&quot;. If the format string contains context &quot;%%XXXd&quot; where XXX are digits, it is taken for the count, i.e. if the file with such name is present, next count is tried. If the format string does not contain &quot;%%XXXd&quot; part, the count field, if necessary, is appended at the end of the name. <p>A few single-character formats are used as shortcuts. &quot;x&quot; makes the name of seconds since the epoch in hexadecimal format (8 characters + &quot;.jpg&quot;), &quot;d&quot; - the same in decimal format (10 characters), &quot;1&quot; stands for default format &quot;%m%d_%%03d.jpg&quot;, &quot;2&quot; stands for &quot;%y%m%d%%02d.jpg&quot;, &quot;3&quot; stands for &quot;%Y_%m_%d-%H_%M_%S.jpg&quot; and 4 stands for &quot;%Y/%m/%d/%H_%M_%S.jpg&quot;. The program attempts to create intermediate directories is necessary (and possible).</p>  </dd> 
<dt><b>-T &lt;TagName&gt;</b></dt> 
<dd>Output the value of this keyword in the information block. Note that keywords are case sensitive. TagName <i>DateTime</i> has special meaning: if the file is <i>Exif</i>, it just prints the value of DateTime tag, and if the format is old <i>APP12</i>, it outputs the value of <i>TimeDate</i> tag in the same format as Exif <i>DateTime</i>.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>&lt;filename&gt; ...</b></dt> 
<dd>List of filenames to process.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>% epinfo -f3 -rt pic00001.jpg</p>
<p>% epinfo -T FNumber 0512_003.jpg</p>
 <h2>OTHER NOTES</h2>
<p>The latest version of this tool can be found at http://photopc.sourceforge.net/</p>
<p>Trademarks are properties of their respective owners.</p>
 <h2>COPYRIGHT</h2>
<p>The program is copyrighted by Eugene G. Crosser &lt;crosser@average.org&gt; and freely distributable. See README file for details.</p>
 <h2>SEE ALSO</h2>
<p>photopc(1)</p>
