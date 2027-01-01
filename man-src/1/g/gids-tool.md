---
title: "gids-tool(1)"
name: "gids-tool"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gids-tool/"
description: "gids-tool – smart card utility for GIDS cards"
---

<p>gids-tool – smart card utility for GIDS cards</p> <h2>SYNOPSIS</h2>
<pre><code>gids-tool [OPTIONS]</code></pre><h2></h2>
<p>The <b>gids-tool</b> utility can be used from the command line to perform miscellaneous smart card operations on a GIDS smart card.</p> <h2>OPTIONS</h2>
<p><b>-X</b>, <b>--initialize</b></p>
<p>Initialize token.</p>
<p><b>--admin-key</b> <i>argument</i></p>
<p>Define the administrator key</p>
<p><b>--pin</b> <i>pin</i></p>
<p>This option can be used to specify the PIN value on the command line. If the value is set to env:<i>VARIABLE</i>, the value of the specified environment variable is used. By default, the code is prompted on the command line if needed.</p><p>Note that on most operation systems, any user can display the command line of any process on the system using utilities such as <b><a href="/docs/linux/man/1-ps/">ps</a>(1)</b>. Therefore, you should prefer passing the codes via an environment variable on an unsecured system.</p> <p><b>--serial-number</b> <i>argument</i></p>
<p>Define serial number.</p>
<p><b>-U</b>, <b>--unblock</b></p>
<p>Unblock the user PIN after an administrator authentication.</p>
<p><b>-C</b>, <b>--change-admin-key</b></p>
<p>Change the administrator key.</p>
<p><b>--new-admin-key</b> <i>argument</i></p>
<p>Define the new administrator key.</p>
<p><b>--reader</b> <i>argument</i>, <b>-r</b> <i>argument</i></p>
<p>Number of the reader to use. By default, the first reader with a present card is used. If <i>argument</i> is an ATR, the reader with a matching card will be chosen.</p>
<p><b>-w</b>, <b>--wait</b></p>
<p>Wait for a card to be inserted.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Verbose operation. Use several times to enable debug output.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-opensc-tool/">opensc-tool</a></b>(1)</p> <h2>AUTHORS</h2>
<p><b>gids-tool</b> was written by Vincent Le Toux &lt;vincent.letoux@mysmartlogon.com&gt;.</p>
