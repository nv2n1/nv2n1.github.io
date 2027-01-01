---

title: "mcu8051ide(1)"
name: "mcu8051ide"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcu8051ide/"
description: "mcu8051ide – MCU 8051 IDE is tool for developing programs in assembly language and C language (with SDCC) for micronstollers based on industrial standard MCS-51."
---

<h2>NAME mcu8051ide - Integrated development environment for MCS-51 based microcontrollers</h2> <h2>SYNOPSIS</h2>
<pre><code>mcu8051ide [--help] [-h] [--assemble asm_file] [--compile asm_file] [--iram-size size] [--code-size size] [--xram-size size] [--no-opt] [--quiet] [-q] [--nosplash] [--nocolor] [-n] [--version] [-V] [--defaults] [--disassemble] [--minimalized] [--config-file filename] [--check-libraries] [--ignore-last-session] [--open-project project] [--reset-user-settings] [--hex2bin input output] [--bin2hex input output] [--sim2hex input output] [--sim2bin input output] [--normalize-hex input] [--auto-indent input] [--comp-quiet] [--no-sim] [--no-bin] [--no-lst] [--no-hex] [--warning-level N]</code></pre><h2>DESCRIPTION</h2>
<p><b> MCU 8051 IDE</b> is tool for developing programs in assembly language and C language (with SDCC) for micronstollers based on industrial standard MCS-51. It consist of editor with syntax highlight, auto completion, syntax validation and command line, compiler with support for macro-instructions (even macro in macro), simulator, scientific calculator, (rich) text editor for writing to do lists, hexadecimal editor and many other tools.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Display short help text</dd> 
<dt><b>--quiet</b>, -q</dt> 
<dd>Don't display status of initialization progress on startup</dd> 
<dt><b>--nosplash</b></dt> 
<dd>Don't show splash screen</dd> 
<dt><b>--nocolor</b>, -n</dt> 
<dd>Disable color output</dd> 
<dt><b>--version</b>, <b>-V</b></dt> 
<dd>Display version information</dd> 
<dt><b>--defaults</b></dt> 
<dd>Start with default settings (low level GUI settings (panel sizes ...))</dd> 
<dt><b>--minimalized</b></dt> 
<dd>Start with minimalized window</dd> 
<dt><b>--config-file </b><i>filename</i></dt> 
<dd>Specify path to file containing user settings</dd> 
<dt><b>--check-libraries</b></dt> 
<dd>Check if all necessary Tcl libraries are available</dd> 
<dt><b>--ignore-last-session</b></dt> 
<dd>Start with an empty session (no project will be opened at startup)</dd> 
<dt><b>--open-project </b><i>project</i></dt> 
<dd>Open only this project</dd> 
<dt><b>--reset-user-settings</b></dt> 
<dd>Reset all user settings to defaults</dd> 
<dt><b>--hex2bin </b><i>input output</i></dt> 
<dd>Convert Intel Hex 8 file to binary file</dd> 
<dt><b>--bin2hex </b><i>input output</i></dt> 
<dd>Convert binary file to Intel Hex 8 file</dd> 
<dt><b>--sim2hex </b><i>input output</i></dt> 
<dd>Convert MCU 8051 IDE v0.9.1 simulator file to Intel Hex 8 file</dd> 
<dt><b>--sim2bin </b><i>input output</i></dt> 
<dd>Convert MCU 8051 IDE v0.9.1 simulator file to binary file</dd> 
<dt><b>--normalize-hex </b><i>input</i></dt> 
<dd>Normalize IHEX8 file</dd> 
<dt><b>--auto-indent </b><i>input</i></dt> 
<dd>Reformat indention in source code</dd> 
<dt><b>--disassemble </b><i>input</i></dt> 
<dd>Disaseble IHEX8 code and store result in input.asm</dd> 
<dt><b>--assemble </b><i>asm_file</i></dt> 
<dd>Assemble the asm_file and exit program</dd> 
<dt><b>--compile </b><i>asm_file</i></dt> 
<dd>The same as --assemble</dd> 
<dt><b>--iram-size </b><i>size</i></dt> 
<dd>Set size of internal data memory (eg. 1K or 1024) (default: 0x100)</dd> 
<dt><b>--code-size </b><i>size</i></dt> 
<dd>Set size of program memory (eg. 1K or 1024) (default: 0x10000)</dd> 
<dt><b>--xram-size </b><i>size</i></dt> 
<dd>Set size of external data memory (eg. 1K or 1024) (default: 0x10000)</dd> 
<dt><b>--no-opt</b></dt> 
<dd>Disable compiler optimalizations</dd> 
<dt><b>--comp-quiet</b></dt> 
<dd>Suppress compiler console output</dd> 
<dt><b>--no-sim</b></dt> 
<dd>Do not generate SIM file (for MCU 8051 IDE simulator)</dd> 
<dt><b>--no-bin</b></dt> 
<dd>Do not generate binary object code</dd> 
<dt><b>--no-lst</b></dt> 
<dd>Do not generate code listing</dd> 
<dt><b>--no-hex</b></dt> 
 
<dt><b>--warning-level </b><i>N</i></dt> 
<dd>Do not generate IHEX8 object code; 3 - Nothing; 2 - Errros only; 1 - Errors + Warnings; 0 - All (Default)  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/mcu8051ide/data/tips.conf</i></dt> 
<dd>XML file containing tips. (Dialog &quot;Tip of the day&quot;)</dd> 
<dt><i>/usr/share/mcu8051ide/data/mcus.conf</i></dt> 
<dd>XML definition of supported MCUs. <b>Warning: MCU 8051 IDE cannot run without this file.</b> Please do not rely on format of this file. It may be changed in future version without any warning.</dd> 
<dt><i>~/.mcu8051ide/last_session.conf</i></dt> 
<dd>INI like definition of the last session.</dd> 
<dt><i>~/.mcu8051ide/base.conf</i></dt> 
<dd>Base configuration file. It contains only three configuration keys separated by spaces, please do not rely on format of this file. It may be changed in future version without any warning.</dd> 
<dt><i>~/.mcu8051ide/config.conf</i></dt> 
<dd>Main configuration file (INI like). Readable and I hope user friendly.  </dd>
</dl> <h2>NOTES</h2>
<p>List of supported porcessors is very short yet. Please post suggestions to martin.osmera@gmail.com .</p> <h2>SUPPORTED PROCESSORS</h2>
<p>8051, 80C51, 8052, AT89C2051, AT89C4051, AT89C51, AT89C51RC, AT89C52, AT89C55WD, AT89LV51, AT89LV52, AT89LV55, AT89S52, AT89LS51, AT89LS52, AT89S8253, AT89S2051, AT89S4051, AT89S52, AT89LS51, AT89LS52, AT89S8253, AT89S2051, AT89S4051, T87C5101, T83C5101, T83C5102, TS80C32X2, TS80C52X2, TS87C52X2, AT80C32X2, AT80C52X2, AT87C52X2, AT80C54X2, AT80C58X2, AT87C54X2, AT87C58X2, TS80C54X2, TS80C58X2, TS87C54X2, TS87C58X2, TS80C31X2, AT80C31X2</p>
 <h2>TO DO</h2>
<p>Add support for more MCS-51 based microcontrollers. Fix all bugs.</p>
 <h2>AUTHOR</h2>
<p>Martin Osmera &lt;martin.osmera@moravia-microsystems.com&gt;</p>
