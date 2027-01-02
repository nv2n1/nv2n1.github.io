---
title: "linuxcnc(1)"
name: "linuxcnc"
section: "1"
letter: "l"
url: "/docs/linux/man/1-linuxcnc/"
description: "linuxcnc – LinuxCNC (The Enhanced Machine Controller)"
---

<p>linuxcnc – LinuxCNC (The Enhanced Machine Controller)</p> <h2>SYNOPSIS</h2>
<pre><code>linuxcnc [-h] [-v] [-d] [-r] [-l] [-k] [-t &lt;tpmodulename&gt; [parameters]] [-m &lt;homemodulename&gt; [parameters]] [-H &lt;dirname&gt;] [INI file]</code></pre><h2>DESCRIPTION</h2>
<p><b>linuxcnc</b> is used to start LinuxCNC (The Enhanced Machine Controller). It starts the realtime system and then initializes a number of LinuxCNC components (IO, Motion, GUI, HAL, etc). The most important parameter is <i>INI file</i>, which specifies the configuration name you would like to run. If <i>INI file</i> is not specified, the <b>linuxcnc</b> script presents a graphical wizard to let you choose one.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Shows the help</dd> 
<dt><b>-v</b></dt> 
<dd>Be a little bit verbose. This causes the script to print information as it works.</dd> 
<dt><b>-d</b></dt> 
<dd>Print lots of debug information. All executed commands are echoed to the screen. This mode is useful when something is not working as it should.</dd> 
<dt><b>-r</b></dt> 
<dd>Disable redirection of stdout and stderr to ~/linuxcnc_print.txt and ~/linuxcnc_debug.txt when stdin is not a tty. Used when running linuxcnc tests non-interactively.</dd> 
<dt><b>-l</b></dt> 
<dd>Use the last-used INI file without prompting. This is often a good choice for a shortcut command or startup item.</dd> 
<dt><b>-k</b></dt> 
<dd>Continue in the presence of errors in HAL files</dd> 
<dt><b>-t &lt;tpmodulename&gt; [parameters] </b></dt> 
<dd>Specify custom trajectory_planning_module overrides optional INI setting [TRAJ]TPMOD</dd> 
<dt><b>-m &lt;homemodulename&gt; [parameters]</b></dt> 
<dd>Specify custom homing_module overrides optional INI setting [EMCMOT]HOMEMOD</dd> 
<dt><b>-H &lt;dirname&gt;</b></dt> 
<dd>Search dirname for HAL files before searching INI directory and system library: $HALLIB_DIR</dd> 
<dt><b>&lt;INIFILE&gt;</b></dt> 
<dd>The INI file is the main piece of a LinuxCNC configuration. It is not the entire configuration; there are various other files that go with it (NML files, HAL files, TBL files, VAR files). It is, however, the most important one, because it is the file that holds the configuration together. It can adjust a lot of parameters itself, but it also tells <b>linuxcnc</b> which other files to load and use. <p>There are several ways to specify which config to use:</p> <p>Specify the absolute path to an INI, e.g., <br/> <b>linuxcnc</b> <i>/usr/local/linuxcnc/configs/sim/sim.ini</i></p> <p>Specify a relative path from the current directory, e.g. <br/> <b>linuxcnc</b> <i>configs/sim/sim.ini</i></p> <p>Otherwise, in the case where the <b>INIFILE</b> is not specified, the behavior will depend on whether you configured LinuxCNC with <b>--enable-run-in-place</b>. If so, the LinuxCNC config chooser will search only the configs directory in your source tree. If not (or if you are using a packaged version of LinuxCNC), it may search several directories. The config chooser is currently set to search the path:</p>  <pre><b>~/linuxcnc/configs:/usr/local/etc/linuxcnc/configs:/usr/share/doc/linuxcnc/examples/sample-configs</b>
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p><b>linuxcnc</b></p>
<p><b>linuxcnc</b> <i>configs/sim/sim.ini</i></p>
<p><b>linuxcnc</b> <i>/etc/linuxcnc/sample-configs/stepper/stepper_mm.ini</i></p>
 <h2>SEE ALSO</h2>
<p><b>halcmd(1)</b></p>
<p>Much more information about LinuxCNC and HAL is available in the LinuxCNC and HAL User Manuals, found at /usr/share/doc/linuxcnc/.</p>
 <h2>BUGS</h2>
<p>None known at this time.</p> <h2>AUTHOR</h2>
<p>This man page written by Alex Joni, as part of the LinuxCNC Enhanced Machine Controller project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to alex_joni AT users DOT sourceforge DOT net</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006 Alex Joni. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
