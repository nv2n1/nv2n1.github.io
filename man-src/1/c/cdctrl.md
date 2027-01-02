---
title: "cdctrl(1)"
name: "cdctrl"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdctrl/"
description: "cdctrl – command line CDROM control"
---

<p>cdctrl – command line CDROM control</p> <h2>SYNOPSIS</h2>
<pre><code>cdctrl  [device]
cdctrl  -c [device]
cdctrl  -c 
cdctrl  [-V|-?|-h]</code></pre><h2>DESCRIPTION</h2>
<p><i>cdctrl</i> command is a program that opens a CDROM device and may be used for interactive control of the CDROM including play starting at a track, next track, previous track, stop, pause, display info, display CDROM status, and display CDROM directory. This program may be used as a daemon to control an audio CDROM device.</p>

<p>The commands to the <i>cdctrl</i> command are:</p> <dl> 
<dt><b>device</b></dt> 
<dd>Open CDROM device.</dd> 
<dt><b>-V</b></dt> 
<dd>Print out version and build information.</dd> 
<dt><b>-h</b></dt> 
<dd>Display help.</dd> 
<dt><b>-v</b></dt> 
<dd>Display help.</dd> 
<dt><b>-D</b></dt> 
<dd>Enable runtime debugging.</dd> 
<dt><b>-c</b></dt> 
<dd>Output CR-LF at end of each line, not LF.</dd>
</dl> <p>By default, <i>cdctrl</i> opens <i>/dev/cdrom</i>, but does not start playing. Output is to standard output with each line terminated by a linefeed (LF).</p>

<p>Commands to <i>cdctrl</i> are:</p> <dl> 
<dt><b>1</b></dt> 
<dd>Play first track, start playing.</dd> 
<dt><b>s</b></dt> 
<dd>Stop playing.</dd> 
<dt><b>p</b></dt> 
<dd>Pause playing.</dd> 
<dt><b>r</b></dt> 
<dd>Resume playing.</dd> 
<dt><b>e</b></dt> 
<dd>Eject CDROM.</dd> 
<dt><b>c</b></dt> 
<dd>Close CDROM tray.</dd> 
<dt><b>i</b></dt> 
<dd>Display info string.</dd> 
<dt><b>d</b></dt> 
<dd>Display directory.</dd> 
<dt><b>-</b></dt> 
<dd>Play previous track.</dd> 
<dt><b>+</b></dt> 
<dd>Play next track. When on last track, play first track.</dd> 
<dt><b>[1..99]</b></dt> 
<dd>Play track <b>1..99</b>.</dd> 
<dt><b>?</b></dt> 
<dd>Display help screen.</dd> 
<dt><b>q</b></dt> 
<dd>Quit.</dd>
</dl> <p>Each command results in one or multiple lines of output to <i>stdout</i>, followed by an <i>info</i> string, followed by <i>END</i>.</p>
<p>The format of the info string is:</p>
<p><i>CMD cmd-name cd-status track abs-time rel-time</i></p>
<p> <br/> cmd-name := {play, stop, ... quit} from above list <br/> cd-status := {invalid, play, paused} <br/> cd-status += {completed, error, no_status} <br/> track := {1..99} CD track <br/> abs-time := HH:MM:SS elapsed since CD start <br/> rel-time := HH:MM:SS elapsed since track start</p> <h2>FILES</h2>
<p><b>/dev/cdrom</b> - default cdrom device</p> <h2>ENVIRONMENT</h2>
<p><b>CDTOOLDEV</b> - cdrom device, overrides compile time defaults</p> <h2>SEE ALSO</h2>
<p>cdplay(1)</p> <h2>AUTHORS</h2>
<pre>Main code:</pre> <pre>Thomas Insel &lt;tinsel@tinsel.org&gt;</pre> <pre>Enhancements:</pre> <pre>Sven Oliver Moll &lt;smol0075@rz.uni-hildesheim.de&gt;</pre> <pre>cdctrl extensions:</pre> <pre>Wade Hampton &lt;whampton@staffnet.com&gt;</pre>
