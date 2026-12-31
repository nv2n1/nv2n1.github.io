---

title: "opensc-explorer(1)"
name: "opensc-explorer"
section: "1"
letter: "o"
url: "/docs/linux/man/1-opensc-explorer/"
description: "opensc-explorer – generic interactive utility for accessing smart card and similar security token functions"
---

<p>opensc-explorer – generic interactive utility for accessing smart card and similar security token functions</p> <h2>SYNOPSIS</h2>
<pre><code>opensc-explorer [OPTIONS] [SCRIPT]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>opensc-explorer</b> utility can be used to perform miscellaneous operations such as exploring the contents of or sending arbitrary APDU commands to a smart card or similar security token.</p>
<p>If a <i>SCRIPT</i> is given, <b>opensc-explorer</b> runs in non-interactive mode, reading the commands from <i>SCRIPT</i>, one command per line. If no script is given, <b>opensc-explorer</b> runs in interactive mode, reading commands from standard input.</p> <h2>OPTIONS</h2>
<p>The following are the command-line options for <b>opensc-explorer</b>. There are additional interactive commands available once it is running.</p>
<p><b>--card-driver</b> <i>driver</i>, <b>-c</b> <i>driver</i></p>
<p>Use the given card driver. The default is to auto-detect the correct card driver. The literal value ? lists all available card drivers and terminates <b>opensc-explorer</b>.</p>
<p><b>--mf</b> <i>path</i>, <b>-m</b> <i>path</i></p>
<p>Select the file referenced by the given path on startup. The default is the path to the standard master file, 3F00. If <i>path</i> is empty (e.g. <b>opensc-explorer --mf &quot;&quot;</b>), then no file is explicitly selected.</p>
<p><b>--reader</b> <i>arg</i>, <b>-r</b> <i>arg</i></p>
<p>Number of the reader to use. By default, the first reader with a present card is used. If <i>arg</i> is an ATR, the reader with a matching card will be chosen.</p>
<p><b>--verbose</b>, <b>-v</b></p>
<p>Cause <b>opensc-explorer</b> to be more verbose. Specify this flag several times to enable debug output in the opensc library.</p>
<p><b>--wait</b>, <b>-w</b></p>
<p>Wait for a card to be inserted.</p> <h2>COMMANDS</h2>
<p><b>opensc-explorer</b> supports commands with arguments at its interactive prompt or in script files passed via the command line parameter <i>SCRIPT</i>.</p>
<p>Similar to a command shell like e.g. bash, each input line is split into white-space separated words. Of these words, the first one is used as the command, while the remaining ones are treated as arguments to that command.</p>
<p>The following commands are supported:</p>
<p><b>#</b> ...</p>
<p>Treat line as a comment. Ignore anything until the end of the line introduced by #.</p>
<p><b>apdu</b> <i>data</i>...</p>
<p>Send a custom APDU command to the card. <i>data</i> is a series of sequences of hexadecimal values and strings enclosed in double quotes (&quot;...&quot;).</p>
<p><b>asn1</b> <i>file-id</i> [<i>rec-no</i>] [<i>offs</i>]</p>
<p>Parse and print the ASN.1 encoded content of the working EF specified by <i>file-id</i>. If the optional parameter <i>rec-no</i> is given and the file is a record-oriented EF, parse and print only the record indicated by this parameter. If the optional parameter <i>offs</i> is given, start parsing and printing the file or record at the offset indicated by the value given. If this parameter is not given, the default offset is 0.</p>
<p><b>cat</b> [<i>file-id</i> | sfi:<i>short-id</i>] [<i>rec-no</i>]</p>
<p>Print the contents of the working EF specified by <i>file-id</i> or the short file id <i>short-id</i>. If the optional second parameter <i>rec-no</i> is given, only print the record indicated by this parameter. If no argument is given, print the the contents of the currently selected EF.</p>
<p><b>cd</b> {.. | <i>file-id</i> | aid:<i>DF-name</i>}</p>
<p>Change to another DF specified by the argument passed. If the argument given is .., then move up one level in the file system hierarchy. If it is a <i>file-id</i>, which must be a DF directly beneath the current DF, then change to that DF. If it is an application identifier given as aid:<i>DF-name</i>, then jump to the MF of the application denoted by <i>DF-name</i>.</p>
<p><b>change</b> CHV<i>pin-ref</i> [[<i>old-pin</i>] <i>new-pin</i>]</p>
<p>Change the PIN specified by <i>pin-ref</i> from the value given by <i>old-pin</i> and change its value to <i>new-pin</i>.</p><p><i>old-pin</i> and <i>new-pin</i> can be sequences of hexadecimal values, strings enclosed in double quotes (&quot;...&quot;), empty (&quot;&quot;), or absent. If absent, the values are read from the card reader's pin pad.</p>
<p>Examples:</p>
<p>change CHV2 00:00:00:00:00:00 &quot;foobar&quot;</p>
<p>Change PIN CHV2 to the new value foobar, giving the old value 00:00:00:00:00:00.</p>
<p>change CHV2 &quot;foobar&quot;</p>
<p>Set PIN CHV2 to the new value foobar.</p>
<p>change CHV2</p>
<p>Change PIN CHV2 using the card reader's pinpad.</p>
 <p><b>create</b> <i>file-id</i> <i>size</i></p>
