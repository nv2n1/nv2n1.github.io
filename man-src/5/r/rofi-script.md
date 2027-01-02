---
title: "rofi-script(5)"
name: "rofi-script"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rofi-script/"
description: "rofi script mode – Rofi format for scriptable mode."
---

<p><b>rofi script mode</b> - Rofi format for scriptable mode.</p> <h2>DESCRIPTION</h2>
<p><b>rofi</b> supports modes that use simple scripts in the background to generate a list and process the result from user actions. This provide a simple interface to make simple extensions to rofi.</p> <h2>USAGE</h2>
<p>To specify a script mode, set a mode with the following syntax: “{name}:{executable}”</p>
<p>For example:</p>
<dl> 
 
<dd> <pre>rofi -show fb -modes &quot;fb:file_browser.sh&quot;
    </pre> </dd>
</dl>
<p>The name should be unique.</p> <h2>API</h2>
<p>Rofi calls the executable without arguments on startup. This should generate a list of options, separated by a newline (<b>\n</b>) (This can be changed by the script). If the user selects an option, rofi calls the executable with the text of that option as the first argument. If the script returns no entries, rofi quits.</p>
<p>A simple script would be:</p>
<dl> 
 
<dd> <pre>#!/usr/bin/env bash
if [ x&quot;$@&quot; = x&quot;quit&quot; ]
then
    exit 0
fi
echo &quot;reload&quot;
echo &quot;quit&quot;
    </pre> </dd>
</dl>
<p>This shows two entries, reload and quit. When the quit entry is selected, rofi closes.</p> <h2>Environment</h2>
<p>Rofi sets the following environment variable when executing the script:</p> <h3><b>ROFI_RETV</b></h3>
<p>An integer number with the current state:</p>
<dl> 
<dt>•</dt> 
<dd><b>0</b>: Initial call of script.</dd> 
<dt>•</dt> 
<dd><b>1</b>: Selected an entry.</dd> 
<dt>•</dt> 
<dd><b>2</b>: Selected a custom entry.</dd> 
<dt>•</dt> 
<dd><b>3</b>: Deleted an entry.</dd> 
<dt>•</dt> 
<dd><b>10-28</b>: Custom keybinding 1-19 ( need to be explicitly enabled by script ).</dd>
</dl> <h3><b>ROFI_INFO</b></h3>
<p>Environment get set when selected entry get set with the property value of the `info' row option, if set.</p> <h3><b>ROFI_DATA</b></h3>
<p>Environment get set when script sets <b>data</b> option in header.</p> <h2>Passing mode options</h2>
<p>Extra options, like setting the prompt, can be set by the script. Extra options are lines that start with a NULL character (<b>\0</b>) followed by a key, separator (<b>\x1f</b>) and value.</p>
<p>For example to set the prompt:</p>
<dl> 
 
<dd> <pre>    echo -en &quot;\0prompt\x1fChange prompt\n&quot;
    </pre> </dd>
</dl>
<p>The following extra options exists:</p>
<dl> 
<dt>•</dt> 
<dd><b>prompt</b>: Update the prompt text.</dd> 
<dt>•</dt> 
<dd><b>message</b>: Update the message text.</dd> 
<dt>•</dt> 
<dd><b>markup-rows</b>: If `true' renders markup in the row.</dd> 
<dt>•</dt> 
<dd><b>urgent</b>: Mark rows as urgent. (for syntax see the urgent option in dmenu mode)</dd> 
<dt>•</dt> 
<dd><b>active</b>: Mark rows as active. (for syntax see the active option in dmenu mode)</dd> 
<dt>•</dt> 
<dd><b>delim</b>: Set the delimiter for for next rows. Default is `' and this option should finish with this. Only call this on first call of script, it is remembered for consecutive calls.</dd> 
<dt>•</dt> 
<dd><b>no-custom</b>: If set to `true'; only accept listed entries, ignore custom input.</dd> 
<dt>•</dt> 
<dd><b>use-hot-keys</b>: If set to true, it enabled the Custom keybindings for script. Warning this breaks the normal rofi flow.</dd> 
<dt>•</dt> 
<dd><b>keep-selection</b>: If set, the selection is not moved to the first entry, but the current position is maintained. The filter is cleared.</dd> 
<dt>•</dt> 
<dd><b>keep-filter</b>: If set, the filter is not cleared.</dd> 
<dt>•</dt> 
<dd><b>new-selection</b>: If <b>keep-selection</b> is set, this allows you to override the selected entry (absolute position).</dd> 
<dt>•</dt> 
<dd><b>data</b>: Passed data to the next execution of the script via <b>ROFI_DATA</b>.</dd> 
<dt>•</dt> 
<dd><b>theme</b>: Small theme snippet to f.e. change the background color of a widget.</dd>
</dl>
<p>The <b>theme</b> property cannot change the interface while running, it is only usable for small changes in, for example background color, of widgets that get updated during display like the row color of the listview.</p> <h2>Parsing row options</h2>
<p>Extra options for individual rows can be set. The extra option can be specified following the same syntax as mode option, but following the entry.</p>
<p>For example:</p>
<dl> 
 
