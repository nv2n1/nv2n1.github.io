---
title: "openpgp-tool(1)"
name: "openpgp-tool"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openpgp-tool/"
description: "openpgp-tool – utility for accessing visible data OpenPGP smart cards and compatible tokens"
---

<p>openpgp-tool – utility for accessing visible data OpenPGP smart cards and compatible tokens</p> <h2>SYNOPSIS</h2>
<pre><code>openpgp-tool [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>openpgp-tool</b> utility is used for accessing data from the OpenPGP v1.1 and v2.0 smart cards and compatible tokens like e.g. GPF CryptoStick v1.x, which might not be present in PKCS#15 objects but available in custom files on the card. The data can be printed on screen or used by other programs via environment variables.</p> <h2>OPTIONS</h2>
<p><b>--card-info</b>, <b>-C</b></p>
<p>Show card information.</p>
<p><b>--del-key</b> <i>arg</i></p>
<p>Delete key indicated by <i>arg</i>. <i>arg</i> can be 1, 2, 3, or all.</p>
<p><b>--do</b> <i>arg</i>, <b>-d</b> <i>arg</i></p>
<p>Dump private data object (DO) indicated by <i>arg</i>. <i>arg</i> can be in the form <i>x</i>, 10<i>x</i>, or 010<i>x</i> to access DO 010<i>x</i>, where <i>x</i> is 1, 2, 3, or 4.</p>
<p><b>--erase</b>, <b>-E</b></p>
<p>Erase (i.e. reset) the card.</p>
<p><b>--exec</b> <i>prog</i>, <b>-x</b> <i>prog</i></p>
<p>Execute the given program with data in environment variables.</p>
<p><b>--gen-key</b> <i>arg</i>, <b>-G</b> <i>arg</i></p>
<p>Generate key with the ID given as <i>arg</i>. <i>arg</i> can be one of 1, 2, or 3.</p>
<p><b>--help</b>, <b>-h</b></p>
<p>Print help message on screen.</p>
<p><b>--key-info</b>, <b>-K</b></p>
<p>Show information of keys on the card.</p>
<p><b>--key-type</b> <i>keytype</i>, <b>-t</b> <i>keytype</i></p>
<p>Specify the type of the key to be generated. Supported values for <i>keytype</i> are rsa for RSA with 2048 bits, rsa<i>LENGTH</i> for RSA with a bit length of <i>LENGTH</i>. If not given, it defaults to rsa2048.</p>
<p><b>--pin</b> <i>pin</i></p>
<p>This option can be used to specify the PIN value on the command line. If the value is set to env:<i>VARIABLE</i>, the value of the specified environment variable is used. By default, the code is prompted on the command line if needed.</p><p>Note that on most operation systems, any user can display the command line of any process on the system using utilities such as <b><a href="/docs/linux/man/1-ps/">ps</a>(1)</b>. Therefore, you should prefer passing the codes via an environment variable on an unsecured system.</p> <p><b>--pretty</b></p>
<p>Print values in pretty format.</p>
<p><b>--raw</b></p>
<p>Print values in raw format, as they are stored on the card.</p>
<p><b>--reader</b> <i>arg</i>, <b>-r</b> <i>arg</i></p>
<p>Number of the reader to use. By default, the first reader with a present card is used. If <i>arg</i> is an ATR, the reader with a matching card will be chosen.</p>
<p><b>--user-info</b>, <b>-U</b></p>
<p>Show card holder information.</p>
<p><b>--verify</b> <i>pintype</i></p>
<p>Verify PIN (CHV1, CHV2 or CHV3).</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Print the version of the utility and exit.</p>
<p><b>--verbose</b>, <b>-v</b></p>
<p>Verbose operation. Use several times to enable debug output.</p>
<p><b>--wait</b>, <b>-w</b></p>
<p>Wait for a card to be inserted.</p> <h2>AUTHORS</h2>
<p><b>openpgp-tool</b> utility was written by Peter Marschall &lt;peter@adpm.de&gt;.</p>
