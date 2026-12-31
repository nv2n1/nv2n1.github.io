---

title: "ykinfo(1)"
name: "ykinfo"
section: "1"
letter: "y"
url: "/docs/linux/man/1-ykinfo/"
description: "ykinfo – Get basic information from a YubiKey"
---

<p>ykinfo – Get basic information from a YubiKey</p> <h2>SYNOPSIS</h2>
<pre><code>ykinfo [-s] [-m] [-nkey] [-H] [-v] [-t] [-p] [-1] [-2] [-q] [-a] [-c] [-V] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>Get basic information from a YubiKey. Can get serial number, version and current touch level. Can get all parameters at once or one at a time. If <i>-q</i> is given only the relevant string from the YubiKey is written to screen.</p> <h2>OPTIONS</h2>
<p><b>-s</b></p>
<p>get the serial number and output it.</p>
<p><b>-m</b></p>
<p>get the serial number and output it as modhex.</p>
<p><b>-nkey</b></p>
<p>read from the nth key found.</p>
<p><b>-H</b></p>
<p>get the serial number and output it as hex.</p>
<p><b>-v</b></p>
<p>get the version and output it.</p>
<p><b>-t</b></p>
<p>get the touch level and output it.</p>
<p><b>-p</b></p>
<p>get the programming sequence and output it.</p>
<p><b>-1</b></p>
<p>get the status of slot 1, 1 for programmed and 0 for empty.</p>
<p><b>-2</b></p>
<p>get the status of slot 2, 1 for programmed and 0 for empty.</p>
<p><b>-a</b></p>
<p>get all the information above.</p>
<p><b>-c</b></p>
<p>get YubiKey capability information.</p>
<p><b>-q</b></p>
<p>modifier, only show the relevant data from the YubiKey, no extra information.</p>
<p><b>-V</b></p>
<p>print tool version and exit</p> <h2>EXAMPLE</h2>
<p>Output information from a YubiKey:</p>
 <pre>$ ykinfo -s -m -H -v -t -p
serial: 1077254
serial_hex: 107006
serial_modhex: bcicch
version: 2.2.3
touch_level: 1793
programming_sequence: 1
$</pre> <h2>BUGS</h2>
<p>Report ykinfo bugs in the issue tracker https://github.com/Yubico/yubikey-personalization/issues</p> <h2>SEE ALSO</h2>
<p>The ykpersonalize home page https://developers.yubico.com/yubikey-personalization/</p>
<p>YubiKeys can be obtained from Yubico http://www.yubico.com/</p>
