---
title: "snmp(3)"
name: "snmp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp/"
description: "SNMP – The Perl5 'SNMP' Extension Module for the Net-SNMP SNMP package."
---

<p>SNMP – The Perl5 'SNMP' Extension Module for the Net-SNMP SNMP package.</p> <h2>SYNOPSIS</h2>
<pre><code> use SNMP;
 ...
 $sess = new SNMP::Session(DestHost =&gt; localhost, Community =&gt; public);
 $val = $sess-&gt;get('sysDescr.0');
 ...
 $vars = new SNMP::VarList([sysDescr,0], [sysContact,0], [sysLocation,0]);
 @vals = $sess-&gt;get($vars);
 ...
 $vb = new SNMP::Varbind();
 do {
    $val = $sess-&gt;getnext($vb);
    print "@{$vb}\n";
 } until ($sess-&gt;{ErrorNum});
 ...
 $SNMP::save_descriptions = 1;
 SNMP::initMib(); # assuming mib is not already loaded
 print "$SNMP::MIB{sysDescr}{description}\n";</code></pre><h2>DESCRIPTION</h2>
<p>Note: The perl SNMP 5.0 module which comes with net-snmp 5.0 and higher is different than previous versions in a number of ways. Most importantly, it behaves like a proper net-snmp application and calls init_snmp properly, which means it will read configuration files and use those defaults where appropriate automatically parse MIB files, etc. This will likely affect your perl applications if you have, for instance, default values set up in your snmp.conf file (as the perl module will now make use of those defaults). The documentation, however, has sadly not been updated yet (aside from this note), nor is the read_config default usage implementation fully complete.</p>
<p>The basic operations of the SNMP protocol are provided by this module through an object oriented interface for modularity and ease of use. The primary class is SNMP::Session which encapsulates the persistent aspects of a connection between the management application and the managed agent. Internally the class is implemented as a blessed hash reference. This class supplies 'get', 'getnext', 'set', 'fget', and 'fgetnext' method calls. The methods take a variety of input argument formats and support both synchronous and asynchronous operation through a polymorphic API (i.e., method behaviour varies dependent on args passed - see below).</p> <h2>SNMP::Session</h2>
<p>$sess = new SNMP::Session(DestHost =&gt; 'host', ...)</p>
<p>The following arguments may be passed to new as a hash.</p> <h3>Basic Options</h3>
<dl> 
<dt>DestHost</dt> 
<dd>Hostname or IP address of the SNMP agent you want to talk to. Specified in Net-SNMP formatted agent addresses. These addresses typically look like one of the following:  <pre>  localhost
  tcp:localhost
  tls:localhost
  tls:localhost:9876
  udp6:[::1]:9876
  unix:/some/path/to/file/socket
    </pre> <p>Defaults to 'localhost'.</p> </dd> 
<dt>Version</dt> 
<dd>SNMP version to use. <p>The default is taken from library configuration - probably 3 [1, 2 (same as 2c), 2c, 3].</p> </dd> 
<dt>Timeout</dt> 
<dd>The number of micro-seconds to wait before resending a request. <p>The default is '1000000'</p> </dd> 
<dt>Retries</dt> 
<dd>The number of times to retry a request. <p>The default is '5'</p> </dd> 
<dt>RetryNoSuch</dt> 
<dd>If enabled NOSUCH errors in 'get' pdus will be repaired, removing the varbind in error, and resent - undef will be returned for all NOSUCH varbinds, when set to '0' this feature is disabled and the entire get request will fail on any NOSUCH error (applies to v1 only) <p>The default is '0'.</p> </dd>
</dl> <h3>SNMPv3/TLS Options</h3>
<dl> 
<dt>OurIdentity</dt> 
<dd>Our X.509 identity to use, which should either be a fingerprint or the filename that holds the certificate.</dd> 
<dt>TheirIdentity</dt> 
<dd>The remote server's identity to connect to, specified as either a fingerprint or a file name. Either this must be specified, or the hostname below along with a trust anchor.</dd> 
<dt>TheirHostname</dt> 
<dd>The remote server's hostname that is expected. If their certificate was signed by a CA then their hostname presented in the certificate must match this value or the connection fails to be established (to avoid man-in-the-middle attacks).</dd> 
<dt>TrustCert</dt> 
<dd>A trusted certificate to use as trust anchor (like a CA certificate) for verifying a remote server's certificate. If a CA certificate is used to validate a certificate then the TheirHostname parameter must also be specified to ensure their presented hostname in the certificate matches.</dd>
</dl> <h3>SNMPv3/USM Options</h3>
<dl> 
<dt>SecName</dt> 
<dd>The SNMPv3 security name to use (most for SNMPv3 with USM). <p>The default is 'initial'.</p> </dd> 
<dt>SecLevel</dt> 
<dd>The SNMPv3 security level to use [noAuthNoPriv, authNoPriv, authPriv] (v3) <p>The default is 'noAuthNoPriv'.</p> </dd> 
<dt>SecEngineId</dt> 
<dd>The SNMPv3 security engineID to use (if the snmpv3 security model needs it; for example USM). The format is as a string without the leading '0x'. So if snmptrapd.conf has &quot;-e 0x8000000001020304&quot;, use SecEngineId =&gt; '8000000001020304'. <p>The default is &lt;none&gt;, security engineID and it will be probed if not supplied (v3)</p> </dd> 
<dt>ContextEngineId</dt> 
<dd>The SNMPv3 context engineID to use. <p>The default is the &lt;none&gt; and will be set either to the SecEngineId value if set or discovered or will be discovered in other ways if using TLS (RFC5343 based discovery).</p> </dd> 
<dt>Context</dt> 
<dd>The SNMPv3 context name to use. <p>The default is '' (an empty string)</p> </dd> 
<dt>AuthProto</dt> 
<dd>The SNMPv3/USM authentication protocol to use [MD5, SHA]. <p>The default is 'MD5'.</p> </dd> 
<dt>AuthPass</dt> 
<dd>The SNMPv3/USM authentication passphrase to use. <p>default &lt;none&gt;, authentication passphrase</p> </dd> 
<dt>PrivProto</dt> 
<dd>The SNMPv3/USM privacy protocol to use [DES, AES]. <p>The default is 'DES'.</p> </dd> 
<dt>PrivPass</dt> 
<dd>The SNMPv3/USM privacy passphrase to use. <p>default &lt;none&gt;, privacy passphrase (v3)</p> </dd> 
<dt>AuthMasterKey</dt> 
 
