---
title: "Fvwm2Console(1)"
name: "fvwm2console"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fvwm2console/"
description: "FvwmConsole – an fvwm command input interface"
---

<p>FvwmConsole – an fvwm command input interface</p>
 <h2>SYNOPSIS</h2>
<p>Module FvwmConsole [options]</p><p>FvwmConsole can only be invoked by fvwm. Command line invocation of the FvwmConsole module will not work.</p><h2>DESCRIPTION</h2>
<p>FvwmConsole allows the user to type fvwm configuration commands interactively, and have them executed immediately. This tool is particularly useful for testing new configuration ideas, or for implementing temporary changes to your environment.</p>
 <h2>INVOCATION</h2>
<p>FvwmConsole must be spawned as a module by fvwm. FvwmConsole takes all <i><a href="/docs/linux/man/1-xterm/">xterm</a></i>(1) options.</p>
<p>FvwmConsole can be invoked by inserting the line 'Module FvwmConsole' in the .fvwm2rc file. This can be placed on a line by itself, if FvwmConsole is to be spawned during fvwm's initialization, or can be bound to a menu or mouse button or keystroke to invoke it later.</p>
 <h2>CONFIGURATION OPTIONS</h2>
<p>FvwmConsole uses <i><a href="/docs/linux/man/1-xterm/">xterm</a></i>(1). All resources set for xterm are inherited unless overridden by command line options.</p>

<p>Module FvwmConsole -g 40x10 -fg black -bg green3</p>
<p>A different terminal emulator can be specified with the -terminal option. However, only terminal programs that understand the options -name, -title and -e can be used. Debian specific: hardcoded xterm is changed to x-terminal-emulator. To be policy compliant -name option is removed from default options and -title is changed to -T.</p>

<p>Module FvwmConsole -terminal rxvt</p>
<p>Previous versions of FvwmConsole supported a -e option to choose a different front-end. Although this option is still provided for backwards compatibility its use is discouraged unless you know exactly what you are doing.</p>

<p>Module FvwmConsole -e FvwmConsoleC.pl</p>
<p>(see <i><a href="/docs/linux/man/1-fvwmconsolec-pl/">FvwmConsoleC.pl</a></i>(1)).</p>
<p>Also X resources can be set in your ~/.Xdefaults file:</p>

<p>FvwmConsole*VT100*geometry: 40x4
<br/>
FvwmConsole*font: 7x14</p>

<p>Debian specific: Since -name is not included by default, the default resource will be set by the x-terminal-emulator used and not be FvwmConsole. You can change the resource to match the terminal, or if supported by the terminal, run FvwmConsole with the -name option:</p>

<p>Module FvwmConsole -name FvwmConsole</p>
 <h2>COMMAND EDITING</h2>
<p>There are a few options. If the GNU readline library is available, it can be used.</p>
<p>If Perl5 is installed, FvwmConsoleC.pl can be used as a command editor. This can be accomplished by either copying FvwmConsoleC.pl to fvwmlib directory as FvwmConsoleC or invoking FvwmConsole with -e option. For example:</p>

<p>Module FvwmConsole -e FvwmConsoleC.pl</p>
<p>If neither one is installed, a simple input reading function which doesn't have editing capabilities is used.</p>
<p>GNU readline and FvwmConsoleC.pl have some frequent used commands in common as default. These commands are similar to emacs. For more details, refer GNU readline man and info pages, and FvwmConsoleC.pl man page.</p>
 <dl> 
<dt>Ctrl-A</dt> 
<dd>- beginning of line</dd> 
<dt>Ctrl-B</dt> 
<dd>- previous char</dd> 
<dt>Ctrl-D</dt> 
<dd>- delete char</dd> 
<dt>Ctrl-E</dt> 
<dd>- end of line</dd> 
<dt>Ctrl-F</dt> 
<dd>- next char</dd> 
<dt>Ctrl-H</dt> 
<dd>- backspace</dd> 
<dt>Ctrl-K</dt> 
<dd>- erase to the end of line</dd> 
<dt>Ctrl-N</dt> 
<dd>- next line</dd> 
<dt>Ctrl-P</dt> 
<dd>- previous line</dd> 
<dt>Ctrl-R</dt> 
<dd>- search reverse</dd> 
<dt>Ctrl-U</dt> 
<dd>- delete line</dd> 
<dt>Meta-B</dt> 
<dd>- previous word</dd> 
<dt>Meta-F</dt> 
<dd>- next word</dd> 
<dt>Esc &lt;</dt> 
<dd>- beginning of history</dd> 
<dt>Esc &gt;</dt> 
<dd>- end of history</dd>
</dl>  <h2>EXITING</h2>
<p>FvwmConsole can be stopped by entering the EOF character (usually CTRL-D).</p>
<p><b>Note!</b> Do not use the &quot;quit&quot; command, as this is an fvwm builtin: typing &quot;quit&quot; at the FvwmConsole command line will cause fvwm to exit.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-xterm/">xterm</a></i>(1), <i><a href="/docs/linux/man/1-fvwmconsolec-pl/">FvwmConsoleC.pl</a></i>(1), GNU Readline library</p>
 <h2>AUTHOR</h2>
<p>FvwmConsole is the original work of Toshi Isogai.</p>
