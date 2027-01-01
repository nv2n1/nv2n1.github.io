---
title: "aweset(1)"
name: "aweset"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aweset/"
description: "aweset: – set controlling parameters of awe sound driver"
---

<p>aweset: – set controlling parameters of awe sound driver</p> <h2>DESCRIPTION</h2>
<p>aweset <b>--</b> control awedrv parameters</p>
<dl> 
<dt>ver.0.5.2</dt> 
<dd>copyright (c) 1996-2003 by Takashi Iwai</dd>
</dl>
<p>usage: aweset [-options] command [argument] ...</p>
<dl> 
<dt>options:</dt> 
 
<dt><b>--help, <b>-h</b></b></dt> 
<dd>print help message</dd> 
<dt><b>--verbose, <b>-v</b></b></dt> 
<dd>verbose mode</dd> 
<dt><b>--file=<i>config</i>, <b>-f</b></b></dt> 
<dd>read commands from file</dd>
</dl> <h2>COMMANDS</h2>
<p>name (abbrev) argument : description</p>
<dl> 
 
<dd>init (i) --- : initialize AWE chip and state</dd> 
 
<dd>exclusive (e) bool : exclusive note mode (default:on)</dd> 
 
<dd>realpan (p) bool : realtime panning change (default:on)</dd> 
 
<dd>gusbank (g) value: GUS-instrument bank number (default:0)</dd> 
 
<dd>keepeffect (k) bool : keep effect controls after clearing voices (default:off)</dd> 
 
<dd>zeroatten (z) value: zero attenuation level (default:32)</dd> 
 
<dd>chnprior (C) bool : channel priority mode (default:off)</dd> 
 
<dd>modsense (m) value: modulation wheel sense (default:18)</dd> 
 
<dd>defpreset (P) value: default preset number (default:0)</dd> 
 
<dd>defbank (B) value: default bank number (default:0)</dd> 
 
<dd>defdrum (D) value: default drumset number (default:0)</dd> 
 
<dd>toggledrum (a) bool : accept to change bank on drum channels (default:off)</dd> 
 
<dd>newvolume (n) bool : Win-like volume calculation method (default:on)</dd> 
 
<dd>chorus (c) value: chorus mode (default:2)</dd> 
 
<dd>reverb (r) value: reverb mode (default:4)</dd> 
 
<dd>bass (b) value: equalizer bass level (default:5)</dd> 
 
<dd>treble (t) value: equalizer treble level (default:9)</dd> 
 
<dd>debug (d) value: debug mode (default:0)</dd> 
 
<dd>panexchange (x) bool : exchange panning direction (default:off)</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sfxload/">sfxload</a>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Dmitry Eremin-Solenikov &lt;dbaryshkov@gmail.com&gt;, for the Debian GNU/Linux system.</p>
<p>The AWE32 driver and utilities were written by Takashi Iwai &lt;iwai@dragon.mm.t.u-tokyo.ac.jp&gt;.</p>
