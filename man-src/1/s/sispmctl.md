---

title: "sispmctl(1)"
name: "sispmctl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sispmctl/"
description: "sispmctl – manage EnerGenie and Gembird USB controlled power strips"
---

<p>sispmctl – manage EnerGenie and Gembird USB controlled power strips</p>
 <h2>SYNOPSIS</h2>
<p>sispmctl -s</p><p>sispmctl [ -q ] [ -n ] [ -d 0... ] [ -D ... ] -b &lt;on|off&gt;</p><p>sispmctl [ -q ] [ -n ] [ -d 0... ] [ -D ... ] &lt; -o | -f | -t | -g | -m &gt; &lt;1..4|all&gt;</p><p>sispmctl [ -q ] [ -n ] [ -d 0... ] [ -D ... ] &lt; -a | -A &gt; &lt;1..4|all&gt; [ --Aat '...' ] [ --Aafter ... ] [ --Ado &lt;on|off&gt; ] ... [ --Aloop ... ]</p><p>sispmctl [ -d 0... ] [ -D ... ] [ -i &lt;ip&gt;] [ -p &lt;#port&gt; ] [ -u &lt;path&gt; ] -l</p><h2>DESCRIPTION</h2>
<p><b>sispmctl</b> is a tool to switch the outlets of USB controlled powerstrips. Supported models include:</p>
<dl> 
<dt>EnerGenie</dt> 
<dd>EG-PM, EG-PMS, EG-PM2, EG-PMS2</dd> 
<dt>Gembird Silver Shield</dt> 
<dd>MSIS-PM, SIS-PM, SIS-PMS</dd>
</dl>
<p>The tool requires the libusb 0.1 userspace USB programming library.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>print usage information</dd> 
<dt>-s</dt> 
<dd>scan for supported GEMBIRD devices</dd> 
<dt>-l</dt> 
<dd>daemonize and start listening as a simple http webserver (default port: 2638)</dd> 
<dt>-L</dt> 
<dd>start listening as a simple http webserver without daemonizing</dd> 
<dt>-p</dt> 
<dd>IP network port (default: 2638) for listener. A web-user and password can be defined in /etc/sispmctl/password.</dd> 
<dt>-u</dt> 
<dd>give the directory path where pages lie, that are served (default: /usr/local/share/doc/sispmctl/skin. The Web path component is completely ignored for security reasons.</dd> 
<dt>-b</dt> 
<dd>switch the buzzer on and off</dd> 
<dt>-o</dt> 
<dd>switch the given outlet(s) to &quot;ON&quot;</dd> 
<dt>-f</dt> 
<dd>switch the given outlet(s) to &quot;OFF&quot;</dd> 
<dt>-t</dt> 
<dd>toggle the state of the given outlet(s)</dd> 
<dt>-g</dt> 
<dd>show the status of the given outlet(s)</dd> 
<dt>-m</dt> 
<dd>get power supply status for the given outlet(s)</dd> 
<dt>-d</dt> 
<dd>Use not the first but the given device in the sequence of detected devices, starting with &quot;0&quot; for the first device (see scan option)</dd> 
<dt>-D</dt> 
<dd>Same as -d, but choose by serial number (see scan option)</dd> 
<dt>-U</dt> 
<dd>Same as -d, but choose by USB Bus:Device the device is connected to (e.g. 001:003)</dd> 
<dt>-n</dt> 
<dd>do not print &quot;ON&quot; and &quot;OFF&quot;, but &quot;1&quot; and &quot;0&quot; instead</dd> 
<dt>-q</dt> 
<dd>do neither print explanations nor disclaimers except it is requested</dd> 
<dt>-a</dt> 
<dd>get schedule for given outlet</dd> 
<dt>-A</dt> 
<dd>set schedule for given outlet <br/> --Aat date - sets an event time as a date '%Y-%m-%d %H:%M' in the current local time zone (not considering day light saving time switches) <br/> --Aafter N - sets an event time as N minutes after the previous one <br/> --Ado &lt;on|off&gt; - sets the current event's action <br/> --Aloop N - loops to 1st event's action after N minutes</dd> 
<dt>-v</dt> 
<dd>print version &amp; copyright  </dd>
</dl> <h2>WEB INTERFACE</h2>
<p>The sispmctl program provides a web interface when started with the <i>-l</i> option. No additional http server is needed. Each selected usb device is blocked by sispmctl while running.</p>
<p>After installation, the first of two web-interfaces is selected. The default location of the HTML files is /usr/local/share/doc/sispmctl/skin which is a symbolic link to /usr/local/shared/doc/sispmctl/httpd/skin1.</p>
<p>The HTTP capabilities of sispmctl are limited. Technically speaking, only the first line of each HTTP request is parsed. The terminating path component, i.e. file name, is looked up in the repository directory. If present the file is parsed and in absence of control sequences sent as is. The files must include the HTTP header portion.</p>
<p>Control sequences start and end with double dollar `$$'.</p>
<p>To display the version of the software use <i>$$version()$$</i>. Other control sequences consist of a command portion separated by a question mark `?' from alternative outputs which are separated by the first colon `:'. The command portion is a token followed by an embraced number that references the outlet, e.g. <i>$$<a href="/docs/linux/man/1-command/">command</a>(1)?positive:negative$$</i> while command is one of <b>status</b>, <b>toggle</b>, <b>on</b> or <b>off</b>. It is advisable to avoid the on/off/toggle commands in pages that may be reloaded. Best is to redirect to other pages that only include status requests.</p>
 <h2>SCHEDULING</h2>
<p>The sispmctl allows to define schedules. Schedules can be used to turn given outlets of the device &quot;ON&quot; or &quot;OFF&quot; at or after a given time. Schedules can also be set to loop after a given number of minutes.</p>
<p>To show the schedule for a given outlet use the option <i>-a</i> and specify the wanted outlet(s). The option <i>-A</i> plus any of the options <i>--Aat</i> , <i>--Aafter</i> , <i>--Ado</i> and <i>--Aloop</i> will create a new schedule for the given output. If only <i>-A</i> plus an outlet is called, the schedule for the outlet will be deleted.</p>

 <h2>EXAMPLES</h2>
<p>Switch off the first outlet of the first SiS-PM and the third outlet of the second SiS-PM:</p>
<p><b>sispmctl -f 1 -d 1 -f 3</b></p>
<p>Print the status of the forth outlet as zero or one:</p>
<p><b>sispmctl -nqg 4</b></p>
<p>Set a schedule so outlet 2 on the first device gets turned &quot;ON&quot; on the given date and time:</p>
<p><b>sispmctl -A 2 --Aat '2011-07-27 20:45' --Ado on</b></p>
<p>Set a schedule so outlet 3 on the second device gets turned &quot;ON&quot; after 2 minutes and &quot;OFF&quot; after another 10 minutes. The schedule will loop after 1 hour:</p>
<p><b>sispmctl -d 1 -A 3 --Aafter 2 --Ado on --Aafter 10 --Ado off</b> <b>--Aloop 60</b></p>
<p>Run sispmctl on the second device as a web server:</p>
<p><b>sispmctl -d 1 -l</b></p>
<p>You can connect to it from the same machine by pointing to http://localhost:2638 with your web browser.</p>
<p>Run sispmctl as a web server on the interface with address 192.168.1.42, port 4242 using skin2:</p>
<p><b>sispmctl -i 192.168.1.42 -p 4242</b> <b>-u /usr/local/share/doc/sispmctl/httpd/skin2/ -l</b></p>
 <h2>BUGS</h2>
<p>For bug reports and feature requests please refer to <i>https://sourceforge.net/projects/sispmctl/support</i>.</p>
<p>Your contribution to this software this is highly appreciated. The easiest approach is a pull request for the Git repository located at <i>https://sourceforge.net/p/sispmctl/git/ci/master/tree/</i>.</p>
 <h2>AUTHOR</h2>
<p>First version by Mondrian Nuessle, web integration and man page by Andreas Neuper, scheduling by Olivier Matheret, further contributors see Git log.</p>
