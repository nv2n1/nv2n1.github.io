---
title: "NetSNMP::agent(3)"
name: "netsnmp-agent"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsnmp-agent/"
description: "NetSNMP::agent – Perl extension for the net-snmp agent."
---

<p>NetSNMP::agent – Perl extension for the net-snmp agent.</p> <h2>SYNOPSIS</h2>
<pre><code>  use NetSNMP::agent;
  my $agent = new NetSNMP::agent('Name' =&gt; 'my_agent_name');</code></pre><h2>DESCRIPTION</h2>
<p>This module implements an API set to make a SNMP agent act as a snmp agent, a snmp subagent (using the AgentX subagent protocol) and/or embedded perl-APIs directly within the traditional net-snmp agent daemon.</p>
<p>Also see the tutorial about the genaral Net-SNMP C API, which this module implements in a perl-way, and a perl specific tutorial at:</p>

<pre>  http://www.net-snmp.org/tutorial-5/toolkit/
</pre> <h2>EXAMPLES</h2> <h3>Sub-agent example</h3>
<pre>        use NetSNMP::agent (':all');
        use NetSNMP::ASN qw(ASN_OCTET_STR);
        my $value = &quot;hello world&quot;;
        sub myhandler {
            my ($handler, $registration_info, $request_info, $requests) = @_;
            my $request;
            for($request = $requests; $request; $request = $request-&gt;next()) {
                my $oid = $request-&gt;getOID();
                if ($request_info-&gt;getMode() == MODE_GET) {
                    # ... generally, you would calculate value from oid
                    if ($oid == new NetSNMP::OID(&quot;.1.3.6.1.4.1.8072.9999.9999.7375.1.0&quot;)) {
                        $request-&gt;setValue(ASN_OCTET_STR, $value);
                    }
                } elsif ($request_info-&gt;getMode() == MODE_GETNEXT) {
                    # ... generally, you would calculate value from oid
                    if ($oid &lt; new NetSNMP::OID(&quot;.1.3.6.1.4.1.8072.9999.9999.7375.1.0&quot;)) {
                        $request-&gt;setOID(&quot;.1.3.6.1.4.1.8072.9999.9999.7375.1.0&quot;);
                        $request-&gt;setValue(ASN_OCTET_STR, $value);
                    }
                } elsif ($request_info-&gt;getMode() == MODE_SET_RESERVE1) {
                    if ($oid != new NetSNMP::OID(&quot;.1.3.6.1.4.1.8072.9999.9999.7375.1.0&quot;)) {  # do error checking here
                        $request-&gt;setError($request_info, SNMP_ERR_NOSUCHNAME);
                    }
                } elsif ($request_info-&gt;getMode() == MODE_SET_ACTION) {
                    # ... (or use the value)
                    $value = $request-&gt;getValue();
                }
            }
        }
        my $agent = new NetSNMP::agent(
                                # makes the agent read a my_agent_name.conf file
                                'Name' =&gt; &quot;my_agent_name&quot;,
                                'AgentX' =&gt; 1
                                );
        $agent-&gt;register(&quot;my_agent_name&quot;, &quot;.1.3.6.1.4.1.8072.9999.9999.7375&quot;,
                         \&amp;myhandler);
        my $running = 1;
        while($running) {
                $agent-&gt;agent_check_and_process(1);
        }
        $agent-&gt;shutdown();
</pre> <h3>Embedded agent example</h3>
<pre>        # place this in a .pl file, and then in your snmpd.conf file put:
        #    perl do '/path/to/file.pl';
        use NetSNMP::agent;
        my $agent;
        sub myhandler {
            my ($handler, $registration_info, $request_info, $requests) = @_;
            # ...
        }
        $agent = new NetSNMP::agent(
                                'Name' =&gt; 'my_agent_name'
                                );
        $agent-&gt;register(&quot;my_agent_name&quot;, &quot;.1.3.6.1.4.1.8072.9999.9999.7375&quot;,
                         \&amp;myhandler);
        $agent-&gt;main_loop();
