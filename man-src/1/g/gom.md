---
title: "gom(1)"
name: "gom"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gom/"
description: "gom – a generic audio mixer (supports: OSS and derivatives)"
---

<p>gom – a generic audio mixer (supports: OSS and derivatives)</p>
 <h2>SYNOPSIS</h2>
<pre><code>gom {OPTION}</code></pre><h2>VERSION</h2>
<p><b></b>This manual page was distributed with <b>gom 0.30.5</b> (31 May 2004).</p>
 <h2>DESCRIPTION</h2>
<p><b>gom</b> is a command line mixer manipulation program including a minimal, yet fully functional internal ineractive text based interface.</p>
<p>Currently, there is also an internal X (xview) interface, but it's not well maintained and will eventually be removed when a proper alternative is available.</p>
<p>At the moment, gom only supports the Open Sound System (OSS) and its derivatives (OSS/Lite, OSS/Free (these two are obviously obsolete), the new Linux Sounddriver, ...).</p>
<p><b>gom</b> tries to provide a complete and convenient interface for all kind of audio mixer manipulation. gom's facilities include sound driver (compile time) and sound card (run time) independence, arbitrary mixer selection, loading and saving of mixer settings, volume fading, verbosity-level driven output, &quot;Un*x-like scripting support&quot;, etc.</p>
<p>Apart from the exhaustive command line interface described here, gom has a built-in interactive terminal interface (that I call gomii, gom interactive interface) using ncurses. It supports adjustable (this includes disabling) real time updating. The gomii is not explained in this manual page; please refer to the specific online help when using it. However, the gomii's handling should be obvious, and actually it &quot;tries to resemble&quot; the command line options.</p>
<p>There is also one more gomii for X using the xview toolkit. However, gom needs to be especially compiled to include this, and it is intended to be replaced eventually by some frontend for X using the gom binary.</p>
<p>And remember: gom is spelled g-o-m, but pronounced backwards for compatibility reasons. Its real, actual and recursive title is <b>gom, GOM is nOt yet another Mixer</b> (for reasons beyond the scope of this manual).</p>
 <h2>CONFIGURING GOM</h2>
