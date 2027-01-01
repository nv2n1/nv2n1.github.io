---
title: "Device::SerialPort(3)"
name: "device-serialport"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-serialport/"
description: "Device::SerialPort – Linux/POSIX emulation of Win32::SerialPort functions."
---

<p>Device::SerialPort – Linux/POSIX emulation of Win32::SerialPort functions.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Device::SerialPort qw( :PARAM :STAT 0.07 );</code></pre><h3>Constructors</h3><pre><code>  # $lockfile is optional
  $PortObj = new Device::SerialPort ($PortName, $quiet, $lockfile)
       || die "Can't open $PortName: $!\n";
  $PortObj = start Device::SerialPort ($Configuration_File_Name)
       || die "Can't start $Configuration_File_Name: $!\n";
  $PortObj = tie (*FH, 'Device::SerialPort', $Configuration_File_Name)
       || die "Can't tie using $Configuration_File_Name: $!\n";</code></pre><h3>Configuration Utility Methods</h3><pre><code>  $PortObj-&gt;alias("MODEM1");
  $PortObj-&gt;save($Configuration_File_Name)
       || warn "Can't save $Configuration_File_Name: $!\n";
  # currently optional after new, POSIX version expected to succeed
  $PortObj-&gt;write_settings;
  # rereads file to either return open port to a known state
  # or switch to a different configuration on the same port
  $PortObj-&gt;restart($Configuration_File_Name)
       || warn "Can't reread $Configuration_File_Name: $!\n";
  # "app. variables" saved in $Configuration_File, not used internally
  $PortObj-&gt;devicetype('none');     # CM11, CM17, 'weeder', 'modem'
  $PortObj-&gt;hostname('localhost');  # for socket-based implementations
  $PortObj-&gt;hostaddr(0);            # false unless specified
  $PortObj-&gt;datatype('raw');        # in case an application needs_to_know
  $PortObj-&gt;cfg_param_1('none');    # null string '' hard to save/restore
  $PortObj-&gt;cfg_param_2('none');    # 3 spares should be enough for now
  $PortObj-&gt;cfg_param_3('none');    # one may end up as a log file path
  # test suite use only
  @necessary_param = Device::SerialPort-&gt;set_test_mode_active(1);
  # exported by :PARAM
  nocarp || carp "Something fishy";
  $a = SHORTsize;                       # 0xffff
  $a = LONGsize;                        # 0xffffffff
  $answer = yes_true("choice");         # 1 or 0
  OS_Error unless ($API_Call_OK);       # prints error</code></pre><h3>Configuration Parameter Methods</h3><pre><code>  # most methods can be called two ways:
  $PortObj-&gt;handshake("xoff");           # set parameter
  $flowcontrol = $PortObj-&gt;handshake;    # current value (scalar)
  # The only "list context" method calls from Win32::SerialPort
  # currently supported are those for baudrate, parity, databits,
  # stopbits, and handshake (which only accept specific input values).
  @handshake_opts = $PortObj-&gt;handshake; # permitted choices (list)
  # similar
  $PortObj-&gt;baudrate(9600);
  $PortObj-&gt;parity("odd");
  $PortObj-&gt;databits(8);
  $PortObj-&gt;stopbits(1);        # POSIX does not support 1.5 stopbits
  # these are essentially dummies in POSIX implementation
  # the calls exist to support compatibility
  $PortObj-&gt;buffers(4096, 4096);        # returns (4096, 4096)
  @max_values = $PortObj-&gt;buffer_max;   # returns (4096, 4096)
  $PortObj-&gt;reset_error;                # returns 0
  # true/false parameters (return scalar context only)
  # parameters exist, but message processing not yet fully implemented
  $PortObj-&gt;user_msg(ON);       # built-in instead of warn/die above
  $PortObj-&gt;error_msg(ON);      # translate error bitmasks and carp
  $PortObj-&gt;parity_enable(F);   # faults during input
  $PortObj-&gt;debug(0);
  # true/false capabilities (read only)
  # most are just constants in the POSIX case
  $PortObj-&gt;can_baud;                   # 1
  $PortObj-&gt;can_databits;               # 1
  $PortObj-&gt;can_stopbits;               # 1
  $PortObj-&gt;can_dtrdsr;                 # 1
  $PortObj-&gt;can_handshake;              # 1
  $PortObj-&gt;can_parity_check;           # 1
  $PortObj-&gt;can_parity_config;          # 1
  $PortObj-&gt;can_parity_enable;          # 1
  $PortObj-&gt;can_rlsd;                   # 0 currently
  $PortObj-&gt;can_16bitmode;              # 0 Win32-specific
  $PortObj-&gt;is_rs232;                   # 1
  $PortObj-&gt;is_modem;                   # 0 Win32-specific
  $PortObj-&gt;can_rtscts;                 # 1
  $PortObj-&gt;can_xonxoff;                # 1
  $PortObj-&gt;can_xon_char;               # 1 use stty
  $PortObj-&gt;can_spec_char;              # 0 use stty
  $PortObj-&gt;can_interval_timeout;       # 0 currently
  $PortObj-&gt;can_total_timeout;          # 1 currently
  $PortObj-&gt;can_ioctl;                  # automatically detected
  $PortObj-&gt;can_status;                 # automatically detected
  $PortObj-&gt;can_write_done;             # automatically detected
  $PortObj-&gt;can_modemlines;     # automatically detected
  $PortObj-&gt;can_wait_modemlines;# automatically detected
  $PortObj-&gt;can_intr_count;             # automatically detected
  $PortObj-&gt;can_arbitrary_baud; # automatically detected</code></pre><h3>Operating Methods</h3><pre><code>  ($count_in, $string_in) = $PortObj-&gt;read($InBytes);
  warn "read unsuccessful\n" unless ($count_in == $InBytes);
  $count_out = $PortObj-&gt;write($output_string);
  warn "write failed\n"         unless ($count_out);
  warn "write incomplete\n"     if ( $count_out != length($output_string) );
  if ($string_in = $PortObj-&gt;input) { PortObj-&gt;write($string_in); }
     # simple echo with no control character processing
  if ($PortObj-&gt;can_wait_modemlines) {
    $rc = $PortObj-&gt;wait_modemlines( MS_RLSD_ON );
    if (!$rc) { print "carrier detect changed\n"; }
  }
  if ($PortObj-&gt;can_modemlines) {
    $ModemStatus = $PortObj-&gt;modemlines;
    if ($ModemStatus &amp; $PortObj-&gt;MS_RLSD_ON) { print "carrier detected\n"; }
  }
  if ($PortObj-&gt;can_intr_count) {
    $count = $PortObj-&gt;intr_count();
    print "got $count interrupts\n";
  }
  if ($PortObj-&gt;can_arbitrary_baud) {
    print "this port can set arbitrary baud rates\n";
  }
  ($BlockingFlags, $InBytes, $OutBytes, $ErrorFlags) = $PortObj-&gt;status;
      # same format for compatibility. Only $InBytes and $OutBytes are
      # currently returned (on linux). Others are 0.
      # Check return value of "can_status" to see if this call is valid.
  ($done, $count_out) = $PortObj-&gt;write_done(0);
     # POSIX defaults to background write. Currently $count_out always 0.
     # $done set when hardware finished transmitting and shared line can
     # be released for other use. Ioctl may not work on all OSs.
     # Check return value of "can_write_done" to see if this call is valid.
  $PortObj-&gt;write_drain;  # POSIX alternative to Win32 write_done(1)
                          # set when software is finished transmitting
  $PortObj-&gt;purge_all;
  $PortObj-&gt;purge_rx;
  $PortObj-&gt;purge_tx;
      # controlling outputs from the port
  $PortObj-&gt;dtr_active(T);              # sends outputs direct to hardware
  $PortObj-&gt;rts_active(Yes);            # return status of ioctl call
                                        # return undef on failure
  $PortObj-&gt;pulse_break_on($milliseconds); # off version is implausible
  $PortObj-&gt;pulse_rts_on($milliseconds);
  $PortObj-&gt;pulse_rts_off($milliseconds);
  $PortObj-&gt;pulse_dtr_on($milliseconds);
  $PortObj-&gt;pulse_dtr_off($milliseconds);
      # sets_bit, delays, resets_bit, delays
      # returns undef if unsuccessful or ioctls not implemented
  $PortObj-&gt;read_const_time(100);       # const time for read (milliseconds)
  $PortObj-&gt;read_char_time(5);          # avg time between read char
  $milliseconds = $PortObj-&gt;get_tick_count;</code></pre><h3>Methods used with Tied FileHandles</h3><pre><code>  $PortObj = tie (*FH, 'Device::SerialPort', $Configuration_File_Name)
       || die "Can't tie: $!\n";             ## TIEHANDLE ##
  print FH "text";                           ## PRINT     ##
  $char = getc FH;                           ## GETC      ##
  syswrite FH, $out, length($out), 0;        ## WRITE     ##
  $line = &lt;FH&gt;;                              ## READLINE  ##
  @lines = &lt;FH&gt;;                             ## READLINE  ##
  printf FH "received: %s", $line;           ## PRINTF    ##
  read (FH, $in, 5, 0) or die "$!";          ## READ      ##
  sysread (FH, $in, 5, 0) or die "$!";       ## READ      ##
  close FH || warn "close failed";           ## CLOSE     ##
  undef $PortObj;
  untie *FH;                                 ## DESTROY   ##
  $PortObj-&gt;linesize(10);                    # with READLINE
  $PortObj-&gt;lastline("_GOT_ME_");            # with READLINE, list only
      ## with PRINT and PRINTF, return previous value of separator
  $old_ors = $PortObj-&gt;output_record_separator("RECORD");
  $old_ofs = $PortObj-&gt;output_field_separator("COMMA");</code></pre><h3>Destructors</h3><pre><code>  $PortObj-&gt;close || warn "close failed";
      # release port to OS - needed to reopen
      # close will not usually DESTROY the object
      # also called as: close FH || warn "close failed";
  undef $PortObj;
      # preferred unless reopen expected since it triggers DESTROY
      # calls $PortObj-&gt;close but does not confirm success
      # MUST precede untie - do all three IN THIS SEQUENCE before re-tie.
  untie *FH;</code></pre><h3>Methods for I/O Processing</h3><pre><code>  $PortObj-&gt;are_match("text", "\n");    # possible end strings
  $PortObj-&gt;lookclear;                  # empty buffers
  $PortObj-&gt;write("Feed Me:");          # initial prompt
  $PortObj-&gt;is_prompt("More Food:");    # not implemented
  my $gotit = "";
  until ("" ne $gotit) {
      $gotit = $PortObj-&gt;lookfor;       # poll until data ready
      die "Aborted without match\n" unless (defined $gotit);
      sleep 1;                          # polling sample time
  }
  printf "gotit = %s\n", $gotit;                # input BEFORE the match
  my ($match, $after, $pattern, $instead) = $PortObj-&gt;lastlook;
      # input that MATCHED, input AFTER the match, PATTERN that matched
      # input received INSTEAD when timeout without match
  printf "lastlook-match = %s  -after = %s  -pattern = %s\n",
                           $match,      $after,        $pattern;
  $gotit = $PortObj-&gt;lookfor($count);   # block until $count chars received
  $PortObj-&gt;are_match("-re", "pattern", "text");
      # possible match strings: "pattern" is a regular expression,
      #                         "text" is a literal string</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an object-based user interface essentially identical to the one provided by the Win32::SerialPort module.</p> <h3>Initialization</h3>
