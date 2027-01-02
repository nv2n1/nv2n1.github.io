---
title: "tclreadline(3)"
name: "tclreadline"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tclreadline/"
description: "tclreadline – gnu readline for the tcl scripting language"
---

<p>tclreadline – gnu readline for the tcl scripting language</p>
 <h2>SYNOPSIS</h2>
<dl> 
<dt><b>::tclreadline::readline</b> <i>command</i> [<i>options</i>]</dt> 

</dl><h2>DESCRIPTION</h2>
<p>The <b>tclreadline</b> package makes the gnu readline available to the scripting language tcl. The primary purpose of the package is to facilitate the interactive script development by the means of word and file name completion as well as history expansion (well known from shells like bash).</p>
<p>Additionally tclreadline can also be used for tcl scripts which want to use a shell like input interface. In this case the <b>::tclreadline::readline read</b> command has to be called explicitly.</p>

<p>The advantage of <b>tclreadline</b> is that it uses the callback handler mechanism of the gnu readline while it processes tcl events. This way X events from a wish gui will be processed as well as events from the <b>tclreadline</b> line interface.</p>

<p><b>tclreadline</b> is basically a shared library and a few tcl scripts which are accessed with the tcl package require command. Therefore <b>tclreadline</b> should work with all common extensions like <b>blt, itcl, itk, tix ...</b>.</p>

 <h2>COMMANDS</h2>
<p>If you want to use <b>tclreadline</b> as a line interface for developing tcl scripts, you probably don't have to read this section. In this case the only thing you should do is to modify your .tclshrc according to the section <b>FILES</b>.</p>
<p>For the functionality of the GNU readline you should refer to the readline's documentation.</p>

<p>The following list will give all commands, which are currently implemented in the shared lib (e.g. libtclreadline2.4.0.so). Additional commands were introduced in a startup script <b>tclreadlineSetup.tcl</b>, which lives in the tclreadline installation directory. (typically something like /usr/local/lib/tclreadline ..) These commands are primarily for internal use and not documented here.</p>
<p>Note that all commands reside in the namespace <b>::tclreadline::</b>.</p>

