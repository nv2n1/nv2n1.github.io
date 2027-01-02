---
title: "cw(1)"
name: "cw"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cw/"
description: "cw – sound characters as Morse code on the soundcard or console speaker"
---

<p>cw – sound characters as Morse code on the soundcard or console speaker</p> <h2>SYNOPSIS</h2>
<p>cw [-s --system=SYSTEM] [-d --device=DEVICE] [-w --wpm=WPM] [-t --tone=HZ] [-v --volume=PERCENT] [-g --gap=GAP] [-k --weighting=WEIGHT] [-e --noecho] [-m --nomessages] [-c --nocommands] [-o --nocombinations] [-p --nocomments] [-f --infile=FILE] [-h --help] [-V --version]</p><p>cw installed on GNU/Linux systems understands both short form and long form command line options. cw installed on other operating systems may understand only the short form options.</p><p>There are no mandatory options.</p><p>Options may be predefined in the environment variable CW_OPTIONS. If defined, these options are used first; command line options take precedence.</p><h2>DESCRIPTION</h2>
<p><b>cw</b> reads characters from an input file, or from standard input, and sounds each valid character as Morse code on either the system sound card, or the system console speaker. After it sounds a character, <b>cw</b> echoes it to standard output. The input stream can contain embedded command strings. These change the parameters used when sounding the Morse code. <b>cw</b> reports any errors in embedded commands on standard error.</p>
<p>Use 'Ctrl+D' key combination to exit <b>cw</b>.</p> <h3>COMMAND LINE OPTIONS</h3>
<p><b>cw</b> understands the following command line options. The long form options may not be available in non-LINUX versions.</p>
<dl> 
<dt><i>-s, --system=SYSTEM</i></dt> 
<dd>Specifies the way that <b>cw</b> generates tones. Valid values are: <i>null</i> for no tones, just timings, <i>console</i> for tones through the console speaker, <i>alsa</i> for tones generated through the system sound card using ALSA sound system, <i>oss</i> for tones generated through system sound card using OSS sound system, <i>pulseaudio</i> for tones generated through system sound card using PulseAudio sound system, <i>soundcard</i> for tones generated through the system sound card, but without explicit selection of sound system. These values can be shortened to 'n', 'c', 'a', 'o', 'p', or 's', respectively. The default value is 'pulseaudio' (on systems with PulseAudio installed), followed by 'oss'.</dd> 
<dt><i>-d, --device=DEVICE</i></dt> 
<dd>Specifies the device file to open for generating a sound. <b>cw</b> will use default device if none is specified. The default devices are: <i>/dev/console</i> for sound produced through console, <i>default</i> for ALSA sound system, <i>/dev/audio</i> for OSS sound system, <i>a default device</i> for PulseAudio sound system. See also <i>NOTES ON USING A SOUND CARD</i> below.</dd> 
<dt><i>-w, --wpm=WPM</i></dt> 
<dd>Sets the initial sending speed in words per minute. The value must be between 4 and 60. The default value is 12 WPM.</dd> 
<dt><i>-t, --tone=HZ</i></dt> 
<dd>Sets the initial sounder pitch in Hz. This value must be between 0 and 4,000. A value of 0 selects silent operation, and can be used for timing checks or other testing. The default value is 800Hz,</dd> 
<dt><i>-v, --volume=PERCENT</i></dt> 
<dd>Sets the initial sending volume, as a percentage of full scale volume. The value must be between 0 and 100. The default value is 70 %. Sound volumes work fully for sound card tones, but <b>cw</b> cannot control the volume of tones from the console speaker. In this case, a volume of zero is silent, and all other volume values are simply sounded.</dd> 
<dt><i>-g, --gap=GAP</i></dt> 
<dd>Sets the initial extra gap, in dot lengths, between characters (the 'Farnsworth' delay). It must be between 0 and 60. The default is 0.</dd> 
<dt><i>-k, --weighting=WEIGHT</i></dt> 
<dd>Sets the initial weighting, as a percentage of dot lengths. It must be between 20 and 80. The default is 50.</dd> 
<dt><i>-e, --noecho</i></dt> 
<dd>Stops <b>cw</b> echoing characters on standard output after they are sounded. The default is to have echoing on.</dd> 
<dt><i>-m, --nomessages</i></dt> 
<dd>Stops <b>cw</b> printing error messages on standard error. The default is to print messages.</dd> 
<dt><i>-c, --nocommands</i></dt> 
<dd>Stops <b>cw</b> from interpreting commands embedded in the input stream. The default is to interpret embedded commands.</dd> 
<dt><i>-o, --nocombinations</i></dt> 
<dd>Stops <b>cw</b> from treating character strings bracketed by [...] as a single combination character. The default is to honor combinations.</dd> 
<dt><i>-p, --nocomments</i></dt> 
<dd>Stops <b>cw</b> from treating character strings bracketed by {...} as 'comments'. Characters inside these braces will be echoed to standard output, but not sounded. When comments are being honored, any embedded commands inside the braces will be ignored. The default is to honor comments.</dd> 
<dt><i>-f, --infile=FILE</i></dt> 
<dd>Specifies a text file that <b>cw</b> can read to configure its practice text.</dd> 
<dt><i>-h, --help</i></dt> 
<dd>Prints short help message.</dd> 
<dt><i>-V, --version</i></dt> 
<dd>Prints information about program's version, authors and license.</dd>
</dl> <h3>SOUNDING CHARACTERS</h3>
<p><b>cw</b> reads characters, one at a time, from its standard input or from its input file. Lowercase letters are converted internally to uppercase. The following list shows the valid IS0 8859-1 (Latin-1) characters that can be sounded by <b>cw</b>:</p>
<dl> 
 
