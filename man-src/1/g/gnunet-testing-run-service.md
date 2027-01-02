---
title: "gnunet-testing-run-service(1)"
name: "gnunet-testing-run-service"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-testing-run-service/"
description: "gnunet-testing-run-service – command line tool to start a service for testing"
---

<p><code>gnunet-testing-run-service</code> – command line tool to start a service for testing</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-testing-run-service</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-h</code> | <code>--help</code>] [<code>-s</code> <var>SERVICE</var> | <code>--service=</code><var>SERVICE</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-testing-run-service</code> is a command line tool to start a service for testing. It starts a peer, running only the service specified on the command line, outputs the path to the temporary configuration file to stdout.</p>
<p>The peer will run until this program is killed, or stdin is closed. When reading the character 'r' from stdin, the running service is restarted with the same configuration.</p>
<p>This executable is intended to be used by gnunet-java, in order to reliably start and stop services for test cases.</p>
<dl> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Name of the template configuration file to use (optional).</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-s</code> <var>SERVICE</var> | <code>--service=</code><var>SERVICE</var></dt> 
<dd>Name of the service to run.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
