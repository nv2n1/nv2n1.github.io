---

title: "westcos-tool(1)"
name: "westcos-tool"
section: "1"
letter: "w"
url: "/docs/linux/man/1-westcos-tool/"
description: "westcos-tool – utility for manipulating data structures on westcos smart cards"
---

<p>westcos-tool – utility for manipulating data structures on westcos smart cards</p> <h2>SYNOPSIS</h2>
<pre><code>westcos-tool [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>westcos-tool</b> utility is used to manipulate the westcos data structures on 2 Ko smart cards / tokens. Users can create PINs, keys and certificates stored on the card / token. User PIN authentication is performed for those operations that require it.</p> <h2>OPTIONS</h2>
<p><b>--change-pin</b>, <b>-n</b></p>
<p>Changes a PIN stored on the card. User authentication is required for this operation.</p>
<p><b>--certificate</b> <i>file</i>, <b>-t</b> <i>file</i></p>
<p>Write certificate file <i>file</i> in PEM format to the card. User authentication is required for this operation.</p>
<p><b>--finalize</b>, <b>-f</b></p>
<p>Finalize the card. Once finalized the default key is invalidated, so PIN and PUK cannot be changed anymore without user authentication.</p><p>Warning, un-finalized cards are insecure because the PIN can be changed without user authentication (knowledge of default key is enough).</p> <p><b>--generate-key</b>, <b>-g</b></p>
<p>Generate a private key on the card. The card must not have been finalized and a PIN must be installed (i.e. the file for the PIN must have been created, see option <b>-i</b>). By default the key length is 2048 bits. User authentication is required for this operation.</p>
<p><b>--help</b>, <b>-h</b></p>
<p>Print help message on screen.</p>
<p><b>--install-pin</b>, <b>-i</b></p>
<p>Install PIN file in on the card. You must provide a PIN value with <b>-x</b>.</p>
<p><b>--key-length</b> <i>length</i>, <b>-l</b> <i>length</i></p>
<p>Change the length of private key. Use with <b>-g</b>.</p>
<p><b>--overwrite-key</b>, <b>-o</b></p>
<p>Overwrite the key if there is already a key on the card.</p>
<p><b>--pin-value</b> <i>pin</i>, <b>-x</b> <i>pin</i> <b>--puk-value</b> <i>puk</i>, <b>-y</b> <i>puk</i></p>
<p>These options can be used to specify the PIN/PUK values on the command line. If the value is set to env:<i>VARIABLE</i>, the value of the specified environment variable is used. By default, the code is prompted on the command line if needed.</p><p>Note that on most operation systems, any user can display the command line of any process on the system using utilities such as <b><a href="/docs/linux/man/1-ps/">ps</a>(1)</b>. Therefore, you should prefer passing the codes via an environment variable on an unsecured system.</p> <p><b>--read-file</b> <i>filename</i>, <b>-j</b> <i>filename</i></p>
<p>Read the file <i>filename</i> from the card. The file is written on disk with name <i>filename</i>. User authentication is required for this operation.</p>
<p><b>--reader</b> <i>arg</i>, <b>-r</b> <i>arg</i></p>
<p>Number of the reader to use. By default, the first reader with a present card is used. If <i>arg</i> is an ATR, the reader with a matching card will be chosen.</p>
<p><b>--unblock-pin</b>, <b>-u</b></p>
<p>Unblocks a PIN stored on the card. Knowledge of the PIN Unblock Key (PUK) is required for this operation.</p>
<p><b>--verbose</b> <b>-v</b></p>
<p>Causes <b>westcos-tool</b> to be more verbose. Specify this flag several times to enable debug output in the OpenSC library.</p>
<p><b>--wait</b>, <b>-w</b></p>
<p>Wait for a card to be inserted.</p>
<p><b>--write-file</b> <i>filename</i>, <b>-k</b> <i>filename</i></p>
<p>Put the file with name <i>filename</i> from disk to card. On the card the file is written in <i>filename</i>. User authentication is required for this operation.</p> <h2>AUTHORS</h2>
<p><b>westcos-tool</b> was written by Francois Leblanc &lt;francois.leblanc@cev-sa.com&gt;.</p>