<dd>ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789&quot;$()+-./:;=?_@ and space</dd>
</dl>
<p>In addition, the program also understands the following ISO 8859-1 and ISO 8859-2 accented characters:</p>
<dl> 
 
<dd>ÜÄÇÖÉÈÀÑ (S with cedilla), (Z with caron/hacek),</dd>
</dl>
<p>and accepts the following as single character forms of common procedural signals:</p>
<dl> 
 
<dd>&lt;&gt;!&amp;^~</dd>
</dl>
<p>See <b>cw</b>(7,LOCAL) for more information on the above characters and Morse code.</p>
<p>If <b>cw</b> receives a character not in this set, it prints an error message '?<i>c</i>', where <i>c</i> is the error character. The only exceptions to this may be the <b>cw</b> command escape character '%', the combination start and stop characters '[' and ']', and the comment start and stop characters '{' and '}'. See <i>EMBEDDED COMMANDS</i> and <i>MORSE CODE COMBINATIONS</i> below.</p> <h3>EMBEDDED COMMANDS</h3>
<p><b>cw</b> recognizes special sequences in the input stream as embedded commands. These commands alter the parameters of the <b>cw</b> while it is running, or query current values. All commands are prefixed by the command escape character '%', and those which set a value end with a semicolon.</p>
<p>The format of an embedded command to change a parameter value is</p>
<dl> 
 
<dd>%<i>Cvalue</i>;</dd>
</dl>
<p>where <i>C</i> is a command letter indicating what action <b>cw</b> is to take, and <i>value</i> is the argument or value for the command.</p>
<p>Valid command letters are</p>
<dl> 
<dt><i>T</i></dt> 
<dd>Sets the tone pitch used to sound a character.</dd> 
<dt><i>W</i></dt> 
<dd>Sets the sending speed.</dd> 
<dt><i>G</i></dt> 
<dd>Sets the 'Farnsworth' gap between characters.</dd> 
<dt><i>K</i></dt> 
<dd>Sets the weighting.</dd> 
<dt><i>E</i></dt> 
<dd>Disables or re-enables echoing of sent characters on standard output.</dd> 
<dt><i>M</i></dt> 
<dd>Disables or re-enables error messages on standard error.</dd> 
<dt><i>S</i></dt> 
<dd>Disables or re-enables speaker tone generation.</dd> 
<dt><i>C</i></dt> 
<dd>Disables processing of embedded commands. Note that once disabled, this command cannot re-enable them.</dd> 
<dt><i>O</i></dt> 
<dd>Disables or re-enables recognition of [...] character combinations.</dd> 
<dt><i>P</i></dt> 
<dd>Disables or re-enables recognition of {...} comments. When comments are being recognized, any character after an opening '{' and before any closing '}' will be echoed to standard output, but will not be sounded, or have any other effect.</dd>
</dl>
<p>For example, the embedded command sequence</p>
<dl> 
 