</pre> <h2>CONSTRUCTOR</h2>
<pre>    new ( OPTIONS )
        This is the constructor for a new NetSNMP::agent object.
    Possible options are:
        Name    - Name of the agent (optional, defaults to &quot;perl&quot;)
                  (The snmp library will read a NAME.conf snmp
                  configuration file based on this argument.)
        AgentX  - Make us a sub-agent (0 = false, 1 = true)
                  (The Net-SNMP master agent must be running first)
        Ports   - Ports this agent will listen on (EG: &quot;udp:161,tcp:161&quot;)
    Example:
        $agent = new NetSNMP::agent(
                                 'Name' =&gt; 'my_agent_name',
                                 'AgentX' =&gt; 1
                                 );
</pre> <h2>METHODS</h2>
<pre>    register (NAME, OID, \&amp;handler_routine )
        Registers the callback handler with given OID.
        $agent-&gt;register();
        A return code of 0 indicates no error.
    agent_check_and_process ( BLOCKING )
        Run one iteration of the main loop.
        BLOCKING - Blocking or non-blocking call. 1 = true, 0 = false.
        $agent-&gt;agent_check_and_process(1);
    main_loop ()
        Runs the agent in a loop. Does not return.
    shutdown ()
        Nicely shuts down the agent or sub-agent.
        $agent-&gt;shutdown();
</pre> <h2>HANDLER CALLBACKS</h2>
<pre>    handler ( HANDLER, REGISTRATION_INFO, REQUEST_INFO, REQUESTS )
        The handler is called with the following parameters:
        HANDLER                 - FIXME
        REGISTRATION_INFO       - what are the correct meanings of these?
        REQUEST_INFO            -
        REQUESTS                -
    Example handler:
        sub myhandler {
            my ($handler, $reg_info, $request_info, $requests) = @_;
            # ...
        }
</pre>
<p>The handler subroutine will be called when a SNMP request received by the agent for anything below the registered OID. The handler is passed 4 arguments: $handler, $registration_info, $request_info, $requests. These match the arguments passed to the C version of the same API. Note that they are not entirely complete objects but are functional &quot;enough&quot; at this point in time.</p> <h3>$request_info object functions</h3>
<pre>    getMode ()
        Returns the mode of the request. See the MODES section for
        list of valid modes.
        $mode = $request-&gt;getMode();
</pre> <h3>$registration_info object functions</h3>
<pre>    getRootOID ()
        Returns a NetSNMP::OID object that describes the registration
        point that the handler is getting called for (in case you
        register one handler function with multiple OIDs, which should
        be rare anyway)
        $root_oid = $request-&gt;getRootOID();
