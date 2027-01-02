---
title: "Device::Modem(3)"
name: "device-modem"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-modem/"
description: "Device::Modem – Perl extension to talk to modem devices connected via serial port"
---

<p>Device::Modem – Perl extension to talk to modem devices connected via serial port</p> <h2>WARNING</h2>
<p>This is <b>BETA</b> software, so use it at your own risk, and without <b>ANY</b> warranty! Have fun.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Device::Modem;
  my $modem = Device::Modem-&gt;new( port =&gt; '/dev/ttyS1' );
  if( $modem-&gt;connect( baudrate =&gt; 9600 ) ) {
      print "connected!\n";
  } else {
      print "sorry, no connection with serial port!\n";
  }
  $modem-&gt;attention();          # send `attention' sequence (+++)
  ($ok, $answer) = $modem-&gt;dial('02270469012');  # dial phone number
  $ok = $modem-&gt;dial(3);        # 1-digit parameter = dial number stored in memory 3
  $modem-&gt;echo(1);              # enable local echo (0 to disable)
  $modem-&gt;offhook();            # Take off hook (ready to dial)
  $modem-&gt;hangup();             # returns modem answer
  $modem-&gt;is_active();          # Tests whether modem device is active or not
                                # So far it works for modem OFF/ modem ON condition
  $modem-&gt;reset();              # hangup + attention + restore setting 0 (Z0)
  $modem-&gt;restore_factory_settings();  # Handle with care!
  $modem-&gt;restore_factory_settings(1); # Same with preset profile 1 (can be 0 or 1)
  $modem-&gt;send_init_string();   # Send initialization string
                                # Now this is fixed to 'AT H0 Z S7=45 S0=0 Q0 V1 E0 &amp;C0 X4'
  # Get/Set value of S1 register
  my $S1 = $modem-&gt;S_register(1);
  my $S1 = $modem-&gt;S_register(1, 55); # Don't do that if you definitely don't know!
  # Get status of managed signals (CTS, DSR, RLSD, RING)
  my %signal = $modem-&gt;status();
  if( $signal{DSR} ) { print "Data Set Ready signal active!\n"; }
  # Stores this number in modem memory number 3
  $modem-&gt;store_number(3, '01005552817');
  $modem-&gt;repeat();             # Repeat last command
  $modem-&gt;verbose(1);           # Normal text responses (0=numeric codes)
  # Some raw AT commands
  $modem-&gt;atsend( 'ATH0' );
  print $modem-&gt;answer();
  $modem-&gt;atsend( 'ATDT01234567' . Device::Modem::CR );
  print $modem-&gt;answer();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Device::Modem&quot; class implements basic <b>AT (Hayes) compliant</b> device abstraction. It can be inherited by sub classes (as &quot;Device::Gsm&quot;), which are based on serial connections.</p> <h3>Things &quot;Device::Modem&quot; can do</h3>
