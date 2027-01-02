---
title: "nama(1)"
name: "nama"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nama/"
description: "Nama – multitrack recorder and digital audio workstation"
---

<p>Nama – multitrack recorder and digital audio workstation</p> <h2>SYNOPSIS</h2>
<pre><code>nama [options] [project-name]</code></pre><h2>DESCRIPTION</h2>
<p>A multitrack audio application for recording, effects processing, editing, mixing, mastering and live performance. It can also perform general-purpose audio processing, such as 5.1 to stereo conversion. Nama uses Ecasound as the audio processing engine.</p> <h3>Audio projects</h3>
<p>Projects in Nama are audio networks of tracks and buses. Tracks may contain one or more RIFF (.wav) files, as well as effects, sends, inserts, marks, regions, fades, edits and sequences. Tracks can host LADSPA, LV2 and Ecasound plugins. Audio regions may be altered, duplicated, time-shifted or replaced.</p>
<p>Audio processing is performed in realtime when a track is played and may be cached (frozen) to a new audio file.</p>
<p>Project data is serialized as JSON. The complete history is tracked by the git version control system. As a result, projects can be managed using branches and tags, and provide undo/redo.</p>
<p>Nama supports some MIDI functionality via midish.</p> <h3>Presets and templates</h3>
<p>To facilitate reuse, a track's plugins and inserts can be stored as an <i>effect chain</i>. <i>Effect profiles</i> apply effect chains to groups of tracks. <i>Project templates</i> are for duplicating an entire project sans audio files.</p> <h3>Audio device</h3>
<p>Nama performs Audio IO via JACK or ALSA. Soundcard IO goes via JACK, if running, with transparent fallback to ALSA.</p>
<p>Nama supports Ladish Level 1 session handling.</p> <h3>User interfaces</h3>
<p>Nama has fully featured terminal command prompt, a Tk GUI, and experimental OSC and remote-command modes.</p>
<p>The command prompt can run Nama commands, Ecasound interactive-mode commands, commands for the midish MIDI recorder/player, shell commands and perl code. Commands and filenames can be autocompleted using the TAB key. Command history is available to browse with up and down arrows.</p>
<p>The help system provides documentation and keyword search covering Nama commands and effects-processing plugins.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--gui, -g</b></dt> 
<dd>Start Nama in GUI mode (default when Tk is available)</dd> 
<dt><b>--text, -t</b></dt> 
<dd>Start Nama in text mode</dd> 
<dt><b>--config, -f</b></dt> 
<dd>Specify configuration file (default: ~/.namarc)</dd> 
<dt><b>--project-root, -d</b></dt> 
<dd>Specify project root directory</dd> 
<dt><b>--use-pwd, -p</b></dt> 
<dd>Use current dir for all WAV and project files</dd> 
<dt><b>--create-project, -c</b></dt> 
<dd>Create project if it doesn't exist</dd> 
<dt><b>--net-eci, -n</b></dt> 
<dd>Use Ecasound's Net-ECI interface</dd> 
<dt><b>--libecasoundc, -l</b></dt> 
<dd>Use Ecasound's libecasoundc interface</dd> 
<dt><b>--save-alsa, -a</b></dt> 
<dd>Save/restore alsa state with project data</dd> 
<dt><b>--help, -h</b></dt> 
<dd>This help display</dd> 
<dt><b>--regenerate-effects-cache, -r</b></dt> 
<dd>Regenerate the effects data cache</dd>
</dl>
<p>Debugging options:</p>
<dl> 
<dt><b>--no-state, -M</b></dt> 
<dd>Don't load project state</dd> 
<dt><b>--no-static-effects-data, -S</b></dt> 
<dd>Don't load effects data</dd> 
<dt><b>--no-static-effects-cache, -C</b></dt> 
<dd>Don't load the effects data cache</dd> 
<dt><b>--no-reconfigure-engine, -R</b></dt> 
<dd>Don't autosave, autoreconfigure or git snapshot</dd> 
<dt><b>--fake-jack, -J</b></dt> 
<dd>Simulate JACK environment</dd> 
<dt><b>--fake-alsa, -A</b></dt> 
<dd>Simulate ALSA environment</dd> 
<dt><b>--no-ecasound, -E</b></dt> 
<dd>Don't spawn Ecasound process</dd> 
<dt><b>--execute-command, -X</b></dt> 
<dd>Supply a command to execute</dd> 
<dt><b>--no-terminal, -T</b></dt> 
<dd>Don't initialize terminal</dd> 
<dt><b>--no-fades, -F</b></dt> 
<dd>No fades on transport start/stop</dd> 
<dt><b>--log, -L</b></dt> 
<dd>Log these (comma separated) categories</dd>
</dl> <h2>CONTROLLING NAMA/ECASOUND</h2>
<p>The Ecasound audio engine is configured through use of <i>chain setups</i> that define the signal processing network.</p>
<p>Nama serves as an intermediary, taking high-level user commands, generating chain setups for user tasks such as recording, playback, mixing, etc., and running the audio engine.</p> <h3>Configuration Commands</h3>
<p>Configuration commands affect <i>future</i> runs of the audio engine. For example, <b>rec, play, mon</b> and <b>off</b> determine whether the current track will get its audio stream from an external (e.g. live) source, whether an existing audio file will be played back, and whether a new audio file will be recorded. Nama responds to these commands by reconfiguring the engine and displaying the updated track status. See 'man ::ChainSetup' for details on how the chain setup created.</p> <h3>Realtime Commands</h3>
<p>Once a chain setup is loaded and the engine is launched, commands can be issued to control the realtime behavior of the audio processing engine. These commands include transport &quot;start&quot; and &quot;stop&quot;, playback head repositioning commands such &quot;forward&quot;, &quot;rewind&quot; and &quot;setpos&quot;. Effects may be added, modified or removed while the engine is running.</p> <h3>Configuration</h3>
<p>General configuration of sound devices and program options is performed by editing the <i>.namarc</i> file, which is formatted as YAML. On Nama's first run, a default version of <i>.namarc</i> is placed in the user's home directory.</p> <h2>Tk GRAPHICAL UI</h2>
<p>Invoked by default if Tk is installed, this interface provides a subset of Nama's functionality on two windows:</p> <h3>Main Window</h3>
<p>The top section has buttons for creating, loading and saving projects, adding tracks, adding effects to tracks. In short, for setup.</p>
<p>Below are buttons for controlling the transport (start, stop and friends) and for setting marks.</p>
<p>The GUI project name bar and time display change color to indicate whether the upcoming operation will include live recording (red), mixdown (yellow) or playback (green).</p> <h3>Effects Window</h3>
<p>The <b>effects window</b> provides sliders for each effect parameter of each track. Parameter range, defaults, and log/linear scaling hints are automatically detected. Text-entry widgets are used to enter parameters values for plugins without hinted ranges. Any parameter label can be clicked to add a parameter controller.</p> <h3>Waveform Window</h3>
<p>Provides a conventional view with waveform and playback head.</p> <h3>Terminal Window</h3>
<p>The command prompt is available the terminal window and provides access to all of Nama's functions.</p> <h2>TEXT USER INTERFACE</h2>
<p>Press the <i>Enter</i> key if necessary to get the command prompt, which will look something like this:</p>

<p>&quot;nama untitled sax ('h' for help)&gt;&quot;</p>
<p>In this instance, 'sax' is the current track in the 'untitled' default project.</p>
<p>When using buses, the bus is indicated before the track:</p>