<dl> 
<dt><b>::tclreadline::readline add</b> <i>string</i></dt> 
<dd>Adds a string to the completer. If the string contains white spaces, each of the words will be completed consecutively when hitting &lt;Tab&gt;. Example: <p> <br/> ::tclreadline::readline add &quot;button pathName ?options?&quot;</p> <p>Typing but&lt;Tab&gt; will complete to button. Hitting &lt;Tab&gt; again will complete to &quot;button pathName&quot;. ...</p>  </dd> 
<dt><b>::tclreadline::readline complete</b> <i>string</i></dt> 
<dd>Returns 1 if <i>string</i> is a complete tcl command and 0 otherwise.  </dd> 
<dt><b>::tclreadline::readline customcompleter</b> [<i>string</i>]</dt> 
<dd>Register the proc <i>string</i> as custom completer. This proc is called with exactly four arguments each time completion takes place: the word to complete (&quot;text&quot;), the &quot;start&quot; and &quot;end&quot; positions of this word in the line entered so far, and this line (&quot;line&quot;). The custom completion script should return an array of strings which is a list of completions for &quot;text&quot;. If there are no completions, it should return an empty string &quot;&quot;. The first entry in the returned list is the substitution for &quot;text&quot;. The remaining entries are the possible completions. If the custom completion script returns an empty string and builtin completion is enabled (see <b>tclreadline::readline builtincompleter</b>), the builtin completer is called. <b>tclreadline::readline customcompleter</b> simply returns the current custom completer if called w/o <i>string</i>. To turn of custom completion, call <b>tclreadline::readline customcompleter</b> with an empty <i>string</i>. <p>Example: <b>% puts $b&lt;TAB&gt;</b> will call the custom completer with the four arguments <i>&quot;$b&quot;</i>, <i>&quot;5&quot;</i>, <i>&quot;8&quot;</i> and <i>&quot;puts $b&quot;</i>. The custom completer could return a string like &quot;$bl $black $blue&quot;, which will complete &quot;$b&quot; to &quot;$bl&quot; (the longest match) and offer a list of two further matches &quot;$black&quot; and &quot;$blue&quot;.</p> <p>For further reference, see the proc tclreadline::ScriptCompleter in the file tclreadlineSetup.tcl.</p>  </dd> 
<dt><b>::tclreadline::readline builtincompleter</b> [<i>bool</i>]</dt> 
<dd>Enable or disable the builtin completer. If the builtin completer is enabled, it will be invoked either if there is no custom completer, or the custom completer returned an empty string. The builtin completer is on by default. <b>tclreadline::readline builtincompleter</b> returns the current custom completer (also, if called w/o the <i>bool</i> argument).  </dd> 
<dt><b>::tclreadline::readline eofchar</b> [<i>script</i>]</dt> 
<dd>Set a script which will be called, if readline returns the eof character (this is typically the case if CTRL-D is entered at the very beginning of the line). The default for this script is &quot;puts {}; exit&quot;. Setting this to an empty value disables any action on eof. <b>tclreadline::readline eof</b> returns the current eof script.  </dd> 
<dt><b>::tclreadline::readline initialize</b> <i>historyfile</i></dt> 
<dd>Initialize the tclreadline interface and read the history from the <i>historyfile</i>. On success an empty string is returned. This command has to be called before any other tclreadline commands.  </dd> 
<dt><b>::tclreadline::readline read</b> <i>prompt</i></dt> 
<dd>Prints the <i>prompt</i> to stdout and enters the tclreadline event loop. Both readline and X events are processed. Returns the (eventually history-expanded) input string. <b>tclreadline::readline read</b> raises an error if an error occurs while evaluating a script completer.  </dd> 
<dt><b>::tclreadline::readline write</b> <i>historyfile</i></dt> 
<dd>Writes the history to the <i>historyfile</i>. This command is called automatically from the internal routine ::tclreadline::Exit. If the variable <b>tclreadline::historyLength</b> is non-negative, the historyfile will be truncated to hold only this number lines.  </dd> 
<dt><b>::tclreadline::readline reset-terminal</b> [<i>terminalName</i>]</dt> 
<dd>Without argument: reset the state of the terminal to what it was before tclreadline was used. With argument: reinitialize readline's idea of the terminal settings using terminalName as the terminal type. The form without argument might not work if tclreadline was compiled with an older version of libreadline.  </dd> 
<dt><b>::tclreadline::readline historyexpansion</b> [<i>bool</i>]</dt> 
<dd>Enable or disable history expansion. With no argument, returns the current value.  </dd> 
<dt><b>::tclreadline::readline bell</b></dt> 
<dd>Ring the terminal bell, obeying the setting of bell-style -- audible or visible.  </dd> 
<dt><b>::tclreadline::text</b></dt> 
<dd>Return the current input.  </dd> 
<dt><b>::tclreadline::readline update</b></dt> 
<dd>Redraw the current input line.  </dd> 
<dt><b>::tclreadline::Print</b> [<i>yes / no</i>]</dt> 
<dd>Turns on or off the default behavior of tclsh to print the result of every command. This is turned on by default, so it will just behave as the tclsh w/o tclreadline. Turning off might be useful, when reading binary data for example. If <b>::tclreadline::Print</b> is called w/o arguments, it returns the current setting.  </dd> 
<dt><b>::tclreadline::Loop</b> [<i>historyfile</i>]</dt> 
<dd>Enter the tclreadline main loop. This command is typically called from the startup resource file (something .tclshrc, depending on the interpreter you use, see the file `sample.tclshrc'). The main loop sets up some completion characteristics as variable -- try something like &quot;puts $b&lt;TAB&gt;&quot; -- and command completion -- try &quot;puts [in&lt;TAB&gt;&quot;. If the optional argument <i>historyfile</i> is given, this file will be used for reading and writing the command history instead of the default <b>.tclsh-history</b>. <b>::tclreadline::Loop</b> will normally not return. If you want to write your own main loop and/or own custom completers, it is probably a good idea to start with tclreadline::Loop (see the file tclreadlineSetup.tcl).  </dd> 
<dt><b>::tclreadline::prompt1</b></dt> 
<dd>A proc which is called by ::tclreadline::Loop and returns a string which will be displayed as the primary prompt. This prompt will be something like &quot;[info nameofexecutable] \[[pwd]\]&quot; possibly fancy colored. The default proc is defined on entering the ::tclreadline::Loop, if it is not already defined. So: If you define your own proc ::tclreadline::prompt1 before entering ::tclreadline::Loop, this proc is called each time the prompt is to be displayed. Example:</dd>
</dl> <pre>    package require tclreadline
    namespace eval tclreadline {
        proc prompt1 {} {
            return &quot;[clock format [clock seconds]]&gt; &quot;
        }
    }
    ::tclreadline::Loop</pre> <p>Note that non-printable control characters as color control characters must be enclosed in literal ctrl-a / ctrl-b to tell readline the length of the printable prompt. See for example the variable `prompt_string' in the file tclreadlineSetup.tcl in your tclreadline installation directory.</p>

<dl> 
<dt><b>::tclreadline::prompt2</b></dt> 
<dd>A proc which is called by ::tclreadline::Loop and returns a string which will be displayed as the secondary prompt when interactively prompting for continuation of an incomplete command.     </dd>
</dl> <h2>VARIABLES</h2>
<p><i>tclreadline</i> defines the following variables in the namespace <i>::tclreadline</i>: (for backwards compatibility the global variables tclreadline_version, <br/> tclreadline_patchLevel and tclreadline_library are still present).</p>

<dl> 
<dt><b>tclreadline::version</b> (read-only)</dt> 
<dd>Holds the version string &quot;2.4.0&quot;.  </dd> 
<dt><b>tclreadline::patchLevel</b> (read-only)</dt> 
<dd>Holds the patch level string &quot;2.4.0&quot;.  </dd> 
<dt><b>tclreadline::library</b> (read-only)</dt> 
<dd>Holds the library directory string.  </dd> 
<dt><b>tclreadline::license</b> (read-only)</dt> 
<dd>Holds a BSD license statement.  </dd> 
<dt><b>tclreadline::historyLength</b></dt> 
<dd>Number of lines, which will be written to the historyfile. This number is -1 by default, which means that the historyfile will not be truncated. See also <b>tclreadline::write</b>.  </dd>
</dl> <h2>FILES</h2>
<p>The <b>.tclshrc</b> file in the HOME directory, which is read on tclsh startup. Alternatively, the name of this initialization file might be <b>.wishrc</b> ... depending on what interpreter you use. These files should typically contain something like</p> <pre>    if {$tcl_interactive} {
        package require tclreadline
        ::tclreadline::Loop
    }</pre> <p>which will enter the tclreadline main loop.</p>

<p>The <b>.tclsh-history</b> file in the HOME directory. On startup commands will be read from this file. On exit, the readline history is written to this file. Note that if you abort tclsh with &lt;cntrl-c&gt; no history is written. For the future it is planned to set up a signal handler, which will write the history on &lt;ctrl-c&gt; before exiting.</p>

<p>The <b>.inputrc</b> file in the users HOME directory. This file is used normally for all programs which use the gnu readline (e.g. bash). The `global' readline settings there will be valid also for <b>tclreadline</b>. Additionally the .inputrc might hold conditional settings for the implementation name <b>tclreadline</b>. Example of some lines in your .inputrc:</p> <pre>    $if tclreadline
    &quot;\C-xp&quot;: &quot;puts $env(PATH)&quot;
    $endif</pre> <p>For further documentation please refer to the gnu readline documentation.</p>
 <h2>BUGS</h2>
<p>Citing the readline manual: It's too big and too slow.</p>

 <h2>SEE ALSO</h2>
<p>The official <b>tclreadline</b> web site at:</p>

<p>https://github.com/flightaware/tclreadline/</p>

 <h2>AUTHOR</h2>
<p>Johannes Zellner, &lt;johannes@zellner.org&gt;</p>
 <h2>CONTRIBUTIONS, SUGGESTIONS AND PATCHES</h2>
<p>Magnus Eriksson &lt;magnus.eriksson@netinsight.se&gt;, Les Johnson &lt;les@infolabs.com&gt;, Harald Kirsch &lt;kir@iitb.fhg.de&gt;, Christian Krone &lt;krischan@sql.de&gt;, Larry W. Virden &lt;lvirden@cas.org&gt;, David Engel &lt;dlengel@home.com&gt; &lt;david@debian.org&gt;, Matthew Clarke &lt;Matthew_Clarke@mindlink.bc.ca&gt;</p>
 <h2>DEBIAN PACKAGE</h2>
<p>David Engel &lt;dlengel@home.com&gt;, &lt;david@debian.org&gt;</p>
 <h2>DISCLAIMER</h2>
<p><b>tclreadline</b> comes with a BSD type license. The read-only variable tclreadline::license holds the complete license statement.</p>