<p>The primary constructor is <b>new</b> with either a <i>PortName</i>, or a <i>Configuretion File</i> specified. With a <i>PortName</i>, this will open the port and create the object. The port is not yet ready for read/write access. First, the desired <i>parameter settings</i> must be established. Since these are tuning constants for an underlying hardware driver in the Operating System, they are all checked for validity by the methods that set them. The <b>write_settings</b> method updates the port (and will return True under POSIX). Ports are opened for binary transfers. A separate &quot;binmode&quot; is not needed.</p>

<pre>  $PortObj = new Device::SerialPort ($PortName, $quiet, $lockfile)
       || die &quot;Can't open $PortName: $!\n&quot;;
</pre>
<p>The $quiet parameter is ignored and is only there for compatibility with Win32::SerialPort. The $lockfile parameter is optional. It will attempt to create a file (containing just the current process id) at the location specified. This file will be automatically deleted when the $PortObj is no longer used (by DESTROY). You would usually request $lockfile with $quiet true to disable messages while attempting to obtain exclusive ownership of the port via the lock. Lockfiles are experimental in Version 0.07. They are intended for use with other applications. No attempt is made to resolve port aliases (/dev/modem == /dev/ttySx) or to deal with login processes such as getty and uugetty.</p>
<p>Using a <i>Configuration File</i> with <b>new</b> or by using second constructor, <b>start</b>, scripts can be simplified if they need a constant setup. It executes all the steps from <b>new</b> to <b>write_settings</b> based on a previously saved configuration. This constructor will return &quot;undef&quot; on a bad configuration file or failure of a validity check. The returned object is ready for access. This is new and experimental for Version 0.055.</p>

