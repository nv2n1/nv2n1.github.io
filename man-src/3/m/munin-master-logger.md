---
title: "Munin::Master::Logger(3)"
name: "munin-master-logger"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-master-logger/"
description: "Munin::Master::Logger – Munin master's old logging routines"
---

<p>Munin::Master::Logger – Munin master's old logging routines</p> <h2>SYNOPSIS</h2>
<p>This module contains Munin master's old logging routines while we're switching to Log::Log4perl. It also sets up Log4perl according to our needs.</p><p>Do not use "logger" when writing new code, use the Log::Log4perl :easy API. This module takes care of initializing Log::Log4perl at load time.</p><h2>SUBROUTINES</h2>
<dl> 
<dt><b>logger_open</b></dt> 
<dd>needs to be called once in the main program with one argument: The directory where the munin logs goes. The running programs name ($0) will be used as the log name (e.g. munin-graph.log).</dd> 
<dt><b>logger</b></dt> 
<dd>Do not use.</dd> 
<dt><b>logger_level</b></dt> 
<dd>Use to set the programs log level to debug, info, warn, error, or fatal. This corresponds to the log levels used in syslog, but syslog is not used for logging.</dd> 
<dt><b>logger_debug</b></dt> 
<dd>Set up DEBUG logging. Both STDOUT and the log file will receive DEBUG level output.</dd>
</dl> <h2>AUTHOR</h2>
<p>Munin master logging ported to Log4perl by Nicolai Langfeldt. Split out into this module by Kjell Magne Øierud.</p> <h2>LICENSE</h2>
<p>GPLv2</p>