<dt>PrivMasterKey</dt> 
 
<dt>AuthLocalizedKey</dt> 
 
<dt>PrivLocalizedKey</dt> 
<dd>Directly specified SNMPv3 USM user keys (used if you want to specify the keys instead of deriving them from a password as above).</dd>
</dl> <h3>SNMPv1 and SNMPv2c Options</h3>
<dl> 
<dt>Community</dt> 
<dd>For SNMPv1 and SNMPv2c, the clear-text community name to use. <p>The default is 'public'.</p> </dd>
</dl> <h3>Other Configuration Options</h3>
<dl> 
<dt>VarFormats</dt> 
<dd>default 'undef', used by 'fget[next]', holds an hash reference of output value formatters, (e.g., {&lt;obj&gt; =&gt; &lt;sub-ref&gt;, ... }, &lt;obj&gt; must match the &lt;obj&gt; and format used in the get operation. A special &lt;obj&gt;, '*', may be used to apply all &lt;obj&gt;s, the supplied sub is called to translate the value to a new format. The sub is called passing the Varbind as the arg</dd> 
<dt>TypeFormats</dt> 
<dd>default 'undef', used by 'fget[next]', holds an hash reference of output value formatters, (e.g., {&lt;type&gt; =&gt; &lt;sub-ref&gt;, ... }, the supplied sub is called to translate the value to a new format, unless a VarFormat mathces first (e.g., $sess-&gt;{TypeFormats}{INTEGER} = \&amp;<b>mapEnum()</b>; although this can be done more efficiently by enabling $SNMP::use_enums or session creation param 'UseEnums')</dd> 
<dt>UseLongNames</dt> 
<dd>defaults to the value of SNMP::use_long_names at time of session creation. set to non-zero to have &lt;tags&gt; for 'getnext' methods generated preferring longer Mib name convention (e.g., system.sysDescr vs just sysDescr)</dd> 
<dt>UseSprintValue</dt> 
<dd>defaults to the value of SNMP::use_sprint_value at time of session creation. set to non-zero to have return values for 'get' and 'getnext' methods formatted with the libraries snprint_value function. This will result in certain data types being returned in non-canonical format Note: values returned with this option set may not be appropriate for 'set' operations (see discussion of value formats in &lt;vars&gt; description section)</dd> 
<dt>UseEnums</dt> 
<dd>defaults to the value of SNMP::use_enums at time of session creation. set to non-zero to have integer return values converted to enumeration identifiers if possible, these values will also be acceptable when supplied to 'set' operations</dd> 
<dt>UseNumeric</dt> 
<dd>defaults to the value of SNMP::use_numeric at time of session creation. set to non-zero to have &lt;tags&gt; for get methods returned as numeric OID's rather than descriptions. UseLongNames will be set so that the full OID is returned to the caller.</dd> 
<dt>BestGuess</dt> 
<dd>defaults to the value of SNMP::best_guess at time of session creation. this setting controls how &lt;tags&gt; are parsed. setting to 0 causes a regular lookup. setting to 1 causes a regular expression match (defined as -Ib in snmpcmd) and setting to 2 causes a random access lookup (defined as -IR in snmpcmd).</dd> 
<dt>NonIncreasing</dt> 
<dd>defaults to the value of SNMP::non_increasing at time of session creation. this setting controls if a non-increasing OID during bulkwalk will causes an error. setting to 0 causes the default behaviour (which may, in very badly performing agents, result in a never-ending loop). setting to 1 causes an error (OID not increasing) when this error occur.</dd> 
<dt>ErrorStr</dt> 
<dd>read-only, holds the error message assoc. w/ last request</dd> 
<dt>ErrorNum</dt> 
<dd>read-only, holds the snmp_err or staus of last request</dd> 
<dt>ErrorInd</dt> 
<dd>read-only, holds the snmp_err_index when appropriate</dd>
</dl>
<p>Private variables:</p>
<dl> 
<dt>DestAddr</dt> 
<dd>internal field used to hold the translated DestHost field</dd> 
<dt>SessPtr</dt> 
<dd>internal field used to cache a created session structure</dd> 
<dt>RemotePort</dt> 
<dd>Obsolete. Please use the DestHost specifier to indicate the hostname and port combination instead of this paramet.</dd>
</dl> <h3>SNMP::Session methods</h3>
<dl> 
<dt>$sess-&gt;update(&lt;fields&gt;)</dt> 
<dd>Updates the SNMP::Session object with the values fields passed in as a hash list (similar to new(&lt;fields&gt;)) <b>(WARNING! not fully implemented)</b></dd> 
<dt>$sess-&gt;get(&lt;vars&gt; [,&lt;callback&gt;])</dt> 
<dd>do SNMP GET, multiple &lt;vars&gt; formats accepted. for syncronous operation &lt;vars&gt; will be updated with value(s) and type(s) and will also return retrieved value(s). If &lt;callback&gt; supplied method will operate asynchronously</dd> 
<dt>$sess-&gt;fget(&lt;vars&gt; [,&lt;callback&gt;])</dt> 
<dd>do SNMP GET like 'get' and format the values according the handlers specified in $sess-&gt;{VarFormats} and $sess-&gt;{TypeFormats}</dd> 
<dt>$sess-&gt;getnext(&lt;vars&gt; [,&lt;callback&gt;])</dt> 
<dd>do SNMP GETNEXT, multiple &lt;vars&gt; formats accepted, returns retrieved value(s), &lt;vars&gt; passed as arguments are updated to indicate next lexicographical &lt;obj&gt;,&lt;iid&gt;,&lt;val&gt;, and &lt;type&gt; <p>Note: simple string &lt;vars&gt;,(e.g., 'sysDescr.0') form is not updated. If &lt;callback&gt; supplied method will operate asynchronously</p> </dd> 
<dt>$sess-&gt;fgetnext(&lt;vars&gt; [,&lt;callback&gt;])</dt> 
<dd>do SNMP GETNEXT like getnext and format the values according the handlers specified in $sess-&gt;{VarFormats} and $sess-&gt;{TypeFormats}</dd> 
<dt>$sess-&gt;set(&lt;vars&gt; [,&lt;callback&gt;])</dt> 
<dd>do SNMP SET, multiple &lt;vars&gt; formats accepted. the value field in all &lt;vars&gt; formats must be in a canonical format (i.e., well known format) to ensure unambiguous translation to SNMP MIB data value (see discussion of canonical value format &lt;vars&gt; description section), returns snmp_errno. If &lt;callback&gt; supplied method will operate asynchronously</dd> 
<dt>$sess-&gt;getbulk(&lt;non-repeaters&gt;, &lt;max-repeaters&gt;, &lt;vars&gt;)</dt> 
<dd>do an SNMP GETBULK, from the list of Varbinds, the single next lexico instance is fetched for the first n Varbinds as defined by &lt;non-repeaters&gt;. For remaining Varbinds, the m lexico instances are retrieved each of the remaining Varbinds, where m is &lt;max-repeaters&gt;.</dd> 
<dt>$sess-&gt;bulkwalk(&lt;non-repeaters&gt;, &lt;max-repeaters&gt;, &lt;vars&gt; [,&lt;callback&gt;])</dt> 
<dd>Do a &quot;bulkwalk&quot; of the list of Varbinds. This is done by sending a GETBULK request (see <b>getbulk()</b> above) for the Varbinds. For each requested variable, the response is examined to see if the next lexico instance has left the requested sub-tree. Any further instances returned for this variable are ignored, and the walk for that sub-tree is considered complete. <p>If any sub-trees were not completed when the end of the responses is reached, another request is composed, consisting of the remaining variables. This process is repeated until all sub-trees have been completed, or too many packets have been exchanged (to avoid loops).</p> <p>The <b>bulkwalk()</b> method returns an array containing an array of Varbinds, one for each requested variable, in the order of the variable requests. Upon error, <b>bulkwalk()</b> returns undef and sets $sess-&gt;ErrorStr and $sess-&gt;ErrorNum. If a callback is supplied, <b>bulkwalk()</b> returns the SNMP request id, and returns immediately. The callback will be called with the supplied argument list and the returned variables list.</p> <p>Note: Because the client must &quot;discover&quot; that the tree is complete by comparing the returned variables with those that were requested, there is a potential &quot;gotcha&quot; when using the max-repeaters value. Consider the following code to print a list of interfaces and byte counts:</p>  <pre>    $numInts = $sess-&gt;get('ifNumber.0');
    ($desc, $in, $out) = $sess-&gt;bulkwalk(0, $numInts,
                  [['ifDescr'], ['ifInOctets'], ['ifOutOctets']]);
    for $i (0..($numInts - 1)) {
        printf &quot;Interface %4s: %s inOctets, %s outOctets\n&quot;,
                  $$desc[$i]-&gt;val, $$in[$i]-&gt;val, $$out[$i]-&gt;val;
    }
    </pre> <p>This code will produce *two* requests to the agent -- the first to get the interface values, and the second to discover that all the information was in the first packet. To get around this, use '$numInts + 1' for the max_repeaters value. This asks the agent to include one additional (unrelated) variable that signals the end of the sub-tree, allowing <b>bulkwalk()</b> to determine that the request is complete.</p> </dd> 
<dt>$results = $sess-&gt;gettable(&lt;TABLE OID&gt;, &lt;OPTIONS&gt;)</dt> 
<dd>This will retrieve an entire table of data and return a hash reference to that data. The returned hash reference will have indexes of the OID suffixes for the index data as the key. The value for each entry will be another hash containing the data for a given row. The keys to that hash will be the column names, and the values will be the data. <p>Example:</p>  <pre>  #!/usr/bin/perl
  use SNMP;
  use Data::Dumper;
  my $s = new SNMP::Session(DestHost =&gt; 'localhost');
  print Dumper($s-&gt;gettable('ifTable'));
    </pre> <p>On my machine produces:</p>  <pre>  $VAR1 = {
            '6' =&gt; {
                     'ifMtu' =&gt; '1500',
                     'ifPhysAddress' =&gt; 'PV',
                     # ...
                     'ifInUnknownProtos' =&gt; '0'
                   },
            '4' =&gt; {
                     'ifMtu' =&gt; '1480',
                     'ifPhysAddress' =&gt; '',
                     # ...
                     'ifInUnknownProtos' =&gt; '0'
                   },
            # ...
           };
    </pre> <p>By default, it will try to do as optimized retrieval as possible. It'll request multiple columns at once, and use GETBULK if possible. A few options may be specified by passing in an <i>OPTIONS</i> hash containing various parameters:</p> </dd>
</dl> <dl> 
<dt>noindexes =&gt; 1</dt> 
<dd>Instructs the code not to parse the indexes and place the results in the second hash. If you don't need the index data, this will be faster.</dd> 
<dt>columns =&gt; [ colname1, ... ]</dt> 
<dd>This specifies which columns to collect. By default, it will try to collect all the columns defined in the MIB table.</dd> 
<dt>repeat =&gt; <i>COUNT</i></dt> 
<dd>Specifies a GETBULK repeat <i>COUNT</i>. IE, it will request this many varbinds back per column when using the GETBULK operation. Shortening this will mean smaller packets which may help going through some systems. By default, this value is calculated and attempts to guess at what will fit all the results into 1000 bytes. This calculation is fairly safe, hopefully, but you can either raise or lower the number using this option if desired. In lossy networks, you want to make sure that the packets don't get fragmented and lowering this value is one way to help that.</dd> 
<dt>nogetbulk =&gt; 1</dt> 
<dd>Force the use of GETNEXT rather than GETBULK. (always true for SNMPv1, as it doesn't have GETBULK anyway). Some agents are great implementers of GETBULK and this allows you to force the use of GETNEXT operations instead.</dd> 
<dt>callback =&gt; \&amp;subroutine</dt> 
 
<dt>callback =&gt; [\&amp;subroutine, optarg1, optarg2, ...]</dt> 
<dd>If a callback is specified, gettable will return quickly without returning results. When the results are finally retrieved the callback subroutine will be called (see the other sections defining callback behaviour and how to make use of SNMP::MainLoop which is required for this to work). An additional argument of the normal hash result will be added to the callback subroutine arguments. <p>Note 1: internally, the gettable function uses it's own callbacks which are passed to getnext/getbulk as appropriate.</p> <p>Note 2: callback support is only available in the SNMP module version 5.04 and above. To test for this in code intending to support both versions prior to 5.04 and 5.04 and up, the following should work:</p>  <pre>  if ($response = $sess-&gt;gettable('ifTable', callback =&gt; \&amp;my_sub)) {
      # got a response, gettable doesn't support callback
      my_sub($response);
      $no_mainloop = 1;
  }
    </pre> <p>Deciding on whether to use SNMP::MainLoop is left as an exercise to the reader since it depends on whether your code uses other callbacks as well.</p> </dd>
</dl> 
<dl> 
<dt>$sess-&gt;get_sec_engine_id</dt> 
<dd>Returns the security engine ID for the current session, whether probed or provided by the client, in hex format suitable for the SecEngineId parameter when creating a session in the future. Returns undef if we have not had not had any contact with the remote agent yet.</dd> 
<dt>$sess-&gt;get_context_engine_id</dt> 
<dd>Like get_sec_engine_id, but for the context engine ID (ContextEngineId).</dd>
</dl> <h2>SNMP::TrapSession</h2>
<p>$sess = new SNMP::Session(DestHost =&gt; 'host', ...)</p>
<p>supports all applicable fields from SNMP::Session (see above)</p> <h3>SNMP::TrapSession methods</h3>
<dl> 
<dt>$sess-&gt;trap(enterprise, agent, generic, specific, uptime, &lt;vars&gt;)</dt> 
<dd> <pre>    $sess-&gt;trap(enterprise=&gt;'.1.3.6.1.4.1.2021', # or 'ucdavis' [default]
                agent =&gt; '127.0.0.1', # or 'localhost',[dflt 1st intf on host]
                generic =&gt; specific,  # can be omitted if 'specific' supplied
                specific =&gt; 5,        # can be omitted if 'generic' supplied
                uptime =&gt; 1234,       # dflt to localhost uptime (0 on win32)
                [[ifIndex, 1, 1],[sysLocation, 0, &quot;here&quot;]]); # optional vars
                                                             # always last
    </pre> </dd> 
<dt>trap(oid, uptime, &lt;vars&gt;) - v2 format</dt> 
<dd> <pre>    $sess-&gt;trap(oid =&gt; 'snmpRisingAlarm',
                uptime =&gt; 1234,
                [[ifIndex, 1, 1],[sysLocation, 0, &quot;here&quot;]]); # optional vars
                                                             # always last
    </pre> </dd>
</dl> <h2>Acceptable variable formats:</h2>
<p>&lt;vars&gt; may be one of the following forms:</p>
<dl> 
<dt>SNMP::VarList</dt> 
<dd>represents an array of MIB objects to get or set, implemented as a blessed reference to an array of SNMP::Varbinds, (e.g., [&lt;varbind1&gt;, &lt;varbind2&gt;, ...])</dd> 
<dt>SNMP::Varbind</dt> 
<dd>represents a single MIB object to get or set, implemented as a blessed reference to a 4 element array; [&lt;obj&gt;, &lt;iid&gt;, &lt;val&gt;, &lt;type&gt;].</dd>
</dl> <dl> 
<dt>&lt;obj&gt;</dt> 
<dd>one of the following forms:</dd>
</dl> <dl> 
<dt>1)</dt> 
<dd>leaf identifier (e.g., 'sysDescr') assumed to be unique for practical purposes</dd> 
<dt>2)</dt> 
<dd>fully qualified identifier (e.g., '.iso.org.dod.internet.mgmt.mib-2.system.sysDescr')</dd> 
<dt>3)</dt> 
<dd>fully qualified, dotted-decimal, numeric OID (e.g., '.1.3.6.1.2.1.1.1')</dd>
</dl> 
<dl> 
<dt>&lt;iid&gt;</dt> 
<dd>the dotted-decimal, instance identifier. for scalar MIB objects use '0'</dd> 
<dt>&lt;val&gt;</dt> 
<dd>the SNMP data value retrieved from or being set to the agents MIB. for (f)get(next) operations &lt;val&gt; may have a variety of formats as determined by session and package settings. However for set operations the &lt;val&gt; format must be canonical to ensure unambiguous translation. The canonical forms are as follows:</dd>
</dl> <dl> 
<dt>OBJECTID</dt> 
<dd>dotted-decimal (e.g., .1.3.6.1.2.1.1.1)</dd> 
<dt>OCTETSTR</dt> 
<dd>perl scalar containing octets</dd> 
<dt>INTEGER</dt> 
<dd>decimal signed integer (or enum)</dd> 
<dt>NETADDR</dt> 
<dd>dotted-decimal</dd> 
<dt>IPADDR</dt> 
<dd>dotted-decimal</dd> 
<dt>COUNTER</dt> 
<dd>decimal unsigned integer</dd> 
<dt>COUNTER64</dt> 
<dd>decimal unsigned integer</dd> 
<dt>GAUGE</dt> 
<dd>decimal unsigned integer</dd> 
<dt>UINTEGER</dt> 
<dd>decimal unsigned integer</dd> 
<dt>TICKS</dt> 
<dd>decimal unsigned integer</dd> 
<dt>OPAQUE</dt> 
<dd>perl scalar containing octets</dd> 
<dt>NULL</dt> 
<dd>perl scalar containing nothing</dd>
</dl> 
<dl> 
<dt>&lt;type&gt;</dt> 
<dd>SNMP data type (see list above), this field is populated by 'get' and 'getnext' operations. In some cases the programmer needs to populate this field when passing to a 'set' operation. this field need not be supplied when the attribute indicated by &lt;tag&gt; is already described by loaded Mib modules. for 'set's, if a numeric OID is used and the object is not currently in the loaded Mib, the &lt;type&gt; field must be supplied</dd>
</dl> 
<dl> 
<dt>simple string</dt> 
<dd>light weight form of &lt;var&gt; used to 'set' or 'get' a single attribute without constructing an SNMP::Varbind. stored in a perl scalar, has the form '&lt;tag&gt;.&lt;iid&gt;', (e.g., 'sysDescr.0'). for 'set' operations the value is passed as a second arg. Note: This argument form is not updated in get[next] operations as are the other forms.</dd>
</dl> <h2>Acceptable callback formats</h2>
<p>&lt;callback&gt; may be one of the following forms:</p>
<dl> 
<dt>without arguments</dt> 