<p>There is <b>no mandatory configuration</b> for gom; it runs fine just as it is, without any configuration. I.e., for senseful use without configuration, one always needs to (at least) specify the mixer to use. For example:</p>
<p>gom --device=/dev/mixer2 --mute-all</p>
<p>However, you <i>can</i> configure gom a) for the system and b) for an individual user; each user configuration is preferred in favor of the corresponding system configuration. In fact, the routine for loading _any_ option file is to 1st try the user file, then the system file, and else fail.</p>
<p>To configure, you should use the script <i>gomconfig</i>(8) (or most likely <b>gomconfig --force</b> ) that comes with the distribution -- using it as root will change the system configuration, normal users will change their own configuration. You may well skip the rest of this chapter if you do so.</p>
<p>All configuration files for gom are simply gatherings of command line options to gom (where some files are restricted to certain options). Please see &quot;--get-options&quot; below.</p>
<p>The configuration files are (replace the &quot;~/.gom&quot; with &quot;/etc/gom&quot; for the system configuration):</p>
<dl> 
<dt><b>~/.gom/conf.default_mixer</b></dt> 
<dd>Loaded on every startup of gom. Restricted to: &quot;-d&quot;. Provides implicit opening of a mixer device.</dd> 
<dt><b>~/.gom/conf.initialize</b></dt> 
<dd>Loaded with the option '-O, --originate, --initialize'. Unrestricted. Provides creation of an initialization routine, even for multiple mixers.</dd> 
<dt><b>~/.gom/conf.gom</b></dt> 
<dd>Loaded on every startup of gom. Restricted to '-v, -q, -F, -U'. Provides implicit creation of certain bevaviours. Discouraged.</dd> 
<dt><b>~/.gom/&lt;mixer-device&gt;.&lt;name&gt;</b></dt> 
<dd>These file are accessed simply by their &lt;name&gt; when &lt;mixer-device&gt; is opened. See --get-options below.  </dd>
</dl> <h2>TERMINOLOGY, PHILOSOPHY</h2>
<p>A mixer is a set of channels (e.g. vol, line, cd). Each channel has a set of volume channels (e.g. left, right), and optionally a recording source flag.</p>
<p>The evaluation which channels are available, and, for an available channel, which volume channels and which flags are available on that specific channel, is being done at runtime; this is sound card, and possibly sound driver dependent.</p>
<p>Thus, there are sound driver supported channels and specific sound card supported channels. <b>gom --info-all</b> shows all sound driver supported channels, plus indicating their specific availability.</p>
<p>Up to the time of this writing, the only sound driver supported is OSS (Open Sound System) and its derivatives. This driver exists for a variety of platforms and in various flavours (especially, the new Sounddriver of Linux is a derivative of OSS). (Remark: Gom's point of view on how a &quot;generic&quot; mixer should look like may be strongly influenced by the OSS API; however, the author feels that this view might not (yet) be absolutely generic). At the time of this writing, OSS supports 17 channels, and a maximum of two volume channels per channel (i.e., only &quot;mono&quot; or &quot;stereo&quot;).</p>
<p>Of course, as gom depends on the sound driver installed on the system, its proper installation (which is naturally not covered here) is mandatory for gom (as for any other sound-using program).</p>
 <h2>OPTIONS</h2>
<p>Options can be given in arbitrary order or amount; they are computed in sequence from left to right. Default values (if any), are given in []. For boolean arguments, &quot;1&quot; means on, &quot;0&quot; means off.</p>
<p>Note that for options with _optional_ arguments, these must be gi ven like &quot;gom -G&lt;file&gt;&quot; (or &quot;gom --get-settings=&lt;file&gt;&quot; resp.) ra ther than &quot;gom -G &lt;file&gt;&quot; (or &quot;gom --get-settings &lt;file&gt;&quot; resp.). Otherwise, they will be ignored (or, at least with my implementat ion of getopt;).</p>

<dl> 
<dt>Configuring options:</dt> 
 
<dt><b>-d, --device, --mixer &lt;argument&gt;</b></dt> 
<dd>[ **no mixer** ] Set mixer special device file to &lt;argument&gt;. If the new mixer is valid, the current mixer --if any-- will be closed and the new mixer opened. Current channel, current channel volume, the channel lock setting and the snapshot will be reset to defaults.</dd> 
<dt><b>-c, --channel &lt;argument&gt;</b></dt> 
<dd>[first available channel] Set current mixer channel to &lt;argum ent&gt;. The channel may be given as number or as name.</dd> 
<dt><b>-C, --volume-channel &lt;argument&gt;</b></dt> 
<dd>[first available volume channel on current channel] Set volum e channel on current mixer channel to &lt;argument&gt; (e.g., for s tereo, 0 means left, 1 means right volume).</dd> 
<dt><b>-k, --lock &lt;argument&gt;</b></dt> 
 
<dt><b>-K, --lock-all &lt;argument&gt;</b></dt> 
<dd>[1] Lock or unlock current or all channel(s). Locking means s yncing of the stereo volumes (balance) for all volume setting s gom might do -- this doesn't change any volume settings by itself (i.e., it doesn't auto-balance). Thus, a locked channe l might have unbalanced volumes.</dd> 
<dt><b>-F, --fade-interval &lt;argument&gt;</b></dt> 
<dd>[5] Set fade interval to &lt;argument&gt; seconds. See --fade-to-lo udness.</dd> 
<dt><b>-U, --refresh-interval &lt;argument&gt;</b></dt> 
<dd>[30] Set gomii refresh (update) interval to &lt;argument&gt; second s (zero disables).</dd> 
<dt><b>-W, --write-config, --save-config</b></dt> 
<dd>This option is obsolete since version 0.29.10.  </dd> 
<dt>Setting mixer options:</dt> 
 
<dt><b>-l, --loudness, --volume &lt;argument&gt;</b></dt> 
<dd>Set current volume channel on current channel to &lt;argument&gt;. If the argument is being given with a leading &quot;+&quot; or &quot;-&quot;, the given value will be added or subtracted, respectively, from the current value. The allowed range is from zero up to a sou ndcard driver dependent maximum.</dd> 
<dt><b>-r, --record &lt;argument&gt;</b></dt> 
<dd>Set recording for current channel on or off.</dd> 
<dt><b>-R, --record-single</b></dt> 
<dd>Set recording for current channel on and disable all other re cording sources.</dd> 
<dt><b>-L, --fade-to-loudness, --fade-to-volume &lt;argument&gt;</b></dt> 
<dd>Like --loudness, but fade to the new volume within a time giv en with --fade-interval.</dd> 
<dt><b>-m, --mute</b></dt> 
 
<dt><b>-M, --mute-all</b></dt> 
<dd>Mute current or all channels. Muting means setting all channe l volumes to 0.  </dd> 
<dt>Mixer settings options:</dt> 
 
