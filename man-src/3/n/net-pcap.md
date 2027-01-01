---
title: "Net::Pcap(3)"
name: "net-pcap"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-pcap/"
description: "Net::Pcap – Interface to the pcap(3) LBL packet capture library"
---

<p>Net::Pcap – Interface to the <a href="/docs/linux/man/3-pcap/">pcap</a>(3) LBL packet capture library</p> <h2>VERSION</h2>
<p>Version 0.21</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Pcap;
    my $err = '';
    my $dev = pcap_lookupdev(\$err);  # find a device
    # open the device for live listening
    my $pcap = pcap_open_live($dev, 1024, 1, 0, \$err);
    # loop over next 10 packets
    pcap_loop($pcap, 10, \&amp;process_packet, "just for the demo");
    # close the device
    pcap_close($pcap);
    sub process_packet {
        my ($user_data, $header, $packet) = @_;
        # do something ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::Pcap&quot; is a Perl binding to the LBL <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) library and its Win32 counterpart, the WinPcap library. Pcap (packet capture) is a portable API to capture network packet: it allows applications to capture packets at link-layer, bypassing the normal protocol stack. It also provides features like kernel-level packet filtering and access to internal statistics.</p>
<p>Common applications include network statistics collection, security monitoring, network debugging, etc.</p> <h2>NOTES</h2> <h3>Signals handling</h3>
<p>Since version 5.7.3, Perl uses a mechanism called &quot;deferred signals&quot; to delay signals delivery until &quot;safe&quot; points in the interpreter. See &quot;Deferred Signals (Safe Signals)&quot; in perlipc for a detailed explanation.</p>
<p>Since &quot;Net::Pcap&quot; version 0.08, released in October 2005, the module modified the internal variable &quot;PL_signals&quot; to re-enable immediate signals delivery in Perl 5.8 and later within some XS functions (CPAN-RT #6320). However, it can create situations where the Perl interpreter is less stable and can crash (CPAN-RT #43308). Therefore, as of version 0.17, &quot;Net::Pcap&quot; no longer modifies &quot;PL_signals&quot; by itself, but provides facilities so the user has full control of how signals are delivered.</p>
<p>First, the pcap_perl_settings() function allows one to select how signals are handled:</p>

<pre>    pcap_perl_settings(PERL_SIGNALS_UNSAFE);
    pcap_loop($pcap, 10, \&amp;process_packet, &quot;&quot;);
    pcap_perl_settings(PERL_SIGNALS_SAFE);
</pre>
<p>Then, to easily make code interruptable, &quot;Net::Pcap&quot; provides the &quot;UNSAFE_SIGNALS&quot; pseudo-bloc:</p>

<pre>    UNSAFE_SIGNALS {
        pcap_loop($pcap, 10, \&amp;process_packet, &quot;&quot;);
    };
</pre>
<p>(Stolen from Rafael Garcia-Suarez's &quot;Perl::Unsafe::Signals&quot;)</p> <h2>EXPORTS</h2>
<p>&quot;Net::Pcap&quot; supports the following &quot;Exporter&quot; tags:</p>
<ul> <li>&quot;:bpf&quot; exports a few BPF related constants:  <pre>    BPF_ALIGNMENT  BPF_MAJOR_VERSION  BPF_MAXBUFSIZE  BPF_MAXINSNS
    BPF_MEMWORDS  BPF_MINBUFSIZE  BPF_MINOR_VERSION  BPF_RELEASE
    </pre> </li> <li>&quot;:datalink&quot; exports the data link types macros:  <pre>    DLT_AIRONET_HEADER  DLT_APPLE_IP_OVER_IEEE1394  DLT_ARCNET
    DLT_ARCNET_LINUX  DLT_ATM_CLIP  DLT_ATM_RFC1483  DLT_AURORA
    DLT_AX25  DLT_CHAOS  DLT_CHDLC  DLT_CISCO_IOS  DLT_C_HDLC
    DLT_DOCSIS  DLT_ECONET  DLT_EN10MB  DLT_EN3MB  DLT_ENC  DLT_FDDI
    DLT_FRELAY  DLT_HHDLC  DLT_IBM_SN  DLT_IBM_SP  DLT_IEEE802
    DLT_IEEE802_11  DLT_IEEE802_11_RADIO DLT_IEEE802_11_RADIO_AVS
    DLT_IPFILTER  DLT_IP_OVER_FC  DLT_JUNIPER_ATM1 DLT_JUNIPER_ATM2
    DLT_JUNIPER_ES  DLT_JUNIPER_GGSN  DLT_JUNIPER_MFR DLT_JUNIPER_MLFR
    DLT_JUNIPER_MLPPP  DLT_JUNIPER_MONITOR  DLT_JUNIPER_SERVICES
    DLT_LINUX_IRDA  DLT_LINUX_SLL  DLT_LOOP  DLT_LTALK  DLT_NULL
    DLT_OLD_PFLOG  DLT_PCI_EXP  DLT_PFLOG  DLT_PFSYNC  DLT_PPP
    DLT_PPP_BSDOS  DLT_PPP_ETHER  DLT_PPP_SERIAL  DLT_PRISM_HEADER
    DLT_PRONET  DLT_RAW  DLT_RIO  DLT_SLIP  DLT_SLIP_BSDOS  DLT_SUNATM
    DLT_SYMANTEC_FIREWALL  DLT_TZSP  DLT_USER0  DLT_USER1  DLT_USER2
    DLT_USER3  DLT_USER4  DLT_USER5  DLT_USER6  DLT_USER7  DLT_USER8
    DLT_USER9  DLT_USER10  DLT_USER11  DLT_USER12  DLT_USER13
    DLT_USER14  DLT_USER15
    </pre> </li> <li>&quot;:pcap&quot; exports the following &quot;pcap&quot; constants:  <pre>    PCAP_ERRBUF_SIZE    PCAP_IF_LOOPBACK
    PCAP_VERSION_MAJOR  PCAP_VERSION_MINOR
    </pre> </li> <li>&quot;:mode&quot; exports the following constants:  <pre>    MODE_CAPT  MODE_MON  MODE_STAT
    </pre> </li> <li>&quot;:openflag&quot; exports the following constants:  <pre>    OPENFLAG_PROMISCUOUS  OPENFLAG_DATATX_UDP  OPENFLAG_NOCAPTURE_RPCAP
    </pre> </li> <li>&quot;:source&quot; exports the following constants:  <pre>    PCAP_SRC_FILE  PCAP_SRC_IFLOCAL  PCAP_SRC_IFREMOTE
    </pre> </li> <li>&quot;:sample&quot; exports the following constants:  <pre>    PCAP_SAMP_NOSAMP  PCAP_SAMP_1_EVERY_N  PCAP_SAMP_FIRST_AFTER_N_MS
    </pre> </li> <li>&quot;:rpcap&quot; exports the following constants:  <pre>    RMTAUTH_NULL  RMTAUTH_PWD
    </pre> </li> <li>&quot;:functions&quot; short names of the functions (without the &quot;pcap_&quot; prefix) for those which would not cause a clash with an already defined name. Namely, the following functions are not available in short form: open(), close(), next(), dump(), file(), fileno(). Using these short names is now discouraged, and may be removed in the future.</li>
</ul>
<p>By default, this module exports the symbols from the &quot;:datalink&quot; and &quot;:pcap&quot; tags, and all the functions, with the same names as the C library.</p> <h2>FUNCTIONS</h2>
<p>All functions defined by &quot;Net::Pcap&quot; are direct mappings to the libpcap functions. Consult the <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) documentation and source code for more information.</p>
<p>Arguments that change a parameter, for example pcap_lookupdev(), are passed that parameter as a reference. This is to retain compatibility with previous versions of &quot;Net::Pcap&quot;.</p> <h3>Lookup functions</h3>
<dl> 
<dt><b>pcap_lookupdev(\$err)</b></dt> 
<dd>Returns the name of a network device that can be used with pcap_open_live() function. On error, the $err parameter is filled with an appropriate error message else it is undefined. <p><b>Example</b></p>  <pre>    $dev = pcap_lookupdev();
    </pre> </dd> 
<dt><b>pcap_findalldevs(\%devinfo, \$err)</b></dt> 
<dd>Returns a list of all network device names that can be used with pcap_open_live() function. On error, the $err parameter is filled with an appropriate error message else it is undefined. <p><b>Example</b></p>  <pre>    @devs = pcap_findalldevs(\%devinfo, \$err);
    for my $dev (@devs) {
        print &quot;$dev : $devinfo{$dev}\n&quot;
    }
    </pre> </dd>
</dl> <dl> 
<dt><b>Note</b></dt> 
<dd>For backward compatibility reasons, this function can also be called using the following signatures:  <pre>    @devs = pcap_findalldevs(\$err);
    @devs = pcap_findalldevs(\$err, \%devinfo);
    </pre> <p>The first form was introduced by Marco Carnut in &quot;Net::Pcap&quot; version 0.05 and kept intact in versions 0.06 and 0.07. The second form was introduced by Jean-Louis Morel for the Windows only, ActivePerl port of &quot;Net::Pcap&quot;, in versions 0.04.01 and 0.04.02.</p> <p>The new syntax has been introduced for consistency with the rest of the Perl API and the C API of libpcap(3), where $err is always the last argument.</p> </dd>
</dl> 
<dl> 
<dt><b>pcap_lookupnet($dev, \$net, \$mask, \$err)</b></dt> 
<dd>Determine the network number and netmask for the device specified in $dev. The function returns 0 on success and sets the $net and $mask parameters with values. On failure it returns -1 and the $err parameter is filled with an appropriate error message.</dd>
</dl> <h3>Packet capture functions</h3>
<dl> 
<dt><b>pcap_open_live($dev, </b><b>$snaplen</b><b>, </b><b>$promisc</b><b>, </b><b>$to_ms</b><b>, \$err)</b></dt> 
<dd>Returns a packet capture descriptor for looking at packets on the network. The $dev parameter specifies which network interface to capture packets from. The $snaplen and $promisc parameters specify the maximum number of bytes to capture from each packet, and whether to put the interface into promiscuous mode, respectively. The $to_ms parameter specifies a read timeout in milliseconds. The packet descriptor will be undefined if an error occurs, and the $err parameter will be set with an appropriate error message. <p><b>Example</b></p>  <pre>    $dev = pcap_lookupdev();
    $pcap = pcap_open_live($dev, 1024, 1, 0, \$err)
        or die &quot;Can't open device $dev: $err\n&quot;;
    </pre> </dd> 
<dt><b>pcap_open_dead($linktype, </b><b>$snaplen</b><b>)</b></dt> 
<dd>Creates and returns a new packet descriptor to use when calling the other functions in &quot;libpcap&quot;. It is typically used when just using &quot;libpcap&quot; for compiling BPF code. <p><b>Example</b></p>  <pre>    $pcap = pcap_open_dead(0, 1024);
    </pre> </dd> 
<dt><b>pcap_open_offline($filename, \$err)</b></dt> 
<dd>Return a packet capture descriptor to read from a previously created &quot;savefile&quot;. The returned descriptor is undefined if there was an error and in this case the $err parameter will be filled. Savefiles are created using the &quot;pcap_dump_*&quot; commands. <p><b>Example</b></p>  <pre>    $pcap = pcap_open_offline($dump, \$err)
        or die &quot;Can't read '$dump': $err\n&quot;;
    </pre> </dd> 
<dt><b>pcap_loop($pcap, </b><b>$count</b><b>, \&amp;callback, </b><b>$user_data</b><b>)</b></dt> 
<dd>Read $count packets from the packet capture descriptor $pcap and call the perl function &amp;callback with an argument of $user_data. If $count is negative, then the function loops forever or until an error occurs. Returns 0 if $count is exhausted, -1 on error, and -2 if the loop terminated due to a call to <b>pcap_breakloop()</b> before any packets were processed. <p>The callback function is also passed packet header information and packet data like so:</p>  <pre>    sub process_packet {
        my ($user_data, $header, $packet) = @_;
        ...
    }
    </pre> <p>The header information is a reference to a hash containing the following fields.</p> </dd>
</dl> <ul> <li>&quot;len&quot; - the total length of the packet.</li> <li>&quot;caplen&quot; - the actual captured length of the packet data. This corresponds to the snapshot length parameter passed to open_live().</li> <li>&quot;tv_sec&quot; - seconds value of the packet timestamp.</li> <li>&quot;tv_usec&quot; - microseconds value of the packet timestamp.</li>
</ul> <p><b>Example</b></p>

<pre>    pcap_loop($pcap, 10, \&amp;process_packet, &quot;user data&quot;);
    sub process_packet {
        my ($user_data, $header, $packet) = @_;
        # ...
    }
</pre> <dl> 
<dt><b>pcap_breakloop($pcap)</b></dt> 
<dd>Sets a flag that will force pcap_dispatch() or pcap_loop() to return rather than looping; they will return the number of packets that have been processed so far, or -2 if no packets have been processed so far. <p>This routine is safe to use inside a signal handler on UNIX or a console control handler on Windows, as it merely sets a flag that is checked within the loop.</p> <p>Please see the section on pcap_breakloop() in <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) for more information.</p> </dd> 
<dt><b>pcap_close($pcap)</b></dt> 
<dd>Close the packet capture device associated with the descriptor $pcap.</dd> 
<dt><b>pcap_dispatch($pcap, </b><b>$count</b><b>, \&amp;callback, </b><b>$user_data</b><b>)</b></dt> 
<dd>Collect $count packets and process them with callback function &amp;callback. if $count is -1, all packets currently buffered are processed. If $count is 0, process all packets until an error occurs.</dd> 
<dt><b>pcap_next($pcap, \%header)</b></dt> 
<dd>Return the next available packet on the interface associated with packet descriptor $pcap. Into the %header hash is stored the received packet header. If not packet is available, the return value and header is undefined.</dd> 
<dt><b>pcap_next_ex($pcap, \%header, \$packet)</b></dt> 
<dd>Reads the next available packet on the interface associated with packet descriptor $pcap, stores its header in &quot;\%header&quot; and its data in &quot;\$packet&quot; and returns a success/failure indication:</dd>
</dl> <ul> <li>1 means that the packet was read without problems;</li> <li>0 means that packets are being read from a live capture, and the timeout expired;</li> <li>-1 means that an error occurred while reading the packet;</li> <li>-2 packets are being read from a dump file, and there are no more packets to read from the savefile.</li>
</ul> 
<dl> 
<dt><b>pcap_compile($pcap, \$filter, </b><b>$filter_str</b><b>, </b><b>$optimize</b><b>, </b><b>$netmask</b><b>)</b></dt> 
<dd>Compile the filter string contained in $filter_str and store it in $filter. A description of the filter language can be found in the libpcap source code, or the manual page for <b><a href="/docs/linux/man/8-tcpdump/">tcpdump</a></b>(8) . The filter is optimized if the $optimize variable is true. The netmask of the network device must be specified in the $netmask parameter. The function returns 0 if the compilation was successful, or -1 if there was a problem.</dd> 
<dt><b>pcap_compile_nopcap($snaplen, </b><b>$linktype</b><b>, \$filter, </b><b>$filter_str</b><b>, </b><b>$optimize</b><b>, </b><b>$netmask</b><b>)</b></dt> 
<dd>Similar to compile() except that instead of passing a $pcap descriptor, one passes $snaplen and $linktype directly. Returns -1 if there was an error, but the error message is not available.</dd> 
<dt><b>pcap_setfilter($pcap, </b><b>$filter</b><b>)</b></dt> 
<dd>Associate the compiled filter stored in $filter with the packet capture descriptor $pcap.</dd> 
<dt><b>pcap_freecode($filter)</b></dt> 
<dd>Used to free the allocated memory used by a compiled filter, as created by pcap_compile().</dd> 
<dt><b>pcap_offline_filter($filter, \%header, </b><b>$packet</b><b>)</b></dt> 
<dd>Check whether $filter matches the packet described by header %header and packet data $packet. Returns true if the packet matches.</dd> 
<dt><b>pcap_setnonblock($pcap, </b><b>$mode</b><b>, \$err)</b></dt> 
<dd>Set the <i>non-blocking</i> mode of a live capture descriptor, depending on the value of $mode (zero to activate and non-zero to deactivate). It has no effect on offline descriptors. If there is an error, it returns -1 and sets $err. <p>In non-blocking mode, an attempt to read from the capture descriptor with pcap_dispatch() will, if no packets are currently available to be read, return 0 immediately rather than blocking waiting for packets to arrive. pcap_loop() and pcap_next() will not work in non-blocking mode.</p> </dd> 
<dt><b>pcap_getnonblock($pcap, \$err)</b></dt> 
<dd>Returns the <i>non-blocking</i> state of the capture descriptor $pcap. Always returns 0 on savefiles. If there is an error, it returns -1 and sets $err.</dd>
</dl> <h3>Savefile commands</h3>
<dl> 
<dt><b>pcap_dump_open($pcap, </b><b>$filename</b><b>)</b></dt> 
<dd>Open a savefile for writing and return a descriptor for doing so. If $filename is &quot;-&quot; data is written to standard output. On error, the return value is undefined and pcap_geterr() can be used to retrieve the error text.</dd> 
<dt><b>pcap_dump($dumper, \%header, </b><b>$packet</b><b>)</b></dt> 
<dd>Dump the packet described by header %header and packet data $packet to the savefile associated with $dumper. The packet header has the same format as that passed to the pcap_loop() callback. <p><b>Example</b></p>  <pre>    my $dump_file = 'network.dmp';
    my $dev = pcap_lookupdev();
    my $pcap = pcap_open_live($dev, 1024, 1, 0, \$err);
    my $dumper = pcap_dump_open($pcap, $dump_file);
    pcap_loop($pcap, 10, \&amp;process_packet, '');
    pcap_dump_close($dumper);
    sub process_packet {
        my ($user_data, $header, $packet) = @_;
        pcap_dump($dumper, $header, $packet);
    }
    </pre> </dd> 
<dt><b>pcap_dump_file($dumper)</b></dt> 
<dd>Returns the filehandle associated with a savefile opened with pcap_dump_open().</dd> 
<dt><b>pcap_dump_flush($dumper)</b></dt> 
<dd>Flushes the output buffer to the corresponding save file, so that any packets written with pcap_dump() but not yet written to the save file will be written. Returns -1 on error, 0 on success.</dd> 
<dt><b>pcap_dump_close($dumper)</b></dt> 
<dd>Close the savefile associated with the descriptor $dumper.</dd>
</dl> <h3>Status functions</h3>
<dl> 
<dt><b>pcap_datalink($pcap)</b></dt> 
<dd>Returns the link layer type associated with the given pcap descriptor. <p><b>Example</b></p>  <pre>    $linktype = pcap_datalink($pcap);
    </pre> </dd> 
<dt><b>pcap_set_datalink($pcap, </b><b>$linktype</b><b>)</b></dt> 
<dd>Sets the data link type of the given pcap descriptor to the type specified by $linktype. Returns -1 on failure.</dd> 
<dt><b>pcap_datalink_name_to_val($name)</b></dt> 
<dd>Translates a data link type name, which is a &quot;DLT_&quot; name with the &quot;DLT_&quot; part removed, to the corresponding data link type value. The translation is case-insensitive. Returns -1 on failure. <p><b>Example</b></p>  <pre>    $linktype = pcap_datalink_name_to_val('LTalk');  # returns DLT_LTALK
    </pre> </dd> 
<dt><b>pcap_datalink_val_to_name($linktype)</b></dt> 
<dd>Translates a data link type value to the corresponding data link type name. <p><b>Example</b></p>  <pre>    $name = pcap_datalink_val_to_name(DLT_LTALK);  # returns 'LTALK'
    </pre> </dd> 
<dt><b>pcap_datalink_val_to_description($linktype)</b></dt> 
<dd>Translates a data link type value to a short description of that data link type. <p><b>Example</b></p>  <pre>    $descr = pcap_datalink_val_to_description(DLT_LTALK);  # returns 'Localtalk'
    </pre> </dd> 
<dt><b>pcap_snapshot($pcap)</b></dt> 
<dd>Returns the snapshot length (snaplen) specified in the call to pcap_open_live().</dd> 
<dt><b>pcap_is_swapped($pcap)</b></dt> 
<dd>This function returns true if the endianness of the currently open savefile is different from the endianness of the machine.</dd> 
<dt><b>pcap_major_version($pcap)</b></dt> 
<dd>Return the major version number of the pcap library used to write the currently open savefile.</dd> 
<dt><b>pcap_minor_version($pcap)</b></dt> 
<dd>Return the minor version of the pcap library used to write the currently open savefile.</dd> 
<dt><b>pcap_stats($pcap, \%stats)</b></dt> 
<dd>Returns a hash containing information about the status of packet capture device $pcap. The hash contains the following fields. <p>This function is supported only on live captures, not on savefiles; no statistics are stored in savefiles, so no statistics are available when reading from a savefile.</p> </dd>
</dl> <ul> <li>&quot;ps_recv&quot; - the number of packets received by the packet capture software.</li> <li>&quot;ps_drop&quot; - the number of packets dropped by the packet capture software.</li> <li>&quot;ps_ifdrop&quot; - the number of packets dropped by the network interface.</li>
</ul> 
<dl> 
<dt><b>pcap_file($pcap)</b></dt> 
<dd>Returns the filehandle associated with a savefile opened with pcap_open_offline() or &quot;undef&quot; if the device was opened with pcap_open_live().</dd> 
<dt><b>pcap_fileno($pcap)</b></dt> 
<dd>Returns the file number of the network device opened with pcap_open_live().</dd> 
<dt><b>pcap_get_selectable_fd($pcap)</b></dt> 
<dd>Returns, on Unix, a file descriptor number for a file descriptor on which one can do a select() or poll() to wait for it to be possible to read packets without blocking, if such a descriptor exists, or -1, if no such descriptor exists. Some network devices opened with pcap_open_live() do not support select() or poll(), so -1 is returned for those devices. See <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) for more details.</dd>
</dl> <h3>Error handling</h3>
<dl> 
<dt><b>pcap_geterr($pcap)</b></dt> 
<dd>Returns an error message for the last error associated with the packet capture device $pcap.</dd> 
<dt><b>pcap_strerror($errno)</b></dt> 
<dd>Returns a string describing error number $errno.</dd> 
<dt><b>pcap_perror($pcap, </b><b>$prefix</b><b>)</b></dt> 
<dd>Prints the text of the last error associated with descriptor $pcap on standard error, prefixed by $prefix.</dd>
</dl> <h3>Information</h3>
<dl> 
<dt><b>pcap_lib_version()</b></dt> 
<dd>Returns the name and version of the &quot;pcap&quot; library the module was linked against.</dd>
</dl> <h3>Perl specific functions</h3>
<p>The following functions are specific to the Perl binding of libpcap.</p>
<dl> 
<dt><b>pcap_perl_settings($setting)</b></dt> 
<dd>Modify internal behaviour of the Perl interpreter.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>&quot;PERL_SIGNALS_SAFE&quot;, &quot;PERL_SIGNALS_UNSAFE&quot; respectively enable safe or unsafe signals delivery. Returns the previous value of &quot;PL_signals&quot;. See &quot;Signals handling&quot;. <p><b>Example:</b></p>  <pre>    local $SIG{ALRM} = sub { pcap_breakloop() };
    alarm 60;
    pcap_perl_settings(PERL_SIGNALS_UNSAFE);
    pcap_loop($pcap, 10, \&amp;process_packet, &quot;&quot;);
    pcap_perl_settings(PERL_SIGNALS_SAFE);
    </pre> </dd>