</dl> <dl> 
<dt>\&amp;subname</dt> 
 
<dt>sub { ... }</dt> 

</dl> 
<dl> 
<dt>or with arguments</dt> 

</dl> <dl> 
<dt>[ \&amp;subname, $arg1, ... ]</dt> 
 
<dt>[ sub { ... }, $arg1, ... ]</dt> 
 
<dt>[ &quot;method&quot;, $obj, $arg1, ... ]</dt> 

</dl> 
<p>callback will be called when response is received or timeout occurs. the last argument passed to callback will be a SNMP::VarList reference. In case of timeout the last argument will be undef.</p>
<dl> 
<dt>&amp;SNMP::MainLoop([&lt;timeout&gt;, [&lt;callback&gt;]])</dt> 
<dd>to be used with async SNMP::Session calls. MainLoop must be called after initial async calls so return packets from the agent will be processed. If no args supplied this function enters an infinite loop so program must be exited in a callback or externally interrupted. If &lt;timeout(sic)</dd> 
<dt>&amp;<b>SNMP::finish()</b></dt> 
<dd>This function, when called from an <b>SNMP::MainLoop()</b> callback function, will cause the current <b>SNMP::MainLoop()</b> to return after the callback is completed. <b>finish()</b> can be used to terminate an otherwise-infinite MainLoop. A new <b>MainLoop()</b> instance can then be started to handle further requests.</dd>
</dl> <h2>SNMP package variables and functions</h2>
<dl> 
<dt>$SNMP::VERSION</dt> 
<dd>the current version specifier (e.g., 3.1.0)</dd> 
<dt>$SNMP::auto_init_mib</dt> 
<dd>default '1', set to 0 to disable automatic reading of the MIB upon session creation. set to non-zero to call initMib at session creation which will result in MIB loading according to Net-SNMP env. variables (see man mib_api)</dd> 
<dt>$SNMP::verbose</dt> 
<dd>default '0', controls warning/info output of SNMP module, 0 =&gt; no output, 1 =&gt; enables warning/info output from SNMP module itself (is also controlled by SNMP::debugging - see below)</dd> 
<dt>$SNMP::use_long_names</dt> 
<dd>default '0', set to non-zero to enable the use of longer Mib identifiers. see translateObj. will also influence the formatting of &lt;tag&gt; in varbinds returned from 'getnext' operations. Can be set on a per session basis (UseLongNames)</dd> 
<dt>$SNMP::use_sprint_value</dt> 
<dd>default '0', set to non-zero to enable formatting of response values using the snmp libraries snprint_value function. can also be set on a per session basis (see UseSprintValue) Note: returned values may not be suitable for 'set' operations</dd> 
<dt>$SNMP::use_enums</dt> 
<dd>default '0',set non-zero to return values as enums and allow sets using enums where appropriate. integer data will still be accepted for set operations. can also be set on a per session basis (see UseEnums)</dd> 
<dt>$SNMP::use_numeric</dt> 
<dd>default to '0',set to non-zero to have &lt;tags&gt; for 'get' methods returned as numeric OID's rather than descriptions. UseLongNames will be set so that the entire OID will be returned. Set on a per-session basis (see UseNumeric).</dd> 
<dt>$SNMP::best_guess</dt> 
<dd>default '0'. This setting controls how &lt;tags&gt; are parsed. Setting to 0 causes a regular lookup. Setting to 1 causes a regular expression match (defined as -Ib in snmpcmd) and setting to 2 causes a random access lookup (defined as -IR in snmpcmd). Can also be set on a per session basis (see BestGuess)</dd> 
<dt>$SNMP::save_descriptions</dt> 
<dd>default '0',set non-zero to have mib parser save attribute descriptions. must be set prior to mib initialization</dd> 
<dt>$SNMP::debugging</dt> 
<dd>default '0', controls debugging output level within SNMP module and libsnmp</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>enables 'SNMP::verbose' (see above)</dd> 
<dt>2.</dt> 
<dd>level 1 plus <b>snmp_set_do_debugging</b>(1)</dd> 
<dt>3.</dt> 
<dd>level 2 plus <b>snmp_set_dump_packet</b>(1)</dd>
</dl> 
<dl> 
<dt>$SNMP::dump_packet</dt> 
<dd>default '0', set [non-]zero to independently set <b>snmp_set_dump_packet()</b></dd> 
<dt><b>SNMP::register_debug_tokens()</b></dt> 
<dd>Allows to register one or more debug tokens, just like the -D option of snmpd. Each debug token enables a group of debug statements. An example: SNMP::register_debug_tokens(&quot;tdomain,netsnmp_unix&quot;);</dd>
</dl> <h2>%SNMP::MIB</h2>
<p>a tied hash to access parsed MIB information. After the MIB has been loaded this hash allows access to to the parsed in MIB meta-data(the structure of the MIB (i.e., schema)). The hash returns blessed references to SNMP::MIB::NODE objects which represent a single MIB attribute. The nodes can be fetched with multiple 'key' formats - the leaf name (e.g.,sysDescr) or fully/partially qualified name (e.g., system.sysDescr) or fully qualified numeric OID. The returned node object supports the following fields:</p>
<dl> 
<dt>objectID</dt> 
<dd>dotted decimal fully qualified OID</dd> 
<dt>label</dt> 
<dd>leaf textual identifier (e.g., 'sysDescr')</dd> 
<dt>subID</dt> 
<dd>leaf numeric OID component of objectID (e.g., '1')</dd> 
<dt>moduleID</dt> 
<dd>textual identifier for module (e.g., 'RFC1213-MIB')</dd> 
<dt>parent</dt> 
<dd>parent node</dd> 
<dt>children</dt> 
<dd>array reference of children nodes</dd> 
<dt>nextNode</dt> 
<dd>next lexico node <b>(BUG!does not return in lexico order)</b></dd> 
<dt>type</dt> 
<dd>returns application type (see getType for values)</dd> 
<dt>access</dt> 
<dd>returns ACCESS (ReadOnly, ReadWrite, WriteOnly, NoAccess, Notify, Create)</dd> 
<dt>status</dt> 
<dd>returns STATUS (Mandatory, Optional, Obsolete, Deprecated)</dd> 
<dt>syntax</dt> 
<dd>returns 'textualConvention' if defined else 'type'</dd> 
<dt>textualConvention</dt> 
<dd>returns TEXTUAL-CONVENTION</dd> 
<dt>TCDescription</dt> 
<dd>returns the TEXTUAL-CONVENTION's DESCRIPTION field.</dd> 
<dt>units</dt> 
<dd>returns UNITS</dd> 
<dt>hint</dt> 
<dd>returns HINT</dd> 
<dt>enums</dt> 
<dd>returns hash ref {tag =&gt; num, ...}</dd> 
<dt>ranges</dt> 
<dd>returns array ref of hash ref [{low =&gt; num, high =&gt; num}, ...]</dd> 
<dt>description</dt> 
<dd>returns DESCRIPTION ($SNMP::save_descriptions must be set prior to MIB initialization/parsing)</dd> 
<dt>reference</dt> 
<dd>returns the REFERENCE clause</dd> 
<dt>indexes</dt> 
<dd>returns the objects in the INDEX clause</dd> 
<dt>implied</dt> 
<dd>returns true if the last object in the INDEX is IMPLIED</dd>
</dl> <h2>MIB Functions</h2>
<dl> 
<dt>&amp;SNMP::setMib(&lt;file&gt;)</dt> 
<dd>allows dynamic parsing of the mib and explicit specification of mib file independent of environment variables. called with no args acts like initMib, loading MIBs indicated by environment variables (see Net-SNMP mib_api docs). passing non-zero second arg forces previous mib to be freed and replaced <b>(Note: second arg not working since freeing previous</b> <b>Mib is more involved than before)</b>.</dd> 
<dt>&amp;<b>SNMP::initMib()</b></dt> 
<dd>calls library init_mib function if Mib not already loaded - does nothing if Mib already loaded. will parse directories and load modules according to environment variables described in Net-SNMP documentations. (see man mib_api, MIBDIRS, MIBS, MIBFILE(S), etc.)</dd> 
<dt>&amp;SNMP::addMibDirs(&lt;dir&gt;,...)</dt> 
<dd>calls library add_mibdir for each directory supplied. will cause directory(s) to be added to internal list and made available for searching in subsequent loadModules calls</dd> 
<dt>&amp;SNMP::addMibFiles(&lt;file&gt;,...)</dt> 
<dd>calls library read_mib function. The file(s) supplied will be read and all Mib module definitions contained therein will be added to internal mib tree structure</dd> 
<dt>&amp;SNMP::loadModules(&lt;mod&gt;,...)</dt> 
<dd>calls library read_module function. The module(s) supplied will be searched for in the current mibdirs and and added to internal mib tree structure. Passing special &lt;mod&gt;, 'ALL', will cause all known modules to be loaded.</dd> 
<dt>&amp;SNMP::unloadModules(&lt;mod&gt;,...)</dt> 
<dd><b>*Not Implemented*</b></dd> 
<dt>&amp;SNMP::translateObj(&lt;var&gt;[,arg,[arg]])</dt> 
<dd>will convert a text obj tag to an OID and vice-versa. Any iid suffix is retained numerically. Default behaviour when converting a numeric OID to text form is to return leaf identifier only (e.g.,'sysDescr') but when $SNMP::use_long_names is non-zero or a non-zero second arg is supplied it will return a longer textual identifier. An optional third argument of non-zero will cause the module name to be prepended to the text name (e.g. 'SNMPv2-MIB::sysDescr'). When converting a text obj, the $SNMP::best_guess option is used. If no Mib is loaded when called and $SNMP::auto_init_mib is enabled then the Mib will be loaded. Will return 'undef' upon failure.</dd> 
<dt>&amp;SNMP::getType(&lt;var&gt;)</dt> 
<dd>return SNMP data type for given textual identifier OBJECTID, OCTETSTR, INTEGER, NETADDR, IPADDR, COUNTER GAUGE, TIMETICKS, OPAQUE, or undef</dd> 
<dt>&amp;SNMP::mapEnum(&lt;var&gt;)</dt> 
<dd>converts integer value to enumertion tag defined in Mib or converts tag to integer depending on input. the function will return the corresponding integer value *or* tag for a given MIB attribute and value. The function will sense which direction to perform the conversion. Various arg formats are supported</dd>
</dl> <dl> 
<dt>$val = SNMP::mapEnum($varbind);</dt> 
<dd>where $varbind is SNMP::Varbind or equiv. note: $varbind will be updated</dd> 
<dt>$val = SNMP::mapEnum('ipForwarding', 'forwarding');</dt> 
 