<dd>%W25;%T1200;</dd>
</dl>
<p>will set <b>cw</b> to a speed of 25 WPM, and a tone pitch of 1200Hz.</p>
<p>The 'T', 'W', 'G', and 'A' commands take values along with the command. The limits on values given for embedded commands are the same as the limits available for command line options, detailed above.</p>
<p>The 'E', 'M', 'S', 'C' and 'O' commands are flags, and treat a value of zero as clear, and any other value as set. So, for example, the sequence</p>
<dl> 
 
<dd>%M0;%C0;</dd>
</dl>
<p>will turn off error messages, and then turn off the processing of embedded commands.</p>
<p>If a parameter is set successfully, <b>cw</b> reports the new setting on standard error (except if no error messages is set). If an error is detected in an embedded command, <b>cw</b> reports an error. For the formats of error messages see the <i>MESSAGE FORMATS</i> section below.</p>
<p>The current values of parameters within <b>cw</b> may be queried, as well as set. The command format</p>
<dl> 
 
<dd>%?<i>C</i></dd>
</dl>
<p>queries the value of the parameter normally set with command <i>C</i>. <b>cw</b> reports the current value on standard error, using the same format as when new values are set.</p>
<p>The current values of parameters within <b>cw</b> may also be requested as output in Morse code. The command format</p>
<dl> 
 
<dd>%&gt;<i>C</i></dd>
</dl>
<p>will generate Morse output reporting the value of the parameter normally set with command <i>C</i>.</p>
<p>If embedded commands are disabled, '%' characters are treated as any other (in this case, invalid) input character.</p>
<p>Once processing of embedded commands has been switched off, any command to switch this feature back on will not be recognized. That is, after '%C0;', an '%C1;' will not be recognized.</p>
<p>There is one additional command, and that is '%Q'. This command closes all open files and terminates <b>cw</b>. Any characters after this command in the input stream will be lost.</p>
<p>The file <i>cw.h</i> provides a full set of definitions for the commands, special characters, and status codes of <b>cw</b>.</p> <h3>MESSAGE FORMATS</h3>
<p>Where a parameter value is set correctly with an embedded command, the message format</p>
<dl> 
 
<dd>=<i>Cvalue</i></dd>
</dl>
<p>is returned. <i>C</i> is the command used, and <i>value</i> is the new value.</p>
<p>If an invalid value is supplied for a parameter in an embedded command, a message</p>
<dl> 
 
<dd>?<i>Cvalue</i></dd>
</dl>
<p>is returned.</p>
<p>Where an invalid command is encountered, the message format</p>
<dl> 
 
<dd>?%<i>C</i></dd>
</dl>
<p>is used. For an invalid query, the message is</p>
<dl> 
 
<dd>??<i>C</i></dd>
</dl>
<p>and for an invalid request for a parameter in Morse code the message is</p>
<dl> 
 
<dd>?&gt;<i>C</i></dd>
</dl>
<p>A character in the input stream that cannot be sounded produces a message</p>
<dl> 
 
<dd>?<i>C</i></dd>
</dl>
<p>These messages are not intended to be user-friendly, but are designed to be easily and quickly interpreted by another program. Similarly, the format of embedded commands is more computer-friendly than user-friendly.</p>
<p>If error messages are disabled, no messages of any type are printed on standard error.</p> <h3>MORSE CODE COMBINATIONS</h3>
<p>The standard set of characters offered by <b>cw</b> may not be sufficient for some purposes. For example, some international characters do not have equivalent ISO 8859-1 and ISO 8859-2 that <b>cw</b> can sound directly.</p>
<p>To help in sounding such characters, <b>cw</b> offers the ability to form combination characters by placing individual character components between [...] brackets. <b>Cw</b> sounds characters inside a combination without the usual gap between them. In this way, any missing character in the set can be built.</p>
<p>For example</p>
<dl> 
 
