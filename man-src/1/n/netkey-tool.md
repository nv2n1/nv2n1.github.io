---

title: "netkey-tool(1)"
name: "netkey-tool"
section: "1"
letter: "n"
url: "/docs/linux/man/1-netkey-tool/"
description: "netkey-tool – administrative utility for Netkey E4 cards"
---

<p>netkey-tool – administrative utility for Netkey E4 cards</p> <h2>SYNOPSIS</h2>
<pre><code>netkey-tool [OPTIONS] [COMMAND]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>netkey-tool</b> utility can be used from the command line to perform some smart card operations with NetKey E4 cards that cannot be done easily with other OpenSC-tools, such as changing local PINs, storing certificates into empty NetKey E4 cert-files or displaying the initial PUK-value.</p> <h2>OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p>
<p>Displays a short help message.</p>
<p><b>--pin</b> <i>pin</i>, <b>-p</b> <i>pin</i></p>
<p>Specifies the current value of the global PIN.</p>
<p><b>--puk</b> <i>pin</i>, <b>-u</b> <i>pin</i></p>
<p>Specifies the current value of the global PUK.</p>
<p><b>--pin0</b> <i>pin</i>, <b>-0</b> <i>pin</i></p>
<p>Specifies the current value of the local PIN0 (aka local PIN).</p>
<p><b>--pin1</b> <i>pin</i>, <b>-1</b> <i>pin</i></p>
<p>Specifies the current value of the local PIN1 (aka local PUK).</p>
<p><b>--reader</b> <i>arg</i>, <b>-r</b> <i>arg</i></p>
<p>Number of the reader to use. By default, the first reader with a present card is used. If <i>arg</i> is an ATR, the reader with a matching card will be chosen.</p>
<p><b>-v</b></p>
<p>Causes <b>netkey-tool</b> to be more verbose. This options may be specified multiple times to increase verbosity.</p> <h2>PIN FORMAT</h2>
<p>With the <b>-p</b>, <b>-u</b>, <b>-0</b> or the <b>-1</b> one of the cards pins may be specified. You may use plain ascii-strings (i.e. 123456) or a hex-string (i.e. 31:32:33:34:35:36). A hex-string must consist of exactly n 2-digit hexnumbers separated by n-1 colons. Otherwise it will be interpreted as an ascii string. For example :12:34: and 1:2:3:4 are both pins of length 7, while 12:34 and 01:02:03:04 are pins of length 2 and 4.</p> <h2>COMMANDS</h2>
<p>When used without any options or commands, <b>netkey-tool</b> will display information about the smart cards pins and certificates. This will not change your card in any aspect (assumed there are no bugs in <b>netkey-tool</b>). In particular the tries-left counters of the pins are investigated without doing actual pin-verifications.</p>
<p>If you specify the global PIN via the <b>--pin</b> option, <b>netkey-tool</b> will also display the initial value of the cards global PUK. If your global PUK was changed <b>netkey-tool</b> will still display its initial value. There's no way to recover a lost global PUK once it was changed. There's also no way to display the initial value of your global PUK without knowing the current value of your global PIN.</p>
<p>For most of the commands that <b>netkey-tool</b> can execute, you have to specify one pin. One notable exception is the <b>nullpin</b> command, but this command can only be executed once in the lifetime of a NetKey E4 card.</p>
<p><b>cert</b> <i>number</i> <i>filename</i></p>
<p>This command will read one of your cards certificates (as specified by <i>number</i>) and save this certificate into file <i>filename</i> in PEM-format. Certificates on a NetKey E4 card are readable without a pin, so you don't have to specify one.</p>
<p><b>cert</b> <i>filename</i> <i>number</i></p>
<p>This command will read the first PEM-encoded certificate from file <i>filename</i> and store this into your smart cards certificate file <i>number</i>. Some of your smart cards certificate files might be readonly, so this will not work with all values of <i>number</i>. If a certificate file is writable you must specify a pin in order to change it. If you try to use this command without specifying a pin, <b>netkey-tool</b> will tell you which one is needed.</p>
<p><b>change</b> {pin | puk | pin0 | pin1} <i>new-pin</i></p>
<p>This changes the value of the specified pin to the given new value. You must specify either the current value of the pin or another pin to be able to do this and if you don't specify a correct one, <b>netkey-tool</b> will tell you which one is needed.</p>
<p><b>nullpin</b> <i>initial-pin</i></p>
<p>This command can be executed only if the global PIN of your card is in nullpin-state. There's no way to return back to nullpin-state once you have changed your global PIN. You don't need a pin to execute the nullpin-command. After a successful nullpin-command <b>netkey-tool</b> will display your cards initial PUK-value.</p>
<p><b>unblock</b> {pin | pin0 | pin1}</p>
<p>This unblocks the specified pin. You must specify another pin to be able to do this and if you don't specify a correct one, <b>netkey-tool</b> will tell you which one is needed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-opensc-explorer/">opensc-explorer</a></b>(1)</p> <h2>AUTHORS</h2>
<p><b>netkey-tool</b> was written by Peter Koch &lt;pk_opensc@web.de&gt;.</p>
