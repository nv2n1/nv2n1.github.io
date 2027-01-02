---
title: "auplay(1)"
name: "auplay"
section: "1"
letter: "a"
url: "/docs/linux/man/1-auplay/"
description: "auplay – play a sound file to a Network Audio System server"
---

<p>auplay – play a sound file to a Network Audio System server</p> <h2>SYNOPSIS</h2>
<pre><code>auplay [-audio servername] [-volume 0-100] [-i] [-I] [-l] files...</code></pre><h2>DESCRIPTION</h2>
<p>The <i>auplay</i> program can be used to play audio data stored in the .SND, .AU, or .WAV formats common on Sun workstations and PCs. It is typically used from shell scripts or command line procedures. If no filenames are given on the command line, audio data will be read fron stdin, unless the <i>-l</i> option is given.</p> <h2>OPTIONS</h2>
<p>The following options may be used with the <i>auplay</i> program:</p>
<dl> 
<dt><b>-audio </b><i>servername</i></dt> 
<dd>This option specifies the Network Audio System server on which the files should be played.</dd> 
<dt><b>-volume </b><i>0-100</i></dt> 
<dd>This option specifies the volume at which the data should be played as a percentage of the maximum possible volume. The default is 100 percent.</dd> 
<dt><b>-i</b></dt> 
<dd>This option indicates that the header information associated with the sound data should be printed along with playing the data.</dd> 
<dt><b>-I</b></dt> 
<dd>This option indicates that the header information associated with the sound data should be printed instead of playing the data.</dd> 
<dt><b>-l</b></dt> 
<dd>This option indicates that a list of filenames is to be read from stdin. <i>auplay</i> will play these files after playing any files given explicitly as command line arguments.</dd>
</dl> <h2>SEE ALSO</h2>
<p>nas(1), auctl(1), audemo(1), autool(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 1993, 1994 Network Computing Devices, Inc.</p> <h2>AUTHOR</h2>
<p>Greg Renda, Network Computing Devices, Inc.</p>
