---

title: "fuse(1)"
name: "fuse"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fuse/"
description: "fuse – Sinclair ZX Spectrum emulator"
---

<p>fuse – Sinclair ZX Spectrum emulator</p> <h2>SYNOPSIS</h2>
<pre><code>fuse [options]</code></pre><h2>DESCRIPTION</h2>
<p>Fuse is a Sinclair ZX Spectrum emulator. It supports several models (including the 128), with quite faithful emulation of the display and sound.</p>
<p>The emulator can load any of the formats supported by <i><a href="/docs/linux/man/3-libspectrum/">libspectrum</a></i>(3) — this includes Z80, SNA and SZX snapshots, and PZX, TAP and TZX virtual-tape files. Saving to SZX, Z80 and SNA snapshots and TZX and TAP tape files is supported. The SLT extension to the Z80 format is partly supported (enough for multi-load games); however, loading of the old DAT-file variant is not.</p>
<p>DSK, UDI, FDI, TD0, MGT, IMG, D40, D80, SAD, TRD, SCL and OPD disk images are supported when a disk interface is being emulated, including the integrated disk drives on +3, Pentagon or Scorpion machines as well as the +D, DISCiPLE, Opus Discovery, Beta 128 and Didaktik 80 interfaces. DCK cartridge images are supported when emulating a Timex 2068 variant. Interface 2 ROM cartridges are also supported.</p>
<p>Finally, there is also support for reading and writing the RZX input recording format.</p>
<p>See the <b>COMPRESSED FILES</b> section for details on reading files compressed with <i><a href="/docs/linux/man/3-bzip2/">bzip2</a></i>(3), <i><a href="/docs/linux/man/3-gzip/">gzip</a></i>(3) or <i>zip</i>(3).</p> <h2>OPTIONS</h2>
<p><b>--accelerate-loader</b></p>
<p>Specify whether Fuse should attempt to accelerate tape loaders by “short circuiting” the loading loop. This will in general speed up loading, but may cause some loaders to fail. (Enabled by default, but you can use `<b>--no-accelerate-loader</b>' to disable). The same as the Media Options dialog's <i>Accelerate loaders</i> option.</p>
<p><b>--aspect-hint</b></p>
<p>Specify whether the Xlib user interface should `hint' to the window manager about the preferred aspect ratio for the graphics window, thus preventing resizing to non-square sizes which lead to Fuse not displaying correctly. (Enabled by default, but you can use `<b>--no-aspect-hint</b>' to disable).</p>
<p><b>--autosave-settings</b></p>
<p>Specify whether Fuse's current settings should be automatically saved on exit. The same as the General Options dialog's <i>Auto-save settings</i> option.</p>
<p><b>--auto-load</b></p>
<p>Specify whether tape and disk files should be automatically loaded when they are opened using the <i>File, Open...</i> menu option. In the case of TRD/SCL disk images, inserts also a boot loader file when none is available. (Enabled by default, but you can use `<b>--no-auto-load</b>' to disable). Same as the Media Options dialog's <i>Auto-load media</i> option.</p>
<p><b>--beta128</b></p>
<p>Emulate a Beta 128 interface. Same as the Disk Peripherals Options dialog's <i>Beta 128 interface</i> option.</p>
<p><b>--beta128-48boot</b></p>
<p>When a Beta 128 interface is used in 48K or TC2048 emulation the option additionally controls whether the machine boots directly into the TR-DOS system. Same as the Disk Peripherals Options dialog's <i>Beta 128 auto-boot in 48K machines</i> option.</p>
<p><b>--betadisk</b> <i>file</i></p>
<p>Insert the specified file into the emulated Beta disk interface's drive A: and select Pentagon mode on startup.</p>
<p><b>--bw-tv</b></p>
<p>Specify whether the display should simulate a colour or black and white television. This option is effective under the GTK, Win32, Xlib and SDL user interfaces: the others will always simulate a colour TV. The same as the General Options dialog's <i>Black and white TV</i> option.</p>
<p><b>--cmos-z80</b></p>
<p>This option specifies that Fuse should emulate a CMOS Z80, as opposed to an NMOS Z80. Same as the General Options dialog's <i>Z80 is CMOS</i> option.</p>
<p><b>--competition-code</b> <i>code</i></p>
<p>Specify the code to be written to competition mode RZX files. The same as the RZX Options dialog's <i>Competition code</i> option.</p>
<p><b>--competition-mode</b></p>
<p>Specify whether input recordings should be made in `competition mode'. The same as the RZX Options dialog's <i>Competition mode</i> option.</p>
<p><b>--composite-filter-artifacts</b> <i>value</i> <br/> <b>--composite-filter-bleed</b> <i>value</i> <br/> <b>--composite-filter-brightness</b> <i>value</i> <br/> <b>--composite-filter-contrast</b> <i>value</i> <br/> <b>--composite-filter-fringing</b> <i>value</i> <br/> <b>--composite-filter-gamma</b> <i>value</i> <br/> <b>--composite-filter-hue</b> <i>value</i> <br/> <b>--composite-filter-resolution</b> <i>value</i> <br/> <b>--composite-filter-saturation</b> <i>value</i> <br/> <b>--composite-filter-sharpness</b> <i>value</i></p>
<p>Set the tuning parameters used by the PAL TV and NTSC TV composite filters. Each value is an integer in the range -100 to 100. These options correspond to the Filter Options dialog's <i>Artifacts</i>, <i>Bleed</i>, <i>Brightness</i>, <i>Contrast</i>, <i>Fringing</i>, <i>Gamma</i>, <i>Hue</i>, <i>Resolution</i>, <i>Saturation</i> and <i>Sharpness</i> controls respectively.</p>
<p><b>--compress-rzx</b></p>
<p>Specify whether RZX files should be written out compressed. (Enabled by default, but you can use `<b>--no-compress-rzx</b>' to disable). Same as the RZX Options dialog's <i>Compress RZX data</i> option.</p>
<p><b>--confirm-actions</b></p>
<p>Specify whether `dangerous' actions (those which could cause data loss, for example resetting the Spectrum) require confirmation before occurring. (Enabled by default, but you can use `<b>--no-confirm-actions</b>' to disable). This option is the same as the General Options dialog's <i>Confirm actions</i> option.</p>
<p><b>--covox</b></p>
<p>Emulate a Covox sound interface for Pentagon/Scorpion. Same as the Sound Peripherals Options dialog's <i>Covox</i> option.</p>
<p><b>--debugger-command</b> <i>string</i></p>
<p>Specify a debugger command to be run before emulator startup. This can be used to set breakpoints or the like. Currently, this is the only method to input multi-line debugger commands. (See the <b>MONITOR/DEBUGGER</b> section for more information).</p>
<p><b>--detect-loader</b></p>
<p>Specify whether Fuse should attempt to detect when the tape is being accessed and start and stop the virtual tape playing automatically. (Enabled by default, but you can use `<b>--no-detect-loader</b>' to disable). Same as the Media Options dialog's <i>Detect loaders</i> option.</p>
<p><b>--disciple</b></p>
<p>Emulate a DISCiPLE interface. Same as the Disk Peripherals Options dialog's <i>DISCiPLE interface</i> option.</p>
<p><b>--discipledisk</b> <i>file</i></p>
<p>Insert the specified file into the emulated DISCiPLE's drive 1.</p>
<p><b>--didaktik80</b></p>
<p>Emulate a Didaktik 80 (or Didaktik 40) disk interface. Same as the Disk Peripherals Options dialog's <i>Didaktik 80 interface</i> option.</p>
<p><b>--didaktik80disk</b> <i>file</i></p>
<p>Insert the specified file into the emulated Didaktik 80 (or Didaktik 40)'s drive A.</p>
<p><b>--disk-ask-merge</b></p>
<p>Prompt the user to confirm whether Fuse should try to merge the `B' side of a disk image from a separate file when opening a new single-sided disk image.</p>
<p><b>--disk-try-merge</b> <i>mode</i></p>
<p>Select whether Fuse should try to merge a separate file for the `B' side of a disk image separate file when opening a new disk image. Most double sided disk images are dumped as two single sided disk images e.g. `Golden Axe - Side A.dsk' and `Golden Axe - Side B.dsk'. So, if we want to play Golden Axe, first we have to insert the first disk image and when the game asks to insert side B, we have to find and open the second disk image, instead of just `flip'-ing the disk inside the drive. If enabled, Fuse will try to open the second image too and create a double sided disk image (merging the two one sided disk images) and insert this merged virtual disk into the disk drive. The function detects whether the file is one side of a double-sided image if the filename matches a pattern like [Ss]ide[ _][abAB12][ _.] in the file name of a disk that is being opened. If found, Fuse will try to open the other side of the disk too substituting the appropriate characters in the filename e.g. 1→2, a→b, A→B. If successful then it will merge the two images and now we have a double sided disk in drive. This means that if we open `Golden Axe - Side A.dsk', then Fuse will try to open `Golden Axe - Side B.dsk' too. Now, we can just `flip' the disk if Golden Axe asks for `Side B'. The available options are <i>Never</i>, <i>With single-sided drives</i> and <i>Always</i>.</p>
<p><b>--divide</b></p>
<p>Emulate the DivIDE interface. The same as the Disk Peripherals Options dialog's <i>DivIDE interface</i> option.</p>
<p><b>--divide-masterfile</b> <i>file</i> <br/> <b>--divide-slavefile</b> <i>file</i></p>
<p>Specify an IDE image to be loaded into the DivIDE's emulated master and slave drives respectively.</p>
<p><b>--divide-write-protect</b></p>
<p>Specify that the emulated DivIDE's write protect jumper should be considered set. The same as the Disk Peripherals Options dialog's <i>DivIDE write protect</i> option.</p>
<p><b>--divmmc</b></p>
<p>Emulate the DivMMC interface. The same as the Disk Peripherals Options dialog's <i>DivMMC interface</i> option.</p>
<p><b>--divmmc-file</b> <i>file</i></p>
<p>Specify an HDF image to be loaded into the DivMMC's emulated memory card.</p>
<p><b>--divmmc-write-protect</b></p>
<p>Specify that the emulated DivMMC's write protect jumper that protects EEPROM should be considered set. The same as the Disk Peripherals Options dialog's <i>DivMMC write protect</i> option.</p>
<p><b>--dock</b> <i>file</i></p>
<p>Insert the specified file into the emulated Timex 2068 variant dock; also select the TC2068 on startup if available.</p>
<p><b>-D</b> <i>mode</i> <br/> <b>--doublescan-mode</b> <i>mode</i></p>
<p>Specify whether to use doublescan modes in the FB UI. Available values for <i>mode</i> are 0, 1 and 2. 0 means `never doublescan' (use 640×480 at either 72 Hz or 60 Hz), whereas 1 and 2 both mean `try to use doublescan' and will fall back on the 640×480 modes. 1 selects 72 Hz modes (the same size and shape as your typical 640×480), and 2 selects 60 Hz modes (overscan).</p><p>If your monitor displays a blank screen when using 1 or 2, press F10 then try a different option or say `--fbmode 640'.</p> <p><b>--drive-plus3a-type</b> <i>type</i> <br/> <b>--drive-plus3b-type</b> <i>type</i> <br/> <b>--drive-beta128a-type</b> <i>type</i> <br/> <b>--drive-beta128b-type</b> <i>type</i> <br/> <b>--drive-beta128c-type</b> <i>type</i> <br/> <b>--drive-beta128d-type</b> <i>type</i> <br/> <b>--drive-plusd1-type</b> <i>type</i> <br/> <b>--drive-plusd2-type</b> <i>type</i> <br/> <b>--drive-didaktik80a-type</b> <i>type</i> <br/> <b>--drive-didaktik80b-type</b> <i>type</i> <br/> <b>--drive-disciple1-type</b> <i>type</i> <br/> <b>--drive-disciple2-type</b> <i>type</i> <br/> <b>--drive-opus1-type</b> <i>type</i> <br/> <b>--drive-opus2-type</b> <i>type</i></p>
<p>Specify a disk drive type to emulate with the associated interface. The available options are <i>Disabled</i>, <i>Single-sided 40 track</i>, <i>Double-sided 40 track</i>, <i>Single-sided 80 track</i> and <i>Double-sided 80 track</i>. See the Disk Options dialog for more information. The <i>Disabled</i> option is not supported for Drive 1 or Drive A of any interface.</p>
<p><b>--drive-40-max-track</b> <i>count</i> <br/> <b>--drive-80-max-track</b> <i>count</i></p>
<p>Specify the maximum number of tracks for 40 and 80 track physical drives respectively.</p>
<p><b>--embed-snapshot</b></p>
<p>Specify whether a snapshot should be embedded in an RZX file when recording is started from an existing snapshot. (Enabled by default, but you can use `<b>--no-embed-snapshot</b>' to disable). Same as the RZX Options dialog's <i>Always embed snapshot</i> option.</p>
<p><b>--fastload</b></p>
<p>Specify whether Fuse should run at the fastest possible speed when the virtual tape is playing. (Enabled by default, but you can use `<b>--no-fastload</b>' to disable). The same as the Media Options dialog's <i>Fastloading</i> option.</p>
<p><b>-v</b> <i>mode</i> <br/> <b>--fbmode</b> <i>mode</i></p>
<p>Specify which mode to use for the FB UI. Available values for <i>mode</i> are `320' (which corresponds to a 320×240×256 mode), the default and `640' (a 640×480×256 mode).</p>
<p><b>--fuller</b></p>
<p>Emulate a Fuller Box interface. Same as the Sound Peripherals Options dialog's <i>Fuller Box</i> option.</p>
<p><b>--full-screen</b></p>
<p>Specify whether Fuse should run in full screen mode. This option is effective under the GTK, SDL and SDL2 UIs.</p><p>Under SDL2, Fuse uses desktop fullscreen: the current desktop display mode is kept and Fuse scales the emulated display to fit it.</p> <p><b>--sdl-fullscreen-mode</b> <i>mode</i></p>
<p>Specify the fullscreen display mode to use under the SDL UI. This option has no effect under SDL2, which uses desktop fullscreen. <i>mode</i> may be one of the following:</p>
<dl> 
<dt><b>list</b></dt> 
<dd>Print the available fullscreen modes and exit.</dd> 
<dt><b>number</b></dt> 
<dd>Select one of the listed fullscreen modes by its number.</dd> 
<dt><b>WxH</b></dt> 
<dd>Select a fullscreen mode by width and height, for example <b>1024x768</b>.</dd>
</dl> <p><b>-g</b> <i>filter</i> <br/> <b>--graphics-filter</b> <i>mode</i></p>
<p>Specify which graphics filter to use if available. The default is <i>normal</i>, which uses no filtering. The available options are <i>2x</i>, <i>2xsai</i>, <i>3x</i>, <i>4x</i>, <i>advmame2x</i>, <i>advmame3x</i>, <i>dotmatrix</i>, <i>half</i>, <i>halfskip</i>, <i>hq2x</i>, <i>hq3x</i>, <i>hq4x</i>, <i>normal</i>, <i>super2xsai</i>, <i>supereagle</i>, <i>timex15x</i>, <i>timex2x</i>, <i>timextv</i>, <i>tv2x</i>, <i>tv3x</i>, <i>tv4x</i>, <i>paltv2x</i>, <i>paltv3x</i>, <i>paltv4x</i>, <i>ntsctv2x</i>, <i>ntsctv3x</i>, and <i>ntsctv4x</i>. See the <b>GRAPHICS FILTERS</b> section for more details.</p>
<p><b>--graphicsfile</b> <i>file</i></p>
<p>Set the filename used for graphical output from the emulated ZX Printer. See the <b>PRINTER EMULATION</b> section for more details.</p>
<p><b>-h</b> <br/> <b>--help</b></p>
<p>Give brief usage help, listing available options.</p>
<p><b>--if2cart</b> <i>file</i></p>
<p>Insert the specified file into the emulated Interface 2.</p>
<p><b>--interface1</b></p>
<p>Emulate a Sinclair Interface 1. Same as the General Peripherals Options dialog's <i>Interface 1</i> option.</p>
<p><b>--interface2</b></p>
<p>Emulate a Sinclair Interface 2. (Enabled by default, but you can use `<b>--no-interface2</b>' to disable). Same as the General Peripherals Options dialog's <i>Interface 2</i> option.</p>
<p><b>--issue2</b></p>
<p>Emulate an issue 2 keyboard. Same as the General Options dialog's <i>Issue 2 keyboard</i> option.</p>
<p><b>--joystick-1-output</b> <i>type</i> <br/> <b>--joystick-2-output</b> <i>type</i> <br/> <b>--joystick-keyboard-output</b> <i>type</i></p>
<p>Select which joystick interface to attach for the first two real joysticks and the keyboard joystick. The default is <i>0</i>, which is no output. The available options are <i>1</i> (cursor), <i>2</i> (kempston), <i>3</i> (Sinclair 1), <i>4</i> (Sinclair 2), <i>5</i> (Timex 1), <i>6</i> (Timex 2), and <i>7</i> (Fuller). Same as the Joysticks Options dialog's <i>Joystick type</i> option.</p>
<p><b>--joystick-1-fire-1</b> <i>code</i> <br/> <b>--joystick-1-fire-2</b> <i>code</i> <br/> <b>--joystick-1-fire-3</b> <i>code</i> <br/> <b>--joystick-1-fire-4</b> <i>code</i> <br/> <b>--joystick-1-fire-5</b> <i>code</i> <br/> <b>--joystick-1-fire-6</b> <i>code</i> <br/> <b>--joystick-1-fire-7</b> <i>code</i> <br/> <b>--joystick-1-fire-8</b> <i>code</i> <br/> <b>--joystick-1-fire-9</b> <i>code</i> <br/> <b>--joystick-1-fire-10</b> <i>code</i> <br/> <b>--joystick-1-fire-11</b> <i>code</i> <br/> <b>--joystick-1-fire-12</b> <i>code</i> <br/> <b>--joystick-1-fire-13</b> <i>code</i> <br/> <b>--joystick-1-fire-14</b> <i>code</i> <br/> <b>--joystick-1-fire-15</b> <i>code</i> <br/> <b>--joystick-2-fire-1</b> <i>code</i> <br/> <b>--joystick-2-fire-2</b> <i>code</i> <br/> <b>--joystick-2-fire-3</b> <i>code</i> <br/> <b>--joystick-2-fire-4</b> <i>code</i> <br/> <b>--joystick-2-fire-5</b> <i>code</i> <br/> <b>--joystick-2-fire-6</b> <i>code</i> <br/> <b>--joystick-2-fire-7</b> <i>code</i> <br/> <b>--joystick-2-fire-8</b> <i>code</i> <br/> <b>--joystick-2-fire-9</b> <i>code</i> <br/> <b>--joystick-2-fire-10</b> <i>code</i> <br/> <b>--joystick-2-fire-11</b> <i>code</i> <br/> <b>--joystick-2-fire-12</b> <i>code</i> <br/> <b>--joystick-2-fire-13</b> <i>code</i> <br/> <b>--joystick-2-fire-14</b> <i>code</i> <br/> <b>--joystick-2-fire-15</b> <i>code</i></p>
<p>Select which Fuse key code should be triggered by the applicable real joystick button press. The codes are the Fuse keyboard codes corresponding to the keys. The default value is <i>4096</i> which corresponds to the virtual joystick fire button. Same as the Joysticks Options dialog's <i>Joystick fire</i> options.</p>
<p><b>--joystick-keyboard-up</b> <i>code</i> <br/> <b>--joystick-keyboard-down</b> <i>code</i> <br/> <b>--joystick-keyboard-left</b> <i>code</i> <br/> <b>--joystick-keyboard-right</b> <i>code</i> <br/> <b>--joystick-keyboard-fire</b> <i>code</i></p>
<p>Select which Fuse key code should correspond with each direction and fire for the keyboard virtual joystick. The same as the Keyboard Joysticks Options dialog's <i>Button for UP</i>, <i>Button for DOWN</i>, <i>Button for LEFT</i>, <i>Button for RIGHT</i> and <i>Button for FIRE</i> options respectively.</p>
<p><b>--joystick-prompt</b></p>
<p>If this option is specified, then Fuse will prompt you which form of joystick emulation you wish to use when loading a snapshot. No prompt will be issued if the configuration in the snapshot matches what you are currently using. The same as the General Options dialog's <i>Snap joystick prompt</i> option.</p>
<p><b>--kempston</b></p>
<p>Emulate a Kempston joystick. Same as the General Peripherals Options dialog's <i>Kempston joystick</i> option.</p>
<p><b>--kempston-mouse</b></p>
<p>Emulate a Kempston mouse. Same as the General Peripherals Options dialog's <i>Kempston mouse</i> option.</p>
<p><b>--keyboard-arrows-shifted</b></p>
<p>Treat the keyboard arrow keys as shifted like the ZX Spectrum+ keyboard's arrow keys or as unshifted like a cursor joystick that maps to the 5, 6, 7 and 8 keys. (Enabled by default, but you can use `<b>--no-keyboard-arrows-shifted</b>' to disable). Same as the General Peripherals Options dialog's <i>Use shift with arrow keys</i> option.</p>
<p><b>--late-timings</b></p>
<p>It has been observed that some real Spectrums run such that the screen is rendered one tstate later than on other real hardware. This option specifies that Fuse should emulate such a machine. Same as the General Options dialog's <i>Late timings</i> option.</p>
<p><b>--loading-sound</b></p>
<p>Specify whether the sound made while tapes are loading should be emulated. (Enabled by default, but you can use `<b>--no-loading-sound</b>' to disable). Same as the Sound Options dialog's <i>Loading sound</i> option.</p>
<p><b>-m</b> <i>type</i> <br/> <b>--machine</b> <i>type</i></p>
<p>Specify machine type to emulate initially. The default is <i>48</i>, a 48K Spectrum. The available options are <i>16</i>, <i>48</i>, <i>48_ntsc</i>, <i>128</i>, <i>plus2</i>, <i>plus2a</i>, <i>plus3</i>, <i>2048</i>, <i>2068</i>, <i>ts2068</i>, <i>pentagon</i>, <i>pentagon512</i>, <i>pentagon1024</i>, <i>scorpion</i> and <i>se</i>.</p>
<p><b>--melodik</b></p>
<p>Emulate a Melodik AY interface for 16/48k Spectrums. Same as the Sound Peripherals Options dialog's <i>Melodik</i> option.</p>
<p><b>--mdr-len</b> <i>length</i></p>
<p>This option controls the number of blocks in a new Microdrive cartridge. Same as the Media Options dialog's <i>MDR cartridge len</i> option.</p>
<p><b>--mdr-random-len</b></p>
<p>If this option is set, Fuse will use a random Microdrive cartridge length. Same as the Media Options dialog's <i>Random length MDR cartridge</i> option.</p>
<p><b>--microdrive-file</b> <i>file</i> <br/> <b>--microdrive-2-file</b> <i>file</i> <br/> <b>--microdrive-3-file</b> <i>file</i> <br/> <b>--microdrive-4-file</b> <i>file</i> <br/> <b>--microdrive-5-file</b> <i>file</i> <br/> <b>--microdrive-6-file</b> <i>file</i> <br/> <b>--microdrive-7-file</b> <i>file</i> <br/> <b>--microdrive-8-file</b> <i>file</i></p>
<p>Specify Interface 1 Microdrive cartridge files to open.</p>
<p><b>--mouse-swap-buttons</b></p>
<p>Swap the left and right mouse buttons when emulating the Kempston mouse. The same as the General Peripherals dialog's <i>Swap mouse buttons</i> option.</p>
<p><b>--movie-compr</b> <i>level</i></p>
<p>This option sets the compression level used when creating movies. Same as the Movie Options dialog's <i>Movie compression</i> option. The available options are <i>None</i>, <i>Lossless</i>, and <i>High</i> (lossy). The default option is <i>Lossless</i>. See also the <b>MOVIE RECORDING</b> section.</p>
<p><b>--movie-start</b> <i>file</i></p>
<p>With this command line option, Fuse will start movie recording as soon as the emulator is started. See also the <b>MOVIE RECORDING</b> section.</p>
<p><b>--movie-stop-after-rzx</b></p>
<p>With this command line option, Fuse will stop movie recording when RZX playback or RZX recording ends. Same as the Movie Options dialog's <i>Stop recording after RZX ends</i> option. (Enabled by default, but you can use `<b>--no-movie-stop-after-rzx</b>' to disable). See also the <b>MOVIE RECORDING</b> section.</p>
<p><b>--multiface1</b></p>
<p>Emulate a Romantic Robot Multiface One interface. Same as the General Peripherals Options dialog's <i>Multiface One</i> option.</p>
<p><b>--multiface128</b></p>
<p>Emulate a Romantic Robot Multiface 128 interface. Same as the General Peripherals Options dialog's <i>Multiface 128</i> option.</p>
<p><b>--multiface3</b></p>
<p>Emulate a Romantic Robot Multiface 3 interface. Same as the General Peripherals Options dialog's <i>Multiface 3</i> option.</p>
<p><b>--multiface1-stealth</b></p>
<p>Set Multiface One stealth/invisible mode. Same as the General Peripherals Options dialog's <i>Stealth Multiface One</i> option.</p>
<p><b>--opus</b></p>
<p>Emulate an Opus Discovery interface. Same as the Disk Peripherals Options dialog's <i>Opus Discovery interface</i> option.</p>
<p><b>--opusdisk</b> <i>file</i></p>
<p>Insert the specified file into the emulated Opus Discovery's drive 1.</p>
<p><b>--phantom-typist-mode</b> <i>mode</i></p>
<p>Specify the keystroke sequence that the &quot;phantom typist&quot; should use when starting a program loading. The available options are <i>Auto</i>, <i>Keyword</i>, <i>Keystroke</i>, <i>Menu</i>, <i>Plus 2A</i> and <i>Plus 3</i>. The same as the Media Options dialog's <i>Phantom typist mode</i> option.</p>
<p><b>-p</b> <i>file</i> <br/> <b>--playback</b> <i>file</i></p>
<p>Specify an RZX file to begin playback from.</p>
<p><b>--plus3disk</b> <i>file</i></p>
<p>Insert the specified file into the emulated +3's A: drive; also select the +3 on startup if available.</p>
<p><b>--plus3-detect-speedlock</b></p>
<p>Specify whether the +3 drives try to detect Speedlock protected disks, and emulate `weak' sectors. If the disk image file (EDSK or UDI) contains weak sector data, than Speedlock detection is automatically omitted. See also the <b>WEAK DISK DATA</b> section. Same as the Disk Options dialog's <i>+3 Detect Speedlock</i> option.</p>
<p><b>--plusd</b></p>
<p>Emulate a +D interface. Same as the Disk Peripherals Options dialog's <i>+D interface</i> option.</p>
<p><b>--plusddisk</b> <i>file</i></p>
<p>Insert the specified file into the emulated +D's drive 1.</p>
<p><b>--printer</b></p>
<p>Specify whether the emulation should include a printer. Same as the General Peripherals Options dialog's <i>Emulate printers</i> option.</p>
<p><b>--rate</b> <i>frame</i></p>
<p>Specify the frame rate, the ratio of spectrum frame updates to real frame updates. Same as the General Options dialog's <i>Frame rate</i> option.</p>
<p><b>-r</b> <i>file</i> <br/> <b>--record</b> <i>file</i></p>
<p>Specify an RZX file to begin recording to.</p>
<p><b>--recreated-spectrum</b></p>
<p>Enable the use of a Recreated ZX Spectrum in `Layer A' (game) mode. This is a Bluetooth keyboard that can be paired to the device where Fuse is running. The same as the General Options dialog's <i>Recreated ZX Spectrum</i> option.</p>
<p><b>--rom-16</b> <i>file</i> <br/> <b>--rom-48</b> <i>file</i> <br/> <b>--rom-128-0</b> <i>file</i> <br/> <b>--rom-128-1</b> <i>file</i> <br/> <b>--rom-plus2-0</b> <i>file</i> <br/> <b>--rom-plus2-1</b> <i>file</i> <br/> <b>--rom-plus2a-0</b> <i>file</i> <br/> <b>--rom-plus2a-1</b> <i>file</i> <br/> <b>--rom-plus2a-2</b> <i>file</i> <br/> <b>--rom-plus2a-3</b> <i>file</i> <br/> <b>--rom-plus3-0</b> <i>file</i> <br/> <b>--rom-plus3-1</b> <i>file</i> <br/> <b>--rom-plus3-2</b> <i>file</i> <br/> <b>--rom-plus3-3</b> <i>file</i> <br/> <b>--rom-plus3e-0</b> <i>file</i> <br/> <b>--rom-plus3e-1</b> <i>file</i> <br/> <b>--rom-plus3e-2</b> <i>file</i> <br/> <b>--rom-plus3e-3</b> <i>file</i> <br/> <b>--rom-tc2048</b> <i>file</i> <br/> <b>--rom-tc2068-0</b> <i>file</i> <br/> <b>--rom-tc2068-1</b> <i>file</i> <br/> <b>--rom-ts2068-0</b> <i>file</i> <br/> <b>--rom-ts2068-1</b> <i>file</i> <br/> <b>--rom-pentagon-0</b> <i>file</i> <br/> <b>--rom-pentagon-1</b> <i>file</i> <br/> <b>--rom-pentagon-2</b> <i>file</i> <br/> <b>--rom-pentagon512-0</b> <i>file</i> <br/> <b>--rom-pentagon512-1</b> <i>file</i> <br/> <b>--rom-pentagon512-2</b> <i>file</i> <br/> <b>--rom-pentagon512-3</b> <i>file</i> <br/> <b>--rom-pentagon1024-0</b> <i>file</i> <br/> <b>--rom-pentagon1024-1</b> <i>file</i> <br/> <b>--rom-pentagon1024-2</b> <i>file</i> <br/> <b>--rom-pentagon1024-3</b> <i>file</i> <br/> <b>--rom-scorpion-0</b> <i>file</i> <br/> <b>--rom-scorpion-1</b> <i>file</i> <br/> <b>--rom-scorpion-2</b> <i>file</i> <br/> <b>--rom-scorpion-3</b> <i>file</i> <br/> <b>--rom-spec-se-0</b> <i>file</i> <br/> <b>--rom-spec-se-1</b> <i>file</i></p>
<p>Specify the file to be used for ROM(s) used for each machine. The options respectively refer to the 16K Spectrum (<i>48.rom</i>), 48K Spectrum (<i>48.rom</i>), the two ROMs for the 128K Spectrum (<i>128-0.rom</i> and <i>128-1.rom</i>), the two ROMs for the +2 (<i>plus2-0.rom</i> and <i>plus2-1.rom</i>), the four ROMs for the +2A (<i>plus3-0.rom</i>, <i>plus3-1.rom</i>, <i>plus3-2.rom</i> and <i>plus3-3.rom</i>), the four ROMs for the +3 (<i>plus3-0.rom</i>, <i>plus3-1.rom</i>, <i>plus3-2.rom</i> and <i>plus3-3.rom</i>), the four enhanced ROMs for the +3e (<i>plus3e-0.rom</i>, <i>plus3e-1.rom</i>, <i>plus3e-2.rom</i> and <i>plus3e-3.rom</i>), the TC2048 ROM (<i>tc2048.rom</i>), the two ROMs for the TC2068 (<i>tc2068-0.rom</i> and <i>tc2068-1.rom</i>), the two ROMs for the TS2068 (<i>tc2068-0.rom</i> and <i>tc2068-1.rom</i>), the two main ROMs and the TR-DOS ROM for the Pentagon 128K (<i>128p-0.rom</i>, <i>128p-1.rom</i> and <i>trdos.rom</i>), the two main ROMs, the TR-DOS ROM and a reset service ROM for the Pentagon 512K and 1024K (<i>128p-0.rom</i>, <i>128p-1.rom</i>, <i>trdos.rom</i> and <i>gluck.rom</i>), the four ROMs for the Scorpion 256 (<i>256s-0.rom</i>, <i>256s-1.rom</i>, <i>256s-2.rom</i> and <i>256s-3.rom</i>), and the two ROMs for the Spectrum SE (<i>se-0.rom</i> and <i>se-1.rom</i>).</p><p>The names in brackets denote the defaults. Note that not all these ROMs are supplied with Fuse — you must supply your own copies of those which are not.</p> <p><b>--rom-interface-1</b> <i>file</i> <br/> <b>--rom-beta128</b> <i>file</i> <br/> <b>--rom-plusd</b> <i>file</i> <br/> <b>--rom-didaktik80</b> <i>file</i> <br/> <b>--rom-disciple</b> <i>file</i> <br/> <b>--rom-multiface1</b> <i>file</i> <br/> <b>--rom-multiface128</b> <i>file</i> <br/> <b>--rom-multiface3</b> <i>file</i> <br/> <b>--rom-opus</b> <i>file</i> <br/> <b>--rom-sp0256</b> <i>file</i> <br/> <b>--rom-speccyboot</b> <i>file</i> <br/> <b>--rom-ttx2000s</b> <i>file</i> <br/> <b>--rom-usource</b> <i>file</i> <br/> <b>--rom-uspeech</b> <i>file</i></p>
<p>Specify the file to be used for ROM(s) used for each peripheral. The options respectively refer to the Interface 1 ROM (<i>if1-2.rom</i>), the TR-DOS ROM for Beta 128 emulation with the 48K, TC2048, 128K or +2 (<i>trdos.rom</i>), the +D ROM (<i>plusd.rom</i>), the Didaktik 80 ROM (<i>didaktik80.rom</i>), the DISCiPLE ROM (<i>disciple.rom</i>), the Multiface One ROM (<i>mf1.rom</i>), the Multiface 128 ROM (<i>mf128.rom</i>), the Multiface 3 ROM (<i>mf3.rom</i>), the Opus Discovery ROM (<i>opus.rom</i>), the SpeccyBoot ROM (<i>speccyboot-1.4.rom</i>), the SP0256 ROM (<i>sp0256-al2.rom</i>), the TTX2000S ROM (<i>ttx2000s.rom</i>), and the µSource ROM (<i>usource.rom</i>), the µSpeech ROM (<i>uspeech.rom</i>).</p><p>The names in brackets denote the defaults. Note that not all these ROMs are supplied with Fuse — you must supply your own copies of those which are not.</p> <p><b>--no-rs232-handshake</b></p>
<p>This option makes Fuse's Interface 1 emulation assume that the RS-232 line other end is live when you connect the communication channels. See also the `<b>--rs232-rx</b>' and `<b>--rs232-tx</b>' options.</p>
<p><b>--rs232-rx</b> <br/> <b>--rs232-tx</b></p>
<p>Specify the communication channels (FIFO or file) to be used for Interface 1 RS-232 emulation as RxD and TxD wire. See also the `<b>--rs232-handshake</b>' options.</p>
<p><b>--rzx-autosaves</b></p>
<p>Specify that, while recording an RZX file, Fuse should automatically add a snapshot to the recording stream every 5 seconds. (Default to on, but you can use `<b>--no-rzx-autosaves</b>' to disable). Same as the RZX Options dialog's <i>Create autosaves</i> option; see there for more details.</p>
<p><b>--sdl-fullscreen-mode</b> <i>mode</i></p>
<p>Select a screen resolution for full screen mode under the SDL UI. Available values for <i>mode</i> are listed in a table, when Fuse is called with <b>--sdl-fullscreen-mode</b> <i>list</i> command line option. This option has no effect under SDL2, which uses desktop fullscreen.</p>
<p><b>--separation</b> <i>type</i></p>
<p>Give stereo separation of the 128's AY sound channels. Same as the General Options dialog's <i>AY stereo separation</i> option. The available options are <i>None</i>, <i>ACB</i>, and <i>ABC</i>. The default option is <i>None</i>.</p>
<p><b>--simpleide</b></p>
<p>Specify whether Fuse will emulate the simple 8-bit IDE interface as used by the Spectrum +3e. Same as the Disk Peripherals Options dialog's <i>Simple 8-bit IDE</i> option.</p>
<p><b>--simpleide-masterfile</b> <i>file</i></p>
<p>Specify a HDF file to connect to the emulated Simple 8-bit IDE interface's master channel.</p>
<p><b>--simpleide-slavefile</b> <i>file</i></p>
<p>Specify a HDF file to connect to the emulated Simple 8-bit IDE interface's slave channel.</p>
<p><b>--slt</b></p>
<p>Support the SLT trap instruction. (Enabled by default, but you can use `<b>--no-slt</b>' to disable). Same as the Media Options dialog's <i>Use .slt traps</i> option.</p>
<p><b>-s</b> <i>file</i> <br/> <b>--snapshot</b> <i>file</i></p>
<p>Specify a snapshot file to load. The file can be in any snapshot format supported by <i><a href="/docs/linux/man/3-libspectrum/">libspectrum</a></i>(3).</p>
<p><b>--sound</b></p>
<p>Specify whether Fuse should produce sound. (Enabled by default, but you can use `<b>--no-sound</b>' to disable). Same as the Sound Options dialog's <i>Sound enabled</i> option.</p>
<p><b>-d</b> <i>device</i> <br/> <b>--sound-device</b> <i>device</i></p>
<p>Specify the sound output device to use and any options to give that device. If you are not using the SDL UI or using <i>libao</i> or <i>libasound (ALSA)</i> for sound output, then the <i>device</i> parameter just specifies the device to be used for sound output.</p><p>If you are using the SDL UI, the <i>device</i> parameter allows you to specify the audio driver to be used (e.g. dsp, alsa, dma, esd and arts).</p>
<p>If you are using <i>libao</i> for sound output, the <i>device</i> parameter allows you to specify the device used for sound output (either `live' to a speaker or to a file) and the parameters to be used for that device. In general, the <i>device</i> parameter has the form <i>driver[:param[=value][,param[=value][,...]]</i>. <i>driver</i> selects the libao driver to be used, either one of the `live' drivers (<i>aixs</i>, <i>alsa</i>, <i>alsa09</i>, <i>arts</i>, <i>esd</i>, <i>irix</i>, <i>macosx</i>, <i>nas</i>, <i>oss</i> or <i>sun</i>) or a file driver (<i>au</i>, <i>raw</i>, <i>wav</i> or <i>null</i>). The available parameter and value pairs for each device are:</p>
<dl> 
<dt>•</dt> 
<dd><i>aixs</i>: AIX audio system</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>dev=<i>device</i> <br/> `<i>device</i>' gives the AIX sound device.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>alsa</i>: Advanced Linux Sound Architecture version 0.5.x</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>card=<i>num</i> <br/> `<i>num</i>' gives the ALSA card number.</dd> 
<dt>•</dt> 
<dd>dev=<i>num</i> <br/> `<i>num</i>' gives the ALSA device number.</dd> 
<dt>•</dt> 
<dd>buf_size=<i>num</i> <br/> `<i>num</i>' gives the ALSA buffer size in bytes.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>alsa09</i>: Advanced Linux Sound Architecture version 0.9+</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>dev=<i>string</i> <br/> `<i>string</i>' specifies the ALSA device e.g. hw:1.2</dd> 
<dt>•</dt> 
<dd>buffer_time=<i>num</i> <br/> `<i>num</i>' gives the ALSA buffer time in microseconds.</dd> 
<dt>•</dt> 
<dd>period_time=<i>num</i> <br/> `<i>num</i>' gives the ALSA period time in microseconds.</dd> 
<dt>•</dt> 
<dd>use_mmap=<i>yes|y|true|t|1</i> <br/> specifies that libao use memory mapped transfer.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>arts</i>: aRts soundserver: no parameters.</dd> 
<dt>•</dt> 
<dd><i>esd</i>: Enlightened Sound Daemon.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>host=<i>string</i> <br/> `<i>string</i>' gives the ESD host specification.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>irix</i>: IRIX Audio Library: no parameters.</dd> 
<dt>•</dt> 
<dd><i>macosx</i>: MacOS X CoreAudio: no parameters.</dd> 
<dt>•</dt> 
<dd><i>nas</i>: Network Audio System.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>host=<i>string</i> <br/> `<i>string</i>' gives the NAS host specification.</dd> 
<dt>•</dt> 
<dd>buf_size=<i>num</i> <br/> `<i>num</i>' gives the buffer size on the server.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>oss</i>: Open Sound System.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>dsp=<i>string</i> <br/> `<i>string</i>' gives the OSS device to be used e.g. /dev/sound/dsp1</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>sun</i>: SUN audio system.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>dev=<i>string</i> <br/> `<i>string</i>' gives the audio device to be used.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>au</i>: SUN Sparc audio file: no parameters.</dd> 
<dt>•</dt> 
<dd><i>raw</i>: raw file.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>byteorder=<i>string</i> <br/> `<i>string</i>' can be any of <i>native</i> (host native byteorder), <i>big</i> (big endian) or <i>little</i> (little endian).</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>wav</i>: Microsoft audio file: no parameters.</dd> 
<dt>•</dt> 
<dd><i>null</i>: null output: no parameters.</dd> 
<dt>•</dt> 
<dd><i>debug</i>: for debugging libao.</dd>
</dl>
<p>Finally, each of the file output types (<i>au</i>, <i>raw</i> and <i>wav</i>) have an extra option `file=<i>filename</i>' where `<i>filename</i>' gives the file output will be directed to. This defaults to `<i>fuse-sound.ao</i>' if it is not specified.</p>
<p>Some examples of use:</p>
<p><b>fuse -d alsa09:dev=hw:1</b></p>
<p>causes Fuse to use ALSA 0.9+ output with the second (#1) sound card.</p>
<p><b>fuse -d raw:byteorder=little,file=enigma.raw</b></p>
<p>causes Fuse to save little endian words to `<i>enigma.raw</i>'.</p>
<p>See the `DEVICE' section of <i><a href="/docs/linux/man/1-ogg123/">ogg123</a>(1)</i> for up to date information of devices and options (except for the `file' option which is provided by Fuse itself).</p>
<p>If you are using <i>libasound</i> or <i>ALSA</i> for sound output, the <i>device</i> parameter allows you to specify the device used for sound output and some parameters to be used for that device. In general, the <i>device</i> parameter has the form <br/> <i>devstr</i> or <br/> <i>param[=value][,param[=value][,...][,devstr]</i>.</p>
<dl> 
<dt>•</dt> 
<dd><i>devstr</i>: selects the ALSA device used, it can be any complex or simple ALSA device name. e.g.: <i>default</i> or <i>hw:0</i> or <i>tee:plughw:0,'/tmp/out.raw',raw</i>. See the alsa-lib pcm api reference at <i>http://www.alsa-project.org/alsa-doc/alsa-lib/pcm.html</i> for further explanation.</dd> 
<dt>•</dt> 
<dd><i>param</i> and <i>values</i>:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>buffer=nnnn</i>: set the ALSA buffer in frames, smaller value cause smaller sound delay but may more buffer underrun (pops and clicks), larger value cause longer delay but fewer underrun. By default Fuse determine the buffer size based on the actual sound frequency.</dd>
</dl>

<p>If you use some special plugin for your pcm device (e.g.: dmix) or your card not support some needed parameter (e.g. cannot play other only 48 kHz stereo sound like some AC97 sound card) may cause Fuse unable to set the needed buffer size, appropriate sound frequency, channels and so on, therefore you cannot get optimal result or not hear the sound at all. In this case try the <i>plughw:#</i>, (where # mean your card number counted from 0) for ALSA device.</p><dl> 
<dt>•</dt> 
<dd><i>verbose</i> : if given, fuse report ALSA buffer underruns to <i>stderr</i>.</dd>
</dl> <p>Some examples of use:</p>
<p><b>fuse -d verbose,buffer=2000</b></p>
<p>causes Fuse to use the default ALSA device with 2000 frame length buffer and report ALSA buffer underruns on <i>stderr</i>.</p>
<p><b>fuse -d tee:plughw:0,'/tmp/aufwm.raw',raw</b></p>
<p>causes Fuse to use the first card and parallel save the raw audio samples into <i>/tmp/aufwm.raw</i> file. <br/>
</p>
<p>If you are using <i>PulseAudio</i> for sound output, the <i>device</i> parameter allows you to specify some parameters to be used for that soud buffer. In general, the <i>device</i> parameter has the form <br/> <i>param[=value][,param[=value][,...]</i>.</p>
<dl> 
<dt>•</dt> 
<dd><i>param</i> and <i>values</i>:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>tlength=[num]ms</i>: set target length of the PulseAudio sound buffer in milliseconds. Smaller value cause smaller sound delay but more buffer underruns (pops and clicks), larger value cause longer delay but fewer underruns. By default Fuse set the buffer size to 30ms of sound delay.</dd> 
<dt>•</dt> 
<dd><i>tlength=num</i>: set target length of the PulseAudio sound buffer in bytes. By default Fuse set the buffer size to 30ms of sound delay.</dd> 
<dt>•</dt> 
<dd><i>verbose</i> : if given, Fuse report PulseAudio buffer underruns to <i>stderr</i> and PulseAudio buffer options to <i>stdout</i>.</dd>
</dl> <p>Some examples of use:</p>
<p><b>fuse -d tlength=40ms</b></p>
<p>causes Fuse to target 40ms of sound delay instead of the default 30ms.</p>
<p><b>fuse -d verbose,tlength=2646</b></p>
<p>causes Fuse to request a sound buffer of 2646 bytes and print info to <i>stdout</i>. <br/>
</p> <p><b>--sound-force-8bit</b></p>
<p>Force the use of 8-bit sound, even if 16-bit is possible. Same as the Sound Options dialog's <i>Force 8-bit</i> option.</p>
<p><b>-f</b> <i>frequency</i> <br/> <b>--sound-freq</b> <i>frequency</i></p>
<p>Specify what frequency Fuse should use for the sound device, the default is 44.1 kHz, but some devices only support a single frequency or a limited range (e.g. 48 kHz or up to 22 kHz).</p>
<p><b>--speaker-type</b> <i>type</i></p>
<p>Select the output speaker emulation, type can be TV speaker, Beeper or Unfiltered. Same as the Sound Options dialog's <i>Speaker type</i> option.</p>
<p><b>--speccyboot</b></p>
<p>Emulate a SpeccyBoot Ethernet interface. Same as the General Peripherals Options dialog's <i>SpeccyBoot</i> option. See the SpeccyBoot web page at <i>http://patrikpersson.github.io/speccyboot/</i> for full details on the SpeccyBoot.</p>
<p><b>--speccyboot-tap</b> <i>device</i></p>
<p>Specify the TAP device to use for SpeccyBoot emulation.</p>
<p><b>--specdrum</b></p>
<p>Emulate a SpecDrum interface. Same as the Sound Peripherals Options dialog's <i>SpecDrum</i> option. See the World of Spectrum Infoseek web page at <i>http://www.worldofspectrum.org/infoseekid.cgi?id=1000062</i> for manuals, software and more.</p>
<p><b>--spectranet</b></p>
<p>Specify whether Fuse will emulate the Spectranet Ethernet interface. Same as the General Peripherals Options dialog's <i>Spectranet</i> option. See the <b>SPECTRANET EMULATION</b> section for more details.</p>
<p><b>--spectranet-disable</b></p>
<p>This option controls the state of the Spectranet automatic page-in jumper (J2). Same as the General Peripherals Options dialog's <i>Spectranet disable</i> option. See the <b>SPECTRANET EMULATION</b> section for more details.</p>
<p><b>--speed</b> <i>percentage</i></p>
<p>Specify the speed (as a percentage of real Spectrum speed) at which emulation should attempt to proceed. Same as the General Options dialog's <i>Emulation speed</i> option.</p>
<p><b>--statusbar</b></p>
<p>For the GTK and Win32 UI, enables the statusbar beneath the display. For the Xlib and SDL UI, enables the status icons showing whether the disk and tape are being accessed. Same as the General Options dialog's <i>Show statusbar</i> option.</p>
<p><b>-t</b> <i>file</i> <br/> <b>--tape</b> <i>file</i></p>
<p>Specify a virtual tape file to use. It must be in PZX, TAP or TZX format.</p>
<p><b>--teletext-addr-1</b> <i>address</i> <br/> <b>--teletext-addr-2</b> <i>address</i> <br/> <b>--teletext-addr-3</b> <i>address</i> <br/> <b>--teletext-addr-4</b> <i>address</i></p>
<p>Specify address or hostname of teletext packet servers.</p>
<p><b>--teletext-port-1</b> <i>port</i> <br/> <b>--teletext-port-2</b> <i>port</i> <br/> <b>--teletext-port-3</b> <i>port</i> <br/> <b>--teletext-port-4</b> <i>port</i></p>
<p>Specify TCP port of teletext packet servers.</p>
<p><b>--textfile</b> <i>file</i></p>
<p>Set the filename used for text output from the emulated printers. See the <b>PRINTER EMULATION</b> section below for more details.</p>
<p><b>--traps</b></p>
<p>Support traps for ROM tape loading/saving. (Enabled by default, but you can use `<b>--no-traps</b>' to disable). Same as the Media Options dialog's <i>Use tape traps</i> option.</p>
<p><b>--ttx2000s</b></p>
<p>Emulate a TTX2000S teletext adaptor. Same as the General Peripherals Options dialog's <i>TTX2000S</i> option. See the <b>TTX2000S EMULATION</b> section for more details.</p>
<p><b>--unittests</b></p>
<p>This option runs a testing framework that automatically checks portions of code, comparing actual results with expected ones. It is meant to detect broken code before a release. There is not graphical mode, the program just ends with exit code 0 if all tests are good or prints error messages to stdout and ends with exit code greater than 0 if there are failed tests.</p>
<p><b>--usource</b></p>
<p>Emulate a µSource interface. Same as the General Peripherals Options dialog's <i>µSource</i> option.</p>
<p><b>--uspeech</b></p>
<p>Emulate a µSpeech interface. Same as the Sound Peripherals Options dialog's <i>µSpeech</i> option.</p>
<p><b>-V</b> <br/> <b>--version</b></p>
<p>Show which version of Fuse is being used.</p>
<p><b>--volume-ay</b> <i>volume</i></p>
<p>Sets the relative volume of the AY-3-8912 chip from a range of 0–100%. Same as the Sound Options dialog's <i>AY volume</i> option.</p>
<p><b>--volume-beeper</b> <i>volume</i></p>
<p>Sets the relative volume of the beeper from a range of 0–100%. Same as the Sound Options dialog's <i>Beeper volume</i> option.</p>
<p><b>--volume-covox</b> <i>volume</i></p>
<p>Sets the relative volume of the Covox from a range of 0–100%. Same as the Sound Options dialog's <i>Covox volume</i> option.</p>
<p><b>--volume-specdrum</b> <i>volume</i></p>
<p>Sets the relative volume of the SpecDrum from a range of 0–100%. Same as the Sound Options dialog's <i>SpecDrum volume</i> option.</p>
<p><b>--volume-uspeech</b> <i>volume</i></p>
<p>Sets the relative volume of the µSpeech from a range of 0–100%. Same as the Sound Options dialog's <i>uSpeech volume</i> option.</p>
<p><b>--writable-roms</b></p>
<p>Allow Spectrum programs to overwrite the ROM(s). The same as the General Options dialog's <i>Allow writes to ROM</i> option.</p>
<p><b>--zxatasp</b></p>
<p>Specify whether Fuse emulate the ZXATASP interface. Same as the Disk Peripherals Options dialog's <i>ZXATASP interface</i> option.</p>
<p><b>--zxatasp-upload</b></p>
<p>Specify the state of the ZXATASP upload jumper. Same as the Disk Peripherals Options dialog's <i>ZXATASP upload</i> option.</p>
<p><b>--zxatasp-write-protect</b></p>
<p>Specify the state of the ZXATASP write protect jumper. Same as the Disk Peripherals Options dialog's <i>ZXATASP write protect</i> option.</p>
<p><b>--zxatasp-masterfile</b> <i>file</i></p>
<p>Specify a HDF file to connect to the emulated ZXATASP interface's master channel.</p>
<p><b>--zxatasp-slavefile</b> <i>file</i></p>
<p>Specify a HDF file to connect to the emulated ZXATASP interface's slave channel.</p>
<p><b>--zxcf</b></p>
<p>Specify whether Fuse emulate the ZXCF interface. Same as the Disk Peripherals Options dialog's <i>ZXCF interface</i> option.</p>
<p><b>--zxcf-upload</b></p>
<p>Specify the state of the ZXCF upload jumper. Same as the Disk Peripherals Options dialog's <i>ZXCF upload</i> option.</p>
<p><b>--zxcf-cffile</b> <i>file</i></p>
<p>Specify a HDF file to connect to the emulated ZXCF interface.</p>
<p><b>--zxmmc</b></p>
<p>Emulate the ZXMMC interface. The same as the Disk Peripherals Options dialog's <i>ZXMMC interface</i> option.</p>
<p><b>--zxmmc-file</b> <i>file</i></p>
<p>Specify an HDF image to be loaded into the ZXMMC's emulated memory card.</p>
<p><b>--zxprinter</b></p>
<p>Emulate the ZX Printer. Same as the General Peripherals Options dialog's <i>ZX Printer</i> option.</p>
<p>All long options which control on/off settings can be disabled using `<b>--no-foo</b>' (for an option `<b>--foo</b>'). For example, the opposite of `<b>--issue2</b>' is `<b>--no-issue2</b>'. These options can also be modified while the emulator is running, using the options dialogs — see the documentation for the <i>Options</i> menu in the <b>MENUS AND KEYS</b> section for details.</p> <h2>THE VARIOUS FRONT-ENDS</h2>
<p>Fuse supports various front-ends, or UIs (user interfaces). The usual one is GTK-based, but there are also SDL, Win32, Xlib and framebuffer ones.</p>
<p>The important difference to note is that GTK and Win32 versions uses `native' dialog boxes etc. (behaving like a fairly normal GUI-based program) while the others use an alternative, Fuse-specific `widget UI'. This latter front-end is easily spotted by the way it uses the main Fuse window/screen for menus and dialogs, and uses the Spectrum's own font.</p> <h2>MENUS AND KEYS</h2>
<p>Since many of the keys available are devoted to emulation of the Spectrum's keyboard, the primary way of controlling Fuse itself (rather than the emulated machine) is via the menus. There are also function key shortcuts for some menu options.</p>
<p>In the GTK and Win32 version, the menu bar is always visible at the top of the Fuse window. You can click on a menu name to pop it up. Alternatively, you can press <i>F1</i> to display a pop-up version of the menu bar, which you can then navigate with the cursor keys or mouse.</p>
<p>In the widget UI pressing <i>F1</i> is the only way to get the main menu; and unlike the GTK version, the emulator pauses while the menus are being navigated. The menus show which key to press for each menu option in brackets. Pressing <i>Esc</i> exits a menu, and pressing <i>Enter</i> exits the menu system entirely (as well as `confirming' any current dialog).</p>
<p>Here's what the menu options do, along with the function key mappings for those items which have them:</p>
<p><i>F3</i> <br/> <i>File, Open...</i></p>
<p>Open a Spectrum file. Snapshots will be loaded into memory; tape images will be inserted into the emulated tape deck, and if the <i>Auto-load media</i> option is set will being loading. Opening a disk image or a Timex dock image will cause the appropriate machine type (+3, Pentagon or TC2068) to be selected with the image inserted, and disks will automatically load if the <i>Auto-load media</i> option is set. See the <b>FILE SELECTION</b> section below for details on how to choose the file. Note that this behaviour is different from previous versions of Fuse, when this option would open only snapshots.</p>
<p><i>F2</i> <br/> <i>File, Save Snapshot...</i></p>
<p>Save a snapshot (machine state, memory contents, etc.) to file. You can select the filename to be saved to. If it has a .szx, .z80 or .sna extension, the snapshot will be saved in that format. Otherwise, it will be saved as a .szx file.</p>
<p><i>File, Recording, Record...</i></p>
<p>Start recording input to an RZX file, initialised from the current emulation state. You will be prompted for a filename to use.</p>
<p><i>File, Recording, Record from snapshot...</i></p>
<p>Start recording input to an RZX file, initialised from a snapshot. You will first be asked for the snapshot to use and then the file to save the recording to.</p>
<p><i>File, Recording, Continue recording...</i></p>
<p>Continue recording input into an existing RZX file from the last recorded state. Finalised recordings cannot be resumed. You will be prompted for the recording to continue.</p>
<p><i>Insert</i> <br/> <i>File, Recording, Insert snapshot</i></p>
<p>Inserts a snapshot of the current state into the RZX file. This can be used at a later point to roll back to the inserted state by using one of the commands below.</p>
<p><i>Delete</i> <br/> <i>File, Recording, Rollback</i></p>
<p>Rolls back the recording to the point at which the previous snapshot was inserted. Recording will continue from that point.</p>
<p><i>File, Recording, Rollback to...</i></p>
<p>Roll back the recording to any snapshot which has been inserted into the recording.</p>
<p><i>File, Recording, Play...</i></p>
<p>Playback recorded input from an RZX file. This lets you replay keypresses recorded previously. RZX files generally contain a snapshot with the Spectrum's state at the start of the recording; if the selected RZX file doesn't, you'll be prompted for a snapshot to load as well.</p>
<p><i>File, Recording, Stop</i></p>
<p>Stop any currently-recording/playing RZX file.</p>
<p><i>File, Recording, Finalise...</i></p>
<p>Compact an RZX file. Any interspersed snapshot will be removed and the recording cannot be continued. All action replays submitted to the RZX Archive should be finalised.</p>
<p><i>File, AY Logging, Record...</i></p>
<p>Start recording the bytes output via the AY-3-8912 sound chip to a PSG file. You will be prompted for a filename to save the recording to.</p>
<p><i>File, AY Logging, Stop</i></p>
<p>Stop any current AY logging.</p>
<p><i>File, Screenshot, Open SCR Screenshot...</i></p>
<p>Load an SCR screenshot (essentially just a binary dump of the Spectrum's video memory) onto the current screen. Fuse supports screenshots saved in the Timex hi-colour and hi-res modes as well as `normal' Spectrum screens, and will make a simple conversion if a hi-colour or hi-res screenshot is loaded onto a non-Timex machine.</p>
<p><i>File, Screenshot, Save Screen as SCR...</i></p>
<p>Save a copy of whatever's currently displayed on the Spectrum's screen as an SCR file. You will be prompted for a filename to save the screenshot to.</p>
<p><i>File, Screenshot, Open MLT Screenshot...</i></p>
<p>Load an MLT screenshot onto the current screen. The MLT format is similar to the SCR format but additionally supports capturing images that use techniques to display more than two colours in each Spectrum attribute square. Fuse will only load the bitmap version of an image on a Sinclair machine but on a Timex clone it can show the full colour detail captured in the image by using the hi-colour mode.</p>
<p><i>File, Screenshot, Save Screen as MLT...</i></p>
<p>Save a copy of whatever's currently displayed on the Spectrum's screen as an MLT file. You will be prompted for a filename to save the screenshot to.</p>
<p><i>File, Screenshot, Save Screen as PNG...</i></p>
<p>Save the current screen as a PNG file. You will be prompted for a filename to save the screenshot to.</p>
<p><i>File, Scalable Vector Graphics, Start capture in line mode...</i></p>
<p>Start trapping the video output functions present in ROM to copy the picture to SVG files, thus creating vectorized scalable picture; it is expected to be fully operational in BASIC only, but few machine code programs could work, if they use the ROM addresses to output text or graphics. The initial picture size is 256×176, but it is increased everytime a `scroll' happens. On every CLS a new file will be created, with an increasing sequence number. CIRCLEs will be described as a sequence of lines, so the original `imprecisions' will be still visible. The text output will be fully understood and decoded: normal ASCII characters will be converted into COURIER scalable fonts, UDG graphics into dot matrix areas, GRAPHICS blocky characters into small squares. A slightly transparent output permits to show a bit of the overlapped text and graphics elements. Lower portion of the screen (normally bound to stream #0 and #1) won't be captured.</p>
<p><i>File, Scalable Vector Graphics, Start capture in dot mode...</i></p>
<p>As above, but line capture is disabled. A line will be rendered as a sequence of dots.</p>
<p><i>File, Scalable Vector Graphics, Stop capture</i></p>
<p>Stop the SVG capture function.</p>
<p><i>File, Movie, Record...</i></p>
<p>Fuse can record movie (video and audio) into a file with special format which can be converted later to a common video file format with the <i>fmfconv</i>(1) utility. You will be prompted for a filename to save video. Please see <b>MOVIE RECORDING</b> section.</p>
<p><i>File, Movie, Record from RZX...</i></p>
<p>Start movie recording and RZX playback at the same time. You will be prompted for a filename to play from and a filename to save video.</p>
<p><i>File, Movie, Pause</i></p>
<p>Pause movie recording which is currently in progress.</p>
<p><i>File, Movie, Continue</i></p>
<p>Resume movie recording which has been previously paused.</p>
<p><i>File, Movie, Stop</i></p>
<p>Stop movie recording which is currently in progress.</p>
<p><i>File, Load Binary Data...</i></p>
<p>Load binary data from a file into the Spectrum's memory. After selecting the file to load data from, you can choose where to load the data and how much data to load.</p>
<p><i>File, Save Binary Data...</i></p>
<p>Save an arbitrary chunk of the Spectrum's memory to a file. Select the file you wish to save to, followed by the location and length of data you wish to save.</p>
<p><i>F10</i> <br/> <i>File, Exit</i></p>
<p>Exit the emulator. A confirmation dialog will appear checking you actually want to do this.</p>
<p><i>F4</i> <br/> <i>Options, General...</i></p>
<p>Display the General Options dialog, letting you configure Fuse. (With the widget UI, the keys shown in brackets toggle the options, <i>Enter</i> confirms any changes, and <i>Esc</i> aborts). Note that any changed settings only apply to the currently-running Fuse.</p><p>The options available are:</p>
<p><i>Emulation speed</i></p>
<p>Set how fast Fuse will attempt to emulate the Spectrum, as a percentage of the speed at which the real machine runs. If your machine isn't fast enough to keep up with the requested speed, Fuse will just run as fast as it can. Note that if the emulation speed is faster than 500%, no sound output will be produced.</p>
<p><i>Frame rate</i></p>
<p>Specify the frame rate, the ratio of spectrum frame updates to real frame updates. This is useful if your machine is having trouble keeping up with the spectrum screen updates.</p>
<p><i>Issue 2 keyboard</i></p>
<p>Early versions of the Spectrum used a different value for unused bits on the keyboard input ports, and a few games depended on the old value of these bits. Enabling this option switches to the old value, to let you run them.</p>
<p><i>Recreated ZX Spectrum</i></p>
<p>Enable the use of a Recreated ZX Spectrum in `Layer A' (game) mode. This is a Bluetooth keyboard that can be paired to the device where Fuse is running.</p>
<p><i>Use shift with arrow keys</i></p>
<p>Treat the keyboard arrow keys as shifted like the ZX Spectrum+ keyboard's arrow keys or as unshifted like a cursor joystick that maps to the 5, 6, 7 and 8 keys.</p>
<p><i>Allow writes to ROM</i></p>
<p>If this option is selected, Fuse will happily allow programs to overwrite what would normally be ROM. This probably isn't very useful in most circumstances, especially as the 48K ROM overwrites parts of itself.</p>
<p><i>Late timings</i></p>
<p>If selected, Fuse will cause all screen-related timings (for example, when the screen is rendered and when memory contention occurs) to be one tstate later than “normal”, an effect which is present on some real hardware.</p>
<p><i>Z80 is CMOS</i></p>
<p>If selected, Fuse will emulate a CMOS Z80, as opposed to an NMOS Z80. The undocumented `OUT (C),0' instruction will be replaced with `OUT (C),255' and emulation of a minor timing bug in the NMOS Z80's `LD A,I' and `LD A,R' instructions will be disabled.</p>
<p><i>RS-232 handshake</i></p>
<p>If you turn this option off, Fuse assumes the RS-232 line other end is live when you connect the communication channels. See also the `<b>--rs232-rx</b>' and `<b>--rs232-tx</b>' options.</p>
<p><i>Black and white TV</i></p>
<p>This option allows you to choose whether to simulate a colour or black and white television. This is effective only under the GTK, Win32, Xlib and SDL user interfaces: the others will always simulate a colour TV.</p>
<p><i>Show statusbar</i></p>
<p>For the GTK and Win32 UI, enables the statusbar beneath the display. For the SDL UI, enables the status icons showing whether the disk and tape are being accessed. This option has no effect for the other user interfaces.</p>
<p><i>Snap joystick prompt</i></p>
<p>If set, Fuse will prompt you which physical joystick or keyboard you want to connect to the joystick interface enabled in the snapshot unless it already matches your current configuration.</p>
<p><i>Confirm actions</i></p>
<p>Specify whether `dangerous' actions (those which could cause data loss, for example resetting the Spectrum) require confirmation before occurring.</p>
<p><i>Auto-save settings</i></p>
<p>If this option is selected, Fuse will automatically write its currently selected options to its configuration file on exit (either in xml format if <i>libxml2</i> was available when Fuse was compiled or plain text). If this option is off, you'll have to manually use <i>Options, Save</i> afterwards to ensure that this setting gets written to Fuse's configuration file. Note that if you turn this option on, loading a snapshot could enable peripherals that would be written permanently to the configuration file.</p> <p><i>Options, Media...</i></p>
<p>Display the Media Options dialog, letting you configure Fuse's tape and Microdrive options. (With the widget UI, the keys shown in brackets toggle the options, <i>Enter</i> confirms any changes, and <i>Esc</i> aborts). Note that any changed settings only apply to the currently-running Fuse.</p><p><i>Auto-load media</i></p>
<p>On many occasions when you open a tape or disk file, it's because it's got a program in you want to load and run. If this option is selected, this will automatically happen for you when you open one of these files using the <i>File, Open...</i> menu option — you must then use the <i>Media</i> menu to use tapes or disks for saving data to, or for loading data into an already running program.</p>
<p><i>Detect loaders</i></p>
<p>If this option is enabled, Fuse will attempt to detect when a loading routine is in progress, and then automatically start the virtual tape to load the program in. This is done by using a heuristic to identify a loading routine, so is by no means infallible, but works in most cases.</p>
<p><i>Phantom typist mode</i></p>
<p>Specify the keystroke sequence that the &quot;phantom typist&quot; should use when starting a program loading. Available options are</p>
<p><i>Auto</i></p>
<p><i>Keyword</i></p>
<p><i>Keystroke</i></p>
<p><i>Menu</i></p>
<p><i>Plus 2A</i></p>
<p><i>Plus 3</i></p> <p>The first four of these correspond to automatic detection based on machine model, keyword based entry, keystroke based entry, and selection from a 128K style menu. <i>Plus 2A</i> and <i>Plus 3</i> also correspond to selection from a 128K style menu, but have special handling for games which need to be loaded with `LOAD &quot;&quot;CODE'. The most likely use for this option will be use <i>Keystroke</i> if you have changed the default 48K ROM for one with keystroke entry.</p> <p><i>Fastloading</i></p>
<p>If this option is enabled, then Fuse will run at the fastest possible speed when the virtual tape is playing, thus dramatically reducing the time it takes to load programs. You may wish to disable this option if you wish to stop the tape at a specific point.</p>
<p><i>Use tape traps</i></p>
<p>Ordinarily, Fuse intercepts calls to the ROM tape-loading routine in order to load from tape files more quickly when possible. But this can (rarely) interfere with TZX loading; disabling this option avoids the problem at the cost of slower (i.e. always real-time) tape-loading. When tape-loading traps are disabled, you need to start tape playback manually, by pressing <i>F8</i> or choosing the <i>Media, Tape, Play</i> menu item. Fuse also uses tape traps to intercept the tape-saving routine in the ROM to save tape files quickly, tapes can also be saved using the <i>Media, Tape, Record Start</i> menu item.</p>
<p><i>Accelerate loaders</i></p>
<p>If this option is enabled, then Fuse will attempt to accelerate tape loaders by “short circuiting” the loading loop. This will in general speed up loading, but may cause some loaders to fail.</p>
<p><i>Use .slt traps</i></p>
<p>The multi-load aspect of SLT files requires a trap instruction to be supported. This instruction is not generally used except for this trap, but since it's not inconceivable that a program could be wanting to use the real instruction instead, you can choose whether to support the trap or not.</p>
<p><i>MDR cartridge len</i></p>
<p>This option controls the number of blocks in a new Microdrive cartridge. If the value smaller than 10 or greater than 254 Fuse assumes 10 or 254. Average real capacity is around 180 blocks (90 Kb).</p>
<p><i>Random length MDR cartridge</i></p>
<p>If this option is enabled, Fuse will use a random Microdrive cartridge length (around 180 blocks) instead of the length specified in the <i>MDR cartridge len</i> option.</p> <p><i>Options, Sound...</i></p>
<p>Display the Sound Options dialog, letting you configure Fuse's sound output. (With the widget UI, the keys shown in brackets toggle the options, <i>Enter</i> confirms any changes, and <i>Esc</i> aborts). Note that any changed settings only apply to the currently-running Fuse.</p><p><i>Sound enabled</i></p>
<p>Specify whether sound output should be enabled at all. When this option is disabled, Fuse will not make any sound.</p>
<p><i>Loading sound</i></p>
<p>Normally, Fuse emulates tape-loading noise when loading from PZXs, TAPs or TZXs in real-time, albeit at a deliberately lower volume than on a real Spectrum. You can disable this option to eliminate the loading noise entirely.</p>
<p><i>AY stereo separation</i></p>
<p>By default, the sound output is mono, since this is all you got from an unmodified Spectrum. But enabling this option gives you so-called ACB stereo (for sound from the 128 and other clone's AY-3-8912 sound chip).</p>
<p><i>Force 8-bit</i></p>
<p>Force the use of 8-bit sound even if 16-bit (the default) is available. Note that (when the option is enabled) if 8-bit sound isn't available then there will be no sound at all, so it's best not to use this option unless you have a specific need for it.</p>
<p><i>Speaker type</i></p>
<p>This option allows the emulation of the sound output system to be modified. Different choices of speaker limit the bass and treble response that can be produced from the machine. Choose between a “TV” type speaker and a small “Beeper” type speaker that significantly limits bass and treble response. Choose “Unfiltered” to get unmodified (but less accurate) sound output.</p>
<p><i>AY volume</i></p>
<p>Sets the relative volume of the AY-3-8912 chip from a range of 0–100%.</p>
<p><i>Beeper volume</i></p>
<p>Sets the relative volume of the beeper from a range of 0–100%.</p>
<p><i>Covox volume</i></p>
<p>Sets the relative volume of the Covox from a range of 0–100%.</p>
<p><i>SpecDrum volume</i></p>
<p>Sets the relative volume of the SpecDrum from a range of 0–100%.</p>
<p><i>uSpeech volume</i></p>
<p>Sets the relative volume of the µSpeech from a range of 0–100%.</p> <p><i>Options, Peripherals, General...</i></p>
<p>Display the General Peripherals Options dialog, letting you configure the peripherals which Fuse will consider to be attached to the emulated machine. (With the widget UI, the keys shown in brackets toggle the options, <i>Enter</i> confirms any changes, and <i>Esc</i> aborts). Note that any changed settings only apply to the currently-running Fuse. Also note that any changes that enable and disable peripherals may result in a hard reset of the emulated machine.</p><p><i>Kempston joystick</i></p>
<p>If this option is selected, Fuse will emulate a Kempston joystick interface (probably the most widely supported type on the Spectrum). Note that this option is basically equivalent to plugging the interface itself into a Spectrum, not to connecting a joystick; this affects how the Spectrum responds to a read of input port 31. To use a Kempston joystick in a game, this option must be enabled, and you must also select a Kempston joystick the <i>Options, Joysticks</i> menu.</p>
<p><i>Kempston mouse</i></p>
<p>If this option is selected, Fuse will emulate a Kempston mouse interface.</p><p>With the SDL and SDL2 UIs, middle click (or middle button release) on the Spectrum display toggles mouse grab when the Kempston mouse is enabled. When grabbed, SDL2 uses relative mouse mode so motion is no longer limited by the host pointer reaching the edge of the screen.</p>
<p>If you're using Fuse full-screen, your mouse is automatically used as if attached to the Kempston interface. Otherwise, you'll need to click on the Spectrum display in order to tell Fuse to grab the pointer (and make it invisible); to tell Fuse to release it, click the middle button (or wheel) or press Escape.</p>
<p>With the framebuffer UI, Fuse prefers to use GPM; if this is not available, it will fall back to built-in PS/2 mouse support. In this mode, it tries <i>/dev/input/mice</i>, <i>/dev/mouse</i> then <i>/dev/psaux</i>, stopping when it successfully opens one. The first of these is preferred since (at least on Linux, with a 2.6-series kernel) any type of mouse can be used and any connected mouse may be used.</p> <p><i>Swap mouse buttons</i></p>
<p>If this option is enabled, the left and right mouse buttons will be swapped when emulating a Kempston mouse.</p>
<p><i>Interface 1</i></p>
<p>If this option is selected, Fuse will emulate the simple Sinclair Interface 1, and allow Microdrive cartridges to be connected and disconnected via the <i>Media, Interface 1, Microdrive</i> menus. It also enables support for the Interface 1 RS-232 interface.</p>
<p><i>Interface 2</i></p>
<p>If this option is selected, Fuse will emulate a cartridge port as found on the Interface 2. Cartridges can then be inserted and removed via the <i>Media, Cartridge, Interface 2</i> menu. Note that the Pentagon, Scorpion, Interface 2, ZXATASP and ZXCF all use the same hardware mechanism for accessing some of their extended features, so only one of these should be selected at once or unpredictable behaviour will occur.</p>
<p><i>Multiface One</i></p>
<p>If this option is selected, Fuse will emulate the Romantic Robot Multiface One. Available for 16K, 48K and Timex TC2048 machines.</p>
<p><i>Multiface 128</i></p>
<p>If this option is selected, Fuse will emulate the Romantic Robot Multiface 128. Available for 16K, 48K, Timex TC2048, 128K, +2 and SE machines.</p>
<p><i>Multiface 3</i></p>
<p>If this option is selected, Fuse will emulate the Romantic Robot Multiface 3. Available for +2A, +3 and +3e machines.</p>
<p><i>Stealth Multiface One</i></p>
<p>This option controls the `invisible' or `stealth' mode of Multiface One, as the physical switch on the side of the interface.</p>
<p><i>Emulate printers</i></p>
<p>If this option is selected, Fuse will emulate a printer. See the <b>PRINTER EMULATION</b> section for more details.</p>
<p><i>ZX Printer</i></p>
<p>If this option is selected, Fuse will emulate the ZX Printer. See the <b>PRINTER EMULATION</b> section for more details.</p>
<p><i>SpeccyBoot interface</i></p>
<p>If this option is selected, Fuse will emulate a SpeccyBoot interface which allows booting a ZX Spectrum over an Ethernet network. See the SpeccyBoot web page at <i>http://patrikpersson.github.io/speccyboot/</i> for more details.</p>
<p><i>Spectranet</i></p>
<p>If this option is selected, Fuse will emulate the Spectranet interface, which provides an Ethernet interface for the Spectrum. See the <b>SPECTRANET EMULATION</b> section for more details.</p>
<p><i>Spectranet disable</i></p>
<p>This option controls the state of the Spectranet automatic page-in jumper (J2). See the <b>SPECTRANET EMULATION</b> section for more details.</p>
<p><i>TTX2000S</i></p>
<p>If this option is selected, Fuse will emulate the OEL/Volex TTX2000S teletext adaptor. Available for the 16K and 48K machines. See the <b>TTX2000S EMULATION</b> section for more details.</p>
<p><i>µSource</i></p>
<p>If this option is selected, Fuse will emulate a Currah µSource interface. See the World of Spectrum Infoseek web page at <i>http://www.worldofspectrum.org/infoseekid.cgi?id=1000080</i> for the manual.</p> <p><i>Options, Peripherals, Sound...</i></p>
<p>Display the Sound Peripherals Options dialog, letting you configure the sound interface peripherals which Fuse will consider to be attached to the emulated machine. (With the widget UI, the keys shown in brackets toggle the options, <i>Enter</i> confirms any changes, and <i>Esc</i> aborts). Note that any changed settings only apply to the currently-running Fuse. Also note that any changes that enable and disable peripherals may result in a hard reset of the emulated machine.</p><p><i>Covox interface</i></p>
<p>If this option is selected, Fuse will emulate a Covox digital sound interface. This emulation is only available for the Pentagon, Pentagon 512k, Pentagon 1024k and Scorpion machines. The Pentagon variants use port 0xfb and the Scorpion version uses port 0xdd.</p>
<p><i>Fuller Box</i></p>
<p>If this option is selected, Fuse will emulate a Fuller Box AY sound and joystick interface. This emulation is only available for the 16k, 48k and TC2048 machines.</p>
<p><i>Melodik</i></p>
<p>If this option is selected, Fuse will emulate a Melodik AY sound interface. These interfaces and many similar ones were produced to make the 48K Spectrum compatible with the same AY music as the 128K Spectrum. This emulation is only available for the 16k, 48k and TC2048 machines.</p>
<p><i>SpecDrum interface</i></p>
<p>If this option is selected, Fuse will emulate a Cheetah SpecDrum sound interface. See the World of Spectrum Infoseek web page at <i>http://www.worldofspectrum.org/infoseekid.cgi?id=1000062</i> for manuals, software and more. This emulation is only available for the 48k, 128k and TC2048 machines.</p>
<p><i>µSpeech</i></p>
<p>If this option is selected, Fuse will emulate a Currah µSpeech interface. See the World of Spectrum Infoseek web page at <i>http://www.worldofspectrum.org/infoseekid.cgi?id=1000081</i> for the manual, software and more.</p> <p><i>Options, Peripherals, Disk...</i></p>
<p>Display the Disk Peripherals Options dialog, letting you configure the disk interface peripherals which Fuse will consider to be attached to the emulated machine. (With the widget UI, the keys shown in brackets toggle the options, <i>Enter</i> confirms any changes, and <i>Esc</i> aborts). Note that any changed settings only apply to the currently-running Fuse. Also note that any changes that enable and disable peripherals may result in a hard reset of the emulated machine.</p><p><i>Simple 8-bit IDE</i></p>
<p>If this option is selected, Fuse will emulate the simple 8-bit IDE interface as used by the Spectrum +3e, and allow hard disks to be connected and disconnected via the <i>Media, IDE, Simple 8-bit</i> menu.</p>
<p><i>ZXATASP interface</i></p>
<p>If this option is selected, Fuse will emulate the ZXATASP interface, which provides both additional RAM and an IDE interface. See the <b>ZXATASP AND ZXCF</b> section for more details.</p>
<p><i>ZXATASP upload</i></p>
<p>This option controls the state of the ZXATASP upload jumper. See the <b>ZXATASP AND ZXCF</b> section for more details.</p>
<p><i>ZXATASP write protect</i></p>
<p>This option controls the state of the ZXATASP write protect jumper. See the <b>ZXATASP AND ZXCF</b> section for more details.</p>
<p><i>ZXCF interface</i></p>
<p>If this option is selected, Fuse will emulate the ZXCF interface, which provides both additional RAM and a CompactFlash interface. See the <b>ZXATASP AND ZXCF</b> section for more details.</p>
<p><i>ZXCF upload</i></p>
<p>This option controls the state of the ZXCF upload jumper. See the <b>ZXATASP AND ZXCF</b> section for more details.</p>
<p><i>ZXMMC interface</i></p>
<p>If this option is selected, Fuse will emulate the ZXMMC interface. Available for +2A, +3 and +3e machines.</p>
<p><i>DivIDE interface</i></p>
<p>If this option is selected, Fuse will emulate the DivIDE interface. See the <b>DIVIDE</b> section for more details.</p>
<p><i>DivIDE write protect</i></p>
<p>This option controls the state of the DivIDE write protection jumper. See the <b>DIVIDE</b> section for more details.</p>
<p><i>DivMMC interface</i></p>
<p>If this option is selected, Fuse will emulate the DivMMC interface. See the <b>DIVMMC</b> section for more details.</p>
<p><i>DivMMC write protect</i></p>
<p>This option controls the state of the DivMMC write protection jumper that prevents flashing the EEPROM chip. See the <b>DIVMMC</b> section for more details.</p>
<p><i>+D interface</i></p>
<p>If this option is selected, Fuse will emulate the +D interface. See the <b>+D EMULATION</b> section for more details.</p>
<p><i>Didaktik 80 interface</i></p>
<p>If this option is selected, Fuse will emulate the Didaktik 80 (or Didaktik 40) interface. See the <b>DIDAKTIK 80 EMULATION</b> section for more details.</p>
<p><i>DISCiPLE interface</i></p>
<p>If this option is selected, Fuse will emulate the DISCiPLE interface. See the <b>DISCIPLE EMULATION</b> section for more details.</p>
<p><i>Beta 128 interface</i></p>
<p>If this option is selected, Fuse will emulate the Beta 128 interface. See the <b>BETA 128 EMULATION</b> section for more details. Beta 128 emulation is enabled for the Pentagon and Scorpion machines regardless of this option.</p>
<p><i>Beta 128 auto-boot in 48K machines</i></p>
<p>If this option is selected, then when a Beta 128 interface is used in 48K or TC2048 emulation, the machine will boot directly into the TR-DOS system.</p>
<p><i>Opus Discovery interface</i></p>
<p>If this option is selected, Fuse will emulate the Opus Discovery interface. See the <b>OPUS DISCOVERY EMULATION</b> section for more details.</p> <p><i>Options, RZX...</i></p>
<p>Display the RZX Options dialog, letting you configure how Fuse's deals with RZX input recordings. (With the widget UI, the keys shown in brackets toggle the options, <i>Enter</i> confirms any changes, and <i>Esc</i> aborts). Note that any changed settings only apply to the currently-running Fuse.</p><p><i>Create autosaves</i></p>
<p>If this option is selected, Fuse will add a snapshot into the recording stream every 5 seconds while creating an RZX file, thus enabling the rollback facilities to be used without having to explicitly add snapshots into the stream. Older snapshots will be pruned from the stream to keep the file size and number of snapshots down: each snapshot up to 15 seconds will be kept, then one snapshot every 15 seconds until one minute, then one snapshot every minute until 5 minutes, and then one snapshot every 5 minutes. Note that this “pruning” applies only to automatically inserted snapshots: snapshots manually inserted into the stream will never be pruned.</p>
<p><i>Compress RZX data</i></p>
<p>If this option is selected, and <i>zlib</i> was available when Fuse was compiled, any RZX files written by Fuse will be compressed. This is generally a good thing as it makes the files significantly smaller, and you probably want to turn it off only if you're debugging the RZX files or there's some other program which doesn't support compressed RZX files.</p>
<p><i>Competition mode</i></p>
<p>Any input recordings which are started when this option is selected will be made in `competition mode'. In essence, this means that Fuse will act just like a real Spectrum would: you can't load snapshots, pause the emulation in any way, change the speed or anything that you couldn't do on the real machine. If any of these things are attempted, or if the emulated Fuse is running more than 5% faster or slower than normal Spectrum speed, then the recording will immediately be stopped.</p><p>If <i>libgcrypt</i> was available when Fuse was compiled, then recordings made with competition mode active will be digitally signed, in theory to `certify' that it was made with the above restrictions in place. <b>However, this procedure is not secure (and cannot be made so), so</b> <b>the presence of any signature on an RZX file should not be taken as</b> <b>providing proof that it was made with competition mode active.</b> This feature is included in Fuse solely as it was one of the requirements for Fuse to be used in an on-line tournament.</p> <p><i>Competition code</i></p>
<p>The numeric code entered here will be written into any RZX files made in competition mode. This is another feature for on-line tournaments which can be used to `prove' that the recording was made after a specific code was released. If you're not playing in such a tournament, you can safely ignore this option.</p>
<p><i>Always embed snapshot</i></p>
<p>Specify whether a snapshot should be embedded in an RZX file when recording is started from an existing snapshot.</p> <p><i>Options, Movie...</i></p>
<p>Display the Movie Options dialog, letting you configure how Fuse's deals with movie recordings.</p><p><i>Movie compression</i></p>
<p>This option set the compression level to None, Lossless or High. (See the <b>MOVIE RECORDING</b> section for more information).</p>
<p><i>Stop recording after RZX ends</i></p>
<p>If this option is selected, Fuse will stop any movie recording after an RZX playback is finished.</p> <p><i>Options, Joysticks</i></p>
<p>Fuse can emulate many of the common types of joystick which were available for the Spectrum. The input for these emulated joysticks can be taken from real joysticks attached to the emulating machine (configured via the <i>Options, Joysticks, Joystick 1...</i> and <i>Options, Joysticks, Joystick 2...</i> options), or from the <i>q</i>, <i>a</i>, <i>o</i>, <i>p</i>, and <i>Space</i> keys on the emulating machines keyboard, configured via the <i>Options, Joysticks, Keyboard...</i> option. Note that when using the keyboard to emulate a joystick, the <i>q</i>, <i>a</i>, <i>o</i>, <i>p</i>, and <i>Space</i> keys will not have their normal effect (to avoid problems with games which do things like use <i>p</i> for pause when using a joystick).</p><p>Each of the joysticks (including the `fake' keyboard joystick) can be configured to emulate any one of the following joystick types:</p> <p><i>None</i></p>
<p>No joystick: any input will simply be ignored.</p>
<p><i>Cursor</i></p>
<p>A cursor joystick, equivalent to pressing <i>5</i> (left), <i>6</i> (down), <i>7</i> (up), <i>8</i> (right), and <i>0</i> (fire).</p>
<p><i>Kempston</i></p>
<p>A Kempston joystick, read from input port 31. Note that the <i>Options, Peripherals, General, Kempston interface</i> option must also be set for the input to be recognised.</p>
<p><i>Sinclair 1</i> <br/> <i>Sinclair 2</i></p>
<p>The `left' and `right' Sinclair joysticks, equivalent to pressing <i>1</i> (left), <i>2</i> (right), <i>3</i> (down), <i>4</i> (up), and <i>5</i> (fire), or <i>6</i> (left), <i>7</i> (right), <i>8</i> (down), <i>9</i> (up), and <i>0</i> (fire) respectively.</p>
<p><i>Timex 1</i> <br/> <i>Timex 2</i></p>
<p>The `left' and `right' joysticks as attached to the Timex 2068 variant's built-in joystick interface.</p> <p>For the real joysticks, it is also possible to configure what effect each button on the joystick will have: this can be <i>Joystick Fire</i>, equivalent to pressing the emulated joystick's fire button, <i>Nothing</i>, meaning to have no effect, or any Spectrum key, meaning that pressing that button will be equivalent to pressing that Spectrum key.</p> <p><i>Options, Select ROMs, Machine ROMs</i></p>
<p>An individual dialog is available for each Spectrum variant emulated by Fuse which allows selection of the ROM(s) used by that machine. Simply select the ROM you wish to use, and then reset the Spectrum for the change to take effect.</p>
<p><i>Options, Select ROMs, Peripheral ROMs</i></p>
<p>The same as the Machine ROMs menu, but an individual dialog is available for peripherals that need a ROM. Simply select the ROM you wish to use, and then reset the Spectrum for the change to take effect.</p>
<p><i>Options, Filter...</i></p>
<p>Select the graphics filter currently in use. See the <b>GRAPHICS FILTERS</b> section for more details.</p>
<p><i>F11</i> <br/> <i>Options, Full Screen</i></p>
<p>Switch Fuse between full screen and windowed mode. This menu is only available under the GTK and SDL UIs.</p>
<p><i>Options, Disk Options...</i></p>
<p>When emulating disk drives, Fuse allows the specification of the physical drive units attached to the emulated interface. Each drive can be set to be one of the following types:</p>
<p><i>Disabled</i></p>
<p><i>Single-sided 40 track</i></p>
<p><i>Double-sided 40 track</i></p>
<p><i>Single-sided 80 track</i></p>
<p><i>Double-sided 80 track</i></p> <p>The <i>Disabled</i> option is not supported for Drive 1 or Drive A of any interface.</p>
<p>The available options that can be set are:</p>
<p><i>+3 Drive A</i></p>
<p>Defaults to a single-sided 40 track drive.</p>
<p><i>+3 Drive B</i></p>
<p>Defaults to a double-sided 80 track drive.</p>
<p><i>+3 Detect Speedlock</i></p>
<p>Specify whether the +3 drives try to detect Speedlock protected disks, and emulate `weak' sectors. If the disk image file (EDSK or UDI) contains weak sector data, than Speedlock detection is automatically omitted. See also the <b>WEAK DISK DATA</b> section.</p>
<p><i>Beta 128 Drive A</i></p>
<p>Defaults to a double-sided 80 track drive.</p>
<p><i>Beta 128 Drive B</i></p>
<p>Defaults to a double-sided 80 track drive.</p>
<p><i>Beta 128 Drive C</i></p>
<p>Defaults to a double-sided 80 track drive.</p>
<p><i>Beta 128 Drive D</i></p>
<p>Defaults to a double-sided 80 track drive.</p>
<p><i>+D Drive 1</i></p>
<p>Defaults to a double-sided 80 track drive.</p>
<p><i>+D Drive 2</i></p>
<p>Defaults to a double-sided 80 track drive.</p>
<p><i>Didaktik 80 Drive A</i></p>
<p>Defaults to a double-sided 80 track drive.</p>
<p><i>Didaktik 80 Drive B</i></p>
<p>Defaults to a double-sided 80 track drive.</p>
<p><i>DISCiPLE Drive 1</i></p>
<p>Defaults to a double-sided 80 track drive.</p>
<p><i>DISCiPLE Drive 2</i></p>
<p>Defaults to a double-sided 80 track drive.</p>
<p><i>Opus Drive 1</i></p>
<p>Defaults to a single-sided 40 track drive.</p>
<p><i>Opus Drive 2</i></p>
<p>Defaults to a single-sided 40 track drive.</p>
<p><i>Try merge 'B' side of disks</i></p>
<p>This option prompts the user to confirm whether Fuse should try to merge the `B' side of a disk image from a separate file when opening a new single-sided disk image.</p>
<p><i>Confirm merge disk sides</i></p>
<p>Select whether Fuse should try to merge a separate file for the `B' side of a disk image separate file when opening a new disk image. Most double sided disk images are dumped as two single sided disk images e.g. `Golden Axe - Side A.dsk' and `Golden Axe - Side B.dsk'. So, if we want to play Golden Axe, first we have to insert the first disk image and when the game asks to insert side B, we have to find and open the second disk image, instead of just `flip'-ing the disk inside the drive. If enabled, Fuse will try to open the second image too and create a double sided disk image (merging the two one sided disk images) and insert this merged virtual disk into the disk drive. The function detects whether the file is one side of a double-sided image if the filename matches a pattern like [Ss]ide[ _][abAB12][ _.] in the file name of a disk that is being opened. If found, Fuse will try to open the other side of the disk too substituting the appropriate characters in the filename e.g. 1→2, a→b, A→B. If successful then it will merge the two images and now we have a double sided disk in drive. This means that if we open `Golden Axe - Side A.dsk', then Fuse will try to open `Golden Axe - Side B.dsk' too. Now, we can just `flip' the disk if Golden Axe asks for `Side B'. The available options are <i>Never</i>, <i>With single-sided drives</i> and <i>Always</i>.</p> <p><i>Options, Save</i></p>
<p>This will cause Fuse's current options to be written to a configuration file in your home directory, from which they will be picked up again when Fuse is restarted. The best way to update this file is by using this option, but it's a simple XML file if <i>libxml2</i> was available when Fuse was compiled (otherwise, plain text), and shouldn't be too hard to edit by hand if you really want to. See the <b>FILES</b> section for more details about location of this file.</p>
<p><i>Pause</i> <br/> <i>Machine, Pause</i></p>
<p>Pause or unpause emulation. This option is available only under the GTK and Win32 UIs; to pause the other user interfaces, simply press F1 to bring up the main menu.</p>
<p><i>F5</i> <br/> <i>Machine, Reset</i></p>
<p>Reset the emulated Spectrum.</p>
<p><i>Machine, Hard reset</i></p>
<p>Reset the emulated Spectrum. A hard reset is equivalent to turning the Spectrum's power off, and then turning it back on.</p>
<p><i>F9</i> <br/> <i>Machine, Select...</i></p>
<p>Choose a type of Spectrum to emulate. An brief overview of the Sinclair, Amstrad and Timex can be found at <i>http://www.nvg.ntnu.no/sinclair/computers/zxspectrum/zxspectrum.htm</i> while more technical information can be found at <i>http://www.worldofspectrum.org/faq/reference/reference.htm</i>, and <i>http://www.worldofspectrum.org/faq/reference/tmxreference.htm</i>.</p><p><i>Spectrum 16K</i> <br/> <i>Spectrum 48K</i></p>
<p>The original machines as released by Sinclair in 1982 with 16 or 48K of RAM respectively.</p>
<p><i>Spectrum 48K (NTSC)</i></p>
<p>The NTSC 48K machine released in limited numbers in parts of South America.</p>
<p><i>Spectrum 128K</i></p>
<p>The 128K machine as released by Sinclair in 1985 (Spain) or 1986 (UK).</p>
<p><i>Spectrum +2</i></p>
<p>The first machine released by Amstrad, in 1986. From an emulation point of view, the +2 is virtually identical to the 128K.</p>
<p><i>Spectrum +2A</i> <br/> <i>Spectrum +3</i></p>
<p>The two machines released by Amstrad in 1988. Technically very similar to each other, except that the +3 features a 3″ disk drive while the +2A does not.</p>
<p><i>Spectrum +3e</i></p>
<p>A +3 with modified ROMs allowing access to IDE hard disks via the simple 8-bit interface, as activated from the <i>Options, Peripherals, Disk...</i> dialog. See <i>http://www.worldofspectrum.org/zxplus3e/</i> for more details.</p>
<p><i>Timex TC2048</i> <br/> <i>Timex TC2068</i></p>
<p>The variants of the Spectrum as released by Timex in Portugal.</p>
<p><i>Timex TS2068</i></p>
<p>The variant of the Spectrum released by Timex in North America.</p>
<p><i>Pentagon 128K</i></p>
<p>Russian clone of the Spectrum. There were many different machines called Pentagon from 1989 to 2006, this machine corresponds to a 1991 era Pentagon 128K with the optional AY sound chip and the integrated Beta 128 disk interface, and is the version of the machine most often emulated. More technical details can be found at <i>http://www.worldofspectrum.org/rusfaq/index.html</i>,</p>
<p><i>Pentagon 512K</i> <br/> <i>Pentagon 1024K</i></p>
<p>Newer versions of the Pentagon Russian Spectrum clones which incorporate more memory and the “Mr Gluk Reset Service” ROM offering a more powerful firmware.</p>
<p><i>Scorpion ZS 256</i></p>
<p>Another Russian clone of the Spectrum. Some details can be found at <i>http://www.worldofspectrum.org/rusfaq/index.html</i>. Like all the Russian clones, they have built in 3.5″ disk drives, accessed via the Beta 128 disk interface and TR-DOS (the Technology Research Disk Operating System). The most important distinction from the Pentagon 128k and similar machines is the display timing details.</p>
<p><i>Spectrum SE</i></p>
<p>A recent variant designed by Andrew Owen and Jarek Adamski, which is possibly best thought of as a cross between the 128K machine and the Timex variants, allowing 272K of RAM to be accessed. Some more details are available at <i>http://www.worldofspectrum.org/faq/reference/sereference.htm</i> and documentation of the extended BASIC is available at <i>https://github.com/cheveron/sebasic4/wiki</i>. The bug tracker for the BASIC is at <i>https://github.com/cheveron/sebasic4/issues?state=open</i>.</p> <p><i>Machine, Debugger...</i></p>
<p>Start the monitor/debugger. See the <b>MONITOR/DEBUGGER</b> section for more information.</p>
<p><i>Machine, Poke Finder...</i></p>
<p>Start the `poke finder'. See the <b>POKE FINDER</b> section for more information.</p>
<p><i>Machine, Poke Memory...</i></p>
<p>Allow one to use multiface POKEs for things such as infinite lives. See the <b>POKE MEMORY</b> section for more information.</p>
<p><i>Machine, Memory Browser...</i></p>
<p>Start the memory browser. It should be fairly obvious what this does; perhaps the only thing worth noting is that emulation is paused until you close the window.</p>
<p><i>Machine, Profiler</i></p>
<p>Start or stop the built-in Z80 execution profiler. When profiling is started, Fuse records the cumulative number of t-states spent at each program counter address. When profiling is stopped, Fuse prompts for a filename and writes the collected data as text, one non-zero address per line, in the form `<b>0x1234,456</b>' where the first value is the address and the second is the cumulative t-state count.</p><p>This output can be converted with <b><a href="/docs/linux/man/1-profile2map/">profile2map</a></b>(1) from the <b>fuse-utils</b> package into the opcode map-file format used by Gerton Lunter's <b>Z80</b> Spectrum emulator. Such map files can be used by external tools such as <b>dZ80</b> (<i>http://inkland.org.uk/dz80/</i>) to help distinguish executed code from unexecuted data.</p> <p><i>Machine, NMI</i></p>
<p>Sends a non-maskable interrupt to the emulated Spectrum. Due to a typo in the standard 48K ROM, this will cause a reset, but modified ROMs are available which make use of this feature. When the +D (or DISCiPLE) is emulated, this is used to access the +D (or DISCiPLE)'s screenshot and snapshot features (see the <b>+D EMULATION</b> and <b>DISCIPLE EMULATION</b> sections below). For the DISCiPLE, Caps Shift must be held down whilst pressing the NMI button. For some UIs, this may be tricky, or even impossible to do. Note that GDOS on the DISCiPLE contains a bug which causes corruption of saved snapshots, and a failure to return from the NMI menu correctly. This bug is not present in G+DOS on the +D.</p>
<p><i>Machine, Multiface Red Button</i></p>
<p>Presses the Multiface One/128/3 red button to active the interface.</p>
<p><i>Machine, Didaktik SNAP</i></p>
<p>Presses the Didaktik 80 (or Didaktik 40)'s `SNAP' button.</p>
<p><i>F7</i> <br/> <i>Media, Tape, Open...</i></p>
<p>Choose a PZX, TAP or TZX virtual-tape file to load from. See the <b>FILE SELECTION</b> section below for details on how to choose the file. If <i>Auto-load media</i> is set in the Media Options dialog (as it is by default), you may use the <i>File, Open...</i> menu option instead, and the tape will begin loading automatically. Otherwise, you have to start the load in the emulated machine (with LOAD &quot;&quot; or the 128's Tape Loader option, though you may need to reset first).</p><p>To <i>guarantee</i> that TZX files will load properly, you should select the file, make sure tape-loading traps are disabled in the Media Options dialog, then press <i>F8</i> (or do <i>Media, Tape, Play</i>). That said, most TZXs will work with tape-loading traps enabled (often quickly loading partway, then loading the rest real-time), so you might want to try it that way first.</p> <p><i>F8</i> <br/> <i>Media, Tape, Play</i></p>
<p>Start playing the PZX, TAP or TZX file, if required. (Choosing the option (or pressing <i>F8</i>) again pauses playback, and a further press resumes). To explain — if tape-loading traps have been disabled (in the Media Options dialog), starting the loading process in the emulated machine isn't enough. You also have to `press play', so to speak :-), and this is how you do that. You may also need to `press play' like this in certain other circumstances, e.g. TZXs containing multi-load games may have a stop-the-tape request (which Fuse obeys).</p>
<p><i>Media, Tape, Browse</i></p>
<p>Browse through the current tape. A brief display of each of the data blocks on the current tape will appear, from which you can select which block Fuse will play next. With the GTK UI, emulation will continue while the browser is displayed; double-clicking on a block will select it. In the other UIs, emulation is paused and you can use the cursor keys and press <i>Enter</i> to select it. If you decide you don't want to change block, just press <i>Escape</i>.</p>
<p><i>Media, Tape, Rewind</i></p>
<p>Rewind the current virtual tape, so it can be read again from the beginning.</p>
<p><i>Media, Tape, Clear</i></p>
<p>Clear the current virtual tape. This is particularly useful when you want a `clean slate' to add newly-saved files to, before doing <i>Media, Tape, Write...</i> (or <i>F6</i>).</p>
<p><i>F6</i> <br/> <i>Media, Tape, Write...</i></p>
<p>Write the current virtual-tape contents to a TZX file. You will be prompted for a filename. The virtual-tape contents are the contents of the previously-loaded tape (if any has been loaded since you last did a <i>Media, Tape, Clear</i>), followed by anything you've saved from the emulated machine since. These newly-saved files are <i>not</i> written to any tape file until you choose this option!</p>
<p><i>Media, Tape, Record Start</i></p>
<p>Starts directly recording the output from the emulated Spectrum to the current virtual-tape. This is useful when you want to record using a non-standard ROM or from a custom save routine. Most tape operations are disabled during recording. Stop recording with the <i>Media, Tape, Write...</i> menu option.</p>
<p><i>Media, Tape, Record Stop</i></p>
<p>Stops the direct recording and places the new recording into the virtual-tape.</p>
<p><i>Media, Interface 1</i></p>
<p>Virtual Microdrive images are accessible only when the Interface 1 is active from the <i>Options, Peripherals, General...</i> dialog. Note that any changes to the Microdrive image will not be written to the file on disk until the appropriate save option is used.</p>
<p><i>Media, Interface 1, Microdrive 1, Insert New</i></p>
<p>Insert a new (unformatted) Microdrive cartridge into emulated Microdrive 1.</p>
<p><i>Media, Interface 1, Microdrive 1, Insert...</i></p>
<p>Insert an existing Microdrive cartridge image into emulated Microdrive 1. You will be prompted for a filename.</p>
<p><i>Media, Interface 1, Microdrive 1, Eject</i></p>
<p>Eject the Microdrive image in Microdrive 1. If the image has been modified, you will be asked as to whether you want any changes saved.</p>
<p><i>Media, Interface 1, Microdrive 1, Save</i></p>
<p>Save the Microdrive image in Microdrive 1.</p>
<p><i>Media, Interface 1, Microdrive 1, Save as...</i></p>
<p>Write the Microdrive image in Microdrive 1 to a file. You will be prompted for a filename.</p>
<p><i>Media, Interface 1, Microdrive 1, Write protect, Enable</i></p>
<p>Enable the write protect tab for the image in Microdrive 1.</p>
<p><i>Media, Interface 1, Microdrive 1, Write protect, Disable</i></p>
<p>Disable the write protect tab for the image in Microdrive 1.</p>
<p><i>Media, Interface 1, Microdrive 2, ...</i> <br/> <i>Media, Interface 1, Microdrive 3, ...</i> <br/> <i>Media, Interface 1, Microdrive 4, ...</i> <br/> <i>Media, Interface 1, Microdrive 5, ...</i> <br/> <i>Media, Interface 1, Microdrive 6, ...</i> <br/> <i>Media, Interface 1, Microdrive 7, ...</i> <br/> <i>Media, Interface 1, Microdrive 8, ...</i></p>
<p>Equivalent options for the other emulated Microdrives.</p>
<p><i>Media, Interface 1, RS232, Plug RxD</i> <br/> <i>Media, Interface 1, RS232, Unplug RxD</i> <br/> <i>Media, Interface 1, RS232, Plug TxD</i> <br/> <i>Media, Interface 1, RS232, Unplug TxD</i></p>
<p>Connect or disconnect a communication channels (FIFO or file) to use as the RS-232 TxD or RxD wire.</p>
<p><i>Media, Disk</i></p>
<p>Virtual floppy disk images are accessible when emulating a +3, +3e, Pentagon or Scorpion, or when the Beta 128, Opus Discovery, +D, Didaktik or DISCiPLE interface options are enabled and a machine compatible with the chosen interface is selected. (See <b>THE .DSK FORMAT</b>, <b>BETA 128 EMULATION</b>, <b>OPUS DISCOVERY EMULATION</b>, <b>+D EMULATION</b>, <b>DIDAKTIK 80 EMULATION</b> and <b>DISCIPLE EMULATION</b> sections below for notes on the file formats supported).</p><p>Once again, any changes made to a disk image will not affect the file which was `inserted' into the drive. If you do want to keep any changes, use the appropriate `eject and write' option before exiting Fuse.</p> <p><i>Media, Disk, +3, Drive A:, Insert...</i></p>
<p>Insert a disk-image file to read/write in the +3's emulated drive A:.</p>
<p><i>Media, Disk, +3, Drive A:, Eject</i></p>
<p>Eject the disk image currently in the +3's emulated drive A: — or from the emulated machine's perspective, eject it. Note that any changes made to the image will not be saved.</p>
<p><i>Media, Disk, +3, Drive A:, Save</i></p>
<p>Save the disk image currently in the +3's drive A:.</p>
<p><i>Media, Disk, +3, Drive A:, Save as...</i></p>
<p>Save the current state of the disk image currently in the +3's drive A: to a file. You will be prompted for a filename.</p>
<p><i>Media, Disk, +3, Drive B:, Insert...</i></p>
<p>As above, but for the +3's drive B:. Fuse emulates drive B: as a second 3″ drive.</p>
<p><i>Media, Disk, +3, Drive B:, Eject</i></p>
<p>As above, but for drive B:.</p>
<p><i>Media, Disk, +3, Drive B:, Save</i></p>
<p>As above, but for drive B:.</p>
<p><i>Media, Disk, +3, Drive B:, Save as...</i></p>
<p>As above, but for drive B:.</p>
<p><i>Media, Disk, Beta, Drive A:, Insert New</i></p>
<p>Insert a new (unformatted) disk into the emulated Beta drive A:.</p>
<p><i>Media, Disk, Beta, Drive A:, Insert...</i> <br/> <i>Media, Disk, Beta, Drive A:, Eject</i> <br/> <i>Media, Disk, Beta, Drive A:, Save</i> <br/> <i>Media, Disk, Beta, Drive A:, Save as...</i></p>
<p>As above, but for the emulated Beta disk drive A:.</p>
<p><i>Media, Disk, Beta, Drive A:, Write protect, Enable</i></p>
<p>Enable the write protect tab for the image in Beta drive A:.</p>
<p><i>Media, Disk, Beta, Drive A:, Write protect, Disable</i></p>
<p>Disable the write protect tab for the image in Beta drive A:.</p>
<p><i>Media, Disk, Beta, Drive B:, ...</i> <br/> <i>Media, Disk, Beta, Drive C:, ...</i> <br/> <i>Media, Disk, Beta, Drive D:, ...</i></p>
<p>As above, but for the remaining emulated Beta disk interface drives.</p>
<p><i>Media, Disk, Opus, Drive 1, Insert New</i> <br/> <i>Media, Disk, Opus, Drive 1, Insert...</i> <br/> <i>Media, Disk, Opus, Drive 1, Eject</i> <br/> <i>Media, Disk, Opus, Drive 1, Save</i> <br/> <i>Media, Disk, Opus, Drive 1, Save as...</i> <br/> <i>Media, Disk, Opus, Drive 1, Write protect, Enable</i> <br/> <i>Media, Disk, Opus, Drive 1, Write protect, Disable</i> <br/> <i>Media, Disk, Opus, Drive 2, ...</i></p>
<p>As above, but for the emulated Opus Discovery drives.</p>
<p><i>Media, Disk, +D, Drive 1, Insert New</i> <br/> <i>Media, Disk, +D, Drive 1, Insert...</i> <br/> <i>Media, Disk, +D, Drive 1, Eject</i> <br/> <i>Media, Disk, +D, Drive 1, Save</i> <br/> <i>Media, Disk, +D, Drive 1, Save as...</i> <br/> <i>Media, Disk, +D, Drive 1, Write protect, Enable</i> <br/> <i>Media, Disk, +D, Drive 1, Write protect, Disable</i> <br/> <i>Media, Disk, +D, Drive 2, ...</i></p>
<p>As above, but for the emulated +D drives.</p>
<p><i>Media, Disk, Didaktik 80, Drive A, Insert New</i> <br/> <i>Media, Disk, Didaktik 80, Drive A, Insert...</i> <br/> <i>Media, Disk, Didaktik 80, Drive A, Eject</i> <br/> <i>Media, Disk, Didaktik 80, Drive A, Save</i> <br/> <i>Media, Disk, Didaktik 80, Drive A, Save as...</i> <br/> <i>Media, Disk, Didaktik 80, Drive A, Write protect, Enable</i> <br/> <i>Media, Disk, Didaktik 80, Drive A, Write protect, Disable</i> <br/> <i>Media, Disk, Didaktik 80, Drive B, ...</i></p>
<p>As above, but for the emulated Didaktik 80 drives.</p>
<p><i>Media, Disk, DISCiPLE, Drive 1, Insert New</i> <br/> <i>Media, Disk, DISCiPLE, Drive 1, Insert...</i> <br/> <i>Media, Disk, DISCiPLE, Drive 1, Eject</i> <br/> <i>Media, Disk, DISCiPLE, Drive 1, Save</i> <br/> <i>Media, Disk, DISCiPLE, Drive 1, Save as...</i> <br/> <i>Media, Disk, DISCiPLE, Drive 1, Write protect, Enable</i> <br/> <i>Media, Disk, DISCiPLE, Drive 1, Write protect, Disable</i> <br/> <i>Media, Disk, DISCiPLE, Drive 2, ...</i></p>
<p>As above, but for the emulated DISCiPLE drives.</p>
<p><i>Media, Cartridge, Timex Dock, Insert...</i></p>
<p>Insert a cartridge into the Timex 2068 dock. This will cause the emulated machine to be changed to the TC2068 (if it wasn't already a 2068 variant) and reset.</p>
<p><i>Media, Cartridge, Timex Dock, Eject</i></p>
<p>Remove the cartridge from the Timex 2068 dock. This will cause the emulated machine to be reset.</p>
<p><i>Media, Cartridge, Interface 2, Insert...</i></p>
<p>Insert a cartridge into the Interface 2 cartridge slot. This will cause the emulated machine to be reset and the cartridge loaded.</p>
<p><i>Media, Cartridge, Interface 2, Eject...</i></p>
<p>Remove the cartridge from the Interface 2 cartridge slot. This will cause the emulated machine to be reset.</p>
<p><i>Media, IDE, Simple 8-bit, Master, Insert...</i></p>
<p>Connect an IDE hard disk to the simple 8-bit interface's master channel.</p>
<p><i>Media, IDE, Simple 8-bit, Master, Commit</i></p>
<p>Cause any writes which have been done to virtual hard disk attached to the simple 8-bit interface's master channel to be committed to the real disk, such that they survive the virtual disk being ejected.</p>
<p><i>Media, IDE, Simple 8-bit, Master, Eject</i></p>
<p>Eject the virtual hard disk from the simple 8-bit interface's master channel. Note that any writes to the virtual hard disk will be lost unless the <i>Media, IDE, Simple 8-bit, Master, Commit</i> option is used before the disk is ejected.</p>
<p><i>Media, IDE, Simple 8-bit, Slave, Insert...</i> <br/> <i>Media, IDE, Simple 8-bit, Slave, Commit</i> <br/> <i>Media, IDE, Simple 8-bit, Slave, Eject</i></p>
<p>The same as the <i>Media, IDE, Simple 8-bit, Master</i> entries above, but for the simple 8-bit interface's slave channel.</p>
<p><i>Media, IDE, ZXATASP, Master, Insert...</i> <br/> <i>Media, IDE, ZXATASP, Master, Commit</i> <br/> <i>Media, IDE, ZXATASP, Master, Eject</i> <br/> <i>Media, IDE, ZXATASP, Slave, Insert...</i> <br/> <i>Media, IDE, ZXATASP, Slave, Commit</i> <br/> <i>Media, IDE, ZXATASP, Slave, Eject</i></p>
<p>The same as the <i>Media, IDE, Simple 8-bit, Master</i> entries above, but for the two channels of the ZXATASP interface.</p>
<p><i>Media, IDE, ZXCF CompactFlash, Insert...</i> <br/> <i>Media, IDE, ZXCF CompactFlash, Commit</i> <br/> <i>Media, IDE, ZXCF CompactFlash, Eject</i></p>
<p>The same as the <i>Media, IDE, Simple 8-bit, Master</i> entries above, but for the ZXCF interface's CompactFlash slot.</p>
<p><i>Media, IDE, ZXMMC, Insert...</i> <br/> <i>Media, IDE, ZXMMC, Commit</i> <br/> <i>Media, IDE, ZXMMC, Eject</i></p>
<p>The same as the <i>Media, IDE, Simple 8-bit</i> entries above, but for the memory card slot of the ZXMMC interface.</p>
<p><i>Media, IDE, DivIDE, Master, Insert...</i> <br/> <i>Media, IDE, DivIDE, Master, Commit</i> <br/> <i>Media, IDE, DivIDE, Master, Eject</i> <br/> <i>Media, IDE, DivIDE, Slave, Insert...</i> <br/> <i>Media, IDE, DivIDE, Slave, Commit</i> <br/> <i>Media, IDE, DivIDE, Slave, Eject</i></p>
<p>The same as the <i>Media, IDE, Simple 8-bit</i> entries above, but for the two channels of the DivIDE interface.</p>
<p><i>Media, IDE, DivMMC, Insert...</i> <br/> <i>Media, IDE, DivMMC, Commit</i> <br/> <i>Media, IDE, DivMMC, Eject</i></p>
<p>The same as the <i>Media, IDE, Simple 8-bit</i> entries above, but for the memory card slot of the DivMMC interface.</p>
<p><i>Help, Keyboard...</i></p>
<p>Display a diagram showing the Spectrum keyboard, and the various keywords that can be generated with each key from (48K) BASIC. Under the GTK and Win32 UIs, this will appear in a separate window and emulation continues. With the other UIs, the picture remains onscreen (and the emulator paused) until you press <i>Esc</i> or <i>Enter</i>.</p>
<p><i>Help, About...</i></p>
<p>Show Fuse's version number.</p> <h2>KEY MAPPINGS</h2>
<p>When emulating the Spectrum, keys <i>F1</i> to <i>F10</i> are used as shortcuts for various menu items, as described above. The alphanumeric keys (along with <i>Enter</i> and <i>Space</i>) are mapped as-is to the Spectrum keys. The other key mappings are:</p>
<dl> 
<dt><i>Shift</i></dt> 
<dd>emulated as Caps Shift</dd> 
<dt><i>Control</i>, <i>Alt</i>, and <i>Meta</i></dt> 
<dd>emulated as Symbol Shift (most other modifiers are also mapped to this)</dd> 
<dt><i>Backspace</i></dt> 
<dd>emulated as Caps–0 (Delete)</dd> 
<dt><i>Esc</i></dt> 
<dd>emulated as Caps–1 (Edit)</dd> 
<dt><i>Caps Lock</i></dt> 
<dd>emulated as Caps–2</dd> 
<dt><i>Cursor keys</i></dt> 
<dd>emulated as Caps–5/6/7/8 (as appropriate)</dd> 
<dt><i>Tab</i></dt> 
<dd>emulated as Caps Shift–Symbol Shift (Extended Mode)</dd>
</dl>
<p>Some further punctuation keys are supported, if they exist on your keyboard — `<i>,</i>', `<i>.</i>', `<i>/</i>', `<i>;</i>', `<i>'</i>', `<i>#</i>', `<i>-</i>', and `<i>=</i>'. These are mapped to the appropriate symbol-shifted keys on the Spectrum.</p>
<p>A list of keys applicable when using the file selection dialogs is given in the <b>FILE SELECTION</b> section below.</p> <h2>DISPLAY SIZE</h2>
<p>Some of Fuse's UIs allow resizing of the emulated Spectrum's display. For the window-based ones (GTK, Win32 and Xlib), you can resize the window by, well, resizing it. :-) Exactly how this works depends on your window manager; you may have to make the window over twice the width and height of the original size before it actually scales up. Fuse attempts to keep the window `square', but with some window managers this can mean the window will never resize at all. If you experience this problem, the `<b>--no-aspect-hint</b>' option may help.</p>
<p>If you're using the SDL UI under X11 or GTK, the window will automatically resize to be the correct size for the graphics filter selected.</p> <h2>GRAPHICS FILTERS</h2>
<p>Fuse has the ability to apply essentially arbitrary filters between building its image of the Spectrum's screen, and displaying it on the emulating machine's monitor. These filters can be used to do various forms of smoothing, emulation of TV scanlines and various other possibilities. Support for graphics filters varies between the different user interfaces, but there are two general classes: the GTK, Win32, Xlib and SDL user interfaces (and the saving of .png screenshots) support `interpolating' filters which use a palette larger than the Spectrum's 16 colours, while the framebuffer user interface currently does not support filters at all.</p>
<p>A further complication arises due to the fact that the Timex machines have their high-resolution video mode with twice the horizontal resolution. To deal with this, Fuse treats these machines as having a `normal' display size which is twice the size of a normal Spectrum's screen, leading to a different set of filters being available for these machines. Note that any of the double or triple-sizing filters are available for Timex machines only when using the SDL, Win32 or GTK user interfaces.</p>
<p>The available filters, along with their short name used to select them from the command line, are:</p>
<p><i>Timex half (smoothed) </i>(<i>half</i>) <br/> <i>Timex half (skipping) </i>(<i>halfskip</i>)</p>
<p>Two Timex-machine specific filters which scale the screen down to half normal (Timex) size; that is, the same size as a normal Spectrum screen. The difference between these two filters is in how they handle the high-resolution mode: the `smoothed' version is an interpolating filter which averages pairs of adjacent pixels, while the `skipping' version is a non-interpolating filter which simply drops every other pixel.</p>
<p><i>Normal </i>(<i>normal</i>)</p>
<p>The simplest filter: just display one pixel for every pixel on the Spectrum's screen.</p>
<p><i>Double size </i>(<i>2x</i>)</p>
<p>Scale the displayed screen up to double size.</p>
<p><i>Triple size </i>(<i>3x</i>)</p>
<p>Scale the displayed screen up to triple size. Available when saving screenshots of non-Timex machines.</p>
<p><i>Quadruple size </i>(<i>4x</i>)</p>
<p>Scale the displayed screen up to quadruple size.</p>
<p><i>2xSaI </i>(<i>2xsai</i>) <br/> <i>Super 2xSaI </i>(<i>super2xsai</i>) <br/> <i>SuperEagle </i>(<i>supereagle</i>)</p>
<p>Three interpolating filters which apply successively more smoothing. All three double the size of the displayed screen.</p>
<p><i>AdvMAME2x </i>(<i>advmame2x</i>)</p>
<p>A double-sizing, non-interpolating filter which attempts to smooth diagonal lines.</p>
<p><i>AdvMAME3x </i>(<i>advmame3x</i>)</p>
<p>Very similar to <i>AdvMAME2x</i>, except that it triples the size of the displayed screen. Available when saving screenshots of non-Timex machines.</p>
<p><i>TV 2x </i>(<i>tv2x</i>) <br/> <i>TV 3x </i>(<i>tv3x</i>) <br/> <i>TV 4x </i>(<i>tv4x</i>) <br/> <i>Timex TV </i>(<i>timextv</i>)</p>
<p>Four filters which attempt to emulate the effect of television scanlines. The first is a double-sizing filter for non-Timex machines, the second is a similar triple-sizing filter, the third is a similar quadruple-sizing filter, while the last is a single-sizing filter for Timex machines (note that this means TV 2X and Timex TV produce the same size output).</p>
<p><i>PAL TV 2x </i>(<i>paltv2x</i>) <br/> <i>PAL TV 3x </i>(<i>paltv3x</i>) <br/> <i>PAL TV 4x </i>(<i>paltv4x</i>)</p>
<p>Three filters which emulate a PAL television picture rather than a simple RGB-style pixel enlargement. They model composite-video style behaviour such as colour blending, reduced chroma resolution and softening between neighbouring pixels, while scaling the screen by 2×, 3× and 4× respectively.</p><p>These filters use Fuse's composite filter controls, allowing the image to be tuned with settings such as hue, saturation, contrast, brightness, sharpness, gamma, resolution, artifacts, fringing and bleed.</p> <p><i>NTSC TV 2x </i>(<i>ntsctv2x</i>) <br/> <i>NTSC TV 3x </i>(<i>ntsctv3x</i>) <br/> <i>NTSC TV 4x </i>(<i>ntsctv4x</i>)</p>
<p>Three filters which emulate an NTSC television picture rather than a simple RGB-style pixel enlargement. They model composite-video effects such as colour bleeding, fringing, artifacting and softening between neighbouring pixels, while scaling the screen by 2×, 3× and 4× respectively.</p><p>These filters use the bundled <i>snes_ntsc</i> composite-video library by Shay Green (&quot;blargg&quot;). As with the PAL TV filters, the image can be tuned with the composite filter controls for hue, saturation, contrast, brightness, sharpness, gamma, resolution, artifacts, fringing and bleed.</p> <p><i>Dot matrix </i>(<i>dotmatrix</i>)</p>
<p>A double-sizing filter which emulates the effect of a dot-matrix display.</p>
<p><i>Timex 1.5x </i>(<i>timex15x</i>)</p>
<p>An interpolating Timex-specific filter which scales the Timex screen up to 1.5× its usual size (which is therefore 3× the size of a `normal' Spectrum screen).</p>
<p><i>Timex 2x </i>(<i>timex2x</i>)</p>
<p>A non-interpolating Timex-specific filter which scales the Timex screen up to 2× its usual size (which is therefore 4× the size of a `normal' Spectrum screen).</p>
<p><i>HQ 2x </i>(<i>hq2x</i>) <br/> <i>HQ 3x </i>(<i>hq3x</i>) <br/> <i>HQ 4x </i>(<i>hq4x</i>)</p>
<p>Three filters which do high quality (but slow) antialiasing. Doubles and triples and quadruples the size of the displayed screen respectively.</p> <h2>THE EMULATED SPECTRUM</h2>
<p>The emulated Spectrum is, by default, an unmodified 48K Spectrum with a tape player and ZX Printer attached. Oh, and apparently some magical snapshot load/save machine which is probably best glossed over for the sake of the analogy. :-)</p>
<p>To emulate different kinds of Spectrum, select the <i>Machine, Select...</i> menu option, or press <i>F9</i>.</p>
<p>The Spectrum emulation is paused when any dialogs appear. In the widget UI, it's also paused when menus or the keyboard picture are displayed.</p> <h2>PRINTER EMULATION</h2>
<p>The various models of Spectrum supported a range of ways to connect printers, three of which are supported by Fuse. Different printers are made available for the different models:</p>
<dl> 
<dt><i>16</i>, <i>48</i>, <i>TC2048</i>, <i>TC2068</i>, <i>TS2068</i></dt> 
<dd>ZX Printer</dd> 
<dt><i>128</i>/<i>+2</i>/<i>Pentagon</i></dt> 
<dd>Serial printer (text-only)</dd> 
<dt><i>+2A</i>, <i>+3</i></dt> 
<dd>Parallel printer (text-only)</dd>
</dl>
<p>If Opus Discovery, +D or DISCiPLE emulation is in use and printer emulation is enabled, text-only emulation of the disk interface's parallel printer interface is provided.</p>
<p>Any printout is appended to one (or both) of two files, depending on the printer — these default to <i>printout.txt</i> for text output, and <i>printout.pbm</i> for graphics (PBM images are supported by most image viewers and converters). These names can be changed with the <b>--textfile</b> and <b>--graphicsfile</b> options from the command line or configuration file. While the ZX Printer can <i>only</i> output graphically, simulated text output is generated at the same time using a crude sort of OCR based on the current character set (a bit like using SCREEN$). There is currently no support for graphics when using the serial/parallel output, though any escape codes used will be `printed' faithfully. (!)</p>
<p>By the way, it's not a good idea to modify the <i>printout.pbm</i> file outside of Fuse if you want to continue appending to it. The header needs to have a certain layout for Fuse to be able to continue appending to it correctly, and the file will be overwritten if it can't be appended to.</p> <h2>ZXATASP AND ZXCF</h2>
<p>The ZXATASP and ZXCF interfaces are two peripherals designed by Sami Vehmaa which significantly extend the capabilities of the Spectrum. More details on both are available from Sami's homepage, <i>http://user.tninet.se/~vjz762w/</i>, but a brief overview is given here.</p>
<p>The real ZXATASP comes with either 128K or 512K of RAM and the ability to connect an IDE hard disks and a CompactFlash card, while the ZXCF comes with 128K, 512K or 1024K of RAM and the ability to connect a CompactFlash card. From an emulation point of view, the two interfaces are actually very similar as a CompactFlash card is logically just an IDE hard disk. Currently, Fuse's emulation is fixed at having 512K of RAM in the ZXATASP and 1024K in the ZXCF.</p>
<p>To activate the ZXATASP, simply select the <i>ZXATASP interface</i> option from the <i>Options, Peripherals, Disk...</i> dialog. The state of the upload and write protect jumpers is then controlled by the <i>ZXATASP upload</i> and <i>ZXATASP write protect</i> options. Similarly, the ZXCF is controlled by the <i>ZXCF interface</i> and <i>ZXCF upload</i> options (the ZXCF write protect is software controlled).</p>
<p>If you're using either the ZXATASP or ZXCF, you almost certainly want to investigate ResiDOS, the operating system designed for use with the ZXATASP and ZXCF. ResiDOS provides facilities for using the extra RAM, accessing the mass storage devices and a task manager allowing virtually instant switching between programs on the Spectrum. See <i>http://www.worldofspectrum.org/residos/</i> for more details.</p> <h2>DIVIDE</h2>
<p>The DivIDE is another IDE interface for the Spectrum, of which full details can be found at <i>http://web.archive.org/web/20150302052256/http://baze.au.com/divide/</i>. The interface can be activated via the <i>DivIDE interface</i> option from the <i>Options, Peripherals, Disk...</i> dialog, and the state of its write protect jumper controlled via the <i>DivIDE write protect option</i>. If you're going to be using the DivIDE, you'll probably want one of the firmwares available from the DivIDE homepage.</p> <h2>DIVMMC</h2>
<p>The DivMMC is a MMC interface for the Spectrum. Originally designed by Alessandro Dorigatti for the V6Z80P+ FPGA board as the fusion of DivIDE and ZXMMC+ interfaces, later assembled as an interface for real spectrums by Mario Prato. Currently there are variants with different RAM size, one/two memory cards slots, optional kempston jostick, etc.</p>
<p>The interface can be activated via the <i>DivMMC interface</i> option from the <i>Options, Peripherals, Disk...</i> dialog, and the state of its EEPROM write protect jumper controlled via the <i>DivMMC write protect option</i>. If you're going to be using the DivMMC, you'll need to load the ESXDOS firmware at <i>http://www.esxdos.org/</i> or use the ZX Spectrum +3e ROMs by Garry Lancaster.</p>
<p>You'll also need a HDF image to store the contents of the memory card. There are several tools to create and manipulate this file format, e.g., hdfmonkey at <i>https://github.com/gasman/hdfmonkey</i>.</p> <h2>SPECTRANET EMULATION</h2>
<p>The Spectranet is an Ethernet network interface for the ZX Spectrum by Dylan Thomas. The interface can be activated via the <i>Spectranet</i> option on the Peripherals preferences dialog, and the state of its automatic page-in (disable) jumper controlled via the <i>Spectranet disable</i> option. If you're going to be using the Spectranet, you'll probably want one of the firmwares available from the Spectranet homepage (<i>http://spectrum.alioth.net/doc/index.php</i>) which is also where you can find more information on using the interface.</p>
<p>Installing the Spectranet firmware on Fuse is slightly more complicated than on a real machine, mostly because Fuse's emulation doesn't support DHCP. These instructions are correct as of 2012-01-26 — if you're using a later firmware than this, things may have changed slightly.</p>
<p>The first thing you will need to do is to obtain a copy of the Spectranet installer as a .tap file (or similar). The installer is also available at the Spectranet site above.</p>
<p>Once you have a copy of the installer, start Fuse and tick the <i>Spectranet</i> option from the <i>Options, Peripherals, General...</i> dialog, and the state of its write protect jumper controlled via the <i>Spectranet disable</i> option. Once that's done, open the installer file (use the <i>Media, Tape, Open...</i> command rather than <i>File, Open...</i> to prevent autoloading) and enter the following commands from BASIC:</p>
<p>CLEAR 26999 <br/> LOAD &quot;&quot; CODE <br/> RANDOMIZE USR 27000</p>
<p>The screen should turn blue and you'll see around 20 lines of message appearing as the firmware is installed, starting with “Erasing sector 0” and finishing with “Restoring page B”, and you'll get the familiar 0 OK, 0: 1 at the bottom of the screen.</p>
<p>Now untick the <i>Spectranet disable</i> option from the <i>Options, Peripherals, General...</i> dialog and reset the Spectrum. You should see a very brief blue status screen, before the regular copyright screen appears with some Spectranet information at the top — there should be four status lines, starting with “Alioth Spectranet” and ending with the Spectranet's IP address (which will be 255.255.255.255 at this stage).</p>
<p>Now trigger an NMI (the Machine / NMI menu option) and you should get a white on blue Spectranet NMI menu with five options.</p>
<p>Select [A] Configure network settings — this should lead you to another menu, which will scroll of the top of the screen; don't worry about this for now.</p>
<p>You'll now need to set various options:</p>
<p>[A] Enable/disable DHCP — select N <br/> [B] Change IP address — enter the IP address of the machine you are running Fuse on. <br/> [C] Change netmask — enter the appropriate netmask for the IP address you selected above. If that doesn't mean anything to you, try 255.255.255.0 <br/> [D] Change default gateway — enter the appropriate gateway address. If you don't know any better, enter the IP address of your router. <br/> [E] Change primary DNS — enter the address of your DNS server. If you don't know any better, use Google's public DNS server, 8.8.8.8.</p>
<p>There is no need to change options [F] or [G], but do select:</p>
<p>[H] Change hostname — enter a hostname for the Spectranet-enabled machine. It doesn't really matter what you enter here — it's mostly useful just to replace the junk default name so you can see what you've entered for the other settings.</p>
<p>Your screen should now look something like this:</p>

<table> <tr style="border-bottom-style: double;"> <td colspan="2">Current configuration</td> </tr> <tr> <td>Use DHCP</td> <td>: No</td> </tr> <tr> <td>IP address</td> <td>: 192.168.000.002</td> </tr> <tr> <td>Netmask</td> <td>: 255.255.255.000</td> </tr> <tr> <td>Default gateway</td> <td>: 192.168.000.001</td> </tr> <tr> <td>Primary DNS</td> <td>: 192.168.000.001</td> </tr> <tr> <td>Secondary DNS</td> <td>: 255.255.255.255</td> </tr> <tr> <td>Hardware address</td> <td>: FF:FF:FF:FF:FF:FF</td> </tr> <tr> <td>Hostname</td> <td>: fuse</td> </tr> <tr> <td colspan="2">&lt;menu options&gt;</td> </tr>
</table>
<p>If everything looks correct, select [I] Save changes and exit (you'll see a brief “Saving configuration...” message) followed by [E] Exit, at which point you'll be returned to BASIC.</p>
<p>Now type the following commands:</p>
<p>%cfgnew <br/> %cfgcommit</p>
<p>Which will show the standard 0 OK, 0:1 at the bottom of the screen.</p>
<p>Reset the Spectrum again and you'll see the same four line status display, but this time with your IP address on the last line.</p>
<p>Congratulations! You have now installed the Spectranet firmware. To save having to go through all that every time you start Fuse, save a .szx snapshot at this point, and load that in every time you want to use the Spectranet.</p>
 <h2>TTX2000S EMULATION</h2>
<p>Fuse supports emulating the OEL/Volex TTX2000S teletext adaptor with 16K and 48K machines.</p>
<p>The interface has four tuning presets and extracts teletext signals from the vertical blanking interval of the selected television channel. These teletext signals are emulated by means of a simple TCP socket interface provided by an external server application. An example server written in Python is available from <i>https://github.com/ZXGuesser/teletext-packet-server</i></p>
<p>The default address for the four packet servers is 127.0.0.1 (loopback address), ports 19761 to 19764. Connections can also be made to other computers on a fast LAN by IP address or hostname. Connecting a packet server via the internet is not recommended.</p>
<p>Only one connection is active at a time. Changing channel preset on the emulated interface closes any active connection and opens a new connection to the appropriate server. The same packet server can be set for multiple tuning presets.</p>
<p>Note that a limitation of the TTX2000S ROM means that it only decodes the first 12 lines of a teletext signal. This can be fixed by entering BASIC and executing `POKE 23394,33' then re-entering the teletext ROM with `RANDOMIZE USR 23500'. Alternatively just use teletext packet sources with 12 lines per field or fewer.</p> <h2>FILE SELECTION</h2>
<p>The way you select a file (whether snapshot or tape file) depends on which UI you're using. So firstly, here's how to use the GTK file selector.</p>
<p>The selector shows the directories and files in the current directory in two separate subwindows. If either list is too big to fit in the window, you can use the scrollbar to see the rest (by dragging the slider, for example), or you can use <i>Shift–Tab</i> (to move the keyboard focus to a subwindow) and use the cursor keys. To change directory, double-click it.</p>
<p>To choose a file to load you can either double-click it, or click it then click <i>Ok</i>. Or click <i>Cancel</i> to abort.</p>
<p>If you're using the keyboard, probably the easiest way to use the selector is to just ignore it and type in the name. This isn't as irksome as it sounds, since the filename input box has filename completion — type part of a directory or file name, then press <i>Tab</i>. It should complete it. If it was a directory, it moves to that directory; if the completion was ambiguous, it completes as much as possible, and narrows the filenames shown to those which match. You should press <i>Enter</i> when you've finished typing the filename, or <i>Esc</i> to abort.</p>
<p>Now, if you're using the widget UI — the one using the Spectrum font — the selector works a bit differently. The files and directories are all listed in a single two-column-wide window (the directories are shown at the top, ending in `/') — the names may be truncated onscreen if they're too long to fit.</p>
<p>To move the cursor, you can either use the cursor keys, or the Spectrum equivalents <i>5</i>/<i>6</i>/<i>7</i>/<i>8</i>, or (similarly) <i>h</i>/<i>j</i>/<i>k</i>/<i>l</i>. For faster movement, the <i>Page Up</i>, <i>Page Down</i>, <i>Home</i>, and <i>End</i> keys are supported and do what you'd expect. To select a file or directory, press <i>Enter</i>. To abort, press <i>Esc</i>.</p>
<p>With both selectors, do bear in mind that <i>all</i> files are shown, whether Fuse would be able to load them or not.</p> <h2>MONITOR/DEBUGGER</h2>
<p>Firstly, note that the vast majority of this section applies only if you're using the GTK user interface; if you're using one of the widget user interfaces, you'll get a very basic monitor which shows the current values of the registers and allows you to single step through execution or continue.</p>
<p>If you are using the GTK user interface, Fuse features a moderately powerful, completely transparent monitor/debugger, which can be activated via the <i>Machine, Debugger...</i> menu option. A debugger window will appear, showing the current state of the emulated machine: the top-left `pane' shows the current state of the Z80 and the last bytes written to any emulated peripherals. The bottom-left pane lists any active breakpoints. Moving right, the next pane shows where the Spectrum's 64K memory map (the `<i>W?</i>' and `<i>C?</i>' indicate whether each displayed chunk is writable or contended respectively). Fuse tracks the memory mapping of the overall address space in 2KB chunks but will summarise the mapped pages where they are part of the same page of the underlying memory source (e.g. 8KB page sizes in the Spectrum 128K and 4KB pages in the Timex clones' DOCK and EXROM banks).</p>
<p>The next pane to the right has a disassembly, which by default starts at the current program counter, although this can be modified either by the `disassemble' command (see below) or by dragging the scrollbar next to it. The next pane shows the current stack, and the final pane any `events' which are due to occur and could affect emulation. Any of these panes can be removed by use of the <i>View</i> menu. Below the displays are an entry box for debugger commands, and five buttons for controlling the debugger:</p>
<p><i>Evaluate</i></p>
<p>Evaluate the command currently in the entry box.</p>
<p><i>Single Step</i></p>
<p>Run precisely one Z80 opcode and then stop emulation again.</p>
<p><i>Continue</i></p>
<p>Restart emulation, but leave the debugger window open. Note that the debugger window will not be updated while emulation is running.</p>
<p><i>Break</i></p>
<p>Stop emulation and return to the debugger.</p>
<p><i>Close</i></p>
<p>Close the debugger window and restart emulation.</p>
<p>Double-clicking on an entry in the stack pane will cause emulation to run until the program counter reaches the value stored at that address, while double-clicking on an entry in the `events' pane will cause emulation to run until that time is reached.</p>
<p>The main power of the debugger is via the commands entered into the entry box, which are similar in nature (but definitely not identical to or as powerful as) to those in <i><a href="/docs/linux/man/1-gdb/">gdb</a></i>(1). In general, the debugger is case-insensitive, and numbers will be interpreted as decimal, unless prefixed by `<i>0x</i>' when they will be interpreted as hex. Each command can be abbreviated to the portion not in curly braces.</p>
<p>ba{se} <i>number</i></p>
<p>Change the debugger window to displaying output in base <i>number</i>. Available values are 10 (decimal) or 16 (hex).</p>
<p>br{eakpoint} [<i>address</i>] [if <i>condition</i>]</p>
<p>Set a breakpoint to stop emulation and return to the debugger whenever an opcode is executed at <i>address</i> and <i>condition</i> evaluates true. If <i>address</i> is omitted, it defaults to the current value of PC.</p>
<p>br{eakpoint} p{ort} (re{ad}|w{rite}) <i>port</i> [if <i>condition</i>]</p>
<p>Set a breakpoint to trigger whenever IO port <i>port</i> is read from or written to and <i>condition</i> evaluates true.</p>
<p>br{eakpoint} (re{ad}|w{rite}) [<i>address</i>] [if <i>condition</i>]</p>
<p>Set a breakpoint to trigger whenever memory location <i>address</i> is read from (other than via an opcode fetch) or written to and <i>condition</i> evaluates true. <i>Address</i> again defaults to the current value of PC if omitted.</p>
<p>br{eakpoint} ti{me} <i>time</i> [if <i>condition</i>]</p>
<p>Set a breakpoint to occur <i>time</i> tstates after the start of the every frame, assuming <i>condition</i> evaluates true (if one is given).</p>
<p>br{eakpoint} ev{ent} <i>area</i>:<i>detail</i> [if <i>condition</i>]</p>
<p>Set a breakpoint to occur when the event specified by <i>area</i>:<i>detail</i> occurs and <i>condition</i> evaluates to true. The events which can be caught are:</p><p>beta128:page <br/> beta128:unpage</p>
<p>The Beta 128 interface is paged into or out of memory respectively.</p><p><br/>
didaktik80:page
<br/>
didaktik80:unpage</p><p>The Didaktik 80 interface is paged into or out of memory respectively.</p><p><br/>
disciple:page
<br/>
disciple:unpage</p><p>The DISCiPLE interface is paged into or out of memory respectively.</p><p><br/>
divide:page
<br/>
divide:unpage</p><p>The DivIDE interface is paged into or out of memory respectively.</p><p><br/>
divmmc:page
<br/>
divmmc:unpage</p><p>The DivIDE interface is paged into or out of memory respectively.</p><p><br/>
if1:page
<br/>
if1:unpage</p><p>The Interface 1 shadow ROM is paged into or out of memory.</p><p><br/>
multiface:page
<br/>
multiface:unpage</p><p>The Multiface One/128/3 is paged into or out of memory respectively.</p><p><br/>
opus:page
<br/>
opus:unpage</p><p>The Opus Discovery is paged into or out of memory respectively.</p><p><br/>
plusd:page
<br/>
plusd:unpage</p><p>The +D interface is paged into or out of memory respectively.</p><p><br/>
rzx:end</p><p>An RZX recording finishes playing.</p><p><br/>
speccyboot:page
<br/>
speccyboot:unpage</p><p>The SpeccyBoot interface is paged into or out of memory.</p><p><br/>
spectranet:page
<br/>
spectranet:unpage</p><p>The Spectranet interface is paged into or out of memory.</p><p><br/>
tape:play
<br/>
tape:stop</p><p>The emulated tape starts or stops playing.</p><p><br/>
uspeech:page
<br/>
uspeech:unpage</p><p>The µSpeech interface is paged into or out of memory.</p><p><br/>
zxatasp:page
<br/>
zxatasp:unpage</p><p>The ZXATASP interface is paged into or out of memory.</p><p><br/>
zxcf:page
<br/>
zxcf:unpage</p><p>The ZXCF interface is paged into or out of memory.</p>
<p>In all cases, the event can be specified as <i>area</i>:* to catch all events from that area.</p> <p>cl{ear} [<i>address</i>]</p>
<p>Remove all breakpoints at <i>address</i> or the current value of PC if <i>address</i> is omitted. Port read/write breakpoints are unaffected.</p>
<p>com{mmands} <i>id &lt;newline&gt;</i> <br/> <i>&lt;debugger command&gt; &lt;newline&gt;</i> <br/> <i>&lt;debugger command&gt; &lt;newline&gt;</i> <br/> <i>...</i> <br/> end</p>
<p>Set things such that the specified debugger commands will be automatically executed when breakpoint <i>id</i> is triggered. There is currently no user interface for entering multi-line debugger commands, so the only way to specify this command is on the command-line via the <b>--debugger-command</b> option.</p>
<p>cond{ition} <i>id </i>[<i>condition</i>]</p>
<p>Set breakpoint <i>id</i> to trigger only when <i>condition</i> is true, or unconditionally if <i>condition</i> is omitted.</p>
<p>co{ntinue}</p>
<p>Equivalent to the <i>Continue</i> button.</p>
<p>del{ete} [<i>id</i>]</p>
<p>Remove breakpoint <i>id</i>, or all breakpoints if <i>id</i> is omitted.</p>
<p>di{sassemble} <i>address</i></p>
<p>Set the centre panel disassembly to begin at <i>address</i>.</p>
<p>ex{it} [<i>expression</i>]</p>
<p>Exit the emulator immediately, using the exit code resulting from the evaluation of <i>expression</i>, or 0 if <i>expression</i> is omitted.</p>
<p>fi{nish}</p>
<p>Exit from the current CALL or equivalent. This isn't infallible: it works by setting a temporary breakpoint at the current contents of the stack pointer, so will not function correctly if the code returns to some other point or plays with its stack in other ways. Also, setting this breakpoint doesn't disable other breakpoints, which may trigger before this one. In that case, the temporary breakpoint remains, and the `continue' command can be used to return to it.</p>
<p>i{gnore} <i>id count</i></p>
<p>Do not trigger the next <i>count</i> times that breakpoint <i>id</i> would have triggered.</p>
<p>n{ext}</p>
<p>Step to the opcode following the current one. As with the `finish' command, this works by setting a temporary breakpoint at the next opcode, so is not infallible.</p>
<p>o{ut} <i>port value</i></p>
<p>Write <i>value</i> to IO port <i>port</i>.</p>
<p>pr{int} <i>expression</i></p>
<p>Print the value of <i>expression</i> to standard output.</p>
<p>se{t} <i>address value</i></p>
<p>Poke <i>value</i> into memory at <i>address</i>.</p>
<p>se{t} $<i>variable</i> <i>value</i></p>
<p>Set the value of the debugger variable <i>variable</i> to <i>value</i>.</p>
<p>se{t} <i>area</i>:<i>detail</i> <i>value</i></p>
<p>Set the value of the system variable <i>area</i>:<i>detail</i> to <i>value</i>. The available system variables are listed below.</p>
<p>s{tep}</p>
<p>Equivalent to the <i>Single Step</i> button.</p>
<p>t{breakpoint} [<i>options</i>]</p>
<p>This is the same as the `breakpoint' command in its various forms, except that the breakpoint is temporary: it will trigger once and once only, and then be removed.</p>
<p>Addresses can be specified in one of two forms: either an absolute addresses, specified by an integer in the range 0x0000 to 0xFFFF or as a `<i>source</i>:<i>page</i>:<i>offset</i>' combination, which refers to a location <i>offset</i> bytes into memory bank <i>page</i>, independent of where that bank is currently paged into memory. RAM and ROM pages are indicated, respectively, by `<i>RAM</i>' and `<i>ROM</i>' sources (e.g. offset 0x1234 in ROM 1 is specified as `<i>ROM:1:0x1234</i>'). Other available sources are: `<i>Betadisk</i>', `<i>Didaktik 80 RAM</i>', `<i>Didaktik 80 ROM</i>', `<i>DISCiPLE RAM</i>', `<i>DISCiPLE ROM</i>', `<i>DivIDE EPROM</i>', `<i>DivIDE RAM</i>', `<i>DivMMC EPROM</i>', `<i>DivMMC RAM</i>', `<i>If1</i>', `<i>If2</i>', `<i>Multiface RAM</i>', `<i>Multiface ROM</i>', `<i>Opus RAM</i>', `<i>Opus ROM</i>', `<i>PlusD RAM</i>', `<i>PlusD ROM</i>', `<i>SpeccyBoot</i>', `<i>Spectranet</i>', `<i>Timex Dock</i>', `<i>Timex EXROM</i>', `<i>uSource</i>', `<i>uSpeech</i>', `<i>ZXATASP</i>' and `<i>ZXCF</i>'. Please, note that spaces in memory sources should be escaped, e.g., `break Didaktik\ 80\ ROM:0:0x1234'. The 48K machines are treated as having a permanent mapping of page 5 at 0x4000, page 2 at 0x8000 and page 0 at 0xC000; the 16K Spectrum is treated as having page 5 at 0x4000 and no page at 0x8000 and 0xC000.</p>
<p>Anywhere the debugger is expecting a numeric value, except where it expects a breakpoint id, you can instead use a numeric expression, which uses a restricted version of C's syntax; exactly the same syntax is used for conditional breakpoints, with `0' being false and any other value being true. In numeric expressions, you can use integer constants (all calculations are done in integers), system variables, debugger variables, parentheses, the standard five numeric operations (`+', `-', `*', `/' and `%'), the shift operators `&lt;&lt;' and `&gt;&gt;', the (non-)equality operators `==' and `!=', the comparison operators `&gt;', `&lt;', `&gt;=' and `&lt;=', bitwise and (`&amp;'), or (`|') and exclusive or (`^') and logical and (`&amp;&amp;') and or (`||'). Square brackets (`[' and `]') can be used to dereference a value; for example `[0x4000]' will give the value of the first byte of the screen.</p>
<p>System variables are specified via an `<i>area</i>:<i>detail</i>' syntax. The available system variables are:</p>
<p>ay:current</p>
<p>The current AY-3-8912 register.</p><p>divmmc:control</p><p>The last byte written to DivMMC control port.</p><p>spectrum:frames</p><p>The frame count since reset. Note that this variable can only be read, not written to.</p><p>tape:microphone</p><p>The current level of the tape input connected to the `EAR' port. Note that this variable can only be read, not written to.</p><p>ula:last</p><p>The last byte written to the ULA. Note that this variable can only be read, not written to.</p><p>ula:mem1ffd</p><p>The last byte written to memory control port used by the ZX Spectrum +2A/3; normally addressed at 0x1ffd, hence the name.</p><p>ula:mem7ffd</p><p>The last byte written to primary memory control port used by the ZX Spectrum 128 and later; normally addressed at 0x7ffd, hence the name.</p><p>ula:tstates</p><p>The number of tstates since the last interrupt.</p><p>z80: <i>register name</i></p><p>The value of the specified register. Both 8-bit registers and 16-bit register pairs are supported. The MEMPTR / WZ hidden register is also supported. The (presumable) Q hidden register is also supported.</p><p>z80:im</p><p>The current interrupt mode of the Z80.</p><p>z80:iff1
<br/>
z80:iff2</p><p>1 if the specified interrupt flip-flop is currently set, or 0 if it is not set.</p> <h2>THE POKE FINDER</h2>
<p>The `poke finder' is a tool which is designed to make the task of finding (infinite lives etc.) pokes for games a bit easier: it is similar to the `Lifeguard' utility which was available for use with the Multiface. It works by maintaining a list of locations in which the current number of lives (etc.) may be stored, and having the ability to remove from that list any locations which don't contain a specified value.</p>
<p>The poke finder dialog contains an entry box for specifying the value to be searched for, a count of the current number of possible locations and, if there are less than 20 possible locations, a list of the possible locations (in `page:offset' format). The five buttons act as follows:</p>
<p><i>Incremented</i></p>
<p>Remove from the list of possible locations all addresses which have not been incremented since the last search.</p>
<p><i>Decremented</i></p>
<p>Remove from the list of possible locations all addresses which have not been decremented since the last search.</p>
<p><i>Search</i></p>
<p>Remove from the list of possible locations all addresses which do not contain the value specified in the `Search for' field.</p>
<p><i>Reset</i></p>
<p>Reset the poke finder so that all locations are considered possible.</p>
<p><i>Close</i></p>
<p>Close the dialog. Note that this does not reset the current state of the poke finder.</p>
<p>Double-clicking on an entry in the list of possible locations will cause a breakpoint to be set to trigger whenever that location is written to.</p>
<p>An example of how to use this may make things a bit clearer. We'll use the 128K version of Gryzor. Load the game, define keys to suit and start playing. Immediately pause the game and bring up the poke finder dialog. We note that we currently have 6 lives, so enter `6' into the `Search for' field and click `Search'. This reduces the number of possible locations to around 931 (you may get a slightly different number depending on exactly when you paused the game). Play along a bit and then (deliberately) lose a life. Pause the game again. As we now have 5 lives, replace the `6' in the `Search for' field with a `5' and click `Search' again. This then reduces the list of possible locations to just one: page 2, offset 0x00BC. This is the only location in memory which stored `6' when we had 6 lives and `5' when we had 5 lives, so its pretty likely that this is where the lives count is stored. Double-clicking on the `2:0x00BC' entry in the dialog will set the appropriate breakpoint (you may wish to open the debugger at this point to confirm this). Play along a bit more. When you next lose a life, emulation is stopped with PC at 0x91CD. Scrolling up a few addresses in the debugger's disassembly pane shows a value was loaded from 0x80BC (our hypothetical lives counter), decremented and then stored again to 0x80BC, which looks very much like the code to reduce the number of lives. We can now use the debugger to replace the decrement with a NOP (`set 0x91c9 0'), and playing the game some more after this reveals that this has worked and we now have infinite lives.</p> <h2>THE POKE MEMORY</h2>
<p>Fuse supports multiface POKEs, allowing to modify specific memory addresses in order to cheat (infinite lives, infinite ammo, etc.).</p>
<p>The `poke memory' dialog contains a list of recently loaded POKEs and some entry boxes for adding custom POKEs:</p>
<p><i>Bank</i></p>
<p>Sets the 128K memory bank (values `0' to `7') or the current memory mapping (value `8' or blank).</p>
<p><i>Address</i></p>
<p>Memory address to modify. Values in range 16384 to 65535 for 48K memory mode or 0 to 65535 for 128K memory banks. GTK UI also accepts hex addresses.</p>
<p><i>Value</i></p>
<p>New value for the former address, in range 0 to 255. Value 256 means “Prompt to the user later”.</p>
<p>It is possible to load POKEs from an external file using the <i>File, Open...</i> menu option or the drag-and-drop functionality in the GTK and Win32 UIs. After loading a snapshot or tape, Fuse will try to automatically locate a POK file with the same file name. This means that if we open `GAME.TAP', then Fuse will try to open `GAME.POK' and `POKES/GAME.POK'. See <i>http://www.worldofspectrum.org/POKformat.txt</i> for more details about this file format.</p>
<p>POKEs loaded in the list can be activated or deactivated as the user wants and will remain in memory until a machine reset.</p> <h2>THE .DSK FORMAT</h2>
<p>In general, disk images for the +3 Spectrum are thought of as being in DSK format. However, this is actually a slight oversimplification; there are in fact <i>two</i> similar, but not identical, DSK formats. (The difference can be seen by doing `<b>head -1</b> <i>dskfile</i>': one format will start `MV - CPCEMU' and the other will start `EXTENDED').</p>
<p>Fuse supports both the `CPCEMU' and `EXTENDED' formats.</p> <h2>BETA 128 EMULATION</h2>
<p>Fuse supports Betadisk emulation in its Pentagon and Scorpion emulation, and also under 48K, TC2048, 128K and +2 (but not +2A) emulation if the <i>Beta 128 interface</i> option from the <i>Options, Peripherals, Disk...</i> dialog is enabled. When that option is used in 48K or TC2048 emulation the <i>Beta 128 auto-boot in 48K machines</i> option additionally controls whether the machine boots directly into the TR-DOS system. See the <b>DISK FILE FORMATS</b> section for more details on supported disk file formats.</p> <h2>CURRAH µSPEECH</h2>
<p>Currah µSpeech interface is an allophone speech synthesiser. This interface use a SP0256-AL2 chip that has an internal ROM with commands to make english allophones. Fuse needs this ROM named as sp0256-al2.rom in your ROMs directory and its CRC-32 is b504ac15.</p>
<p>An alternative authorised ROM is distributed by Joe Zbiciak with CRC-32 df8de0b0. In this case, bit ordering in data bytes is reversed and need to be adjusted.</p> <h2>OPUS DISCOVERY EMULATION</h2>
<p>By default, Fuse emulates the Opus Discovery interface with the optional 2k RAM expansion and a second 40 track single sided disk drive. See the <b>DISK FILE FORMATS</b> section for more details on supported disk file formats. The Opus Discovery's printer port is also emulated for output only. (See the <b>PRINTER EMULATION</b> section for more details.) The Opus Discovery may only be used with 16K, 48K, 128K, TC2048 and +2 (not +2A) emulation. To access disks, use the same syntax as Interface 1 and Microdrives.</p> <h2>+D EMULATION</h2>
<p>Fuse supports emulating the +D disk and printer interface. See the <b>DISK FILE FORMATS</b> section for more details on supported disk file formats. The +D's printer port is emulated. (See the <b>PRINTER EMULATION</b> section for more details.) The +D may only be used with 48K, 128K and +2 (not +2A) emulation. To access disks, you will first need to load G+DOS, by inserting a disk containing the DOS file (+SYS) and entering “RUN”. Once DOS is loaded, you can load to/from +D disks by prefixing filenames with `d<i>n</i>' where `<i>n</i>' is the number of the drive in use. For example, `<i>LOAD d1&quot;myfile&quot;</i>' would load the file named `myfile' from the emulated drive 1. Microdrive syntax may also be used.</p>
<p>To save a snapshot, choose the <i>Machine, NMI</i> menu option, and then press `4' to save a 48K snapshot, or `5' to save a 128K snapshot. When saving a 128K snapshot, you must then press Y or N to indicate whether the screen changed while saving the snapshot, to finish saving. You can also choose `3' to save a screenshot to disk. Holding Caps Shift together with any of these options will cause the +D to save to the `other' drive to the one used last.</p>
<p>Options `1' and `2' allow screenshots to be printed (in monochrome, in normal and large formats respectively) if printer emulation is enabled. For saving and loading of snapshots, and saving of screenshots to disk, G+DOS must be loaded first, but printing of screenshots can be performed without loading G+DOS.</p>
<p>Finally, `X' will return from the NMI menu.</p> <h2>DIDAKTIK 80 EMULATION</h2>
<p>Fuse supports Didaktik 80 (and Didaktik 40) emulation. It emulates the original version of the Didaktik 80, running MDOS 1 and with a WD2797 floppy controller. See the <b>DISK FILE FORMATS</b> section for more details on supported disk file formats. The Didaktik 80 may only be used with 16K, 48K and TC2048 emulation. To press the Didaktik 80's `SNAP' button, choose the <i>Machine, Didaktik SNAP</i> menu option.</p> <h2>DISCIPLE EMULATION</h2>
<p>Fuse supports emulating the DISCiPLE disk and printer interface, although it does not currently support emulation of the Sinclair Network, or support emulation of a DISCiPLE attached to a 128K machine. See the <b>DISK FILE FORMATS</b> section for more details on supported disk file formats, which are the same as for +D emulation as described above. The DISCiPLE's printer port is emulated. (See the <b>PRINTER EMULATION</b> section for more details.) The DISCiPLE may only be used with 48K emulation at present. To access disks, you will first need to load GDOS, by inserting a disk containing the DOS file (SYS) and entering “RUN”. Once DOS is loaded, you can load to/from DISCiPLE disks by prefixing filenames with `d<i>n</i>' where `<i>n</i>' is the number of the drive in use. For example, `<i>LOAD d1&quot;myfile&quot;</i>' would load the file named `myfile' from the emulated drive 1. Microdrive syntax may also be used.</p>
<p>Snapshots can be saved in a similar manner to that of the +D as described above, but note that GDOS on the DISCiPLE contains a bug which causes corruption as soon as the NMI button is pressed, affecting saving of snapshots, and also loading of snapshots that were originally saved with a +D or SAM Coupé. This will cause corruption even when a screenshot is printed, or if the menu is never even entered in the first place (due to Caps Shift not being pressed down, as is required for the DISCiPLE), provided that GDOS is loaded. This bug is not present in G+DOS on the +D. (Note: this was caused by saving/restoring the AF register twice in the NMI handler, where both AF and the AF' shadow register should have been saved/restored.)</p>
<p>The NMI button works slightly differently on the DISCiPLE than on the +D. Caps Shift must be held down whilst pressing the NMI button, and there is no `X' option to exit the menu. Also, printing of screenshots requires GDOS to be loaded. Depending on the UI that you're using, holding down Caps Shift whilst choosing the <i>Machine, NMI</i> menu option may be slightly tricky, or even impossible. For the GTK UI, ensure that the Shift key is held before entering on the <i>Machine</i> menu. For the widget UI, it does not seem possible to perform this action.</p> <h2>DISK FILE FORMATS</h2>
<p>Fuse supports several disk image formats in its +D, Didaktik, DISCiPLE and Beta 128 emulation.</p>
<p>For reading:</p>
<p><i>.UDI</i></p>
<p>Ultra Disk Image; for specification please see <i>http://faqwiki.zxnet.co.uk/wiki/UDI_format</i> or <i>http://zxmak.chat.ru/docs.htm</i></p><p>This is the only image format which can store all the relevant information of the recorded data on a magnetic disk, so it can be used for any <i>non standard</i> disk format. Fuse can read all extended track types too (mixed FM/MFM, or tracks with `WEAK' data or even compressed tracks too).</p> <p><i>.FDI</i></p>
<p>UKV Spectrum Debugger disk image format.</p>
<p><i>.MGT</i> <i>.IMG</i></p>
<p>DISCiPLE/+D file formats.</p>
<p><i>.SAD</i></p>
<p>For compatibility with SAM Coupé disk images using these formats. Note that SAM Coupé `.DSK' images share the same format as `.MGT'.</p>
<p><i>.D80</i> <i>.D40</i></p>
<p>Didaktik 80 and Didaktik 40 file formats.</p>
<p><i>.TRD</i></p>
<p>TR-DOS disk image. TRD and SCL sectors are loaded interleaved, therefore you might experience problems with TR-DOS ROMs that use the turbo format (sequential sectors); for detailed information please see <i>http://web.archive.org/web/20070808150548/http://www.ramsoft.bbk.org/tech/tr-info.zip</i></p>
<p><i>.SCL</i></p>
<p>A simple archive format for TR-DOS disk files. For specification please see <i>http://www.zx-modules.de/fileformats/sclformat.html</i></p>
<p><i>.TD0</i></p>
<p>Teledisk image format; Fuse supports only files which do not use the “Advanced Compression” option. Detailed description found in <i>http://www.classiccmp.org/dunfield/img54306/td0notes.txt</i> and <i>https://web.archive.org/web/20130116072335/http://www.fpns.net/willy/wteledsk.htm</i></p>
<p><i>.DSK</i></p>
<p>CPC disk image format; Fuse supports the plain old and the new extended CPC format too. Further information please see the <b>THE .DSK FORMAT</b> section and the CPCEMU manual section 7.7.1 <i>http://www.cpc-emu.org/linux/cpcemu_e.txt</i> or the <i>http://www.cpctech.org.uk/docs/extdsk.html</i></p>
<p><i>.OPD</i> <i>.OPU</i></p>
<p>Opus Discovery file formats.</p>
<p>Fuse supports most of the above formats for writing: <i>.UDI .FDI .MGT .IMG .SAD .D80 .D40 .TRD .SCL .OPD .OPU .DSK</i> (only the old CPC format).</p>
<p>You can save disk images with any output format, just select the appropriate extension. (e.g. `<i>elite3.udi</i>' to save as an UDI file). If the appropriate libraries were available when <i><a href="/docs/linux/man/3-libspectrum/">libspectrum</a></i>(3) was compiled, than Fuse will try to create UDI images with compressed tracks to save disk space. There is a <i>.LOG</i> `image' format for debugging purpose. This is a plain text file that contains three dumps of the loaded disk image at different details. Not all image formats can store all disk images. You cannot save a disk image with an inappropriate format that loses some information (e.g. variable track length or sector length).</p> <h2>WEAK DISK DATA</h2>
<p>Some copy protections have what is described as `weak/random' data. Each time the sector is read one or more bytes will change, the value may be random between consecutive reads of the same sector. Two disk image formats (Extended DSK and UDI) can store this type of data. Fuse can read and use weak sector data from EDSK and UDI files when present, and can save back weak sector data to UDI image format.</p> <h2>MOVIE RECORDING</h2>
<p>Fuse can save movies with sound in a specific file format (FMF). This recording is very fast, and has a moderate size, but you need to use the <i>fmfconv</i>(1) program in <i><a href="/docs/linux/man/1-fuse-utils/">fuse-utils</a></i>(1) to convert into regular video and/or audio files. The <b>--movie-compr</b> option allows you to set the compression level to None, Lossless or High. If <i><a href="/docs/linux/man/3-zlib/">zlib</a></i>(3) is not available, only None is valid. The default when Zlib is available is Lossless. Recording a movie may slow down emulation, if you experience performance problems, you can try to set compression to None.</p>
<p>Fuse records every displayed frame, so by default the recorded file has about 50 video frame per second. A standard video has about 24–30/s framerate, so if you set <i>Options/General/Frame rate 1:n</i> or the equivalent <b>--rate</b> command line option to 2 than recording frame rate reduces about 25/s. The exact frame rate depends on the Z80 clock frequency which varies depending on the specific emulated machine.</p>
<p>Note: You can see all of the “gfx” effects only if the Fuse frame rate option is set to 1, but in most cases you can safely use 2. Also, movie recording stops if the emulated machine is changed.</p>
<p>The recorded sound sampling rate and the channel number is equal with the Fuse generated sound sampling rate (44100 Hz by default) and channel number (mono by default). The common sampling frequencies in standard video files are 44100 Hz and 48000 Hz. If you use <b>--sound-freq</b> command line option you can change the frequency.</p>
<p>You can record stereo sound if you use <i>AY stereo separation</i> or the equivalent <b>--separation</b> command line switch.</p>
<p>You can use <i>fmfconv</i>(1) to convert recorded movie file into a standard video file.</p>
<p><b>Examples</b></p>
<p><b>fuse --movie-start output.fmf --rate 2 --sound-freq 44100</b> <b>--separation ACB</b></p>
<p>start video recording about 25/s video frame rate and 44100 Hz sampling frequency stereo sound default compression level.</p> <h2>COMPRESSED FILES</h2>
<p>Assuming the appropriate libraries were available when <i><a href="/docs/linux/man/3-libspectrum/">libspectrum</a></i>(3) was compiled, snapshots, tape images, dock cartridges and input recording files (RZX) can be read from files compressed with <i><a href="/docs/linux/man/3-bzip2/">bzip2</a></i>(3), <i><a href="/docs/linux/man/3-gzip/">gzip</a></i>(3) or <i>zip</i>(3) just as if they were uncompressed. In the zip case, only the first supported file found inside the archive is loaded. There is currently no support for reading compressed +3, DISCiPLE/+D or Beta disk images.</p> <h2>BUGS</h2>
<p>The poke finder can't search outside `normal' RAM.</p>
<p>The libao file output devices not work properly with the GTK UI. No error reporting, but the created file does not contain any sound data. If you use a `weak' machine alsa09 makes a lot of clicks and pops and will output `<i>ALSA: underrun, at least 0ms.</i>' error messages.</p> <h2>FILES</h2>
<p><i>$XDG_CONFIG_HOME/fuse-emulator/fuserc</i></p>
<p>On Unix systems this is the per-user configuration file of Fuse. Writing configuration always goes to the XDG location.</p>
<p><i>~/.config/fuse-emulator/fuserc</i></p>
<p>If $XDG_CONFIG_HOME is unset, this is the location of the configuration file.</p>
<p><i>$HOME/.fuserc</i></p>
<p>If neither of previous files exist, reading falls back to this file as it was the default location until Fuse 1.7.0.</p>
<p><i>%USERPROFILE%\fuse.cfg</i></p>
<p>On Windows system this is the per-user configuration file of Fuse.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-bzip2/">bzip2</a></i>(3), <i>fmfconv</i>(1), <i><a href="/docs/linux/man/1-fuse-utils/">fuse-utils</a></i>(1), <i><a href="/docs/linux/man/3-gzip/">gzip</a></i>(3), <i><a href="/docs/linux/man/3-libspectrum/">libspectrum</a></i>(3), <i><a href="/docs/linux/man/1-ogg123/">ogg123</a></i>(1), <i>xspect</i>(1), <i>xzx</i>(1), <i>zip</i>(3).</p>
<p>The comp.sys.sinclair Spectrum FAQ, at <br/> <i>http://www.worldofspectrum.org/faq/index.html</i>.</p> <h2>AUTHOR</h2>
<p>Philip Kendall (philip-fuse@shadowmagic.org.uk).</p>
<p>Matan Ziv-Av wrote the SVGAlib and framebuffer UIs, the glib replacement code, and did some work on the OSS-specific sound code and the original widget UI code.</p>
<p>Russell Marks wrote the sound emulation and OSS-specific sound code, the joystick emulation, some of the printer code, and the original version of this man page.</p>
<p>John Elliott's lib765 and libdsk libraries were used for the original +3 disk and disk image support.</p>
<p>Ian Collier wrote the ZX Printer emulation (for xz80).</p>
<p>Darren Salt wrote the original versions of the code for +3 emulation, SLT support, MITSHM support (for the Xlib UI), TZX raw data blocks, RZX embedded snapshots and compression, the Kempston mouse emulation and made many improvements to the widget code.</p>
<p>Alexander Yurchenko wrote the OpenBSD/Solaris-specific sound code.</p>
<p>Fredrick Meunier wrote the TC2048, TS2068, Pentagon and Spectrum SE support, the CoreAudio sound code, as well as maintaining the OS X port and importing the graphics filter code.</p>
<p>Ludvig Strigeus and The ScummVM project wrote the original graphics filter code.</p>
<p>Dmitry Sanarin wrote the original Beta disk interface emulation (for Glukalka).</p>
<p>Witold Filipczyk wrote the TC2068 support.</p>
<p>Matthew Westcott wrote the AY logging code and the DivIDE emulation.</p>
<p>Marek Januszewski wrote various bits of code to make Fuse work under Win32, including the DirectDraw user interface.</p>
<p>Sergio Baldoví made many improvements to the Win32 UI.</p>
<p>Stuart Brady wrote the DISCiPLE and +D emulation, Scorpion emulation and the HP-UX sound code.</p>
<p>Garry Lancaster wrote the 8-bit IDE, ZXATASP and ZXCF interface emulations.</p>
<p>Gergely Szasz wrote the Interface 1, Microdrive emulation and Didaktik 80 emulation, the PAL TV scalers, the TV 3x scaler, the movie logging code, the ALSA and libao sound code, the µPD765 disk controller used in the +3 and made many improvements to the widget code.</p>
<p>Michael D Wynne wrote the original Opus disk interface emulation (for EightyOne).</p>
<p>Patrik Persson wrote the SpeccyBoot emulation.</p>