<ul> <li>connect to a modem on your serial port</li> <li>test if the modem is alive and working</li> <li>dial a number and connect to a remote modem</li> <li>work with registers and settings of the modem</li> <li>issue standard or arbitrary &quot;AT&quot; commands, getting results from modem</li>
</ul> <h3>Things &quot;Device::Modem&quot; can't do yet</h3>
<ul> <li>Transfer a file to a remote modem</li> <li>Control a terminal-like (or a PPP) connection. This should really not be very hard to do anyway.</li> <li>Many others...</li>
</ul> <h3>Things it will never be able to do</h3>
<dl> 
<dt>•</dt> 
<dd>Coffee :-)</dd>
</dl> <h3>Examples</h3>
<p>In the `examples' directory, there are some scripts that should work without big problems, that you can take as (yea) examples:</p>
<dl> 
<dt>`examples/active.pl'</dt> 
<dd>Tests if modem is alive</dd> 
<dt>`examples/caller-id.pl'</dt> 
<dd>Waits for an incoming call and displays date, time and phone number of the caller. Normally this is available everywhere, but you should check your local phone line and settings.</dd> 
<dt>`examples/dial.pl'</dt> 
<dd>Dials a phone number and display result of call</dd> 
<dt>`examples/shell.pl'</dt> 
<dd>(Very) poor man's minicom/hyperterminal utility</dd> 
<dt>`examples/xmodem.pl'</dt> 
<dd>First attempt at a test script to receive a file via xmodem protocol. Please be warned that this thing does not have a chance to work. It's only a (very low priority) work in progress... <p>If you want to help out, be welcome!</p> </dd>
</dl> <h2>METHODS</h2> <h3><b>answer()</b></h3>
<p>One of the most used methods, waits for an answer from the device. It waits until $timeout (seconds) is reached (but don't rely on this time to be very correct) or until an expected string is encountered. Example:</p>

<pre>        $answer = $modem-&gt;answer( [$expect [, $timeout]] )
</pre>
<p>Returns $answer that is the string received from modem stripped of all <b>Carriage Return</b> and <b>Line Feed</b> chars <b>only</b> at the beginning and at the end of the string. No in-between <b>CR+LF</b> are stripped.</p>
<p>Note that if you need the raw answer from the modem, you can use the <b>_answer()</b> (note that underscore char before answer) method, which does not strip anything from the response, so you get the real modem answer string.</p>
<p>Parameters:</p>
<ul> <li>$expect - Can be a regexp compiled with &quot;qr&quot; or a simple substring. Input coming from the modem is matched against this parameter. If input matches, result is returned.</li> <li>$timeout - Expressed in milliseconds. After that time, answer returns result also if nothing has been received. Example: 10000. Default: $Device::Modem::TIMEOUT, currently 500 ms.</li>
</ul> <h3><b>atsend()</b></h3>
<p>Sends a raw &quot;AT&quot; command to the device connected. Note that this method is most used internally, but can be also used to send your own custom commands. Example:</p>

<pre>        $ok = $modem-&gt;atsend( $msg )
</pre>
<p>The only parameter is $msg, that is the raw AT command to be sent to modem expressed as string. You must include the &quot;AT&quot; prefix and final <b>Carriage Return</b> and/or <b>Line Feed</b> manually. There is the special constant &quot;CR&quot; that can be used to include such a char sequence into the at command.</p>
<p>Returns $ok flag that is true if all characters are sent successfully, false otherwise.</p>
<p>Example:</p>

<pre>        # Enable verbose messages
        $modem-&gt;atsend( 'AT V1' . Device::Modem::CR );
        # The same as:
        $modem-&gt;verbose(1);
</pre> <h3><b>attention()</b></h3>
<p>This command sends an <b>attention</b> sequence to modem. This allows modem to pass in <b>command state</b> and accept <b>AT</b> commands. Example:</p>

<pre>        $ok = $modem-&gt;attention()
</pre> <h3><b>connect()</b></h3>
<p>Connects &quot;Device::Modem&quot; object to the specified serial port. There are options (the same options that &quot;Device::SerialPort&quot; has) to control the parameters associated to serial link. Example:</p>

<pre>        $ok = $modem-&gt;connect( [%options] )
</pre>
<p>List of allowed options follows:</p>
<dl> 
<dt>&quot;baudrate&quot;</dt> 
<dd>Controls the speed of serial communications. The default is <b>19200</b> baud, that should be supported by all modern modems. However, here you can supply a custom value. Common speed values: 300, 1200, 2400, 4800, 9600, 19200, 38400, 57600, 115200. This parameter is handled directly by &quot;Device::SerialPort&quot; object.</dd> 
<dt>&quot;databits&quot;</dt> 
<dd>This tells how many bits your data word is composed of. Default (and most common setting) is 8. This parameter is handled directly by &quot;Device::SerialPort&quot; object.</dd> 
<dt>&quot;handshake&quot;</dt> 
<dd>Sets the handshake (or flow control) method for the serial port. By default it is &quot;none&quot;, but can be either &quot;rts&quot; (hardware flow control) or &quot;xoff&quot; (software flow control). These flow control modes may or may not work depending on your modem device or software.</dd> 
<dt>&quot;init_string&quot;</dt> 
<dd>Custom initialization string can be supplied instead of the built-in one, that is the following: &quot;H0 Z S7=45 S0=0 Q0 V1 E0 &amp;C0 X4&quot;, that is taken shamelessly from &quot;minicom&quot; utility, I think.</dd> 
<dt>&quot;parity&quot;</dt> 
<dd>Controls how parity bit is generated and checked. Can be <b>even</b>, <b>odd</b> or <b>none</b>. Default is <b>none</b>. This parameter is handled directly by &quot;Device::SerialPort&quot; object.</dd> 
<dt>&quot;stopbits&quot;</dt> 
<dd>Tells how many bits are used to identify the end of a data word. Default (and most common usage) is 1. This parameter is handled directly by &quot;Device::SerialPort&quot; object.</dd>
</dl> <h3><b>dial()</b></h3>
<p>Dials a telephone number. Can perform both voice and data calls.</p>
<p>Usage:</p>

<pre>        $ok = $modem-&gt;dial($number);
    $ok = $modem-&gt;dial($number, $timeout);
    $ok = $modem-&gt;dial($number, $timeout, $mode);
</pre>
<p>Takes the modem off hook, dials the specified number and returns modem answer.</p>
<p>Regarding voice calls, you <b>will not</b> be able to send your voice through. You probably have to connect an analog microphone, and just speak. Or use a GSM phone. For voice calls, a simple &quot;;&quot; is appended to the number to be dialed.</p>
<p>If the number to dial is 1 digit only, extracts the number from the address book, provided your device has one. See store_number().</p>
<p>Examples:</p>

<pre>        # Simple usage. Timeout and mode are optional.
    $ok = $mode-&gt;dial('123456789');
        # List context: allows one to get at exact modem answer
        # like `CONNECT 19200/...', `BUSY', `NO CARRIER', ...
    # Also, 30 seconds timeout
        ($ok, $answer) = $modem-&gt;dial('123456789', 30);
</pre>
<p>If called in <b>scalar context</b>, returns only success of connection. If modem answer contains the &quot;CONNECT&quot; string, dial() returns successful state, otherwise a false value is returned.</p>
<p>If called in <b>list context</b>, returns the same $ok flag, but also the exact modem answer to the dial operation in the $answer scalar. $answer typically can contain strings like:</p>
<dl> 
<dt>&quot;CONNECT 19200&quot;</dt> 
 
<dt>&quot;NO CARRIER&quot;</dt> 
 
<dt>&quot;BUSY&quot;</dt> 

</dl>
<p>and so on ... all standard modem answers to a dial command.</p>
<p>Parameters are:</p>
<dl> 
<dt>$number</dt> 
<dd><b>mandatory</b>, this is the phone number to dial. If $number is only 1 digit, it is interpreted as: <b>dial number in my address book position </b><b>$number</b>. <p>So if your code is:</p>  <pre>        $modem-&gt;dial( 2, 10 );
    </pre> <p>This means: dial number in the modem internal address book (see &quot;store_number&quot; for a way to read/write address book) in position number <b>2</b> and wait for a timeout of <b>10</b> seconds.</p> </dd> 
<dt>$timeout</dt> 
<dd><b>optional</b>, default is <b>30 seconds</b>. <p>Timeout expressed in seconds to wait for the remote device to answer. Please do not expect an <b>exact</b> wait for the number of seconds you specified.</p> </dd> 
<dt>$mode</dt> 
<dd><b>optional</b>, default is &quot;DATA&quot;, as string. Allows one to specify the type of call. Can be either:</dd>
</dl> <dl> 
<dt>&quot;DATA&quot; (default)</dt> 
<dd>To perform a <b>data call</b>.</dd> 
<dt>&quot;VOICE&quot;</dt> 
<dd>To perform a <b>voice call</b>, if your device supports it. No attempt to verify whether your device can do that will be made.</dd>
</dl>  <h3><b>disconnect()</b></h3>
<p>Disconnects &quot;Device::Modem&quot; object from serial port. This method calls underlying disconnect() of &quot;Device::SerialPort&quot; object. Example:</p>

<pre>        $modem-&gt;disconnect();
</pre> <h3><b>echo()</b></h3>
<p>Enables or disables local echo of commands. This is managed automatically by &quot;Device::Modem&quot; object. Normally you should not need to worry about this. Usage:</p>

<pre>        $ok = $modem-&gt;echo( $enable )
</pre> <h3><b>hangup()</b></h3>
<p>Does what it is supposed to do. Hang up the phone thus terminating any active call. Usage:</p>

<pre>        $ok = $modem-&gt;hangup();
</pre> <h3><b>is_active()</b></h3>
<p>Can be used to check if there is a modem attached to your computer. If modem is alive and responding (on serial link, not to a remote call), is_active() returns true (1), otherwise returns false (0).</p>
<p>Test of modem activity is done through DSR (Data Set Ready) signal. If this signal is in off state, modem is probably turned off, or not working. From my tests I've found that DSR stays in &quot;on&quot; state after more or less one second I turn off my modem, so know you know that.</p>
<p>Example:</p>

<pre>        if( $modem-&gt;is_active() ) {
                # Ok!
        } else {
                # Modem turned off?
        }
</pre> <h3><b>log()</b></h3>
<p>Simple accessor to log object instanced at object creation time. Used internally. If you want to know the gory details, see &quot;Device::Modem::Log::*&quot; objects. You can also see the <b>examples</b> for how to log something without knowing all the gory details.</p>
<p>Hint: 	$modem-&gt;log-&gt;write('warning', 'ok, my log message here');</p> <h3><b>new()</b></h3>
<p>&quot;Device::Modem&quot; constructor. This takes several options. A basic example:</p>

<pre>        my $modem = Device::Modem-&gt;new( port =&gt; '/dev/ttyS0' );
</pre>
<p>if under Linux or some kind of unix machine, or</p>

<pre>        my $modem = Device::Modem-&gt;new( port =&gt; 'COM1' );
</pre>
<p>if you are using a Win32 machine.</p>
<p>This builds the &quot;Device::Modem&quot; object with all the default parameters. This should be fairly usable if you want to connect to a real modem. Note that I'm testing it with a <b>3Com US Robotics 56K Message</b> modem at <b>19200</b> baud and works ok.</p>
<p>List of allowed options:</p>
<ul> <li>&quot;port&quot; - serial port to connect to. On Unix, can be also a convenient link as <i>/dev/modem</i> (the default value). For Win32, &quot;COM1,2,3,4&quot; can be used.</li> <li>&quot;log&quot; - this specifies the method and eventually the filename for logging. Logging process with &quot;Device::Modem&quot; is controlled by <b>log plugins</b>, stored under <i>Device/Modem/Log/</i> folder. At present, there are two main plugins: &quot;Syslog&quot; and &quot;File&quot;. &quot;Syslog&quot; does not work with Win32 machines. When using &quot;File&quot; plug-in, all log information will be written to a default filename if you don't specify one yourself. The default is <i>/var/log/modem/modem.log</i>. <p>Also there is the possibility to pass a <b>custom log object</b>, if this object provides the following write() call:</p>  <pre>        $log_object-&gt;write( $loglevel, $logmessage )
    </pre> <p>You can simply pass this object (already instanced) as the &quot;log&quot; property.</p> <p>Examples:</p>  <pre>        # For Win32, default is to log in &quot;%WINBOOTDIR%/temp/modem.log&quot; file
        my $modem = Device::Modem-&gt;new( port =&gt; 'COM1' );
        # Unix, custom logfile
        my $modem = Device::Modem-&gt;new( port =&gt; '/dev/ttyS0', log =&gt; 'file,/home/neo/matrix.log' )
        # With custom log object
        my $modem = Device::modem-&gt;new( port =&gt; '/dev/ttyS0', log =&gt; My::LogObj-&gt;new() );
    </pre> </li> <li>&quot;loglevel&quot; - default logging level. One of (order of decrescent verbosity): &quot;debug&quot;, &quot;verbose&quot;, &quot;notice&quot;, &quot;info&quot;, &quot;warning&quot;, &quot;err&quot;, &quot;crit&quot;, &quot;alert&quot;, &quot;emerg&quot;.</li>
</ul> <h3><b>offhook()</b></h3>
<p>Takes the modem &quot;off hook&quot;, ready to dial. Normally you don't need to use this. Also dial() goes automatically off hook before dialing.</p> <h3><b>parse_answer()</b></h3>
<p>This method works like answer(), it accepts the same parameters, but it does not return the raw modem answer. Instead, it returns the answer string stripped of all <b>CR</b>/<b>LF</b> characters at the beginning <b>and</b> at the end.</p>
<p>parse_answer() is meant as an easy way of extracting result code (&quot;OK&quot;, &quot;ERROR&quot;, ...) and information strings that can be sent by modem in response to specific commands. Example:</p>

<pre>        &gt; AT xSHOW_MODELx&lt;CR&gt;
        US Robotics 56K Message
        OK
        &gt;
</pre>
<p>In this example, &quot;OK&quot; is the result and &quot;US Robotics 56K Message&quot; is the informational message.</p>
<p>In fact, another difference with answer() is in the return value(s). Here are some examples:</p>

<pre>        $modem-&gt;atsend( '?my_at_command?' );
        $answer = $modem-&gt;parse_answer();
</pre>
<p>where $answer is the complete response string, or:</p>

<pre>        ($result, @lines) = $modem-&gt;parse_answer();
</pre>
<p>where $result is the &quot;OK&quot; or &quot;ERROR&quot; final message and @lines is the array of information messages (one or more lines). For the <i>model</i> example, $result would hold &quot;&quot;OK&quot;&quot; and @lines would consist of only 1 line with the string &quot;&quot;US Robotics 56K Message&quot;&quot;.</p> <h3><b>port()</b></h3>
<p>Used internally. Accesses the &quot;Device::SerialPort&quot; underlying object. If you need to experiment or do low-level serial calls, you may want to access this. Please report any usage of this kind, because probably (?) it is possible to include it in a higher level method.</p>
<p>As of 1.52, port() will automatically try to reconnect if it detects a bogus underlying port object. It will reconnect with the same options used when connect()ing the first time.</p>
<p>If no connection has taken place yet, then <b>no attempt to automatically reconnect</b> will be attempted.</p> <h3><b>repeat()</b></h3>
<p>Repeats the last &quot;AT&quot; command issued. Usage:</p>

<pre>        $ok = $modem-&gt;repeat()
</pre> <h3><b>reset()</b></h3>
<p>Tries in any possible way to reset the modem to the starting state, hanging up all active calls, resending the initialization string and preparing to receive &quot;AT&quot; commands.</p> <h3><b>restore_factory_settings()</b></h3>
<p>Restores the modem default factory settings. There are normally two main &quot;profiles&quot;, two different memories for all modem settings, so you can load profile 0 and profile 1, that can be different depending on your modem manufacturer.</p>
<p>Usage:</p>

<pre>        $ok = $modem-&gt;restore_factory_settings( [$profile] )
</pre>
<p>If no $profile is supplied, 0 is assumed as default value.</p>
<p>Check on your modem hardware manual for the meaning of these <b>profiles</b>.</p> <h3><b>S_register()</b></h3>
<p>Gets or sets an <b>S register</b> value. These are some internal modem registers that hold important information that controls all modem behaviour. If you don't know what you are doing, don't use this method. Usage:</p>

<pre>        $value = $modem-&gt;S_register( $reg_number [, $new_value] );
</pre>
<p>$reg_number ranges from 0 to 99 (sure?). If no $new_value is supplied, return value is the current register value. If a $new_value is supplied (you want to set the register value), return value is the new value or &quot;undef&quot; if there was an error setting the new value.</p>
<p>&lt;!-- Qui &amp;egrave; spiegata da cani --&gt;</p>
<p>Examples:</p>

<pre>        # Get value of S7 register
        $modem-&gt;S_register(7);
        # Set value of S0 register to 0
        $modem-&gt;S_register(0, 0);
</pre> <h3><b>send_init_string()</b></h3>
<p>Sends the initialization string to the connected modem. Usage:</p>

<pre>        $ok = $modem-&gt;send_init_string( [$init_string] );
</pre>
<p>If you specified an &quot;init_string&quot; as an option to new() object constructor, that is taken by default to initialize the modem. Else you can specify $init_string parameter to use your own custom initialization string. Be careful!</p> <h3><b>status()</b></h3>
<p>Returns status of main modem signals as managed by &quot;Device::SerialPort&quot; (or &quot;Win32::SerialPort&quot;) objects. The signals reported are:</p>
<dl> 
<dt>CTS</dt> 
<dd>Clear to send</dd> 
<dt>DSR</dt> 
<dd>Data set ready</dd> 
<dt>RING</dt> 
<dd>Active if modem is ringing</dd> 
<dt>RLSD</dt> 
<dd>??? Released line ???</dd>
</dl>
<p>Return value of status() call is a hash, where each key is a signal name and each value is &gt; 0 if signal is active, 0 otherwise. Usage:</p>

<pre>        ...
        my %sig = $modem-&gt;status();
        for ('CTS','DSR','RING','RLSD') {
                print &quot;Signal $_ is &quot;, ($sig{$_} &gt; 0 ? 'on' : 'off'), &quot;\n&quot;;
        }
</pre> <h3><b>store_number()</b></h3>
<p>Store telephone number in modem internal address book, to be dialed later (see dial() method). Usage:</p>

<pre>        $ok = $modem-&gt;store_number( $position, $number )
</pre>
<p>where $position is the address book memory slot to store phone number (usually from 0 to 9), and $number is the number to be stored in the slot. Return value is true if operation was successful, false otherwise.</p> <h3><b>verbose()</b></h3>
<p>Enables or disables verbose messages. This is managed automatically by &quot;Device::Modem&quot; object. Normally you should not need to worry about this. Usage:</p>

<pre>        $ok = $modem-&gt;verbose( $enable )
</pre> <h3><b>wait()</b></h3>
<p>Waits (yea) for a given amount of time (in milliseconds). Usage:</p>

<pre>        $modem-&gt;wait( [$msecs] )
</pre>
<p>Wait is implemented via &quot;select&quot; system call. Don't know if this is really a problem on some platforms.</p> <h3><b>write_drain()</b></h3>
<p>Only a simple wrapper around &quot;Device::SerialPort::write_drain&quot; method. Disabled for Win32 platform, that doesn't have that.</p> <h2>REQUIRES</h2>
<dl> 
<dt>Device::SerialPort (Win32::SerialPort for Win32 machines)</dt> 

</dl> <h2>EXPORT</h2>
<p>None</p> <h2>TO-DO</h2>
<dl> 
<dt>AutoScan</dt> 
<dd>An AT command script with all interesting commands is run when `autoscan' is invoked, creating a `profile' of the current device, with list of supported commands, and database of brand/model-specific commands</dd> 
<dt>Serial speed auto-detect</dt> 
<dd>Now if you connect to a different baud rate than that of your modem, probably you will get no response at all. It would be nice if &quot;Device::Modem&quot; could auto-detect the speed to correctly connect at your modem.</dd> 
<dt>File transfers</dt> 
<dd>It would be nice to implement &quot;[xyz]modem&quot; like transfers between two &quot;Device::Modem&quot; objects connected with two modems.</dd>
</dl> <h2>FAQ</h2>
<p>There is a minimal FAQ document for this module online at &lt;http://www.streppone.it/cosimo/work/perl/CPAN/Device-Modem/FAQ.html&gt;</p> <h2>SUPPORT</h2>
<p>Please feel free to contact me at my e-mail address cosimo@cpan.org for any information, to resolve problems you can encounter with this module or for any kind of commercial support you may need.</p> <h2>AUTHOR</h2>
<p>Cosimo Streppone, cosimo@cpan.org</p> <h2>COPYRIGHT</h2>
<p>(C) 2002-2014 Cosimo Streppone, cosimo@cpan.org</p>
<p>This library is free software; you can only redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Device::SerialPort, Win32::SerialPort, Device::Gsm, perl</p>
