---

title: "spd-conf(1)"
name: "spd-conf"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spd-conf/"
description: "spd-conf – configure Speech Dispatcher and diagnose problems"
---

<p>spd-conf – configure Speech Dispatcher and diagnose problems</p> <h2>DESCRIPTION</h2>
<p>usage: spd-conf [-h] [-u] [-c] [-C] [-d] [-s] [--test-festival]</p>
<dl> 
 
<dd>[--test-espeak] [--test-alsa] [--test-pulse] [-e] [-n] [-D] [--version]</dd>
</dl>
<p>A simple tool for basic configuration of Speech Dispatcher and problem diagnostics</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-u</b>, <b>--create-user-conf</b></dt> 
<dd>Create Speech Dispatcher configuration for the given user</dd> 
<dt><b>-c</b>, <b>--config-basic-settings-user</b></dt> 
<dd>Configure basic settings in user configuration</dd> 
<dt><b>-C</b>, <b>--config-basic-settings-system</b></dt> 
<dd>Configure basic settings in system-wide configuration</dd> 
<dt><b>-d</b>, <b>--diagnostics</b></dt> 
<dd>Diagnose problems with the current setup</dd> 
<dt><b>-s</b>, <b>--test-spd-say</b></dt> 
<dd>Test connection to Speech Dispatcher using spd-say</dd> 
<dt><b>--test-festival</b></dt> 
<dd>Test whether Festival works as a server</dd> 
<dt><b>--test-espeak</b></dt> 
<dd>Test whether Espeak works as a standalone binary</dd> 
<dt><b>--test-alsa</b></dt> 
<dd>Test ALSA audio output</dd> 
<dt><b>--test-pulse</b></dt> 
<dd>Test Pulse Audio output</dd> 
<dt><b>-e</b>, <b>--espeak</b></dt> 
<dd>Use espeak to synthesize messages</dd> 
<dt><b>-n</b>, <b>--dont-ask</b></dt> 
<dd>Do not ask any questions, always use default values</dd> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>Debug a problem and generate a report</dd> 
<dt><b>--version</b></dt> 
<dd>Print version and copyright info</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2012 Brailcom, o.p.s. <br/> This is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version. Please see COPYING for more details.</p>
