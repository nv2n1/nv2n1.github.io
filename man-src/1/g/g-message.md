---
title: "g.message(1)"
name: "g-message"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-message/"
description: "g.message – Prints a message, warning, progress info, or fatal error in the GRASS way. This module should be used in scripts for messages served to user."
---

<p><i></i><b>g.message</b> - Prints a message, warning, progress info, or fatal error in the GRASS way. <br/> This module should be used in scripts for messages served to user.</p> <h2>KEYWORDS</h2>
<p>general, support, scripts</p> <h2>SYNOPSIS</h2>
<p>g.message g.message --help g.message [-wedpiv] message=string [debug=integer] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-w</b></dt> 
<dd>Print message as warning</dd> 
<dt><b>-e</b></dt> 
<dd>Print message as fatal error</dd> 
<dt><b>-d</b></dt> 
<dd>Print message as debug message</dd> 
<dt><b>-p</b></dt> 
<dd>Print message as progress info</dd> 
<dt><b>-i</b></dt> 
<dd>Print message in all modes except of quiet mode <br/> Message is printed on GRASS_VERBOSE&gt;=1</dd> 
<dt><b>-v</b></dt> 
<dd>Print message only in verbose mode <br/> Message is printed only on GRASS_VERBOSE&gt;=3</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>message</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Text of the message to be printed <br/> Message is printed on GRASS_VERBOSE&gt;=2</dd> 
<dt><b>debug</b>=<i>integer</i></dt> 
<dd>Level to use for debug messages <br/> Options: <i>0-5</i> <br/> Default: <i>1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>g.message</i> prints a message, warning, progress info, or fatal error in the GRASS way. This program is to be used in Shell/Perl/Python scripts, so the author does not need to use the echo program. The advantage of <i>g.message</i> is that it formats messages just like other GRASS modules do and that its functionality is influenced by the GRASS_VERBOSE and GRASS_MESSAGE_FORMAT environment variables.</p>
<p>The program can be used for standard informative messages as well as warnings (<b>-w</b> flag) and fatal errors (<b>-e</b> flag). For debugging purposes, the <b>-d</b> flag will cause <i>g.message</i> to print a debugging message at the given level.</p> <h2>NOTES</h2>
<p>Messages containing &quot;=&quot; must use the full <b>message=</b> syntax so the parser doesn’t get confused.</p>
<p>If you want a long message (multi-line) to be dealt with as a single paragraph, use a single call to <i>g.message</i> with text split in the script using the backslash as the last character. (In shell scripts don’t close the &quot;quote&quot;)</p>
<p>A blank line may be obtained with <br/>
</p>
<pre>g.message message=&quot;&quot;
</pre>
<p>Redundant whitespace will be stripped away.</p>
<p>It’s advisable to single quote the messages that are to be printed literally. It prevents a number of characters (most notably, space and the dollar sign ’$’) from being treated specifically by the shell.</p>
<p>When it is necessary to include, for example, a variable’s value as part of the message, the double quotes may be used, which do not deprive the dollar sign of its special variable-expansion powers.</p>
<p>While it is known that the interactive Bash instances may treat the exclamation mark ’!’ character specifically (making single quoting of it necessary), it shouldn’t be the case for the non-interactive instances of Bash. Nonetheless, to avoid context-based confusion later on you are encouraged to single-quote messages that do not require $VARIABLE expansion.</p> <h3>Usage in Python scripts</h3>
<p>GRASS Python Scripting Library defines special wrappers for <i>g.message</i>.</p> <ul> <li>debug() for g.message -d</li> <li>error() for g.message -e</li> <li>fatal() for g.message -e + exit()</li> <li>info() for g.message -i</li> <li>message() for g.message</li> <li>verbose() for g.message -v</li> <li>warning() for g.message -w</li>
</ul> <p>Note: The Python tab in the <i>wxGUI</i> can be used for entering the following sample code:</p>

<pre>import grass.script as gcore
gcore.warning(&quot;This is a warning&quot;)
</pre><p>is identical with
</p><pre>g.message -w message=&quot;This is a warning&quot;
</pre> <h3>VERBOSITY LEVELS</h3>
<p>Controlled by the &quot;GRASS_VERBOSE&quot; environment variable. Typically this is set using the <b>--quiet</b> or <b>--verbose</b> command line options.</p> <ul> <li>0 - only errors and warnings are printed</li> <li>1 - progress messages are printed</li> <li>2 - all module messages are printed</li> <li>3 - additional verbose messages are printed</li>
</ul> <h3>DEBUG LEVELS</h3>
<p>Controlled by the &quot;DEBUG&quot; GRASS <i>gisenv</i> variable (set with <i>g.gisenv</i>). <br/> Recommended levels:</p> <ul> <li>1 - message is printed once or few times per module</li> <li>3 - each row (raster) or line (vector)</li> <li>5 - each cell (raster) or point (vector)</li>
</ul> <h2>EXAMPLES</h2>
<p>This basic example prints the message &quot;hello&quot; in the console: <br/>
</p>
<pre>g.message message=&quot;hello&quot;
</pre>
<p>To print a message as an error message use the <b>-e</b> flag: <br/>
</p>
<pre>g.message -e message=&quot;my error&quot;
</pre>
<p>To print a message highlighted as a debug message (&quot;D0/0: debug&quot;) in the console, use the <b>-d</b> flag. Optionally the debug level can be defined (see also g.gisenv for details): <br/>
</p>
<pre># Levels: (recommended levels)
#   0 - silence
#   1 - message is printed once or few times per module
#   3 - each row (raster) or line (vector)
#   5 - each cell (raster) or point (vector)
g.message -d message=&quot;debug&quot; debug=0
</pre>
<p>To print a message highlighted as a warning message (&quot;WARNING: my warning&quot;) in the console, use the <b>-w</b> flag: <br/>
</p>
<pre>g.message -w message=&quot;my warning&quot;
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>GRASS variables and environment variables</i> <i></i> <br/> <i></i> <i>g.gisenv,</i> <i>g.parser</i> <i></i></p> <h2>AUTHOR</h2>
<p>Jachym Cepicky</p> <h2>SOURCE CODE</h2>
<p>Available at: g.message source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
