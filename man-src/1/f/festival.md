---

title: "festival(1)"
name: "festival"
section: "1"
letter: "f"
url: "/docs/linux/man/1-festival/"
description: "festival – a text-to-speech system."
---

<p>festival – a text-to-speech system.</p> <h2>SYNOPSIS</h2>
<pre><code>festival [options] [file0] [file1] ...</code></pre><h2>DESCRIPTION</h2>
<p>Festival is a general purpose text-to-speech system. As well as simply rendering text as speech it can be used in an interactive command mode for testing and developing various aspects of speech synthesis technology.</p>
<p>Festival has two major modes, command and tts (text-to-speech). When in command mode input (from file or interactively) is interpreted by the command interpreter. When in tts mode input is rendered as speech. When in command mode filenames that start with a left parenthesis are treated as literal commands and evaluated.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-q </b></dt> 
<dd>Load no default setup files</dd> 
<dt><b>--datadir </b><i>&lt;string&gt;</i></dt> 
<dd>Set data directory pathname</dd> 
<dt><b>--libdir </b><i>&lt;string&gt;</i></dt> 
<dd>Set library directory pathname</dd> 
<dt><b>-b </b></dt> 
<dd>Run in batch mode (no interaction)</dd> 
<dt><b>--batch </b></dt> 
<dd>Run in batch mode (no interaction)</dd> 
<dt><b>--tts </b></dt> 
<dd>Synthesize text in files as speech no files means read from stdin (implies no interaction by default)</dd> 
<dt><b>-i </b></dt> 
<dd>Run in interactive mode (default)</dd> 
<dt><b>--interactive </b></dt> 
<dd>Run in interactive mode (default)</dd> 
<dt><b>--pipe </b></dt> 
<dd>Run in pipe mode, reading commands from stdin, but no prompt or return values are printed (default if stdin not a tty)</dd> 
<dt><b>--language </b><i>&lt;string&gt;</i></dt> 
<dd>Run in named language, default is english, spanish, russian, welsh and others are available</dd> 
<dt><b>--server </b></dt> 
<dd>Run in server mode waiting for clients of server_port (1314)</dd> 
<dt><b>--script </b></dt> 
<dd>&lt;ifile&gt; Used in #! scripts, runs in batch mode on file and passes all other args to Scheme</dd> 
<dt><b>--heap </b><i>&lt;int&gt;</i><b> {10000000}</b></dt> 
<dd>Set size of Lisp heap, should not normally need to be changed from its default</dd> 
<dt><b>-v </b></dt> 
<dd>Display version number and exit</dd> 
<dt><b>--version </b></dt> 
<dd>Display version number and exit</dd>
</dl> <h2>BUGS</h2>
<p>More than you can imagine.</p>
<p>A manual with much detail (though not complete) is available in distributed as part of the system and is also accessible at <br/> http://www.cstr.ed.ac.uk/projects/festival/manual/</p>
<p>Although we cannot guarantee the time required to fix bugs, we would appreciated it if they were reported to <br/> festival-bug@cstr.ed.ac.uk</p>
 <h2>AUTHOR</h2>
<p>Alan W Black, Richard Caley and Paul Taylor <br/> (C) Centre for Speech Technology Research, 1996-1998 <br/> University of Edinburgh <br/> 80 South Bridge <br/> Edinburgh EH1 1HN <br/> http://www.cstr.ed.ac.uk/projects/festival.html</p>