<dt><b>-G, --get-options, --load-options, --get-settings, --load-setting</b></dt> 
<dd>Get options from/to file &lt;argument&gt;. If no argument is given, the default file (named &quot;default&quot;) is used. Non-absolut given filenames will be expanded to &quot;&lt;mixer-device&gt;.&lt;argument&gt;&quot;, and then first searched for in the user and -- if this fails -- in the system configuration directory. Any free-form files with gom one-character command line options in any lines starting with a dash (in column zero) will make sense to this option.</dd> 
<dt><b>-S, --save-settings [&lt;argument&gt;]</b></dt> 
<dd>Save mixer settings to a free-form option file; for the file name, the same rules as for loading option files apply, except that only the user configuration dir will be used. Files with thusly expanded filenames will be silently overwritten; other files never. When saving, care is being taken that the &quot;last recording source error&quot; can't occur when loading these options (and maybe there are other reasonable side effects apart from the pure mixer settings (e.g. channel locking, current channel)). The bottom line to these load/save options is that you can easily save new and load predefined mixer settings from anywhere.</dd> 
<dt><b>-z, --snapshot-settings</b></dt> 
 
<dt><b>-Z, --unsnapshot-settings, --restore-settings</b></dt> 
<dd>[mixer settings after opening a new mixer] Snap- or unsnapsho t to/from current mixer settings.</dd> 
<dt><b>-O, --originate, --initialize</b></dt> 
<dd>Load the options file &quot;initialize&quot;; all options are allowed in this file. This is meant to initialize mixers. For example: &quot;-d/dev/mixer0 -G -d/dev/mixer1 -G&quot;. This would load the default settings file for both the mixer0 and the mixer1 device.  </dd> 
<dt>Informational options:</dt> 
 
<dt><b>-t, --info</b></dt> 
<dd>Display current channel information.</dd> 
<dt><b>-T, --info-all</b></dt> 
<dd>Display overall information.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-w, --copyright, --copyleft, --license, --warranty</b></dt> 
<dd>Display copyright/license/warranty information.</dd> 
<dt><b>-h, --help</b></dt> 
 
<dt><b>-H, --help-verbose</b></dt> 
<dd>Display this help normally or verbose; both helps are still d ependent on the current verbosity level (i.e., higher verbosi ty levels might still show more; &quot;gom -v0 -H&quot; and &quot;gom -h&quot; pr oduce the same output). For the normal verbosity level, these are reasonable macros.  </dd> 
<dt>Special options:</dt> 
 
<dt><b>-e, --execute &lt;argument&gt;</b></dt> 
<dd>Execute the shell command &lt;argument&gt;.  </dd> 
<dt>Command line only options:</dt> 
 
<dt><b>-Y, --ignore-config</b></dt> 
<dd>Skip all automatically loaded configurations files; this must be given before any other option (except q (quiet) or v (verbose)).</dd> 
<dt><b>-i, --interface, --gomii &lt;argument&gt;</b></dt> 
<dd>Explicitly start up a build-in gomii (&lt;argument&gt;=t: terminal gomii, &lt;argument&gt;=x: X gomii).</dd> 
<dt><b>-v, --verbose [&lt;argument&gt;]</b></dt> 
<dd>[NORMAL] Set output verbosity to &lt;argument&gt; (number, the high er, the more verbose). If no argument is given, the level will be increased by 1.</dd> 
<dt><b>-q, --quiet, --silent</b></dt> 
<dd>Set output verbosity to QUIET (only error / error help messag es).</dd> 
<dt><b>-p, --pure, --print &lt;argument&gt;</b></dt> 
<dd>Pure-print the current channels value given by &lt;argument&gt; to stdout (&lt;argument&gt;=l|r, according to one character options). Useful for getting values &quot;into&quot; scripts together with the -- quiet option.</dd> 
<dt><b>-x, --extract-settings</b></dt> 
<dd>Extract all mixer settings as a gom option line to stdout (e. g. for &quot;setting=`gom --quiet --extract-settings`&quot; and &quot;gom -- quiet $settings&quot; later in a bash script).</dd> 
<dt><b>-I, --read-stdin</b></dt> 
<dd>Read options from stdin (until EOF).  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>HOME</i> used as prefix for the configuration directory <i>.gom/</i> for a non-root user.</dt> 

</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/gom/</i> system configuration directory (user root).</dt> 
 
<dt><i>$HOME/.gom/</i> user configuration dir (all non-root users).</dt> 
 
<dt>Files inside the configuration directory:</dt> 
 
<dt><i>conf.default_mixer</i> option file for default mixer (loaded on startup).</dt> 
 
<dt><i>conf.gom</i> option file (loaded on startup).</dt> 
 
<dt><i>conf.initialize</i> option file for initialization (loaded via --initialize).</dt> 
 
<dt><i>&lt;mixer-device&gt;.default</i> default options file for &lt;mixer-device&gt; (loaded with --get-options).</dt> 
 
