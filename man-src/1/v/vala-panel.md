---
title: "vala-panel(1)"
name: "vala-panel"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vala-panel/"
description: "vala-panel – Vala Panel is GTK+ 3 desktop panel. It is based on Vala and some LXPanel ideas."
---

<p>vala-panel – Vala Panel is GTK+ 3 desktop panel. It is based on Vala and some LXPanel ideas.</p> <h2>SYNOPSIS</h2>
<p>vala-panel [ {-c | --command } command name ] [ {-p | --profile } profile name ]</p><p>vala-panel [ {-h | --help } | {-v | --version } ]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>vala-panel</b> command.</p>
<p>This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>vala-panel</b> is a program that runs a panel</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below. For a complete description, see the <b>info</b><b>(1)</b> files.</p>
<dl> 
<dt><b>-c </b><i>command</i><i></i></dt> 
 
<dt><b>--command=</b><i>command name</i><i></i></dt> 
<dd>Runs specific command on already opened panel. Valid commands without arguments are: menu, preferences, run, about, logout, shutdown, restart and quit. Valid commands with one string argument are launch-id, launch-uri, launch-command and panel-preferences.</dd> 
<dt><b>-p </b><i>profile</i><i></i></dt> 
 
<dt><b>--profile=</b><i>profile name</i><i></i></dt> 
<dd>Runs panel with specified profile. This option will have an effect only if panel is not runs now. There are three pre-installed profiles: default, two_panels and appmenu.</dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Show version of program.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>${$XDG_CONFIG_HOME}/vala-panel/</b></dt> 
<dd>The per-user configuration folder to control the behaviour of <b>vala-panel</b>. It contains subfolders only, and it must contain at least one subfolder after a first run of <b>vala-panel</b>. Each subfolder is a profile for panel, and its name used as profile name with profile options. See default profiles for further reference.  </dd>
</dl>
