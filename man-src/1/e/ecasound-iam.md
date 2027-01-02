---
title: "ecasound-iam(1)"
name: "ecasound-iam"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecasound-iam/"
description: "ecasound-iam – ecasound interactive mode"
---

<p>ecasound-iam – ecasound interactive mode</p>  <h2>DESCRIPTION</h2>
<p>Ecasound library contains an interpreter module that understands a set of commands aimed at controlling various library services. This is called the ecasound interactive mode (EIAM). All programs linked to ecasound library can use this facility.</p> <h2>ECI API and return types</h2>
<p>A special case of interactive mode use is ecasound’s control interface (ECI), which is a small library providing easy access to the interactive mode commands from outside of libecasound. When issuing inter commands using the control interface, it’s possible that commands also return information. Currently supported return value types are: string [s], list of strings [S] (elements separated by commas; escaped if necessary), integer [i], long integer [li] and floating-point number [f]. These definitions are used throughout this document. Commands that return nothing (void) are marked with [-]. Additionally, return type [e] marks an error condition. When an interactive mode command results in an error, an error string explaining the condition is returned.</p> <h2>Limitations related to real-time control and modifications</h2>
<p>It’s not possible to use all interactive mode commands to modify and control objects that belong to a connected chainsetup. Ecasound will automatically disconnect (and later try to reconnect) the chainsetup in case these commands are received while connected. Commands that have this limitation are:</p>

<p>cs-remove, cs-set-length, cs-set-length-samples, cs-toggle-loop, cs-set-param, cs-option, c-add, c-remove, c-rename, c-clear, ai-add, ai-remove, ai-attach, ai-forward, ai-rewind, ai-set-position, ai-set-position-samples, ao-add, ao-add-default, ao-remove, ao-attach, ao-forward, ao-rewind, ao-set-position, ao-set-position-samples.</p>

<p>The following commands may be used on with a connected chainsetup, but they require pausing the engine temporarily (if running) and this can cause audible gaps to playback and recording. In practise this means it is currently not possible to add or remove chain operators in a gapless/seamless fashion. The affected commands:</p>

<p>cop-add, ctrl-add,</p>

<p>The following commands can be used on a connected chainsetup and when the engine is running (not a complete list but at least these commands are supported):</p>

<p>cop-set, copp-set, ctrlp-set, c-bypass, c-muting, setpos, cs-set-position, *-describe *-deselect, *-get, *-list, *-register *-select, *-selected, *-status, dump-*, int-*, jack-*, map-*</p>
 <h2>GENERAL</h2>