</pre> <h3>$request object functions</h3>
<pre>    next ()
        Returns the next request in the list or undef if there is no
        next request.
        $request = $request-&gt;next();
    getOID ()
        Returns the oid of the request (a NetSNMP::OID class).
        $oid = $request-&gt;getOID();
    setOID (new NetSNMP::OID(&quot;someoid&quot;))
        Sets the OID of the request to a passed oid value.  This
        should generally only be done during handling of GETNEXT
        requests.
        $request-&gt;setOID(new NetSNMP::OID(&quot;someoid&quot;));
    getValue ()
        Returns the value of the request. Used for example when
        setting values.
        $value = $request-&gt;getValue();
        FIXME: how to get the type of the value? Is it even available?
               [Wes: no, not yet.]
    setValue ( TYPE, DATA )
        Sets the data to be returned to the daemon.
        Returns 1 on success, 0 on error.
        TYPE - Type of the data. See NetSNMP::ASN for valid types.
        DATA - The data to return.
        $ret = $request-&gt;setValue(ASN_OCTET_STR, &quot;test&quot;);
    setError ( REQUEST_INFO, ERROR_CODE )
        Sets the given error code for the request. See the ERROR CODES
        section for list of valid codes.
        $request-&gt;setError($request_info, SNMP_ERR_NOTWRITABLE);
    getProcessed ()
        The processed flag indicates that a request does not need to
        be dealt with because someone else (a higher handler) has
        dealt with it already.
        $processed = $request-&gt;getProcessed();
    setProcessed ( PROCESSED )
        Sets the processed flag flag in the request.  You generally
        should not have to set this yourself.
        PROCESSED - 0 = false, 1 = true
        $request-&gt;setProcessed(1);
    getDelegated ()
        If you can handle a request in the background or at a future
        time (EG, you're waiting on a file handle, or network traffic,
        or ...), the delegated flag can be set in the request.  When
        the request is processed in the future the flag should be set
        back to 0 so the agent will know that it can wrap up the
        original request and send it back to the manager.  This has
        not been tested within perl, but it hopefully should work.
        $delegated = $request-&gt;getDelegated();
    setDelegated ( DELEGATED )
        Sets the delegated flag.
        DELEGATED - 0 = false, 1 = true
        $request-&gt;setDelegated(1);
    getRepeat ()
        The repeat flag indicates that a getbulk operation is being
        handled and this indicates how many answers need to be
        returned.  Generally, if you didn't register to directly
        handle getbulk support yourself, you won't need to deal with
        this value.
        $repeat = $request-&gt;getRepeat();
    setRepeat ( REPEAT )
        Sets the repeat count (decrement after answering requests if
        you handle getbulk requests yourself)
        REPEAT -  repeat count FIXME
        $request-&gt;setRepeat(5);
    getSourceIp ()
        Gets the IPv4 address of the device making the request to the handler.
        use Socket;
        print &quot;Source: &quot;, inet_ntoa($request-&gt;getSourceIp()), &quot;\n&quot;;
    getDestIp ()
        Gets the IPv4 address of the destination that the request was sent to.
        use Socket;
        print &quot;Destination: &quot;, inet_ntoa($request-&gt;getDestIp()), &quot;\n&quot;;
</pre> <h2>MODES</h2>
<pre>        MODE_GET
        MODE_GETBULK
        MODE_GETNEXT
        MODE_SET_ACTION
        MODE_SET_BEGIN
        MODE_SET_COMMIT
        MODE_SET_FREE
        MODE_SET_RESERVE1
        MODE_SET_RESERVE2
        MODE_SET_UNDO
</pre> <h2>ERROR CODES</h2>
<pre>        SNMP_ERR_NOERROR
        SNMP_ERR_TOOBIG
        SNMP_ERR_NOSUCHNAME
        SNMP_ERR_BADVALUE
        SNMP_ERR_READONLY
        SNMP_ERR_GENERR
        SNMP_ERR_NOACCESS
        SNMP_ERR_WRONGTYPE
        SNMP_ERR_WRONGLENGTH
        SNMP_ERR_WRONGENCODING
        SNMP_ERR_WRONGVALUE
        SNMP_ERR_NOCREATION
        SNMP_ERR_INCONSISTENTVALUE
        SNMP_ERR_RESOURCEUNAVAILABLE
        SNMP_ERR_COMMITFAILED
        SNMP_ERR_UNDOFAILED
        SNMP_ERR_AUTHORIZATIONERROR
        SNMP_ERR_NOTWRITABLE
</pre> <h2>AUTHOR</h2>
<p>Please mail the net-snmp-users@lists.sourceforge.net mailing list for help, questions or comments about this module.</p>
<p>Module written by: <br/> Wes Hardaker &lt;hardaker@users.sourceforge.net&gt;</p>
<p>Documentation written by: <br/> Toni Willberg &lt;toniw@iki.fi&gt; <br/> Wes Hardaker &lt;hardaker@users.sourceforge.net&gt;</p> <h2>SEE ALSO</h2>
<p><b>NetSNMP::OID</b>(3), <b>NetSNMP::ASN</b>(3), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