<p>Create a new EF. <i>file-id</i> specifies the numeric id, and <i>size</i> the size of the EF to create.</p>
<p><b>debug</b> [<i>level</i>]</p>
<p>Set OpenSC debug level to <i>level</i>.</p><p>If <i>level</i> is omitted, show the current debug level.</p> <p><b>delete</b> <i>file-id</i></p>
<p>Remove the EF or DF specified by <i>file-id</i>.</p>
<p><b>do_get</b> <i>hex-tag</i> [<i>output</i>]</p>
<p>Copy the contents of the card's data object (DO) specified by <i>hex-tag</i> to the local host computer's file named <i>output</i>.</p><p>If <i>output</i> is not given, the contents of <i>hex-tag</i> will be displayed as hex-dump.</p> <p><b>do_put</b> <i>hex-tag</i> <i>data</i></p>
<p>Change the contents of the card's data object (DO) specified by <i>hex-tag</i> to <i>data</i>.</p><p><i>data</i> is either a sequence of hexadecimal values or a string enclosed in double quotes (&quot;...&quot;).</p> <p><b>echo</b> <i>string</i>...</p>
<p>Print the <i>string</i>s given.</p>
<p><b>erase</b></p>
<p>Erase the card, if the card supports it.</p>
<p><b>get</b> <i>file-id</i> [<i>output</i>]</p>
<p>Copy an EF to a local file. The local file is specified by <i>output</i> while the card file is specified by <i>file-id</i>.</p><p>If <i>output</i> is omitted, the name of the output file will be derived from the full card path to <i>file-id</i>.</p> <p><b>get_record</b> <i>file-id</i> <i>rec-no</i> [<i>output</i>]</p>
<p>Copy a record of a record-oriented EF to a local file. The local file is specified by <i>output</i> while the card file and the record are specified by <i>file-id</i> and <i>rec-no</i>,</p><p>If <i>output</i> is omitted, the name of the output file will be derived from the full card path to <i>file-id</i>. and the <i>rec-no</i>.</p> <p><b>help</b> [<i>pattern</i>]</p>
<p>Display the list of available commands, their options and parameters together with a short help text. If <i>pattern</i> is given, the commands shown are limited to those matching <i>pattern</i>.</p>
<p><b>info</b> [<i>file-id</i>]</p>
<p>Display attributes of a file specified by <i>file-id</i>. If <i>file-id</i> is not supplied, the attributes of the current file are displayed.</p>
<p><b>ls</b> [<i>pattern</i>...]</p>
<p>List files in the current DF. If no <i>pattern</i> is given, then all files are listed. If one or more <i>pattern</i>s are given, only files matching at least one <i>pattern</i> are listed.</p>
<p><b>find</b> [<i>start-id</i> [<i>end-id</i>]]</p>
<p>Find all files in the current DF. Files are found by selecting all file identifiers in the range from <i>start-fid</i> to <i>end-fid</i>.</p><p>If not given, the default value for <i>start-fid</i> is 0000, while the default for <i>end-fid</i> is FFFF.</p> <p><b>find_tags</b> [<i>start-tag</i> [<i>end-tag</i>]]</p>
<p>Find all tags of data objects in the current context. Tags are found by using GET DATA in the range from from <i>start-tag</i> to <i>end-tag</i>.</p><p>If not given, the default value for <i>start-tag</i> is 0000, while the default for <i>end-tag</i> is FFFF.</p> <p><b>mkdir</b> <i>file-id</i> <i>size</i></p>
<p>Create a DF. <i>file-id</i> specifies the numeric id, and <i>size</i> the size of the DF to create.</p>
<p><b>pin_info</b> <i>key-type</i><i>key-id</i></p>
<p>Get information on a PIN or key from the card, where <i>key-type</i> can be one of CHV, KEY, AUT or PRO. <i>key-id</i> is a number representing the key or PIN reference.</p>
<p><b>put</b> <i>file-id</i> <i>input</i></p>
<p>Copy a local file to the card. The local file is specified by <i>input</i> while the card file is specified by <i>file-id</i>.</p>
<p><b>quit</b></p>
<p>Exit the program.</p>
<p><b>random</b> <i>count</i> [<i>output-file</i>]</p>
<p>Generate <i>count</i> bytes of random data. If <i>output-file</i> is given, write the data to the host computer's file denoted by it, otherwise show the data as hex dump.</p>
<p><b>rm</b> <i>file-id</i></p>
<p>Remove the EF or DF specified by <i>file-id</i>.</p>
<p><b>unblock</b> CHV<i>pin-ref</i> [<i>puk</i> [<i>new-pin</i>]]</p>
<p>Unblock the PIN denoted by <i>pin-ref</i> using the PUK <i>puk</i>, and potentially change its value to <i>new-pin</i>.</p><p><i>puk</i> and <i>new-pin</i> can be sequences of hexadecimal values, strings enclosed in double quotes (&quot;...&quot;), empty (&quot;&quot;), or absent. If absent, the values are read from the card reader's pin pad.</p>
<p>Examples:</p>
<p>unblock CHV2 00:00:00:00:00:00 &quot;foobar&quot;</p>
<p>Unblock PIN CHV2 using PUK 00:00:00:00:00:00 and set it to the new value foobar.</p>
<p>unblock CHV2 00:00:00:00:00:00 &quot;&quot;</p>
<p>Unblock PIN CHV2 using PUK 00:00:00:00:00:00 keeping the old value.</p>
<p>unblock CHV2 &quot;&quot; &quot;foobar&quot;</p>
<p>Set new value of PIN CHV2 to foobar.</p>
<p>unblock CHV2 00:00:00:00:00:00</p>
<p>Unblock PIN CHV2 using PUK 00:00:00:00:00:00. The new PIN value is prompted by pinpad.</p>
<p>unblock CHV2 &quot;&quot;</p>
<p>Set PIN CHV2. The new PIN value is prompted by pinpad.</p>
<p>unblock CHV2</p>
<p>Unblock PIN CHV2. The unblock code and new PIN value are prompted by pinpad.</p>
 <p><b>update_binary</b> <i>file-id</i> <i>offs</i> <i>data</i></p>