<p>&quot;nama untitled Strings/violin ('h' for help)&gt;&quot;</p>
<p>At the prompt, you can enter Nama and Ecasound commands, Perl code preceded by &quot;eval&quot; or shell code preceded by &quot;!&quot;.</p>
<p>Multiple commands on a single line are allowed if delimited by semicolons. Usually the lines are split on semicolons and the parts are executed sequentially, however if the line begins with &quot;eval&quot; or &quot;!&quot; the entire line (up to double semicolons ';;' if present) will be given to the corresponding interpreter.</p>
<p>You can access command history using up-arrow/down-arrow.</p>
<p>Type &quot;help&quot; for general help, &quot;help command&quot; for help with &quot;command&quot;, &quot;help foo&quot; for help with commands containing the string &quot;foo&quot;. &quot;help-effect foo bar&quot; lists all plugins/presets/controller containing both <i>foo</i> and <i>bar</i>. Tab-completion is provided for Nama commands, Ecasound-iam commands, plugin/preset/controller names, and project names.</p>
<p>Most commands have abbreviations, such as 'afx' for 'add-effect'. These are shown in the help listings.</p> <h2>TRACKS</h2>
<p>Each track has a descriptive name (i.e. vocal) and an integer track-number assigned when the track is created. New user tracks initially belong to the Main bus.</p>
<p>Track output signals are usually mixed and pass through the Main track on the way to soundcard for monitoring.</p>
<p>The following sections describes track attributes and their effects.</p> <h3>Width</h3>
<p>Specifying 'mono' means the track has one input channel, which will be recorded as a mono WAV file. Mono track signals are automatically duplicated to stereo and a pan effect is provided.</p>
<p>Specifying 'stereo' for a track means that two channels of audio input will be recorded as an interleaved stereo WAV file. You can also use a 'stereo' declaration to avoid the automatic channel copy usually applied to single-channel sources.</p>
<p>Specifying N channels for a track ('set width N') means N successive input channels will be recorded as an N-channel interleaved WAV file.</p> <h3>REC/PLAY/MON/OFF</h3>
<p>Basic signal routing for each track is controlled by its setting to REC, MON, PLAY or OFF.</p>
<p>The <i>MON</i> setting prepares to connect the live track source.</p>
<p>The <i>REC</i> setting prepares to connect the live track source and record it to an audio file.</p>
<p>The <i>PLAY</i> setting enqueues an audio file for playback from disk as the track source.</p>
<p>The <i>OFF</i> setting tells Nama to remove the track from the audio network. <i>OFF</i> status may result for a track when no audio source is available. For example, a track with no recorded audio files will show OFF status when set to PLAY.</p> <h3>Track output</h3>
<p>By default a track belongs to the Main bus and is routed to the Main track. This track provides a final fader before the signal goes via ALSA or JACK to the audio device.</p> <h3>Bus setting</h3>
<p>Buses can force the status of their member tracks to OFF. Nama provides MON and OFF settings for buses. OFF (set by &quot;bus-off&quot;) removes all member tracks from the chain setup, MON (set by &quot;bus-mon&quot; restores them.</p>
<p>The <b>mixplay</b> command sets the Mixdown track to PLAY and the Main bus to OFF.</p> <h3>Version Numbers</h3>
<p>Multiple audio files (&quot;takes&quot;) can be recorded for each track. These are distinguished by a version number that increments with each recording run, i.e. <i>sax_1.wav</i>, <i>sax_2.wav</i>, etc. All audio files recorded in the same run have the same version number.</p>
<p>The version numbers for track playback can be selected at the bus or track level. By setting the bus version to 5, you can play back version 5 of several tracks at once. Version 5 could signify the fifth take of a song, or the fifth song of a live recording session.</p>
<p>The track version setting, if present, overrides the bus version setting. Setting the track version to zero restores control of the version number to the bus.</p>
<p>The Main bus version setting does <i>not</i> propagate to other buses.</p> <h3>Marks</h3>
<p>Marks in Nama are similar to those in other audio editing software. One limitation is that mark positions are relative to the beginning of an Ecasound chain setup. If your project involves a single track, and you will be shortening the stream by setting a region to play, set any marks you need <i>after</i> defining the region.</p> <h3>Regions</h3>
<p>The &quot;region&quot; command allows you to define endpoints for a portion of an audio file. You can then use the &quot;shift&quot; command to move the region to the desired time position.</p>
<p>If you use named marks as endpoints, the region will change if the mark's position is adjusted.</p>
<p>Each track can have one region definition. To create multiple regions, the &quot;new-region&quot; command takes a pair of marks to create a read-only copy of the current track with the specified region definition.</p>
<p>You can control this region as you would any other other track, shifting the start time, applying effects, adjusting volume, etc.</p>
<p><i>Using Tracks from Other Projects</i></p>
<p>The &quot;link-track&quot; clones a read-only track from another track, which may belong to a different project.</p> <h3>Effects</h3>
<p>Each track gets volume and pan effects by default. New effects added using &quot;add-effect&quot; are applied before pan volume controls. You can position effects anywhere you choose using &quot;insert_effect&quot; or &quot;position-effect&quot;.</p>
<p><i>Fades</i></p>
<p>Fades can be placed on any track. They defined by mark position and duration. An additional volume operator, -eadb, is applied to each track to host the envelope controller that implements fades.</p>
<p><i>Sends and Inserts</i></p>
<p>The &quot;send&quot; command can route a track's post-fader output to a soundcard channel or JACK client in addition to the normal mixer input. Nama currently allows one aux send per track.</p>
<p>The &quot;add-insert&quot; command configures a pre- or post-fader send-and-return to soundcard channels or JACK clients. Wet and dry signal paths are provided, with a default setting of 100% wet.</p>
<p>Each track can have one pre-fader and one post-fader insert.</p> <h3>Bunches</h3>
<p>A bunch is just a list of track names. Using the &quot;for&quot; keyword with the name of a bunch will apply the commands that follow to all of the tracks in the bunch. A bunch can be created with the &quot;new-bunch&quot; command. A bus name can also be treated as a bunch.</p> <h3>Buses</h3>
<p><b>Buses</b> enable multiple tracks to be routed through a single mix track before feeding the Main mixer bus (or possibly, another bus.)</p>
<p>The following commands create a bus and assign three tracks to it. The mix track takes the name of the bus and is stereo by default.</p>

<pre>        # create a bus named Strings with a same-named mix track
        add-bus Strings 
        # create tracks for the bus
        add-tracks violin cello bass
        # move the tracks from the Main bus (default) to the Strings bus
        for violin cello bass; move-to-bus Strings
        # use the mix track to control bus output volume
        Strings vol - 10
</pre>
<p><i>Submixes</i></p>
<p><b>Submixes</b> are a type of bus used to provide instrument monitors, or to send the outputs from multiple user tracks to an external program such as jconverter.</p> <h2>ROUTING</h2> <h3>General Notes</h3>
<p>While Nama can address tracks by either name and track number, Ecasound chain setups use the track number exclusively.</p>
<p>The Main track (mixer output) is always chain 1, the Mixdown track is always chain 2.</p>
<p>Nama uses Ecasound loop devices where necessary to connect two tracks, or to allow one track to have multiple inputs or outputs. Each loop device adds one buffer, which increases latency.</p> <h3>Flow Diagrams</h3>
<p>Let's examine the signal flow from track 3, the first available user track. Assume track 3 is named &quot;sax&quot;.</p>
<p>We will divide the signal flow into track and mixer sections. Parentheses show the chain id.</p>
<p>The stereo outputs of each user track terminate at Main_in, a loop device at the mixer input.</p>
<p><i>Track, REC status</i></p>

<pre>    Sound device   --+---(3)----&gt; Main_in
      /JACK client   |
                     +---(R3)---&gt; sax_1.wav
</pre>
<p>REC status indicates that the source of the signal is the soundcard or JACK client. The input signal will be written directly to a file except in the special preview and doodle modes.</p>
<p><i>Track, PLAY status</i></p>

<pre>    sax_1.wav ------(3)----&gt; Main_in
</pre>
<p><i>Mixer, with mixdown enabled</i></p>
<p>In the second part of the flow graph, the mixed signal is delivered to an output device through the Main chain, which can host effects. Usually the Main track provides final control before audio output or mixdown.</p>

<pre>    Main_in --(1)--&gt; Main_out --+--------&gt; Sound device
                                |
                                +--&gt;(2)--&gt; Mixdown_1.wav
</pre>
<p><i>Mastering Mode</i></p>
<p>In mastering mode (invoked by &quot;master-on&quot; and released &quot;master-off&quot;) the following network receives the Main track signal as input and provides an output to the soundcard or WAV file.</p>

<pre>                     +- Low -+ 
                     |       |
    Main_in --- Eq --+- Mid -+--- Boost -&gt; soundcard/wav_out
                     |       |
                     +- High +
</pre>
<p>The <b>Eq</b> track hosts an equalizer.</p>
<p>The <b>Low</b>, <b>Mid</b> and <b>High</b> tracks each apply a bandpass filter, a compressor and a spatialiser.</p>
<p>The <b>Boost</b> track applies gain and a limiter.</p>
<p>These effects and their default parameters are defined in the configuration file <i>.namarc</i>.</p> <h3>Mixdown</h3>
<p>The &quot;mixdown&quot; command configures Nama for mixdown. The Mixdown track is set to REC (equivalent to &quot;Mixdown rec&quot;) and the audio monitoring output is turned off (equivalent to &quot;Main off&quot;).</p>
<p>Mixdown proceeds after you start the transport.</p>
<p>As a convenience, Mixdown_nn.wav will be symlinked to <i>&lt;project-name</i>_nn.wav&gt; or <i>&lt;branch_name</i>_nn.wav&gt; in the project directory. The latter format is used branches other than the default <i>master</i> branch.) Corresponding encoded files are created if the <i>mixdown_encodings</i> option is set in <i>.namarc</i>. Acceptable values are a space-separated list. The default is &quot;mixdown_encodings: ogg mp3&quot;.</p> <h3>Preview, Doodle and Eager Modes</h3>
<p>These non-recording modes, invoked by &quot;preview&quot; and &quot;doodle&quot; commands tweak the routing rules for special purposes. <b>Preview mode</b> disables recording of WAV files to disk. <b>Doodle mode</b> disables PLAY inputs while excluding any tracks with the same source as a currently routed track. The &quot;arm&quot; command releases both preview and doodle modes.</p>
<p>The eager setting causes the engine to start immediately following a reconfiguration.</p> <h3>Saving Projects</h3>
<p>If git is available, projects are saved automatically after each command and it is not necessary to explicitly save your work.</p>
<p>When you type &quot;save&quot;, Settings related to the state of the project are saved in the file <i>State.json</i> in the project directory. <i>State.json</i> is tracked by git.</p>
<p>&quot;save&quot; updates several other data files as well:</p>
<p><i>Aux.json</i>, also in the project directory, contains data that is part of the project (such as command history, track comments, and current operating modes) but with no direct effect on the project audio.</p>
<p><i>global_effect_chains.json</i>, in the project root directory (usually <i>~/nama</i>) contains system and user defined effect chains.</p>
<p><i>Save without Git</i></p>
<p>&quot;save somename.json&quot; will save project state to a file of that name. Similarly &quot;get somename.json&quot; will load the corresponding file. The <i>.json</i> suffix may be omitted if &quot;use_git: 0&quot; is set in <i>.namarc</i>.</p>
<p><i>Save with Git</i></p>
<p>If git is available, Nama uses it to store snapshots of every step in the history of your project.</p>
<p>When you type &quot;save initial-mix&quot;, the latest snapshot is tagged with the name &quot;initial-mix&quot;, which you can recall later with the command &quot;get initial-mix&quot;.</p>
<p>You can include a comment with the snapshot:</p>
<p>&quot;save initial-mix &quot;sounds good enough to send to the front office&quot;&quot;</p>
<p>Nama lets you create new branches, starting at any snapshot.</p>
<p>To start a new branch called <i>compressed-mix</i> starting at a snapshot called <i>initial-mix</i> you would say:</p>
<p>&quot;new-branch compressed-mix initial-mix&quot;</p>
<p>If you want to go back to working on the master branch, use &quot;branch master&quot;.</p>
<p>You can also issue native git commands at the Nama prompt.</p>
<p><i>Git history example</i></p>
<p>All projects begin on the &quot;master&quot; branch. Because this is the default branch, it is not displayed in the prompt. Otherwise &quot;master&quot; is not special in any way.</p>
<p>In the graphs below, the letters indicate named snapshots.</p>

<pre>    create test-project
    ...
    save a
    ...
    save b
    ...
    save c
    
    ---a---b---c (master)
    
    get a
    ...
    save d
    ...
    save e
    ...
    save f
    
           d---e---f (a-branch)
          /
    -----a----b---c (master)
</pre>
<p>Now, you want to go back to try something different at &quot;c&quot;:</p>

<pre>    get c
    ...
    save g
    
          d---e---f (a-branch)
         /
    ----a----b---c (master)
                  \
                   g (c-branch CURRENT HEAD)
</pre>
<p>You could also go back to master, and restart from there:</p>

<pre>    get master
    ...
    save h
    ...
    save i
    
          d---e---f (a-branch)
         /
    ----a----b---c---h---i (master CURRENT HEAD)
                  \
                   g (c-branch)
