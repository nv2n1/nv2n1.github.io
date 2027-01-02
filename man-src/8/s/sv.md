---
title: "sv(8)"
name: "sv"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sv/"
description: "sv – control and manage services monitored by runsv(8)"
---

<p>sv – control and manage services monitored by <b>runsv</b>(8)</p> <h2>SYNOPSIS</h2>
<p>sv [-v] [-w sec] command services</p><p>/etc/init.d/service [-w sec] command</p><h2>DESCRIPTION</h2>
<p>The <b>sv</b> program reports the current status and controls the state of services monitored by the <b>runsv</b>(8) supervisor.</p>
<p><i>services</i> consists of one or more arguments, each argument naming a directory <i>service</i> used by <b>runsv</b>(8). If <i>service</i> doesn't start with a dot or slash and doesn't end with a slash, it is searched in the default services directory <i>/etc/service/</i>, otherwise relative to the current directory.</p>
<p><i>command</i> is one of up, down, status, once, pause, cont, hup, alarm, interrupt, 1, 2, term, kill, or exit, or start, stop, restart, shutdown, force-stop, force-reload, force-restart, force-shutdown.</p>
<p>The <b>sv</b> program can be sym-linked to <i>/etc/init.d/</i> to provide an LSB init script interface. The <i>service</i> to be controlled then is specified by the base name of the ``init script''.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>status</b></dt> 
<dd>Report the current status of the service, and the appendant log service if available, to standard output.</dd> 
<dt><b>up</b></dt> 
<dd>If the service is not running, start it. If the service stops, restart it.</dd> 
<dt><b>down</b></dt> 
<dd>If the service is running, send it the TERM signal, and the CONT signal. If ./run exits, start ./finish if it exists. After it stops, do not restart service.</dd> 
<dt><b>once</b></dt> 
<dd>If the service is not running, start it. Do not restart it if it stops.</dd> 
<dt><b>pause cont hup alarm interrupt quit 1 2 term kill</b></dt> 
<dd>If the service is running, send it the STOP, CONT, HUP, ALRM, INT, QUIT, USR1, USR2, TERM, or KILL signal respectively.</dd> 
<dt><b>exit</b></dt> 
<dd>If the service is running, send it the TERM signal, and the CONT signal. Do not restart the service. If the service is down, and no log service exists, <b>runsv</b>(8) exits. If the service is down and a log service exists, <b>runsv</b>(8) closes the standard input of the log service and waits for it to terminate. If the log service is down, <b>runsv</b>(8) exits. This command is ignored if it is given to an appendant log service.</dd>
</dl>
<p><b>sv</b> actually looks only at the first character of these <i>command</i>s.</p> <h3>Commands compatible to LSB init script actions</h3>
<dl> 
<dt><b>status</b></dt> 
<dd>Same as <i>status</i>.</dd> 
<dt><b>start</b></dt> 
<dd>Same as <i>up</i>, but wait up to 7 seconds for the command to take effect. Then report the status or timeout. If the script <i>./check</i> exists in the service directory, <b>sv</b> runs this script to check whether the service is up and available; it's considered to be available if <i>./check</i> exits with 0.</dd> 
<dt><b>stop</b></dt> 
<dd>Same as <i>down</i>, but wait up to 7 seconds for the service to become down. Then report the status or timeout.</dd> 
<dt><b>reload</b></dt> 
<dd>Same as <i>hup</i>, and additionally report the status afterwards.</dd> 
<dt><b>restart</b></dt> 
<dd>Send the commands <i>term</i>, <i>cont</i>, and <i>up</i> to the service, and wait up to 7 seconds for the service to restart. Then report the status or timeout. If the script <i>./check</i> exists in the service directory, <b>sv</b> runs this script to check whether the service is up and available again; it's considered to be available if <i>./check</i> exits with 0.</dd> 
<dt><b>shutdown</b></dt> 
<dd>Same as <i>exit</i>, but wait up to 7 seconds for the <b>runsv</b>(8) process to terminate. Then report the status or timeout.</dd> 
<dt><b>force-stop</b></dt> 
<dd>Same as <i>down</i>, but wait up to 7 seconds for the service to become down. Then report the status, and on timeout send the service the <i>kill</i> command.</dd> 
<dt><b>force-reload</b></dt> 
<dd>Send the service the <i>term</i> and <i>cont</i> commands, and wait up to 7 seconds for the service to restart. Then report the status, and on timeout send the service the <i>kill</i> command.</dd> 
<dt><b>force-restart</b></dt> 
<dd>Send the service the <i>term</i>, <i>cont</i> and <i>up</i> commands, and wait up to 7 seconds for the service to restart. Then report the status, and on timeout send the service the <i>kill</i> command. If the script <i>./check</i> exists in the service directory, <b>sv</b> runs this script to check whether the service is up and available again; it's considered to be available if <i>./check</i> exits with 0.</dd> 
<dt><b>force-shutdown</b></dt> 
<dd>Same as <i>exit</i>, but wait up to 7 seconds for the <b>runsv</b>(8) process to terminate. Then report the status, and on timeout send the service the <i>kill</i> command.</dd> 
<dt><b>try-restart</b></dt> 
<dd>if the service is running, send it the <i>term</i> and <i>cont</i> commands, and wait up to 7 seconds for the service to restart. Then report the status or timeout.  </dd>
</dl> <h3>Additional Commands</h3>
<dl> 
<dt><b>check</b></dt> 
<dd>Check for the service to be in the state that's been requested (up or down). Wait up to 7 seconds for the service to reach the requested state, then report the status or timeout. If the requested state of the service is <i>up</i>, and the script <i>./check</i> exists in the service directory, <b>sv</b> runs this script to check whether the service is up and running; it's considered to be up if <i>./check</i> exits with 0.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>If the <i>command</i> is up, down, term, once, cont, or exit, then wait up to 7 seconds for the command to take effect. Then report the status or timeout.</dd> 
<dt><b>-w <i>sec</i></b></dt> 
<dd>Override the default timeout of 7 seconds with <i>sec</i> seconds. This option implies <i>-v</i>.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SVDIR</b></dt> 
<dd>The environment variable $SVDIR overrides the default services directory <i>/etc/service/</i>.</dd> 
<dt><b>SVWAIT</b></dt> 
<dd>The environment variable $SVWAIT overrides the default 7 seconds to wait for a command to take effect. It is overridden by the -w option.</dd>
</dl> <h2>EXIT CODES</h2>
<p><b>sv</b> exits 0, if the <i>command</i> was successfully sent to all <i>services</i>, and, if it was told to wait, the <i>command</i> has taken effect to all services.</p>
<p>For each <i>service</i> that caused an error (e.g. the directory is not controlled by a <b>runsv</b>(8) process, or <b>sv</b> timed out while waiting), <b>sv</b> increases the exit code by one and exits non zero. The maximum is 99. <b>sv</b> exits 100 on error.</p>
<p>If <b>sv</b> is called with a base name other than <b>sv</b>: it exits 1 on timeout or trouble sending the command; if the <i>command</i> is <b>status</b>, it exits 3 if the service is down, and 4 if the status is unknown; it exits 2 on wrong usage, and 151 on error.</p> <h2>SEE ALSO</h2>
<p>runsv(8), chpst(8), svlogd(8), runsvdir(8), runsvchdir(8), runit(8), runit-init(8)</p>
<p>https://smarden.org/runit/</p> <h2>AUTHOR</h2>
<p>Gerrit Pape &lt;pape@smarden.org&gt;</p>
