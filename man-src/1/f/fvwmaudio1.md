---
title: "FvwmAudio1(1)"
name: "fvwmaudio1"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fvwmaudio1/"
description: "FvwmAudio – the FVWM Audio module"
---

<p><b>FvwmAudio</b> - the FVWM Audio module</p> <h2>SYNOPSIS</h2>
<p>FvwmAudio is spawned by fvwm, so no command line invocation will work. From within the .fvwmrc file, FvwmAudio is spawned as follows:</p><pre><code>Module FvwmAudio </code></pre><p>or from within an fvwm pop-up menu:</p><pre><code>Popup "Module-Popup"
	Title	"Modules"
	Module	"GoodStuff"	GoodStuff
	Module	"NoClutter"	FvwmClean
	Module	"FvwmIdentify"	FvwmIdent
	Module  "Banner"        FvwmBanner
	Module	"Debug"		FvwmDebug
	Module  "Audio"		FvwmAudio
	Module  "Pager"         FvwmPager 0 3
EndPopup</code></pre><h2>DESCRIPTION</h2>
<p>The <b>FvwmAudio</b> module communicates with the Fvwm window manager to bind audio sounds to window manager actions. Different audio queues may be assigned to any window manager action. <b>FvwmAudio</b> can be used with any independent audio player, and therefore requires no special audio library APIs of its own. Simple in its design, it merely binds the audio filenames to particular actions and forks off the audio player program with the appropriate filename when that action occurs.</p>
<p><b>FvwmAudio</b> can also have builtin support for the rplay library.</p>
 <h2>CONFIGURATION OPTIONS</h2>
<p><b>FvwmAudio</b> reads the same <i>.fvwmrc</i> file as <b><a href="/docs/linux/man/1-fvwm/">fvwm</a>(1)</b> reads when it starts up, and looks for certain configuration options:</p>

<dl> 
<dt>*FvwmAudioPlayCmd <i>/usr/bin/X11/demos/auplay</i></dt> 
<dd>This determines the independent audio player program that will actually play the sounds. If the play command is set to <i>builtin-rplay</i> then the builtin rplay support will be used. For example: <p>*FvwmAudioPlayCmd <i>builtin-rplay</i></p>  </dd> 
<dt>*FvwmAudioDir <i>/usr/lib/sounds</i></dt> 
<dd>Specifies the directory to look for the audio files. This option is ignored when rplay is used.  </dd> 
<dt>*FvwmAudioDelay <i>5</i></dt> 
<dd>Specifies that sound events will only be played if they occur at least 5 seconds after the previous event. Sounds events that occur during the delay period are ignored. This option is useful if you don't want several sounds playing at the same time. The default delay is 0 which disables the audio delay.  </dd> 
<dt>*FvwmAudioRplayHost <i>hostname</i></dt> 
<dd>Specifies what host the sounds will play on. The <i>hostname</i> can also be an environment variable such as $HOSTDISPLAY. This option is only valid with builtin rplay support.  </dd> 
<dt>*FvwmAudioRplayPriority <i>0</i></dt> 
<dd>Specifies what priority will be assigned to the sounds when they are played. This option is only valid with builtin rplay support.  </dd> 
<dt>*FvwmAudioRplayVolume <i>127</i></dt> 
<dd>Specifies what volume will be assigned to the sounds when they are played. This option is only valid with builtin rplay support.  </dd> 
<dt>*FvwmAudio <i>window-manager_action audio_filename</i></dt> 
<dd>Binds particular window manager actions to sound queues. <pre>*FvwmAudio startup TaDa.au
*FvwmAudio shutdown Elvis_Left.au
*FvwmAudio unknown doh.au
*FvwmAudio add_window drip.au
*FvwmAudio raise_window swoosh.au
*FvwmAudio lower_window swoosh.au
*FvwmAudio focus_change boing.au
*FvwmAudio destroy_window explosion.au
*FvwmAudio iconify ploop.au
*FvwmAudio deiconify ploop.au
*FvwmAudio toggle_paging fwop.au
*FvwmAudio new_page beam_trek.au
*FvwmAudio new_desk beam_trek.au
*FvwmAudio configure_window huh.au
*FvwmAudio window_name beep.au
*FvwmAudio icon_name beep.au
*FvwmAudio res_class beep.au
*FvwmAudio res_name beep.au
*FvwmAudio end_windowlist twang.au

    </pre> </dd>
</dl> <h2>INVOCATION</h2>
<p>The invocation method was shown in the synopsis section. No command line invocation is possible. <b>FvwmAudio</b> must be invoked by the <b>fvwm</b> window manager.</p>
 <h2>BUGS</h2>
<p>It's REALLY noisy when fvwm starts and restarts.</p>
 <h2>COPYRIGHTS</h2>
<p>This module is heavily based on a similar Fvwm module called <b>FvwmSound</b> by Mark Boyns. <b>FvwmAudio</b> simply takes Mark's original program and extends it to make it generic enough to work with any audio player. The concept for interfacing this module to the Window Manager, is original work by Robert Nation.</p>
<p>Copyright 1994, Mark Boyns and Mark Scott. No guarantees or warranties or anything are provided or implied in any way whatsoever. Use this program at your own risk. Permission to use this program for any purpose is given, as long as the copyright is kept intact.</p>
 <h2>AUTHORS</h2>
<p>Mark Boyns (<i>boyns@sdsu.edu</i>)</p>
<p>Mark Scott (<i>mscott@mcd.mot.com</i>)</p>
