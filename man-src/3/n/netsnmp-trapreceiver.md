---
title: "NetSNMP::TrapReceiver(3)"
name: "netsnmp-trapreceiver"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsnmp-trapreceiver/"
description: "NetSNMP::TrapReceiver – Embedded perl trap handling for Net-SNMP's snmptrapd"
---

<p>NetSNMP::TrapReceiver – Embedded perl trap handling for Net-SNMP's snmptrapd</p> <h2>SYNOPSIS</h2>
<p>Put the following lines in your snmptrapd.conf file:</p><pre><code>  perl NetSNMP::TrapReceiver::register("trapOID", \&amp;myfunc);</code></pre><h2>ABSTRACT</h2>
<p>The NetSNMP::TrapReceiver module is used to register perl subroutines into the Net-SNMP snmptrapd process. Net-SNMP MUST have been configured using --enable-embedded-perl. Registration of functions is then done through the snmptrapd.conf configuration file. This module can NOT be used in a normal perl script to receive traps. It is intended solely for embedded use within the snmptrapd daemon.</p> <h2>DESCRIPTION</h2>
<p>Within the snmptrapd.conf file, the keyword &quot;perl&quot; may be used to call any perl expression and using this ability, you can use the NetSNMP::TrapReceiver module to register functions which will be called every time a given notification (a trap or an inform) is received. Registered functions are called with 2 arguments. The first is a reference to a hash containing information about how the trap was received (what version of the SNMP protocol was used, where it came from, what SNMP user name or community name it was sent under, etc). The second argument is a reference to an array containing the variable bindings (OID and value information) that define the noification itself. Each variable is itself a reference to an array containing four values: a NetSNMP::OID object, a string representation of the value that came associated with it, the value's numeric type (see NetSNMP::ASN for further details on SNMP typing information), and the raw value of the trap, encoded according to its type, 64-bit integer types are returned as strings, integer types as integers, strings as strings, object identifiers as NetSNMP::OID objects, and any other types as undefs.</p>
<p>Registered functions should return one of the following values:</p>
<dl> 
<dt>NETSNMPTRAPD_HANDLER_OK</dt> 
<dd>Handling the trap succeeded, but lets the snmptrapd daemon check for further appropriate handlers.</dd> 
<dt>NETSNMPTRAPD_HANDLER_FAIL</dt> 
<dd>Handling the trap failed, but lets the snmptrapd daemon check for further appropriate handlers.</dd> 
<dt>NETSNMPTRAPD_HANDLER_BREAK</dt> 
<dd>Stops evaluating the list of handlers for this specific trap, but lets the snmptrapd daemon apply global handlers.</dd> 
<dt>NETSNMPTRAPD_HANDLER_FINISH</dt> 
<dd>Stops searching for further appropriate handlers.</dd>
</dl>
<p>If a handler function does not return anything appropriate or even nothing at all, a return value of NETSNMPTRAPD_HANDLER_OK is assumed.</p>
<p>Subroutines are registered using the NetSNMP::TrapReceiver::register function, which takes two arguments. The first is a string describing the notification you want to register for (such as &quot;linkUp&quot; or &quot;MyMIB::MyTrap&quot; or &quot;.1.3.6.1.4.1.2021....&quot;). Two special keywords can be used in place of an OID: &quot;default&quot; and &quot;all&quot;. The &quot;default&quot; keyword indicates you want your handler to be called in the case where no other handlers are called. The &quot;all&quot; keyword indicates that the handler should ALWAYS be called for every notification.</p> <h2>EXAMPLE</h2>
<p>As an example, put the following code into a file (say &quot;/usr/local/share/snmp/mytrapd.pl&quot;):</p>

<pre>  #!/usr/bin/perl
  sub my_receiver {
      print &quot;********** PERL RECEIVED A NOTIFICATION:\n&quot;;
      # print the PDU info (a hash reference)
      print &quot;PDU INFO:\n&quot;;
      foreach my $k(keys(%{$_[0]})) {
        if ($k eq &quot;securityEngineID&quot; || $k eq &quot;contextEngineID&quot;) {
          printf &quot;  %-30s 0x%s\n&quot;, $k, unpack('h*', $_[0]{$k});
        }
        else {
          printf &quot;  %-30s %s\n&quot;, $k, $_[0]{$k};
        }
      }
      # print the variable bindings:
      print &quot;VARBINDS:\n&quot;;
      foreach my $x (@{$_[1]}) { 
          printf &quot;  %-30s type=%-2d value=%s\n&quot;, $x-&gt;[0], $x-&gt;[2], $x-&gt;[1]; 
      }
  }
  NetSNMP::TrapReceiver::register(&quot;all&quot;, \&amp;my_receiver) || 
    warn &quot;failed to register our perl trap handler\n&quot;;
  print STDERR &quot;Loaded the example perl snmptrapd handler\n&quot;;
