---
title: "apcsmart(8)"
name: "apcsmart"
section: "8"
letter: "a"
url: "/docs/linux/man/8-apcsmart/"
description: "apcsmart – Driver for American Power Conversion Smart Protocol UPS equipment"
---

<p>apcsmart – Driver for American Power Conversion Smart Protocol UPS equipment</p> <h2>SYNOPSIS</h2>
<p>apcsmart -h</p><p>apcsmart -a UPS_NAME [-x option=value ...]</p><p>Note</p><p>This man page only documents the hardware-specific features of the apcsmart driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>The apcsmart driver should recognize (or at the very least, work with) the majority of Smart-UPS models — which includes Smart-UPS, Matrix-UPS and Back-UPS lineups, among few other ones.</p>
<p>Currently, we can roughly divide APC hardware into four groups (note that the division isn’t strict by any means, and the borders between those are pretty fuzzy):</p>
<p>[very] &quot;old&quot; models</p>
<p>These models usually have old APC logo, white color and <i>no</i> programmable EEPROM; you won’t find them listed anywhere on APC’s site either. The support for those will be usually based on driver’s compatibility tables, or if the model (firmware) is not listed in those — the driver will try to follow the very basic subset of features, while still trying to remain useful. Despite &quot;smart&quot; tagname, they often tend to behave in pretty dumb way (see the section below about shutdown behaviour).</p><p><b>Example models:</b></p>

<p>•Smart-UPS 2000I</p>

<p>•Smart-UPS 900I</p> <p>&quot;new&quot; models</p>
<p>These models usually come from late 1990s / pre-2009 times. They are often referred to as &quot;3rd. gen&quot;. For the most part, they have programmable EEPROM, report supported commands and capabilities, and should work just fine with the apcsmart driver.</p>
<p>&quot;microlink&quot; models</p>
<p>WARNING: these are not <i>natively</i> supported by <b>apcsmart</b> (or as of this writing by <b>apcupsd</b>, for that matter, if you’re wondering). Around 2007, APC (now APC Schneider) decided to go back to its proprietary roots, and all the new models (SMT, SMX, SURTD) use completely different protocol and cables. If you purchased a new APC UPS — that uses cable with RJ45 on the one end, and DB-9 on the other — then you have such model. Your only option to support it through <b>NUT</b> is to purchase a &quot;legacy communications card&quot; — part #AP9620 (google <i>AP9620</i> for more details). Or if that’s not an option, rely on official software.</p><p><b>UPDATE:</b>. Later releases of <b>apcupsd</b> claimed support for new APC protocols, so it is worth checking if <b>apcupsd</b> software would work with your device, and <b>apcupsd-ups</b> NUT driver would handle it as part of NUT-managed ecosystem.</p> <p>Microsol models</p>
<p>Several Microsol serial models sold in Brazil have been rebranded as APC Back-UPS, and the model numbers tend to start with &quot;BZ&quot;. If you have one of these &quot;Nobreaks&quot;, they will not work with the <b>apcsmart</b> driver — please see the <b><a href="/docs/linux/man/8-solis/">solis</a></b>(8) driver instead.</p><p><b>Example models:</b></p>

<p>•Back-UPS BZ1200-BR</p>

<p>•Back-UPS BZ2200BI-BR</p> <p>Another thing to remember is that Smart protocol is not USB protocol. If you have UPS with both USB and serial ports, then depending on how you connect it, you will need either apcsmart or usbhid-ups driver.</p> <h2>CABLING</h2>
<p>This driver expects to see a 940-0024C cable or a clone by default. You can switch to the 940-0095B dual-mode cable support with the <i>cable=</i> definition described below.</p>
<p>If your 940-xx24X cable is broken or missing, use this diagram to build a clone:</p>
<p>https://www.networkupstools.org/cables.html#_940_0024c_clone</p>

<p><br/>
<b>Note</b></p><p>The &quot;xx&quot; is either &quot;00&quot; for a short cable, or the number of feet of a longer cable. The &quot;X&quot; is a letter representing the minor revision of the physical cable and its connectors (&quot;C&quot; and &quot;E&quot; are commonly found revisions). All minor revisions should use the same pin-outs and wiring.</p>
 <p>You can specify alternate cable in <b>ups.conf</b>(5):</p>
 <pre>*cable*=940-0095B</pre> <p>Alternatively, you can also provide it on the command line using:</p>
 <pre>-x *cable*=940-0095B</pre> <h2>TTY MODES</h2>