</pre>
<p>Merging of branches is not supported.</p> <h3>Exiting</h3>
<p>When you type &quot;quit&quot; Nama will automatically save your work to <i>State.json</i>. If you <i>don't</i> want this behavior, use Ctrl-C to exit Nama.</p> <h3>Jack ports list file</h3>
<p>Use <i>source filename.ports</i> to ask Nama to connect multiple JACK ports listed in a file <i>filename.ports</i> to the input port(s) of that track.</p>
<p>If the track is stereo, ports from the list are alternately connected to left and right channels.</p> <h3>Track edits</h3>
<p>An edit consists of audio clips and data structures associated with a particular track and version. The edit replaces part of the original audio file, allowing you to fix wrong notes, or substitute one phrase for another. Behind the scenes, the host track becomes the mix track to a bus. Sources for the bus are the original audio track, and zero or more edits, each represented by a hidden track.</p>
<p>Each track can host multiple edits. Edits are non-destructive; they are achieved by using Ecasound's ability to crossfade and sequence.</p>
<p>Before creating the edit, select the track and version to be edited. You will now need to create three marks:</p>
<dl> 
<dt>•</dt> 
<dd>play start point =item * rec start point =item * rec end point</dd>
</dl>
<p>The edit will replace the audio between the rec start and rec end points.</p>
<p>There are two ways to set these points.</p>
<p><i>set-edit-points command</i></p>
<p>Position the playback head a few seconds before the edit. Enter the <i>set-edit-points</i> command. This will start the engine. Hit the <b>P</b> key three times to designate the playback start, punch-in and punch-out positions.</p>
<p><i>Specify points individually</i></p>
<p>Position the playback head at the position you want playback for the edit to start. Enter the <i>set-play-start-mark</i> command.</p>
<p>Use the same procedure to set the rec start and rec end positions using the <i>set-rec-start-mark</i> and <i>set-rec-end-mark</i> commands.</p>
<p><i>Create the edit</i></p>
<p>Enter the <i>new-edit</i> command to create the necessary tracks and data structures.</p>
<p>Use <i>preview-edit</i> to confirm the edit positions. The engine will run and you will hear the host track with the target region removed. Playback will be restricted to the edit region. You may use <i>preview_out</i> to hear the clip to be removed.</p>
<p>Use <i>list-marks</i> to see the edit marks and <i>modify-mark</i> to nudge them into perfect position.</p>
<p>Once you are satisfied with the mark positions, you are ready to record your edit.</p>
<p>Enter <i>start-edit</i>. Playback will begin at first mark. The replacement clip will be recorded from the source specified in the original track.</p>
<p>Each <i>start-edit</i> command will record an additional version on the edit track. <i>redo-edit</i> will delete (destructively) the most recent audio clip and begin recording anew.</p>
<p><i>destroy-edit</i> deletes (destructively) the current edit.</p>
<p>You may specify another range for editing and use the editing procedure again as many times as you like. Edits on one track may not overlap.</p>
<p><i>Merging edits</i></p>
<p><i>merge-edits</i> will recursively merge all edits applied to the current track and version, creating a new version for the track. This will freeze your edits against an accidental change in mark, region or version settings.</p>
<p><i>list-edits</i> will label the edits by index and time.</p>
<p><i>end-edit-mode</i> will restore normal playback mode</p> <h2>REMOTE CONTROL</h2>
<p>You can send commands to Nama from a remote process, and retrieve the result. Understand that this code opens a remote execution hole.</p>
<p>In <i>.namarc</i> you need something like:</p>

<pre>      remote_control_port: 57000
</pre>
<p>Then Nama will set up a listener for remote commands.</p>
<p>The usual return value will be a single newline.</p>
<p>However, if you send an 'eval' command followed by perl code, the return value will be the result of the perl code executed with a newline appended. If the result is a list, the items will be joined by spaces into a single string.</p>
<p>For example, if you send this string:</p>

<pre>      eval $this_track-&gt;name
</pre>
<p>The return value will be the name of the current track.</p>
<p>If the result is an object or data structure, it will be returned in a serialized form.</p> <h2>TEXT COMMANDS</h2> <h3>Help commands</h3>
<p><b>help</b> (h) - Display help on Nama commands.</p>

<p>help [ &lt;integer:help_topic_index&gt; | &lt;string:help_topic_name&gt; | &lt;string:command_name&gt; ]</p><p>help marks # display the help category marks and all commands containing marks help 6 # display help on the effects category help mfx # display help on modify-effect - shortcut mfx</p> <p><b>help-effect</b> (hfx he) - Display detailed help on LADSPA or LV2 effects.</p>

<p>help-effect &lt;string:label&gt; | &lt;integer:unique_id&gt;</p><p>help-effect 1970 # display help on Fons Adriaensen's parametric EQ (LADSPA) help-effect etd # prints a short message to consult Ecasound manpage, # where the etd chain operator is documented. hfx lv2-vocProc # display detailed help on the LV2 VocProc effect</p> <p><b>find-effect</b> (ffx fe) - Display one-line help for effects matching the search string(s).</p>

<p>find-effect &lt;string:keyword1&gt; [ &lt;string:keyword2&gt;... ]</p><p>find-effect compressor # List all effects containing &quot;compressor&quot; in their name or parameters fe feedback # List all effects matching &quot;feedback&quot; # (for example a delay with a feedback parameter)</p> <h3>General commands</h3>
<p><b>exit</b> (quit q) - Exit Nama, saving settings (the current project).</p>

<p>exit</p>
<p><b>memoize</b> - Cache WAV directory contents (default)</p>

<p>memoize</p>
<p><b>unmemoize</b> - Disable WAV directory caching.</p>

<p>unmemoize</p> <h3>Transport commands</h3>
<p><b>stop</b> (s) - Stop transport. Stop the engine, when recording or playing back.</p>

<p>stop</p>
<p><b>start</b> (t) - Start the transport rolling</p>

<p>start</p><p>rec # prepare the curent track to be recorded. start # Start the engine/transport rolling (play now!) stop # Stop the engine, cleanup, prepare to review</p> <p><b>getpos</b> (gp) - Get the current playhead position (in seconds).</p>

<p>getpos</p><p>start # Start the engine. gp # Get the current position of the playhead. Where am I?</p> <p><b>setpos</b> (sp) - Set current playhead position (in seconds).</p>

<p>setpos &lt;float:position_seconds&gt;</p><p>setpos 65.5</p> <p><b>forward</b> (fw) - Move playback position forwards (in seconds).</p>

<p>forward &lt;float:increment_seconds&gt;</p><p>fw 23.7</p> <p><b>rewind</b> (rw) - Move playback position backwards (in seconds).</p>

<p>rewind &lt;float:decrement_seconds&gt;</p><p>rewind 6.5</p> <p><b>jump-to-start</b> (beg) - Set the playback head to the start. A synonym for setpos 0.</p>

<p>jump-to-start</p>
<p><b>jump-to-end</b> (end) - Set the playback head to end minus 10 seconds.</p>

<p>jump-to-end</p>
<p><b>ecasound-start</b> - Ecasound-only start. Nama will not monitor the transport. For diagnostic use.</p>

<p>ecasound-start</p>
<p><b>ecasound-stop</b> - Ecasound-only stop. Nama will not monitor the transport. For diagnostic use.</p>

<p>ecasound-stop</p>
<p><b>restart-ecasound</b> - Restart the Ecasound process. May help if Ecasound has crashed or is behaving oddly.</p>

<p>restart-ecasound</p>
<p><b>preview</b> (song) - Enter the preview mode. Configure Nama for playback and passthru of live inputs without recording (for mic test, rehearsal, etc.)</p>

<p>preview</p><p>rec # Set the current track to record from its source. preview # Enter the preview mode. start # Playback begins. You can play live, adjust effects, <br/> # forward, rewind, etc. stop # Stop processing audio. arm # Restore to normal recording/playback mode.</p> <p><b>doodle</b> (live) - Enter doodle mode. Passthru of live inputs without recording. No playback. Intended for rehearsing and adjusting effects.</p>

<p>doodle</p><p>doodle # Switch into doodle mode. start # start the audio engine. (fool around) stop # Stop processing audio. arm # Return to normal mode, allowing playback and record to disk</p> <h3>Mix commands</h3>
<p><b>mixdown</b> (mxd) - Enter mixdown mode for subsequent engine runs. You will record a new mix each time you use the start command until you leave the mixdown mode using &quot;mixoff&quot;.</p>

<p>mixdown</p><p>mixdown # Enter mixdown mode start # Start the transport. The mix will be recorded by the <br/> # Mixdown track. The engine will run until the <br/> # longest track ends. (After mixdown Nama places <br/> # a symlink to the WAV file and possibly ogg/mp3 <br/> # encoded versions in the project directory.) mixoff # Return to the normal mode.</p> <p><b>mixplay</b> (mxp) - Enter Mixdown play mode, setting user tracks to OFF and only playing the Mixdown track. Use &quot;mixoff&quot; to leave this mode.</p>

<p>mixplay</p><p>mixplay # Enter the Mixdown play mode. start # Play the Mixdown track. stop # Stop playback. mixoff # Return to normal mode.</p> <p><b>mixoff</b> (mxo) - Leave the mixdown or mixplay mode. Sets Mixdown track to OFF, user tracks to MON.</p>

<p>mixoff</p>
<p><b>automix</b> - Normalize track volume levels and fix DC-offsets, then mixdown.</p>

<p>automix</p>
<p><b>master-on</b> (mr) - Turn on the mastering mode, adding tracks Eq, Low, Mid, High and Boost, if necessary. The mastering setup allows for one EQ and a three-band multiband compression and a final boosting stage. Using &quot;master-off&quot; to leave the mastering mode.</p>

<p>master-on</p><p>mr # Turn on master mode. start # Start the playback. <br/> # Now you can adjust the Boost or global EQ. stop # Stop the engine.</p> <p><b>master-off</b> (mro) - Leave mastering mode. The mastering network is disabled.</p>

<p>master-off</p> <h3>Track commands</h3>
<p><b>add-track</b> (add new) - Create a new audio track.</p>

<p>add-track &lt;string:name&gt;</p><p>add-track clarinet # create a mono track called clarinet with input # from soundcard channel 1.</p> <p><b>add-midi-track</b> (amt) - Create a new midi track.</p>

<p>add-midi-track &lt;string:name&gt;</p><p>add-midi-track clarinet</p> <p><b>add-tracks</b> - Create one or more new tracks in one go.</p>

<p>add-tracks &lt;string:name1&gt; [ &lt;string:name2&gt;... ]</p><p>add-tracks violin viola contra_bass</p> <p><b>link-track</b> (link) - Create a read-only track, that uses audio files from another track.</p>

<p>link-track [&lt;string:project-name&gt;] &lt;string:track_name&gt; &lt;string:link_name&gt;</p><p>link my_song_part1 Mixdown part_1 # Create a read-only track &quot;part_1&quot; in the current project # using files from track &quot;Mixdown&quot; in project &quot;my_song_part_1&quot;. # link-track compressed_piano piano # Create a read-only track &quot;compressed_piano&quot; using files from # track &quot;piano&quot;. This is one way to provide wet and dry # (processed and unprocessed) versions of same source. # Another way would be to use inserts.</p> <p><b>import-audio</b> (import) - Import a sound file (wav, ogg, mp3, etc.) to the current track, resampling it if necessary. The imported file is set as current version.</p>

