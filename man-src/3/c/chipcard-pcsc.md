---
title: "Chipcard::PCSC(3)"
name: "chipcard-pcsc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chipcard-pcsc/"
description: "Chipcard::PCSC – Smart card reader interface library"
---

<p>Chipcard::PCSC – Smart card reader interface library</p> <h2>SYNOPSIS</h2>
<pre><code> my $hContext = new Chipcard::PCSC();
 @ReadersList = $hContext-&gt;ListReaders ();
 $hContext-&gt;GetStatusChange(\@readers_states, $timeout);
 $apdu = Chipcard::PCSC::array_to_ascii(@apdu);
 @apdu = Chipcard::PCSC::ascii_to_array($apdu);
 $hContext = undef;</code></pre><h2>DESCRIPTION</h2>
<p>The PCSC module implements the Chipcard::PCSC class. Objects of this class are used to communicate with the PCSC-lite daemon (see <b><i>pcscd</i></b><i>(1)</i> for more information).</p>
<p>PC/SC represents an abstraction layer to smart card readers. It provides a communication layer with a wide variety of smart card readers through a standardized API.</p>
<p>A PCSC object can be used to communicate with more than one reader through Chipcard::PCSC::Card objects. Please read Chipcard::PCSC::Card for extended information on how to talk to a smart card reader.</p>
<p>A PCSC object uses the following property: &quot;$pcsc_object-&gt;{hContext}&quot; the context returned by the pcsc library</p> <h2>CONSTRUCTORS</h2>
<p>The following methods can be used to construct a PCSC object:</p>
<dl> 
<dt>•</dt> 
<dd><b>$hContext</b><b> = new Chipcard::PCSC($scope, </b><b>$remote_host</b><b>);</b></dd>
</dl> <ul> <li>$scope is the scope of the connection to the PC/SC daemon. It can be any of the following:  <pre> $Chipcard::PCSC::SCARD_SCOPE_USER     (not used by PCSClite);
 $Chipcard::PCSC::SCARD_SCOPE_TERMINAL (not used by PCSClite);
 $Chipcard::PCSC::SCARD_SCOPE_SYSTEM   Services on the local machine;
 $Chipcard::PCSC::SCARD_SCOPE_GLOBAL   Services on a remote host.
    </pre> </li> <li>$remote_host is the host name of the remote machine to contact. It is only used when $scope is equal to $Chipcard::PCSC::SCARD_SCOPE_GLOBAL. A null value means <i>localhost</i>.</li>
</ul> 
<ul> <li><b>$hContext</b><b> = new Chipcard::PCSC($scope);</b> <p>This method is equivalent to:</p>  <pre> $hContext = new Chipcard::PCSC($scope, 0);
    </pre> </li> <li><b>$hContext</b><b> = new Chipcard::PCSC();</b> <p>This method is equivalent to:</p>  <pre> $hContext = new Chipcard::PCSC($Chipcard::PCSC::SCARD_SCOPE_SYSTEM, 0);
    </pre> </li>
