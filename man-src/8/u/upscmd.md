---
title: "upscmd(8)"
name: "upscmd"
section: "8"
letter: "u"
url: "/docs/linux/man/8-upscmd/"
description: "upscmd – Network UPS Tools device/driver instant commands administration tool"
---

<p>upscmd – Network UPS Tools device/driver instant commands administration tool</p> <h2>SYNOPSIS</h2>
<p>upscmd -h</p><p>upscmd -l ups</p><p>upscmd [-u username] [-p password] [-w] [-t &lt;timeout&gt;] ups command</p><h2>DESCRIPTION</h2>
<p><b>upscmd</b> allows you to invoke &quot;instant commands&quot; in your UPS hardware. It sends commands via the server <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) to your driver, which manages the hardware for you. You must use credentials defined in <b>upsd.users</b>(5) file on that data server with appropriate permissions.</p>
<p>Not all hardware supports this, so check the list with -l to see if anything will work on your equipment.</p>
<p>On hardware that supports it, you can use this program to start and stop battery tests, invoke a front panel test (beep!), turn the load on or off, and more.</p> <h2>OPTIONS</h2>
<p><b>-l</b> <i>ups</i></p>
<p>Show the list of supported instant commands on that UPS. Some hardware may not support any of them.</p>
<p><b>-u</b> <i>username</i></p>
<p>Set the username for the connection to the server. This is optional, and you will be prompted for this when invoking a command if -u is not used.</p>
<p><b>-p</b> <i>password</i></p>
<p>Set the password to authenticate to the server. This is also optional like -u, and you will be prompted for it if necessary.</p>
<p><b>-w</b></p>
<p>Wait for the completion of command execution by the driver and return its actual result from the device. Note that this feature requires that both <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) and the driver support TRACKING (NUT version 2.8.0 or higher), or it will otherwise fail.</p><p>The command will also block until an actual result is provided from the driver, or the timeout is reached (see <b>-t</b>).</p> <p><b>-t</b> <i>seconds</i></p>
<p>Set a timeout when using <b>-w</b>. Defaults to 10 seconds.</p>
<p><i>ups</i></p>
<p>Connect to this UPS. The format is upsname[@hostname[:port]]. The default hostname is &quot;localhost&quot;.</p> <h2>COMMON OPTIONS</h2>
<p><b>-h</b></p>
<p>Show the command-line help message.</p>
<p><b>-V</b></p>
<p>Show NUT version banner. More details may be available if you also export NUT_DEBUG_LEVEL=1 or greater verbosity level.</p>
<p><b>-W</b> <i>secs</i></p>
<p>Set the timeout for initial network connections (by default they are indefinitely non-blocking, or until the system interrupts the attempt). Overrides the optional NUT_DEFAULT_CONNECT_TIMEOUT environment variable.</p> <h2>UNATTENDED MODE</h2>
<p>If you run this program inside a shell script or similar to invoke a command, you will need to specify all of the information on the command line. This means using -u and -p. Otherwise it will put up a prompt and your program will hang.</p>
<p>This is not necessary when displaying the list, as the username and password are not required for read-only mode.</p>
<p>Moreover, if you run this program inside a shell script or similar, you should only consider using output from stdout, not stderr.</p> <h2>DANGEROUS COMMANDS</h2>
<p>Some drivers like <b><a href="/docs/linux/man/8-apcsmart/">apcsmart</a></b>(8) have built-in paranoia for the dangerous commands like load.off. To make them actually turn off the load, you will have to send the command twice within a short window. That is, you will have to send it once, then send it again after 3 seconds elapse but before 15 seconds pass.</p>
<p>This paranoia is entirely defined within the driver. upsd and upscmd have no control over the timing.</p> <h2>DIAGNOSTICS</h2>
<p><b>upscmd</b> won’t work unless you provide a valid username and password. If you get &quot;access denied&quot; errors, make sure that your <b>upsd.users</b>(5) has an entry for you, and that the username you are using has permissions to SET variables.</p>
<p><b>upscmd</b> without <i>-w</i> would somewhat confusingly show &quot;OK&quot; meaning just that the data server connection was established, and the server did not immediately reject the request due to e.g. unknown instant command name. If you care to know the actual results, do use the -w (-t NUM) option(s) to wait for them.</p> <h2>BUGS</h2>
<p>There is currently no way to tell the user when the driver requires confirmation to invoke a command such as load.off.</p>
<p>This is on the list of things to fix in the future, so don’t despair. It involves magic cookies.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8), <b><a href="/docs/linux/man/8-upsrw/">upsrw</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