<pre>  $PortObj2 = start Device::SerialPort ($Configuration_File_Name)
       || die;
</pre>
<p>The third constructor, <b>tie</b>, will combine the <b>start</b> with Perl's support for tied FileHandles (see <i>perltie</i>). Device::SerialPort will implement the complete set of methods: TIEHANDLE, PRINT, PRINTF, WRITE, READ, GETC, READLINE, CLOSE, and DESTROY. Tied FileHandle support is new with Version 0.04 and the READ and READLINE methods were added in Version 0.06. In &quot;scalar context&quot;, READLINE sets <b>stty_icanon</b> to do character processing and calls <b>lookfor</b>. It restores <b>stty_icanon</b> after the read. In &quot;list context&quot;, READLINE does Canonical (line) reads if <b>stty_icanon</b> is set or calls <b>streamline</b> if it is not. (<b>stty_icanon</b> is not altered). The <b>streamline</b> choice allows duplicating the operation of Win32::SerialPort for cross-platform scripts.</p>
<p>The implementation attempts to mimic STDIN/STDOUT behaviour as closely as possible: calls block until done and data strings that exceed internal buffers are divided transparently into multiple calls. In Version 0.06, the output separators $, and &quot;$\&quot; are also applied to PRINT if set. The <b>output_record_separator</b> and <b>output_field_separator</b> methods can set <i>Port-FileHandle-Specific</i> versions of $, and &quot;$\&quot; if desired. Since PRINTF is treated internally as a single record PRINT, &quot;$\&quot; will be applied. Output separators are not applied to WRITE (called as &quot;syswrite FH, $scalar, $length, [$offset]&quot;). The input_record_separator $/ is not explicitly supported - but an identical function can be obtained with a suitable <b>are_match</b> setting.</p>

<pre>  $PortObj2 = tie (*FH, 'Device::SerialPort', $Configuration_File_Name)
       || die;
</pre>
<p>The tied FileHandle methods may be combined with the Device::SerialPort methods for <b>read, input</b>, and <b>write</b> as well as other methods. The typical restrictions against mixing <b>print</b> with <b>syswrite</b> do not apply. Since both <b>(tied) read</b> and <b>sysread</b> call the same &quot;$ob-&gt;READ&quot; method, and since a separate &quot;$ob-&gt;read&quot; method has existed for some time in Device::SerialPort, you should always use <b>sysread</b> with the tied interface (when it is implemented).</p>
<p>Certain parameters <i>SHOULD</i> be set before executing <b>write_settings</b>. Others will attempt to deduce defaults from the hardware or from other parameters. The <i>Required</i> parameters are:</p>
<dl> 
<dt>baudrate</dt> 
<dd>Any legal value.</dd> 
<dt>parity</dt> 
<dd>One of the following: &quot;none&quot;, &quot;odd&quot;, &quot;even&quot;. <p>By default, incoming parity is not checked. This mimics the behavior of most terminal programs (like &quot;minicom&quot;). If you need parity checking enabled, please use the &quot;stty_inpck&quot; and &quot;stty_istrip&quot; functions.</p> </dd> 
<dt>databits</dt> 
<dd>An integer from 5 to 8.</dd> 
<dt>stopbits</dt> 
<dd>Legal values are 1 and 2.</dd> 
<dt>handshake</dt> 
<dd>One of the following: &quot;none&quot;, &quot;rts&quot;, &quot;xoff&quot;.</dd>
</dl>
<p>Some individual parameters (eg. baudrate) can be changed after the initialization is completed. These will be validated and will update the <i>serial driver</i> as required. The <b>save</b> method will write the current parameters to a file that <b>start, tie,</b> and <b>restart</b> can use to reestablish a functional setup.</p>

