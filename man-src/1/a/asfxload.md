---

title: "asfxload(1)"
name: "asfxload"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asfxload/"
description: "sfxload, asfxload – load a SoundFont file on the Emux WaveTable"
---

<p>sfxload, asfxload – load a SoundFont file on the Emux WaveTable</p>
 <h2>SYNOPSIS</h2>
<p>sfxload [-options] fontfile</p><p>asfxload [-options] fontfile</p><h2>DESCRIPTION</h2>
<p><b>sfxload</b> and <b>asfxload</b> are utility program sto transfer the sound wave and instruments data in a SoundFont file to the AWE32 sound driver, or to the Emux WaveTable of ALSA sbawe and emu10k1 drivers. This program is necessary for playing MIDI samples via sequencer programs supporting AWE driver. There is no big difference between <b>sfxload</b> and <b>asfxload</b> except for that <b>asfxload</b> is for ALSA and <b>sfxload</b> is for OSS, respectively. The options to specify devices are different between them (see below).</p>
<p>Basically, sfxload behaves as two ways. <br/> % sfxload fontfile <br/> % sfxload -b1 fontfile <br/>
</p>
<p>The first usage is to read SF2 (or SBK) file and transfer to the awe driver. In this case, the samples which were loaded on the driver are replaced with the new one. In the second case, sfxload reads the file and appends it to the pre-loaded samples on the driver with specified bank number. The old samples remain in the driver. The additional samples can be cleared via <b>-x</b> option (see below).</p>
<p>The sound files are searched through the path list. The path list is defined as built-in. If the environment variable <b>SFBANKDIR</b> or the command line option <b>-P</b> is given, it replaces the default search list. The file extension <i>.sf2</i>, and <i>.sbk</i> can be abbreviated.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-F, --device=</b><i>file</i><b> (sfxload only)</b></dt> 
<dd>Specify the device file to be used. Default value is <i>/dev/sequencer</i>.</dd> 
<dt><b>-D, --index=</b><i>number</i><b> (sfxload only)</b></dt> 
<dd>Specify the device index of AWE driver. Negative number (e.g. -1) means to probe the first AWE device automatically. For selecting the other AWE cards, a positive index number must be given here. Default value is <b>-1</b>.</dd> 
<dt><b>-D, --hwdep=</b><i>name</i><b> (asfxload only)</b></dt> 
<dd>Specify the hwdep name to be used. As default, asfxload seeks until any Emux compatible hwdep device is found.</dd> 
<dt><b>-i, --clear</b><i>[=bool]</i></dt> 
<dd>Remove all samples before loading the fonts. This is an explicit directive (see -b option). If this option is specified alone without soundfont file arguments, sfxload does onlay remove samples. Either of <b>on</b>, <b>off</b>, <b>yes</b>, <b>no</b>, <b>true</b>, or <b>false</b> can be specified as an optional argument.</dd> 
<dt><b>-x, --remove</b><i>[=bool]</i></dt> 
<dd>Remove the optional samples previously loaded via <b>-b</b> option. Otherwise, all new samples are simply appended.</dd> 
<dt><b>-N, --increment</b><i>[=bool]</i></dt> 
<dd>Do not clear samples even with the absence of <b>-b</b> option. However, this option is not exclusive with <b>-x</b> option. If both options are specified, and the memory full error is encountered during loading fonts, <b>sfxload</b> will try to remove samples and load the fonts again.</dd> 
<dt><b>-b, --bank=</b><i>number</i></dt> 
<dd>Append the sound samples on the specified bank. Without this option, all present samples in the driver are removed before loading the new fonts unless <b>-N</b> option is specified. Usually, this option is necessary to load user bank, typically in bank one. For example, <br/> % sfxload synthgm.sbk <br/> % sfxload -b1 surprise.sf2 <br/></dd> 
<dt><b>-l, --lock</b><i>[=bool]</i></dt> 
<dd>Lock the font. The locked font is no longer removed via remove option (<b>-x</b>) even if it's loaded together with <b>-b</b> option.</dd> 
<dt><b>-C, --compat</b><i>[=bool]</i></dt> 
<dd>Use the old (v0.4.2) parameter calculations.</dd> 
<dt><b>-A, --sense=</b><i>sensitivity</i></dt> 
<dd>(Only valid on compatible mode) <br/> Set sample attenuation sensitivity. This option controls the sensitivity of initial attenuation parameter of each instrument defined in SoundFont file. In the program, each parameter is calculated from the value divided by this number for the original value. The number <i>1.0</i> means that the original initial attenuation parameters would be used. Generally, smaller number makes drum sounds louder. (I think <b>&quot;-A 2&quot;</b> would be similar to Windows sounds.) The default value is <i>10</i>. Note that this option changes also the default attenuation automatically (see below).</dd> 
<dt><b>-a, --atten=</b><i>attenuation</i></dt> 
<dd>(Only valid on compatible mode) <br/> Set the default attenuation level. This option controls the minimum attenuation of the sample. The parameter is given in raw digit number for AWE driver, that is, in 8/3 dB unit. Since <b>--sense</b> option changes the default attenuation automatically, specify this option later from <b>--sense</b> option. The default value is <i>32</i>.</dd> 
<dt><b>-d, --decay=</b><i>scale</i></dt> 
<dd>(Only valid on compatible mode) <br/> Set the scale of envelope decay time. Default value is <i>50.0</i>. Sounds decay fast when larger number is set. The ver.0.3 sfxload uses <i>54.8</i>. If you want to keep the same sound, use this number instead.</dd> 
<dt><b>-M, --memory</b><i>[=bool]</i></dt> 
<dd>Display the left memory size in DRAM on the AWE32 card.</dd> 
<dt><b>-c, --chorus=</b><i>percent</i></dt> 
<dd>Specify the effects of chorus. The value is in percent, from 0 to 100. The default is unspecified. This value may be overwritten by MIDI control messages.</dd> 
<dt><b>-r, --reverb=</b><i>percent</i></dt> 
<dd>Specify the effects of reverb. The value is in percent, from 0 to 100. The default is unspecified. This value may be overwritten by MIDI control messages.</dd> 
<dt><b>-B, --addblank</b><i>[=bool]</i></dt> 
<dd>Add 48 size of blank loop on each sample data. Usually, this option is not necessary. Most of soundfont files are designed well for enough blank loops for each sample.</dd> 
<dt><b>-L, --extract=</b><i>source</i><b>[:</b><i>map</i><b>]</b></dt> 
<dd>Extract and load only the specified preset(s). This option is usually employed by drvmidi. The preset is given as same as in virtual bank file.</dd> 
<dt><b>-v, --verbose</b><i>[=level]</i></dt> 
<dd>Increase or set the verbosity level.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Don't show error messages, equivalent with --verbose=0.</dd> 
<dt><b>-V, --volume=</b><i>percent</i></dt> 
<dd>Specify the total volume of sounds, provided in percent. The default volume is <i>70%</i>.</dd> 
<dt><b>-P, --path=</b><i>path1</i><b>:</b><i>path2</i><b>:</b><i>pathN</i></dt> 
<dd>Specify the search path list. The sound files are searched from <i>path1</i>, <i>path2</i>, and so on. This overrides both the system path and environment variable <b>SFBANKDIR</b>.  </dd>
</dl> <h2>VIRTUAL BANK FILE</h2>
<p>The virtual bank file is a list of presets treated as one soundfont file. The syntax of virtual bank is as follows: <br/> # comments <br/> source:map[:soundfont [preset-name] <br/> source:map[:soundfont [preset-name] <br/> ... <br/>
</p>
<p>The first and second items are the source and mapped presets, respectively. The former is the existing preset in the soundfont, and the latter is the actual preset loaded on the sound driver. The preset is described by the following three values, <br/> preset/bank/keynote <br/> If bank and keynote are omitted, bank 0 and keynote -1 (meaning to search all keys) are applied.</p>
<p>The third item is the name of soundfont file. The file is searched from the prescribed search-path. The remaining arguments are ignored in <b>sfxload</b>.</p>
<p>If the soundfont name is omitted, sfxload loads it as preset mapping. It just behaves like a symbolic link of file opposing to copying of the file. Any sample data is not referred at this time, but searched first when the note is played.</p>
<p>A couple of special commands can be used together with the virtual presets above. <b>default</b> command is used to specify the default soundfont file. Any other presets which are not defined in the virtual preset lists are loaded from this default font. For example, in the following virtual bank, <i>2mbgmgs.sf2</i> is used except for standard drumsets which employs <i>drum.sf2</i>: <br/> 0/128:0/128:drum.sf2 <br/> default 2mbgmgs.sf2 <br/>
</p>
<p>Another special command is <b>include</b> command. This simply includes another virtual bank file under the current position. For example, <br/> default standard.sf2 <br/> 0/128:0/128:drum.sf2 <br/> include xgsfx.bnk <br/>
</p>
 <h2>SYSTEM RESROUCE FILE</h2>
<p>The default option arguments can be stored in the system resource file. There are two files loaded as default. <br/> <i>$HOME/.sfxloadrc</i> <br/> <i>/etc/sfxloadrc</i> <br/>
</p>
<p>The syntax is as follows: <br/> fontname -options.. <br/> The first argument is soundfont file name for each option. The remaining arguments are identical with command line options. The font name <i>default</i> is used for default options for all sound fonts. The default options are overridden by specific options or command line options.</p>
<p>For example, to set default chorus level 20 except for synthgm font, you can write a resource file <i>~/.sfxloadrc</i> like that: <br/> default	--chorus=20 <br/> synthgm --chorus=0 <br/>
</p>

 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SFBANKDIR</b></dt> 
<dd>Search path for sound files. The current directory is always searched at first.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>drvmidi</b>(1)</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2003 Takashi Iwai.</p>
<p>The AWE32 driver and utilities are free software; you can redistribute them and/or modify them under the terms of the <i>GNU General Public</i> <i>License</i> as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
