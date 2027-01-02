---
title: "ifeffit_shell(3)"
name: "ifeffit_shell"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ifeffit_shell/"
description: "ifeffit – Shell Interface to IFEFFIT"
---

<p>ifeffit – Shell Interface to IFEFFIT</p> <h2>SYNOPSIS</h2>
<p>ifeffit is a shell interface to the Ifeffit XAFS Analysis System. Ifeffit commands are entered and executed as they are typed in, giving complete access to the Ifeffit library in a relatively friendly command-line program.</p><p>A sample session might look like this:</p><pre><code> %~&gt;ifeffit   
   Ifeffit  1.0004  Copyright (c) 2000 Matt Newville, Univ of Chicago  
   Ifeffit Shell  Perl Module 1.2 (ReadLine enabled) 
   reading /home/newville/.ifeffitrc ... OK
 Ifeffit&gt; read_data(My.xmu,type=xmu)
 Ifeffit&gt; spline(energy,xmu, rbkg = 1.0, kweight =1 )
 Ifeffit&gt; plot(energy, xmu)
 Ifeffit&gt; plot(energy, bkg)</code></pre><h2>DESCRIPTION</h2>
<p>If you have the Perl module for the ReadLine library (Term::ReadLine and Term::Readkeys are both required), you can use the command-line editing features of the Gnu ReadLine library. Most importantly, this library makes the up arrow scroll through previous commands. It also gives you access to the last 300 commands typed in (stored in the file <i>.ifeffit_hist</i> in your home directory) in previous sessions. The command &quot;l [number]&quot; shows you the last &quot;number&quot; commands typed in.</p>
<p>There is also some support for command-line completion via the tab key. While typing the first word at the command-line prompt, selected ifeffit commands and shell commands will be 'tab-completed', meaning that hitting the tab key will complete as much of a partially-typed command as possible. The list of ifeffit and shell commands recognized for this purpose is customizable. After the first word has been fully typed, the tab key will complete file names in the current working directory.</p>
<p>e.g.:</p>

<pre>  %~&gt;ifeffit
    Ifeffit  1.0002  Copyright (c) 2000 Matt Newville, Univ of Chicago  
    Ifeffit Shell  Perl Module 1.2 (ReadLine enabled) 
    reading /home/newville/.ifeffitrc ... OK
  Ifeffit&gt;
</pre>
<dl> 
<dt>1.</dt> 
<dd>'quit' and 'exit' will exit the program. <p>'l' lists the history buffer</p> <p>'?' is an alias for help, which will display this document, or give a <br/> brief command summary (as in: 'help plot').</p> <p>'??' lists the known system shell commands that can be executed from <br/> within ifeffit. For other shell commands, use the '!' character <br/> to escape to the system shell.</p> </dd> 
<dt>2.</dt> 
<dd>The resource file <i>~/.ifeffitrc</i> (if found) is read at start-up to allow customizations. This file is read as a <b>perl</b> script (not as raw ifeffit commands). To allow further confusion (err, customization), you can load files of ifeffit commands at startup -- <i>ifeffit myfile</i> will load the file <i>myfile</i> at start-up, as if you typed 'load myfile' at the command-line. This loading occurs after the <i>~/.ifeffitrc</i> file is read, which can provide a convenient way to override default macro definitions.</dd> 
<dt>3.</dt> 
<dd>Shell variables: (can be customized in <i>~/.ifeffitrc</i>) <p>$Escape [default = '!'] a line starting with this character is sent to the shell.</p> <p>$Prompt [default = 'Ifeffit&gt; '] command-line prompt.</p> <p>$HOME [default from Environment Variable] users home directory.</p> </dd> 
<dt>4.</dt> 
<dd>A useful procedure for developing and testing ifeffit scripts is  <pre>    ifeffit&gt; ! emacs script &amp;
              -- add ifeffit code to script and save the file
    ifeffit&gt; load script
    </pre> </dd>
</dl> <h2>CUSTOMIZATION</h2>
<p>A typical ~/.ifeffitrc file might look like this:</p>

<pre>   # 
   # start-up perl for shiffit
     push @shell_commands, qw(emacs grep gunzip diff);
   #
   # pre-load some common ifeffit macros
     ifeffit(&quot;load $HOME/.ifeffit_macros &quot;);
</pre>
<p>This file is &quot;require'd&quot; by <i>ifeffit</i>. The &quot;push&quot; line, adds a few more commands to the default list of shell commands. The &quot;ifeffit&quot; line loads a bunch of pre-defined ifeffit macros.</p> <h2>AUTHOR</h2>
<p>Matthew Newville -- newville@cars.uchicago.edu</p> <h2>SEE ALSO</h2>
<p><i>Term::Readline</i> perl module to use the GNU Readline library to improve reading the command-line and enabling history mechanism. This module is available from Comprehensive Perl Archive Network.</p>
<p><i>Ifeffit.pm</i> perl module to use the Ifeffit XAFS Analysis library from within perl. Several applications distributed as part of the Ifeffit Analysis System, including this program, requires this Ifeffit perl module,</p>
<p><i>Ifeffit Reference Manual</i> main reference for the commands of the Ifeffit XAFS Analysis system.</p>
