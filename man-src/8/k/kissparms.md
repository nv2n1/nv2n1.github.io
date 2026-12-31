---
title: "kissparms(8)"
name: "kissparms"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kissparms/"
description: "kissparms – Configure KISS TNCs."
---

<p>kissparms – Configure KISS TNCs.</p> <h2>SYNOPSIS</h2>
<pre><code>kissparms [-c crc-type] -p &lt;port&gt; [-f y|n] [-h hw] [-l txtail] [-r pers] [-s slot] [-t txd] [-e feclevel] [-v] [-x] [-X raw]</code></pre><h2>DESCRIPTION</h2>
<p><b>Kissparms</b> is used to dynamically configure KISS TNCs that have been setup for AX.25 use by <b>kissattach.</b> This program uses the packet interface to allow it to communicate with the KISS TNC without interrupting the AX.25 data stream. Therefore the KISS parameters may be set at any time during the operation of the AX.25 port.</p>
<p>A full description of the KISS protocol can be found in the ARRL 6th Computer Networking Conference papers pp 38-43. While use of the Tx Tail value is now deprecated, it has been included to satisfy the requirements of users of old TNC firmware.</p>
<p>Although this utility was originally designed for controlling KISS TNCs connected to a serial port, it is used by a number of other Linux packet radio devices such as the Z8530 SCC driver for controlling their parameters in exactly the same manner. Therefore <b>kissparms</b> functionality extends to more than KISS TNCs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c crc-type</b></dt> 
<dd>Sets the crc-type to use. For e.g. kernel mkiss: 0 = auto, 1 = none, 2 = flexnet, 3 = smack</dd> 
<dt><b>-p port</b></dt> 
<dd>Sets the port that is being configured.</dd> 
<dt><b>-f y|n</b></dt> 
<dd>This sets the TNC into either full duplex ``y'', or half duplex ``n'' mode.</dd> 
<dt><b>-h hardware</b></dt> 
<dd>This is used to set hardware specific parameters.</dd> 
<dt><b>-e FEC error correction level</b></dt> 
<dd>Sets the FEC error correction level in a DSP card based modem (KISS parameter 8). Larger correction level means better noise resistance, but slower throughput on a good connection. This is an experimental feature found in a QPSK modem for the Motorola DSP56001 based DSP4 and EVM cards only.</dd> 
<dt><b>-l txtail</b></dt> 
<dd>Sets the TX Tail time in milliseconds. Note that the command to the TNC only operates in steps of ten milliseconds, so only use values like 10, 20 etc.</dd> 
<dt><b>-r persist</b></dt> 
<dd>Sets the persist value. This parameter is scaled to the range 0 to 255.</dd> 
<dt><b>-s slottime</b></dt> 
<dd>Sets the slottime in milliseconds. Note that the command to the TNC only operates in steps of ten milliseconds, so only use values like 10, 20 etc.</dd> 
<dt><b>-t txdelay</b></dt> 
<dd>Sets the TX Delay in milliseconds. Note that the command to the TNC only operates in steps of ten milliseconds, so only use values like 10, 20 etc.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the version.</dd> 
<dt><b>-x</b></dt> 
<dd>Takes the TNC out of KISS mode back into ``normal'' mode. This command is manufacturer specific but works in many cases. This option overrides all options except the port number.</dd> 
<dt><b>-X</b><i>raw</i></dt> 
<dd>Sends the specified raw value to the kiss driver.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-axports/">axports</a></b>(5), <b><a href="/docs/linux/man/8-kissattach/">kissattach</a></b>(8).</p> <h2>AUTHOR</h2>
<p>Jonathan Naylor G4KLX &lt;g4klx@g4klx.demon.co.uk&gt;</p>
