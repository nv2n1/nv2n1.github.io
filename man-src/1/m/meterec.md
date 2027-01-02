---
title: "meterec(1)"
name: "meterec"
section: "1"
letter: "m"
url: "/docs/linux/man/1-meterec/"
description: "meterec – console multitrack audio recorder"
---

<p>meterec – console multitrack audio recorder</p>
 <h2>SYNOPSIS</h2>
<pre><code>meterec [ -tpcih ] [ -r ref-level ] [ -o output-format ] [ -s session-name ] [ -j jack-name ] [ -f frequency ] [ -u uuid ]</code></pre><h2>DESCRIPTION</h2>
<p><b>meterec</b> real-time jack ports vu-meter, records specified ports to take file and replays selected take(s).</p>

 <h2>OPTIONS</h2>
<dl> 
<dt>-r ref-level</dt> 
<dd>Adjust the 0dB reference level of the port vu-meter.</dd> 
<dt>-o output-format</dt> 
<dd>´w64´, 'wav', 'ogg' or 'flac'. Format of the take files produced when recording. The same session can use different formats subsequently. Defaults to 'w64' or 'wav'.</dd> 
<dt>-s &lt;session-name&gt;, -s &lt;session-file&gt;</dt> 
<dd>Name of the session beeing recorded. If a file called &lt;session-name&gt;.mrec exists, <b>meterec</b> will execute from the current directory. if a file called &lt;session-file&gt; exists, <b>meterec</b> will change to it's base directory before executing. defaults to ´./meterec.mrec´.</dd> 
<dt>-j jack-name</dt> 
<dd>Name of the <b>meterec</b> client in the jack graph. This name should be specified if using several <b>meterec</b> instances on the same jack server. Using the same &lt;jack-name&gt; for multiple <b>meterec</b> instances is not supported. Defaults to ´meterec´</dd> 
<dt>-f frequency</dt> 
<dd>Set the display refresh rate in frames per second. This setting does not affects the pace at wich command keys can be used, nor the meter peak value fall time.</dd> 
<dt>-u uuid</dt> 
<dd>Universal unique identifyer used by jack-session save/restore managers. <b>WARNING:</b> jack-session requests that directory holding session restore data is erased before session is saved! Make sure you do not use the meterec-session directory or a parent directory to save your jack-session: this would erase all previously recoded audio as well as configuration data for this meterec-session.</dd> 
<dt>-t</dt> 
<dd>Start recording at startup. Default is to start in playback mode. With this option a new take will be captured at startup. This allows to call <b>meterec</b> from a script or do a quick take right from the shell. If recording should only be starting upon user action or when jack-transport goes to roll state, use this option along with <i>-p</i> option.</dd> 
<dt>-p</dt> 
<dd>Do not playback at startup. Default is to start in playback mode. Use this option if you want meterec to wait for user input of jack-transport to start playback.</dd> 
<dt>-i</dt> 
<dd>Do not interact with jack-transport state. By default <b>meterec</b> will set jack-transport state when user start or stop playback and playback will start or stop when jack-transport state changes.</dd> 
<dt>-c</dt> 
<dd>Do not connect automatically to jack ports. By default meterec will use the list of connections stored in &lt;jack-session&gt;.mrec to connect it's ports to other jack clients at startup as well as when these ports becomes available.</dd> 
<dt>-h</dt> 
<dd>Show options and command keys summary.  </dd>
</dl> <h2>COMMAND KEYS (all views)</h2>
<dl> 
<dt>q</dt> 
<dd>Quit</dd> 
<dt>&lt;TAB&gt;</dt> 
<dd>Switch between the different ´views´: vu-meter, edit, connections.</dd> 
<dt>&lt;SPACE&gt;</dt> 
<dd>Start playback, stop playback. unless <b>-i</b> option is used, the jack-transport state will be updated so the other jack clients supporting jack-transport are syncronised with <b>meterec.</b></dd> 
<dt>&lt;ENTER&gt;</dt> 
<dd>Start recording, stop playback and record. At least one port should be in one of the recording modes for recording to start. Also updates jack-transport state.</dd> 
<dt>&lt;BKSPS&gt;</dt> 
<dd>when record is already ongoing, this creates a new take on the fly. This operation allows to have subsequent takes without any gaps in audio. When recording is not ongoing this key will engage the record mode: the recording of audio is pending until playback starts. This allows to have <b>meterec</b> start recording when jack-transport state goes to ´roll´</dd> 
<dt>&lt;UP&gt;</dt> 
<dd>Select port above in the list. Will wrap at list boundaries.</dd> 
<dt>&lt;DOWN&gt;</dt> 
<dd>Well... Select port bellow in the list. Will wrap at list boundaries.</dd> 
<dt>v</dt> 
<dd>Reset maximum level vu-meter markers. Each port will record the maximum signal level reached and display it with a column char ':'. It is sometime usefull to reset these markers for a fresh start.</dd> 
<dt>n</dt> 
<dd>Toggle port names display. Since the port name is located over the vu-meter display it might be annoying when reading levels.</dd> 
<dt>i</dt> 
<dd>Insert name. Helps tidy you workspace by giving each port a meaningfull name.</dd> 
<dt>t</dt> 
<dd>Toggles pass-thru for this port. Depending on the instrument plugged in, it is usefull to have the live audio at the input side available at the output side.</dd> 
<dt>T</dt> 
<dd>Toggles pass thru for all ports.</dd> 
<dt>m</dt> 
<dd>Mute/unmute that port playback. No recoded audio for this port will be played when this port is muted. The audio data coming from the input side due to ´pass-thru´ beeing active is not muted.</dd> 
<dt>M</dt> 
<dd>Mute/unmute all ports playback.</dd> 
<dt>s</dt> 
<dd>Mute all but that port playback (solo). Note this is not standard ´solo´ approach found in mixers as you cannot ´solo´ several ports at the same time.</dd> 
<dt>S</dt> 
<dd>Unmute all ports playback.</dd> 
<dt>r</dt> 
<dd>toggle REC record mode for that port. Available audio from previous take will not be played back when recording.</dd> 
<dt>R</dt> 
<dd>toggle REC record mode for all ports</dd> 
<dt>d</dt> 
<dd>toggle DUB record mode for that port. Available audio from previous take will played along when recording. The resulting take will contain only audio played during the last take.</dd> 
<dt>D</dt> 
<dd>toggle DUB record mode for all ports</dd> 
<dt>o</dt> 
<dd>toggle OVR record mode for that port. Available audio from previous take will played along when recording. The resulting take will contain a mix of audio played during the last take and audio from previous take. When using this record mode, you should use take-locking to precisely control what is the track that will be mixed when recodring. Remeber to remove the lock to be able to ear the result!</dd> 
<dt>O</dt> 
<dd>toggle OVR record mode for all ports</dd> 
<dt>&lt;SHIFT&gt;F1-F12</dt> 
<dd>Set time index. Current playhead position will be stored in this index.</dd> 
<dt>F1-F12</dt> 
<dd>Jump to time index. When playback is ongoing, playhead will jump to stored time index. No action if this time index is not set or if in record state.</dd> 
<dt>&lt;CTRL&gt;F1-F12</dt> 
<dd>Use time index as loop boundary. Will be used at upper or lower bound depending on time index value and already programmed loop boundary. If the time index was not set, current playhead time will be used and stored for this time index.</dd> 
<dt>+</dt> 
<dd>Use current time as loop boundary. Usefull for setting a loop quickly.</dd> 
<dt>-</dt> 
<dd>Clear loop boundaries. Playback will keep on reading once the former loop upper bound is reached.</dd> 
<dt>/</dt> 
<dd>Clear loop lower bound. Programming a new bound will move the remaining bound to lower bound if it is upper than remaingin upper bound.</dd>
</dl>
<dl> 
<dt>*</dt> 
<dd>Clear loop upper bound. Programming a new bound will move the remaining bound to upper bound if it is lower than remaingin lower bound.</dd>
</dl>
<dl> 
<dt>&lt;HOME&gt;</dt> 
<dd>Be kind, rewind.  </dd>
</dl> <h2>COMMAND KEYS (vu-meter)</h2>
<dl> 
<dt>&lt;RIGHT&gt;</dt> 
<dd>Seek forward 5 seconds</dd> 
<dt>&lt;LEFT&gt;&quot;</dt> 
<dd>Seek backward 5 seconds  </dd>
</dl> <h2>COMMAND KEYS (edit)</h2>
<dl> 
<dt>&lt;RIGHT&gt;</dt> 
<dd>Select next take</dd> 
<dt>&lt;LEFT&gt;&quot;</dt> 
<dd>Select previous take</dd> 
<dt>l</dt> 
<dd>Lock/unlock selected track for playback</dd> 
<dt>L</dt> 
<dd>Lock/unlock selected track for playback and clear all other locks for this port</dd> 
<dt>a</dt> 
<dd>Lock/unlock selected take for playback</dd> 
<dt>A</dt> 
<dd>Lock/unlock selected take for playback and clear all other locks in the session  </dd>
</dl> <h2>COMMAND KEYS (connections)</h2>
<dl> 
<dt>&lt;RIGHT&gt;</dt> 
<dd>Select port column on the right</dd> 
<dt>&lt;LEFT&gt;</dt> 
<dd>Select port column on the left.</dd> 
<dt>c</dt> 
<dd>Connect ports.</dd> 
<dt>x</dt> 
<dd>Disconnect ports.</dd> 
<dt>w</dt> 
<dd>toggle ports connections.  </dd>
</dl> <h2>FEATURES</h2>
<dl> 
<dt>Monitor port</dt> 
<dd><b>meterec</b> has an extra output port called 'monitor' that is providing a copy of audio signal available at the input side of the currently selected port.  </dd> 
<dt>Take-locking</dt> 
<dd>By default <b>meterec</b> will play the latest take for a given port when playing back or recording with DUB or OVR mode. If you want to play an other take you have to set a lock on the particular tack you want to ear. This is done in ´edit view´. If a port has lock for several tracks, the track recorded during the latest take will be played (most recent).  </dd> 
<dt>Loops</dt> 
<dd>Setting loop boundaries will not make <b>meterec</b> jump into the loop right away. Only once the upper loop bound is reached, playback will jump to lower bound.  </dd> 
<dt>Ports connection</dt> 
<dd>The connection views show 3 ports columns. On the left: all available output ports of jack clients other than this <b>meterec</b> instance. On the right: all available input ports of jack clients other that this client. The middle columns shows all <b>meterec</b> ports available in this session. To connect 2 ports first select the <b>meterec</b> port you want to connect in the middle column, then go to left or right colum and browse to the port you wish to connect to and hit the ´c´ key. Connected ports will be shown by a '+' sign and highligted if your console allows. For all ports, a ´-&gt;´ sign between the input side and the ouput side show if this port is in pass-thru mode.  </dd>
</dl> <h2>INTERRUPT</h2>
<p>You can abort <b>meterec</b> at any time by pressing Ctrl-C. The current state will be saved to &lt;session-name&gt;.mrec before <b>meterec exits.</b></p>
 <h2>FILES</h2>
<dl> 
<dt>&lt;session-file&gt;, &lt;session-name&gt;.mrec</dt> 
<dd>Contains current state of session: list of ports with connections, record mode, mute state, name, takes map. List of time indexes. Sampling rate.  </dd> 
<dt>&lt;session-name&gt;.log</dt> 
<dd>Activity log of latest meterec run for session &lt;session-name&gt;.  </dd> 
<dt>&lt;session-name&gt;_&lt;nnnn&gt;.[ogg|wav|w64|flac]</dt> 
<dd>Take file. &lt;nnnn&gt; is the take number. This file contains audio for all the ports that where selected for record during take &lt;nnnn&gt;. You can open/edit this file in an audio editor if it supports multitrack audio files.  </dd>
</dl> <h2>BUGS</h2>
<p>Please report and monitor bugs using http://sourceforge.net/projects/meterec/</p>
 <h2>SEE ALSO</h2>
<p><b>meterec-init-conf(1)</b> <b><a href="/docs/linux/man/1-jackd/">jackd</a>(1)</b></p>
 <h2>AUTHOR</h2>
<p>Fabrice Lebas &lt;fabrice@kotoubas.net&gt;</p>