<pre>  $PortObj = new Win32::SerialPort ($PortName, $quiet)
       || die &quot;Can't open $PortName: $^E\n&quot;;    # $quiet is optional
  $PortObj-&gt;user_msg(ON);
  $PortObj-&gt;databits(8);
  $PortObj-&gt;baudrate(9600);
  $PortObj-&gt;parity(&quot;none&quot;);
  $PortObj-&gt;stopbits(1);
  $PortObj-&gt;handshake(&quot;rts&quot;);
  $PortObj-&gt;write_settings || undef $PortObj;
  $PortObj-&gt;save($Configuration_File_Name);
  $PortObj-&gt;baudrate(300);
  $PortObj-&gt;restart($Configuration_File_Name);  # back to 9600 baud
  $PortObj-&gt;close || die &quot;failed to close&quot;;
  undef $PortObj;                               # frees memory back to perl
</pre> <h3>Configuration Utility Methods</h3>
<p>Use <b>alias</b> to convert the name used by &quot;built-in&quot; messages.</p>

<pre>  $PortObj-&gt;alias(&quot;MODEM1&quot;);
</pre>
<p>Starting in Version 0.07, a number of <i>Application Variables</i> are saved in <b>$Configuration_File</b><b></b>. These parameters are not used internally. But methods allow setting and reading them. The intent is to facilitate the use of separate <i>configuration scripts</i> to create the files. Then an application can use <b>start</b> as the Constructor and not bother with command line processing or managing its own small configuration file. The default values and number of parameters is subject to change.</p>

<pre>  $PortObj-&gt;devicetype('none'); 
  $PortObj-&gt;hostname('localhost');  # for socket-based implementations
  $PortObj-&gt;hostaddr(0);            # a &quot;false&quot; value
  $PortObj-&gt;datatype('raw');        # 'record' is another possibility
  $PortObj-&gt;cfg_param_1('none');
  $PortObj-&gt;cfg_param_2('none');    # 3 spares should be enough for now
  $PortObj-&gt;cfg_param_3('none');
</pre> <h3>Configuration and Capability Methods</h3>
<p>The Win32 Serial Comm API provides extensive information concerning the capabilities and options available for a specific port (and instance). This module will return suitable responses to facilitate porting code from that environment.</p>
<p>The <b>get_tick_count</b> method is a clone of the <b><i>Win32::GetTickCount()</i></b><i></i> function. It matches a corresponding method in <i>Win32::CommPort</i>. It returns time in milliseconds - but can be used in cross-platform scripts.</p>
<p>Binary selections will accept as <i>true</i> any of the following: &quot;(&quot;YES&quot;, &quot;Y&quot;, &quot;ON&quot;, &quot;TRUE&quot;, &quot;T&quot;, &quot;1&quot;, 1)&quot; (upper/lower/mixed case) Anything else is <i>false</i>.</p>
<p>There are a large number of possible configuration and option parameters. To facilitate checking option validity in scripts, most configuration methods can be used in two different ways:</p>
<dl> 
<dt>method called with an argument</dt> 
<dd>The parameter is set to the argument, if valid. An invalid argument returns <i>false</i> (undef) and the parameter is unchanged. The function will also <i>carp</i> if <b>$user_msg</b><b></b> is <i>true</i>. The port will be updated immediately if allowed (an automatic <b>write_settings</b> is called).</dd> 
<dt>method called with no argument in scalar context</dt> 
<dd>The current value is returned. If the value is not initialized either directly or by default, return &quot;undef&quot; which will parse to <i>false</i>. For binary selections (true/false), return the current value. All current values from &quot;multivalue&quot; selections will parse to <i>true</i>.</dd> 
<dt>method called with no argument in list context</dt> 
<dd>Methods which only accept a limited number of specific input values return a list consisting of all acceptable choices. The null list &quot;(undef)&quot; will be returned for failed calls in list context (e.g. for an invalid or unexpected argument). Only the baudrate, parity, databits, stopbits, and handshake methods currently support this feature.</dd>
</dl> <h3>Operating Methods</h3>
<p>Version 0.04 adds <b>pulse</b> methods for the <i>RTS, BREAK, and DTR</i> bits. The <b>pulse</b> methods assume the bit is in the opposite state when the method is called. They set the requested state, delay the specified number of milliseconds, set the opposite state, and again delay the specified time. These methods are designed to support devices, such as the X10 &quot;FireCracker&quot; control and some modems, which require pulses on these lines to signal specific events or data. Timing for the <i>active</i> part of <b>pulse_break_on</b> is handled by <b><i>POSIX::tcsendbreak</i></b><i>(0)</i>, which sends a 250-500 millisecond BREAK pulse. It is <i>NOT</i> guaranteed to block until done.</p>

<pre>  $PortObj-&gt;pulse_break_on($milliseconds);
  $PortObj-&gt;pulse_rts_on($milliseconds);
  $PortObj-&gt;pulse_rts_off($milliseconds);
  $PortObj-&gt;pulse_dtr_on($milliseconds);
  $PortObj-&gt;pulse_dtr_off($milliseconds);
</pre>
<p>In Version 0.05, these calls and the <b>rts_active</b> and <b>dtr_active</b> calls verify the parameters and any required <i>ioctl constants</i>, and return &quot;undef&quot; unless the call succeeds. You can use the <b>can_ioctl</b> method to see if the required constants are available. On Version 0.04, the module would not load unless <i>asm/termios.ph</i> was found at startup.</p> <h3>Stty Shortcuts</h3>
<p>Version 0.06 adds primitive methods to modify port parameters that would otherwise require a &quot;system(&quot;stty...&quot;);&quot; command. These act much like the identically-named methods in Win32::SerialPort. However, they are initialized from &quot;current stty settings&quot; when the port is opened rather than from defaults. And like <i>stty settings</i>, they are passed to the serial driver and apply to all operations rather than only to I/O processed via the <b>lookfor</b> method or the <i>tied FileHandle</i> methods. Each returns the current setting for the parameter. There are no &quot;global&quot; or &quot;combination&quot; parameters - you still need system(&quot;stty...&quot;) for that.</p>
<p>The methods which handle CHAR parameters set and return values as ord(CHAR). This corresponds to the settings in the <i>POSIX termios cc_field array</i>. You are unlikely to actually want to modify most of these. They reflect the special characters which can be set by <i>stty</i>.</p>

