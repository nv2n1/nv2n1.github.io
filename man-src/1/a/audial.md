---
title: "audial(1)"
name: "audial"
section: "1"
letter: "a"
url: "/docs/linux/man/1-audial/"
description: "audial – generate or recognize touch tones for North American telephones"
---

<p>audial – generate or recognize touch tones for North American telephones</p> <h2>SYNOPSIS</h2>
<p>audial [-audio servername] [-volume 0-100] [-spacing milliseconds] [-pause milliseconds] [-duration milliseconds] dialstring</p><p>audial -recognize [-microphone] [-gain 0-100] [-time seconds]</p><h2>DESCRIPTION</h2>
<p>The <i>audial</i> program generates touch tones suitable for dialing a North American telephone. <i>audial</i> can also recognize touch tones and produce the corresponding string.</p> <h2>GENERAL OPTIONS</h2>
<p>The following options may be used in either dial or recognition mode:</p>
<dl> 
<dt><b>-audio </b><i>servername</i></dt> 
<dd>This option specifies the Network Audio System server on which the files should be played.</dd>
</dl> <h2>DIAL OPTIONS</h2>
<p>The following options may be used in dial mode:</p>
<dl> 
<dt><b>-volume </b><i>0-100</i></dt> 
<dd>This option specifies the volume at which the data should be played as a percentage of the maximum possible volume. The default is 100 percent.</dd> 
<dt><b>-spacing </b><i>milliseconds</i></dt> 
<dd>This option specifies the number of milliseconds to wait in between each digit. The default is 100.</dd> 
<dt><b>-pause </b><i>milliseconds</i></dt> 
<dd>This option specifies the number of milliseconds to wait whenever a comma (,) is used in a dial string. The default is 400.</dd> 
<dt><b>-duration </b><i>milliseconds</i></dt> 
<dd>This option specifies the duration of each tone in milliseconds. The default is 100.</dd>
</dl> <h2>DIALING STRING</h2>
<p>The following characters may be used in a dialing string:</p>
<dl> 
<dt><i>0123456789*#</i></dt> 
<dd>The corresponding touch tone is generated.</dd> 
<dt><i>abcd</i></dt> 
<dd>Tones representing the 4 &quot;function&quot; keys often found on a keypad are generated.</dd> 
<dt><i>,</i></dt> 
<dd>A blank tone whose length is specified by the <i>-pause</i> option is generated.</dd>
</dl>
<p>Any other characters are ignored.</p> <h2>RECOGNITION OPTIONS</h2>
<dl> 
<dt><b>-recognize</b></dt> 
<dd>Enables recognition mode. <i>audial</i> will attempt to recognize touch tones from the input device and output the corresponding character.</dd> 
<dt><b>-microphone</b></dt> 
<dd>Use microphone gain levels on the audio input device. If a microphone is plugged into the audio input jack, this option should be used.</dd> 
<dt><b>-gain </b><i>0-100</i></dt> 
<dd>This option specifies the input gain level. The default is 95.</dd> 
<dt><b>-time </b><i>seconds</i></dt> 
<dd>This option specifies how long to attempt the recognition. The default is forever.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables are used by <i>audial</i>:</p>
<dl> 
<dt><b>AUDIOSERVER</b></dt> 
<dd>This specifies the name of default audio server to contact if no name is explicitly given on the command line.</dd> 
<dt><b>DISPLAY</b></dt> 
<dd>This specifies the name of an X Window System display that should be assumed to also have a corresponding Network Audio System server.</dd>
</dl> <h2>SEE ALSO</h2>
<p>nas(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 1993, 1994 Network Computing Devices, Inc.</p> <h2>AUTHORS</h2>
<p>Greg Renda, Network Computing Devices, Inc. <br/> Kevin Martin, Network Computing Devices, Inc.</p>