<dt>$val = SNMP::mapEnum('ipForwarding', 1);</dt> 

</dl>  <h2>Exported SNMP utility functions</h2>
<p>Note: utility functions do not support async operation yet.</p>
<dl> 
<dt>&amp;<b>snmp_get()</b></dt> 
<dd>takes args of SNMP::Session::new followed by those of SNMP::Session::get</dd> 
<dt>&amp;<b>snmp_getnext()</b></dt> 
<dd>takes args of SNMP::Session::new followed by those of SNMP::Session::getnext</dd> 
<dt>&amp;<b>snmp_set()</b></dt> 
<dd>takes args of SNMP::Session::new followed by those of SNMP::Session::set</dd> 
<dt>&amp;<b>snmp_trap()</b></dt> 
<dd>takes args of SNMP::TrapSession::new followed by those of SNMP::TrapSession::trap</dd>
</dl> <h2>Trouble Shooting</h2>
<p>If problems occur there are number areas to look at to narrow down the possibilities.</p>
<p>The first step should be to test the Net-SNMP installation independently from the Perl5 SNMP interface.</p>
<p>Try running the apps from the Net-SNMP distribution.</p>
<p>Make sure your agent (snmpd) is running and properly configured with read-write access for the community you are using.</p>
<p>Ensure that your MIBs are installed and enviroment variables are set appropriately (see man mib_api)</p>
<p>Be sure to remove old net-snmp installations and ensure headers and libraries from old CMU installations are not being used by mistake.</p>
<p>If the problem occurs during compilation/linking check that the snmp library being linked is actually the Net-SNMP library (there have been name conflicts with existing snmp libs).</p>
<p>Also check that the header files are correct and up to date.</p>
<p>Sometimes compiling the Net-SNMP library with 'position-independent-code' enabled is required (HPUX specifically).</p>
<p>If you cannot resolve the problem you can post to comp.lang.perl.modules or net-snmp-users@net-snmp-users@lists.sourceforge.net</p>
<p>please give sufficient information to analyze the problem (OS type, versions for OS/Perl/Net-SNMP/compiler, complete error output, etc.)</p> <h2>Acknowledgements</h2>
<p>Many thanks to all those who supplied patches, suggestions and feedback.</p>