</dl>  <h3>WinPcap specific functions</h3>
<p>The following functions are only available with WinPcap, the Win32 port of the Pcap library. If a called function is not available, it will cleanly croak().</p>
<dl> 
<dt><b>pcap_createsrcstr(\$source, </b><b>$type</b><b>, </b><b>$host</b><b>, </b><b>$port</b><b>, </b><b>$name</b><b>, \$err)</b></dt> 
<dd>Accepts a set of strings (host name, port, ...), and stores the complete source string according to the new format (e.g. &quot;rpcap://1.2.3.4/eth0&quot;) in $source. <p>This function is provided in order to help the user creating the source string according to the new format. An unique source string is used in order to make easy for old applications to use the remote facilities. Think about <b>tcpdump(1)</b>, for example, which has only one way to specify the interface on which the capture has to be started. However, GUI-based programs can find more useful to specify hostname, port and interface name separately. In that case, they can use this function to create the source string before passing it to the pcap_open() function.</p> <p>Returns 0 if everything is fine, -1 if some errors occurred. The string containing the complete source is returned in the $source variable.</p> </dd> 
<dt><b>pcap_parsesrcstr($source, \$type, \$host, \$port, \$name, \$err)</b></dt> 
<dd>Parse the source string and stores the pieces in which the source can be split in the corresponding variables. <p>This call is the other way round of pcap_createsrcstr(). It accepts a null-terminated string and it returns the parameters related to the source. This includes:</p> </dd>
</dl> <ul> <li>the type of the source (file, WinPcap on a remote adapter, WinPcap on local adapter), which is determined by the source prefix (&quot;PCAP_SRC_IF_STRING&quot; and so on);</li> <li>the host on which the capture has to be started (only for remote captures);</li> <li>the raw name of the source (file name, name of the remote adapter, name of the local adapter), without the source prefix. The string returned does not include the type of the source itself (i.e. the string returned does not include &quot;file://&quot; or &quot;rpcap://&quot; or such).</li>
</ul> <p>The user can omit some parameters in case it is not interested in them.</p>
<p>Returns 0 if everything is fine, -1 if some errors occurred. The requested values (host name, network port, type of the source) are returned into the proper variables passed by reference.</p> <dl> 
<dt><b>pcap_open($source, </b><b>$snaplen</b><b>, </b><b>$flags</b><b>, </b><b>$read_timeout</b><b>, \$auth, \$err)</b></dt> 
<dd>Open a generic source in order to capture / send (WinPcap only) traffic. <p>The pcap_open() replaces all the pcap_open_xxx() functions with a single call.</p> <p>This function hides the differences between the different pcap_open_xxx() functions so that the programmer does not have to manage different opening function. In this way, the <i>true</i> open() function is decided according to the source type, which is included into the source string (in the form of source prefix).</p> <p>Returns a pointer to a pcap descriptor which can be used as a parameter to the following calls (compile() and so on) and that specifies an opened WinPcap session. In case of problems, it returns &quot;undef&quot; and the $err variable keeps the error message.</p> </dd> 
<dt><b>pcap_setbuff($pcap, </b><b>$dim</b><b>)</b></dt> 
<dd>Sets the size of the kernel buffer associated with an adapter. $dim specifies the size of the buffer in bytes. The return value is 0 when the call succeeds, -1 otherwise. <p>If an old buffer was already created with a previous call to setbuff(), it is deleted and its content is discarded. open_live() creates a 1 MB buffer by default.</p> </dd> 
<dt><b>pcap_setmode($pcap, </b><b>$mode</b><b>)</b></dt> 
<dd>Sets the working mode of the interface $pcap to $mode. Valid values for $mode are &quot;MODE_CAPT&quot; (default capture mode) and &quot;MODE_STAT&quot; (statistical mode).</dd> 
<dt><b>pcap_setmintocopy($pcap_t, </b><b>$size</b><b>)</b></dt> 
<dd>Changes the minimum amount of data in the kernel buffer that causes a read from the application to return (unless the timeout expires).</dd> 
<dt><b>pcap_getevent($pcap)</b></dt> 
<dd>Returns the &quot;Win32::Event&quot; object associated with the interface $pcap. Can be used to wait until the driver's buffer contains some data without performing a read. See Win32::Event.</dd> 
<dt><b>pcap_sendpacket($pcap, </b><b>$packet</b><b>)</b></dt> 
<dd>Send a raw packet to the network. $pcap is the interface that will be used to send the packet, $packet contains the data of the packet to send (including the various protocol headers). The MAC CRC doesn't need to be included, because it is transparently calculated and added by the network interface driver. The return value is 0 if the packet is successfully sent, -1 otherwise.</dd> 
<dt><b>pcap_sendqueue_alloc($memsize)</b></dt> 
<dd>This function allocates and returns a send queue, i.e. a buffer containing a set of raw packets that will be transmitted on the network with sendqueue_transmit(). <p>$memsize is the size, in bytes, of the queue, therefore it determines the maximum amount of data that the queue will contain. This memory is automatically deallocated when the queue ceases to exist.</p> </dd> 
<dt><b>pcap_sendqueue_queue($queue, \%header, </b><b>$packet</b><b>)</b></dt> 
<dd>Adds a packet at the end of the send queue pointed by $queue. The packet header %header has the same format as that passed to the loop() callback. $ackekt is a buffer with the data of the packet. <p>The %headerr header structure is the same used by WinPcap and libpcap to store the packets in a file, therefore sending a capture file is straightforward. &quot;Raw packet&quot; means that the sending application will have to include the protocol headers, since every packet is sent to the network <i>as is</i>. The CRC of the packets needs not to be calculated, because it will be transparently added by the network interface.</p> </dd> 
<dt><b>pcap_sendqueue_transmit($pcap, </b><b>$queue</b><b>, </b><b>$sync</b><b>)</b></dt> 
<dd>This function transmits the content of a queue to the wire. $pcapt is the interface on which the packets will be sent, $queue is to a &quot;send_queue&quot; containing the packets to send, $sync determines if the send operation must be synchronized: if it is non-zero, the packets are sent respecting the timestamps, otherwise they are sent as fast as possible. <p>The return value is the amount of bytes actually sent. If it is smaller than the size parameter, an error occurred during the send. The error can be caused by a driver/adapter problem or by an inconsistent/bogus send queue.</p> </dd>
</dl> <h2>CONSTANTS</h2>
<p>&quot;Net::Pcap&quot; exports by default the names of several constants in order to ease the development of programs. See &quot;EXPORTS&quot; for details about which constants are exported.</p>
<p>Here are the descriptions of a few data link types. See <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) for a more complete description and semantics associated with each data link.</p>
<ul> <li>&quot;DLT_NULL&quot; - BSD loopback encapsulation</li> <li>&quot;DLT_EN10MB&quot; - Ethernet (10Mb, 100Mb, 1000Mb, and up)</li> <li>&quot;DLT_RAW&quot; - raw IP</li> <li>&quot;DLT_IEEE802&quot; - IEEE 802.5 Token Ring</li> <li>&quot;DLT_IEEE802_11&quot; - IEEE 802.11 wireless LAN</li> <li>&quot;DLT_FRELAY&quot; - Frame Relay</li> <li>&quot;DLT_FDDI&quot; - FDDI</li> <li>&quot;DLT_SLIP&quot; - Serial Line IP</li> <li>&quot;DLT_PPP&quot; - PPP (Point-to-point Protocol)</li> <li>&quot;DLT_PPP_SERIAL&quot; - PPP over serial with HDLC encapsulation</li> <li>&quot;DLT_PPP_ETHER&quot; - PPP over Ethernet</li> <li>&quot;DLT_IP_OVER_FC&quot; - RFC 2625 IP-over-Fibre Channel</li> <li>&quot;DLT_AX25&quot; - Amateur Radio AX.25</li> <li>&quot;DLT_LINUX_IRDA&quot; - Linux-IrDA</li> <li>&quot;DLT_LTALK&quot; - Apple LocalTalk</li> <li>&quot;DLT_APPLE_IP_OVER_IEEE1394&quot; - Apple IP-over-IEEE 1394 (a.k.a. Firewire)</li>
</ul> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;arg%d not a scalar ref&quot;</dt> 
 
<dt>&quot;arg%d not a hash ref&quot;</dt> 
 
<dt>&quot;arg%d not a reference&quot;</dt> 
<dd><b>(F)</b> These errors occur if you forgot to give a reference to a function which expect one or more of its arguments to be references.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-Net-Pcap@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/Dist/Display.html?Queue=Net-Pcap&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p>
<p>Currently known bugs:</p>
<ul> <li>the &quot;ps_recv&quot; field is not correctly set; see <i>t/07-stats.t</i></li> <li>pcap_file() seems to always returns &quot;undef&quot; for live connection and causes segmentation fault for dump files; see <i>t/10-fileno.t</i></li> <li>pcap_fileno() is documented to return -1 when called on save file, but seems to always return an actual file number. See <i>t/10-fileno.t</i></li> <li>pcap_dump_file() seems to corrupt something somewhere, and makes scripts dump core. See <i>t/05-dump.t</i></li>
</ul> <h2>EXAMPLES</h2>
<p>See the <i>eg/</i> and <i>t/</i> directories of the &quot;Net::Pcap&quot; distribution for examples on using this module.</p> <h2>SEE ALSO</h2> <h3>Perl Modules</h3>
<p>the NetPacket or Net::Frame modules to assemble and disassemble packets.</p>
<p>Net::Pcap::Reassemble for reassembly of TCP/IP fragments.</p>
<p>POE::Component::Pcap for using &quot;Net::Pcap&quot; within POE-based programs.</p>
<p>AnyEvent::Pcap for using &quot;Net::Pcap&quot; within AnyEvent-based programs.</p>
<p>Net::Packet or NetPacket for decoding and creating network packets.</p>
<p>Net::Pcap::Easy is a module which provides an easier, more Perl-ish API than &quot;Net::Pcap&quot; and integrates some facilities from Net::Netmask and NetPacket.</p> <h3>Base Libraries</h3>
<p><b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3), <b><a href="/docs/linux/man/8-tcpdump/">tcpdump</a></b>(8)</p>
<p>The source code for the <a href="/docs/linux/man/3-pcap/">pcap</a>(3) library is available from &lt;http://www.tcpdump.org/&gt;</p>
<p>The source code and binary for the Win32 version of the pcap library, WinPcap, is available from &lt;http://www.winpcap.org/&gt;</p> <h3>Articles</h3>
<p><i>Hacking Linux Exposed: Sniffing with Net::Pcap to stealthily managing iptables</i> <i>rules remotely</i>, &lt;http://www.hackinglinuxexposed.com/articles/20030730.html&gt;</p>
<p><i>PerlMonks node about Net::Pcap</i>, &lt;http://perlmonks.org/?node_id=170648&gt;</p> <h2>AUTHORS</h2>
<p>Current maintainer is Sébastien Aperghis-Tramoni (SAPER) with the help of Tim Wilde (TWILDE).</p>
<p>Complete list of authors &amp; contributors:</p>
<ul> <li>Bo Adler (BOADLER) &lt;thumper (at) alumni.caltech.edu&gt;</li> <li>Craig Davison</li> <li>David Farrell</li> <li>David N. Blank-Edelman &lt;dnb (at) ccs.neu.edu&gt;</li> <li>James Rouzier (ROUZIER)</li> <li>Jean-Louis Morel (JLMOREL) &lt;jl_morel (at) bribes.org&gt;</li> <li>Marco Carnut (KCARNUT) &lt;kiko (at) tempest.com.br&gt;</li> <li>Patrice Auffret (GOMOR)</li> <li>Peter Lister (PLISTER) &lt;p.lister (at) cranfield.ac.uk&gt;</li> <li>Rafaël Garcia-Suarez (RGARCIA)</li> <li>Sébastien Aperghis-Tramoni (SAPER) &lt;sebastien (at) aperghis.net&gt;</li> <li>Tim Potter (TIMPOTTER) &lt;tpot (at) frungy.org&gt;</li> <li>Tim Wilde (TWILDE)</li>
</ul> <h2>HISTORY</h2>
<p>The original version of &quot;Net::Pcap&quot;, version 0.01, was written by Peter Lister using SWIG.</p>
<p>Version 0.02 was created by Bo Adler with a few bugfixes but not uploaded to CPAN. It could be found at: &lt;http://www.buttsoft.com/~thumper/software/perl/Net-Pcap/&gt;</p>
<p>Versions 0.03 and 0.04 were created by Tim Potter who entirely rewrote &quot;Net::Pcap&quot; using XS and wrote the documentation, with the help of David N. Blank-Edelman for testing and general polishing.</p>
<p>Version 0.05 was released by Marco Carnut with fixes to make it work with Cygwin and WinPcap.</p>
<p>Version 0.04.02 was independently created by Jean-Louis Morel but not uploaded on the CPAN. It can be found here: &lt;http://www.bribes.org/perl/wnetpcap.html&gt;</p>
<p>Based on Tim Potter's version 0.04, it included fixes for WinPcap and added wrappers for several new libpcap functions as well as WinPcap specific functions.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>To Paul Johnson for his module Devel::Cover and his patience for helping me using it with XS code, which revealed very useful for writing more tests.</p>
<p>To the beta-testers: Jean-Louis Morel, Max Maischen, Philippe Bruhat, David Morel, Scott Lanning, Rafael Garcia-Suarez, Karl Y. Pradene.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2005-2016 Sébastien Aperghis-Tramoni and contributors. All rights reserved.</p>
<p>Copyright (C) 2003 Marco Carnut. All rights reserved.</p>
<p>Copyright (C) 1999, 2000 Tim Potter. All rights reserved.</p>
<p>Copyright (C) 1998 Bo Adler. All rights reserved.</p>
<p>Copyright (C) 1997 Peter Lister. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
