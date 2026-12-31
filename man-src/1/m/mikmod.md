---

title: "mikmod(1)"
name: "mikmod"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mikmod/"
description: "mikmod – play soundtracker etc. modules on a Unix machine."
---

<p>mikmod – play soundtracker etc. modules on a Unix machine.</p>

 <h2>SYNOPSIS</h2>
<pre><code>mikmod [-options]... [module|playlist]...</code></pre><h2>DESCRIPTION</h2>
<p><i>MikMod</i> is a <i>very</i> portable module player based on libmikmod, written originally by Jean-Paul Mikkers (MikMak). It will play the IT, XM, MOD, MTM, S3M, STM, ULT, FAR, MED, DSM, AMF, IMF and 669 module formats. It works under AIX, FreeBSD, HP-UX, IRIX, Linux, NetBSD, OpenBSD, OSF/1, SunOS, Solaris, OS/2, DOS, and Windows. It is controllable via an easy-to-use curses interface and will extract and play modules from a variety of different archive formats.</p>

 <h2>OPTIONS</h2>
<p>Options can be given in any order, and are case-sensitive. For the options which have both a short and a long form, the long form can be prefixed by one or two dashes. Note that the settings in your $HOME/.mikmodrc will override the defaults shown in this man page.</p>

 <h2>OUTPUT OPTIONS</h2>
<dl> 
<dt><b>-d </b><i>n</i></dt> 
 
<dt><b>--driver </b><i>n</i></dt> 
<dd>Use the specified device driver for output, 0 is autodetect. The default is 0. If your installed libmikmod engine is recent enough (&gt;=3.1.7), you can also specify the driver with an alias, as well as driver options separated by commas. The list and driver aliases and recognized options can be found in libmikmod's documentation.</dd> 
<dt><b>-o[utput] </b><i>8m</i>|<i>8s</i>|<i>16m</i>|<i>16s</i></dt> 
<dd>Output settings, 8 or 16 bit in stereo or mono. The default is &quot;16s&quot;.</dd> 
<dt><b>-f </b><i>freq</i></dt> 
 
<dt><b>--frequency </b><i>freq</i></dt> 
<dd>Set mixing frequency in hertz. The default is 44100.</dd> 
<dt><b>-i</b></dt> 
 
<dt><b>--interpolate</b></dt> 
<dd>Use interpolated mixing. This will generally improve audio quality, at the expense of a bit more CPU usage. Note that this option alters the behaviour of software drivers only ; hardware drivers are not affected (default).</dd> 
<dt><b>--nointerpolate</b></dt> 
<dd>Do not use interpolated mixing.</dd> 
<dt><b>-hq</b></dt> 
 
<dt><b>--hqmixer</b></dt> 
<dd>Use high quality software mixer. This improves audio quality, but requires a lot more CPU power. Note that this option alters the behaviour of software drivers only ; hardware drivers are not affected.</dd> 
<dt><b>--nohqmixer</b></dt> 
<dd>Do not use high quality software mixer (default).</dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--surround</b></dt> 
<dd>Use surround mixing.</dd> 
<dt><b>--nosurround</b></dt> 
<dd>Do not use surround mixing (default).</dd> 
<dt><b>-r </b><i>n</i></dt> 
 
<dt><b>--reverb </b><i>n</i></dt> 
<dd>Sets reverb amount from 0 (no reverb) to 15 (max reverb). The default is 0 (no reverb).   </dd>
</dl> <h2>PLAYBACK OPTIONS</h2>
<dl> 
<dt><b>-v </b><i>volume</i></dt> 
 
<dt><b>--volume </b><i>volume</i></dt> 
<dd>Set volume from 0% (silence) to 100%. The default is 100%.</dd> 
<dt><b>-F</b></dt> 
 
<dt><b>--fadeout</b></dt> 
<dd>Fade out the volume during the last pattern of each module.</dd> 
<dt><b>--nofadeout</b></dt> 
<dd>Do not fade out the volume during the last pattern of each module (default).</dd> 
<dt><b>-l</b></dt> 
 
<dt><b>--loops</b></dt> 
<dd>Enable in-module backwards loops.</dd> 
<dt><b>--noloops</b></dt> 
<dd>Disable in-module backwards loops (default).</dd> 
<dt><b>-a</b></dt> 
 
<dt><b>--panning</b></dt> 
<dd>Process panning effects (default). This should be disabled (using --nopanning) for very old demo modules which use the panning effects for synchronization purposes.</dd> 
<dt><b>--nopanning</b></dt> 
<dd>Do not process panning effects.</dd> 
<dt><b>-x</b></dt> 
 
