---
title: "crispy-doom.cfg(5)"
name: "crispy-doom-cfg"
section: "5"
letter: "c"
url: "/docs/linux/man/5-crispy-doom-cfg/"
description: "crispy-doom.cfg – Crispy Doom configuration file"
---

<p>crispy-doom.cfg – Crispy Doom configuration file</p> <h2>DESCRIPTION</h2>
<p><i>crispy-doom.cfg</i> is a configuration file for <b>crispy-doom</b>(6). This file acts as an auxiliary configuration file; the main configuration options are stored in <b>default.cfg</b>, which contains the same configuration options as Vanilla Doom (for compatibility). <i>crispy-doom.cfg</i> contains configuration options that are specific to Crispy-Doom only.</p>
<p><i>crispy-doom.cfg</i> is normally stored in the user's home directory, as <i>~/.local/share/crispy-doom/crispy-doom.cfg</i>. The path can be overridden using the <b>XDG_DATA_HOME</b> environment variable (see the XDG Base Directory Specification).</p>
<p>The <b>crispy-doom-setup</b>(6) tool provides a simple to use front-end for editing <i>crispy-doom.cfg</i>.</p> <h2>FILE FORMAT</h2>
<p>The file format is the same as that used for <b>default.cfg</b>(5).</p> <h2>CONFIGURATION VARIABLES</h2>
<dl> 
<dt><b>video_driver</b></dt> 
<dd>Name of the SDL video driver to use. If this is an empty string, the default video driver is used.</dd> 
<dt><b>window_position</b></dt> 
<dd>Position of the window on the screen when running in windowed mode. Accepted values are: &quot;&quot; (empty string) - don't care, &quot;center&quot; - place window at center of screen, &quot;x,y&quot; - place window at the specified coordinates.</dd> 
<dt><b>fullscreen</b></dt> 
<dd>If non-zero, the game will run in full screen mode. If zero, the game will run in a window.</dd> 
<dt><b>video_display</b></dt> 
<dd>Index of the display on which the game should run. This has no effect if running in windowed mode (fullscreen=0) and window_position is not set to &quot;center&quot;.</dd> 
<dt><b>aspect_ratio_correct</b></dt> 
<dd>If non-zero, the screen will be stretched vertically to display correctly on a square pixel video mode.</dd> 
<dt><b>smooth_pixel_scaling</b></dt> 
<dd>If non-zero, the screen will have smooth scaling.</dd> 
<dt><b>integer_scaling</b></dt> 
<dd>If non-zero, forces integer scales for resolution-independent rendering.</dd> 
<dt><b>window_width</b></dt> 
<dd>Window width when running in windowed mode.</dd> 
<dt><b>window_height</b></dt> 
<dd>Window height when running in windowed mode.</dd> 
<dt><b>fullscreen_width</b></dt> 
<dd>Width for screen mode when running fullscreen. If this and fullscreen_height are both set to zero, we run fullscreen as a desktop window that covers the entire screen, rather than ever switching screen modes. It should usually be unnecessary to set this value.</dd> 
<dt><b>fullscreen_height</b></dt> 
<dd>Height for screen mode when running fullscreen. See documentation for fullscreen_width.</dd> 
<dt><b>force_software_renderer</b></dt> 
<dd>If non-zero, force the use of a software renderer. For use on systems lacking hardware acceleration.</dd> 
<dt><b>max_scaling_buffer_pixels</b></dt> 
<dd>Maximum number of pixels to use for intermediate scaling buffer. More pixels mean that the screen can be rendered more precisely, but there are diminishing returns on quality. The default limits to 16,000,000 pixels, which is enough to cover 4K monitor standards.</dd> 
<dt><b>startup_delay</b></dt> 
<dd>Number of milliseconds to wait on startup after the video mode has been set, before the game will start. This allows the screen to settle on some monitors that do not display an image for a brief interval after changing video modes.</dd> 
<dt><b>show_endoom</b></dt> 
<dd>If non-zero, the ENDOOM text screen is displayed when exiting the game. If zero, the ENDOOM screen is not displayed.</dd> 
<dt><b>show_diskicon</b></dt> 
<dd>If non-zero, a disk activity indicator is displayed when data is read from disk. If zero, the disk activity indicator is not displayed.</dd> 
<dt><b>png_screenshots</b></dt> 
<dd>If non-zero, save screenshots in PNG format. If zero, screenshots are saved in PCX format, as Vanilla Doom does.</dd> 
<dt><b>mouse_acceleration_y</b></dt> 
<dd>Vertical mouse acceleration factor. When the speed of mouse movement exceeds the threshold value (mouse_threshold), the speed is multiplied by this value.</dd> 
<dt><b>mouse_threshold_y</b></dt> 
<dd>Vertical mouse acceleration threshold. When the speed of mouse movement exceeds this threshold value, the speed is multiplied by an acceleration factor (mouse_acceleration).</dd> 
<dt><b>snd_samplerate</b></dt> 
<dd>Sound output sample rate, in Hz. Typical values to use are 11025, 22050, 44100 and 48000.</dd> 
<dt><b>snd_cachesize</b></dt> 
<dd>Maximum number of bytes to allocate for caching converted sound effects in memory. If set to zero, there is no limit applied.</dd> 
<dt><b>snd_maxslicetime_ms</b></dt> 
<dd>Maximum size of the output sound buffer size in milliseconds. Sound output is generated periodically in slices. Higher values might be more efficient but will introduce latency to the sound output. The default is 28ms (one slice per tic with the 35fps timer).</dd> 
<dt><b>snd_pitchshift</b></dt> 
<dd>If non-zero, sound effects will have their pitch varied up or down by a random amount during play. If zero, sound effects play back at their default pitch.</dd> 
<dt><b>snd_musiccmd</b></dt> 
<dd>External command to invoke to perform MIDI playback. If set to the empty string, SDL_mixer's internal MIDI playback is used. This only has any effect when snd_musicdevice is set to General MIDI output.</dd> 
<dt><b>snd_dmxoption</b></dt> 
<dd>Value to set for the DMXOPTION environment variable. If this contains &quot;-opl3&quot;, output for an OPL3 chip is generated when in OPL MIDI playback mode.</dd> 
<dt><b>opl_io_port</b></dt> 
<dd>The I/O port to use to access the OPL chip. Only relevant when using native OPL music playback.</dd> 
<dt><b>use_libsamplerate</b></dt> 
<dd>Controls whether libsamplerate support is used for performing sample rate conversions of sound effects. Support for this must be compiled into the program. If zero, libsamplerate support is disabled. If non-zero, libsamplerate is enabled. Increasing values roughly correspond to higher quality conversion; the higher the quality, the slower the conversion process. Linear conversion = 1; Zero order hold = 2; Fast Sinc filter = 3; Medium quality Sinc filter = 4; High quality Sinc filter = 5.</dd> 
<dt><b>libsamplerate_scale</b></dt> 
<dd>Scaling factor used by libsamplerate. This is used when converting sounds internally back into integer form; normally it should not be necessary to change it from the default value. The only time it might be needed is if a PWAD file is loaded that contains very loud sounds, in which case the conversion may cause sound clipping and the scale factor should be reduced. The lower the value, the quieter the sound effects become, so it should be set as high as is possible without clipping occurring.</dd> 
<dt><b>autoload_path</b></dt> 
<dd>Full path to a directory in which WAD files and dehacked patches can be placed to be automatically loaded on startup. A subdirectory of this directory matching the IWAD name is checked to find the files to load.</dd> 
<dt><b>music_pack_path</b></dt> 
<dd>Full path to a directory containing configuration files for substitute music packs. These packs contain high quality renderings of game music to be played instead of using the system's built-in MIDI playback.</dd> 
<dt><b>fsynth_chorus_active</b></dt> 
<dd>If 1, activate the FluidSynth chorus effects module. If 0, no chorus will be added to the output signal.</dd> 
<dt><b>fsynth_chorus_depth</b></dt> 
<dd>Specifies the modulation depth of the FluidSynth chorus. Default is 5.0, range is 0.0 to 256.0.</dd> 
<dt><b>fsynth_chorus_level</b></dt> 
<dd>Specifies the output amplitude of the FluidSynth chorus signal. Default is 0.35, range is 0.0 to 10.0.</dd> 
<dt><b>fsynth_chorus_nr</b></dt> 
<dd>Sets the voice count of the FluidSynth chorus signal. Default is 3, range is 0 to 99.</dd> 
<dt><b>fsynth_chorus_speed</b></dt> 
<dd>Sets the FluidSynth chorus modulation speed in Hz. Default is 0.3, range is 0.1 to 5.0.</dd> 
<dt><b>fsynth_midibankselect</b></dt> 
<dd>This setting defines how FluidSynth interprets Bank Select messages. The default is &quot;gs&quot;. Other possible values are &quot;gm&quot;, &quot;xg&quot; and &quot;mma&quot;.</dd> 
<dt><b>fsynth_polyphony</b></dt> 
<dd>Sets the number of FluidSynth voices that can be played in parallel. Default is 256, range is 1 - 65535.</dd> 
<dt><b>fsynth_reverb_active</b></dt> 
<dd>If 1, activate the FluidSynth reverb effects module. If 0, no reverb will be added to the output signal.</dd> 
<dt><b>fsynth_reverb_damp</b></dt> 
<dd>Sets the amount of FluidSynth reverb damping. Default is 0.4, range is 0.0 to 1.0.</dd> 
<dt><b>fsynth_reverb_level</b></dt> 
<dd>Sets the FluidSynth reverb amplitude. Default is 0.15, range is 0.0 - 1.0.</dd> 
<dt><b>fsynth_reverb_roomsize</b></dt> 
<dd>Sets the room size(i.e. amount of wet) FluidSynth reverb. Default is 0.6, range is 0.0 - 1.0.</dd> 
<dt><b>fsynth_reverb_width</b></dt> 
<dd>Sets the stereo spread of the FluidSynth reverb signal. Default is 0.4, range is 0.0 - 100.0.</dd> 
<dt><b>fsynth_gain</b></dt> 
<dd>Fine tune the FluidSynth output level. Default is 1.0, range is 0.0 - 10.0.</dd> 
<dt><b>fsynth_sf_path</b></dt> 
<dd>Full path to a soundfont file to use with FluidSynth MIDI playback.</dd> 
<dt><b>timidity_cfg_path</b></dt> 
<dd>Full path to a Timidity configuration file to use for MIDI playback. The file will be evaluated from the directory where it is evaluated, so there is no need to add &quot;dir&quot; commands into it.</dd> 
<dt><b>gus_patch_path</b></dt> 
<dd>Path to GUS patch files to use when operating in GUS emulation mode.</dd> 
<dt><b>gus_ram_kb</b></dt> 
<dd>Number of kilobytes of RAM to use in GUS emulation mode. Valid values are 256, 512, 768 or 1024.</dd> 
<dt><b>winmm_midi_device</b></dt> 
<dd>MIDI device for native Windows MIDI.</dd> 
<dt><b>winmm_complevel</b></dt> 
<dd>Compatibility level for native Windows MIDI, default 1. Valid values are 0 (Vanilla), 1 (Standard), 2 (Full).</dd> 
<dt><b>winmm_reset_type</b></dt> 
<dd>Reset device type for native Windows MIDI, default 1. Valid values are 0 (None), 1 (GM Mode), 2 (GS Mode), 3 (XG Mode).</dd> 
<dt><b>winmm_reset_delay</b></dt> 
<dd>Reset device delay for native Windows MIDI, default 0, median value 100 ms.</dd> 
<dt><b>vanilla_savegame_limit</b></dt> 
<dd>If non-zero, the Vanilla savegame limit is enforced; if the savegame exceeds 180224 bytes in size, the game will exit with an error. If this has a value of zero, there is no limit to the size of savegames.</dd> 
<dt><b>vanilla_demo_limit</b></dt> 
<dd>If non-zero, the Vanilla demo size limit is enforced; the game exits with an error when a demo exceeds the demo size limit (128KiB by default). If this has a value of zero, there is no limit to the size of demos.</dd> 
<dt><b>vanilla_keyboard_mapping</b></dt> 
<dd>If non-zero, the game behaves like Vanilla Doom, always assuming an American keyboard mapping. If this has a value of zero, the native keyboard mapping of the keyboard is used.</dd> 
<dt><b>a11y_sector_lighting</b></dt> 
<dd>If zero, this disables sectors changing their light level.</dd> 
<dt><b>a11y_extra_lighting</b></dt> 
<dd>Amount of extra light to add to the game scene.</dd> 
<dt><b>a11y_weapon_flash</b></dt> 
<dd>If zero, this disables weapon flashes changing the ambient light level and flickering of torches.</dd> 
<dt><b>a11y_weapon_palette</b></dt> 
<dd>If zero, this disables weapon palette changes</dd> 
<dt><b>a11y_weapon_pspr</b></dt> 
<dd>If zero, this disables rendering of weapon flashes sprites.</dd> 
<dt><b>a11y_palette_changes</b></dt> 
<dd>If zero, this disables palette changes upon damage, item pickup, or when wearing the radiation suit.</dd> 
<dt><b>a11y_invul_colormap</b></dt> 
<dd>If zero, this disables colormap changes during invulnerability.</dd> 
<dt><b>player_name</b></dt> 
<dd>Name to use in network games for identification. This is only used on the &quot;waiting&quot; screen while waiting for the game to start.</dd> 
<dt><b>grabmouse</b></dt> 
<dd>If this is non-zero, the mouse will be &quot;grabbed&quot; when running in windowed mode so that it can be used as an input device. When running full screen, this has no effect.</dd> 
<dt><b>novert</b></dt> 
<dd>If non-zero, all vertical mouse movement is ignored. This emulates the behavior of the &quot;novert&quot; tool available under DOS that performs the same function.</dd> 
<dt><b>mouse_acceleration</b></dt> 
<dd>Mouse acceleration factor. When the speed of mouse movement exceeds the threshold value (mouse_threshold), the speed is multiplied by this value.</dd> 
<dt><b>mouse_threshold</b></dt> 
<dd>Mouse acceleration threshold. When the speed of mouse movement exceeds this threshold value, the speed is multiplied by an acceleration factor (mouse_acceleration).</dd> 
<dt><b>mouseb_strafeleft</b></dt> 
<dd>Mouse button to strafe left.</dd> 
<dt><b>mouseb_straferight</b></dt> 
<dd>Mouse button to strafe right.</dd> 
<dt><b>mouseb_turnleft</b></dt> 
<dd>Mouse button to turn left.</dd> 
<dt><b>mouseb_turnright</b></dt> 
<dd>Mouse button to turn right.</dd> 
<dt><b>mouseb_use</b></dt> 
<dd>Mouse button to &quot;use&quot; an object, eg. a door or switch.</dd> 
<dt><b>mouseb_backward</b></dt> 
<dd>Mouse button to move backwards.</dd> 
<dt><b>mouseb_prevweapon</b></dt> 
<dd>Mouse button to cycle to the previous weapon.</dd> 
<dt><b>mouseb_nextweapon</b></dt> 
<dd>Mouse button to cycle to the next weapon.</dd> 
<dt><b>dclick_use</b></dt> 
<dd>If non-zero, double-clicking a mouse button acts like pressing the &quot;use&quot; key to use an object in-game, eg. a door or switch.</dd> 
<dt><b>joystick_guid</b></dt> 
<dd>SDL GUID string indicating the joystick to use. An empty string indicates that no joystick is configured.</dd> 
<dt><b>joystick_index</b></dt> 
<dd>Index of SDL joystick to use; this is only used in the case where multiple identical joystick devices are connected which have the same GUID, to distinguish between devices.</dd> 
<dt><b>use_analog</b></dt> 
<dd>If non-zero, use analog movement when playing with a gamepad.</dd> 
<dt><b>joystick_x_axis</b></dt> 
<dd>Joystick axis to use to for horizontal (X) movement.</dd> 
<dt><b>joystick_x_invert</b></dt> 
<dd>If non-zero, movement on the horizontal joystick axis is inverted.</dd> 
<dt><b>joystick_turn_sensitivity</b></dt> 
<dd>Joystick turn analog sensitivity, specified as a value between 0 and 20.</dd> 
<dt><b>joystick_y_axis</b></dt> 
<dd>Joystick axis to use to for vertical (Y) movement.</dd> 
<dt><b>joystick_y_invert</b></dt> 
<dd>If non-zero, movement on the vertical joystick axis is inverted.</dd> 
<dt><b>joystick_strafe_axis</b></dt> 
<dd>Joystick axis to use to for strafing movement.</dd> 
<dt><b>joystick_strafe_invert</b></dt> 
<dd>If non-zero, movement on the joystick axis used for strafing is inverted.</dd> 
<dt><b>joystick_move_sensitivity</b></dt> 
<dd>Joystick move and strafe analog sensitivity, specified as a value between 0 and 20.</dd> 
<dt><b>joystick_look_axis</b></dt> 
<dd>Joystick axis to use to for looking up and down.</dd> 
<dt><b>joystick_look_invert</b></dt> 
<dd>If non-zero, movement on the joystick axis used for looking is inverted.</dd> 
<dt><b>joystick_look_sensitivity</b></dt> 
<dd>Joystick look analog sensitivity, specified as a value between 0 and 20.</dd> 
<dt><b>joystick_physical_button0</b></dt> 
<dd>The physical joystick button that corresponds to joystick virtual button #0.</dd> 
<dt><b>joystick_physical_button1</b></dt> 
<dd>The physical joystick button that corresponds to joystick virtual button #1.</dd> 
<dt><b>joystick_physical_button2</b></dt> 
<dd>The physical joystick button that corresponds to joystick virtual button #2.</dd> 
<dt><b>joystick_physical_button3</b></dt> 
<dd>The physical joystick button that corresponds to joystick virtual button #3.</dd> 
<dt><b>joystick_physical_button4</b></dt> 
<dd>The physical joystick button that corresponds to joystick virtual button #4.</dd> 
<dt><b>joystick_physical_button5</b></dt> 
<dd>The physical joystick button that corresponds to joystick virtual button #5.</dd> 
<dt><b>joystick_physical_button6</b></dt> 
<dd>The physical joystick button that corresponds to joystick virtual button #6.</dd> 
<dt><b>joystick_physical_button7</b></dt> 
<dd>The physical joystick button that corresponds to joystick virtual button #7.</dd> 
<dt><b>joystick_physical_button8</b></dt> 
<dd>The physical joystick button that corresponds to joystick virtual button #8.</dd> 
<dt><b>joystick_physical_button9</b></dt> 
<dd>The physical joystick button that corresponds to joystick virtual button #9.</dd> 
<dt><b>joystick_physical_button10</b></dt> 
<dd>The physical joystick button that corresponds to joystick virtual button #10.</dd> 
<dt><b>joystick_physical_button11</b></dt> 
<dd>The physical joystick button that corresponds to joystick virtual button #11.</dd> 
<dt><b>joystick_physical_button12</b></dt> 
<dd>The physical joystick button that corresponds to joystick virtual button #12.</dd> 
<dt><b>joystick_physical_button13</b></dt> 
<dd>The physical joystick button that corresponds to joystick virtual button #13.</dd> 
<dt><b>joystick_physical_button14</b></dt> 
<dd>The physical joystick button that corresponds to joystick virtual button #14.</dd> 
<dt><b>joystick_physical_button15</b></dt> 
<dd>The physical joystick button that corresponds to joystick virtual button #15.</dd> 
<dt><b>joystick_physical_button16</b></dt> 
<dd>The physical joystick button that corresponds to joystick virtual button #16.</dd> 
<dt><b>use_gamepad</b></dt> 
<dd>If non-zero, use the SDL_GameController interface instead of the SDL_Joystick interface.</dd> 
<dt><b>gamepad_type</b></dt> 
<dd>Stores the SDL_GameControllerType of the last configured gamepad.</dd> 
<dt><b>joystick_x_dead_zone</b></dt> 
<dd>Joystick x axis dead zone, specified as a percentage of the axis max value.</dd> 
<dt><b>joystick_y_dead_zone</b></dt> 
<dd>Joystick y axis dead zone, specified as a percentage of the axis max value.</dd> 
<dt><b>joystick_strafe_dead_zone</b></dt> 
<dd>Joystick strafe axis dead zone, specified as a percentage of the axis max value.</dd> 
<dt><b>joystick_look_dead_zone</b></dt> 
<dd>Joystick look axis dead zone, specified as a percentage of the axis max value.</dd> 
<dt><b>joyb_strafeleft</b></dt> 
<dd>Joystick virtual button to make the player strafe left.</dd> 
<dt><b>joyb_straferight</b></dt> 
<dd>Joystick virtual button to make the player strafe right.</dd> 
<dt><b>joyb_menu_activate</b></dt> 
<dd>Joystick virtual button to activate the menu.</dd> 
<dt><b>joyb_toggle_automap</b></dt> 
<dd>Joystick virtual button to toggle the automap.</dd> 
<dt><b>joyb_prevweapon</b></dt> 
<dd>Joystick virtual button that cycles to the previous weapon.</dd> 
<dt><b>joyb_nextweapon</b></dt> 
<dd>Joystick virtual button that cycles to the next weapon.</dd> 
<dt><b>key_pause</b></dt> 
<dd>Key to pause or unpause the game.</dd> 
<dt><b>key_menu_activate</b></dt> 
<dd>Key that activates the menu when pressed.</dd> 
<dt><b>key_menu_up</b></dt> 
<dd>Key that moves the cursor up on the menu.</dd> 
<dt><b>key_menu_down</b></dt> 
<dd>Key that moves the cursor down on the menu.</dd> 
<dt><b>key_menu_left</b></dt> 
<dd>Key that moves the currently selected slider on the menu left.</dd> 
<dt><b>key_menu_right</b></dt> 
<dd>Key that moves the currently selected slider on the menu right.</dd> 
<dt><b>key_menu_back</b></dt> 
<dd>Key to go back to the previous menu.</dd> 
<dt><b>key_menu_forward</b></dt> 
<dd>Key to activate the currently selected menu item.</dd> 
<dt><b>key_menu_confirm</b></dt> 
<dd>Key to answer 'yes' to a question in the menu.</dd> 
<dt><b>key_menu_abort</b></dt> 
<dd>Key to answer 'no' to a question in the menu.</dd> 
<dt><b>key_menu_help</b></dt> 
<dd>Keyboard shortcut to bring up the help screen.</dd> 
<dt><b>key_menu_save</b></dt> 
<dd>Keyboard shortcut to bring up the save game menu.</dd> 
<dt><b>key_menu_load</b></dt> 
<dd>Keyboard shortcut to bring up the load game menu.</dd> 
<dt><b>key_menu_volume</b></dt> 
<dd>Keyboard shortcut to bring up the sound volume menu.</dd> 
<dt><b>key_menu_detail</b></dt> 
<dd>Keyboard shortcut to toggle the detail level.</dd> 
<dt><b>key_menu_qsave</b></dt> 
<dd>Keyboard shortcut to quicksave the current game.</dd> 
<dt><b>key_menu_endgame</b></dt> 
<dd>Keyboard shortcut to end the game.</dd> 
<dt><b>key_menu_messages</b></dt> 
<dd>Keyboard shortcut to toggle heads-up messages.</dd> 
<dt><b>key_menu_qload</b></dt> 
<dd>Keyboard shortcut to load the last quicksave.</dd> 
<dt><b>key_menu_quit</b></dt> 
<dd>Keyboard shortcut to quit the game.</dd> 
<dt><b>key_menu_gamma</b></dt> 
<dd>Keyboard shortcut to toggle the gamma correction level.</dd> 
<dt><b>key_spy</b></dt> 
<dd>Keyboard shortcut to switch view in multiplayer.</dd> 
<dt><b>key_menu_nextlevel</b></dt> 
<dd>Keyboard shortcut to go to next level.</dd> 
<dt><b>key_menu_reloadlevel</b></dt> 
<dd>Keyboard shortcut to restart current level or demo.</dd> 
<dt><b>key_menu_incscreen</b></dt> 
<dd>Keyboard shortcut to increase the screen size.</dd> 
<dt><b>key_menu_decscreen</b></dt> 
<dd>Keyboard shortcut to decrease the screen size.</dd> 
<dt><b>key_menu_screenshot</b></dt> 
<dd>Keyboard shortcut to save a screenshot.</dd> 
<dt><b>key_menu_cleanscreenshot</b></dt> 
<dd>Keyboard shortcut to save a clean screenshot.</dd> 
<dt><b>key_menu_del</b></dt> 
<dd>Key to delete a savegame.</dd> 
<dt><b>key_map_toggle</b></dt> 
<dd>Key to toggle the map view.</dd> 
<dt><b>key_map_north</b></dt> 
<dd>Key to pan north when in the map view.</dd> 
<dt><b>key_map_south</b></dt> 
<dd>Key to pan south when in the map view.</dd> 
<dt><b>key_map_east</b></dt> 
<dd>Key to pan east when in the map view.</dd> 
<dt><b>key_map_west</b></dt> 
<dd>Key to pan west when in the map view.</dd> 
<dt><b>key_map_zoomin</b></dt> 
<dd>Key to zoom in when in the map view.</dd> 
<dt><b>key_map_zoomout</b></dt> 
<dd>Key to zoom out when in the map view.</dd> 
<dt><b>key_map_maxzoom</b></dt> 
<dd>Key to zoom out the maximum amount when in the map view.</dd> 
<dt><b>key_map_follow</b></dt> 
<dd>Key to toggle follow mode when in the map view.</dd> 
<dt><b>key_map_grid</b></dt> 
<dd>Key to toggle the grid display when in the map view.</dd> 
<dt><b>key_map_mark</b></dt> 
<dd>Key to set a mark when in the map view.</dd> 
<dt><b>key_map_clearmark</b></dt> 
<dd>Key to clear all marks when in the map view.</dd> 
<dt><b>key_map_overlay</b></dt> 
<dd>Key to toggle the overlay mode when in the map view.</dd> 
<dt><b>key_map_rotate</b></dt> 
<dd>Key to toggle the rotate mode when in the map view.</dd> 
<dt><b>mouseb_mapzoomin</b></dt> 
<dd>Mouse button to zoom in when in the map view.</dd> 
<dt><b>mouseb_mapzoomout</b></dt> 
<dd>Mouse button to zoom out when in the map view.</dd> 
<dt><b>mouseb_mapmaxzoom</b></dt> 
<dd>Mouse button to zoom out the max amount when in the map view.</dd> 
<dt><b>mouseb_mapfollow</b></dt> 
<dd>Mouse button to toggle follow mode when in the map view.</dd> 
<dt><b>key_weapon1</b></dt> 
<dd>Key to select weapon 1.</dd> 
<dt><b>key_weapon2</b></dt> 
<dd>Key to select weapon 2.</dd> 
<dt><b>key_weapon3</b></dt> 
<dd>Key to select weapon 3.</dd> 
<dt><b>key_weapon4</b></dt> 
<dd>Key to select weapon 4.</dd> 
<dt><b>key_weapon5</b></dt> 
<dd>Key to select weapon 5.</dd> 
<dt><b>key_weapon6</b></dt> 
<dd>Key to select weapon 6.</dd> 
<dt><b>key_weapon7</b></dt> 
<dd>Key to select weapon 7.</dd> 
<dt><b>key_weapon8</b></dt> 
<dd>Key to select weapon 8.</dd> 
<dt><b>key_prevweapon</b></dt> 
<dd>Key to cycle to the previous weapon.</dd> 
<dt><b>key_nextweapon</b></dt> 
<dd>Key to cycle to the next weapon.</dd> 
<dt><b>key_message_refresh</b></dt> 
<dd>Key to re-display last message.</dd> 
<dt><b>key_demo_quit</b></dt> 
<dd>Key to quit the game when recording a demo.</dd> 
<dt><b>key_multi_msg</b></dt> 
<dd>Key to send a message during multiplayer games.</dd> 
<dt><b>key_multi_msgplayer1</b></dt> 
<dd>Key to send a message to player 1 during multiplayer games.</dd> 
<dt><b>key_multi_msgplayer2</b></dt> 
<dd>Key to send a message to player 2 during multiplayer games.</dd> 
<dt><b>key_multi_msgplayer3</b></dt> 
<dd>Key to send a message to player 3 during multiplayer games.</dd> 
<dt><b>key_multi_msgplayer4</b></dt> 
<dd>Key to send a message to player 4 during multiplayer games.</dd> 
<dt><b>key_reverse</b></dt> 
<dd>Quick 180° reverse.</dd> 
<dt><b>key_toggleautorun</b></dt> 
<dd>Toggle always run.</dd> 
<dt><b>key_togglenovert</b></dt> 
<dd>Toggle vertical mouse movement.</dd> 
<dt><b>mouse_y_invert</b></dt> 
<dd>Invert vertical mouse movement.</dd> 
<dt><b>crispy_automapoverlay</b></dt> 
<dd>Automap overlay mode.</dd> 
<dt><b>crispy_automaprotate</b></dt> 
<dd>Automap rotate mode.</dd> 
<dt><b>crispy_automapstats</b></dt> 
<dd>Show additional level statistics.</dd> 
<dt><b>crispy_bobfactor</b></dt> 
<dd>Variable player view bob.</dd> 
<dt><b>crispy_btusetimer</b></dt> 
<dd>&quot;Use&quot; button timer.</dd> 
<dt><b>crispy_brightmaps</b></dt> 
<dd>Apply brightmaps to select textures and sprites.</dd> 
<dt><b>crispy_centerweapon</b></dt> 
<dd>Center Weapon when Firing.</dd> 
<dt><b>crispy_coloredblood</b></dt> 
<dd>Enable Colored Blood.</dd> 
<dt><b>crispy_coloredhud</b></dt> 
<dd>Show colored numbers in the status bar.</dd> 
<dt><b>crispy_crosshairtarget</b></dt> 
<dd>Highlight Crosshair on target.</dd> 
<dt><b>crispy_defaultskill</b></dt> 
<dd>Default difficulty when starting a new game.</dd> 
<dt><b>crispy_demobar</b></dt> 
<dd>Show a progress bar when playing back a demo.</dd> 
<dt><b>crispy_demotimer</b></dt> 
<dd>Show a timer when recording or playing pack demos.</dd> 
<dt><b>crispy_demotimerdir</b></dt> 
<dd>Timer direction whan playing back a demo.</dd> 
<dt><b>crispy_extautomap</b></dt> 
<dd>Extended Automap.</dd> 
<dt><b>crispy_flipcorpses</b></dt> 
<dd>Enable Mirrored Corpses.</dd> 
<dt><b>crispy_fpslimit</b></dt> 
<dd>Limit framerate to this value in frames per second.</dd> 
<dt><b>crispy_freeaim</b></dt> 
<dd>Enable vertical aiming.</dd> 
<dt><b>crispy_freelook</b></dt> 
<dd>Enable looking up and down.</dd> 
<dt><b>crispy_gamma</b></dt> 
<dd>Crispy's variable to support intermediate and negative gamma levels.</dd> 
<dt><b>crispy_hires</b></dt> 
<dd>High Resolution Rendering.</dd> 
<dt><b>crispy_jump</b></dt> 
<dd>Enable jumping.</dd> 
<dt><b>crispy_leveltime</b></dt> 
<dd>Show level time.</dd> 
<dt><b>crispy_mouselook</b></dt> 
<dd>Use the mouse to look up and down.</dd> 
<dt><b>crispy_neghealth</b></dt> 
<dd>Negative player health.</dd> 
<dt><b>crispy_overunder</b></dt> 
<dd>Players may walk over and under shootable things.</dd> 
<dt><b>crispy_pitch</b></dt> 
<dd>Enable weapon recoil pitch.</dd> 
<dt><b>crispy_playercoords</b></dt> 
<dd>Show player coordinates.</dd> 
<dt><b>crispy_secretmessage</b></dt> 
<dd>Show a centered message and play a sound when a secret is found.</dd> 
<dt><b>crispy_smoothlight</b></dt> 
<dd>Smooth Diminishing Lighting.</dd> 
<dt><b>crispy_smoothmap</b></dt> 
<dd>Smooth Lines on Automap.</dd> 
<dt><b>crispy_smoothscaling</b></dt> 
<dd>Smooth Scaling.</dd> 
<dt><b>crispy_soundfix</b></dt> 
<dd>Misc. sound fixes.</dd> 
<dt><b>crispy_soundfull</b></dt> 
<dd>Play sounds in full length.</dd> 
<dt><b>crispy_soundmono</b></dt> 
<dd>Mono sound effects.</dd> 
<dt><b>crispy_statsformat</b></dt> 
<dd>Level Stats Format.</dd> 
<dt><b>crispy_translucency</b></dt> 
<dd>Enable translucency.</dd> 
<dt><b>crispy_truecolor</b></dt> 
<dd>Enable true-color rendering (experimental).</dd> 
<dt><b>crispy_uncapped</b></dt> 
<dd>Uncapped Framerate.</dd> 
<dt><b>crispy_vsync</b></dt> 
<dd>Enable VSync.</dd> 
<dt><b>crispy_widescreen</b></dt> 
<dd>Widescreen rendering.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>crispy-doom</b>(6), <b>default.cfg</b>(5), <b>crispy-doom-setup</b>(6)</p>
