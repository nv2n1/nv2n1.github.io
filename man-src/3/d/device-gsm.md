---
title: "Device::Gsm(3)"
name: "device-gsm"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-gsm/"
description: "Device::Gsm – Perl extension to interface GSM phones / modems"
---

<p>Device::Gsm – Perl extension to interface GSM phones / modems</p> <h2>SYNOPSIS</h2>
<pre><code>  use Device::Gsm;
  my $gsm = new Device::Gsm( port =&gt; '/dev/ttyS1', pin =&gt; 'xxxx' );
  if( $gsm-&gt;connect() ) {
      print "connected!\n";
  } else {
      print "sorry, no connection with gsm phone on serial port!\n";
  }
  # Register to GSM network (you must supply PIN number in above new() call)
  # See 'assume_registered' in the new() method documentation
  $gsm-&gt;register();
  # Send quickly a short text message
  $gsm-&gt;send_sms(
      recipient =&gt; '+3934910203040',
      content   =&gt; 'Hello world! from Device::Gsm'
  );
  # Get list of Device::Gsm::Sms message objects
  # see `examples/read_messages.pl' for all the details
  my @messages = $gsm-&gt;messages();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Device::Gsm&quot; class implements basic GSM functions, network registration and SMS sending.</p>
<p>This class supports also &quot;PDU&quot; mode to send &quot;SMS&quot; messages, and should be fairly usable. In the past, I have developed and tested it under Linux RedHat 7.1 with a 16550 serial port and Siemens C35i/C45 GSM phones attached with a Siemens-compatible serial cable. After some years, I have developed and tested it with Linux Slackware 10.2 and a <b>Cambridge Silicon Radio</b> (CSR) USB bluetooth dongle, connecting to a Nokia 6600 phone.</p>
<p>Currently I don't use this software anymore. It should probably still work, but it's unlikely I will ever be able to test it with a real gsm module.</p>
<p>Feel free to contact me if you have any trouble or you are interested in improving this software.</p>
<p>If you need a way to test your gsm module or phone, and you don't mind spending an SMS, use the &quot;examples/send_to_cosimo.pl&quot; script to notify me that &quot;Device::Gsm&quot; still works and works well with your device (thanks!).</p>
<p>Over the years, I have collected hundreds of messages from all over the world :-)</p> <h2>WHY?</h2>
<p>Why would you want to use this?</p>
<p>When I started writing this software, around year 2000, I needed a practical way to automatically send tens of SMS messages through my phone.</p>
<p>Fast forward to 2016, I barely use SMS messages anymore, and you can find plenty of TCP/IP based services to send SMS messages, maybe even for free.</p>
<p>The only motivation left would be to learn how AT commands work for GSM modules. I had lots of fun learning this, but it was so many years ago, and YMMV, as they say.</p> <h2>METHODS</h2>
<p>The following documents all supported methods with simple examples of usage.</p> <h3><b>new()</b></h3>
<p>Inherited from Device::Modem. See Device::Modem documentation for more details.</p>
<p>The only mandatory argument is the &quot;port&quot; you want to use to connect to the GSM device:</p>

<pre>    my $gsm = Device::Gsm-&gt;new(
        port =&gt; '/dev/ttyS0',
    );
</pre>
<p>On some phones, you may experience problems in the GSM network registration step. For this reasons, you can pass a special &quot;assume_registered&quot; option to have Device::Gsm ignore the registration step and assume the device is already registered on the GSM network. Example:</p>

<pre>    my $gsm = Device::Gsm-&gt;new(
        port =&gt; '/dev/ttyS0',
        assume_registered =&gt; 1,
    );
</pre>
<p>If you want to send debugging information to your own log file instead of the default setting, you can:</p>

<pre>    my $gsm = Device::Gsm-&gt;new(
        port =&gt; '/dev/ttyS1',
        log =&gt; 'file,/tmp/myfile.log',
        loglevel =&gt; 'debug',  # default is 'warning'
    );
</pre> <h3><b>connect()</b></h3>
<p>This is the main call that connects to the appropriate device. After the connection has been established, you can start issuing commands. The list of accepted parameters (to be specified as hash keys and values) is the same of &quot;Device::SerialPort&quot; (or &quot;Win32::SerialPort&quot; on Windows platform), as all parameters are passed to those classes' <b>connect()</b> method.</p>
<p>The default value for &quot;baudrate&quot; parameter is 19200.</p>
<p>Example:</p>

<pre>    my $gsm = Device::Gsm-&gt;new( port=&gt;'/dev/ttyS0', log=&gt;'syslog' );
    # ...
    if( $gsm-&gt;connect(baudrate =&gt; 19200) ) {
        print &quot;Connected!&quot;;
    } else {
        print &quot;Could not connect, sorry!&quot;;
    }
    # ...