<dd>[VA]</dd>
</dl>
<p>is one way to form the VA procedural signal, though</p>
<dl> 
 
<dd>[SK]</dd>
</dl>
<p>works just as well. The eight-dot error signal can be sounded with</p>
<dl> 
 
<dd>[HSE]</dd>
</dl>
<p>or the C-cedilla in international Morse code with</p>
<dl> 
 
<dd>[CE]</dd>
</dl>
<p>There can be as many valid letters, numbers, or figures inside the [...] brackets as required. For example, an alternative way of sending the error signal could be</p>
<dl> 
 
<dd>[EEEEEEEE]</dd>
</dl>
<p>Finally, three alternative ways of sending 73 might be</p>
<dl> 
 
<dd>[TTEEE][EEETT] <br/> [TDE][EUT] <br/> [GEE][VT]</dd>
</dl>
<p>Embedded commands may be placed inside [...] combinations if required. Combinations do not nest.</p>
<p>This feature can be disabled by using the <i>-O</i> or <i>--nocombinations</i> command line flags, or with the 'O' embedded command. If combinations are disabled, '[' and ']' characters are treated as any other (invalid) input character.</p> <h3>NOTES ON USING A SOUND CARD</h3>
<p>By default, <b>cw</b> tries to open default PulseAudio. If PulseAudio server is not accessible, cw tries to open OSS device &quot;/dev/audio&quot; to access the system sound card. This is generally the correct device to use, but for systems with special requirements, or those with multiple sound cards, the option <i>-d</i> or <i>--device</i>, combined with <i>-s</i> or <i>--system</i> can be used to specify the device and sound system for sound card access. If the sound card device cannot be set up, <b>cw</b> prints the error message</p>
<dl> 
 
<dd>cannot set up soundcard sound</dd>
</dl>
<p>and exits.</p>
<p>Sound card devices, when opened through OSS sound system, are usually single-access devices, so that when one process has opened the device, other processes are prevented from using it. In such cases <b>cw</b> will of course conflict with any other programs that expect exclusive use of the system sound card (for example, MP3 players). If <b>cw</b> finds that the sound card is already busy, it prints the error message</p>
<dl> 
 