<p>import-audio &lt;string:full_path_to_file&gt; [ &lt;integer:frequency&gt; ]</p><p>import /home/samples/bells.flac # import the file bells.flac to the current track import /home/music/song.mp3 44100 # import song.mp3, specifying the frequency</p> <h3>Midi commands</h3>
<p><b>import-midi</b> (im) - Import a MIDI song file (MIDI tracks only)</p>

<p>import-midi &lt;string:full_path_to_file&gt;</p> <h3>Track commands</h3>
<p><b>route-track</b> (route rt) - Set source and send for a track (see 'source' and 'send' commands)</p>

<p>route-track &lt;string:source_id&gt; &lt;string:send_id&gt;</p>
<p><b>set-track</b> - Directly set current track parameters (use with care!).</p>

<p>set-track &lt;string:track_field&gt; &lt;value&gt;</p>
<p><b>record</b> (rec) - Set the current track to record its source. Creates the monitoring route if necessary. Recording to disk will begin on the next engine start. Use the &quot;mon&quot; or &quot;off&quot; commands to disable recording.</p>

<p>record</p><p>rec # Set the current track to record. start # A new version (take) will be written to disk, # creating a file such as sax_1.wav. Other tracks # may be recording or playing back as well. stop # Stop the recording/playback, automatically enter playback mode</p> <p><b>play</b> - Set the current track to playback the currently selected version. Creates the monitoring route if necessary. The selected audio file will play the next time the engine starts.</p>

<p>play</p>
<p><b>mon</b> - Create a monitoring route for the current track at the next opportunity.</p>

<p>mon</p>
<p><b>off</b> - Remove the monitoring route for the current track and all track I/O at the next opportunity. You can re-include it using &quot;mon&quot;, &quot;play&quot; or &quot;rec&quot; commands.</p>

<p>off</p>
<p><b>source</b> (src r) - Set the current track's input (source), for example to a soundcard channel, or JACK client name</p>

<p>source &lt;integer:soundcard_channel&gt; | &lt;string:jack_client_name&gt; | &lt;string:jack_port_name&gt; &lt;string:jack_ports_list&gt; | | &lt;string:track_name&gt; | &lt;string:loop_id&gt; | 'jack' | 'null'</p><p>source 3 # Take input from soundcard channel 3 (3/4 if track is stereo) # source null # Track's input is silence. This is useful for when an effect such # as a metronome or signal generator provides a source. # source bus Strings # set the Strings bus as source # source track trumpet # set the track trumpet as source # source LinuxSampler # set the JACK client named LinuxSampler as source # source synth:output_3 # use the signal from the JACK client synth, using the # port output_3 (see the jackd and jack_lsp manpages # for more information). # source jack # This leaves the track input exposed as JACK ports # such as Nama:sax_in_1 for manual connection. # source kit.ports # The JACK ports listed in the file kit.ports (if it exists) # will be connected to the track input. # # Ports are listed pairwise in the .ports files for stereo tracks. # This is convenient for use with the Hydrogen drumkit, # whose outputs use one JACK port per voice.</p> <p><b>send</b> (aux) - Set an aux send for the current track. Remove sends with remove-send .</p>

<p>send &lt;integer:soundcard_channel&gt; | &lt;string:jack_client_name&gt; | &lt;string:loop_id&gt;</p><p>send 3 # Send the track output to soundcard channel 3. send jconvolver # Send the track output to the jconvolver JACK client.</p> <p><b>remove-send</b> (nosend noaux) - Remove aux send from the current track.</p>

<p>remove-send</p>
<p><b>stereo</b> - Configure the current track to record two channels of audio</p>

<p>stereo</p>
<p><b>mono</b> - Configure the current track to record one channel of audio</p>

<p>mono</p>
<p><b>set-version</b> (version ver) - Select a WAV file, by version number, for current track playback (Overrides a bus-level version setting)</p>

<p>set-version &lt;integer:version_number&gt;</p><p>piano # Select the piano track. version 2 # Select the second recorded version sh # Display information about the current track</p> <p><b>destroy-current-wav</b> - Remove the currently selected recording version from the current track after confirming user intent. This DESTRUCTIVE command removes the underlying audio file from your disk. Use with caution.</p>

<p>destroy-current-wav</p>
<p><b>list-versions</b> (lver) - List WAV versions of the current track. This will print the numbers.</p>

<p>list-versions</p><p>list-versions # May print something like: 1 2 5 7 9 <br/> # The other versions might have been deleted earlier by you.</p> <p><b>vol</b> (v) - Change or show the current track's volume.</p>

<p>vol [ [ + | - | / | * ] &lt;float:volume&gt; ]</p><p>vol * 1.5 # Multiply the current volume by 1.5 vol 75 # Set the current volume to 75 <br/> # Depending on your namarc configuration, this means <br/> # either 75% of full volume (-ea) or 75 dB (-eadb). vol - 5.7 # Decrease current volume by 5.7 (percent or dB) vol # Display the volume setting of the current track.</p> <p><b>mute</b> (c cut) - Mute the current track by reducing the volume parameter. Use &quot;unmute&quot; to restore the former volume level.</p>

<p>mute</p>
<p><b>unmute</b> (nomute C uncut) - Restore previous volume level. It can be used after mute or solo.</p>

<p>unmute</p>
<p><b>unity</b> - Set the current track's volume to unity. This will change the volume to the default value (100% or 0 dB).</p>

<p>unity</p><p>vol 55 # Set volume to 55 unity # Set volume to the unity value. vol # Display the current volume (should be 100 or 0, <br/> # depending on your settings in namarc.)</p> <p><b>solo</b> (sl) - Mute all tracks but the current track or the tracks or bunches specified. You can reverse this with nosolo.</p>

<p>solo [ &lt;strack_name_1&gt; | &lt;string:bunch_name_1&gt; ] [ &lt;string:track_name_2 | &lt;string:bunch_name_2&gt; ] ...</p><p>solo # Mute all tracks but the current track. nosolo # Unmute all tracks, restoring prior state. solo piano bass Drums # Mute everything but piano, bass and Drums.</p> <p><b>nosolo</b> (nsl) - Unmute all tracks which have been muted by a solo command. Tracks that had been muted before the solo command stay muted.</p>

<p>nosolo</p>
<p><b>all</b> - Unmute all tracks that are currently muted</p>

<p>all</p><p>piano # Select track piano mute # Mute the piano track. sax # Select the track sax. solo # Mute other tracks nosolo # Unmute other tracks (piano is still muted) all # all tracks play</p> <p><b>pan</b> (p) - Change or display the current panning position of the current track. Panning is moving the audio in the stereo panorama between right and left. Position is given in percent. 0 is hard left and 100 hard right, 50% is dead centre.</p>

<p>pan [ &lt;float:pan_position_in_percent&gt; ]</p><p>pan 75 # Pan the track to a position between centre and hard right p 50 # Move the current track to the centre. pan # Show the current position of the track in the stereo panorama.</p> <p><b>pan-right</b> (pr) - Pan the current track hard right. this is a synonym for pan 100. Can be reversed with pan-back.</p>

<p>pan-right</p>
<p><b>pan-left</b> (pl) - Pan the current track hard left. This is a synonym for pan 0. Can be reversed with pan-back.</p>

<p>pan-left</p>
<p><b>pan-center</b> (pc) - Pan the current track to the centre. This is a synonym for pan 50. Can be reversed with pan-back.</p>

<p>pan-center</p>
<p><b>pan-back</b> (pb) - Restore the current track's pan position prior to pan-left, pan-right or pan-center commands.</p>

<p>pan-back</p>
<p><b>show-tracks</b> (lt show) - Show a list of tracks, including their index number, volume, pan position, recording status and source.</p>

<p>show-tracks</p>
<p><b>show-tracks-all</b> (sha showa) - Like show-tracks, but includes hidden tracks as well. Useful for debugging.</p>

<p>show-tracks-all</p> <h3>Bus commands</h3>
<p><b>show-bus</b> (shb) - List tracks in current or named bus</p>

<p>show-bus [ &lt;string:busname&gt; ]</p> <h3>Track commands</h3>
<p><b>show-track</b> (sh -fart) - Display full information about the current track: index, recording status, effects and controllers, inserts, the selected WAV version, and signal width (channel count).</p>

<p>show-track</p> <h3>Setup commands</h3>
<p><b>show-mode</b> (shm) - Display the current record/playback mode. this will indicate the mode (doodle, preview, etc.) and possible record/playback settings.</p>

<p>show-mode</p> <h3>Track commands</h3>
<p><b>show-track-latency</b> (shl) - Display the latency information for the current track.</p>

<p>show-track-latency</p> <h3>Diagnostics commands</h3>
<p><b>show-latency-all</b> (shla) - Dump all latency data.</p>

<p>show-latency-all</p> <h3>Track commands</h3>
<p><b>set-region</b> (srg) - Specify a playback region for the current track using marks. Can be reversed with remove-region.</p>

<p>set-region &lt;string:start_mark_name&gt; &lt;string:end_mark_name&gt;</p><p>sax # Select &quot;sax&quot; as the current track. setpos 2.5 # Move the playhead to 2.5 seconds. mark sax_start # Create a mark sp 120.5 # Move playhead to 120.5 seconds. mark sax_end # Create another mark set-region sax_start sax_end # Play only the audio from 2.5 to 120.5 seconds.</p> <p><b>add-region</b> - Make a copy of the current track using the supplied a region definition. The original track is untouched.</p>

<p>add-region &lt;string:start_mark_name&gt; | &lt;float:start_time&gt; &lt;string:end_mark_name&gt; | &lt;float:end_time&gt; [ &lt;string:region_name&gt; ]</p><p>sax # Select &quot;sax&quot; as the current track. add-region sax_start 66.7 trimmed_sax # Create &quot;trimmed_sax&quot;, a copy of &quot;sax&quot; with a region defined # from mark &quot;sax_start&quot; to 66.7 seconds.</p> <p><b>remove-region</b> (rrg) - Remove the region definition from the current track. Remove the current track if it is an auxiliary track.</p>

<p>remove-region</p>
<p><b>shift-track</b> (shift playat pat) - Choose an initial delay before playing a track or region. Can be reversed by unshift-track.</p>

<p>shift-track &lt;string:start_mark_name&gt; | &lt;integer:start_mark_index | &lt;float:start_seconds&gt;</p><p>piano # Select &quot;piano&quot; as current track. shift 6.7 # Move the start of track to 6.7 seconds.</p> <p><b>unshift-track</b> (unshift) - Restore the playback start time of a track or region to 0.</p>

