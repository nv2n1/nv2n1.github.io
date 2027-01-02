---
title: "ibterm(1)"
name: "ibterm"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ibterm/"
description: "ibterm – Interactive GPIB terminal"
---

<p>ibterm – Interactive GPIB terminal</p> <h2>SYNOPSIS</h2>
<pre><code>ibterm {-d primary_address} [-m minor] [-s secondary_address] [-i eoi] [-e eos] [-r reos] [-b bin] [-x xeos] [-t timeout] [-p prompt] [-f history_file] [-N] [-X] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>An interactive terminal program for sending commands to a device over an IEEE-488 general purpose instrument bus and printing the responses.</p> <h2>OPTIONS</h2>
<p><b>-d</b> <i>address</i></p>
<p>Sets the device's primary address (pad). The <i>address</i> must be between <b>0</b> and <b>30</b>.</p>
<p><b>-m</b> <i>number</i></p>
<p>Specify the minor number of the device file this interface board will use. A <i>number</i> of <b>0</b> corresponds to /dev/gpib0, <b>1</b> is /dev/gpib1, etc. Defaults to <b>0</b>.</p>
<p><b>-s</b> <i>address</i></p>
<p>Sets the device's secondary address (sad). The <i>address</i> must be <b>0</b> (disabled) or between <b>96</b> and <b>126</b> (0x60 and 0x7e hexadecimal). Defaults to <b>0</b>.</p>
<p><b>-i</b> <i>0|1</i></p>
<p>Assert EIO with last byte sent. Defaults to <b>1</b> (true).</p>
<p><b>-e</b> <i>code</i></p>
<p>ASCII code of end-of-string (eos) character. The <i>code</i> must be between <b>0</b> and <b>255</b>. Defaults to <b>0</b> (no code).</p>
<p><b>-r</b> <i>0|1</i></p>
<p>Terminate read on eos character (reos) flag. Defaults to <b>0</b> (false).</p>
<p><b>-b</b> <i>0|1</i></p>
<p>Binary eos character match mode (bin) flag. Defaults to <b>0</b> (false).</p>
<p><b>-x</b> <i>0|1</i></p>
<p>Assert EOI when transmitting eos (xeos) flag. Defaults to <b>0</b> (false).</p>
<p><b>-t</b> <i>timeout</i></p>
<p>Sets the IO timeout for the device. The <i>timeout</i> must be a value from the below table. The default value is <b>10</b>, corresponding to 300 milliseconds.</p><table border="1" style="border-style: solid;"> <tr> <td><b></b><i>timeout</i></td> <td><b>Length</b></td> </tr> <tr> <td><b>0</b></td> <td>Never timeout</td> </tr> <tr> <td><b>1</b></td> <td>10 microseconds</td> </tr> <tr> <td><b>2</b></td> <td>30 microseconds</td> </tr> <tr> <td><b>3</b></td> <td>100 microseconds</td> </tr> <tr> <td><b>4</b></td> <td>300 microseconds</td> </tr> <tr> <td><b>5</b></td> <td>1 millisecond</td> </tr> <tr> <td><b>6</b></td> <td>3 milliseconds</td> </tr> <tr> <td><b>7</b></td> <td>10 milliseconds</td> </tr> <tr> <td><b>8</b></td> <td>30 milliseconds</td> </tr> <tr> <td><b>9</b></td> <td>100 milliseconds</td> </tr> <tr> <td><b>10</b></td> <td>300 milliseconds</td> </tr> <tr> <td><b>11</b></td> <td>1 second</td> </tr> <tr> <td><b>12</b></td> <td>3 seconds</td> </tr> <tr> <td><b>13</b></td> <td>10 seconds</td> </tr> <tr> <td><b>14</b></td> <td>30 seconds</td> </tr> <tr> <td><b>15</b></td> <td>100 seconds</td> </tr> <tr> <td><b>16</b></td> <td>300 seconds</td> </tr> <tr> <td><b>17</b></td> <td>1000 seconds</td> </tr>
</table>
 <p><b>-p</b> <i>string</i></p>
<p>Sets the prompt. Defaults to “ibterm&gt;”</p>
<p><b>-u</b> <i>string</i></p>
<p>Send Untalk/Unlisten after each read and write</p>
<p><b>-f</b> <i>file</i></p>
<p>Command history file. Defaults to “.ibterm_hist_&lt;<i>primary_address</i>&gt;”</p>
<p><b>-N</b></p>
<p>No automatic read on device, enter return at prompt to read.</p>
<p><b>-X</b></p>
<p>Force hexadecimal output.</p>
<p><b>-h</b></p>
<p>Print help and exit.</p> <h2>NOTES</h2>
<p>To quit the program enter the EOF character (Ctrl+D) at the prompt.</p>
<p>For interactivity, <i>timeout</i> should not be greater than <b>13</b> i.e. 10 secs.</p>
<p>A device read can always be triggered by hitting enter at the prompt. Interrupting the program while reading from the device may cause hangs.</p> <h3>Implementation details</h3>
<p>The program is implemented as follows:</p>
 <pre>loop:
	Print <i>prompt</i> to stdout
	Read a line of text from stdin
	Write the text (if any) to the device at <i>pad</i>
	If <b>-N</b> is not set, or no text was entered:
        Attempt to read response from the device
        If no response is received before <i>timeout</i>:
        go to loop
        else:
        print the response on stdout
	Go back to loop.</pre> <h2>SEE ALSO</h2>
<p>See the <b><a href="/docs/linux/man/3-readline/">readline</a></b>(3) man page for editing input and searching history.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
