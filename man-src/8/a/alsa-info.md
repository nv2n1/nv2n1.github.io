---
title: "alsa-info(8)"
name: "alsa-info"
section: "8"
letter: "a"
url: "/docs/linux/man/8-alsa-info/"
description: "alsa-info – command-line utility to gather information about the ALSA subsystem"
---

<p>alsa-info – command-line utility to gather information about the ALSA subsystem</p> <h2>SYNOPSIS</h2>
<pre><code>alsa-info [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>alsa-info</b> is a command-line utility gathering information about the ALSA subsystem. It is used mostly for debugging purposes.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>--upload</i></dt> 
<dd>Upload contents to the server (www.alsa-project.org or pastebin.ca).</dd> 
<dt><i>--no-upload</i></dt> 
<dd>Do not upload contents to the remote server.</dd> 
<dt><i>--stdout</i></dt> 
<dd>Print information to standard output.</dd> 
<dt><i>--output FILE</i></dt> 
<dd>Specify file for output in no-upload mode.</dd> 
<dt><i>--debug</i></dt> 
<dd>Run utility as normal, but will not delete file (usually /tmp/alsa-info.txt).</dd> 
<dt><i>--with-aplay</i></dt> 
<dd>Includes output from <i>aplay -l</i>.</dd> 
<dt><i>--with-amixer</i></dt> 
<dd>Includes output from <i>amixer</i>.</dd> 
<dt><i>--with-alsactl</i></dt> 
<dd>Includes output from <i>alsactl</i>.</dd> 
<dt><i>--with-configs</i></dt> 
<dd>Includes output from ~/.asoundrc and /etc/asound.conf if they exist.</dd> 
<dt><i>--update</i></dt> 
<dd>Check server for updates.</dd> 
<dt><i>--about</i></dt> 
<dd>Print information about authors.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>alsa-info --no-upload</b></dt> 
<dd>Will gather all information and show the output file.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b></b> <b><a href="/docs/linux/man/1-aplay/">aplay</a>(1)</b> <b><a href="/docs/linux/man/1-amixer/">amixer</a>(1)</b> <b><a href="/docs/linux/man/1-alsactl/">alsactl</a>(1)</b> <b></b></p>
 <h2>AUTHOR</h2>
<p><b>alsa-info</b> was created by the ALSA team, see <i>--about</i> .</p>