<p>unshift-track</p>
<p><b>modifiers</b> (mods mod) - Add/show modifiers for the current track (man ecasound for details). This provides direct control over Ecasound track modifiers It is not needed for normal work.</p>

<p>modifiers [ Audio file sequencing parameters ]</p><p>modifiers select 5 15.2 # Apply Ecasound's select modifier to the current track. # The usual way to accomplish this is with a region definition.</p> <p><b>nomodifiers</b> (nomods nomod) - Remove modifiers from the current track.</p>

<p>nomodifiers</p>
<p><b>normalize</b> (ecanormalize) - Apply ecanormalize to the current track version. This will raise the gain/volume of the current track as far as possible without clipping and store it that way on disk. Note: this will permanently change the file.</p>

<p>normalize</p>
<p><b>fixdc</b> (ecafixdc) - Fix the DC-offset of the current track using ecafixdc. Note: This will permanently change the file.</p>

<p>fixdc</p>
<p><b>autofix-tracks</b> (autofix) - Apply ecafixdc and ecanormalize to all current versions of all tracks, set to playback (MON).</p>

<p>autofix-tracks</p>
<p><b>remove-track</b> - Remove the current track with its effects, inserts, etc. Audio files are unchanged.</p>

<p>remove-track</p> <h3>Group commands</h3>
<p><b>bus-version</b> (bver gver) - Set the default monitoring version for tracks in the current bus.</p>

<p>bus-version</p>
<p><b>bus-on</b> - Restore tracks belonging to bus after bus-off</p>

<p>bus-on</p>
<p><b>bus-off</b> - Turn off tracks belonging to current bus</p>

<p>bus-off</p>
<p><b>add-bunch</b> (abn) -</p>

<p>add-bunch &lt;string:bunch_name&gt; [ &lt;string:track_name_1&gt; | &lt;integer:track_index_1&gt; ] ...</p><p>add-bunch strings violin cello bass # Create a bunch &quot;strings&quot; with tracks violin, cello and bass. for strings; mute # Mute all tracks in the strings bunch. for strings; vol * 0.8 # Lower the volume of all tracks in bunch &quot;strings&quot; by a # a factor of 0.8.</p> <p><b>list-bunches</b> (lbn) - Display a list of all bunches and their tracks.</p>

<p>list-bunches</p>
<p><b>remove-bunch</b> (rbn) - Remove the specified bunches. This does not remove the tracks, only the grouping.</p>

<p>remove-bunch &lt;string:bunch_name&gt; [ &lt;string:bunch_name&gt; ] ...</p>
<p><b>add-to-bunch</b> (atbn) - Add track(s) to an existing bunch.</p>

<p>add-to-bunch &lt;string:bunch_name&gt; &lt;string:track1&gt; [ &lt;string:track2&gt; ] ...</p><p>add-to-bunch woodwind oboe sax flute</p> <h3>Project commands</h3>
<p><b>commit</b> (cm) - Commit Nama's current state</p>

<p>commit &lt;string:message&gt;</p>
<p><b>tag</b> - Git tag the current branch HEAD commit</p>

<p>tag &lt;string:tag_name&gt; [&lt;string:message&gt;]</p>
<p><b>branch</b> (br) - Change to named branch</p>

<p>branch &lt;string:branch_name&gt;</p>
<p><b>list-branches</b> (lb lbr) - List branches</p>

<p>list-branches</p>
<p><b>new-branch</b> (nbr) - Create a new branch</p>

<p>new-branch &lt;string:new-branch_name&gt; [&lt;string:existing_branch_name&gt;]</p>
<p><b>save-state</b> (keep save) - Save the project settings as file or git snapshot</p>

<p>save-state [ &lt;string:settings_target&gt; [ &lt;string:message&gt; ] ]</p>
<p><b>get-state</b> (get recall retrieve) - Retrieve project settings from file or snapshot</p>

<p>get-state &lt;string:settings_target&gt;</p>
<p><b>list-projects</b> (lp) - List all projects. This will list all Nama projects, which are stored in the Nama project root directory.</p>

<p>list-projects</p>
<p><b>new-project</b> (create) - Create or open a new empty Nama project.</p>

<p>new-project &lt;string:new-project-name&gt;</p><p>create jam</p> <p><b>load-project</b> (load) - Load an existing project. This will load the project from the default project state file. If you wish to load a project state saved to a user specific file, load the project and then use get-state.</p>

<p>load-project &lt;string:existing_project-name&gt;</p><p>load my_old_song</p> <p><b>project-name</b> (project name) - Display the name of the current project.</p>

<p>project-name</p>
<p><b>new-project-template</b> (npt) - Make a project template based on the current project. This will include tracks and busses.</p>

<p>new-project-template &lt;string:template_name&gt; [ &lt;string:template_description&gt; ]</p><p>new-project_template my_band_setup &quot;tracks and busses for bass, drums and me&quot;</p> <p><b>use-project-template</b> (upt apt) - Use a template to create tracks in a newly created, empty project.</p>

<p>use-project-template &lt;string:template_name&gt;</p><p>apt my_band_setup # Will add all the tracks for your basic band setup.</p> <p><b>list-project-templates</b> (lpt) - List all project templates.</p>

<p>list-project-templates</p>
<p><b>destroy-project-template</b> - Remove one or more project templates.</p>

<p>destroy-project-template &lt;string:template_name1&gt; [ &lt;string:template_name2&gt; ] ...</p> <h3>Setup commands</h3>
<p><b>generate</b> (gen) - Generate an Ecasound chain setup for audio processing manually. Mainly useful for diagnostics and debugging.</p>

<p>generate</p>
<p><b>arm</b> - Generate and connect a setup to record or playback. If you are in dodle or preview mode, this will bring you back to normal mode.</p>

<p>arm</p>
<p><b>arm-start</b> (arms) - Generate and connect the setup and then start. This means, that you can directly record or listen to your tracks.</p>

<p>arm-start</p>
<p><b>connect</b> (con) - Connect the setup, so everything is ready to run. Ifusing JACK, this means, that Nama will connect to all the necessary JACK ports.</p>

<p>connect</p>
<p><b>disconnect</b> (dcon) - Disconnect the setup. If running with JACK, this will disconnect from all JACK ports.</p>

<p>disconnect</p>
<p><b>show-chain-setup</b> (chains) - Show the underlying Ecasound chain setup for the current working condition. Mainly useful for diagnostics and debugging.</p>

<p>show-chain-setup</p>
<p><b>loop</b> (l) - Loop the playback between two points. Can be stopped with loop_disable</p>

<p>loop &lt;string:start_mark_name&gt; | &lt;integer:start_mark_index&gt; | &lt;float:start_time_in_secs&gt; &lt;string:end_mark_name&gt; | &lt;integer:end_mark_index&gt; | &lt;float:end_time_in_secs&gt;</p><p>loop 1.5 10.0 # Loop between 1.5 and 10.0 seconds. loop 1 5 # Loop between marks with indices 1 and 5, see list-marks. loop sax_start 12.6 # Loop between mark sax_start and 12.6 seconds.</p> <p><b>noloop</b> (nl) - Disable looping.</p>

<p>noloop</p> <h3>Effect commands</h3>
<p><b>add-controller</b> (acl) - Add a controller to an effect (current effect, by default). Controllers can be modified by using mfx and removed using rfx.</p>

<p>add-controller [ &lt;string:operator_id&gt; ] &lt;string:effect_code&gt; [ &lt;float:param1&gt; &lt;float:param2&gt; ] ...</p><p>add-effect etd 100 2 2 50 50 # Add a stero delay of 100ms. # the delay will get the effect ID E . # Now we want to slowly change the delay to 200ms. acl E klg 1 100 200 2 0 100 15 200 # Change the delay time linearly (klg)</p> <p><b>add-effect</b> (afx) - Add an effect</p>

<p>add-effect [ (before &lt;fx_alias&gt; | first | last ) ] &lt;fx_alias&gt; [ &lt;float:param1&gt; &lt;float:param2&gt;... ] &quot;before&quot;, &quot;first&quot; and &quot;last&quot; can be abbreviated &quot;b&quot;, &quot;f&quot; and &quot;l&quot;, respectively.</p><p>We want to add the decimator effect (a LADSPA plugin). help-effect decimator # Print help about its paramters/controls. <br/> # We see two input controls: bitrate and samplerate afx decimator 12 22050 # prints &quot;Added GO (Decimator)&quot; # We have added the decimator with 12bits and a sample rate of 22050Hz. # GO is the effect ID, which you will need to modify it.</p> <p><b>add-effect-last</b> (afxl) - Same as add-effect last</p>

<p>add-effect-last &lt;fx_alias&gt; [ &lt;float:param1&gt; &lt;float:param2&gt;... ]</p>
<p><b>add-effect-first</b> (afxf) - Same as add-effect first</p>

<p>add-effect-first &lt;fx_alias&gt; [ &lt;float:param1&gt; &lt;float:param2&gt;... ]</p>
<p><b>add-effect-before</b> (afxb insert-effect ifx) - Same as add-effect before</p>

<p>add-effect-before &lt;fx_alias&gt; &lt;fx_alias&gt; [ &lt;float:param1&gt; &lt;float:param2&gt;... ]</p>
<p><b>modify-effect</b> (mfx) - Modify effect parameter(s).</p>

<p>modify-effect [ &lt;fx_alias&gt; ] &lt;integer:parameter&gt; [ + | - | * | / ] &lt;float:value&gt; fx_alias can be: a position, effect ID, nickname or effect code</p><p>To change the roomsize of our reverb effect to 62 lfx # We see that reverb has unique effect ID AF and roomsize is the # first parameter. mfx AF 1 62 # mfx AF,BG 1 75 # Change the first parameter of both AF and BG to 75. # mfx CE 6,10 -3 # Change parameters 6 and 10 of effect CE to -3 # mfx D 4 + 10 # Increase the fourth parameter of effect D by 10. # mfx A,B,C 3,6 * 5 # Adjust parameters 3 and 6 of effect A, B and C by a factor of 5.</p> <p><b>remove-effect</b> (rfx) - Remove effects. They don't have to be on the current track.</p>

<p>remove-effect &lt;fx_alias1&gt; [ &lt;fx_alias2&gt; ] ...</p>
<p><b>position-effect</b> (pfx) - Position an effect before another effect (use 'ZZZ' for end).</p>

<p>position-effect &lt;string:id_to_move&gt; &lt;string:position_id&gt;</p><p>position-effect G F # Move effect with unique ID G immediately before effect F</p> <p><b>show-effect</b> (sfx) - Show information about an effect, defaulting to current effect</p>

