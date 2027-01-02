---
title: "IO::Stty(3)"
name: "io-stty"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-stty/"
description: "IO::Stty – Change and print terminal line settings"
---

<p>IO::Stty – Change and print terminal line settings</p> <h2>SYNOPSIS</h2>
<pre><code>    # calling the script directly
    stty.pl [setting...]
    stty.pl {-a,-g,-v,--version}
    
    # Calling Stty module
    use IO::Stty;
    IO::Stty::stty(\*TTYHANDLE, @modes);
     use IO::Stty;
     $old_mode=IO::Stty::stty(\*STDIN,'-g');
     # Turn off echoing.
     IO::Stty::stty(\*STDIN,'-echo');
     # Do whatever.. grab input maybe?
     $read_password = &lt;&gt;;
     # Now restore the old mode.
     IO::Stty::stty(\*STDIN,$old_mode);
     # What settings do we have anyway?
     print IO::Stty::stty(\*STDIN,'-a');</code></pre><h2>DESCRIPTION</h2>
<p>This is the PERL POSIX compliant stty.</p> <h2>INTRO</h2>
<p>This has not been tailored to the IO::File stuff but will work with it as indicated. Before you go futzing with term parameters it's a good idea to grab the current settings and restore them when you finish.</p>
<p>stty accepts the following non-option arguments that change aspects of the terminal line operation. A `[-]' before a capability means that it can be turned off by preceding it with a `-'.</p> <h2>stty parameters</h2> <h3>Control settings</h3>
<dl> 
<dt>[-]parenb</dt> 
<dd>Generate parity bit in output and expect parity bit in input.</dd> 
<dt>[-]parodd</dt> 
<dd>Set odd parity (even with `-').</dd> 
<dt>cs5 cs6 cs7 cs8</dt> 
<dd>Set character size to 5, 6, 7, or 8 bits.</dd> 
<dt>[-]hupcl [-]hup</dt> 
<dd>Send a hangup signal when the last process closes the tty.</dd> 
<dt>[-]cstopb</dt> 
<dd>Use two stop bits per character (one with `-').</dd> 
<dt>[-]cread</dt> 
<dd>Allow input to be received.</dd> 
<dt>[-]clocal</dt> 
<dd>Disable modem control signals.</dd>
</dl> <h3>Input settings</h3>
<dl> 
<dt>[-]ignbrk</dt> 
<dd>Ignore break characters.</dd> 
<dt>[-]brkint</dt> 
<dd>Breaks cause an interrupt signal.</dd> 
<dt>[-]ignpar</dt> 
<dd>Ignore characters with parity errors.</dd> 
<dt>[-]parmrk</dt> 
<dd>Mark parity errors (with a 255-0-character sequence).</dd> 
<dt>[-]inpck</dt> 
<dd>Enable input parity checking.</dd> 
<dt>[-]istrip</dt> 
<dd>Clear high (8th) bit of input characters.</dd> 
<dt>[-]inlcr</dt> 
<dd>Translate newline to carriage return.</dd> 
<dt>[-]igncr</dt> 
<dd>Ignore carriage return.</dd> 
<dt>[-]icrnl</dt> 
<dd>Translate carriage return to newline.</dd> 
<dt>[-]ixon</dt> 
<dd>Enable XON/XOFF flow control.</dd> 
<dt>[-]ixoff</dt> 
<dd>Enable sending of stop character when the system input buffer is almost full, and start character when it becomes almost empty again.</dd>
</dl> <h3>Output settings</h3>
<dl> 
<dt>[-]opost</dt> 
<dd>Postprocess output.</dd>
</dl> <h3>Local settings</h3>
<dl> 
<dt>[-]isig</dt> 
<dd>Enable interrupt, quit, and suspend special characters.</dd> 
<dt>[-]icanon</dt> 
<dd>Enable erase, kill, werase, and rprnt special characters.</dd> 
<dt>[-]echo</dt> 
<dd>Echo input characters.</dd> 
<dt>[-]echoe, [-]crterase</dt> 
<dd>Echo erase characters as backspace-space-backspace.</dd> 
<dt>[-]echok</dt> 
<dd>Echo a newline after a kill character.</dd> 
<dt>[-]echonl</dt> 
<dd>Echo newline even if not echoing other characters.</dd> 
<dt>[-]noflsh</dt> 
<dd>Disable flushing after interrupt and quit special characters. <p>* Though this claims non-posixhood it is supported by the perl POSIX.pm.</p> </dd> 
<dt>[-]iexten</dt> 
<dd>Enable implementation-defined input processing. This is needed for special characters like werase and lnext to be recognized.</dd> 
<dt>[-]tostop (np)</dt> 
<dd>Stop background jobs that try to write to the terminal.</dd>
</dl> <h3>Combination settings</h3>
<dl> 
<dt>ek</dt> 
<dd>Reset the erase and kill special characters to their default values.</dd> 
<dt>sane</dt> 
<dd>Same as:  <pre>    cread -ignbrk brkint -inlcr -igncr icrnl -ixoff opost
    isig icanon iexten echo echoe echok -echonl -noflsh -tostop
    </pre> <p>also sets all special characters to their default values.</p> </dd> 
<dt>[-]cooked</dt> 
<dd>Same as:  <pre>    brkint ignpar istrip icrnl ixon opost isig icanon
    </pre> <p>plus sets the eof and eol characters to their default values if they are the same as the min and time characters. With `-', same as raw.</p> </dd> 
<dt>[-]raw</dt> 
<dd>Same as:  <pre>    -ignbrk -brkint -ignpar -parmrk -inpck -istrip -inlcr -igncr
    -icrnl -ixon -ixoff -opost -isig -icanon min 1 time 0
    </pre> <p>With `-', same as cooked.</p> </dd> 
<dt>[-]pass8</dt> 
<dd>Same as:  <pre>    -parenb -istrip cs8
    </pre> <p>With `-', same as parenb istrip cs7.</p> </dd> 
<dt>crt</dt> 
<dd>Same as:  <pre>    echoe echok
    </pre> </dd> 
<dt>dec</dt> 
<dd>Same as:  <pre>    echoe echok
    </pre> <p>Also sets the interrupt special character to Ctrl-C, erase to Del, and kill to Ctrl-U.</p> </dd> 
<dt>[-]cbreak</dt> 
<dd>Same as &quot;-icanon&quot; (with &quot;-&quot;, same as &quot;icanon&quot;).</dd> 
<dt>evenp, parity</dt> 
<dd>Same as:  <pre>    parenb -parodd cs7
    </pre> </dd> 
<dt>oddp</dt> 
<dd>Same as:  <pre>    parenb parodd cs7
    </pre> </dd> 
<dt>-evenp, -parity, -oddp</dt> 
<dd>Same as:  <pre>    -parenb cs8
    </pre> </dd> 
<dt>[-]litout</dt> 
<dd>Same as:  <pre>    -parenb -istrip -opost cs8
    </pre> <p>With &quot;-&quot;, same as &quot;parenb istrip opost cs7&quot;.</p> </dd>
</dl> <h3>Special characters</h3>
<p>The special characters' default values vary from system to system. They are set with the syntax `name value', where the names are listed below and the value can be given either literally, in hat notation (`^c'), or as an integer which may start with `0x' to indicate hexadecimal, `0' to indicate octal, or any other digit to indicate decimal. Giving a value of `^-' or `undef' disables that special character (sets it to &quot;_POSIX_VDISABLE&quot;, which is 0 on Linux and 255 on macOS/BSD).</p>
<dl> 
<dt>intr</dt> 
<dd>Send an interrupt signal.</dd> 
<dt>quit</dt> 
<dd>Send a quit signal.</dd> 
<dt>erase</dt> 
<dd>Erase the last character typed.</dd> 
<dt>kill</dt> 
<dd>Erase the current line.</dd> 
<dt>eof</dt> 
<dd>Send an end of file (terminate the input).</dd> 
<dt>eol</dt> 
<dd>End the line.</dd> 
<dt>start</dt> 
<dd>Restart the output after stopping it.</dd> 
<dt>stop</dt> 
<dd>Stop the output.</dd> 
<dt>susp</dt> 
<dd>Send a terminal stop signal.</dd>
</dl> <h3>Special settings</h3>
<dl> 
<dt>min N</dt> 
<dd>Set the minimum number of characters that will satisfy a read until the time value has expired, when &quot;-icanon&quot; is set.</dd> 
<dt>time N</dt> 
<dd>Set the number of tenths of a second before reads time out if the min number of characters have not been read, when -icanon is set.</dd> 
<dt>N</dt> 
<dd>Set the input and output speeds to N. N can be one of: 0 50 75 110 134 134.5 150 200 300 600 1200 1800 2400 4800 9600 19200 38400 57600 115200 230400 exta extb. 134.5 is the same as 134; exta is the same as 19200; extb is the same as 38400. Modern rates (57600, 115200, 230400) are only available on platforms whose POSIX implementation defines them. 0 hangs up the line if -clocal is set.</dd>
</dl> <h3>OPTIONS</h3>
<dl> 
<dt>-a</dt> 
<dd>Print all current settings in human-readable form.</dd> 
<dt>-g</dt> 
<dd>Print all current settings in a form that can be used as an argument to another stty command to restore the current settings.</dd> 
<dt>speed</dt> 
<dd>Print the output baud rate.</dd> 
<dt>-v,--version</dt> 
<dd>Print version info.</dd>
</dl> <h2>Direct Subroutines</h2>
<dl> 
<dt><b>_parse_char_value()</b></dt> 
<dd> <pre>    my $numeric = IO::Stty::_parse_char_value($value);
    </pre> <p>Parse a special character value from any of the supported notations: literal integers, hat notation (&quot;^c&quot;), hexadecimal (&quot;0x...&quot;), octal (0...), or &quot;undef&quot;/&quot;^-&quot; to disable (returns &quot;_POSIX_VDISABLE&quot;).</p> </dd> 
<dt><b>stty()</b></dt> 
<dd> <pre>    IO::Stty::stty(\*STDIN, @params);
    </pre> <p>Returns a string for query options (&quot;-a&quot;, &quot;-g&quot;, &quot;-v&quot;), &quot;undef&quot; if the handle is not a terminal or if the terminal parameters could not be read, and a true value on success when setting parameters.</p> <p>From comments:</p>  <pre>    I'm not feeling very inspired about this. Terminal parameters are obscure
    and boring. Basically what this will do is get the current setting,
    take the parameters, modify the setting and write it back. Zzzz.
    This is not especially efficent and probably not too fast. Assuming the POSIX
    spec has been implemented properly it should mostly work.
    </pre> </dd> 
<dt><b>show_me_the_crap()</b></dt> 
<dd> <pre>    my $output = IO::Stty::show_me_the_crap(
        $c_cflag, $c_iflag, $ispeed, $c_lflag, $c_oflag,
        $ospeed,  \%control_chars
    );
    </pre> <p>Format terminal settings as a human-readable string, equivalent to &quot;stty -a&quot; output. Returns a multi-line string showing the current baud rate, special character assignments (in hat notation), and the state of all control, input, output, and local flags.</p> <p>This is the back-end for &quot;stty(\*FH, '-a')&quot;.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Austin Schutz &lt;auschutz@cpan.org&gt; (Initial version and maintenance)</p>
<p>Todd Rinaldo &lt;toddr@cpan.org&gt; (Maintenance)</p> <h2>BUGS</h2>
<p>This is use at your own risk software. Do anything you want with it except blame me for it blowing up your machine because it's full of bugs.</p>
<p>See above for what functions are supported. It's mostly standard POSIX stuff. If any of the settings are wrong and you actually know what some of these extremely arcane settings (like what 'sane' should be in POSIX land) really should be, please open an RT ticket.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>None</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 1997 Austin Schutz, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
