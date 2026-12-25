---
title: "upsrw(8)"
name: "upsrw"
section: "8"
letter: "u"
url: "/docs/linux/man/8-upsrw/"
description: "upsrw – Network UPS Tools device/driver variable administration tool"
---

<p>upsrw – Network UPS Tools device/driver variable administration tool</p> <h2>SYNOPSIS</h2>
<p>upsrw [-l] ups</p><p>upsrw -h</p><p>upsrw -s variable [-u username] [-p password] [-w] [-t &lt;timeout&gt;] ups</p><h2>DESCRIPTION</h2>
<p><b>upsrw</b> allows you to view and change the read/write variables inside your UPS. It sends commands via the server <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) to your driver, which configures the hardware for you. You must use credentials defined in <b>upsd.users</b>(5) file on that data server with appropriate permissions.</p>
<p>The list of variables that allow you to change their values is based on the capabilities of your UPS equipment. Not all models support this feature. Typically, cheaper hardware does not support any of them. Run upsrw with a UPS identifier to see what will work for you.</p> <h2>OPTIONS</h2>
<p><b>-s</b> <i>variable</i></p>
<p>Specify the variable to be changed inside the UPS. For unattended mode such as in shell scripts, use the format VAR=VALUE to specify both the variable and the value, for example:</p> <pre>-s input.transfer.high=129</pre> <p>Without this argument, upsrw will just display the list of the variables and their possible values.</p>
<p>Some variables are strings, and can be set to any value within the length limit. Others are enumerated types and can only be set to one of those values. Others may be within an allowed range of values. Refer to the list to know what’s available in your hardware.</p> <p><b>-l</b></p>
<p>Just display the list of the variables and their possible values.</p><p>Same as default activity without <i>-s</i> argument, provided for CLI similarity with other tools.</p> <p><b>-u</b> <i>username</i></p>
<p>Set the NUT username for the connection to the server. This is optional, and you will be prompted for this when using the -s option if you don’t specify -u on the command line. NUT usernames are defined in <b>upsd.users</b>(5), and are not linked to system usernames.</p>
<p><b>-p</b> <i>password</i></p>
<p>Set the password to authenticate to the server. This is also optional like -u, and you will be prompted for it if necessary.</p>
<p><b>-w</b></p>
<p>Wait for the completion of setting execution by the driver and return its actual result from the device. Note that this feature requires that both <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) and the driver support TRACKING (NUT version 2.8.0 or higher), or it will otherwise fail.</p><p>The command will also block until an actual result is provided from the driver, or the timeout is reached (see <b>-t</b>).</p> <p><b>-t</b> <i>seconds</i></p>
<p>Set a timeout when using <b>-w</b>. Defaults to 10 seconds.</p>
<p><i>ups</i></p>
<p>View or change the settings on this UPS. The format for this option is upsname[@hostname[:port]]. The default hostname is &quot;localhost&quot;.</p> <h2>COMMON OPTIONS</h2>
<p><b>-h</b></p>
<p>Show the command-line help message.</p>
<p><b>-V</b></p>
<p>Show NUT version banner. More details may be available if you also export NUT_DEBUG_LEVEL=1 or greater verbosity level.</p>
<p><b>-W</b> <i>secs</i></p>
<p>Set the timeout for initial network connections (by default they are indefinitely non-blocking, or until the system interrupts the attempt). Overrides the optional NUT_DEFAULT_CONNECT_TIMEOUT environment variable.</p> <h2>UNATTENDED MODE</h2>
<p>If you run this program inside a shell script or similar to set variables, you will need to specify all of the information on the command line. This means using -s VAR=VALUE, -u and -p. Otherwise it will put up a prompt and your program will hang.</p>
<p>This is not necessary when displaying the list, as the username and password are not required for read-only mode.</p>
<p>Moreover, if you run this program inside a shell script or similar, you should only consider using output from stdout, not stderr.</p> <h2>DIAGNOSTICS</h2>
<p><b>upsrw</b> can’t set variables on your UPS unless you provide a valid username and password. If you get &quot;access denied&quot; errors, make sure that your <b>upsd.users</b>(5) has an entry for you, and that the username you are using has permissions to SET variables.</p>
<p><b>upsrw</b> without <i>-w</i> would somewhat confusingly show &quot;OK&quot; meaning just that the data server connection was established, and the server did not immediately reject the request due to e.g. unknown driver variable name. If you care to know the actual results, do use the -w (-t NUM) option(s) to wait for them.</p> <h2>VALUE FORMAT</h2>
<p>When using <b>upsrw</b> to modify a numeric float value, that values must be given using decimal (base 10) english-based representation, so using a dot, in non-scientific notation. So hexadecimal, exponents, and comma for thousands separator are forbidden.</p>
<p>For example: &quot;1200.20&quot; is valid, while &quot;1,200.20&quot; and &quot;1200,20&quot; are invalid.</p> <h2>HISTORY</h2>
<p>This program used to be called upsct2, which was ambiguous and confusing.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8), <b><a href="/docs/linux/man/8-upscmd/">upscmd</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
