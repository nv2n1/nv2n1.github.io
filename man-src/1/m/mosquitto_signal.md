---
title: "mosquitto_signal(1)"
name: "mosquitto_signal"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mosquitto_signal/"
description: "mosquitto_signal – a utility for sending signal events to Mosquitto brokers running on the local computer."
---

<p>mosquitto_signal – a utility for sending signal events to Mosquitto brokers running on the local computer.</p> <h2>SYNOPSIS</h2>
<p>mosquitto_signal {-a | -p pid} signal</p><p>mosquitto_signal --help</p><h2>DESCRIPTION</h2>
<p><b>mosquitto_signal</b> is a utility that can send named signals to one or all instances of a Mosquitto broker running on the local computer.</p>
<p>On POSIX like systems, it is a convenient replacement for the <b><a href="/docs/linux/man/1-kill/">kill</a></b>(1) command, with the added enhancement of being able to use named signals rather than generic system signals like SIGUSR1, and with the ability to signal multiple brokers at once.</p>
<p>On Windows, it is the only means of sending signals to a broker.</p> <h2>OPTIONS</h2>
<p><b>-a</b></p>
<p>Send the given signal to all processes matching the name <b>mosquitto</b>. As with all signal sending, only those processes you have permission to send the signal to will receive the signal.</p>
<p><b>-p</b> <i>pid</i></p>
<p>Send the signal to a specific process id. <b>mosquitto_signal</b> will always attempt to send the corresponding signal to the given process and will not check whether it appears to be a mosquitto process.</p> <h2>SIGNALS</h2>
<p>The following named signals are available for use.</p>
<p><b>config-reload</b></p>
<p>Trigger the broker to reload its configuration file, if in use.</p><p>On POSIX like systems this can also be triggered using the <b>SIGHUP</b> signal. Note that <b>SIGHUP</b> is used by other named signals.</p> <p><b>log-rotate</b></p>
<p>If the broker is using <b>log_dest file</b>, then this will trigger the broker to close and reopen the log file.</p><p>On POSIX like systems this can also be triggered using the <b>SIGHUP</b> signal. Note that <b>SIGHUP</b> is used by other named signals.</p> <p><b>shutdown</b></p>
<p>Trigger the broker to quit.</p><p>On POSIX like systems this can also be triggered using the <b>SIGINT</b> signal.</p> <p><b>tree-print</b></p>
<p>Trigger the broker to print a representation of the subscription and retain trees to stdout. This is intended for debugging purposes only.</p><p>On POSIX like systems this can also be triggered using the <b>SIGUSR2</b> signal. Note that <b>SIGUSR2</b> is used by other named signals.</p> <p><b>xtreport</b></p>
<p>Trigger the broker to write some internal state information to <b>/tmp/xtmosquitto.kcg.&lt;pid&gt;.&lt;iteration&gt;</b> on POSIX systems or <b>xtmosquitto.kcg.&lt;pid&gt;.&lt;iteration&gt;</b> on Windows systems. This is intended for debugging purposes only.</p><p>This signal is only used by the broker when appropriate support is compiled in, which is not the case by default.</p>
<p>On POSIX like systems this can also be triggered using the <b>SIGRTMIN</b> signal.</p> <h2>BUGS</h2>
<p><b>mosquitto</b> bug information can be found at <b>https://github.com/eclipse-mosquitto/mosquitto/issues</b></p> <h2>SEE ALSO</h2>
<p><b>mosquitto</b>(7), <b><a href="/docs/linux/man/8-mosquitto/">mosquitto</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Roger Light &lt;roger@atchoo.org&gt;</p>