<pre>  $PortObj-&gt;is_xon_char($num_char);     # VSTART (stty start=.)
  $PortObj-&gt;is_xoff_char($num_char);    # VSTOP
  $PortObj-&gt;is_stty_intr($num_char);    # VINTR
  $PortObj-&gt;is_stty_quit($num_char);    # VQUIT
  $PortObj-&gt;is_stty_eof($num_char);     # VEOF
  $PortObj-&gt;is_stty_eol($num_char);     # VEOL
  $PortObj-&gt;is_stty_erase($num_char);   # VERASE
  $PortObj-&gt;is_stty_kill($num_char);    # VKILL
  $PortObj-&gt;is_stty_susp($num_char);    # VSUSP
</pre>
<p>Binary settings supported by POSIX will return 0 or 1. Several parameters settable by <i>stty</i> do not yet have shortcut methods. Contact me if you need one that is not supported. These are the common choices. Try &quot;man stty&quot; if you are not sure what they do.</p>

<pre>  $PortObj-&gt;stty_echo;
  $PortObj-&gt;stty_echoe;
  $PortObj-&gt;stty_echok;
  $PortObj-&gt;stty_echonl;
  $PortObj-&gt;stty_ignbrk;
  $PortObj-&gt;stty_istrip;
  $PortObj-&gt;stty_inpck;
  $PortObj-&gt;stty_parmrk;
  $PortObj-&gt;stty_ignpar;
  $PortObj-&gt;stty_icrnl;
  $PortObj-&gt;stty_igncr;
  $PortObj-&gt;stty_inlcr;
  $PortObj-&gt;stty_opost;
  $PortObj-&gt;stty_isig;
  $PortObj-&gt;stty_icanon;
</pre>
<p>The following methods require successfully loading <i>ioctl constants</i>. They will return &quot;undef&quot; if the needed constants are not found. But the method calls may still be used without syntax errors or warnings even in that case.</p>

<pre>  $PortObj-&gt;stty_ocrlf;
  $PortObj-&gt;stty_onlcr;
  $PortObj-&gt;stty_echoke;
  $PortObj-&gt;stty_echoctl;
</pre> <h3>Lookfor and I/O Processing</h3>
<p>Some communications programs have a different need - to collect (or discard) input until a specific pattern is detected. For lines, the pattern is a line-termination. But there are also requirements to search for other strings in the input such as &quot;username:&quot; and &quot;password:&quot;. The <b>lookfor</b> method provides a consistent mechanism for solving this problem. It searches input character-by-character looking for a match to any of the elements of an array set using the <b>are_match</b> method. It returns the entire input up to the match pattern if a match is found. If no match is found, it returns &quot;&quot; unless an input error or abort is detected (which returns undef).</p>
<p>Unlike Win32::SerialPort, <b>lookfor</b> does not handle backspace, echo, and other character processing. It expects the serial driver to handle those and to be controlled via <i>stty</i>. For interacting with humans, you will probably want stty_icanon(1) during <b>lookfor</b> to obtain familiar command-line response. The actual match and the characters after it (if any) may also be viewed using the <b>lastlook</b> method. It also adopts the convention from Expect.pm that match strings are literal text (tested using <b>index</b>) unless preceded in the <b>are_match</b> list by a <b>&quot;-re&quot;,</b> entry. The default <b>are_match</b> list is &quot;(&quot;\n&quot;)&quot;, which matches complete lines.</p>

<pre>   my ($match, $after, $pattern, $instead) = $PortObj-&gt;lastlook;
     # input that MATCHED, input AFTER the match, PATTERN that matched
     # input received INSTEAD when timeout without match (&quot;&quot; if match)
   $PortObj-&gt;are_match(&quot;text1&quot;, &quot;-re&quot;, &quot;pattern&quot;, &quot;text2&quot;);
     # possible match strings: &quot;pattern&quot; is a regular expression,
     #                         &quot;text1&quot; and &quot;text2&quot; are literal strings
