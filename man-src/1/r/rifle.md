---

title: "rifle(1)"
name: "rifle"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rifle/"
description: "rifle – ranger's file opener"
---

<p>rifle – ranger's file opener</p> <h2>SYNOPSIS</h2>
<pre><code>rifle [--help] [-f FLAGS] [-l] [-p KEYWORD] [-w PROGRAM] [-c CONFIG_FILE] files</code></pre><h2>DESCRIPTION</h2>
<p>rifle is a powerful file executor that allows for complex file type checking, written to meet the needs of the file manager <i>ranger</i>. rifle's strength lies in automatically determining file types, depending on which programs are installed on the system, even without any user interaction.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> <i>FLAGS</i></dt> 
<dd>Specify flags for opening the files. Flags are letters that changes how the program is executed. Any combination of flags will work. Writing uppercase flags will negate the effect of all previously used lowercase flags of the same letter. <p>Table of all flags: <br/> f fork program to background <br/> r run program as root, using sudo <br/> t run program in a separate terminal, as specified by $TERMCMD</p> </dd> 
<dt><b>-l</b></dt> 
<dd>List all possible ways to open the specified files. Each line will contain information in the format of <i>id:label:flags:command</i>. <i>id</i> is the identification number. <i>label</i> is an arbitrary string that was specified for this command, <i>flags</i> are the flags that are used by default, and <i>command</i> is the command that is going to be executed.</dd> 
<dt><b>-p</b> <i>KEYWORD</i></dt> 
<dd>Pick a method to open the files. <p><i>KEYWORD</i> is either the ID number listed by &quot;rifle -l&quot; or a string that matches a label in the configuration file.</p> </dd> 
<dt><b>-w</b> <i>PROGRAM</i></dt> 
<dd>Open the files with the program <i>PROGRAM</i></dd> 
<dt><b>-c</b> <i>CONFIG_FILE</i></dt> 
<dd>Read configuration from <i>CONFIG_FILE</i>, instead of the default.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a list of options and exit.</dd>
</dl> <h2>FILES</h2>
<p>rifle shares configuration files with ranger, though ranger is not required in order to use rifle. The default configuration file <i>rifle.conf</i> is expected to be at <i>~/.config/ranger/rifle.conf</i>. However, this can be overridden with the <b>-c</b> option.</p>
<p>This file specifies patterns for determining the commands to open files with. The syntax is described in the comments of the default <i>rifle.conf</i> that ships with ranger. To obtain it, you need to run: &quot;ranger --copy-config=rifle&quot;</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>VISUAL</dt> 
<dd>Determines which editor to use for editing files.</dd> 
<dt>EDITOR</dt> 
<dd>Determines which editor to use for editing files if VISUAL is undefined or empty (in the default <i>rifle.conf</i>). If both are undefined or empty, &quot;vim&quot; is used instead.</dd> 
<dt>PAGER</dt> 
<dd>Determines which pager to use for displaying files (in the default <i>rifle.conf</i>).</dd> 
<dt>TERMCMD</dt> 
<dd>Determines the terminal emulator command for use with the <i>t</i> flag. It is required that the value is the path to an executable file which accepts the &quot;-e COMMAND&quot; argument.</dd> 
<dt>XDG_CONFIG_HOME</dt> 
<dd>Specifies the directory for configuration files. Defaults to <i></i><i>$HOME</i><i>/.config</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>List all the different methods:</p>

<pre> $ rifle -l helloworld.py
 0:editor::&quot;$EDITOR&quot; -- &quot;$@&quot;
 1:pager::&quot;$PAGER&quot; -- &quot;$@&quot;
 2:::python -- &quot;$1&quot;
</pre>
<p>Display its content by opening it with &quot;cat&quot;:</p>

<pre> $ rifle -w cat helloworld.py
 print(&quot;Hello World!&quot;)
</pre>
<p>Run it by picking the method 2, which calls 'python -- &quot;$1&quot;':</p>

<pre> $ rifle -p 2 helloworld.py
 Hello World!
</pre>
<p>Display the file in a pager inside a new terminal, run as root:</p>

<pre> $ rifle -p 1 -f tr helloworld.py
</pre>