<dt><i>&lt;mixer-device&gt;.&lt;name&gt;</i> mixer settings that can be easily accessed just by &lt;name&gt;</dt> 
<dd>with --get-options=&lt;name&gt; when &lt;mixer-device&gt; is open.&quot;  </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Exit status is 0 if no errors were detected while running gom; it is greater than 0 if one or more errors were detected. This should be interpreted as warning, not necessarily as failure.</p>
<p>(The amount of detected errors will be printed out if the verbosity level is VERBOSE or higher; the warning exit status is currently always 2, but this may change).</p>
 <h2>EXAMPLES</h2>
<p>(This section is incomplete and most likely confusing ;).</p>

<dl> 
<dt><b>1. gom as system startup</b></dt> 
 
<dt><b>2. gom as user startup</b></dt> 
 
<dt><b>3. gom in a running session</b></dt> 
 
<dt><b>4. gom in scripts</b></dt> 
 
<dt><b>5. Some more detailed examples</b></dt> 
 
<dt><b>gom --interface=t, gom -it</b></dt> 
<dd>Interactively manipulate mixer settings with the terminal gomii.</dd> 
<dt><b>gom --get-settings, gom -G</b></dt> 
<dd>(e.g. when you log in as user). Loads user's default options file.</dd> 
<dt><b>gom --get-settings=cd, gom -Gcd</b></dt> 
<dd>Loads options file &quot;cd&quot; (most likely a setting for playing cds).</dd> 
<dt><b>gom -d/dev/mixer0 -M -d/dev/mixer1 -l100</b></dt> 
<dd>First, mute mixer 0, then set the volume of the first channel on mixer 1 to 100.</dd> 
<dt><b>gom -M -c vol -l 90 -c pcm -l 90 -e bplay super.voc -Z</b></dt> 
<dd>Plays the sample <i>super.voc</i> on channel 4=pcm with all other channels muted, restoring original mixer settings afterwards.</dd> 
<dt><b>gom -ix -e &lt;any_sound_player&gt; -Z</b></dt> 
<dd>Plays any sound, interactively setting the mixer before with the X gomii and restoring settings afterwards.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright (c) 1996-2009 Stephan Sürken &lt;absurd@olurdix.de&gt; GPL.</p>
<p>The X gomii of the gom package is also Copyright (c) Hannu Savolainen 1993 (as it is originally based on &quot;xvmixer&quot; by Hannu Savolainen).</p>
<p>The gom package is licensed under the GPL (GNU General Public License). The files &quot;README&quot; and &quot;COPYING&quot; in the original distribution contain the exact terms.</p>
 <h2>SEE ALSO</h2>
<p><i>gomconfig</i>(8)</p>
<p>Information about OSS can currently (1999 August 18) be found at &quot;http://www.opensound.com/&quot;.</p>
 <h2>KNOWN BUGS</h2>
<p>Gom does not detect recursion in option files (e.g. by adding a &quot;-Gcd&quot; to an options file named &quot;cd&quot;).</p>
<p>There must always be at least one recording source, so when writing option files for gom &quot;by hand&quot;, first put all to-be-active recording sources on, then all to-be-inactive recording sources off, else one recording source might not become inactive in unfortunate circumstances. Mixer settings automatically written by gom are saved in this manner.</p>
<p>The mixer settings files may be inconsistent between different sound drivers (i.e., if the channel numbering is different).</p>
<p>Loading settings from a options file that was saved from a different mixer may lead to errors (if some option is not available on the current mixer), or to silently not-setting of newly available options of the current mixer; saving mixer settings with the mixer name as prefix since 0.29.99 avoids this at least for not explicitly given mixer settings file names.</p>
<p>The &quot;text blocking output&quot; cuts words (true, too, for the OPTIONS section of this manual page).</p>
<p>X gomii bugs:</p>
<p>The X gomii has some &quot;bugs&quot; due to xview and/or the lack of documentation available for the author (all the rest of this section):</p>
<p>The X gomii creates its display objects with xview, but doesn't check for allocation errors. I guess xview somehow handles this ;).</p>
<p>The X gomii's scroll window displays in a non-fixed font.</p>
<p>Some placements in the X gomii are still static; it could imagine that the display might look a little bit screwed up if you use a different configuration than mine (e.g. a different font).</p>
<p>Xview, in general, &quot;seems to be a little bit unstable&quot; (the author itself locked all his major input devices (i.e., mouse &amp; keyboard (you should be so clever to have some other means to access your computer when programming xview ;)) several times by using xview applications under X (not necessarily the X gomii) for whatever unknown reasons (and without being able to reproduce the bug properly). (()())</p>
 <h2>KNOWINGLY NO BUGS</h2>
<p>If starting gom results in loading and initializing the kernel sound driver (e.g. if the sound driver gets kerneld-autoloaded under Linux), the sound card's settings are set to the driver's default by the driver itself. <b>gom</b> has nothing to do with these defaults and doesn't change any settings -- any program using the sound driver in that situation would have the same effect.</p>