</pre> <h3><b>datetime()</b></h3>
<p>Used to get or set your phone/gsm modem date and time.</p>
<p>If called without parameters, it gets the current phone/gsm date and time in &quot;gsm&quot; format, &quot;YY/MM/DD,HH:MN:SS&quot;. For example &quot;03/12/15,22:48:59&quot; means December the 15th, at 10:48:59 PM. Example:</p>

<pre>    $datestr = $gsm-&gt;datetime();
</pre>
<p>If called with parameters, sets the current phone/gsm date and time to that of supplied value. Example:</p>

<pre>    $newdate = $gsm-&gt;datetime( time() );
</pre>
<p>where &quot;time()&quot; is the perl's builtin &quot;time()&quot; function (see &quot;perldoc -f time&quot; for details). Another variant allows one to pass a &quot;localtime&quot; array to set the correspondent datetime. Example:</p>

<pre>    $newdate = $gsm-&gt;datetime( localtime() );
</pre>
<p>(Note the list context). Again you can read the details for &quot;localtime&quot; function with &quot;perldoc -f localtime&quot;.</p>
<p>If your device does not support this command, an <b>undefined</b> value will be returned in either case.</p> <h3><b>delete_sms()</b></h3>
<p>This method deletes a message from your SIM card, given the message index number. Example:</p>

<pre>    $gsm-&gt;delete_sms(3);
</pre>
<p>An optional second parameter specifies the &quot;storage&quot;. It allows one to delete messages from gsm phone memory or sim card memory. Example:</p>

<pre>    # Deletes first message from gsm phone memory
    $gsm-&gt;delete_sms(1, 'ME');
    # Deletes 3rd message from sim card
    $gsm-&gt;delete_sms(3, 'SM');
</pre>
<p>By default, it uses the currently set storage, via the &quot;storage()&quot; method.</p> <h3><b>forward()</b></h3>
<p>Sets call forwarding. Accepts three arguments: reason, mode and number. Reason can be the string &quot;unconditional&quot;, &quot;busy&quot;, &quot;no reply&quot; and &quot;unreachable&quot;. Mode can be the string &quot;disable&quot;, &quot;enable&quot;, &quot;query&quot;, &quot;register&quot;, &quot;erase&quot;.</p>
<p>Example:</p>

<pre>    # Set unconditional call forwarding to +47 123456789
    $gsm-&gt;forward('unconditional','register','+47123456789');
    # Erase unconditional call forwarding
    $gsm-&gt;forward('unconditional','erase');
</pre> <h3><b>hangup()</b></h3>
<p>Hangs up the phone, terminating the active calls, if any. This method has been never tested on real &quot;live&quot; conditions, but it needs to be specialized for GSM phones, because it relies on &quot;+HUP&quot; GSM command. Example:</p>

<pre>    $gsm-&gt;hangup();
</pre> <h3><b>imei()</b></h3>
<p>Returns the device own IMEI number (<b>International Mobile Station Equipment Identity</b>).</p>
<p>This identifier is numeric and is supposed to be unique among all GSM mobile devices and phones. Example:</p>

<pre>    my $imei = $gsm-&gt;imei();
</pre> <h3><b>manufacturer()</b></h3>
<p>Returns the device manufacturer, usually only the first word (example: &quot;Nokia&quot;, &quot;Siemens&quot;, &quot;Falcom&quot;, ...). Example:</p>

<pre>    my $man_name = $gsm-&gt;manufacturer();
    if( $man_name eq 'Nokia' ) {
        print &quot;We have a nokia phone...&quot;;
    } else {
        print &quot;We have a $man_name phone...&quot;;
    }
</pre> <h3><b>messages()</b></h3>
<p>This method is a somewhat unstable and subject to change, but for now it seems to work. It is meant to extract all text SMS messages stored on your SIM card or gsm phone. In list context, it returns a list of messages (or undefined value if no message or errors), every message being a &quot;Device::Gsm::Sms&quot; object.</p>
<p>The only parameter specifies the &quot;storage&quot; where you want to read the messages, and can assume some of the following values (but check your phone/modem manual for special manufacturer values):</p>
<dl> 
<dt>&quot;ME&quot;</dt> 
<dd>Means gsm phone <b>ME</b>mory</dd> 
<dt>&quot;MT&quot;</dt> 
<dd>Means gsm phone <b>ME</b>mory on Nokia phones?</dd> 
<dt>&quot;SM&quot;</dt> 
<dd>Means <b>S</b>im card <b>M</b>emory (default value)</dd>
</dl>
<p>Example:</p>

<pre>    my $gsm = Device::Gsm-&gt;new();
    $gsm-&gt;connect(port=&gt;'/dev/ttyS0') or die &quot;Can't connect!&quot;;
    for( $gsm-&gt;messages('SM') )
    {
        print $_-&gt;sender(), ': ', $_-&gt;content(), &quot;\n&quot;;
    }
