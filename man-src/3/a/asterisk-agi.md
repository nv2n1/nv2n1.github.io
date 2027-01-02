---
title: "Asterisk::AGI(3)"
name: "asterisk-agi"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asterisk-agi/"
description: "Asterisk::AGI – Simple Asterisk Gateway Interface Class"
---

<p>Asterisk::AGI – Simple Asterisk Gateway Interface Class</p> <h2>SYNOPSIS</h2>
<pre><code>use Asterisk::AGI;
$AGI = new Asterisk::AGI;</code></pre><p># pull AGI variables into %input</p><pre><code>        %input = $AGI-&gt;ReadParse();</code></pre><p># say the number 1984</p><pre><code>        $AGI-&gt;say_number(1984);</code></pre><h2>DESCRIPTION</h2>
<p>This module should make it easier to write scripts that interact with the asterisk open source pbx via AGI (asterisk gateway interface)</p> <h2>MODULE COMMANDS</h2>
<dl> 
<dt>$AGI-&gt;setcallback($funcref)</dt> 
<dd>Set function to execute when call is hungup or function returns error. <p>Example: $AGI-&gt;setcallback(\&amp;examplecallback);</p> </dd>
</dl> <h2>AGI COMMANDS</h2>
<dl> 
<dt>$AGI-&gt;<b>answer()</b></dt> 
<dd>Executes AGI Command &quot;ANSWER&quot; <p>Answers channel if not already in answer state</p> <p>Example: $AGI-&gt;<b>answer()</b>;</p> <p>Returns: -1 on channel failure, or 0 if successful</p> </dd> 
<dt>$AGI-&gt;channel_status([$channel])</dt> 
<dd>Executes AGI Command &quot;CHANNEL STATUS $channel&quot; <p>Returns the status of the specified channel. If no channel name is given the returns the status of the current channel.</p> <p>Example: $AGI-&gt;<b>channel_status()</b>;</p> <p>Returns: -1 Channel hungup or error <br/> 0 Channel is down and available <br/> 1 Channel is down, but reserved <br/> 2 Channel is off hook <br/> 3 Digits (or equivalent) have been dialed <br/> 4 Line is ringing <br/> 5 Remote end is ringing <br/> 6 Line is up <br/> 7 Line is busy</p> </dd> 
<dt>$AGI-&gt;control_stream_file($filename, $digits [, $skipms [, $ffchar [, $rewchar [, $pausechar]]]])</dt> 
<dd>Executes AGI Command &quot;CONTROL STREAM FILE $filename $digits [$skipms [$ffchar [$rewchar [$pausechar]]]]&quot; <p>Send the given file, allowing playback to be controlled by the given digits, if any. Use double quotes for the digits if you wish none to be permitted. Remember, the file extension must not be included in the filename.</p> <p>Note: ffchar and rewchar default to * and # respectively.</p> <p>Example: $AGI-&gt;control_stream_file('status', 'authorized');</p> <p>Returns: -1 on error or hangup; <br/> 0 if playback completes without a digit being pressed; <br/> the ASCII numerical value of the digit of one was pressed.</p> </dd> 
<dt>$AGI-&gt;database_del($family, $key)</dt> 
<dd>Executes AGI Command &quot;DATABASE DEL $family $key&quot; <p>Removes database entry &lt;family&gt;/&lt;key&gt;</p> <p>Example: $AGI-&gt;database_del('test', 'status');</p> <p>Returns: 1 on success, 0 otherwise</p> </dd> 
<dt>$AGI-&gt;database_deltree($family, $key)</dt> 
<dd>Executes AGI Command &quot;DATABASE DELTREE $family $key&quot; <p>Deletes a family or specific keytree within a family in the Asterisk database</p> <p>Example: $AGI-&gt;database_deltree('test', 'status'); Example: $AGI-&gt;database_deltree('test');</p> <p>Returns: 1 on success, 0 otherwise</p> </dd> 
<dt>$AGI-&gt;database_get($family, $key)</dt> 
<dd>Executes AGI Command &quot;DATABASE GET $family $key&quot; <p>Example: $var = $AGI-&gt;database_get('test', 'status');</p> <p>Returns: The value of the variable, or undef if variable does not exist</p> </dd> 
<dt>$AGI-&gt;database_put($family, $key, $value)</dt> 
<dd>Executes AGI Command &quot;DATABASE PUT $family $key $value&quot; <p>Set/modifes database entry &lt;family&gt;/&lt;key&gt; to &lt;value&gt;</p> <p>Example: $AGI-&gt;database_put('test', 'status', 'authorized');</p> <p>Returns: 1 on success, 0 otherwise</p> </dd> 
<dt>$AGI-&gt;exec($app, $options)</dt> 
<dd>Executes AGI Command &quot;EXEC $app &quot;$options&quot;&quot; <p>The most powerful AGI command. Executes the given application passing the given options.</p> <p>Example: $AGI-&gt;exec('Dial', 'Zap/g2/8005551212');</p> <p>Returns: -2 on failure to find application, or whatever the given application returns</p> </dd> 
<dt>$AGI-&gt;get_data($filename, $timeout, $maxdigits)</dt> 
<dd>Executes AGI Command &quot;GET DATA $filename $timeout $maxdigits&quot; <p>Streams $filename and returns when $maxdigits have been received or when $timeout has been reached. Timeout is specified in ms</p> <p>Example: $AGI-&gt;get_data('demo-welcome', 15000, 5);</p> </dd> 
<dt>$AGI-&gt;get_full_variable($variable [, $channel])</dt> 
<dd>Executes AGI Command &quot;GET FULL VARIABLE $variablename $channel&quot; <p>Similar to get_variable, but additionally understands complex variable names and builtin variables. If $channel is not set, uses the current channel.</p> <p>Example: $AGI-&gt;get_full_variable('status', 'SIP/4382');</p> <p>Returns: The value of the variable, or undef if variable does not exist</p> </dd> 
<dt>$AGI-&gt;get_option($filename, $digits [, $timeout])</dt> 
<dd>Executes AGI Command &quot;GET OPTION $filename $digits $timeout&quot; <p>Behaves similar to STREAM FILE but used with a timeout option.</p> <p>Streams $filename and returns when $digits is pressed or when $timeout has been reached. Timeout is specified in ms. If $timeout is not specified, the command will only terminate on the $digits set. $filename can be an array of files or a single filename.</p> <p>Example: $AGI-&gt;get_option('demo-welcome', '#', 15000); $AGI-&gt;get_option(['demo-welcome', 'demo-echotest'], '#', 15000);</p> </dd> 
<dt>$AGI-&gt;get_variable($variable)</dt> 
<dd>Executes AGI Command &quot;GET VARIABLE $variablename&quot; <p>Gets the channel variable &lt;variablename&gt;</p> <p>Example: $AGI-&gt;get_variable('status');</p> <p>Returns: The value of the variable, or undef if variable does not exist</p> </dd> 
<dt>$AGI-&gt;hangup($channel)</dt> 
<dd>Executes AGI Command &quot;HANGUP $channel&quot; <p>Hangs up the passed $channel, or the current channel if $channel is not passed. It is left to the AGI script to exit properly, otherwise you could end up with zombies.</p> <p>Example: $AGI-&gt;<b>hangup()</b>;</p> <p>Returns: Always returns 1</p> </dd> 
<dt>$AGI-&gt;<b>noop()</b></dt> 
<dd>Executes AGI Command &quot;NOOP&quot; <p>Does absolutely nothing except pop up a log message. <br/> Useful for outputting debugging information to the Asterisk console.</p> <p>Example: $AGI-&gt;noop(&quot;Test Message&quot;);</p> <p>Returns: -1 on hangup or error, 0 otherwise</p> </dd> 
<dt>$AGI-&gt;receive_char($timeout)</dt> 
<dd>Executes AGI Command &quot;RECEIVE CHAR $timeout&quot; <p>Receives a character of text on a channel. Specify timeout to be the maximum time to wait for input in milliseconds, or 0 for infinite. Most channels do not support the reception of text.</p> <p>Example: $AGI-&gt;receive_char(3000);</p> <p>Returns: Returns the decimal value of the character if one is received, or 0 if the channel does not support text reception. Returns -1 only on error/hangup.</p> </dd> 
<dt>$AGI-&gt;receive_text($timeout)</dt> 
<dd>Executes AGI Command &quot;RECEIVE TEXT $timeout&quot; <p>Receives a string of text on a channel. Specify timeout to be the maximum time to wait for input in milliseconds, or 0 for infinite. Most channels do not support the reception of text.</p> <p>Example: $AGI-&gt;receive_text(3000);</p> <p>Returns: Returns the string of text if received, or -1 for failure, error or hangup.</p> </dd> 
<dt>$AGI-&gt;record_file($filename, $format, $digits, $timeout, $beep, $offset, $beep, $silence)</dt> 
<dd>Executes AGI Command &quot;RECORD FILE $filename $format $digits $timeout [$offset [$beep [s=$silence]]]&quot; <p>Record to a file until $digits are received as dtmf. The $format will specify what kind of file will be recorded. The $timeout is the maximum record time in milliseconds, or -1 for no timeout.</p> <p>$offset samples is optional, and if provided will seek to the offset without exceeding the end of the file.</p> <p>$silence is the number of seconds of silence allowed before the function returns despite the lack of dtmf digits or reaching timeout.</p> <p>Example: $AGI-&gt;record_file('foo', 'wav', '#', '5000', '0', 1, '2');</p> <p>Returns: 1 on success, -1 on hangup or error.</p> </dd> 
<dt>$AGI-&gt;say_alpha($string, $digits)</dt> 
<dd>Executes AGI Command &quot;SAY ALPHA &quot;$string&quot; $digits&quot; <p>Say a given character string, returning early if any of the given DTMF $digits are received on the channel.</p> <p>Returns Example: $AGI-&gt;say_alpha('Joe Smith', '#');</p> <p>Returns: 0 if playback completes without a digit being pressed; <br/> the ASCII numerical value of the digit if one was pressed; <br/> -1 on error/hangup.</p> </dd> 
<dt>$AGI-&gt;say_date($time [, $digits])</dt> 
 