</ul> <h2>CONSTRUCTION FAILURE</h2>
<p>Chipcard::PCSC constructors return an &quot;undef&quot; value when the object can not be created. $Chipcard::PCSC::errno can be used to get more information about the error. (See section &quot;ERROR HANDLING&quot; below for more information)</p> <h2>Chipcard::PCSC METHODS</h2>
<p>Here is a list of all the methods that can be used with a PCSC object.</p>
<ul> <li><b>hContext-&gt;ListReaders( </b><b>$group</b><b> );</b> <p>This method returns the available readers in the given $group. If omitted, $group defaults to a null value meaning &quot;all groups&quot;. Please note that as of this writing, $group can safely be omitted as it is not used by PCSClite.</p> <p>The return value upon successful completion is an array of strings: one string by available reader. If an error occurred, the undef value is returned and $Chipcard::PCSC::errno should be used to get more information about the error. (See section &quot;ERROR HANDLING&quot; below for more information). The following example describes the use of ListReaders:</p>  <pre> $hContext = new Chipcard::PCSC();
 die (&quot;Can't create the PCSC object: $Chipcard::PCSC::errno\n&quot;)
        unless (defined $hContext);
 @ReadersList = $hContext-&gt;ListReaders ();
 die (&quot;Can't get readers' list: $Chipcard::PCSC::errno\n&quot;)
        unless (defined($ReadersList[0]));
 $, = &quot;\n  &quot;;
 print @ReadersList . &quot;\n&quot;;
    </pre> </li> <li><b>$hContext</b><b>-&gt;GetStatusChange(\@readers_states, </b><b>$timeout</b><b>);</b> <p>The method &quot;$hContext-&gt;GetStatusChange(\@readers_states, $timeout)&quot; uses a reference to a list of hashes.</p>  <pre> # create the list or readers to watch
 map { push @readers_states, ({'reader_name'=&gt;&quot;$_&quot;}) } @ReadersList;
 @StatusResult = $hContext-&gt;GetStatusChange(\@readers_states);
    </pre> <p>The keys of the hash are: 'reader_name', 'current_state', 'event_state' and 'ATR'.</p> <p>To detect a status change you have to first get the status and then copy the 'event_state' in the 'current_state'. The method will return when both states are different or a timeout occurs.</p>  <pre> @StatusResult = $hContext-&gt;GetStatusChange(\@readers_states);
 foreach $reader (@readers_states)
 {
   $reader-&gt;{current_state} = $reader-&gt;{event_state};
 }
 @StatusResult = $hContext-&gt;GetStatusChange(\@readers_states);
    </pre> </li> <li><b>$hContext</b><b>-&gt;GetStatusChange(\@readers_states);</b> <p>This method is equivalent to:</p>  <pre> $hContext-&gt;GetStatusChange(\@readers_states, 0xFFFFFFFF);
    </pre> <p>The timeout is set to infinite.</p> </li> <li><b>$apdu_ref</b><b> = Chipcard::PCSC::ascii_to_array($apdu);</b> <p>The method Chipcard::PCSC::Card::Transmit() uses references to arrays as in and out parameters. The Chipcard::PCSC::ascii_to_array() is used to transform an APDU in ASCII format to a reference to an array in the good format.</p> <p>Example:</p>  <pre> $SendData = Chipcard::PCSC::ascii_to_array(&quot;00 A4 01 00 02 01 00&quot;);
    </pre> </li> <li><b>$apdu</b><b> = Chipcard::PCSC::array_to_ascii($apdu_ref);</b> <p>This method is used to convert the result of a Chipcard::PCSC::Card::Transmit() into ASCII format.</p> <p>Example:</p>  <pre> $RecvData = $hCard-&gt;Transmit($SendData);
 print Chipcard::PCSC::array_to_ascii($RecvData);
    </pre> </li>
</ul> <h2>ERROR HANDLING</h2>
<p>All functions from PCSC objects save the return value in a global variable called $Chipcard::PCSC::errno. This variable therefore holds the latest status of PCSC.</p>
<p>It is a double-typed magical variable that behaves just like $!. This means that it both holds a numerical value describing the error and the corresponding string. The numerical value may change from a system to another as it depends on the PCSC library...</p>
<p>Here is a small example of how to use it:</p>

<pre> $hContext = new Chipcard::PCSC();
 die (&quot;Can't create the PCSC object: $Chipcard::PCSC::errno\n&quot;)
     unless (defined $hContext);
</pre>
<p>In case the last call was successful, $Chipcard::PCSC::errno contains the &quot;SCARD_S_SUCCESS&quot; status. Here is a list of all possible error codes. They are defined as read-only variables with in the PCSC module:</p>

<pre> $Chipcard::PCSC::SCARD_S_SUCCESS
 $Chipcard::PCSC::SCARD_E_CANCELLED
 $Chipcard::PCSC::SCARD_E_CANT_DISPOSE
 $Chipcard::PCSC::SCARD_E_CARD_UNSUPPORTED
 $Chipcard::PCSC::SCARD_E_DUPLICATE_READER
 $Chipcard::PCSC::SCARD_E_INSUFFICIENT_BUFFER
 $Chipcard::PCSC::SCARD_E_INVALID_ATR
 $Chipcard::PCSC::SCARD_E_INVALID_HANDLE
 $Chipcard::PCSC::SCARD_E_INVALID_PARAMETER
 $Chipcard::PCSC::SCARD_E_INVALID_TARGET
 $Chipcard::PCSC::SCARD_E_INVALID_VALUE
 $Chipcard::PCSC::SCARD_E_NO_MEMORY
 $Chipcard::PCSC::SCARD_E_NO_SERVICE
 $Chipcard::PCSC::SCARD_E_NO_SMARTCARD
 $Chipcard::PCSC::SCARD_E_NOT_READY
 $Chipcard::PCSC::SCARD_E_NOT_TRANSACTED
 $Chipcard::PCSC::SCARD_E_PCI_TOO_SMALL
 $Chipcard::PCSC::SCARD_E_PROTO_MISMATCH
 $Chipcard::PCSC::SCARD_E_READER_UNAVAILABLE
 $Chipcard::PCSC::SCARD_E_READER_UNSUPPORTED
 $Chipcard::PCSC::SCARD_E_SERVICE_STOPPED
 $Chipcard::PCSC::SCARD_E_SHARING_VIOLATION
 $Chipcard::PCSC::SCARD_E_SYSTEM_CANCELLED
 $Chipcard::PCSC::SCARD_E_TIMEOUT
 $Chipcard::PCSC::SCARD_E_UNKNOWN_CARD
 $Chipcard::PCSC::SCARD_E_UNKNOWN_READER
 $Chipcard::PCSC::SCARD_E_UNSUPPORTED_FEATURE
 $Chipcard::PCSC::SCARD_W_REMOVED_CARD
 $Chipcard::PCSC::SCARD_W_RESET_CARD
 $Chipcard::PCSC::SCARD_W_SECURITY_VIOLATION
 $Chipcard::PCSC::SCARD_W_UNPOWERED_CARD
 $Chipcard::PCSC::SCARD_W_UNRESPONSIVE_CARD
 $Chipcard::PCSC::SCARD_W_UNSUPPORTED_CARD
</pre>
<p>PCSClite users will also be able to use the following (PCSClite specific) codes:</p>

<pre> $Chipcard::PCSC::SCARD_INSERTED
 $Chipcard::PCSC::SCARD_REMOVED
 $Chipcard::PCSC::SCARD_RESET
 $Chipcard::PCSC::SCARD_SCOPE_GLOBAL
</pre>
<p>In addition, the wrapper defines:</p>

<pre> $Chipcard::PCSC::SCARD_P_ALREADY_CONNECTED
 $Chipcard::PCSC::SCARD_P_NOT_CONNECTED
</pre> <h2>SEE ALSO</h2>
<p><b><i>pcscd</i></b><i>(1)</i> manpage has useful information about PC/SC lite. Chipcard::PCSC::Card manpage gives information about how to communicate with a reader and the smart card inside it.</p> <h2>COPYRIGHT</h2>
<p>(C) Lionel VICTOR &amp; Ludovic ROUSSEAU, 2001-2004, GNU GPL (C) Ludovic ROUSSEAU, 2005-2008, GNU GPL</p> <h2>AUTHORS / ACKNOWLEDGEMENT</h2>
<pre> Lionel VICTOR &lt;lionel.victor@unforgettable.com&gt;
               &lt;lionel.victor@free.fr&gt;
 Ludovic ROUSSEAU &lt;ludovic.rousseau@free.fr&gt;
</pre>