<dt><b>--protracker</b></dt> 
<dd>Enable protracker extended speed effect (default). This should be disabled (using --noprotracker) for very old demo modules which use the extended speed effect for synchronization purposes.</dd> 
<dt><b>--noprotracker</b></dt> 
<dd>Disable protracker extended speed effect.   </dd>
</dl> <h2>LOADING OPTIONS</h2>
<dl> 
<dt><b>-y </b><i>dir</i></dt> 
 
<dt><b>--directory </b><i>dir</i></dt> 
<dd>Scan directory recursively for modules.</dd> 
<dt><b>-c</b></dt> 
 
<dt><b>--curious</b></dt> 
<dd>Look for hidden patterns in module. Most modules don't have hidden patterns, but you can find &quot;bonus&quot; patterns (or just silence) in some modules.</dd> 
<dt><b>--nocurious</b></dt> 
<dd>Do not look for hidden patterns in module (default).</dd> 
<dt><b>-p </b><i>n</i></dt> 
 
<dt><b>--playmode </b><i>n</i></dt> 
<dd>Playlist mode. The allowed values here are 1, to loop the current module; 2, to play the whole playlist repeatedly; 4, to shuffle the list before playing, and 8, to play the whole list randomly. The default is 2.</dd> 
<dt><b>-t</b></dt> 
 
<dt><b>--tolerant</b></dt> 
<dd>Don't halt MikMod if a module cannot be read or is an unknown format (default).</dd> 
<dt><b>--notolerant</b></dt> 
<dd>Halt MikMod if a module cannot be read or is an unknown format.   </dd>
</dl> <h2>SCHEDULING OPTIONS</h2>
<p>The following options need root privileges (or a setuid root binary), and don't work under all systems.</p>
<dl> 
<dt><b>-s</b></dt> 
 
<dt><b>--renice</b></dt> 
<dd>Renice to -20 if possible to gain more CPU priority. This option is only available under FreeBSD, Linux, NetBSD, OpenBSD and OS/2.</dd> 
<dt><b>--norenice</b></dt> 
<dd>Do not renice to -20 (default).</dd> 
<dt><b>-S</b></dt> 
 
<dt><b>--realtime</b></dt> 
<dd>Reschedule mikmod to gain real-time priority (and thus more CPU time). <b>DANGEROUS! USE WITH CAUTION!</b> This option is only available under FreeBSD, Linux and OS/2.</dd> 
<dt><b>--norealtime</b></dt> 
<dd>Do not reschedule MikMod to gain real-time priority (default).   </dd>
</dl> <h2>DISPLAY OPTIONS</h2>
<dl> 
<dt><b>-q</b></dt> 
 
<dt><b>--quiet</b></dt> 
<dd>Quiet mode. Disables interactive commands and displays only errors.   </dd>
</dl> <h2>INFORMATION OPTIONS</h2>
<dl> 
<dt><b>-n</b></dt> 
 
<dt><b>--information</b></dt> 
<dd>Display the list of the known drivers and module loaders.</dd> 
<dt><b>-N </b><i>n</i></dt> 
 