</pre>
<p>Everything in <b>lookfor</b> is still experimental. Please let me know if you use it (or can't use it), so I can confirm bug fixes don't break your code. For literal strings, $match and $pattern should be identical. The $instead value returns the internal buffer tested by the match logic. A successful match or a <b>lookclear</b> resets it to &quot;&quot; - so it is only useful for error handling such as timeout processing or reporting unexpected responses.</p>
<p>The <b>lookfor</b> method is designed to be sampled periodically (polled). Any characters after the match pattern are saved for a subsequent <b>lookfor</b>. Internally, <b>lookfor</b> is implemented using the nonblocking <b>input</b> method when called with no parameter. If called with a count, <b>lookfor</b> calls &quot;$PortObj-&gt;read(count)&quot; which blocks until the <b>read</b> is <i>Complete</i> or a <i>Timeout</i> occurs. The blocking alternative should not be used unless a fault time has been defined using <b>read_interval, read_const_time, and</b> <b>read_char_time</b>. It exists mostly to support the <i>tied FileHandle</i> functions <b>sysread, getc,</b> and <b>&lt;FH&gt;</b>. When <b>stty_icanon</b> is active, even the non-blocking calls will not return data until the line is complete.</p>
<p>The internal buffers used by <b>lookfor</b> may be purged by the <b>lookclear</b> method (which also clears the last match). For testing, <b>lookclear</b> can accept a string which is &quot;looped back&quot; to the next <b>input</b>. This feature is enabled only when set_test_mode_active(1). Normally, <b>lookclear</b> will return &quot;undef&quot; if given parameters. It still purges the buffers and last_match in that case (but nothing is &quot;looped back&quot;). You will want <b>stty_echo(0)</b> when exercising loopback.</p>
<p>The <b>matchclear</b> method is designed to handle the &quot;special case&quot; where the match string is the first character(s) received by <b>lookfor</b>. In this case, &quot;$lookfor_return == &quot;&quot;&quot;, <b>lookfor</b> does not provide a clear indication that a match was found. The <b>matchclear</b> returns the same $match that would be returned by <b>lastlook</b> and resets it to &quot;&quot; without resetting any of the other buffers. Since the <b>lookfor</b> already searched <i>through</i> the match, <b>matchclear</b> is used to both detect and step-over &quot;blank&quot; lines.</p>
<p>The character-by-character processing used by <b>lookfor</b> is fine for interactive activities and tasks which expect short responses. But it has too much &quot;overhead&quot; to handle fast data streams.There is also a <b>streamline</b> method which is a fast, line-oriented alternative with just pattern searching. Since <b>streamline</b> uses the same internal buffers, the <b>lookclear, lastlook, are_match, and matchclear</b> methods act the same in both cases. In fact, calls to <b>streamline</b> and <b>lookfor</b> can be interleaved if desired (e.g. an interactive task that starts an upload and returns to interactive activity when it is complete).</p>
<p>There are two additional methods for supporting &quot;list context&quot; input: <b>lastline</b> sets an &quot;end_of_file&quot; <i>Regular Expression</i>, and <b>linesize</b> permits changing the &quot;packet size&quot; in the blocking read operation to allow tuning performance to data characteristics. These two only apply during <b>READLINE</b>. The default for <b>linesize</b> is 1. There is no default for the <b>lastline</b> method.</p>
<p>The <i>Regular Expressions</i> set by <b>are_match</b> and <b>lastline</b> will be pre-compiled using the <i>qr//</i> construct on Perl 5.005 and higher. This doubled <b>lookfor</b> and <b>streamline</b> speed in my tests with <i>Regular Expressions</i> - but actual improvements depend on both patterns and input data.</p>
<p>The functionality of <b>lookfor</b> includes a limited subset of the capabilities found in Austin Schutz's <i>Expect.pm</i> for Unix (and Tcl's expect which it resembles). The &quot;$before, $match, $pattern, and $after&quot; return values are available if someone needs to create an &quot;expect&quot; subroutine for porting a script. When using multiple patterns, there is one important functional difference: <i>Expect.pm</i> looks at each pattern in turn and returns the first match found; <b>lookfor</b> and <b>streamline</b> test all patterns and return the one found <i>earliest</i> in the input if more than one matches.</p> <h3>Exports</h3>
<p>Nothing is exported by default. The following tags can be used to have large sets of symbols exported:</p>
<dl> 
<dt>:PARAM</dt> 
<dd>Utility subroutines and constants for parameter setting and test:  <pre>        LONGsize        SHORTsize       nocarp          yes_true
        OS_Error
    </pre> </dd> 
<dt>:STAT</dt> 
<dd>The Constants named BM_* and CE_* are omitted. But the modem status (MS_*) Constants are defined for possible use with <b>modemlines</b> and <b>wait_modemlines</b>. They are assigned to corresponding functions, but the bit position will be different from that on Win32. <p>Which incoming bits are active:</p>  <pre>        MS_CTS_ON    - Clear to send
    MS_DSR_ON    - Data set ready
    MS_RING_ON   - Ring indicator  
    MS_RLSD_ON   - Carrier detected
    MS_RTS_ON    - Request to send (might not exist on Win32)
    MS_DTR_ON    - Data terminal ready (might not exist on Win32)
    </pre> <p>If you want to write more POSIX-looking code, you can use the constants seen there, instead of the Win32 versions:</p>  <pre>    TIOCM_CTS, TIOCM_DSR, TIOCM_RI, TIOCM_CD, TIOCM_RTS, and TIOCM_DTR
    </pre> <p>Offsets into the array returned by <b>status:</b></p>  <pre>        ST_BLOCK        ST_INPUT        ST_OUTPUT       ST_ERROR
    </pre> </dd> 
<dt>:ALL</dt> 
<dd>All of the above. Except for the <i>test suite</i>, there is not really a good reason to do this.</dd>
</dl> <h2>PINOUT</h2>
<p>Here is a handy pinout map, showing each line and signal on a standard DB9 connector:</p>
<dl> 
<dt>1 DCD</dt> 
<dd>Data Carrier Detect</dd> 
<dt>2 RD</dt> 
<dd>Receive Data</dd> 
<dt>3 TD</dt> 
<dd>Transmit Data</dd> 
<dt>4 DTR</dt> 
<dd>Data Terminal Ready</dd> 
<dt>5 SG</dt> 
<dd>Signal Ground</dd> 
<dt>6 DSR</dt> 
<dd>Data Set Ready</dd> 
<dt>7 RTS</dt> 
<dd>Request to Send</dd> 
<dt>8 CTS</dt> 
<dd>Clear to Send</dd> 
<dt>9 RI</dt> 
<dd>Ring Indicator</dd>
</dl> <h2>NOTES</h2>
<p>The object returned by <b>new</b> is NOT a <i>Filehandle</i>. You will be disappointed if you try to use it as one.</p>
<p>e.g. the following is WRONG!!</p>

