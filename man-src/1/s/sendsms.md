---

title: "sendsms(1)"
name: "sendsms"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sendsms/"
description: "sendsms – command line tool to send SMSes using gnokii"
---

<p>sendsms – command line tool to send SMSes using gnokii</p> <h2>SYNOPSIS</h2>
<pre><code>sendsms [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>sendsms</b> allows you to send a SMS using gnokii not knowing the syntax of gnokii command. It is written using dialog and allows to send a text SMS choosing recipients from the phone address book or entering it manually.</p>
 <h3>OPTIONS</h3>
<p>Available options:</p>
<dl> 
<dt><b>[--debug|-D]</b></dt> 
<dd>May bother with more debugging messages. For debugging purpose.</dd> 
<dt><b>--simul[ate], -S</b></dt> 
<dd>Simulation mode. Doesn't really send SMS by phone. Only simulates. For debugging purpose.</dd> 
<dt><b>--forceSMread, -s</b></dt> 
<dd>Forces <b>sendsms</b> to read phonebook from SIM card, and to parse the generated file in order to update the numbers' list (useful only if required to pickup number from the phone's memory). See NOTE.</dd> 
<dt><b>--forceMEread, -m</b></dt> 
<dd>Forces <b>sendsms</b> to read phonebook from phone memory, and to parse the generated file in order to update the numbers' list (useful only if required to pickup number from the phone's memory). See NOTE.</dd> 
<dt><b>--skipgnokiicheck, -K</b></dt> 
<dd>Skip the test of the presence of binary 'gnokii'. (It must be somewhere in your $PATH). It allows you to try this script program, even if you don't have 'gnokii' already. ;)</dd> 
<dt><b>--smsset, --setsms</b></dt> 
<dd>Allows you to preset a SMS message from STDIN. (pipe or input redirection). This message will be proposed on the 'SMS message' field during the program input cycle.</dd> 
<dt><b>--help, -h, /h</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version, -V</b></dt> 
<dd>output version information and exit&quot;</dd> 
<dt>NOTE:</dt> 
<dd>If you require to pickup number from phone's memory (or from SIM card), for the first time, it anyway reads phonebook from your mobile phone. (It may take a while... please, be patient ;-)  </dd>
</dl> <h2>BUGS</h2>
<p>None reported.</p>

 <h2>AUTHOR</h2>
<p>Sendsms was written by Gabriele Zappi - Rimini &lt;gzappi@inwind.it&gt;.</p>
<p>This manual page was written by Pawel Kot.</p>
 <h2>COPYING</h2>
<p>This program is distributed under the GNU Public License.</p>
 <h2>SEE ALSO</h2>
<p>gnokii</p>