<dl> 
<dt>quit, q</dt> 
<dd>Quit ecasound session. What this means in practice depends on the client implementation. In ecasound interactive mode, ’quit’ terminates the ecasound process. When sent over ecasound server connection (aka NetECI), ’quit’ terminates the active network connection, but does not terminate the ecasound server process. <i>[-]</i></dd> 
<dt>start, t</dt> 
<dd>Processing is started (play). Error string is return if any errors upon startup are encountered. <i>[e]</i></dd> 
<dt>stop, s</dt> 
<dd>Stop processing. <i>[-]</i></dd> 
<dt>stop-sync, s</dt> 
<dd>Stop processing with a blocking call (do not return until engine has actually stopped). <i>[-]</i></dd> 
<dt>run</dt> 
<dd>Like ’start’ but blocks until processing is finished. Error string is return if any errors upon startup, or during process, are encountered. <i>[e]</i></dd> 
<dt>debug ’debug-level’</dt> 
<dd>Set debug level to ’debug-level’. Notice that client programs can reimplement the debug routines. <i>[-]</i>  </dd> 
<dt>resource-file ’path-to-file’</dt> 
<dd>Overrides the global and user resource files. Does not affect already created objects. This command is equivalent to ’-R’ ecasound option (see ecasound (1) man page).</dd> 
<dt>-prefix:arg1,...,argN</dt> 
<dd>Equivalent to issuing ’cs-option -prefix:arg1,...,argN). See documentation for ’cs-option’.</dd> 
<dt>help’, ’h’</dt> 
<dd>Help! <i>[-]</i></dd>
</dl> <h2>GLOBAL</h2>
<dl> 
<dt>engine-status</dt> 
<dd>Returns a string describing the engine status (running, stopped, finished, error, not ready). See also <i>cs-status</i>. <i>[s]</i></dd> 
<dt>engine-launch</dt> 
<dd>Starts the real-time engine. Engine will execute the currently connected chainsetup (see ’cs-connect). This action does not yet start actual processing (see <i>start</i> and <i>stop</i>). When ecasound is used as a JACK client, issuing <i>engine-launch</i> makes ecasound an active JACK client (i.e. ecasound’s ports can be connected to other JACK clients). <i>[-]</i></dd> 
<dt>engine-halt</dt> 
<dd>Stops the engine. Does not disconnect the chainsetup that was running. See also <i>cs-disconnet</i> and <i>stop</i>. When ecasound is used as a JACK client, <i>engine-halt</i> will cause ecasound to become a deactivated client (all JACK connections are torn down). <i>[-]</i></dd>
</dl> <h2>CHAINSETUPS</h2>
<p>Chainsetup is the central data object. All other objects (inputs, outputs, chains, etc) are connected to some chainsetup. There can be many chainsetups but only one can be connected. Similarly only one chainsetup can be selected. If not otherwise specified operations are done on the selected chainsetup. Some operations also require that selected chainsetup is not connected.</p>
<dl> 
<dt>cs-add ’name’</dt> 
<dd>Adds a new chainsetup with name ’name’. ’name’ is now the selected chainsetup. <i>[-]</i></dd> 
<dt>cs-remove</dt> 
<dd>Removes currently selected chainsetup. <i>[-]</i></dd> 
<dt>cs-list</dt> 
<dd>Returns a list of all chainsetups. <i>[S]</i></dd> 
<dt>cs-select ’name’</dt> 
<dd>Selects chainsetup ’name’. <i>[-]</i></dd> 
<dt>cs-selected</dt> 
<dd>Returns the name of currently selected chainsetup. <i>[s]</i></dd> 
<dt>cs-index-select ’cs_index’, cs-iselect ’cs_index’</dt> 
<dd>Selects a chainsetup based on a short index string. Chainsetup names can be rather long. This command can be used to avoid typing these long names. ’cs_index’ is an integer value, where ’1’ refers to the first audio input/output. You can use ’cs-list’ and ’cs-status’ to get a full list of currently available chainsetups. <i>[-]</i></dd> 
<dt>cs-load ’filename’</dt> 
<dd>Adds a new chainsetup by loading it from file ’filename’. ’filename’ is now the selected chainsetup. <i>[-]</i></dd> 
<dt>cs-save</dt> 
<dd>Saves the currently selected chainsetup to file. If chainsetup was loaded from a file, the saved version will replace the original. If it doesn’t have a default filename, it’s saved to &quot;chainsetup_name.ecs&quot;. <i>[-]</i></dd> 
<dt>cs-save-as ’filename’</dt> 
<dd>Saves currently selected chainsetup to file ’filename’. <i>[-]</i></dd> 
<dt>cs-edit</dt> 
<dd>Currently selected chainsetup is saved to a temporary file. This file is loaded to an external editor (see ecasoundrc (5)). After editing, the chainsetup is loaded back to ecasound. <i>[-]</i></dd> 
<dt>cs-is-valid</dt> 
<dd>Whether currently selected chainsetup is valid (=can be connected)? <i>[i]</i></dd> 
<dt>cs-connect</dt> 
<dd>Connect currently selected chainsetup to engine. When connecting, all resources (e.g. files, soundcard devices, external programs) needed to execute the chainsetup are reserved. Only one chainsetup can be connected at a time. Error string is returned if connection fails (for instance due to error in allocating the resources). <i>[e]</i></dd> 
<dt>cs-disconnect</dt> 
<dd>Disconnect currently connected chainsetup. This action will free all external resources needed by the chainsetup. <i>[-]</i></dd> 
<dt>cs-connected</dt> 
<dd>Returns the name of currently connected chainsetup. <i>[s]</i></dd> 
<dt>cs-rewind ’time-in-seconds’, rewind ’time-in-seconds’, rw ’time-in-seconds’</dt> 
<dd>Rewinds the current chainsetup position by ’time-in-seconds’ seconds. Position of all inputs and outputs attached to the selected chainsetup is also affected. <i>[-]</i></dd> 
<dt>cs-forward ’time-in-seconds’, forward ’time-in-seconds’, fw ’ttime-in-seconds’</dt> 
<dd>The current chainsetup position is forwarded by ’time-in-seconds’ seconds. Position of all inputs and outputs attached to the selected chainsetup is also affected. <i>[-]</i></dd> 
<dt>cs-set-position ’time-in-seconds’, cs-setpos ’time-in-seconds’, setpos ’time-in-seconds’, set-position ’time-in-seconds’</dt> 
<dd>Sets the chainsetup position to ’time-in-seconds’ seconds from the beginning. Position of all inputs and outputs attached to the selected chainsetup is also affected. <i>[-]</i></dd> 
<dt>cs-set-position-samples ’time-in-samples’</dt> 
<dd>Sets the chainsetup position to ’time-in-samples’ samples from the beginning. Position of all inputs and outputs attached to the selected chainsetup is also affected. <i>[-]</i></dd> 
<dt>cs-get-position, cs-getpos, getpos, get-position</dt> 
<dd>Returns the current chainsetup position in seconds. <i>[f]</i></dd> 
<dt>cs-get-position-samples</dt> 
<dd>Returns the current chainsetup position in samples. <i>[li]</i></dd> 
<dt>cs-get-length, get-length</dt> 
<dd>Returns the chainsetup length in seconds (if known). <i>[f]</i></dd> 
<dt>cs-get-length-samples, get-length-samples</dt> 
<dd>Returns the chainsetup length in samples (if known). <i>[li]</i></dd> 
<dt>cs-set-length ’seconds’</dt> 
<dd>Sets processing time in seconds (doesn’t have to be an integer value). A special-case value of ’-1’ will set the chainsetup length according to the longest input object. <i>[-]</i></dd> 
<dt>cs-set-length-samples ’samples’</dt> 
<dd>Sets processing time in samples. <i>[-]</i></dd> 
<dt>cs-toggle-loop</dt> 
<dd>Toggle looping. When processing is finished, engine will start again from the initial position. It’s not always possible to enable looping (for instance all inputs and outputs have infinite length and chainsetup length is not explicitly set with ’cs-set-length’). <i>[-]</i></dd> 
<dt>cs-set-param</dt> 
<dd>Interpret general chainsetup parameters like for example &quot;-b&quot; (buffersize), &quot;-n&quot; (name), etc. See ecasound (1) for more info. <i>[-]</i></dd> 
<dt>cs-set-audio-format ’bits,channels,sample_rate’</dt> 
<dd>Set the default sample parameters for currently selected chainsetup. For example cd-quality audio would be &quot;16,2,44100&quot;. This does the same as command-line argument &quot;-f&quot; (see ecasound (1)). <i>[-]</i></dd> 
<dt>cs-status, status, st</dt> 
<dd>Prints out status information about available chainsetup. Detailed information is printed out for connected (=available for running) nd selected (=available for editing) chainsetups. Other chainsetups are listed, but further details are suppressed. To get full details of a specific chainsetup, select it with ’cs-select’ or ’cs-iselect’, and then issue ’cs-select’. <i>[s]</i></dd> 
<dt>cs-option ’-prefix:arg1,...,argN’</dt> 
<dd>One powerful feature of the interactive-mode is that it provides full access to ecasound’s command-line syntax. For instance, command &quot;cs-option -efb:400,200&quot; means that a bandpass filter is added to the currently selected chain, with initial parameters 400 (center frequency) and 200 (width in Hz).</dd>
</dl>
<p>Note that session level options (such as setting debug level) can not be used with ’cs-option’ (i.e. only options that modify chainsetups).</p>
<p>Note! Ecasound interactive mode implicitly interprets all strings beginning with a ’-’ as &quot;cs-option string&quot;.</p>
 <h2>CHAINS</h2>
