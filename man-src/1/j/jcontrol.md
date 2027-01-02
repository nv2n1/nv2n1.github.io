---
title: "jcontrol(1)"
name: "jcontrol"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jcontrol/"
description: "jcontrol – a sample module client written in C"
---

<p><br/> jcontrol</p> <h2>NAME</h2><p> jcontrol <br/> - a sample module client written in C</p> <h2>SYNOPSIS</h2>
<pre><code>jcontrol {hostname} [portnum]</code></pre><h2>DESCRIPTION</h2>
<p><b>jcontrol</b> is a simple console program to control julius running on other host via network API. It can send command to Julius, and receive messages from Julius.</p>
<p>When invoked, jcontrol tries to connect to Julius running in &quot;module mode&quot; on specified hostname. After connection established, jcontrol waits for user commands from standard input.</p>
<p>When user types a command to jcontrol, it will be interpreted and cor- responding API command will be sent to Julius. When a message is received from Julius, its content will be output to standard output.</p>
<p>For the details about the API, see the related documents.</p> <h2>OPTIONS</h2>
<p><b> hostname </b></p>
<p>Host name where Julius is runnning in module mode.</p>
<p><b> portnum </b></p>
<p>port number (default: 10500)</p> <h2>COMMANDS</h2>
<p><b>jcontrol</b> interprets commands from standard input. Below is a list of all commands.</p> <h3>Engine control</h3>
<p>pause</p>
<p>Stop Julius and enter into paused status. In paused status, Julius will not run recognition even if speech input occurs. When this command is issued while recognition is running, Julius will stop after the recognition has been finished.</p>
<p>terminate</p>
<p>Same as pause, but discard the current speech input when received command in the middle of recognition process.</p>
<p>resume</p>
<p>Restart Julius that has been paused or terminated.</p>
<p>inputparam <i>arg</i></p>
<p>Tell Julius how to deal with speech input in case grammar is changed just when recognition is running. Specify one: &quot;TERMINATE&quot;, &quot;PAUSE&quot; or &quot;WAIT&quot;.</p>
<p>version</p>
<p>Tell Julius to send version description string.</p>
<p>status</p>
<p>Tell Julius to send the system status (active / sleep)</p> <h3>Grammar handling</h3>
<p>changegram <i>prefix</i></p>
<p>Send a new grammar &quot;<i>prefix.dfa</i>&quot; and &quot;<i>prefix.dict</i>&quot;, and tell julius to use it as a new grammar. All the current grammars used in the current process of Julius will be deleted and replaced to the specifed grammar.</p>
<p>addgram <i>prefix</i></p>
<p>Send a new grammar &quot;<i>prefix.dfa</i>&quot; and &quot;<i>prefix.dict</i>&quot; and add it to the current grammar.</p>
<p>deletegram <i>gramlist</i></p>
<p>Tell Julius to delete existing grammar. The grammar can be specified by either prefix name or number ID. The number ID can be determined from the message sent from Julius at each time grammar information has changed. When want to delete more than one grammar, specify all of them as comma-sparated.</p>
<p>deactivategram <i>gramlist</i></p>
<p>Tell Julius to de-activate a specified grammar. The specified grammar will still be kept but will not be used for recognition.</p><p>The target grammar can be specified by either prefix name or number ID. The number ID can be determined from the message sent from Julius at each time grammar information has changed. When want to delete more than one grammar, specify all of them as comma-sparated.</p> <p>activategram <i>gramlist</i></p>
<p>Tell Julius to activate previously de-activated grammar. The target grammar can be specified by either prefix name or number ID. The number ID can be determined from the message sent from Julius at each time grammar information has changed. When want to delete more than one grammar, specify all of them as comma-sparated.</p>
<p>addword <i>grammar_name_or_id</i> <i>dictfile</i></p>
<p>Add the recognition word entries in the specified <i>dictfile</i> to the specified grammar on current process.</p>
<p>syncgram</p>
<p>Force synchronize grammar status, like unix command &quot;sync&quot;.</p> <h3>Process management</h3>
<p>Julius-4 supports multi-model recognition nad multi decoding. In this case it is possible to control each recognition process, as defined by &quot;<b>-SR</b>&quot; option, from module client.</p>
<p>In multi decoding mode, the module client holds &quot;current process&quot;, and the process commands and grammar related commands will be issued toward the current process.</p>
<p>listprocess</p>
<p>Tell Julius to send the list of existing recognition process.</p>
<p>currentprocess <i>procname</i></p>
<p>Switch the current process to the process specified by the name.</p>
<p>shiftprocess</p>
<p>Rotate the current process. At each call the current process will be changed to the next one.</p>
<p>addprocess <i>jconffile</i></p>
<p>Tell Julisu to load a new recognition process into engine. The argument <i>jconffile</i> should be a jconf file that contains only one set of LM options and one SR definition. Note that the file should be visible on the running Julius, since <b>jcontrol</b> only send the path name and Julius actually read the jconf file.</p><p>The new LM and SR process will have the name of the jconffile.</p> <p>delprocess <i>procname</i></p>
<p>Delete the specified recognition process from the engine.</p>
<p>deactivateprocess <i>procname</i></p>
<p>Tell Julius to temporary stop the specified recognition process. The stopped process will not be executed for the input until activated again.</p>
<p>activateprocess <i>procname</i></p>
<p>Tell Julius to activate the temporarily stopped process.</p> <h2>EXAMPLES</h2>
<p>The dump messages from Julius are output to tty with prefix &quot;&gt;&quot; appended to each line. Julius can be started in module mode like this:</p>
<p><b>jcontrol</b>can be launched with the host name:</p>
<p>It will then receive the outputs of Julius and output the raw message to standard out. Also, by inputting the commands above to the standard input of <b>jcontrol</b>, it will be sent to Julius. See manuals for the specification of module mode.</p> <h2>SEE ALSO</h2>
<p><b> julius </b>( 1 )</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2000 Information-technology Promotion Agency, Japan</p>
<p>Copyright (c) 1991-2008 Kawahara Lab., Kyoto University</p>
<p>Copyright (c) 2000-2005 Shikano Lab., Nara Institute of Science and Technology</p>
<p>Copyright (c) 2005-2008 Julius project team, Nagoya Institute of Technology</p> <h2>LICENSE</h2>
<p>The same as Julius.</p>