<p>Binary update of the file specified by <i>file-id</i> with the literal data <i>data</i> starting from offset specified by <i>offs</i>.</p><p><i>data</i> can be supplied as a sequence of hexadecimal values or as a string enclosed in double quotes (&quot;...&quot;).</p> <p><b>update_record</b> <i>file-id</i> <i>rec-nr</i> <i>rec-offs</i> <i>data</i></p>
<p>Update record specified by <i>rec-nr</i> of the file specified by <i>file-id</i> with the literal data <i>data</i> starting from offset specified by <i>rec-offs</i>.</p><p><i>data</i> can be supplied as a sequence of hexadecimal values or as a string enclosed in double quotes (&quot;...&quot;).</p> <p><b>verify</b> <i>key-type</i><i>key-id</i> [<i>key</i>]</p>
<p>Present a PIN or key to the card, where <i>key-type</i> can be one of CHV, KEY, AUT or PRO. <i>key-id</i> is a number representing the key or PIN reference. <i>key</i> is the key or PIN to be verified, formatted as a colon-separated sequence of hexadecimal values or a string enclosed in double quotes (&quot;...&quot;).</p><p>If <i>key</i> is omitted, the exact action depends on the card reader's features: if the card readers supports PIN input via a pin pad, then the PIN will be verified using the card reader's pin pad. If the card reader does not support PIN input, then the PIN will be asked interactively.</p>
<p>Examples:</p>
<p>verify CHV2 31:32:33:34:00:00:00:00</p>
<p>Verify CHV2 using the hex value 31:32:33:34:00:00:00:00</p>
<p>verify CHV1 &quot;secret&quot;</p>
<p>Verify CHV1 using the string value secret.</p>
<p>verify KEY2</p>
<p>Verify KEY2, get the value from the card reader's pin pad.</p>
 <p><b>sm</b> {open | close}</p>
<p>Call the card's open or close Secure Messaging handler.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-opensc-tool/">opensc-tool</a></b>(1)</p> <h2>AUTHORS</h2>
<p><b>opensc-explorer</b> was written by Juha Yrjölä &lt;juha.yrjola@iki.fi&gt;.</p>