<p>By default the driver works in canonical mode, but it proved to be a problem in Windows systems. Furthermore there’s a possibility of some obscure serial cards or serial-USB converters that could cause problems as well. You can use <i>ttymode=</i> option to force non-canonical discipline in <b>ups.conf</b>(5):</p>
 <pre>*ttymode*=raw</pre> <p>Alternatively, you can also provide it on the command line using:</p>
 <pre>-x *ttymode*=raw</pre> 
<p><br/>
<b>Note</b></p><p>Any other value will make the driver work in the canonical mode.</p>
 <h2>EXPLANATION OF SHUTDOWN METHODS SUPPORTED BY APC UPSES</h2>
<p>APC hardware supports a lot of shutdown methods, that themselves can differ in behaviour quite a bit, depending on the model.</p>
<p><b>S</b> (soft hibernate)</p>
<p>This is most basic command present in probably all APC models. It will hibernate the UPS, and subsequently wake it up when the mains supply returns. <b>The command doesn’t work if the UPS is running on mains.</b></p><p>&quot;old&quot; models:</p>
<p>The behaviour here is unfortunately pretty primitive - when the power returns, the UPS just wakes up. No grace periods, no min. battery charge condition, etc. This is probably not what you want.</p>
<p>&quot;new&quot; models:</p>
<p>The behaviour here is as expected — the power is cut off after the EEPROM defined grace period. The UPS will wake up when the power returns, after the EEPROM defined delay AND if the EEPROM defined min. battery charge level is met. The delay is counted from the power’s return.</p> <p><b>CS</b> (aka &quot;force OB hack&quot;)</p>
<p>This is a trick to make UPS power down even if it’s running on mains. Immediately before issuing <b>S</b>, &quot;simulate power failure&quot; is issued. The remaining behaviour is as in <b>S</b> case.</p><p>There’s a delay between &quot;simulate power failure&quot; and <b>S</b> — by default set to 3.5s. You can control it through <b>cshdelay</b> option (allowed values are from 0 to 9.9).</p>
<p>The name came from APC CS models, where such trick was used to power down UPSes in consistent fashion using only <b>S</b>. It’s better to use <b>@nnn</b> command if your UPS supports it (and is not too old, see below).</p> <p><b>@nnn</b> (hard hibernate)</p>
<p>This is basic command used to hibernate UPS regardless if it’s running on batteries or on mains. The option takes 3 digits argument which can be used to specify additional wake-up delay (in 6 minute units).</p><p>&quot;old&quot; models:</p>
<p>The behaviour is — unfortunately — similarly primitive to <b>S</b>. The UPS unconditionally wakes up after nnn*6 minutes: <b>it doesn’t care if the power returned !</b></p>
<p><br/>
<b>Note</b>
<br/>
If <i>nnn = 000</i>, then UPS will do precisely nothing. On those models you should better specify <i>nnn &gt; 0</i>, if you can estimate the kind of power problems that might be happening in your environment.</p>
<p>Another thing to consider with &quot;old&quot; models — you might lose the connection with the UPS, until it wakes up (with <b>S</b>, the serial connection is kept alive).</p>
<p>&quot;new&quot; models:</p>
<p>All the usual variables defined in EEPROM are respected (see <b>S</b>). Additionally, if <i>nnn &gt; 0</i>, the nnn*6 minutes are added to EEPROM defined delay. UPS will not power up if it’s running on batteries, contrary to what &quot;old&quot; models used to do — the combined delay is counted from the moment of power return.</p>
<p>Supposedly there exist models that take 2 digits instead of 3. Just in case, NUT also supports such variation. You have to provide exactly 2 digits to trigger it (<b>awd</b> option, or argument to one of the supported instant commands).</p> <p><b>K</b> (delayed poweroff)</p>
<p>This is permanent poweroff — the UPS will not wake up automatically. On newer units, it will respect applicable EEPROM variables.</p>
<p><b>Z</b> (instant poweroff)</p>
<p>This is also permanent poweroff — the UPS will not wake up automatically. The poweroff is executed immediately.</p> <h2>SHUTDOWN CONTROL BY NUT</h2>
<p>There are three options used to control the shutdown behaviour.</p>
<p><b>sdtype</b>=[0-5]</p>
<p>This option takes a single digit (0-5) as an argument. See below for details.</p>
<p><b>advorder</b>=no|[0-4]+</p>
<p>This option takes string of digits as an argument. Methods listed are tried in turn until one of them succeeds. Note that the meaning of digits is different from <b>sdtype</b>. See below for details.</p>
<p><b>awd</b>=[0-9]{1,3}</p>
<p>This option lets you specify additional wake-up delay used by <b>@</b>. If you provide exactly 2 digits, the driver will try 2 digits variation (see previous section for more info). Otherwise standard 3 digits variation is used. <b>Note: the time unit is 6 minutes !</b></p>
<p>Keep in mind that <b>sdtype</b> and <b>advorder</b> are mutually exclusive. If <b>advorder</b> is provided, <b>sdtype</b> is ignored. If <b>advorder</b> is set to <i>no</i>, <b>sdtype</b> is used instead.</p>
<p>If nothing is provided, <b>NUT</b> will assume <b>sdtype</b>=0 — which is generally fine for anything not too ancient or not too quirky.</p> <h3>SDTYPE</h3>
<p>The values permitted are from 0 to 5. Only one can be specified. Anything else will cause apcsmart to exit.</p>
<p>0</p>
<p>issue soft hibernate (<b>S</b>) if the UPS is running on batteries, otherwise issue hard hibernate (<b>@</b>)</p>
<p>1</p>
<p>issue soft hibernate (<b>S</b>) (if on batteries), and if it fails (or on mains) — try hard hibernate (<b>@</b>)</p>
<p>2</p>
<p>issue instant poweroff (<b>Z</b>)</p>
<p>3</p>
<p>issue delayed poweroff (<b>K</b>)</p>
<p>4</p>
<p>issue &quot;force OB hack&quot; (<b>CS</b>)</p>
<p>5</p>
<p>issue hard hibernate (<b>@</b>)</p>