</pre> <h3><b>mode()</b></h3>
<p>Sets the device GSM command mode. Accepts one parameter to set the new mode that can be the string &quot;text&quot; or &quot;pdu&quot;. Example:</p>

<pre>    # Set text mode
    $gsm-&gt;mode('text');
    
    # Set pdu mode
    $gsm-&gt;mode('pdu');
</pre> <h3><b>model()</b></h3>
<p>Returns phone/device model name or number. Example:</p>

<pre>    my $model = $gsm-&gt;model();
</pre>
<p>For example, for Siemens C45, $model holds &quot;C45&quot;; for Nokia 6600, $model holds 6600.</p> <h3><b>network()</b></h3>
<p>Returns the current registered or preferred GSM network operator. Example:</p>

<pre>    my $net_name = $gsm-&gt;network();
    # Returns 'Wind Telecom Spa'
    my($net_name, $net_code) = $gsm-&gt;network();
    # Returns ('Wind Telecom Spa', '222 88')
</pre>
<p>This obviously varies depending on country and network operator. For me now, it holds &quot;Wind Telecomunicazioni SpA&quot;. It is not guaranteed that the mobile phone returns the decoded network name. It can also return a gsm network code, like &quot;222 88&quot;. In this case, an attempt to decode the network name is made.</p>
<p>Be sure to call the &quot;network()&quot; method when already registered to gsm network. See &quot;register()&quot; method.</p> <h3><b>signal_quality()</b></h3>
<p>Returns the measure of signal quality expressed in dBm units, where near to zero is better. An example value is -91 dBm, and reported value is &quot;-91&quot;. Values should range from -113 to -51 dBm, where -113 is the minimum signal quality and -51 is the theoretical maximum quality.</p>

<pre>    my $level = $gsm-&gt;signal_quality();
</pre>
<p>If signal quality can't be read or your device does not support this command, an <b>undefined</b> value will be returned.</p> <h3><b>software_version()</b></h3>
<p>Returns the device firmware version, as stored by the manufacturer. Example:</p>