<pre> print $PortObj &quot;some text&quot;;
</pre>
<p>This module uses <i>POSIX termios</i> extensively. Raw API calls are <b>very</b> unforgiving. You will certainly want to start perl with the <b>-w</b> switch. If you can, <b>use strict</b> as well. Try to ferret out all the syntax and usage problems BEFORE issuing the API calls (many of which modify tuning constants in hardware device drivers....not where you want to look for bugs).</p>
<p>With all the options, this module needs a good tutorial. It doesn't have one yet.</p> <h2>EXAMPLE</h2>
<p>It is recommended to always use &quot;read(255)&quot; due to some unexpected behavior with the termios under some operating systems (Linux and Solaris at least). To deal with this, a routine is usually needed to read from the serial port until you have what you want. This is a quick example of how to do that:</p>

<pre> my $port=Device::SerialPort-&gt;new(&quot;/dev/ttyS0&quot;);
 my $STALL_DEFAULT=10; # how many seconds to wait for new input
 
 my $timeout=$STALL_DEFAULT;
 
 $port-&gt;read_char_time(0);     # don't wait for each character
 $port-&gt;read_const_time(1000); # 1 second per unfulfilled &quot;read&quot; call
 
 my $chars=0;
 my $buffer=&quot;&quot;;
 while ($timeout&gt;0) {
        my ($count,$saw)=$port-&gt;read(255); # will read _up to_ 255 chars
        if ($count &gt; 0) {
                $chars+=$count;
                $buffer.=$saw;
 
                # Check here to see if what we want is in the $buffer
                # say &quot;last&quot; if we find it
        }
        else {
                $timeout--;
        }
 }
 if ($timeout==0) {
        die &quot;Waited $STALL_DEFAULT seconds and never saw what I wanted\n&quot;;
 }
</pre> <h2>PORTING</h2>
<p>For a serial port to work under Unix, you need the ability to do several types of operations. With POSIX, these operations are implemented with a set of &quot;tc*&quot; functions. However, not all Unix systems follow this correctly. In those cases, the functions change, but the variables used as parameters generally turn out to be the same.</p>
<dl> 
<dt>Get/Set RTS</dt> 
<dd>This is only available through the bit-set(TIOCMBIS)/bit-clear(TIOCMBIC) ioctl function using the RTS value(TIOCM_RTS).  <pre> ioctl($handle,$on ? $TIOCMBIS : $TIOCMBIC, $TIOCM_RTS);
    </pre> </dd> 
<dt>Get/Set DTR</dt> 
<dd>This is available through the bit-set(TIOCMBIS)/bit-clear(TIOCMBIC) ioctl function using the DTR value(TIOCM_DTR)  <pre> ioctl($handle,$on ? $TIOCMBIS : $TIOCMBIC, $TIOCM_DTR);
    </pre> <p>or available through the DTRSET/DTRCLEAR ioctl functions, if they exist.</p>  <pre> ioctl($handle,$on ? $TIOCSDTR : $TIOCCDTR, 0);
    </pre> </dd> 
<dt>Get modem lines</dt> 
<dd>To read Clear To Send (CTS), Data Set Ready (DSR), Ring Indicator (RING), and Carrier Detect (CD/RLSD), the TIOCMGET ioctl function must be used.  <pre> ioctl($handle, $TIOCMGET, $status);
    </pre> <p>To decode the individual modem lines, some bits have multiple possible constants:</p> </dd>
</dl> <dl> 
<dt>Clear To Send (CTS)</dt> 
<dd>TIOCM_CTS</dd> 
<dt>Data Set Ready (DSR)</dt> 
<dd>TIOCM_DSR</dd> 
<dt>Ring Indicator (RING)</dt> 
<dd>TIOCM_RNG TIOCM_RI</dd> 
<dt>Carrier Detect (CD/RLSD)</dt> 
<dd>TIOCM_CAR TIOCM_CD</dd>
</dl> 
<dl> 
<dt>Get Buffer Status</dt> 
<dd>To get information about the state of the serial port input and output buffers, the TIOCINQ and TIOCOUTQ ioctl functions must be used. I'm not totally sure what is returned by these functions across all Unix systems. Under Linux, it is the integer number of characters in the buffer.  <pre> ioctl($handle,$in ? $TIOCINQ : $TIOCOUTQ, $count);
 $count = unpack('i',$count);
    </pre> </dd> 