<p>show-effect [ &lt;string:effect_id1&gt; ] [ &lt;string:effect_id2&gt; ] ...</p><p>sfx # Display name, unique ID and parameters/controls of the current effect. sfx H # Display info on effect with unique ID H. H becomes the current effect.</p> <p><b>dump-effect</b> (dfx) - Dump all data of current effect object</p>

<p>dump-effect</p>
<p><b>list-effects</b> (lfx) - Print a short list of all effects on the current track, only including unique ID and effect name.</p>

<p>list-effects</p>
<p><b>add-insert</b> (ain) - Add an external send/return insert to current track.</p>

<p>add-insert External: ( pre | post ) &lt;string:send_id&gt; [ &lt;string:return_id&gt; ] Local wet/dry: local</p><p>add-insert pre jconvolver # Add a prefader insert. The current track signal is sent # to jconvolver and returned to the vol/pan controls. add-insert post jconvolver csound # Send the current track postfader signal (after vol/pan # controls) to jconvolver, getting the return from csound. guitar # Select the guitar track ain local # Create a local insert guitar-1-wet # Select the wet arm afx G2reverb 50 5.0 0.6 0.5 0 -16 -20 # add a reverb afx etc 6 100 45 2.5 # add a chorus effect on the reverbed signal guitar # Change back to the main guitar track wet 25 # Set the balance between wet/dry track to 25% wet, 75% dry.</p> <p><b>set-insert-wetness</b> (wet) - Set wet/dry balance of the insert for the current track. The balance is given in percent, 0 meaning dry and 100 wet signal only.</p>

<p>set-insert-wetness [ pre | post ] &lt;n_wetness&gt;</p><p>wet pre 50 # Set the prefader insert to be balanced 50/50 wet/dry. wet 100 # Simpler if there's only one insert</p> <p><b>remove-insert</b> (rin) - Remove an insert from the current track.</p>

<p>remove-insert [ pre | post ]</p><p>rin # If there is only one insert on the current track, remove it. remove-insert post # Remove the postfader insert from the current track.</p> <p><b>ctrl-register</b> (crg) - List all Ecasound controllers. Controllers include linear controllers and oscillators.</p>

<p>ctrl-register</p>
<p><b>preset-register</b> (prg) - List all Ecasound effect presets. See the Ecasound manpage for more detail on effect_presets.</p>

<p>preset-register</p>
<p><b>ladspa-register</b> (lrg) - List installed LADSPA plugins</p>

<p>ladspa-register</p> <h3>Mark commands</h3>
<p><b>list-marks</b> (lmk lm) - List all marks with index, name and their respective positions in time.</p>

<p>list-marks</p>
<p><b>to-mark</b> (tmk tom) - Move the playhead to the named mark or mark index.</p>

<p>to-mark &lt;string:mark_name&gt; | &lt;integer:mark_index&gt;</p><p>to-mark sax_start # Jump to the position marked by sax_mark. tmk 2 # Move to the mark with the index 2.</p> <p><b>add-mark</b> (mark amk k) - Drop a new mark at the current playback position. this will fail, if a mark is already placed on that exact position.</p>

<p>add-mark [ &lt;string:mark_id&gt; ]</p><p>mark start # Create a mark named &quot;start&quot; at the current position.</p> <p><b>remove-mark</b> (rmk) - Remove a mark</p>

<p>remove-mark [ &lt;string:mark_name&gt; | &lt;integer:mark_index&gt; ]</p><p>remove-mark start # remove the mark named start rmk 16 # Remove the mark with the index 16. rmk # Remove the current mark</p> <p><b>next-mark</b> (nmk) - Move the playhead to the next mark.</p>

<p>next-mark</p>
<p><b>previous-mark</b> (pmk) - Move the playhead to the previous mark.</p>

<p>previous-mark</p>
<p><b>name-mark</b> - Give a name to the current mark.</p>

<p>name-mark &lt;string:mark_name&gt;</p>
<p><b>modify-mark</b> (move-mark mmk) - Change the position (time) of the current mark.</p>

<p>modify-mark [ + | - ] &lt;float:seconds&gt;</p><p>move-mark + 2.3 # Move the current mark 2.3 seconds forward from its mmk 16.8 # Move the current mark to 16.8 seconds, no matter, where it is now.</p> <h3>Diagnostics commands</h3>
<p><b>engine-status</b> (egs) - Display the Ecasound audio processing engine status.</p>

<p>engine-status</p>
<p><b>dump-track</b> (dump) - Dump current track data.</p>

<p>dump-track</p>
<p><b>dump-group</b> (dumpg) - Dump group settings for user tracks.</p>

<p>dump-group</p>
<p><b>dump-all</b> (dumpa) - Dump most internal state data.</p>

<p>dump-all</p>
<p><b>dump-io</b> - Show chain inputs and outputs.</p>

<p>dump-io</p> <h3>Help commands</h3>
<p><b>list-history</b> (lh) - List the command history. Every project stores its own command history.</p>

<p>list-history</p> <h3>Bus commands</h3>
<p><b>add-submix-cooked</b> - Create a submix using all tracks in bus &quot;Main&quot;</p>

<p>add-submix-cooked &lt;string:name&gt; &lt;destination&gt;</p><p>add-submix-cooked front_of_house 7 # send a custom mix named &quot;front_of_house&quot; # to soundcard channels 7/8</p> <p><b>add-submix-raw</b> (asr) - Add a submix using tracks in Main bus (unprocessed signals, lower latency)</p>

<p>add-submix-raw &lt;string:name&gt; &lt;destination&gt;</p><p>asbr Reverb jconv # Add a raw send bus called Reverb, with its output</p> <p><b>add-bus</b> (abs) - Add a sub bus. This is a bus, as known from other DAWs. The default output goes to a mix track and that is routed to the mixer (the Main track). All busses begin with a capital letter!</p>

<p>add-bus &lt;string:name&gt; [ &lt;string:track_name&gt; | &lt;string:jack_client&gt; | &lt;integer:soundcard_channel&gt; ]</p><p>abs Brass # Add a bus, &quot;Brass&quot;, routed to the Main bus (e.g. mixer) abs special csound # Add a bus, &quot;special&quot; routed to JACK client &quot;csound&quot;</p> <p><b>update-submix</b> (usm) - Include tracks added since the submix was created.</p>

<p>update-submix &lt;string:name&gt;</p><p>update-submix Reverb</p> <p><b>remove-bus</b> - Remove a bus or submix</p>

<p>remove-bus &lt;string:bus_name&gt;</p>
<p><b>list-buses</b> (lbs) - List buses and their parameters (TODO).</p>

<p>list-buses</p>
<p><b>set-bus</b> (sbs) - Set bus parameters. This command is intended for advanced users.</p>

<p>set-bus &lt;string:busname&gt; &lt;key&gt; &lt;value&gt;</p> <h3>Effect commands</h3>
<p><b>overwrite-effect-chain</b> (oec) - Create a new effect chain, overwriting an existing one of the same name.</p>

<p>overwrite-effect-chain Same as for new-effect-chain</p>
<p><b>new-effect-chain</b> (nec) - Create an effect chain, a named list of effects with all parameter settings. Useful for storing effect setups for particular instruments.</p>

<p>new-effect-chain &lt;string:name&gt; [ &lt;effect_id_1&gt; &lt;effect_id_2&gt;... ]</p><p>new-effect-chain my_piano # Create a new effect chain, &quot;my_piano&quot;, storing all # effects and their settings from the current track # except the fader (vol/pan) settings. nec my_guitar A C F G H # Create a new effect chain, &quot;my_guitar&quot;, # storing the effects with IDs A, C, F, G, H and # their respective settings.</p> <p><b>delete-effect-chain</b> (dec destroy-effect-chain) - Delete an effect chain definition. Does not affect the project state. This command is not reversible by undo.</p>

<p>delete-effect-chain &lt;string:effect_chain_name&gt;</p>
<p><b>find-effect-chains</b> (fec lec) - Dump effect chains, filtering on key pairs (if provided)</p>

<p>find-effect-chains [ &lt;string:key_1&gt; &lt;string:value_1&gt; ] ...</p><p>fec # List all effect chains with their effects.</p> <p><b>find-user-effect-chains</b> (fuec leca) - List all *user* created effect chains, matching key/value pairs, if provided.</p>

<p>find-user-effect-chains [ &lt;string:key_1&gt; &lt;string:value_1&gt; ] ...</p>
<p><b>bypass-effects</b> (bypass bfx) - Bypass effects on the current track. With no parameters default to bypassing the current effect.</p>

<p>bypass-effects [ &lt;string:effect_id_1&gt; &lt;string:effect_id_2&gt;... | 'all' ]</p><p>bypass all # Bypass all effects on the current track, except vol and pan. bypass AF # Only bypass the effect with the unique ID AF.</p> <p><b>bring-back-effects</b> (restore-effects bbfx) - Restore effects. If no parameter is given, the default is to restore the current effect.</p>

<p>bring-back-effects [ &lt;string:effect_id_1&gt; &lt;string:effect_id_2&gt; ... | 'all' ]</p><p>bbfx # Restore the current effect. restore_effect AF # Restore the effect with the unique ID AF. bring-back-effects all # Restore all effects.</p> <p><b>new-effect-profile</b> (nep) - Create a new effect profile. An effect profile is a named group of effect chains for multiple tracks. Useful for storing a basic template of standard effects for a group of instruments, like a drum kit.</p>

<p>new-effect-profile &lt;string:bunch_name&gt; [ &lt;string:effect_profile_name&gt; ]</p><p>add-bunch Drums snare toms kick # Create a buch called Drums. nep Drums my_drum_effects # Create an effect profile, call my_drum_effects</p> <p><b>apply-effect-profile</b> (aep) - Apply an effect profile. this will add all the effects in it to the list of tracks stored in the effect profile. Note: You must give the tracks the same names as in the original project, where you created the effect profile.</p>

<p>apply-effect-profile &lt;string:effect_profile_name&gt;</p>
<p><b>destroy-effect-profile</b> - Delete an effect profile. This will delete the effect profile definition from your disk. All projects, which use this effect profile will NOT be affected.</p>

<p>destroy-effect-profile &lt;string:effect_profile_name&gt;</p>
<p><b>list-effect-profiles</b> (lep) - List all effect profiles.</p>

<p>list-effect-profiles</p>
<p><b>show-effect-profiles</b> (sepr) - List effect profile.</p>

<p>show-effect-profiles</p>
<p><b>full-effect-profiles</b> (fep) - Dump effect profile data structure.</p>