<dd> <pre>    echo -en &quot;aap\0icon\x1ffolder\n&quot;
    </pre> </dd>
</dl>
<p>The following options are supported:</p>
<dl> 
<dt>•</dt> 
<dd><b>icon</b>: Set the icon for that row.</dd> 
<dt>•</dt> 
<dd><b>display</b>: Replace the displayed string. (Original string will still be used for filtering)</dd> 
<dt>•</dt> 
<dd><b>meta</b>: Specify invisible search terms used for filtering.</dd> 
<dt>•</dt> 
<dd><b>nonselectable</b>: If true the row cannot activated.</dd> 
<dt>•</dt> 
<dd><b>permanent</b>: If true the row always shows, independent of filter.</dd> 
<dt>•</dt> 
<dd><b>info</b>: Info that, on selection, gets placed in the <b>ROFI_INFO</b> environment variable. This entry does not get searched for filtering.</dd> 
<dt>•</dt> 
<dd><b>urgent</b>: Set urgent flag on entry (true/false)</dd> 
<dt>•</dt> 
<dd><b>active</b>: Set active flag on entry (true/false)</dd>
</dl>
<p>multiple entries can be passed using the <b>\x1f</b> separator.</p>
<dl> 
 
<dd> <pre>    echo -en &quot;aap\0icon\x1ffolder\x1finfo\x1ftest\n&quot;
    </pre> </dd>
</dl> <h2>Executing external program</h2>
<p>If you want to launch an external program from the script, you need to make sure it is launched in the background. If not rofi will wait for its output (to display).</p>
<p>In bash the best way to do this is using <b>coproc</b>.</p>
<dl> 
 
<dd> <pre> coproc ( myApp  &gt; /dev/null  2&gt;&amp;1 )
    </pre> </dd>
</dl> <h2>DASH shell</h2>
<p>If you use the <b>dash</b> shell for your script, take special care with how dash handles escaped values for the separators. See issue #1201 on github.</p> <h2>Script locations</h2>
<p>To specify a script there are the following options:</p>
<dl> 
<dt>•</dt> 
<dd>Specify an absolute path to the script.</dd> 
<dt>•</dt> 
<dd>The script is executable and located in your $PATH</dd>
</dl>
<p>Scripts located in the following location are <b>loaded</b> on startup and can be directly launched based on the filename (without extension):</p>
<dl> 
<dt>•</dt> 
<dd>The script is in <b>$XDG_CONFIG_HOME/rofi/scripts/</b>, this is usually <b>~/.config/rofi/scripts/</b>.</dd>
</dl>
<p>If you have a script `mymode.sh' in this folder you can open it using:</p>
<dl> 
 
<dd> <pre>rofi -show mymode
    </pre> </dd>
</dl>
<p>See <b>rofi -h</b> output for a list of detected scripts.</p> <h2>SEE ALSO</h2>
<p>rofi(1), rofi-sensible-terminal(1), <a href="/docs/linux/man/1-dmenu/">dmenu</a>(1), rofi-theme(5), rofi-theme-selector(1)</p> <h2>AUTHOR</h2>
<p>Qball Cow &lt;qball@gmpclient.org&gt;</p>
<p>Rasmus Steinke &lt;rasi@xssn.at&gt;</p>
<p>Morgane Glidic &lt;sardemff7+rofi@sardemff7.net&gt;</p>
<p>Original code based on work by: Sean Pringle &lt;sean.pringle@gmail.com&gt;</p>
<p>For a full list of authors, check the AUTHORS file.</p>
