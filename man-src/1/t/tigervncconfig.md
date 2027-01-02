---
title: "tigervncconfig(1)"
name: "tigervncconfig"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tigervncconfig/"
description: "tigervncconfig – configure and control a VNC server"
---

<p>tigervncconfig – configure and control a VNC server</p> <h2>SYNOPSIS</h2>
<pre><code>tigervncconfig [parameters]
tigervncconfig [parameters] -connect [-view-only] host[:port]
tigervncconfig [parameters] -disconnect
tigervncconfig [parameters] [-set] Xtigervnc-param=value ...
tigervncconfig [parameters] -list
tigervncconfig [parameters] -get Xtigervnc-param
tigervncconfig [parameters] -desc Xtigervnc-param</code></pre><h2>DESCRIPTION</h2>
<p><b>tigervncconfig</b> is used to configure and control a running instance of Xtigervnc, or any other X server with the VNC extension. Note that it cannot be used to control VNC servers prior to version 4.</p>
<p>When run with no options, it runs as a kind of &quot;helper&quot; application for Xtigervnc. Its main purpose when run in this mode is to query the user how new connections should be handled (provided this feature is enabled). The <b>-nowin</b> flag can be used if you always want the query support but don't wish to clutter the desktop with the settings window - alternatively the <b>-iconic</b> option can be used to make it iconified by default.</p>
<p>When run in any other mode, <b>tigervncconfig</b> is a one-shot program used to configure or control Xtigervnc as appropriate. It can be used to tell Xtigervnc to connect or disconnect from listening viewers, and to set and retrieve Xtigervnc's parameters.</p>
<p>Note that the DISPLAY environment variable or the <b>-display</b> option must be set as appropriate to control Xtigervnc. If you run it on an ordinary X server (or on a version 3 Xtigervnc) you will get an error message saying that there is no VNC extension.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-connect <b>[</b><b>-view-only</b><b>] </b><i>host</i><b>[:</b><i>port</i><b>]</b></b></dt> 
<dd>Tells an Xtigervnc server to make a &quot;reverse&quot; connection to a listening VNC viewer (normally connections are made the other way round - the viewer connects to the server). <i>host</i> is the host where the listening viewer is running. If it's not listening on the default port of 5500, you can specify <i>host:port</i> instead. The <b>-view-only</b> option specifies that the server must ignore all keyboard or mouse events sent by the client.</dd> 
<dt><b>-desc <i>Xtigervnc-param</i></b></dt> 
<dd>Prints a short description of the given Xtigervnc parameter.</dd> 
<dt><b>-disconnect</b></dt> 
<dd>This causes Xtigervnc to disconnect from all viewers so that the VNC desktop is not displayed anywhere.</dd> 
<dt><b>-get <i>Xtigervnc-param</i></b></dt> 
<dd>Prints the current value of the given Xtigervnc parameter.</dd> 
<dt><b>-list</b></dt> 
<dd>Lists all the parameters supported by Xtigervnc.</dd> 
<dt>[<b>-set</b>] <i>Xtigervnc-param</i>=<i>value</i></dt> 
<dd>Sets an Xtigervnc parameter to the given value. Note that some of Xtigervnc's parameters are read only once at startup so that changing them in this way may not have any effect.  </dd>
</dl> <h2>PARAMETERS</h2>
<p><b>tigervncconfig</b> also has parameters of its own which can be set on the command line. These should not be confused with Xtigervnc's parameters which are manipulated with the <b>-set</b>, <b>-get</b>, <b>-list</b> and <b>-desc</b> options.</p>
<p>Parameters can be turned on with -<i>param</i> or off with -<i>param</i>=0. Parameters which take a value can be specified as -<i>param</i> <i>value</i>. Other valid forms are <i>param</i><b>=</b><i>value</i> -<i>param</i>=<i>value</i> --<i>param</i>=<i>value</i>. Parameter names are case-insensitive.</p>

<dl> 
<dt><b>-display <i>Xdisplay</i></b></dt> 
<dd>Specifies the Xtigervnc server to control.</dd> 
<dt><b>-iconic</b></dt> 
<dd>When run as a &quot;helper&quot; app, make the window iconified at startup.</dd> 
<dt><b>-nowin</b></dt> 
<dd>When run as a &quot;helper&quot; app, don't put up a window.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>tigervncpasswd</b>(1), <b>xtigervncviewer</b>(1), <b>Xtigervnc</b>(1), <b>tigervncsession</b>(8) <br/> https://www.tigervnc.org</p>
 <h2>AUTHOR</h2>
<p>Tristan Richardson, RealVNC Ltd. and others.</p>
<p>VNC was originally developed by the RealVNC team while at Olivetti Research Ltd / AT&amp;T Laboratories Cambridge. TightVNC additions were implemented by Constantin Kaplinsky. Many other people have since participated in development, testing and support. This manual is part of the TigerVNC software suite.</p>