<p>Chain is a simple signal flow abstraction. Every chain has one input and one output. All chain operators and their controllers are attached to chains. Chains can be muted, unmuted and be bypassed. If not otherwise stated, all operations are done to currently selected chainsetup.</p>
<dl> 
<dt>c-add ’cname1,...,cnameN’</dt> 
<dd>Adds a set of chains. Added chains are automatically selected. Note that commas in chain names are not allowed. <i>[-]</i></dd> 
<dt>c-remove</dt> 
<dd>Removes selected chains. <i>[-]</i></dd> 
<dt>c-list</dt> 
<dd>Returns a list of all chains. <i>[S]</i></dd> 
<dt>c-select ’cname1,...,cnameN’</dt> 
<dd>Selects chains. Other chains are automatically deselected. <i>[-]</i></dd> 
<dt>c-index-select ’index1,...,indexN’, c-iselect ’index1,...,indexN’</dt> 
<dd>Selects a set of chains based on the list of indixes. Each index is an integer value, where ’1’ refers to the first chain. You can use ’c-list’ and ’c-status’ to get a full list of currently available chains. <i>[-]</i></dd> 
<dt>c-select-all</dt> 
<dd>Selects all chains. <i>[-]</i></dd> 
<dt>c-select-add ’cname1,...,cnameN’</dt> 
<dd>Selects more chains. <i>[-]</i></dd> 
<dt>c-deselect ’cname1,...,cnameN’</dt> 
<dd>Deselects chains. <i>[-]</i></dd> 
<dt>c-selected</dt> 
<dd>Returns a list of selected chains. <i>[S]</i></dd> 
<dt>c-clear</dt> 
<dd>Clear selected chains by removing all chain operators and controllers. Doesn’t change how chains are connected to inputs and outputs. <i>[-]</i></dd> 
<dt>c-rename ’new_name’</dt> 
<dd>Renames the selected chain. When using this command, exactly one chain must be selected. <i>[-]</i></dd> 
<dt>c-mute &lt;on|off|toggle&gt;</dt> 
<dd>Set the mute state of the currently selected chain. When chain is muted, it will only output silence.</dd>
</dl>
<p>The command takes a single parameter: &quot;on&quot; -&gt; chain is muted, &quot;off&quot; -&gt; not muted, and &quot;toggle&quot; -&gt; change the muting state. If parameter is omitted, &quot;toggle&quot; is assumed (muting is either enabled or disabled, depending on previous state).</p>
<p>Control of chain and chain operator muting states is independent. If &quot;c-mute off&quot; is executed, the states of individual cop-bypass commands will take effect. If chain is muted, the chain will output silence irrespective of the individual chain operator muting state. <i>[-]</i></p>
<dl> 
<dt>c-bypass &lt;on|off|toggle&gt;</dt> 
<dd>Set the bypass state of the currently selected chain. When chain is bypassed, sample data is passed through unprocessed (all chain operators are disabled for the given chain).</dd>
</dl>
<p>The command takes a single parameter: &quot;on&quot; -&gt; chain is bypassed, &quot;off&quot; -&gt; no bypass, and &quot;toggle&quot; -&gt; change the bypass state. If parameter is omitted, &quot;toggle&quot; is assumed (bypass is either enabled or disabled, depending on previous state).</p>
<p>Control of chain and chain operator bypass states is independent. If chain bypass is disabled, the states of individual cop-bypass commands will take effect. If chain is bypassed, all operators are bypassed independetly of their cop-bypass state. <i>[-]</i></p>
<dl> 
<dt>c-status, cs</dt> 
<dd>Print status info about all chains. <i>[s]</i></dd> 
<dt>c-is-bypassed</dt> 
<dd>Returns true if selected chain is currently bypassed (none of the chain operators are run). See ’c-bypass’. <i>[i]</i></dd> 
<dt>c-is-mute</dt> 
<dd>Returns true if selected chain is currently muted (outputs silence as its output). See ’c-mute’. <i>[i]</i></dd>
</dl> <h2>AUDIO INPUT/OUTPUT OBJECTS</h2>
<p>If not otherwise stated, all operations are done to currently selected object. All commands with <i>ai-</i> prefix operate on audio inputs, while commands with <i>ao-</i> operate on outputs.</p>
<dl> 
<dt>ai-add ’input_format_string’</dt> 
<dd>Adds a new input object. See ecasound (1) man page for more info about the argument format (’-i’ option). Note on syntax: if any of the parameters (such as a filename) contains commas, the parameter should be enclosed in double-quotes. <i>[-]</i></dd> 
<dt>ao-add ’output_format_string’</dt> 
<dd>Adds a new output object. See ecasound (1) man page for more info about the argument format (’-o’ option). If argument is omitted, a default output device is added (see ecasoundrc (5)). Note on syntax: if any of the parameters (such as a filename) contains commas, the parameter should be enclosed in double-quotes. <i>[-]</i></dd> 
<dt>ao-add-default</dt> 
<dd>Adds the default output device (see ecasoundrc (5)). <i>[-]</i></dd> 
<dt>ai-describe, ao-describe</dt> 
<dd>Returns a Ecasound Option Syntax (EOS) compliant string describing the input/output. See the Ecasound User’s Guide for more information about EOS. This command was introduced in ecasound 2.4.4. <i>[s]</i></dd> 
<dt>ai-select ’aobject_name’, ao-select ’aobject_name’</dt> 
<dd>Selects an audio object. ’aobject_name’ refers to the string used when creating the object (the first argument given to ai-add/ao-add). Note that as a important difference to ai-add/ao-add, one should not enclose the object name in double quotes for ai-select/ao-select. In the case a chainsetup contains multiple inputs, or outputs, with identical name, ’ai-select’ and ’ao-select’ will select the first matching instance. In order to select a specific instance, the ’ai-iselect’ and ’ao-iselect’ commands need to be used. <i>[-]</i></dd> 
<dt>ai-index-select ’aobject_index’, ai-iselect ’aobject_index’, ao-index-select ’aobject_index’, ao-iselect ’aobject_index’</dt> 
<dd>Select some audio object based on a short index string. Especially file names can be rather long. This command can be used to avoid typing these long names when selecting audio objects. ’aobject_index’ is an integer value, where ’1’ refers to the first audio input/output. You can use ’ai-list’ and ’ao-list’ to get a full list of currently available inputs/outputs. <i>[-]</i></dd> 
<dt>ai-selected, ao-selected</dt> 
<dd>Returns the name of the currently selected audio object. <i>[s]</i></dd> 
<dt>ai-attach, ao-attach</dt> 
<dd>Attaches the currently selected audio object to all selected chains. <i>[-]</i></dd> 
<dt>ai-remove, ao-remove</dt> 
<dd>Removes the currently selected audio object from the chainsetup. <i>[-]</i></dd> 
<dt>ai-forward ’time_in_seconds’, ai-fw ’time_in_seconds’, ao-forward ’time_in_seconds’, ao-fw ’time_in_seconds’</dt> 
<dd>Selected audio object is forwarded by ’time-in-seconds’ seconds. Time should be given as a floating point value (eg. 0.001 is the same as 1ms). <i>[-]</i></dd> 
<dt>ai-rewind ’time_in_seconds’, ai-rw ’time_in_seconds’, ao-rewind ’time_in_seconds’, ao-rw ’time_in_seconds’</dt> 
<dd>Selected audio object is rewinded by ’time-in-seconds’ seconds. Time should be given as a floating point value (eg. 0.001 is the same as 1ms). <i>[-]</i></dd> 
<dt>ai-setpos ’time_in_seconds’, ai-set-position ’time_in_seconds’, ao-setpos ’time_in_seconds’, ao-set-position ’time_in_seconds’</dt> 
<dd>Set audio object position to ’time_in_seconds’. <i>[-]</i></dd> 
<dt>ai-set-position-samples ’time_in_samples’, ao-set-position-samples ’time_in_samples’</dt> 
<dd>Set audio object position to ’time_in_samples’. <i>[-]</i></dd> 
<dt>ai-getpos, ai-get-position, ao-getpos, ao-get-position</dt> 
<dd>Returns the audio object position in seconds. <i>[f]</i></dd> 
<dt>ai-get-position-samples, ao-get-position-samples</dt> 
<dd>Returns the audio object position in samples. <i>[li]</i></dd> 
<dt>ai-get-length, ao-get-length</dt> 
<dd>Returns the audio object length in seconds. <i>[f]</i></dd> 
<dt>ai-get-length-samples, ao-get-length-samples</dt> 
<dd>Returns the audio object length in samples. <i>[li]</i></dd> 
<dt>ai-get-format, ao-get-format</dt> 
<dd>Returns the audio format of the selected audio input/output as a formatted string. See documentation for ’-f’ command-line option. <i>[s]</i></dd> 
<dt>ai-list, ao-list</dt> 
<dd>Returns a list of all input/output objects. <i>[S]</i></dd> 
<dt>aio-register</dt> 
<dd>Prints a list of registered audio object types. <i>[s]</i></dd> 
<dt>aio-status</dt> 
<dd>Audio object status (index strings, position, length, etc). <i>[s]</i></dd>
</dl> <h2>CHAIN OPERATORS</h2>
<p>Chain operators are used to process and analyze sample data. They are attached to chains. If not otherwise stated, currently selected chainsetup and chain are used. Also, ’chainop_id’ and ’param_id’ are used to select chain operators and their parameters. First valid value for these parameters is 1.</p>
<dl> 
<dt>cop-add ’cop_format_string’</dt> 
<dd>Adds a new chain operator. In addition to normal chain operators, this command can also be used to add effect presets and various plugins. Note; it is not possible to add operators to multiple chains at once. In other words only one chain should be selected when issuing ’cop-add’. See ecasound (1) man page for more info. <i>[-]</i></dd> 
<dt>cop-bypass &lt;on|off|toggle&gt;</dt> 
<dd>Set the bypass state of the currently selected chain operator. The command takes a single parameter: &quot;on&quot; -&gt; operator is bypassed, &quot;off&quot; -&gt; no bypass, and &quot;toggle&quot; -&gt; change the bypass state. If parameter is omitted, &quot;toggle&quot; is assumed (bypass is either enabled or disabled, depending on previous state). <i>[-]</i></dd> 
<dt>cop-is-bypassed</dt> 
<dd>Returns true if selected chain operator is currently bypassed (temporarily not part of the processing chain). <i>[i]</i></dd> 
<dt>cop-describe</dt> 
<dd>Returns a Ecasound Option Syntax (EOS) compliant string describing the chain operator. See the Ecasound User’s Guide for more information about EOS. This command was introduced in ecasound 2.4.4. <i>[s]</i></dd> 
<dt>cop-remove</dt> 
<dd>Removes the selected chain operator. <i>[-]</i></dd> 
<dt>cop-list</dt> 
<dd>Returns a list of all chain operators attached to the currently selected chain. <i>[S]</i></dd> 
<dt>cop-select ’param_id’, cop-index-select ’param_id’, cop-iselect ’param_id’</dt> 
<dd>Selects a chain operator. <i>[-]</i></dd> 
<dt>cop-selected</dt> 
<dd>Returns the index number of currently selected chain operator. <i>[i]</i></dd> 
<dt>cop-set ’chainop_id,param_id,value’</dt> 
<dd>Changes the value of a single chain operator parameter. Unlike other chain operator commands, this can also be used during processing. See also ’cop-get’. <i>[-]</i></dd> 
<dt>cop-get ’chainop_id,param_id’</dt> 
<dd>Returns the current value of chain operator parameter identified by ’chainop_id’ and ’param_id’. This command is a shorthand for ’cop-select chainop_id ; copp-iselect param_id ; copp-get’. <i>[f]</i></dd> 
<dt>cop-status</dt> 
<dd>Returns info about chain operator status. <i>[s]</i></dd> 
<dt>copp-list</dt> 
<dd>Returns a list of selected chain operator’s parameters. <i>[S]</i></dd> 
<dt>copp-select ’param_id’, copp-index-select ’param_id’, copp-iselect ’param_id’</dt> 
<dd>Selects a chain operator parameter. <i>[-]</i></dd> 
<dt>copp-selected</dt> 
<dd>Returns the index number of currently selected chain operator parameter. <i>[i]</i></dd> 
<dt>copp-set ’value’</dt> 
<dd>Sets the selected parameter value to ’value’. <i>[-]</i></dd> 
<dt>copp-get</dt> 
<dd>Returns the selected parameter value. See also ’cop-get’. <i>[f]</i></dd> 
<dt>cop-register</dt> 
<dd>Prints a list of registered chain operators. <i>[s]</i></dd> 
<dt>preset-register</dt> 
<dd>Prints a list of registered effect presets. <i>[s]</i></dd> 
<dt>ladspa-register</dt> 
<dd>Prints a list of registered LADSPA plugins. <i>[s]</i></dd>
</dl> <h2>CONTROLLERS</h2>
<p>Controllers are used to control individual chain operator parameters. They are attached to chains. If not otherwise stated, currently selected chainsetup and chains are used.</p>
<dl> 
<dt>ctrl-add ’copc_format_string’</dt> 
<dd>Adds a new controller and attach it to currently selected chain operator. The argument syntax is either &quot;-&lt;id_string&gt;:par1,...,parN&quot; or just &quot;&lt;id_string&gt;:par1,...,parN&quot;. If parameter itself contains commas, the parameter should be enclosed in double-quotes. See ecasound (1) man page for more info. <i>[-]</i></dd> 
<dt>ctrl-describe</dt> 
<dd>Returns a Ecasound Option Syntax (EOS) compliant string describing the controller. See the Ecasound User’s Guide for more information about EOS. This command was introduced in ecasound 2.4.4. <i>[s]</i></dd> 
<dt>ctrl-remove</dt> 
<dd>Removes the selected controller. <i>[-]</i></dd> 
<dt>ctrl-list</dt> 
<dd>Returns a list of all controllers attached to the currently selected chain. <i>[S]</i></dd> 
<dt>ctrl-select ’param_id’, ctrl-index-select ’param_id’, ctrl-iselect ’param_id’</dt> 
<dd>Selects a controller. <i>[-]</i></dd> 
<dt>ctrl-selected</dt> 
<dd>Returns the index number of currently selected controller. <i>[i]</i></dd> 
<dt>ctrl-status</dt> 
<dd>Returns info about controller status. <i>[s]</i></dd> 
<dt>ctrl-register</dt> 
<dd>Prints a list of registered controllers. <i>[s]</i></dd> 
<dt>ctrl-get-target</dt> 
<dd>Returns the index number of the chain operator that is connected to the selected controller. The returned index refers to the currently selected chain (see ’cop-list’). <i>[i]</i></dd> 
<dt>ctrlp-list</dt> 
<dd>Returns a list of all controller parameters. This command was introduced in ecasound 2.4.2. <i>[S]</i></dd> 
<dt>ctrlp-select</dt> 
<dd>Selects a controller parameter. This command was introduced in ecasound 2.4.2. <i>[-]</i></dd> 
<dt>ctrlp-selected</dt> 
<dd>Returns the index number of currently selected controller parameter. This command was introduced in ecasound 2.4.2. <i>[i]</i></dd> 
<dt>ctrlp-get</dt> 
<dd>Returns the selected controller parameter value. This command was introduced in ecasound 2.4.2. <i>[f]</i></dd> 
<dt>ctrlp-set</dt> 
<dd>Sets the selected controller parameter value to ’value’. This command was introduced in ecasound 2.4.2. <i>[-]</i></dd>
</dl> <h2>JACK CONNECTION MANAGEMENT</h2>
<p>If Ecasound is compiled with support for JACK audio server, the following set of commands is provided for controlling connections between JACK ports.</p>
<dl> 
<dt>jack-connect ’src-port’ ’dest-port’</dt> 
<dd>Make a connection between the two ports given as parameters. This command is similar to the ’jack_connect’ command line tool that is distributed with JACK package. <i>[-]</i></dd> 
<dt>jack-disconnect ’src-port’ ’dest-port’</dt> 
<dd>Disconnect the two ports given as parameters. This command is similar to the ’jack_disconnect’ command line tool that is distributed with JACK package. <i>[-]</i></dd> 
<dt>jack-list-connections</dt> 
<dd>Returns a list of all JACK ports and a list of connections for each port. This command is similar to the ’jack_lsp’ command line tool (e.g. ’jack_lsp -c’) that is distributed with JACK package. <i>[s]</i></dd>
</dl> <h2>INTERNAL COMMANDS</h2>
<p>Internal commands are not directly aimed at normal use. They are primarily meant for use in scripting and frontends.</p>
<dl> 
<dt>int-cmd-list</dt> 
<dd>Returns a list of all registered interactive mode commands. <i>[S]</i></dd> 
<dt>int-log-history</dt> 
<dd>Returns recent log messages sent by libecasound modules. This is a good tool for debugging ECI/EIAM scripts and applications. This command was introduced in ecasound 2.4.0. <i>[s]</i></dd> 
<dt>int-output-mode-wellformed</dt> 
<dd>Select the well-format output format for log messages. <i>[-]</i></dd> 
<dt>int-set-float-to-string-precision</dt> 
<dd>Sets precision used in float to text conversions. Note that this can be used to control the precision of float return values for ECI commands. <i>[-]</i></dd> 
<dt>int-set-log-history-length</dt> 
<dd>Sets the log history length. Defaults to 0 items. This command was introduced in ecasound 2.4.0. <i>[-]</i></dd> 
<dt>int-cmd-version-string</dt> 
<dd>Returns ecasound interactive mode parser version string. <i>[s]</i></dd> 
<dt>int-cmd-version-lib-current</dt> 
<dd>Returns ecasound interactive mode library interface version (libtool). <i>[i]</i></dd> 
<dt>int-cmd-version-lib-revision</dt> 
<dd>Returns ecasound interactive mode library interface revision (libtool). <i>[i]</i></dd> 
<dt>int-cmd-version-lib-age</dt> 
<dd>Returns ecasound interactive mode library interface age (libtool). <i>[i]</i></dd>
</dl> <h2>OBJECT MAPS</h2>
<p>Object maps are central repositories for commonly used object types. By querying the maps, applications can get a list of all registered object types and their properties.</p>
<dl> 
<dt>map-cop-list</dt> 
<dd>Prints a list of registered chain operators using the format specified in section <i>OPERATOR DESCRIPTIONS</i>. <i>[s]</i></dd> 
<dt>map-preset-list</dt> 
<dd>Prints a list of registered effect presets using the format specified in section <i>OPERATOR DESCRIPTIONS</i>. <i>[s]</i></dd> 
<dt>map-ladspa-list</dt> 
<dd>Prints a list of registered LADSPA plugins using the format specified in section <i>OPERATOR DESCRIPTIONS</i>. <i>[s]</i></dd> 
<dt>map-ladspa-id-list</dt> 
<dd>Prints a list of registered LADSPA plugins using the format specified in section <i>OPERATOR DESCRIPTIONS</i>. Numerical LADPSA plugin identifiers are used. <i>[s]</i></dd> 
<dt>map-ctrl-list</dt> 
<dd>Prints a list of registered controllers using the format specified in section <i>OPERATOR DESCRIPTIONS</i>. <i>[s]</i></dd>
</dl> <h2>DUMP COMMANDS</h2>
<p>The following dump commands are not meant for normal use. Their primary purpose is to provide an easy way to get internal state information from libecasound. All dump commands output a single line with syntax &quot;key value&quot; to the selected output stream (defaults to stdout).</p>
<dl> 
<dt>dump-target ’filename’</dt> 
<dd>Set target stream for dumping. <i>[-]</i></dd> 
<dt>dump-status</dt> 
<dd>Dumps engine status - ’running’, ’stopped’, ’finished’ or ’notready’. <i>[-]</i></dd> 
<dt>dump-position</dt> 
<dd>Dumps the global position. Printed in seconds using a floating-point representation. <i>[-]</i></dd> 
<dt>dump-length</dt> 
<dd>Dumps the overall processing length. Printed in seconds using a floating-point representation. <i>[-]</i></dd> 
<dt>dump-cs-status</dt> 
<dd>Dumps status string for the currently selected chainsetup - ’connected’, ’selected’ or an empty string. <i>[-]</i></dd> 
<dt>dump-c-selected</dt> 
<dd>Dumps the name of currently selected chain. <i>[-]</i></dd> 
<dt>dump-ai-selected</dt> 
<dd>Dumps label of currently selected audio input. If no input is selected, dumps an empty string. <i>[-]</i></dd> 
<dt>dump-ai-position</dt> 
<dd>Dumps position of currently selected audio inputs. Printed in seconds, using a floating-point representation. <i>[-]</i></dd> 
<dt>dump-ai-length</dt> 
<dd>Dumps length of currently selected audio input. Printed in seconds, using a floating-point representation. <i>[-]</i></dd> 
<dt>dump-ai-open-state</dt> 
<dd>Dumps audio input state info. Either ’open’ or ’closed’. <i>[-]</i></dd> 
<dt>dump-ao-selected</dt> 
<dd>Dumps label of currently selected audio output. If no output is selected, dumps an empty string. <i>[-]</i></dd> 
<dt>dump-ao-position</dt> 
<dd>Dumps position of currently selected audio outputs. Printed in seconds, using a floating-point representation. <i>[-]</i></dd> 
<dt>dump-ao-length</dt> 
<dd>Dumps length of currently selected audio output. Printed in seconds, using a floating-point representation. <i>[-]</i></dd> 
<dt>dump-ao-open-state</dt> 
<dd>Dumps audio output state info. Either ’open’ or ’closed’. <i>[-]</i></dd> 
<dt>dump-cop-value ’chainop,param’</dt> 
<dd>Dumps chain operator parameter value. ’chainop’ and ’param’ are operator and parameter index values (1...n). <i>[-]</i></dd>
</dl> <h2>OPERATOR DESCRIPTIONS</h2>
<p>The <i>map-xxx-list</i> commands return a string containing all registered objects of the given type <i>xxx</i>. Each line of the output describes one registered type. The used syntax is:</p>
<dl> 
 
<dd>’keyword,name,description,num_of_params,par1_def,par2_def,...’</dd> 
 
<dd><i>parX_def</i> describes one object parameter. This definition is present for all parameters of the described object type. The used syntax is:</dd> 
 
<dd>’name,description,defaultvalue,upper_bound_flag,upper_bound, lower_bound_flag,lower_bound,toggled_flag,integer_flag, logarithmic_flag,output_flag’</dd> 
 
<dd>For exact descriptions of these fields, please see the header file <i>ecasound/libecasound/eca-operator.h</i>.</dd>
</dl> <h2>DEPRECATED COMMANDS</h2>
<p>Use of following commands is deprecated. They still work in current version of Ecasound, but will be dropped in the future:</p>
<p>ai-wave-edit, ao-wave-edit</p>
 <h2>SEE ALSO</h2>
<p>ecasound (1), ecatools (1), ecasoundrc (5)</p> <h2>AUTHOR</h2>
<p>	Kai Vehmanen, &lt;kvehmanen -at- eca -dot- cx &lt;kvehmanen -at- eca -dot- cx&gt;&gt;</p>