<dd>open /dev/audio: Device or resource busy</dd>
</dl>
<p>and exits.</p>
<p>The sound card device is not used if <b>cw</b> is only sending tones on the console speaker.</p> <h3>Sound OUTPUT - DEFAULTS AND SELECTION</h3>
<p><b>cw</b> first tries to access sound card using PulseAudio sound system, using default device name, unless user specifies other sound device with option <i>-d</i> or <i>--device</i>.</p>
<p><b>cw</b> then tries to access sound card using OSS sound system and default OSS sound device name ('/dev/audio'), unless user specifies other sound device with option <i>-d</i> or <i>--device</i>.</p>
<p>If opening soundcard through OSS fails, <b>cw</b> tries to access the sound card using ALSA sound system, and default ALSA sound device name ('default'), unless user specifies other sound device with option <i>-d</i> or <i>--device</i>.</p>
<p>If opening soundcard through ALSA also fails, <b>cw</b> tries to access system console buzzer using default buzzer device '/dev/console', unless user specifies other sound device with option <i>-d</i> or <i>--device</i>.</p>
<p>It is very common that in order to access the console buzzer device user has to have root privileges. For that reason trying to open console buzzer almost always fails. This is not a program's bug, this is a result of operating system's restrictions. Making <b>cw</b> an suid binary bypasses this restriction. The program does not fork() or exec(), so making it suid should be relatively safe. Note however that this practice is discouraged for security reasons.</p>
<p>As stated, user can tell <b>cw</b> which device to use, using <i>-d</i> or <i>--device</i> option. Which device files are suitable will depend on which operating system is running, which system user ID runs <b>cw</b>, and which user groups user belongs to.</p> <h2>NOTES</h2>
<p>Despite the fact that this manual page constantly and consistently refers to Morse code elements as dots and dashes, DO NOT think in these terms when trying to learn Morse code. Always think of them as 'dit's and 'dah's.</p>
<p>The Morse code table in the <b>cw</b>(7,LOCAL) man page is provided for reference only. If learning for the first time, you will be much better off learning by hearing the characters sent, rather than by looking at the table.</p>
<p>Other programs running in the system may interfere with the timing of the Morse code that <b>cw</b> is sending. If this is a problem, either try to run on a quiescent system, or try running <b>cw</b> with nice(1L,C,1). UNIX is not really designed for user-level programs to do the sort of fine timing required to send Morse code. <b>cw</b> is therefore more sensitive than most programs to other system activity.</p>
<p><b>cw</b> uses system itimers for its internal timing. On most UNIX flavors, itimers are not guaranteed to signal a program exactly at the specified time, and they generally offer a resolution only as good as the normal system 'clock tick' resolution. An itimer SIGALRM usually falls on a system clock tick, making it accurate to no better than 10mS on a typical 100Hz kernel.</p>
<p>The effect of this is that an itimer period is generally either exactly as specified, or, more likely, slightly longer. At higher WPM settings, the cumulative effect of this affects timing accuracy, because at higher speeds, there are fewer 10mS clock ticks in a dot period. For example, at 12 WPM, the dot length is 100mS, enough to contain five kernel clock ticks. But at 60 WPM, the dot length is 20mS, or just two kernel clock ticks. So at higher speeds, the effect of itimer resolutions becomes more pronounced.</p>
<p>To test itimer timing, first try</p>
<dl> 
 
<dd>X=&quot;PARIS PARIS PARIS PARIS &quot;</dd> 
 
<dd>echo &quot;$X&quot; | time cw -w 4</dd>
</dl>
<p>and note the elapsed time, which should be very close to one minute. Next, try</p>
<dl> 
 
<dd>echo &quot;$X$X$X$X$X$X$X$X$X$X$X$X&quot; | time cw -w 48</dd>
</dl>
<p>The elapsed time should be the same. If it has increased, this is the effect of system itimers delaying for slightly longer than the specified period (higher WPM rates make more itimer calls). That's itimers for you, not perfect for this job, but the best there is without writing some, and perhaps a lot of, kernel code.</p>
<p>Except for zero, which is silent, tone values lower than 10Hz may not sound at the expected pitch.</p> <h2>EXAMPLES</h2>
<p>Send a string of characters at 25 WPM, 700Hz, with no extra gaps:</p>
<dl> 
 
<dd>echo &quot;UNIX CW SOUNDER&quot; | cw -w 25 -t 700</dd>
</dl>
<p>Send a string at varying speeds and tones on the console speaker, specifying a system console device:</p>
<dl> 
 
<dd>echo &quot;%W12;%T400;400HZ 12WPM %W25;%T1500;1500HZ 25WPM&quot; | cw -m -sc -d /dev/tty2</dd>
</dl>
<p>Send C-cedilla, VA, and a report of the WPM setting, with extra spacing at half volume:</p>
<dl> 
 
<dd>echo &quot;[CE] [VA] %&gt;W&quot; | cw -g 10 -v 50</dd>
</dl> <h2>ERRORS AND OMISSIONS</h2>
<p>Cut numbers are not provided, though they can be emulated, up to a point, by pre-filtering.</p>
<p>An output to an optional external device, for example, keying a line on the parallel port, or a serial line, might also be useful.</p> <h2>SEE ALSO</h2>
<p>Man pages for <b>cw</b>(7,LOCAL), <b>libcw</b>(3,LOCAL), <b>cwgen</b>(1,LOCAL), <b>cwcp</b>(1,LOCAL), and <b>xcwcp</b>(1,LOCAL).</p>
