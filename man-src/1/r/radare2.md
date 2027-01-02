---
title: "radare2(1)"
name: "radare2"
section: "1"
letter: "r"
url: "/docs/linux/man/1-radare2/"
description: "radare2 – Advanced command-line hexadecimal editor, disassembler and debugger"
---

<p><code>radare2</code> – Advanced command-line hexadecimal editor, disassembler and debugger</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>radare2</code></td> <td>[<code>-a</code> <var>arch</var>] [<code>-b</code> <var>bits</var>] [<code>-B</code> <var>baddr</var>] [<code>-c</code> <var>cmd</var>] [<code>-e</code> <var>k=v</var>] [<code>-i</code> <var>file</var>] [<code>-I</code> <var>prefile</var>] [<code>-k</code> <var>kernel</var>] [<code>-m</code> <var>addr</var>] [<code>-p</code> <var>project</var>] [<code>-P</code> <var>patch</var>] [<code>-r</code> <var>rarun2</var>] [<code>-R</code> <var>rr2rule</var>] [<code>-s</code> <var>addr</var>] [<code>-012AdDjwntLquvVxX</code>] <var>-|--|=|file</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>An advanced command-line hex editor, disassembler, and debugger, providing interactive reverse engineering, scripting, and automation capabilities for binary analysis and vulnerability research.</p>
<p>The alias 'r2' may be used as a shorthand for radare2.</p>
<p>The options are:</p>
<dl> 
<dt><code>-</code><code>-</code></dt> 
<dd>Open radare2 on an empty file</dd> 
<dt><code>-</code></dt> 
<dd>Equivalent of 'r2 malloc://512'</dd> 
<dt><code>-0</code></dt> 
<dd>Print \x00 after initialization and after every command executed</dd> 
<dt><code>-1</code></dt> 
<dd>Redirect stderr to stdout</dd> 
<dt><code>-2</code></dt> 
<dd>Close stderr before starting RCore</dd> 
<dt><code>-a</code> <var>arch</var></dt> 
<dd>force asm.arch (x86, ppc, arm, mips, bf, java, ...)</dd> 
<dt><code>-A</code></dt> 
<dd>run 'aaa' command before prompt or patch to analyze all referenced code. Use -AA to run aaaa</dd> 
<dt><code>-b</code> <var>bits</var></dt> 
<dd>force asm.bits (16, 32, 64)</dd> 
<dt><code>-B</code> <var>baddr</var></dt> 
<dd>Specify the base address to be used when loading a new binary. See 'e?bin.baddr'</dd> 
<dt><code>-c</code> <var>cmd</var></dt> 
<dd>Execute the given command before giving prompt</dd> 
<dt><code>-d</code></dt> 
<dd>Start in debugger mode</dd> 
<dt><code>-D</code> <var>dbg.backend</var></dt> 
<dd>Enable debug mode. Set cfg.debug=true</dd> 
<dt><code>-e</code> <var>k=v</var></dt> 
<dd>Set configuration eval variable key=value. For example -e scr.color=false. When -e is passed after -j, it will set the script source to run instead of setting eval vars.</dd> 
<dt><code>-f</code></dt> 
<dd>Blocksize = file size</dd> 
<dt><code>-j</code></dt> 
<dd>Run QJS script if an argument is passed or enter the qjs shell if no file is specified. You can evaluate expressions when passing the -e flag after the -j.</dd> 
<dt><code>-i</code> <var>file</var></dt> 
<dd>Run script, lang program or radare2 plugin file. After the file is loaded</dd> 
<dt><code>-I</code> <var>file</var></dt> 
<dd>Run script, lang program or radare2 plugin file. Before the file is loaded</dd> 
<dt><code>-k</code> <var>kernel</var></dt> 
<dd>Select kernel (asm.os) for syscall resolution</dd> 
<dt><code>-L</code></dt> 
<dd>List loaded IO plugins.</dd> 
<dt><code>-LL</code></dt> 
<dd>List loaded core plugins.</dd> 
<dt><code>-m</code> <var>addr</var></dt> 
<dd>map file at given address</dd> 
<dt><code>-M</code></dt> 
<dd>Disable demangling</dd> 
<dt><code>-n</code></dt> 
<dd>Do not perform any analysis (r_bin). Just load the raw file</dd> 
<dt><code>-nn</code></dt> 
<dd>Only load the rbin structures (elf, mach0, ...)</dd> 
<dt><code>-N</code></dt> 
<dd>Do not load user settings/projects from ~/.radare2rc, ~/.config/radare2/rc and the scripts inside ~/.config/radare2/rc.d/ directory.</dd> 
<dt><code>-NN</code></dt> 
<dd>Same as -N but also disables the automatic loading of plugins on startup time</dd> 
<dt><code>-q</code></dt> 
<dd>Quiet mode (no prompt) and quit after running the commands specified with -i or -c</dd> 
<dt><code>-qq</code></dt> 
<dd>Quit before showing the prompt. Right after all the -e -c and -i arguments are evaluated.</dd> 
<dt><code>-Q</code></dt> 
<dd>Same as q, but exiting without freeing RCore, this produces leaks at exit time, but saves some precious ms to run the testsuite in fast mode.</dd> 
<dt><code>-p</code> <var>prj</var></dt> 
<dd>Set project file</dd> 
<dt><code>-P</code> <var>file</var></dt> 
<dd>Apply rapatch file and quit (see doc/rapatch.md for more details)</dd> 
<dt><code>-r</code> <var>rarun2</var></dt> 
<dd>Specify dbg.profile rarun2 profile to use when spawning a program for debugging</dd> 
<dt><code>-R</code> <var>rarun2-directive</var></dt> 
<dd>Specify custom rarun2 directives without having to create a rarun2 profile</dd> 
<dt><code>-s</code> <var>addr</var></dt> 
<dd>Start seeking at this address</dd> 
<dt><code>-S</code></dt> 
<dd>Enable sandboxed mode (same as -e cfg.sandbox=true)</dd> 
<dt><code>-t</code></dt> 
<dd>Get binary information and analyze binary in a background thread</dd> 
<dt><code>-T</code></dt> 
<dd>Avoid computing the file hashes</dd> 
<dt><code>-u</code></dt> 
<dd>Set bin.filter=false to load rbin info without filtering names</dd> 
<dt><code>-v</code></dt> 
<dd>Show version information and exit (Use -qv to get just the version number)</dd> 
<dt><code>-V</code></dt> 
<dd>Show radare2 library versions (prints JSON format if -j is used)</dd> 
<dt><code>-w</code></dt> 
<dd>Open in write mode</dd> 
<dt><code>-h</code></dt> 
<dd>Show help message</dd> 
<dt><code>-H</code></dt> 
<dd>Show files and environment help</dd> 
<dt><code>-x</code></dt> 
<dd>Open the file map without executable permissions</dd> 
<dt><code>-X</code></dt> 
<dd>Same as -e bin.usextr=false, do not use extract plugins, useful for dyldcache</dd>
</dl> <h2>SHELL</h2>
<p>Type '?' for help</p> <h2>VISUAL</h2>
<p>To enter visual mode use the 'V' command. Then press '?' for help</p> <h2>DEBUGGER</h2>
<p>In r2 the debugger commands are implemented under the 'd' command. Type 'd?' for help</p>
<p>Useful debugger additions include:</p>
<dl> 
<dt><code>dts+</code></dt> 
<dd>Start recording reversible debugger session state.</dd> 
<dt><code>dtsc</code> [<var>label</var>]</dt> 
<dd>Create a checkpoint from the current live state. Checkpoints carry a stable id and may branch from the current checkpoint.</dd> 
<dt><code>dtsr</code> <var>id</var></dt> 
<dd>Restore a checkpoint by id and continue from that branch.</dd> 
<dt><code>dtsd</code> <var>id</var></dt> 
<dd>Delete a non-current leaf checkpoint.</dd> 
<dt><code>dtst</code> <var>dir</var> / <code>dtsf</code> <var>dir</var></dt> 
<dd>Save and load the current debug session, including checkpoint ids and parent links.</dd> 
<dt><code>dtsw</code> <var>id</var> <var>fd</var> <var>hex</var> / <code>dtswc</code> <var>id</var> [<var>fd</var> / <code>dtswj</code>]</dt> 
<dd>Queue replay bytes on a checkpoint file descriptor, clear queued bytes, and inspect replay state in JSON form.</dd>
</dl> <h2>ENVIRONMENT</h2><p> R2_ARGS run radare2 with defined arguments in environment and ignore cli ones <br/> R2_IGNVER load plugins ignoring the specified version. (be careful) <br/> R2_DEBUG if defined, show error messages and crash signal <br/> R2_DEBUG_ASSERT=1 set a breakpoint when hitting an assert <br/> R2_MAGICPATH /Users/pancake/.local/share/radare2/share/radare2/4.5.0-git/magic <br/> R2_NOPLUGINS do not load r2 shared plugins <br/> R2_PLUGINS_ORDER plugin load order: i=internal, e=env, h=home, s=system, c=config; default=icehs; ? prints help <br/> R2_RCFILE ~/.radare2rc (user preferences, batch script) <br/> R2_RDATAHOME /usr/local <var>FILE</var> path to the current working file.</p> <h2>SEE ALSO</h2>
<p>r2r(1), rahash2(1), rafind2(1), rabin2(1), radiff2(1), rasm2(1), rax2(1), ravc2(1), ragg2(1), rarun2(1),</p> <h2>AUTHORS</h2>
<p>pancake &lt;pancake@nopcode.org&gt;</p>