</pre>
<p>Then, put the following line in your snmprapd.conf file:</p>

<pre>  perl do &quot;/usr/local/share/snmp/mytrapd.pl&quot;;
</pre>
<p>Start snmptrapd (as root, and the following other opions make it stay in the foreground and log to stderr):</p>

<pre>  snmptrapd -f -Le
</pre>
<p>You should see it start up and display the final message from the end of the above perl script:</p>

<pre>  Loaded the perl snmptrapd handler
  2004-02-11 10:08:45 NET-SNMP version 5.2 Started.
</pre>
<p>Then, if you send yourself a fake trap using the following example command:</p>

<pre>  snmptrap -v 2c -c mycommunity localhost 0 linkUp ifIndex.1 i 1 \
      ifAdminStatus.1 i up ifOperStatus.1 i up ifDescr s eth0
</pre>
<p>You should see the following output appear from snmptrapd as your perl code gets executed:</p>

<pre>  ********** PERL RECEIVED A NOTIFICATION:
  PDU INFO:
    notificationtype               TRAP
    receivedfrom                   127.0.0.1
    version                        1
    errorstatus                    0
    messageid                      0
    community                      mycommunity
    transactionid                  2
    errorindex                     0
    requestid                      765160220
  VARBINDS:
    sysUpTimeInstance              type=67 value=0:0:00:00.00
    snmpTrapOID.0                  type=6  value=linkUp
    ifIndex.1                      type=2  value=1
    ifAdminStatus.1                type=2  value=1
    ifOperStatus.1                 type=2  value=1
    ifDescr                        type=4  value=&quot;eth0&quot;
</pre> <h3>Passing Arguments</h3>
<p>If you need to pass arguments in to the script, you'll need to do it by one of two methods:</p>
<p><i>Using Subroutines</i></p>
<p>You can either define a subroutine in the file rather than have the file itself do something. IE, in the file if you put:</p>

<pre>  sub foo {
     print &quot;$_[0]\n&quot;;
  }
</pre>
<p>and then put these lines in the snmptrapd.conf file:</p>

<pre>  perl do /path/to/script
  perl foo(&quot;hello world&quot;);
  perl foo(&quot;now I am passing something different&quot;);
</pre>
<p>It'd call the foo function twice, and print the results to the console where snmptrapd was started.</p>
<p><i>Using Variables</i></p>
<p>Or you could always set a variable ahead of time:</p>

<pre>  perl $myVariable = 42;
  perl do /path/to/script
</pre>
<p>And have the script look for and use the $myVariable value in the script</p> <h2>EXPORT</h2>
<p>None by default.</p> <h3>Exportable constants</h3>
<pre>  NETSNMPTRAPD_AUTH_HANDLER
  NETSNMPTRAPD_HANDLER_BREAK
  NETSNMPTRAPD_HANDLER_FAIL
  NETSNMPTRAPD_HANDLER_FINISH
  NETSNMPTRAPD_HANDLER_OK
  NETSNMPTRAPD_POST_HANDLER
  NETSNMPTRAPD_PRE_HANDLER
</pre> <h2>SEE ALSO</h2>
<p>NetSNMP::OID, NetSNMP::ASN</p>
<p><b><a href="/docs/linux/man/5-snmptrapd-conf/">snmptrapd.conf</a></b>(5) for configuring the Net-SNMP trap receiver.</p>
<p><b><a href="/docs/linux/man/5-snmpd-conf/">snmpd.conf</a></b>(5) for configuring the Net-SNMP snmp agent for sending traps.</p>
<p>http://www.Net-SNMP.org/</p> <h2>AUTHOR</h2>
<p>W. Hardaker, &lt;hardaker@users.sourceforge.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004 by W. Hardaker</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