<dt><b>--drvinfo </b><i>n</i></dt> 
<dd>Display information about a specific driver.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display MikMod version.</dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Display a summary of the options.   </dd>
</dl> <h2>CONFIGURATION OPTION</h2>
<dl> 
<dt><b>--norc</b></dt> 
<dd>Do not parse the $HOME/.mikmodrc configuration file. This file contains your default settings, so that you don't have to specify them each time you run MikMod. The file is read when you run MikMod and updated on exit. Using this option prevents MikMod from accessing this file.   </dd>
</dl> <h2>RUNTIME COMMANDS</h2>
<p>At play time, the following keystrokes offer control over MikMod:</p>
<dl> 
<dt><b>H</b>, <b>function key F1</b></dt> 
<dd>Display help panel.</dd> 
<dt><b>S</b>, <b>function key F2</b></dt> 
<dd>Display samples panel.</dd> 
<dt><b>I</b>, <b>function key F3</b></dt> 
<dd>Display instruments panel (if present in the module).</dd> 
<dt><b>M</b>, <b>function key F4</b></dt> 
<dd>Display song message panel (if present in the module).</dd> 
<dt><b>L</b>, <b>function key F5</b></dt> 
<dd>Display the playlist panel.</dd> 
<dt><b>C</b>, <b>function key F6</b></dt> 
<dd>Display the configuration panel.</dd> 
<dt><b>V</b>, <b>function key F7</b></dt> 
<dd>Display the volume panel.</dd> 
<dt><b>digits</b></dt> 
<dd>Set volume from 10% (digit 1) to 100% (digit 0).</dd> 
<dt><b>&lt;</b></dt> 
<dd>Decrease volume.</dd> 
<dt><b>&gt;</b></dt> 
<dd>Increase volume.</dd> 
<dt><b>-</b>, <b>Left</b></dt> 
<dd>Restart current pattern / skip to previous pattern.</dd> 
<dt><b>+</b>, <b>Right</b></dt> 
<dd>Skip to next pattern in current module.</dd> 
<dt><b>Up</b>, <b>Down</b></dt> 
<dd>Scroll panel.</dd> 
<dt><b>PgUp</b>, <b>PgDown</b></dt> 
<dd>Scroll panel (faster).</dd> 
<dt><b>Home</b></dt> 
<dd>Go on top of the panel.</dd> 
<dt><b>End</b></dt> 
<dd>Go to the end of the panel.</dd> 
<dt><b>(</b></dt> 
<dd>Decrease speed variable (module plays faster).</dd> 
<dt><b>)</b></dt> 
<dd>Increase speed variable (module plays slower).</dd> 
<dt><b>{</b></dt> 
<dd>Decrease tempo variable (module plays slower).</dd> 
<dt><b>}</b></dt> 
<dd>Increase tempo variable (module plays faster).</dd> 
<dt><b>:</b> or <b>;</b></dt> 
<dd>Toggle interpolation mixing.</dd> 
<dt><b>U</b></dt> 
<dd>Toggle surround mixing.</dd> 
<dt><b>Q</b></dt> 
<dd>Exit MikMod.</dd> 
<dt><b>P</b></dt> 
<dd>Switch to previous module in playlist.</dd> 
<dt><b>N</b></dt> 
<dd>Switch to next module in playlist.</dd> 
<dt><b>R</b></dt> 
<dd>Restart current module.</dd> 
<dt><b>F</b></dt> 
<dd>Toggle fake/real volume bars in volume panel.</dd> 
<dt><b>space</b></dt> 
<dd>Toggle pause.</dd> 
<dt><b>Control-L</b></dt> 
<dd>Refresh the screen.   </dd>
</dl> <h2>MENU BASICS</h2>
<p>Some functions of MikMod are available through menus, in the playlist and configuration panels.</p>
<p>You can select commands in the menus either by moving the selection with the arrow keys and pressing enter, or entering the highlighted letter corresponding to the command you want to select.</p>
<p>Menu entries ending with a <b>&gt;</b> character open a submenu, whereas entries ending in <b>...</b> open a dialog box. You can dismiss a submenu either by choosing a command in this menu, or using the left arrow key to go back, or switching panels.</p>
<p>In dialog boxes, you can move the focus from the input line to the <b>Ok</b> and <b>Cancel</b> buttons either with the &quot;tab&quot; key, or the up and down arrow keys.</p>
<p>Also, if the statusbar is active (which is the default behaviour), it will contain a short help text describing the menu option currently highlighted.</p>

 <h2>PLAYLIST MENU</h2>
<p>When the playlist panel is displayed, pressing the <i>return</i> key will popup a menu. The menu commands are:</p>

<dl> 
<dt><b>Play</b></dt> 
<dd>Continue list playback from the currently highlighted module.</dd> 
<dt><b>Remove</b></dt> 
<dd>Remove module from the playlist.</dd> 
<dt><b>Delete...</b></dt> 
<dd>Remove module from the playlist, and delete module file on disk, or whole archive if the module is stored in an archive file. This function asks you to confirm your choice.</dd> 
<dt><b>File &gt;</b></dt> 
<dd>This entry opens a submenu with four commands, &quot;<b>Load</b>&quot;, &quot;<b>Insert</b>&quot;, &quot;<b>Save</b>&quot; and &quot;<b>Save as</b>&quot;. The <b>Load</b> and <b>Insert</b> commands ask you for a filename, and replace the playlist with it (load) or merge it with the playlist (insert). No wildcards are allowed. The <b>Save</b> and <b>Save as</b> commands save the current playlist in a file, by default ``playlist.mpl'', in the current directory. Note that playlist filenames should end in <b>.mpl</b>, or they won't be recognized immediately as a playlist by MikMod.</dd> 
<dt><b>Shuffle</b></dt> 
<dd>Randomize the playlist.</dd> 
<dt><b>Sort &gt;</b></dt> 
<dd>This entry opens a submenu with sort commands. You can select a normal or <b>reverse</b> order, and then sort the playlist with one of the four criteria: <b>by name</b>, <b>by extension</b>, <b>by path</b> or <b>by time</b>.</dd> 
<dt><b>Back</b></dt> 
<dd>Discards the menu.   </dd>
</dl> <h2>CONFIGURATION PANEL</h2>
<p>The configuration panel lets you customize your MikMod settings, and save them. You can also try some particular settings without losing your previous configuration.</p>