<p>full-effect-profiles</p> <h3>Track commands</h3>
<p><b>cache-track</b> (cache ct bounce freeze) - Cache the current track. Same as freezing or bouncing. This is useful for larger projects or low-power CPUs, since effects do not have to be recomputed for subsequent engine runs. Cache_track stores the effects-processed output of the current track as a new version (WAV file) which becomes the current version. The current effects, inserts and region definition are removed and stored. To go back to the original track state, use the uncache-track command. The show-track display appends a &quot;c&quot; to version numbers created by cache-track (and therefore reversible by uncache)</p>

<p>cache-track [ &lt;float:additional_processing_time&gt; ]</p><p>cache 10 # Cache the curent track and append 10 seconds extra time,</p> <h3>Effect commands</h3>
<p><b>uncache-track</b> (uncache unc) - Select the uncached track version. This restores effects, but not inserts.</p>

<p>uncache-track</p> <h3>General commands</h3>
<p><b>do-script</b> (do) - Execute Nama commands from a file in the main project's directory or in the Nama project root directory. A script is a list of Nama commands, just as you would type them on the Nama prompt.</p>

<p>do-script &lt;string:filename&gt;</p><p>do prepare_my_drums # Execute the script prepare_my_drums.</p> <p><b>scan</b> - Re-read the project's .wav directory. Mainly useful for troubleshooting.</p>

<p>scan</p> <h3>Effect commands</h3>
<p><b>add-fade</b> (afd fade) - Add a fade-in or fade-out to the current track.</p>

<p>add-fade ( in | out ) marks/times (see examples)</p><p>fade in mark1 # Fade in,starting at mark1 and using the <br/> # default fade time of 0.5 seconds. fade out mark2 2 # Fade out over 2 seconds, starting at mark2 . fade out 2 mark2 # Fade out over 2 seconds, ending at mark2 . fade in mark1 mark2 # Fade in starting at mark1, ending at mark2 .</p> <p><b>remove-fade</b> (rfd) - Remove a fade from the current track.</p>

<p>remove-fade &lt;integer:fade_index_1&gt; [ &lt;integer:fade_index_2&gt; ] ...</p><p>list-fade # Print a list of all fades and their tracks. rfd 2 # Remove the fade with the index (n) 2.</p> <p><b>list-fade</b> (lfd) - List all fades.</p>

<p>list-fade</p> <h3>Track commands</h3>
<p><b>add-comment</b> (comment ac) - Add a comment to the current track (replacing any previous comment). A comment maybe a short description, notes on instrument settings, etc.</p>

<p>add-comment &lt;string:comment&gt;</p><p>ac &quot;Guitar, treble on 50%&quot;</p> <p><b>remove-comment</b> (rc) - Remove a comment from the current track.</p>

<p>remove-comment</p>
<p><b>show-comment</b> (sc) - Show the comment for the current track.</p>

<p>show-comment</p>
<p><b>show-comments</b> (sca) - Show all track comments.</p>

<p>show-comments</p>
<p><b>add-version-comment</b> (avc) - Add a version comment (replacing any previous user comment). This will add a comment for the current version of the current track.</p>

<p>add-version-comment &lt;string:comment&gt;</p><p>avc &quot;The good take with the clear 6/8&quot;</p> <p><b>remove-version-comment</b> (rvc) - Remove version comment(s) from the current track.</p>

<p>remove-version-comment</p>
<p><b>show-version-comment</b> (svc) - Show version comment(s) of the curent track.</p>

<p>show-version-comment</p>
<p><b>show-version-comments-all</b> (svca) - Show all version comments for the current track.</p>

<p>show-version-comments-all</p>
<p><b>add-system-version-comment</b> (asvc) - Set a system version comment. Useful for testing and diagnostics.</p>

<p>add-system-version-comment &lt;string:comment&gt;</p> <h3>Edit commands</h3>
<p><b>new-edit</b> (ned) - Create an edit for the current track and version.</p>

<p>new-edit</p>
<p><b>set-edit-points</b> (sep) - Mark play-start, record-start and record-end positions for the current edit.</p>

<p>set-edit-points</p>
<p><b>list-edits</b> (led) - List all edits for current track and version.</p>

<p>list-edits</p>
<p><b>select-edit</b> (sed) - Select an edit to modify or delete. After selection it is the current edit.</p>

<p>select-edit &lt;integer:edit_index&gt;</p>
<p><b>end-edit-mode</b> (eem) - Switch back to normal playback/record mode. The track will play full length again. Edits are managed via a sub- bus.</p>

<p>end-edit-mode</p>
<p><b>destroy-edit</b> - Remove an edit and all associated audio files. If no parameter is given, the default is to destroy the current edit. Note: The data will be lost permanently. Use with care!</p>

<p>destroy-edit [ &lt;integer:edit_index&gt; ]</p>
<p><b>preview-edit-in</b> (pei) - Play the track region without the edit segment.</p>

<p>preview-edit-in</p>
<p><b>preview-edit-out</b> (peo) - Play the removed edit segment.</p>

<p>preview-edit-out</p>
<p><b>play-edit</b> (ped) - Play a completed edit.</p>

<p>play-edit</p>
<p><b>record-edit</b> (red) - Record an audio file for the current edit.</p>

<p>record-edit</p>
<p><b>edit-track</b> (et) - Set the edit track as the current track.</p>

<p>edit-track</p>
<p><b>host-track-alias</b> (hta) - Set the host track alias as the current track.</p>

<p>host-track-alias</p>
<p><b>host-track</b> (ht) - Set the host track (edit sub-bus mix track) as the current track.</p>

<p>host-track</p>
<p><b>version-mix-track</b> (vmt) - Set the version mix track as the current track.</p>

<p>version-mix-track</p>
<p><b>play-start-mark</b> (psm) - Select (and move to) play start mark of the current edit.</p>

<p>play-start-mark</p>
<p><b>rec-start-mark</b> (rsm) - Select (and move to) rec start mark of the current edit.</p>

<p>rec-start-mark</p>
<p><b>rec-end-mark</b> (rem) - Select (and move to) rec end mark of the current edit.</p>

<p>rec-end-mark</p>
<p><b>set-play-start-mark</b> (spsm) - Set play-start-mark to the current playback position.</p>

<p>set-play-start-mark</p>
<p><b>set-rec-start-mark</b> (srsm) - Set rec-start-mark to the current playback position.</p>

<p>set-rec-start-mark</p>
<p><b>set-rec-end-mark</b> (srem) - Set rec-end-mark to current playback position.</p>

<p>set-rec-end-mark</p>
<p><b>disable-edits</b> (ded) - Turn off the edits for the current track and playback the original WAV file. This will remove the edit bus.</p>

<p>disable-edits</p>
<p><b>merge-edits</b> (med) - Mix edits and original into a new host-track. this will write a new audio file to disk and the host track will have a new version for this.</p>

<p>merge-edits</p> <h3>Track commands</h3>
<p><b>explode-track</b> - Make the current track into a sub bus, with one track for each version.</p>

<p>explode-track</p>
<p><b>move-to-bus</b> (mtb) - Move the current track to another bus. A new track is always in the Main bus. So to reverse this action use move-to-bus Main .</p>

<p>move-to-bus &lt;string:bus_name&gt;</p><p>asub Drums # Create a new sub bus, called Drums. snare # Make snare the current track. mtb Drums # Move the snare track into the sub bus Drums.</p> <p><b>promote-version-to-track</b> (pvt) - Create a read-only track using the specified version of the current track.</p>

<p>promote-version-to-track &lt;integer:version_number&gt;</p> <h3>General commands</h3>
<p><b>read-user-customizations</b> (ruc) - Re-read the user customizations file 'custom.pl'.</p>

<p>read-user-customizations</p> <h3>Setup commands</h3>
<p><b>limit-run-time</b> (lr) - Stop recording after the last audio file finishes playing. Can be turned off with limit-run-time_off.</p>

<p>limit-run-time [ &lt;float:additional_seconds&gt; ]</p>
<p><b>limit-run-time-off</b> (lro) - Disable the recording stop timer.</p>

<p>limit-run-time-off</p>
<p><b>offset-run</b> (ofr) - Record/play from a mark, rather than from the start, i.e. 0.0 seconds.</p>

<p>offset-run &lt;string:mark_name&gt;</p>
<p><b>offset-run-off</b> (ofro) - Turn back to starting from 0.</p>

<p>offset-run-off</p> <h3>General commands</h3>
<p><b>view-waveform</b> (wview) - Launch mhwavedit to view/edit waveform of the current track and version. This requires to start Nama on a graphical terminal, like xterm or gterm or from GNOME via alt+F2 .</p>

<p>view-waveform</p>
<p><b>edit-waveform</b> (wedit) - Launch audacity to view/edit the waveform of the current track and version. This requires starting Nama on a graphical terminal like xterm or gterm or from GNOME starting Nama using alt+F2 .</p>

<p>edit-waveform</p> <h3>Setup commands</h3>
<p><b>rerecord</b> (rerec) - Record as before. This will set all the tracks to record, which have been recorded just before you listened back.</p>

<p>rerecord</p><p>for piano guitar;rec # Set piano and guitar track to record. # do your recording and ilstening. # You want to record another version of both piano and guitar: rerec # Sets piano and guitar to record again.</p> <h3>Track commands</h3>
<p><b>analyze-level</b> (anl) - Print Ecasound amplitude analysis for current track. This will show highest volume and statistics.</p>

<p>analyze-level</p> <h3>General commands</h3>
<p><b>for</b> - Execute command(s) for several tracks.</p>

<p>for &lt;string:track_name_1&gt; [ &lt;string:track_name_2&gt;} ... ; &lt;string:commands&gt;</p><p>for piano guitar; vol - 3; pan 75 # reduce volume and pan right for snare kick toms cymbals; mtb Drums # move tracks to bus Drums</p> <h3>Project commands</h3>
<p><b>git</b> - Execute git command in the project directory</p>

<p>git &lt;string:command_name&gt; [arguments]</p> <h3>Track commands</h3>
<p><b>edit-rec-setup-hook</b> (ersh) - Edit the REC hook script for current track</p>

<p>edit-rec-setup-hook</p>
<p><b>edit-rec-cleanup-hook</b> (erch) - Edit the REC cleanup hook script for current track</p>

<p>edit-rec-cleanup-hook</p>
<p><b>remove-fader-effect</b> (rffx) - Remove vol pan or fader on current track</p>

<p>remove-fader-effect vol | pan | fader</p>
<p><b>rename-track</b> - Rename a track and its WAV files</p>

<p>rename-track &lt;string:old_track&gt; &lt;string:new_track&gt;</p> <h3>Sequence commands</h3>
<p><b>new-sequence</b> (nsq) - Define a new sequence</p>

<p>new-sequence &lt;string:name&gt; &lt;track1, track2,...&gt;</p>
<p><b>select-sequence</b> (slsq) - Select named sequence as current sequence</p>

