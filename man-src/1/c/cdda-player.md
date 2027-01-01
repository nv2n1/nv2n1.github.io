---
title: "cdda-player(1)"
name: "cdda-player"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdda-player/"
description: "cdda-player: – simple curses CD player"
---

<p>cdda-player: – simple curses CD player</p> <h2>DESCRIPTION</h2>
<p>cdda-player is a simple curses CD player. It can pick up artist, CD name and song title from CD-Text info on the CD or via CDDB.</p>
<p>usage: cdda-player [options] [device]</p>
<p>default for to search for a CD-ROM device with a CD-DA loaded</p> <h3>These command line options available:</h3>
<dl> 
<dt><b>-h</b></dt> 
<dd>print this help</dd> 
<dt><b>-k</b></dt> 
<dd>print key mapping</dd> 
<dt><b>-a</b></dt> 
<dd>start up in auto-mode</dd> 
<dt><b>-v</b></dt> 
<dd>verbose</dd>
</dl> <h3>for non-interactive use (only one) of these:</h3>
<dl> 
<dt><b>-l</b></dt> 
<dd>list tracks</dd> 
<dt><b>-c</b></dt> 
<dd>print cover (PostScript to stdout)</dd> 
<dt><b>-C</b></dt> 
<dd>close CD-ROM tray. If you use this option, a CD-ROM device name must be specified.</dd> 
<dt><b>-p</b></dt> 
<dd>play the whole CD</dd> 
<dt><b>-t</b> n</dt> 
<dd>play track &gt;n&lt;</dd> 
<dt><b>-t</b> a-b</dt> 
<dd>play all tracks between a and b (inclusive)</dd> 
<dt><b>-L</b></dt> 
<dd>set volume level</dd> 
<dt><b>-s</b></dt> 
<dd>stop playing</dd> 
<dt><b>-S</b></dt> 
<dd>list audio subchannel information</dd> 
<dt><b>-e</b></dt> 
<dd>eject cdrom</dd>
</dl>
<p>That's all. Oh, maybe a few words more about the auto-mode. This is the 'dont-touch-any-key' feature. You load a CD, player starts to play it, and when it is done it ejects the CD. Start it that way on a spare console and forget about it...</p>
<p>(c) 1997-98 Gerd Knorr &lt;kraxel@goldbach.in-berlin.de&gt; (c) 2005-2006, 2017 Rocky Bernstein &lt;rocky@gnu.org&gt;</p>
<p>cdda-player is a simple curses CD player. It can pick up artist, CD name and song title from CD-Text info on the CD or via CDDB.</p>
<p>usage: cdda-player [options] [device]</p>
<p>default for to search for a CD-ROM device with a CD-DA loaded</p> <h3>These command line options available:</h3>
<dl> 
<dt><b>-h</b></dt> 
<dd>print this help</dd> 
<dt><b>-k</b></dt> 
<dd>print key mapping</dd> 
<dt><b>-a</b></dt> 
<dd>start up in auto-mode</dd> 
<dt><b>-v</b></dt> 
<dd>verbose</dd>
</dl> <h3>for non-interactive use (only one) of these:</h3>
<dl> 
<dt><b>-l</b></dt> 
<dd>list tracks</dd> 
<dt><b>-c</b></dt> 
<dd>print cover (PostScript to stdout)</dd> 
<dt><b>-C</b></dt> 
<dd>close CD-ROM tray. If you use this option, a CD-ROM device name must be specified.</dd> 
<dt><b>-p</b></dt> 
<dd>play the whole CD</dd> 
<dt><b>-t</b> n</dt> 
<dd>play track &gt;n&lt;</dd> 
<dt><b>-t</b> a-b</dt> 
<dd>play all tracks between a and b (inclusive)</dd> 
<dt><b>-L</b></dt> 
<dd>set volume level</dd> 
<dt><b>-s</b></dt> 
<dd>stop playing</dd> 
<dt><b>-S</b></dt> 
<dd>list audio subchannel information</dd> 
<dt><b>-e</b></dt> 
<dd>eject cdrom</dd>
</dl>
<p>That's all. Oh, maybe a few words more about the auto-mode. This is the 'dont-touch-any-key' feature. You load a CD, player starts to play it, and when it is done it ejects the CD. Start it that way on a spare console and forget about it...</p>
<p>(c) 1997-98 Gerd Knorr &lt;kraxel@goldbach.in-berlin.de&gt; (c) 2005-2006, 2017 Rocky Bernstein &lt;rocky@gnu.org&gt;</p>
