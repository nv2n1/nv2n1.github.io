---
title: "hcdplay(1)"
name: "hcdplay"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hcdplay/"
description: "hcdplay – Control autonomous CDDA playback using Linux CDROM ioctls"
---

<p>hcdplay – Control autonomous CDDA playback using Linux CDROM ioctls</p> <h2>Syntax</h2>
<p><b>hcdplay</b> [<b>-CEPRSTs</b>] [<b>-D</b> <i>device</i>] [<b>-p</b> <i>first-track</i> [<i>last-track</i>]]</p> <h2>Description</h2>
<p>CD-DA discs in CD-ROM drives can either be played back using Digital Audio Extraction (DAE) where software requests sector by sector, or by using the drive's autonomous playback functions, whereby the drive's firmware will do the sector reading. Software is only required for a few control codes to initiate or terminate playback. (If the drive possesses extra buttons besides the eject function, such as the Sony CDU5221, Autonomous Playback can even be controlled using that method as well.)</p>
<p>With this autonomous play mode, the drive can/will output sound using a variety of methods. Common ones are a 3.5mm headphone jack and a 4-pin Analog Audio connector that is supposed to be connected a soundcard. These are often lacking nowadays, especially external drives, slimline drives, and even internal 5.25&quot; SATA drives. As such, these drives often do not even implement the Autonomous Playback functions anymore (the particular ATA commands are ignored).</p> <h2>Options</h2>
<dl> 
<dt><b>-C</b>, <b>--close</b></dt> 
<dd>Request that the drive be closed.</dd> 
<dt><b>-D</b>, <b>--device</b> <i>device</i></dt> 
<dd>The path to the CD-ROM device node. Defaults to <b>/dev/sr0</b>.</dd> 
<dt><b>-E</b>, <b>--eject</b></dt> 
<dd>Request that the drive be ejected.</dd> 
<dt><b>-P</b>, <b>--pause</b></dt> 
<dd>Pause playback. This can only be issued if the CD-ROM drive is in the Playing state.</dd> 
<dt><b>-R</b>, <b>--resume</b></dt> 
<dd>Resume playback. This can only be issued if the CD-ROM drive is in the Paused state.</dd> 
<dt><b>-S</b>, <b>--stop</b></dt> 
<dd>Stop playback.</dd> 
<dt><b>-T</b>, <b>--toc</b></dt> 
<dd>Print part of the disc's table of contents (TOC).</dd> 
<dt><b>-p</b>, <b>--play</b> [<i>first-track</i> [<i>last-track</i>]]</dt> 
<dd>Start playback of <i>first-track</i> and play until <i>last-track</i>. If no first track is specified, starts from 1. If no last track is specified, it will play until the end of the disc.</dd> 
<dt><b>-s</b>, <b>--start</b></dt> 
<dd>Start playback.</dd>
</dl> <h2>See also</h2>
<p><b>hxtools</b>(7)</p>
