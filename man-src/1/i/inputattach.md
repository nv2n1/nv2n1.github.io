---

title: "inputattach(1)"
name: "inputattach"
section: "1"
letter: "i"
url: "/docs/linux/man/1-inputattach/"
description: "inputattach – attach a serial line to an input-layer device"
---

<p>inputattach – attach a serial line to an input-layer device</p> <h2>SYNOPSIS</h2>
<pre><code>inputattach [--daemon] [--always] [--noinit] [--baud baud&gt;] &lt;mode&gt; &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>inputattach</b> attaches a serial line to an input-layer device via a line discipline.</p>
<p>At least one of the available modes must be specified on the command line; if the modes can be probed, up to four can be specified, and they will be tried in sequence until one matches the device.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--daemon</b></dt> 
<dd>Forks into the background.</dd> 
<dt><b>--always</b></dt> 
<dd>Ignore initialization failures when attaching the device.</dd> 
<dt><b>--noinit</b></dt> 
<dd>Skip device initialization.</dd> 
<dt><b>--baud</b></dt> 
<dd>Specify the baud rate to use. (This is only necessary if the default rate is incorrect.)</dd>
</dl> <h3>Modes</h3>
<dl> 
<dt><b>-bare</b>, <b>--microsoft</b></dt> 
<dd>2-button Microsoft mouse.</dd> 
<dt><b>-dump</b>, <b>--dump</b></dt> 
<dd>Just enable device.</dd> 
<dt><b>-eeti</b>, <b>--eetiegalax</b></dt> 
<dd>EETI eGalaxTouch.</dd> 
<dt><b>-elo</b>, <b>--elotouch</b></dt> 
<dd>ELO touchscreen, 10-byte mode.</dd> 
<dt><b>-elo3b</b>, <b>--elo261-280</b></dt> 
<dd>ELO Touchscreen, 3-byte mode.</dd> 
<dt><b>-elo4b</b>, <b>--elo271-140</b></dt> 
<dd>ELO touchscreen, 4-byte mode.</dd> 
<dt><b>-elo6b</b>, <b>--elo4002</b></dt> 
<dd>ELO touchscreen, 6-byte mode.</dd> 
<dt><b>-ep</b>, <b>--easypen</b></dt> 
<dd>Genius EasyPen 3x4 tablet.</dd> 
<dt><b>-fjt</b>, <b>--fujitsu</b></dt> 
<dd>Fujitsu serial touchscreen.</dd> 
<dt><b>-fsia6b</b>, <b>--fsia6b</b></dt> 
<dd>FS-iA6B RC Receiver.</dd> 
<dt><b>-ham</b>, <b>--hampshire</b></dt> 
<dd>Hampshire touchscreen.</dd> 
<dt><b>-ifor</b>, <b>--iforce</b></dt> 
<dd>I-Force joystick or wheel.</dd> 
<dt><b>-ipaq</b>, <b>--h3600ts</b></dt> 
<dd>Ipaq h3600 touchscreen.</dd> 
<dt><b>-ipaqkbd</b>, <b>--stowawaykbd</b></dt> 
<dd>Stowaway keyboard.</dd> 
<dt><b>-lk</b>, <b>--lkkbd</b></dt> 
<dd>DEC LK201 / LK401 keyboards.</dd> 
<dt><b>-mag</b>, <b>--magellan</b></dt> 
<dd>Magellan / SpaceMouse.</dd> 
<dt><b>-mman</b>, <b>--mouseman</b></dt> 
<dd>3-button Logitech / Genius mouse.</dd> 
<dt><b>-mman4</b>, <b>--mouseman4</b></dt> 
<dd>4-button Logitech / Genius mouse.</dd> 
<dt><b>-mmw</b>, <b>--mmwheel</b></dt> 
<dd>Logitech mouse with 4-5 buttons or a wheel.</dd> 
<dt><b>-ms</b>, <b>--mshack</b></dt> 
<dd>3-button mouse in Microsoft mode.</dd> 
<dt><b>-ms3</b>, <b>--intellimouse</b></dt> 
<dd>Microsoft IntelliMouse.</dd> 
<dt><b>-msc</b>, <b>--mousesystems</b></dt> 
<dd>3-button Mouse Systems mouse.</dd> 
<dt><b>-mtouch</b>, <b>--mtouch</b></dt> 
<dd>MicroTouch (3M) touchscreen.</dd> 
<dt><b>-newt</b>, <b>--newtonkbd</b></dt> 
<dd>Newton keyboard.</dd> 
<dt><b>-orb</b>, <b>--spaceorb</b></dt> 
<dd>SpaceOrb 360 / SpaceBall Avenger.</dd> 
<dt><b>-pm3k</b>, <b>--penmount3000</b></dt> 
<dd>PenMount 3000 touchscreen.</dd> 
<dt><b>-pm6k</b>, <b>--penmount6000</b></dt> 
<dd>PenMount 6000 touchscreen.</dd> 
<dt><b>-pm9k</b>, <b>--penmount9000</b></dt> 
<dd>PenMount 9000 touchscreen.</dd> 
<dt><b>-pmm1</b>, <b>--penmount6250</b></dt> 
<dd>PenMount 6250 touchscreen.</dd> 
<dt><b>-ps2m</b>, <b>--ps2mult</b></dt> 
<dd>PS/2 serial multiplexer.</dd> 
<dt><b>-ps2ser</b>, <b>--ps2serkbd</b></dt> 
<dd>PS/2 via serial keyboard.</dd> 
<dt><b>-pulse8-cec</b>, <b>--pulse8-cec</b></dt> 
<dd>Pulse Eight HDMI CEC dongle.</dd> 
<dt><b>-rainshadow-cec</b>, <b>--rainshadow-cec</b></dt> 
<dd>RainShadow Tech HDMI CEC dongle.</dd> 
<dt><b>-sbl</b>, <b>--spaceball</b></dt> 
<dd>SpaceBall 2003 / 3003 / 4000 FLX.</dd> 
<dt><b>-skb</b>, <b>--sunkbd</b></dt> 
<dd>Sun Type 4 and Type 5 keyboards.</dd> 
<dt><b>-sting</b>, <b>--stinger</b></dt> 
<dd>Gravis Stinger.</dd> 
<dt><b>-sun</b>, <b>--sunmouse</b></dt> 
<dd>3-button Sun mouse.</dd> 
<dt><b>-t213</b>, <b>--touchit213</b></dt> 
<dd>Sahara Touch-iT213 Tablet PC.</dd> 
<dt><b>-taos</b>, <b>--taos-evm</b></dt> 
<dd>TAOS evaluation module.</dd> 
<dt><b>-tr</b>, <b>--touchright</b></dt> 
<dd>Touchright serial touchscreen.</dd> 
<dt><b>-tsc</b>, <b>--tsc</b></dt> 
<dd>TSC-10/25/40 serial touchscreen.</dd> 
<dt><b>-tw</b>, <b>--touchwin</b></dt> 
<dd>Touchwindow serial touchscreen.</dd> 
<dt><b>-twid</b>, <b>--twiddler</b></dt> 
<dd>Handykey Twiddler chording keyboard.</dd> 
<dt><b>-twidjoy</b>, <b>--twiddler-joy</b></dt> 
<dd>Handykey Twiddler used as a joystick.</dd> 
<dt><b>-vs</b>, <b>--vsxxx-aa</b></dt> 
<dd>DEC VSXXX-AA / VSXXX-GA mouse and VSXXX-A tablet.</dd> 
<dt><b>-w8001</b>, <b>--w8001</b></dt> 
<dd>Wacom W8001 pen and/or touch devices. The default baud rate, 38400bps, allows for touch-only or pen and touch devices; for pen-only devices, &quot;<b>--baud 19200</b>&quot; must be specified.</dd> 
<dt><b>-wacom_iv</b>, <b>--wacom_iv</b></dt> 
<dd>Wacom protocol IV tablet.</dd> 
<dt><b>-war</b>, <b>--warrior</b></dt> 
<dd>WingMan Warrior.</dd> 
<dt><b>-zhen</b>, <b>--zhen-hua</b></dt> 
<dd>Zhen Hua 5-byte protocol.</dd>
</dl> <h2>AUTHORS</h2>
<p><b>inputattach</b> was written by Vojtech Pavlik and Arndt Schoenewald, and improved by many others; see the linuxconsole tools documentation for details.</p>
<p>This manual page was written by Stephen Kitt &lt;steve@sk2.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