<pre>    my $rev = $gsm-&gt;software_revision();
</pre>
<p>For example, for my Siemens C45, $rev holds 06.</p> <h3><b>storage()</b></h3>
<p>Allows getting/setting the current sms storage, that is where the sms messages are saved, either the sim card or gsm phone memory. Phones/modems that do not support this feature (implemented by &quot;+CPMS&quot; AT command won't be affected by this method.</p>

<pre>    my @msg;
    my $storage = $gsm-&gt;storage();
    print &quot;Current storage is $storage\n&quot;;
    # Read all messages on sim card
    $gsm-&gt;storage('SM');
    @msg = $gsm-&gt;messages();
    # Read messages from gsm phone memory
    $gsm-&gt;storage('ME');
    push @msg, $gsm-&gt;messages();
</pre> <h3><b>test_command()</b></h3>
<p>This method queries the device to know if a specific AT GSM command is supported. This is used only with GSM commands (those with &quot;AT+&quot; prefix). For example, if I want to know if my device supports the &quot;AT+GXXX&quot; command:</p>

<pre>    my $gsm = Device::Gsm-&gt;new( port =&gt; '/dev/myport' );
    ...
    if( $gsm-&gt;test_command('GXXX') ) {
        # Ok, command is supported
    } else {
        # Nope, no GXXX command
    }
</pre>
<p>Note that if you omit the starting &quot;+&quot; character, it is automatically added. You can also test commands like &quot;^SNBR&quot; or the like, without &quot;+&quot; char being added.</p>
<p>This method caches the results of the test to use in future tests (at least until the next &quot;connect()&quot; or &quot;disconnect()&quot; is executed).</p> <h3><b>register()</b></h3>
<p>&quot;Registering&quot; on the GSM network is what happens when you turn on your mobile phone or GSM equipment and the device tries to reach the GSM operator network. If your device requires a <b>PIN</b> number, it is used here (but remember to supply the &quot;pin&quot; parameter in <b>new()</b> object constructor for this to work.</p>
<p>Registration can take some seconds, don't worry for the wait. After that, you are ready to send your SMS messages or do some voice calls. Normally you don't need to call <b>register()</b> explicitly because it is done automatically for you when/if needed.</p>
<p>If return value is true, registration was successful, otherwise there is something wrong; probably you supplied the wrong PIN code or network unreachable.</p> <h3><b>send_sms()</b></h3>
<p>Obviously, this sends out SMS text messages. I should warn you that <b>you cannot send</b> (for now) MMS, ringtone, smart, ota messages of any kind with this method.</p>
<p>Send out an SMS message quickly:</p>

<pre>    my $sent = $gsm-&gt;send_sms(
        content   =&gt; 'Hello, world!',   # SMS text
        recipient =&gt; '+99000123456',    # recipient phone number
    );
    if( $sent ) {
        print &quot;OK!&quot;;
    } else {
        print &quot;Troubles...&quot;;
    }
</pre>
<p>The allowed parameters to <b>send_sms()</b> are:</p>
<dl> 
<dt>&quot;class&quot;</dt> 
<dd>Class parameter can assume two values: &quot;normal&quot; and &quot;flash&quot;. Flash (or class zero) messages are particular because they are immediately displayed (without user confirm) and never stored on phone memory, while &quot;normal&quot; is the default.</dd> 
<dt>&quot;content&quot;</dt> 
<dd>This is the text you want to send, consisting of max 160 chars if you use <b>PDU</b> mode and 140 (?) if in <b>text</b> mode (more on this later).</dd> 
<dt>&quot;mode&quot;</dt> 
<dd>Can assume two values (case insensitive): &quot;pdu&quot; and &quot;text&quot;. &quot;PDU&quot; means <b>Protocol Data Unit</b> and it is a sort of <b>binary</b> encoding of commands, to save time/space, while &quot;text&quot; is the normal GSM commands text mode. <p>Recent mobile phones and GSM equipment surely have support for &quot;PDU&quot; mode. Older OEM modules (like Falcom Swing, for example) don't have PDU mode, but only text mode. It is just a matter of trying.</p> </dd> 
<dt>&quot;recipient&quot;</dt> 
<dd>Phone number of message recipient</dd> 
<dt>&quot;status_report&quot;</dt> 
<dd>If present with a true value, it enables sending of SMS messages (only for PDU mode, text mode SMS won't be influenced by this parameter) with the status report, also known as delivery report, that is a short message that reports the status of your sent message. Usually this is only available if your mobile company supports this feature, and probably you will be charged a small amount for this service. <p>More information on this would be welcome.</p> </dd>
</dl> <h3><b>service_center()</b></h3>
<p>If called without parameters, returns the actual SMS Service Center phone number. This is the number your phone automatically calls when receiving and sending SMS text messages, and your network operator should tell you what this number is.</p>
<p>Example:</p>

<pre>    my $gsm = Device::Gsm-&gt;new( port =&gt; 'COM1' );
    $gsm-&gt;connect() or die &quot;Can't connect&quot;;
    $srv_cnt = $gsm-&gt;service_center();
    print &quot;My service center number is: $srv_cnt\n&quot;;
</pre>
<p>If you want to set or change this number (if used improperly this can disable sending of SMS messages, so be warned!), you can try something like:</p>

<pre>    my $ok = $gsm-&gt;service_center('+99001234567');
    print &quot;Service center changed!\n&quot; if $ok;
</pre> <h2>REQUIRES</h2>
<ul> <li>Device::Modem, which in turn requires</li> <li>Device::SerialPort (or Win32::SerialPort on Windows machines)</li>
</ul> <h2>EXPORT</h2>
<p>None</p> <h2>TROUBLESHOOTING</h2>
<p>If you experience problems, please double check:</p>
<dl> 
<dt>Device permissions</dt> 
<dd>Maybe you don't have necessary permissions to access your serial, irda or bluetooth port device. Try executing your script as root, or try, if you don't mind, &quot;chmod a+rw /dev/ttyS1&quot; (or whatever device you use instead of &quot;/dev/ttyS1&quot;).</dd> 
<dt>Connection speed</dt> 
<dd>Try switching &quot;baudrate&quot; parameter from 19200 (the default value) to 9600 or viceversa. This one is the responsible of 80% of the problems, because there is no baudrate auto-detection.</dd> 
<dt>Device autoscan</dt> 
<dd>If all else fails, please use the <b>autoscan</b> utility in the &quot;bin/&quot; folder of the &quot;Device::Gsm&quot; distribution. Try running this autoscan utility and examine the log file produced in the current directory. <p>If you lose any hope, send me this log file so I can eventually have any clue about the problem / failure.</p> <p>Also this is a profiling tool, to know which commands are supported by your device, so please send me profiles of your devices, so I can add better support for all devices in the future!</p> </dd>
</dl> <h2>TO-DO</h2>
<dl> 
<dt>Spooler</dt> 
<dd>Build a simple spooler program that sends all SMS stored in a special queue (that could be a simple filesystem folder).</dd> 
<dt>Validity Period</dt> 
<dd>Support &quot;validity&quot; period option on SMS sending. Tells how much time the SMS Service Center must hold the SMS for delivery when not received.</dd>
</dl> <h2>AUTHOR</h2>
<p>Cosimo Streppone, cosimo@cpan.org</p> <h2>SEE ALSO</h2>
<p>Device::Modem, Device::SerialPort, Win32::SerialPort, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>
