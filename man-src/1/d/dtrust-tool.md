---
title: "dtrust-tool(1)"
name: "dtrust-tool"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dtrust-tool/"
description: "dtrust-tool – displays information about D-Trust signature cards and remove the transport protection"
---

<p>dtrust-tool – displays information about D-Trust signature cards and remove the transport protection</p> <h2>SYNOPSIS</h2>
<pre><code>dtrust-tool [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dtrust-tool</b> utility is used to display information about D-Trust signature cards and to remove the initial transport protection.</p> <h2>OPTIONS</h2>
<p><b>--reader</b> <i>arg</i>, <b>-r</b> <i>arg</i></p>
<p>Number of the reader to use. By default, the first reader with a present card is used. If <i>arg</i> is an ATR, the reader with a matching card will be chosen.</p>
<p><b>--wait</b>, <b>-w</b></p>
<p>Causes <b>dtrust-tool</b> to wait for the token to be inserted into reader.</p>
<p><b>--verify-can</b>,</p>
<p>D-Trust Card 5 comes with a Card Access Number (CAN) printed onto the card. The purpose of this number is to establish a secure communication channel between the card and the card reader. In normal operation <b>dtrust-tool</b> automatically prompts for the CAN when necessary. Under certain circumstances dtrust-tool cannot decide whether the CAN is necessary.</p>
<p>•You may call dtrust-tool with just this option to force a CAN verification, which saves the CAN into the cache if it proved right. Once the CAN was saved into the cache, You do not need to enter the CAN of this card again.</p>

<p>•In case you entered a transport PIN wrong two times, the transport PIN is suspended. You need this parameter together with <b>--unlock-transport-protection</b> to resume the suspended transport PIN for a last attempt. Failing to enter the transport PIN successfully blocks the transport PIN. You then need to unblock the transport PIN with <b>--unblock-pin</b>.</p> <p><b>--enter-can</b>,</p>
<p>There are several ways to provide a CAN. See the dtrust section in the opensc.conf manpage for details. With this parameter <b>dtrust-tool</b> will prompt interactively for a CAN, bypassing all other sources. This is useful if you:</p>
<p>•enter the CAN for the first time and want it to be saved in the CAN cache</p>

<p>•want to bypass the pin pad of card reader. Bypassing the pin pad will save the CAN into the cache as well.</p>
<p>Once the CAN is cached, you do not need this parameter anymore.</p> <p><b>--pin-status</b>, <b>-s</b></p>
<p>Show the status of the various PINs. The Card Holder PIN is used for advanced signatures and decryption. It is only defined for signature cards, but not for sealing cards. The signature PIN is used for qualified signatures. It can only be used if it is unlocked by presenting the Transport PIN. Once the Transport PIN is used, it cannot be used anymore. The PUK is used to unlock PIN which had beend entered incorrectly several times.</p>
<p><b>--check-transport-protection</b>, <b>-c</b></p>
<p>In the delivery state the card is locked by a so called transport protection. This option allows to check if the transport protection is still in force. The Signature PIN can only be used if the transport protection is removed.</p><p>Initially the transport protection should be intact. If you receive a new card and the transport protection was already broken, don't use that card and contact the producer for further advice.</p>
<p>If you removed the transport protection, it is normal that <b>dtrust-tool</b> reports the transport protection as broken. This is the normal operation state. It does not mean your card is broken.</p> <p><b>--unlock-transport-protection</b>, <b>-u</b></p>
<p>This command removes the transport protection. It first queries the Transport PIN and then the new value of the Signature PIN twice.</p>
<p><b>--change-pin</b>,</p>
<p>Change the specified PIN. The following PINs can be changed:</p>
<p>•For D-Trust Card 4: PIN.CH, PIN.QES, PUK.CH</p>

<p>•For D-Trust Card 5: PIN.QES, PIN.AUT, PUK.CH</p>
<p>It is not recommended to change the PUK.</p>
<p>To change a PIN, you first have to enter the old PIN and then the new PIN value two times.</p> <p><b>--change-verify</b>,</p>
<p>This option specifies the PIN to verify for changing the PIN specified with the <b>--change-pin</b> command. The only useful application of this option is to reset the cardholder PIN (PIN.CH) of D-Trust 4.1 cards by providing the cardholder PUK (PUK.CH). In all other cases, a PIN may only changed by providing its current value.</p>
<p><b>--resume-pin</b>,</p>
<p>Resume a suspended PIN. This matters only for the PUK (PUK.CH) of D-Trust 5 cards. After two unsuccessful attempts to verify the PUK, the PUK is suspended. To resume the suspended PUK you first have to input the CAN and then the value of the suspended PUK. If you enter the wrong PUK again, the PUK is finally blocked and cannot be recovered.</p><p>To resume a suspended transport PIN use <b>--unlock-transport-protection</b> together with <b>--can</b>.</p> <p><b>--unblock-pin</b>,</p>
<p>Reset the retry counter of a PIN to its default value. To unblock a PIN, you first have to provide the PUK. The following PINs can be unblocked:</p>
<p>•For D-Trust Card 4: PIN.T, PIN.CH, PIN.QES</p>

<p>•For D-Trust Card 5: PIN.T, PIN.T.AUT, PIN.QES, PIN.AUT</p>
<p>It is impossible to unblock a blocked PUK.</p>
<p>Please keep in mind that the PUK may only be used a limited number of times (48 times for D-Trust Card 4 and 5).</p> <p><b>--help</b>, <b>-h</b></p>
<p>Print help message on screen.</p>
<p><b>--verbose</b>, <b>-v</b></p>
<p>Causes <b>dtrust-tool</b> to be more verbose. Specify this flag several times to enable debug output in the opensc library.</p> <h2>SEE ALSO</h2>
<p><b>opensc.conf</b>(5)</p> <h2>AUTHORS</h2>
<p><b>dtrust-tool</b> was written by Mario Haustein &lt;mario.haustein@hrz.tu-chemnitz.de&gt;.</p>