<dt>Get Line Status</dt> 
<dd>To get information about the state of the serial transmission line (to see if a write has made its way totally out of the serial port buffer), the TIOCSERGETLSR ioctl function must be used. Additionally, the &quot;Get Buffer Status&quot; methods must be functioning, as well as having the first bit of the result set (Linux is TIOCSER_TEMT, others unknown, but we've been using TIOCM_LE even though that should be returned from the TIOCMGET ioctl).  <pre> ioctl($handle,$TIOCSERGETLSR, $status);
 $done = (unpack('i', $status) &amp; $TIOCSER_TEMT);
    </pre> </dd> 
<dt>Set Flow Control</dt> 
<dd>Some Unix systems require special TCGETX/TCSETX ioctls functions and the CTSXON/RTSXOFF constants to turn on and off CTS/RTS &quot;hard&quot; flow control instead of just using the normal POSIX tcsetattr calls.  <pre> ioctl($handle, $TCGETX, $flags);
 @bytes = unpack('SSSS',$flags);
 $bytes[0] = $on ? ($CTSXON | $RTSXOFF) : 0;
 $flags = pack('SSSS',@bytes);
 ioctl($handle, $TCSETX, $flags);
    </pre> </dd>
</dl> <h2>KNOWN LIMITATIONS</h2>
<p>The current version of the module has been tested with Perl 5.003 and above. It was initially ported from Win32 and was designed to be used without requiring a compiler or using XS. Since everything is (sometimes convoluted but still pure) Perl, you can fix flaws and change limits if required. But please file a bug report if you do.</p>
<p>The <b>read</b> method, and tied methods which call it, currently can use a fixed timeout which approximates behavior of the <i>Win32::SerialPort</i> <b>read_const_time</b> and <b>read_char_time</b> methods. It is used internally by <i>select</i>. If the timeout is set to zero, the <b>read</b> call will return immediately. A <b>read</b> larger than 255 bytes will be split internally into 255-byte POSIX calls due to limitations of <i>select</i> and <i>VMIN</i>. The timeout is reset for each 255-byte segment. Hence, for large <b>reads</b>, use a <b>read_const_time</b> suitable for a 255-byte read. All of this is expeimental in Version 0.055.</p>

<pre>  $PortObj-&gt;read_const_time(500);       # 500 milliseconds = 0.5 seconds
  $PortObj-&gt;read_char_time(5);          # avg time between read char
</pre>
<p>The timing model defines the total time allowed to complete the operation. A fixed overhead time is added to the product of bytes and per_byte_time.</p>
<p>Read_Total = <b>read_const_time</b> + (<b>read_char_time</b> * bytes_to_read)</p>
<p>Write timeouts and <b>read_interval</b> timeouts are not currently supported.</p>
<p>On some machines, reads larger than 4,096 bytes may be truncated at 4,096, regardless of the read size or read timing settings used. In this case, try turning on or increasing the inter-character delay on your serial device. Also try setting the read size to</p>

<pre>  $PortObj-&gt;read(1) or $PortObj-&gt;read(255)
</pre>
<p>and performing multiple reads until the transfer is completed.</p> <h2>BUGS</h2>
<p>See the limitations about lockfiles. Experiment if you like.</p>
<p>With all the <i>currently unimplemented features</i>, we don't need any more. But there probably are some.</p>
<p>Please send comments and bug reports to kees@outflux.net.</p> <h2>Win32::SerialPort &amp; Win32API::CommPort</h2> <h3>Win32::SerialPort Functions Not Currently Supported</h3>
<pre>  $LatchErrorFlags = $PortObj-&gt;reset_error;
  $PortObj-&gt;read_interval(100);         # max time between read char
  $PortObj-&gt;write_char_time(5);
  $PortObj-&gt;write_const_time(100);
</pre> <h3>Functions Handled in a POSIX system by &quot;stty&quot;</h3>
<pre>        xon_limit       xoff_limit      xon_char        xoff_char
        eof_char        event_char      error_char      stty_intr
        stty_quit       stty_eof        stty_eol        stty_erase
        stty_kill       stty_clear      is_stty_clear   stty_bsdel      
        stty_echoke     stty_echoctl    stty_ocrnl      stty_onlcr
</pre> <h3>Win32::SerialPort Functions Not Ported to POSIX</h3>
<pre>        transmit_char
</pre> <h3>Win32API::CommPort Functions Not Ported to POSIX</h3>
<pre>        init_done       fetch_DCB       update_DCB      initialize
        are_buffers     are_baudrate    are_handshake   are_parity
        are_databits    are_stopbits    is_handshake    xmit_imm_char
        is_baudrate     is_parity       is_databits     is_write_char_time
        debug_comm      is_xon_limit    is_xoff_limit   is_read_const_time
        suspend_tx      is_eof_char     is_event_char   is_read_char_time
        is_read_buf     is_write_buf    is_buffers      is_read_interval
        is_error_char   resume_tx       is_stopbits     is_write_const_time
        is_binary       is_status       write_bg        is_parity_enable
        is_modemlines   read_bg         read_done       break_active
        xoff_active     is_read_buf     is_write_buf    xon_active
</pre> <h3>&quot;raw&quot; Win32 API Calls and Constants</h3>
<p>A large number of Win32-specific elements have been omitted. Most of these are only available in Win32::SerialPort and Win32API::CommPort as optional Exports. The list includes the following:</p>
<dl> 
<dt>:RAW</dt> 
<dd>The API Wrapper Methods and Constants used only to support them including PURGE_*, SET*, CLR*, EV_*, and ERROR_IO*</dd> 
<dt>:COMMPROP</dt> 
<dd>The Constants used for Feature and Properties Detection including BAUD_*, PST_*, PCF_*, SP_*, DATABITS_*, STOPBITS_*, PARITY_*, and COMMPROP_INITIALIZED</dd> 
<dt>:DCB</dt> 
<dd>The constants for the <i>Win32 Device Control Block</i> including CBR_*, DTR_*, RTS_*, *PARITY, *STOPBIT*, and FM_*</dd>
</dl> <h3>Compatibility</h3>
<p>This code implements the functions required to support the MisterHouse Home Automation software by Bruce Winter. It does not attempt to support functions from Win32::SerialPort such as <b>stty_emulation</b> that already have POSIX implementations or to replicate <i>Win32 idosyncracies</i>. However, the supported functions are intended to clone the equivalent functions in Win32::SerialPort and Win32API::CommPort. Any discrepancies or omissions should be considered bugs and reported to the maintainer.</p> <h2>AUTHORS</h2>
<pre> Based on Win32::SerialPort.pm, Version 0.8, by Bill Birthisel
 Ported to linux/POSIX by Joe Doss for MisterHouse
 Ported to Solaris/POSIX by Kees Cook for Sendpage
 Ported to BSD/POSIX by Kees Cook
 Ported to Perl XS by Kees Cook
 Currently maintained by:
 Kees Cook, kees@outflux.net, http://outflux.net/
</pre> <h2>SEE ALSO</h2>
<p>Win32API::CommPort</p>
<p>Win32::SerialPort</p>
<p>perltoot - Tom Christiansen's Object-Oriented Tutorial</p> <h2>COPYRIGHT</h2>
<pre> Copyright (C) 1999, Bill Birthisel. All rights reserved.
 Copyright (C) 2000-2007, Kees Cook.  All rights reserved.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
