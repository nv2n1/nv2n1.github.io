---
title: "tvtime-command(1)"
name: "tvtime-command"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tvtime-command/"
description: "tvtime-command – control a running tvtime process"
---

<p>tvtime-command – control a running <b>tvtime</b> process</p>
 <h2>SYNOPSIS</h2>
<pre><code>tvtime-command [COMMAND] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>tvtime-command</b> allows a user to control a running <b>tvtime</b> process by sending it commands. It communicates with <b>tvtime</b> through a FIFO, otherwise known as a named pipe. Commands are case-insensitive, and are executed in order.</p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>AUTO_ADJUST_PICT</b></dt> 
<dd>Restores the picture settings (brightness, contrast, hue, colour) to their default values.  </dd> 
<dt><b>AUTO_ADJUST_WINDOW</b></dt> 
<dd>Automatically resize the window to match the content inside it. This is for when you resize tvtime into, say, a long rectangle, and want it to jump back to being a perfect 4:3 box around the content.  </dd> 
<dt><b>BRIGHTNESS_DOWN</b></dt> 
<dd>Lowers the brightness setting on the input.  </dd> 
<dt><b>BRIGHTNESS_UP</b></dt> 
<dd>Increases the brightness setting on the input.  </dd> 
<dt><b>CHANNEL_[0-9]</b></dt> 
<dd>Simulates a keypad number press.  </dd> 
<dt><b>CHANNEL_ACTIVATE_ALL</b></dt> 
<dd>Re-activates all channels in the list. Use this to re-initialize the channel list before running the scanner if you believe some channels are missing, or if new channels have become available.  </dd> 
<dt><b>CHANNEL_DEC / CHANNEL_DOWN</b></dt> 
<dd>Move one channel down in the channel list.  </dd> 
<dt><b>CHANNEL_INC / CHANNEL_UP</b></dt> 
<dd>Move one channel up in the channel list.  </dd> 
<dt><b>CHANNEL_JUMP / CHANNEL_PREV</b></dt> 
<dd>Changes to the last channel you were at. Useful for jumping back and forth between two programs on distant channels.  </dd> 
<dt><b>CHANNEL_RENUMBER</b></dt> 
<dd>Renumbers the current channel. This will swap the current channel with the number you type in. Use this to configure your station list to suit preference or locality.  </dd> 
<dt><b>CHANNEL_SAVE_TUNING</b></dt> 
<dd>Saves the current fine tuning settings as a custom channel in the station list.  </dd> 
<dt><b>CHANNEL_SCAN</b></dt> 
<dd>Walks from the current position through the channel list, disabling any channels for which no signal is detected. This command is only available if signal checking is enabled.  </dd> 
<dt><b>CHANNEL_SKIP</b></dt> 
<dd>Toggles the current channel as being active or disabled in the station list. You can use this to manually scan your channels and enable those with signal or disable duplicate stations.  </dd> 
<dt><b>COLOUR_DOWN / COLOR_DOWN</b></dt> 
<dd>Decreases the input colour picture setting. This will make the image less colourful until it is black-and-white.  </dd> 
<dt><b>COLOUR_UP / COLOR_UP</b></dt> 
<dd>Increases the input colour picture setting. This will give the image more colour.  </dd> 
<dt><b>CONTRAST_DOWN</b></dt> 
<dd>Decreases the contrast setting of the input.  </dd> 
<dt><b>CONTRAST_UP</b></dt> 
<dd>Increases the contrast setting of the input.  </dd> 
<dt><b>DISPLAY_INFO</b></dt> 
<dd>This will re-display the OSD for the current channel, showing the channel information, current deinterlacer and framerate, the time, and input settings.  </dd> 
<dt><b>DISPLAY_MESSAGE</b></dt> 
<dd>This will display a message along the bottom of the OSD. Useful for cron jobs or other scripts to send notifications to a user running tvtime.  </dd> 
<dt><b>DOWN</b></dt> 
<dd>This command provides the dual functionality of channel down or menu arrow down, depending on whether the menu is currently active. This command is to be used together with the LEFT, RIGHT and UP commands.  </dd> 
<dt><b>ENTER</b></dt> 
<dd>Sends a virtual enter command. Use this when changing the channel: <br/> tvtime-command channel_1 channel_5 enter <br/> will change to channel 15.  </dd> 
<dt><b>FINETUNE_DOWN</b></dt> 
<dd>Decreases the fine tuning setting for the current channel.  </dd> 
<dt><b>FINETUNE_UP</b></dt> 
<dd>Increases the fine tuning for the current channel.  </dd> 
<dt><b>HUE_DOWN</b></dt> 
<dd>Decreases the hue setting of the input.  </dd> 
<dt><b>HUE_UP</b></dt> 
<dd>Increases the hue setting of the input.  </dd> 
<dt><b>KEY_EVENT</b></dt> 
<dd>Sends a fake keystroke event to tvtime. This is useful for doing complex operations via a remote control, as you can indirect events to tvtime's internal key binding system.  </dd> 
<dt><b>LEFT</b></dt> 
<dd>This command provides the dual functionality of mixer volume down or menu back command, depending on whether the menu is currently active. This command is to be used together with the RIGHT, UP and DOWN commands.  </dd> 
<dt><b>MENU_DOWN</b></dt> 
<dd>In menu mode, this command moves the cursor down one entry in the menu.  </dd> 
<dt><b>MENU_ENTER</b></dt> 
<dd>In menu mode, this command selects the current entry or moves forward one level in the menu.  </dd> 
<dt><b>MENU_EXIT</b></dt> 
<dd>In menu mode, this command shuts off the menu.  </dd> 
<dt><b>MENU_BACK</b></dt> 
<dd>In menu mode, this command moves back one level in the menu.  </dd> 
<dt><b>MENU_ENTER</b></dt> 
<dd>In menu mode, this command selects the current entry or moves forward one level in the menu.  </dd> 
<dt><b>MENU_UP</b></dt> 
<dd>In menu mode, this command moves the cursor up one entry in the menu.  </dd> 
<dt><b>MIXER_DOWN</b></dt> 
<dd>Decreases the volume setting for the Line In device from <i>/dev/mixer</i>. An optional parameter specifies the percentage to decrease by.  </dd> 
<dt><b>MIXER_TOGGLE_MUTE</b></dt> 
<dd>Toggles the mute status with the mixer, and not with the capture card like <b>TOGGLE_MUTE</b> does.  </dd> 
<dt><b>MIXER_UP</b></dt> 
<dd>Increases the volume setting for the Line In device from <i>/dev/mixer</i>. An optional parameter specifies the percentage to increase by.  </dd> 
<dt><b>NOOP</b></dt> 
<dd>The command to do nothing. Useful for when you want to blank out one of the default key bindings in tvtime.  </dd> 
<dt><b>OVERSCAN_DOWN</b></dt> 
<dd>Decreases the overscan compensation amount. This will show more of the captured input.  </dd> 
<dt><b>OVERSCAN_UP</b></dt> 
<dd>Increases the overscan compensation amount. This will show less of the captured input.  </dd> 
<dt><b>PICTURE</b></dt> 
<dd>Selects which picture setting (brightness/contrast/colour/hue) to change using the <b>PICTURE_UP</b> and <b>PICTURE_DOWN</b> commands.  </dd> 
<dt><b>PICTURE_UP</b></dt> 
<dd>Increases the current picture setting value (brightness/contrast/colour/hue).  </dd> 
<dt><b>PICTURE_DOWN</b></dt> 
<dd>Decreases the current picture setting value (brightness/contrast/colour/hue).  </dd> 
<dt><b>RESTART</b></dt> 
<dd>Asks tvtime to restart itself. This is used in the menu when we have changed a value that we can't yet change at runtime.  </dd> 
<dt><b>RIGHT</b></dt> 
<dd>This command provides the dual functionality of mixer volume up or menu enter command, depending on whether the menu is currently active. This command is to be used together with the LEFT, UP and DOWN commands.  </dd> 
<dt><b>RUN_COMMAND</b></dt> 
<dd>Instructs tvtime to spawn a command. This can be used to start a program using a key in tvtime or lirc, such as to spawn mythepg or alevt. Using tvtime-command run_command &quot;xterm&quot; will have tvtime call system( &quot;xterm &amp;&quot; ).  </dd> 
<dt><b>SAVE_PICTURE_GLOBAL</b></dt> 
<dd>Saves the current picture settings as the global defaults.  </dd> 
<dt><b>SAVE_PICTURE_CHANNEL</b></dt> 
<dd>Saves the current picture settings as the defaults for the current channel on the tuner.  </dd> 
<dt><b>SCREENSHOT</b></dt> 
<dd>Asks <b>tvtime</b> to take a screenshot. Screenshots are saved to the directory listed as the screenshot directory in the <i>tvtime.xml</i> configuration file. The default is the running user's home directory.  </dd> 
<dt><b>SET_AUDIO_MODE</b></dt> 
<dd>This command takes a parameter and sets the current audio mode. Valid options are &quot;mono&quot;, &quot;stereo&quot;, &quot;sap&quot;, &quot;lang1&quot; or &quot;lang2&quot;.  </dd> 
<dt><b>SET_DEINTERLACER</b></dt> 
<dd>This command takes a parameter and sets the current deinterlacer. Valid options are the short name of any of the deinterlacers available in tvtime.  </dd> 
<dt><b>SET_FRAMERATE</b></dt> 
<dd>This command takes a parameter and sets the current framerate. Valid options are &quot;full&quot;, &quot;top&quot; and &quot;bottom&quot;.  </dd> 
<dt><b>SET_FREQUENCY_TABLE</b></dt> 
<dd>This command takes a parameter and sets the current frequency table.  </dd> 
<dt><b>SET_FULLSCREEN_POSITION</b></dt> 
<dd>This command sets where widescreen output will be aligned when in fullscreen mode, either top for the top of the screen, center, or bottom.  </dd> 
<dt><b>SET_INPUT</b></dt> 
<dd>This command takes a parameter and sets the the capture card input (0-n). Among the Inputs are: the tuner, composite, or S-Video connectors on the capture card.  </dd> 
<dt><b>SET_INPUT_WIDTH</b></dt> 
<dd>This command takes a parameter and sets the current input width in pixels. It will be used in tvtime after a restart.  </dd> 
<dt><b>SET_MATTE</b></dt> 
<dd>This command sets the matte to apply to the output. This changes the size of the output window, and is useful for watching a 2.35:1 movie in a long, thin window, or for watching it at the top of the screen using the fullscreen position option. Valid options here are 16:9, 1.85:1, 2.35:1 or 4:3.  </dd> 
<dt><b>SET_NORM</b></dt> 
<dd>This command takes a parameter and sets the current television standard. It will be used in tvtime after a restart.  </dd> 
<dt><b>SET_STATION</b></dt> 
<dd>This command takes a station name or number as a parameter and changes the channel to the station given.  </dd> 
<dt><b>SET_XMLTV_LANGUAGE</b></dt> 
<dd>Set the preferred language code for XMLTV data. The argument can be either the two-letter language code according to ISO 639 or a number to select one of the known languages.  </dd> 
<dt><b>SHOW_DEINTERLACER_INFO</b></dt> 
<dd>Shows a help screen on the OSD describing the current deinterlacer setting.  </dd> 
<dt><b>SHOW_MENU</b></dt> 
<dd>This command is used to bring up the tvtime setup menu.  </dd> 
<dt><b>SHOW_STATS</b></dt> 
<dd>Shows a debug screen showing statistics about the running instance of tvtime.  </dd> 
<dt><b>SLEEP</b></dt> 
<dd>This command sets the sleep timer to tell tvtime to shut itself off after a certain amount of time. Sending this command will first activate the feature, and sending it again will increase the timer up until a maximum value at which point it is shut off.  </dd> 
<dt><b>TOGGLE_ALWAYSONTOP</b></dt> 
<dd>If supported by your window manager, this command will ask to have the window be put into an &quot;always on top&quot; state, where no other window can be stacked above it.  </dd> 
<dt><b>TOGGLE_ASPECT</b></dt> 
<dd>Toggles the display between 4:3 and 16:9 mode. Use 16:9 mode if you have configured an external DVD player or satellite receiver to output anamorphic 16:9 content.  </dd> 
<dt><b>TOGGLE_AUDIO_MODE</b></dt> 
<dd>Toggles between the available audio modes on this channel. It can take some time before the driver discovers that modes are available.  </dd> 
<dt><b>TOGGLE_BARS</b></dt> 
<dd>Asks <b>tvtime</b> to display colourbars. The colourbars are generated by <b>tvtime</b> and are not related to the capture card, but simply to help configure your video card and display device. Once your settings are correct with these colourbars, try colourbars from an input source like an external DVD player and make sure they match up.  </dd> 
<dt><b>TOGGLE_CC</b></dt> 
<dd>Enables closed caption information to be displayed in the <b>tvtime</b> window. Closed captioning is only available if you have enabled VBI reading in your <i>tvtime.xml</i> configuration file.  </dd> 
<dt><b>TOGGLE_CHANNEL_PAL_DK</b></dt> 
<dd>For PAL users, toggles the audio mode of the current channel between the PAL-BG and PAL-DK audio norms.  </dd> 
<dt><b>TOGGLE_CHROMA_KILL</b></dt> 
<dd>Enables or disables the chroma killer filter, which makes the input black and white. Useful when watching a black-and-white movie to avoid chrominance artifacts.  </dd> 
<dt><b>TOGGLE_COLOR_INVERT / TOGGLE_COLOUR_INVERT</b></dt> 
<dd>Turns on or off the colour invert filter. This is (apparently) useful for users of the Australian cable company Optus who want to avoid using the decryption boxes and tune using their capture card directly.  </dd> 
<dt><b>TOGGLE_DEINTERLACER</b></dt> 
<dd>This toggles between the available deinterlacing methods.  </dd> 
<dt><b>TOGGLE_FULLSCREEN</b></dt> 
<dd>This toggles between fullscreen and windowed mode.  </dd> 
<dt><b>TOGGLE_FRAMERATE</b></dt> 
<dd>Toggles the framerate at which <b>tvtime</b> will output. Options are full frame rate (every field deinterlaced to a frame), half frame rate TFF (every top field deinterlaced to a frame) and half frame rate BFF (every bottom field deinterlaced to a frame).  </dd> 
<dt><b>TOGGLE_INPUT</b></dt> 
<dd>Switches the capture card input used. Among the Inputs are: the tuner, composite, or S-Video connectors on the capture card.  </dd> 
<dt><b>TOGGLE_MATTE</b></dt> 
<dd>Switches between the available mattes. This cuts off the top and bottom of the input picture to help fit the window to the image content.  </dd> 
<dt><b>TOGGLE_MIRROR</b></dt> 
<dd>Turns on or off the mirror filter, which flips the input. This is useful for using tvtime with mirroring projectors, although I don't think it will actually work as intended yet since we don't mirror the OSD output. :) Comments appreciated.  </dd> 
<dt><b>TOGGLE_MUTE</b></dt> 
<dd>Toggles the mute state in the capture card (and not in your soundcard).  </dd> 
<dt><b>TOGGLE_NTSC_CABLE_MODE</b></dt> 
<dd>Toggles the NTSC cable mode settings: <i>Standard</i>, <i>IRC</i>, and <i>HRC</i> are available.  </dd> 
<dt><b>TOGGLE_PAL_DK_AUDIO</b></dt> 
<dd>For PAL users, toggles the default audio mode of all channels between the PAL-BG and PAL-DK audio norms.  </dd> 
<dt><b>TOGGLE_PAL_SECAM</b></dt> 
<dd>Toggles between PAL and SECAM on the current channel. This feature is useful for regions which receive both PAL and SECAM channels, such that tvtime can be configured on a per-channel basis for the correct norm.  </dd> 
<dt><b>TOGGLE_PAUSE</b></dt> 
<dd>Enters pause mode. Pause mode is a debugging feature used to test deinterlacer filters by allowing to see the output of a single set of frames with various deinterlacers.  </dd> 
<dt><b>TOGGLE_PULLDOWN_DETECTION</b></dt> 
<dd>Enables or disables the 2–3 pulldown detection feature for NTSC input.  </dd> 
<dt><b>TOGGLE_QUIET_SCREENSHOTS</b></dt> 
<dd>When this option is turned on, screenshots will not announce themselves on the OSD. This is useful if you intend to take a lot of screenshots, and don't want the text to interrupt your TV watching or appear in other screenshots.  </dd> 
<dt><b>TOGGLE_SIGNAL_DETECTION</b></dt> 
<dd>Toggles on and off tvtime's signal detection code. Signal detection enables features like channel scanning and increases responsiveness on channels with poor reception, but may make it impossible to watch stations where the reception is too bad for the card to detect it reliably.  </dd> 
<dt><b>TOGGLE_XDS</b></dt> 
<dd>Toggles on and off tvtime's XDS decoding code. XDS is used to send information about the channel including the network name and call letters, and sometimes information about the current show. This information is then shown on the OSD and saved to the stationlist.xml file.  </dd> 
<dt><b>TOGGLE_XMLTV_LANGUAGE</b></dt> 
<dd>Toggles which language to show by default from the XMLTV file from the ones available in the file.  </dd> 
<dt><b>UP</b></dt> 
<dd>This command provides the dual functionality of channel up or menu arrow up, depending on whether the menu is currently active. This command is to be used together with the LEFT, RIGHT and DOWN commands.  </dd> 
<dt><b>QUIT</b></dt> 
<dd>Asks the running <b>tvtime</b> process to exit.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Billy Biggs, Stewart Allen.</p>
 <h2>SEE ALSO</h2>
<p><b>tvtime</b>(1), <i>tvtime.xml</i>(5), <i>stationlist.xml</i>(5).</p>