<p><br/>
<b>Note</b></p><p>Hard hibernate’s additional wake-up delay can be provided by <b>awd</b>.</p>
 <h3>ADVORDER</h3>
<p>The argument is either a word <i>no</i>, or a string of 1..5 digits in [0..4] range. Each digit maps to the one of shutdown methods supported by APC UPSes. Methods listed in this way are tried in order, until one of them succeeds.</p>
<p>If <b>advorder</b> is undefined or set to <i>no</i>, <b>sdtype</b> is used instead.</p>
<p>The mapping is as follows:</p>
<table> <tr> <td style="vertical-align: top;">0</td> <td style="vertical-align: top;">soft hibernate (<b>S</b>)</td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;">hard hibernate (<b>@</b>)</td> </tr> <tr> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">delayed poweroff (<b>K</b>)</td> </tr> <tr> <td style="vertical-align: top;">3</td> <td style="vertical-align: top;">instant poweroff (<b>Z</b>)</td> </tr> <tr> <td style="vertical-align: top;">4</td> <td style="vertical-align: top;">&quot;force OB hack&quot; (<b>CS</b>)</td> </tr>
</table>

<p><br/>
<b>Note</b></p><p>Hard hibernate’s additional wake-up delay can be provided by <b>awd</b>.</p>
 <h2>IGNORING LB STATE</h2>
<p>APC units — even if they report LB mode — will not go into shutdown automatically. This gives us even more control with reference to &quot;when to actually shutdown PSU&quot;. Since version 2.6.2, NUT supports <b>ignorelb</b> option in driver’s section of <b>ups.conf</b>(5). When such option is in effect, the core driver will ignore LB state as reported by specific driver and start shutdown basing the decision <i>only</i> on two conditions:</p>
 <pre>battery.charge &lt; battery.charge.low</pre> <p><b>OR</b></p>
 <pre>battery.runtime &lt; battery.runtime.low</pre> <p>Of course — if any of the variables are not available, the appropriate condition is not checked. If you want to explicitly disable one of the conditions, simply override the right hand variable causing the condition to always evaluate to false (you can even provide negative numbers).</p>