<dl> 
<dt><b>Output options</b></dt> 
<dd>This section lets you choose various vital playback settings, such as the output driver, the stereo/mono and 16/8 bit output settings, the playback frequency, and the software mixer settings.</dd> 
<dt><b>Playback options</b></dt> 
<dd>This section lets you choose various module playback settings, such as the output volume, the processing of panning effects and bacwards loops, etc.</dd> 
<dt><b>Other options</b></dt> 
<dd>This section lets you choose the remaining settings, such as the playlist mode, and various program settings.  </dd> 
<dt><b>Use config</b></dt> 
<dd>This command activates the current configuration settings, but does not save them.</dd> 
<dt><b>Save config</b></dt> 
<dd>This command saves and activates the current configuration settings.</dd> 
<dt><b>Revert config</b></dt> 
<dd>This command reverts to the on-disk configuration file settings.   </dd>
</dl> <h2>MODULE FORMATS</h2>
<p>MikMod will currently play the following common and not so common formats:</p>
<dl> 
<dt><b>669</b></dt> 
<dd>Composer 669 and Extended 669 modules.</dd> 
<dt><b>AMF</b></dt> 
<dd>DSMI internal module format (Advanced Module Format, converted with M2AMF).</dd> 
<dt><b>AMF</b></dt> 
<dd>ASYLUM Music format (From crusader games)</dd> 
<dt><b>DSM</b></dt> 
<dd>DSIK's internal module format.</dd> 
<dt><b>FAR</b></dt> 
<dd>Farandole composer modules.</dd> 
<dt><b>GDM</b></dt> 
<dd>General Digital Munsic internal module format (converted with 2GDM).</dd> 
<dt><b>IMF</b></dt> 
<dd>Imago Orpheus modules.</dd> 
<dt><b>IT</b></dt> 
<dd>Impulse Tracker modules.</dd> 
<dt><b>MED</b></dt> 
<dd>Amiga MED modules, but synthsounds are not supported.</dd> 
<dt><b>MOD</b></dt> 
<dd>Protracker, Startracker, Fasttracker, Oktalyzer, and Taketracker modules.</dd> 
<dt><b>MTM</b></dt> 
<dd>Multitracker module editor modules.</dd> 
<dt><b>S3M</b></dt> 
<dd>Screamtracker version 3 modules.</dd> 
<dt><b>STM</b></dt> 
<dd>Screamtracker version 2 modules.</dd> 
<dt><b>STX</b></dt> 
<dd>STMIK converted modules.</dd> 
<dt><b>ULT</b></dt> 
<dd>Ultratracker modules.</dd> 
<dt><b>UNI</b>, <b>APUN</b></dt> 
<dd>Old MikMod (UNI) and APlayer (APUN) internal module format.</dd> 
<dt><b>XM</b></dt> 
<dd>Fasttracker 2 modules.   </dd>
</dl> <h2>ARCHIVE FORMATS</h2>
<p>MikMod should recognize and extract the following common archive formats. However, to use each of these you will need to find the appropriate program(s) for MikMod to use to extract them. These are commonly available and you will most likely find them with this distribution of MikMod. Other archive formats can be configured by editing the configuration file (see <b>FILES</b> below).</p>

<dl> 
<dt><b>zip</b></dt> 
<dd>Info-zip or PkZip archives, commonly used on DOS/Windows platforms.</dd> 
<dt><b>lha</b>, <b>lzh</b></dt> 
<dd>Lharc archives, commonly used on the Amiga.</dd> 
<dt><b>zoo</b></dt> 
<dd>Zoo archives, quite rare those days...</dd> 
<dt><b>rar</b></dt> 
<dd>Rar archives.</dd> 
<dt><b>gz</b></dt> 
<dd>Gzip compressed files.</dd> 
<dt><b>bz2</b></dt> 
<dd>Bzip2 compressed files.</dd> 
<dt><b>tar</b>, <b>tar.gz</b> and <b>tar.bz2</b></dt> 
<dd>Tar archives, even compressed with gzip or bzip2.   </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$HOME/.mikmodrc (or mikmod.cfg under OS/2 / Windows)</dt> 
<dd>User configuration settings.</dd> 
<dt>$HOME/.mikmod_playlist (mikmodpl.cfg/mikmod_playlist.mpl under OS/2 / Windows)</dt> 
<dd>The default playlist, loaded if no other files are specified on the command line.</dd> 
<dt>playlist.mpl</dt> 
<dd>Default playlist filename.   </dd>
</dl> <h2>AUTHORS</h2>
<p><i>MikMod</i> is the result of the work of many people, including: Jean-Paul Mikkers, Jake Stine, Miodrag Vallat, Frank Loemker, Andrew Zabolotny, Raphael Assenat, Steve McIntyre, Peter Amstutz, &quot;MenTaLguY&quot;, Dimitri Boldyrev, Shlomi Fish, Stefan Tibus, Tinic Urou. A full list of people having worked on libmikmod and MikMod is displayed when MikMod starts.</p>

 <h2>LOCATING NEWER VERSIONS</h2>
<p>The official MikMod and libmikmod home page is at <br/> http://mikmod.sourceforge.net/</p>