<dt>$AGI-&gt;say_time($time [, $digits])</dt> 
 
<dt>$AGI-&gt;say_datetime($time [, $digits [, $format [, $timezone]]])</dt> 
<dd>Executes AGI Command &quot;SAY DATE $number $digits&quot; Executes AGI Command &quot;SAY TIME $number $digits&quot; Executes AGI Command &quot;SAY DATETIME $number $digits $format $timezone&quot; <p>Say a given date or time, returning early if any of the optional DTMF $digits are received on the channel. $time is number of seconds elapsed since 00:00:00 on January 1, 1970, Coordinated Universal Time (UTC), commonly known as &quot;unixtime.&quot;</p> <p>For say_datetime, $format is the format the time should be said in; see voicemail.conf (defaults to &quot;ABdY 'digits/at' IMp&quot;). Acceptable values for $timezone can be found in /usr/share/zoneinfo. Defaults to machine default.</p> <p>Example: $AGI-&gt;say_date('100000000'); <br/> $AGI-&gt;say_time('100000000', '#'); <br/> $AGI-&gt;say_datetime('100000000', '#', 'ABdY IMp', 'EDT');</p> <p>Returns: -1 on error or hangup; <br/> 0 if playback completes without a digit being pressed; <br/> the ASCII numerical value of the digit of one was pressed.</p> </dd> 
<dt>$AGI-&gt;say_digits($number, $digits)</dt> 
<dd>Executes AGI Command &quot;SAY DIGITS $number $digits&quot; <p>Says the given digit string $number, returning early if any of the $digits are received.</p> <p>Example: $AGI-&gt;say_digits('8675309');</p> <p>Returns: -1 on error or hangup, 0 if playback completes without a digit being pressed, or the ASCII numerical value of the digit of one was pressed.</p> </dd> 
<dt>$AGI-&gt;say_number($number, $digits, $gender)</dt> 
<dd>Executes AGI Command &quot;SAY NUMBER $number $digits [$gender]&quot; <p>Says the given $number, returning early if any of the $digits are received.</p> <p>Example: $AGI-&gt;say_number('98765');</p> <p>Returns: -1 on error or hangup, 0 if playback completes without a digit being pressed, or the ASCII numerical value of the digit of one was pressed.</p> </dd> 
<dt>$AGI-&gt;say_phonetic($string, $digits)</dt> 
<dd>Executes AGI Command &quot;SAY PHONETIC &quot;$string&quot; $digits&quot; <p>Say a given character string with phonetics, returning early if any of the given DTMF digits are received on the channel.</p> <p>Example: $AGI-&gt;say_phonetic('Joe Smith', '#');</p> <p>Returns: 0 if playback completes without a digit being pressed; <br/> the ASCII numerical value of the digit if one was pressed; <br/> -1 on error/hangup.</p> </dd> 
<dt>$AGI-&gt;send_image($image)</dt> 
<dd>Executes AGI Command &quot;SEND IMAGE $image <p>Sends the given image on a channel. Most channels do not support the transmission of images.</p> <p>Example: $AGI-&gt;send_image('image.png');</p> <p>Returns: -1 on error or hangup, 0 if the image was sent or if the channel does not support image transmission.</p> </dd> 
<dt>$AGI-&gt;send_text($text)</dt> 
<dd>Executes AGI Command &quot;SEND TEXT &quot;$text&quot; <p>Sends the given text on a channel. Most channels do not support the transmission of text.</p> <p>Example: $AGI-&gt;send_text('You've got mail!');</p> <p>Returns: -1 on error or hangup, 0 if the text was sent or if the channel does not support text transmission.</p> </dd> 
<dt>$AGI-&gt;set_autohangup($time)</dt> 
<dd>Executes AGI Command &quot;SET AUTOHANGUP $time&quot; <p>Cause the channel to automatically hangup at &lt;time&gt; seconds in the future. Of course it can be hungup before then as well. Setting to 0 will cause the autohangup feature to be disabled on this channel.</p> <p>Example: $AGI-&gt;set_autohangup(60);</p> <p>Returns: Always returns 1</p> </dd> 
<dt>$AGI-&gt;set_callerid($number)</dt> 
<dd>Executes AGI Command &quot;SET CALLERID $number&quot; <p>Changes the callerid of the current channel to &lt;number&gt;</p> <p>Example: $AGI-&gt;set_callerid('9995551212');</p> <p>Returns: Always returns 1</p> </dd> 
<dt>$AGI-&gt;set_context($context)</dt> 
<dd>Executes AGI Command &quot;SET CONTEXT $context&quot; <p>Changes the context for continuation upon exiting the agi application</p> <p>Example: $AGI-&gt;set_context('dialout');</p> <p>Returns: Always returns 0</p> </dd> 
<dt>$AGI-&gt;set_extension($extension)</dt> 
<dd>Executes AGI Command &quot;SET EXTENSION $extension&quot; <p>Changes the extension for continuation upon exiting the agi application</p> <p>Example: $AGI-&gt;set_extension('7');</p> <p>Returns: Always returns 0</p> </dd> 
<dt>$AGI-&gt;set_music($mode [, $class])</dt> 
<dd>Executes AGI Command &quot;SET MUSIC $mode $class&quot; <p>Enables/Disables the music on hold generator. If $class is not specified, then the default music on hold class will be used. $mode must be &quot;on&quot; or &quot;off&quot;.</p> <p>Example: $AGI-&gt;set_music(&quot;on&quot;, &quot;happy&quot;); <br/> $AGI-&gt;set_music(&quot;off&quot;);</p> <p>Returns: -1 on hangup or error, 0 otherwise.</p> </dd> 
<dt>$AGI-&gt;set_priority($priority)</dt> 
<dd>Executes AGI Command &quot;SET PRIORITY $priority&quot; <p>Changes the priority for continuation upon exiting the agi application</p> <p>Example: $AGI-&gt;<b>set_priority</b>(1);</p> <p>Returns: Always returns 0</p> </dd> 
<dt>$AGI-&gt;set_variable($variable, $value)</dt> 
<dd>Executes AGI Command &quot;SET VARIABLE $variable $value&quot; <p>Sets the channel variable &lt;variablename&gt; to &lt;value&gt;</p> <p>Example: $AGI-&gt;set_variable('status', 'authorized');</p> <p>Returns: Always returns 1</p> </dd> 
<dt>$AGI-&gt;stream_file($filename, $digits, $offset)</dt> 
<dd>Executes AGI Command &quot;STREAM FILE $filename $digits [$offset]&quot; <p>This command instructs Asterisk to play the given sound file and listen for the given dtmf digits. The fileextension must not be used in the filename because Asterisk will find the most appropriate file type. $filename can be an array of files or a single filename.</p> <p>Example: $AGI-&gt;stream_file('demo-echotest', '0123'); 	 $AGI-&gt;stream_file(['demo-echotest', 'demo-welcome'], '0123');</p> <p>Returns: -1 on error or hangup, 0 if playback completes without a digit being pressed, or the ASCII numerical value of the digit if a digit was pressed</p> </dd> 
<dt>$AGI-&gt;tdd_mode($mode)</dt> 
<dd>Executes AGI Command &quot;TDD MODE &lt;on|off&gt;&quot; <p>Enable/Disable TDD transmission/reception on a channel.</p> <p>Example: $AGI-&gt;tdd_mode('on');</p> <p>Returns: Returns 1 if successful, or 0 if channel is not TDD-capable.</p> </dd> 
<dt>$AGI-&gt;verbose($message, $level)</dt> 
<dd>Executes AGI Command &quot;VERBOSE $message $level&quot; <p>Logs $message with verboselevel $level</p> <p>Example: $AGI-&gt;verbose(&quot;System Crashed&quot;, 1);</p> <p>Returns: Always returns 1</p> </dd> 
<dt>$AGI-&gt;wait_for_digit($timeout)</dt> 
<dd>Executes AGI Command &quot;WAIT FOR DIGIT $timeout&quot; <p>Waits up to 'timeout' milliseconds for channel to receive a DTMF digit.</p> <p>Use -1 for the timeout value if you desire the call to block indefinitely.</p> <p>Example: $AGI-&gt;wait_for_digit($timeout);</p> <p>Returns: Returns -1 on channel failure, 0 if no digit is received in the timeout, or <br/> the numerical value of the ascii of the digit if one is received.</p> </dd>
</dl>