<p>APC UPSes don’t have battery.charge.low — you will have to define it if you want to use such condition (prefix the variable with override. or default.).</p>
<p>&quot;New&quot; units have battery.runtime.low, but depending on battery quality, firmware version, calibration and UPS load — this variable can be underestimated quite a bit — especially right after going into OB state. This in turn can cause LB to be asserted, which under normal conditions will cause <b>NUT</b> to initiate the shutdown. You might want to disable this condition entirely, when relying on <b>ignorelb</b> option (this was actually the main motivation behind introduction of such feature).</p>
<p>Simple example:</p>
 <pre>[apc]
    ignorelb
    override.battery.charge.low = 15
    override.battery.runtime.low = -1</pre> <p>This would cause apcsmart to go into shutdown <i>only</i> if detected battery charge &lt; 15%. Runtime condition is always false in this example.</p>
<p>You could ask — why bother? Well, the reason is already hinted above. APC units can be very picky about the batteries, and their firmware can underestimate the remaining runtime (especially right after going into OB state). <b>ignorelb</b> option and <b>override.*</b> let you remain in control of the UPS, not UPS in control of you.</p>
<p>Furthermore, this allows to specify conditions similarly to how it’s done in apcupsd daemon, so it should be welcome by people used to that software.</p> <h2>SUPPORTED INSTANT COMMANDS</h2>
<p>The apcsmart driver exposes following instant commands:</p>
<p>shutdown.return</p>
<p>executes soft hibernate</p>
<p>shutdown.return cs</p>
<p>executes &quot;force OB hack&quot;</p>
<p>shutdown.return at:&lt;nbr&gt;</p>
<p>executes &quot;hard hibernate&quot; with &lt;nbr&gt;*6 minutes additional wake-up delay (&lt;nbr&gt; format is the same as of <b>awd</b> option)</p>
<p>shutdown.stayoff</p>
<p>executes &quot;delayed poweroff&quot;</p>
<p>load.off</p>
<p>executes &quot;instant poweroff&quot;</p>
<p>All the above commands must be issued 2nd time to have any effect (no less than 3 seconds, and no more than 15 seconds after the initial call). Those commands are mostly useful for manual testing, when your machine is not powered by the UPS you’re testing.</p>
<p>Other supported commands:</p>

<p>•load.on</p>

<p>•test.panel.start</p>

<p>•test.failure.start</p>

<p>•test.battery.start</p>

<p>•test.battery.stop</p>

<p>•bypass.start</p>

<p>•bypass.stop</p>

<p>•calibrate.start</p>

<p>•calibrate.stop</p> <h2>PREVIOUS DRIVER VERSION</h2>
<p>Previous driver is still available as <b>apcsmart-old</b>, should there be any need to use earlier version (bugs, incompatibilities with new functionality, etc.). In due time, <b>apcsmart-old</b> will be phased out completely, but this won’t happen until the new version gets solid exposure with no pending issues.</p> <h2>BUGS</h2>
<p>Some older APC UPS models return bogus data in the status register during a front panel test. This is usually detected and discarded, but some other unexpected values have occasionally slipped through.</p>
<p>APC UPS models with both USB and serial ports require a power cycle when switching from USB communication to serial, and perhaps vice versa.</p> <h2>AUTHORS AND HISTORY</h2>
<p>Nigel Metheringham &lt;Nigel.Metheringham@Intechnology.co.uk&gt; (drawing heavily on the original apcsmart driver by Russell Kroll) wrote a driver called newapc for a time, which was renamed in the 1.5 series.</p>
<p>In 2.6.2 that driver was renamed finally to apcsmart-old, being superseded by this updated version with new features which currently holds the apcsmart name, and is maintained by Michal Soltys &lt;soltys@ziu.info&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8), <b>ups.conf</b>(5), <b><a href="/docs/linux/man/8-usbhid-ups/">usbhid-ups</a></b>(8), <b><a href="/docs/linux/man/8-solis/">solis</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