<p>select-sequence</p>
<p><b>list-sequences</b> (lsq) - List all user sequences</p>

<p>list-sequences</p>
<p><b>show-sequence</b> (ssq) - Display clips making up current sequence</p>

<p>show-sequence</p>
<p><b>append-to-sequence</b> (asq) - Append items to sequence</p>

<p>append-to-sequence [&lt;string:name1&gt;,...]</p><p>asq chorus # append chorus track to current sequence asq # append current track to current sequence</p> <p><b>insert-in-sequence</b> (isq) - Insert items into sequence before index i</p>

<p>insert-in-sequence &lt;string:name1&gt; [&lt;string:name2&gt;,...] &lt;integer:index&gt;</p>
<p><b>remove-from-sequence</b> (rsq) - Remove items from sequence</p>

<p>remove-from-sequence &lt;integer:index1&gt; [&lt;integer:index2&gt;,...]</p>
<p><b>delete-sequence</b> (dsq) - Delete entire sequence</p>

<p>delete-sequence &lt;string:sequence&gt;</p>
<p><b>add-spacer</b> (asp) - Add a spacer to the current sequence, in specified position, or appending (if no position is given)</p>

<p>add-spacer &lt;float:duration&gt; [&lt;integer:position&gt;]</p>
<p><b>convert-to-sequence</b> (csq) - Convert the current track to a sequence</p>

<p>convert-to-sequence</p>
<p><b>merge-sequence</b> (msq) - Cache the current sequence mix track, and set it to PLAY</p>

<p>merge-sequence</p>
<p><b>snip</b> - Create a sequence from the current track by removing the region(s) defined by mark pair(s). Not supported if the current track is already a sequence.</p>

<p>snip &lt;mark_pair1&gt; [&lt;mark_pair2&gt;...]</p><p>snip cut1-start cut1-end cut2-start cut2-end This removes cut1 and cut2 regions from the current track by creating a sequence.</p> <p><b>compose</b> (compose-sequence compose-into-sequence) - Compose a new sequence using the region(s) of the named track defined by mark pair(s). If the sequence of that name exists, append the regions to that sequence (compose-into-sequence).</p>

<p>compose &lt;string:sequence_name&gt; &lt;string:trackname&gt; &lt;mark_pair1&gt; [&lt;mark_pair2&gt;...]</p><p>compose speeches conference-audio speaker1-start speaker1-end speaker2-start speaker2-end This creates a &quot;speeches&quot; sequence with two clips for speaker1 and speaker2.</p> <h3>General commands</h3>
<p><b>undo</b> - Roll back last commit (use &quot;git log&quot; to see specific commands) Note: redo is not supported yet</p>

<p>undo</p>
<p><b>redo</b> - Restore the last undone commit (TODO)</p>

<p>redo</p>
<p><b>show-head-commit</b> (show-head last-command last) - Show the last commit, which undo will roll back. A commit may contain multiple commands.</p>

<p>show-head-commit</p> <h3>Mode commands</h3>
<p><b>eager</b> - Set eager mode</p>

<p>eager on | off</p> <h3>Engine commands</h3>
<p><b>new-engine</b> (neg) - Start a named Ecasound engine, or bind to an existing engine</p>

<p>new-engine &lt;string:engine_name&gt; &lt;integer:port&gt;</p>
<p><b>select-engine</b> (seg) - Select an ecasound engine (advanced users only!)</p>

<p>select-engine &lt;string:engine_name&gt;</p> <h3>Track commands</h3>
<p><b>set-track-engine-group</b> (steg) - Set the current track's engine affiliation</p>

<p>set-track-engine-group &lt;string:engine_name&gt;</p> <h3>Bus commands</h3>
<p><b>set-bus-engine-group</b> (sbeg) - Set the current bus's engine affiliation</p>

<p>set-bus-engine-group &lt;string:engine_name&gt;</p>
<p><b>select-submix</b> (ssm) - Set the target for the trim command</p>

<p>select-submix &lt;string:submix_name&gt;</p>
<p><b>trim-submix</b> (trim tsm) - Control a submix fader</p>

<p>trim-submix</p><p># reduce vol of current track in in_ear_monitor by 3dB select-submix in_ear_monitor trim vol - 3</p> <h3>Effect commands</h3>
<p><b>nickname-effect</b> (nfx nick) - Add a nickname to the current effect (and create an alias)</p>

<p>nickname-effect &lt;lower_case_string:nickname&gt;</p><p>add-track guitar afx Plate nick reverb # current effect gets name &quot;reverb1&quot; mfx reverb1 1 0.05 # modify first reverb effect on current track mfx reverb 1 2 # works, because current track has one effect named &quot;reverb&quot; afx reverb # add another Plate effect, gets name &quot;reverb2&quot; rfx reverb # Error, multiple reverb effects are present on this <br/> # track. Please use a numerical suffix. mfx reverb2 1 3 # modify second reverb effect rfx reverb1 # removes reverb1 ifx reverb2 reverb # insert another reverb effect (reverb3) before reverb2 rfx reverb3 # remove reverb3 rfx reverb # removes reverb2, as it is the sole remain reverb effect</p> <p><b>delete-nickname-definition</b> (dnd) - Delete a nickname definition. Previously named effects keep their names.</p>

<p>delete-nickname-definition</p><p>afx Plate # add Plate effect nick reverb # name it &quot;reverb&quot;, and create a nickname for Plate dnd reverb # removes nickname definition afx reverb # error</p> <p><b>remove-nickname</b> (rnick) - Remove the &quot;name&quot; attribute of the current effect</p>

<p>remove-nickname</p><p>afx Plate nick reverb mfx reverb 1 3 rnick mfx reverb 1 3 # Error: effect named &quot;reverb&quot; not found on current track</p> <p><b>list-nickname-definitions</b> (lnd) - List defined nicknames</p>

<p>list-nickname-definitions</p>
<p><b>set-effect-name</b> (sen) - Set a nickname only (don't creating an alias)</p>

<p>set-effect-name &lt;string:name&gt;</p>
<p><b>set-effect-surname</b> (ses) - Set an effect surname</p>

<p>set-effect-surname &lt;string:surname&gt;</p>
<p><b>remove-effect-name</b> (ren) - Remove current effect name</p>

<p>remove-effect-name</p>
<p><b>remove-effect-surname</b> (res) - Remove current effect surname</p>

<p>remove-effect-surname</p> <h3>Track commands</h3>
<p><b>select-track</b> - Set a particular track as the current, or default track against which track-related commands are executed.</p>

<p>select-track &lt;string:track-name&gt; | &lt;integer:track-number&gt;</p> <h3>commands</h3>
<p><b>edit-tempo-map</b> (etm) - Edit tempo map file</p>

<p>edit-tempo-map</p> <h3>Midi commands</h3>
<p><b>set-tempo</b> (tempo tp) - Set MIDI tempo (bpm)</p>

<p>set-tempo &lt;integer:tempo-setting&gt;</p> <h3>General commands</h3>
<p><b>set-sample-rate</b> (ssr) - Configure the sample rate for the current project or report sample rate if no parameter</p>

<p>set-sample-rate &lt;integer:sample-rate&gt;</p> <h2>REALTIME OPERATION</h2>
<p>Nama selects realtime or nonrealtime parameters based on the <b>realtime_profile</b>, <b>ecasound_buffersize</b> and <b>ecasound_globals</b> fields in <i>.namarc</i>. You can optionally specify the buffersizes as a multiple of the JACK period size. Note that for best realtime operation under JACK you will have to configure jackd appropriately as well.</p>
<p>The <b>realtime</b> and <b>auto</b> profiles are useful when using Nama/Ecasound for live fx processing or live monitoring.</p>
<p>The <b>realtime</b> profile sets a small buffersize and other low latency settings whenever a soundcard or JACK client is connected.</p>
<p>The <b>nonrealtime</b> profile uses a bigger buffer, providing extended margins for stable operation. It is suitable for post-processing, or for recording without live monitoring responsibilities.</p>
<p>The <b>auto</b> profile defaults to nonrealtime settings. It switches to realtime, low-latency settings when a track has a live input.</p> <h2>DIAGNOSTICS</h2>
<p>On any change in setup, the GUI display updates and &quot;show-tracks&quot; command is executed automatically showing what to expect the next time the engine is started.</p>
<p>You can use the &quot;chains&quot; command to verify the Ecasound chain setup. (The Ecasound command &quot;cs-save-as mysetup.ecs&quot; will additionally store all engine data, effects as well as routing.)</p>
<p>The &quot;dump&quot; command displays data for the current track. The &quot;dumpall&quot; command shows all state that would be saved.</p>
<p>This is the same output that is written to the <i>State.yml</i> file when you issue the &quot;save&quot; command.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No latency compensation across signal paths is provided at present. This feature is under development.</p> <h2>SECURITY CONCERNS</h2>
<p>If you are using Nama with the NetECI interface (i.e. if Audio::Ecasound is <i>not</i> installed) you should block TCP port 2868 if your computer is exposed to the Internet.</p> <h2>INSTALLATION</h2>
<p>The following commands, available on Unixlike systems with Perl installed, will pull in Nama and other Perl libraries required for text mode operation:</p>
<p>&quot;cpanm Audio::Nama&quot; -or- &quot;PERL_MM_USE_DEFAULT=1 cpan Audio::Nama&quot;</p>
<p>To use the GUI, you will need to install Tk:</p>
<p>&quot;cpanm Tk&quot;</p>
<p>You may want to install Audio::Ecasound if you prefer not to run Ecasound in server mode:</p>
<p>&quot;cpanm Audio::Ecasound&quot;</p>
<p>You can pull the source code as follows:</p>
<p>&quot;git clone git://github.com/bolangi/nama.git&quot;</p>
<p>Consult the <i>BUILD</i> file for build instructions.</p> <h2>SUPPORT</h2>
<p>The Nama mailing list is a suitable forum for questions regarding Nama installation, usage, bugs, feature requests, etc.</p>
<p>http://www.freelists.org/list/nama</p>
<p>For questions and discussion related to Ecasound</p>
<p>https://lists.sourceforge.net/lists/listinfo/ecasound-list</p> <h2>PATCHES</h2>
<p>The modules that make up this application are the preprocessed output from several source files. Patches against these source files are preferred.</p> <h2>AUTHOR</h2>
<p>Joel Roth, &lt;joelz@pobox.com&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Alex Stone Brett McCoy Dubphil F. Silvain ++ Joy Bausch Julien Claassen ++ Kevin Utter Lars Bjørndal Philippe Schelté Philipp Überbacher Raphaël Mouneyres ++ Rusty Perez S. Massy ++</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2009-2017 by Joel Roth.</p>
<p>This is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License, Version 3.</p>