<pre> Joe Marzot (the original author)
 Wes Hardaker and the net-snmp-coders
 Dave Perkins
 Marcel Wiget
 David Blackburn
 John Stofell
 Gary Hayward
 Claire Harrison
 Achim Bohnet
 Doug Kingston
 Jacques Vidrine
 Carl Jacobsen
 Wayne Marquette
 Scott Schumate
 Michael Slifcak
 Srivathsan Srinivasagopalan
 Bill Fenner
 Jef Peeraer
 Daniel Hagerty
 Karl &quot;Rat&quot; Schilke and Electric Lightwave, Inc.
 Perl5 Porters
 Alex Burger
</pre>
<p>Apologies to any/all who's patch/feature/request was not mentioned or included - most likely it was lost when paying work intruded on my fun. Please try again if you do not see a desired feature. This may actually turn out to be a decent package with such excellent help and the fact that I have more time to work on it than in the past.</p> <h2>AUTHOR</h2>
<p>bugs, comments, questions to net-snmp-users@lists.sourceforge.net</p> <h2>Copyright</h2>
<pre>     Copyright (c) 1995-2000 G. S. Marzot. All rights reserved.
     This program is free software; you can redistribute it and/or
     modify it under the same terms as Perl itself.
     Copyright (c) 2001-2002 Networks Associates Technology, Inc.  All
     Rights Reserved.  This program is free software; you can
     redistribute it and/or modify it under the same terms as Perl
     itself.
</pre>
