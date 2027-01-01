---
title: "Mon::Config(3)"
name: "mon-config"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mon-config/"
description: "Mon::Client – Methods for interaction with Mon client"
---

<p>Mon::Client – Methods for interaction with Mon client</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mon::Client;</code></pre><h2>DESCRIPTION</h2>
<pre>    Mon::Client is used to interact with &quot;mon&quot; clients. It supports
    a protocol-independent API for retrieving the status of the mon
    server, and performing certain operations, such as disableing hosts
    and service checks.
</pre> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Creates a new object. A hash can be supplied which sets the default values. An example which contains all of the variables that you can initialize:  <pre>    $c = new Mon::Client (
        host =&gt; &quot;monhost&quot;,
        port =&gt; 2583,
        username =&gt; &quot;foo&quot;,
        password =&gt; &quot;bar&quot;,
    );
    </pre> </dd> 
<dt>password (pw)</dt> 
<dd>If <i>pw</i> is provided, sets the password. Otherwise, returns the currently set password.</dd> 
<dt>host (host)</dt> 
<dd>If <i>host</i> is provided, sets the mon host. Otherwise, returns the currently set mon host.</dd> 
<dt>port (portnum)</dt> 
<dd>If <i>portnum</i> is provided, sets the mon port number. Otherwise, returns the currently set port number.</dd> 
<dt>username (user)</dt> 
<dd>If <i>user</i> is provided, sets the user login. Otherwise, returns the currently set user login.</dd> 
<dt>prot</dt> 
<dd>If <i>protocol</i> is provided, sets the protocol, specified by a string which is of the form &quot;1.2.3&quot;, where &quot;1&quot; is the major revision, &quot;2&quot; is the minor revision, and &quot;3&quot; is the sub-minor revision. If <i>protocol</i> is not provided, the currently set protocol is returned.</dd> 
<dt>protid ([protocol])</dt> 
<dd>Returns true if client and server protocol match, false otherwise. Implicitly called by <b>connect</b>. If protocol is specified as an integer, supplies that protocol version to the server for verification.</dd> 
<dt>version</dt> 
<dd>Returns the protocol version of the remote server.</dd> 
<dt>error</dt> 
<dd>Returns the error string from set by the last method, or undef if there was no error.</dd> 
<dt>connected</dt> 
<dd>Returns 0 (not connected) or 1 (connected).</dd> 
<dt>connect (%args)</dt> 
<dd>Connects to the server. If <b>host</b> and <b>port</b> have not been set, uses the defaults. Returns <i>undef</i> on error. If $args{&quot;skip_protid&quot;} is true, skip protocol identification upon connect.</dd> 
<dt>disconnect</dt> 
<dd>Disconnects from the server. Return <i>undef</i> on error.</dd> 
<dt>login ( %hash )</dt> 
<dd><b>%hash</b><b></b> is optional, but if specified, should contain two keys, <b>username</b> and <b>password</b>. <p>Performs the &quot;login&quot; command to authenticate the user to the server. Uses <b>username</b> and <b>password</b> if specified, otherwise uses the username and password previously set by those methods, respectively.</p> </dd> 
<dt>checkauth ( command )</dt> 
<dd>Checks to see if the specified command, as executed by the current user, is authorized by the server, without actually executing the command. Returns 1 (command is authorized) or 0 (command is not authorized).</dd> 
<dt>disable_watch ( watch )</dt> 
<dd>Disables <b>watch</b>.</dd> 
<dt>disable_service ( watch, service )</dt> 
<dd>Disables a service, as specified by <b>watch</b> and <b>service</b>.</dd> 
<dt>disable_host ( host )</dt> 
<dd>Disables <b>host</b>.</dd> 
<dt>enable_watch ( watch )</dt> 
<dd>Enables <b>watch</b>.</dd> 
<dt>enable_service ( watch, service )</dt> 
<dd>Enables a service as specified by <b>watch</b> and <b>service</b>.</dd> 
<dt>enable_host ( host )</dt> 
<dd>Enables <b>host</b>.</dd> 
<dt>set ( group, service, var, val )</dt> 
<dd>Sets <b>var</b> in <b>group,service</b> to <b>val</b>. Returns undef on error.</dd> 
<dt>get ( group, service, var )</dt> 
<dd>Gets variable <b>var</b> in <b>group,service</b> and returns it, or undef on error.</dd> 
<dt>quit</dt> 
<dd>Logs out of the server. This method should be followed by a call to the <b>disconnect</b> method.</dd> 
<dt>list_descriptions</dt> 
<dd>Returns a hash of service descriptions, indexed by watch and service. For example:  <pre>    %desc = $mon-&gt;list_descriptions;
    print &quot;$desc{'watchname'}-&gt;{'servicename'}\n&quot;;
    </pre> </dd> 
<dt>list_deps</dt> 
<dd>Lists dependency expressions and their components for all services. If there is no dependency for a particular service, then the value will be &quot;NONE&quot;.  <pre>    %deps = $mon-&gt;list_deps;
    foreach $watch (keys %deps) {
        foreach $service (keys %{$deps{$watch}}) {
            my $sref = \%{$deps{$watch}-&gt;{$service}};
            print &quot;expr ($watch,$service) = $sref-&gt;{expression}\n&quot;;
            print &quot;components ($watch,$service) = @{$sref-&gt;{components}}\n&quot;;
        }
    }
    </pre> </dd> 
<dt>list_group ( hostgroup )</dt> 
<dd>Lists members of <b>hostgroup</b>. Returns an array of each member.</dd> 
<dt>list_watch</dt> 
<dd>Returns an array of all the defined watch groups and services.  <pre>    foreach $w ($mon-&gt;list_watch) {
        print &quot;group=$w-&gt;[0] service=$w-&gt;[1]\n&quot;;
    }
    </pre> </dd> 
<dt>list_opstatus ( [group1, service1], ... )</dt> 
<dd>Returns a hash of per-service operational statuses, as indexed by watch and service. The list of anonymous arrays is optional, and if is not provided then the status of all groups and services will be queried.  <pre>    %s = $mon-&gt;list_opstatus;
    foreach $watch (keys %s) {
        foreach $service (keys %{$s{$watch}}) {
            foreach $var (keys %{$s{$watch}{$service}}) {
                print &quot;$watch $service $var=$s{$watch}{$service}{$var}\n&quot;;
            }
        }
    }
    </pre> </dd> 
<dt>list_failures</dt> 
<dd>Returns a hash in the same manner as <b>list_opstatus</b>, but only the services which are in a failure state.</dd> 
<dt>list_successes</dt> 
<dd>Returns a hash in the same manner as <b>list_opstatus</b>, but only the services which are in a success state.</dd> 
<dt>list_disabled</dt> 
<dd>Returns a hash of disabled watches, services, and hosts.  <pre>    %d = $mon-&gt;list_disabled;
    foreach $group (keys %{$d{&quot;hosts&quot;}}) {
        foreach $host (keys %{$d{&quot;hosts&quot;}{$group}}) {
            print &quot;host $group/$host disabled\n&quot;;
        }
    }
    foreach $watch (keys %{$d{&quot;services&quot;}}) {
        foreach $service (keys %{$d{&quot;services&quot;}{$watch}}) {
            print &quot;service $watch/$service disabled\n&quot;;
        }
    }
    for (keys %{$d{&quot;watches&quot;}}) {
        print &quot;watch $_ disabled\n&quot;;
    }
    </pre> </dd> 
<dt>list_alerthist</dt> 
<dd>Returns an array of hash references containing the alert history.  <pre>    @a = $mon-&gt;list_alerthist;
    for (@a) {
        print join (&quot; &quot;,
            $_-&gt;{&quot;type&quot;},
            $_-&gt;{&quot;watch&quot;},
            $_-&gt;{&quot;service&quot;},
            $_-&gt;{&quot;time&quot;},
            $_-&gt;{&quot;alert&quot;},
            $_-&gt;{&quot;args&quot;},
            $_-&gt;{&quot;summary&quot;},
            &quot;\n&quot;,
        );
    }
    </pre> </dd> 
<dt>list_dtlog</dt> 
<dd>Returns an array of hash references containing the downtime log. <p>@a = $mon-&gt;list_dtlog</p>  <pre>     for (@a) {
       print join (&quot; &quot;,
           $_-&gt;{&quot;timeup&quot;},
           $_-&gt;{&quot;group&quot;},
           $_-&gt;{&quot;service&quot;},
           $_-&gt;{&quot;failtime&quot;},
           $_-&gt;{&quot;downtime&quot;},
           $_-&gt;{&quot;interval&quot;},
           $_-&gt;{&quot;summary&quot;},
           &quot;\n&quot;,
       );
     }
    </pre> </dd> 
<dt>list_failurehist</dt> 
<dd>Returns an array of hash references containing the failure history.  <pre>    @f = $mon-&gt;list_failurehist;
    for (@f) {
        print join (&quot; &quot;,
            $_-&gt;{&quot;watch&quot;},
            $_-&gt;{&quot;service&quot;},
            $_-&gt;{&quot;time&quot;},
            $_-&gt;{&quot;summary&quot;},
            &quot;\n&quot;,
        );
    }
    </pre> </dd> 
<dt>list_pids</dt> 
<dd>Returns an array of hash references containing the list of process IDs of currently active monitors run by the server.  <pre>    @p = $mon-&gt;list_pids;
    $server = shift @p;
    for (@p) {
        print join (&quot; &quot;,
            $_-&gt;{&quot;watch&quot;},
            $_-&gt;{&quot;service&quot;},
            $_-&gt;{&quot;pid&quot;},
            &quot;\n&quot;,
        );
    }
    </pre> </dd> 
<dt>list_state</dt> 
<dd>Lists the state of the scheduler. Returns a two-element array. The first element of the array is 0 if the scheduler is stopped, and 1 if the scheduler is currently running. The second element of the array returned is the string &quot;scheduler running&quot; if the scheduler is currently running, and if the scheduler is stopped, the second element is the <b><a href="/docs/linux/man/2-time/">time</a></b>(2) that the scheduler was stopped.  <pre>    @s = $mon-&gt;list_state;
    if ($s[0] == 0) {
        print &quot;scheduler stopped since &quot; . localtime ($s[1]) . &quot;\n&quot;;
    }
    </pre> </dd> 
<dt>start</dt> 
<dd>Starts the scheduler.</dd> 
<dt>stop</dt> 
<dd>Stops the scheduler.</dd> 
<dt>reset</dt> 
<dd>Resets the server.</dd> 
<dt>reload ( what )</dt> 
<dd>Causes the server to reload its configuration. <b>what</b> is an optional argument, and currently the only supported option is <b>auth</b>, which reloads the authorization file.</dd> 
<dt>term</dt> 
<dd>Terminates the server.</dd> 
<dt>set_maxkeep</dt> 
<dd>Sets the maximum number of history entries to store in memory.</dd> 
<dt>get_maxkeep</dt> 
<dd>Returns the maximum number of history entries to store in memory.</dd> 
<dt>test ( test, group, service [, exitval, period])</dt> 
<dd>Schedules a service test to run immediately, or tests an alert for a given period. <b>test</b> must be <b>monitor</b>, <b>alert</b>, <b>startupalert</b>, or <b>upalert</b>. To test alerts, the <b>exitval</b> and <b>period</b> must be supplied. Periods are identified by their label in the mon config file. If there are no period tags, then the actual period string must be used, exactly as it is listed in the config file.</dd> 
<dt>test_config</dt> 
<dd>Tests the syntax of the configuration file. Returns a two-element array. The first element of the array is 0 if the syntax of the config file is invalid, and 1 if the syntax of the config file is OK. The second element of the array returned is the failure message, if the config file has invalid syntax, and the result code if the config file syntax is OK. This function returns undef if it cannot get a connection or a response from the mon server. <p>Config file checking stops as soon as an error is found, so you will need to run this command more than once if you have multiple errors in your config file in order to find them all.</p>  <pre>    @s = $mon-&gt;test_config;
    if ($s[0] == 0) {
        print &quot;error in config file:\n&quot; . $s[1] . &quot;\n&quot;;
    }
    </pre> </dd> 
<dt>ack ( group, service, text )</dt> 
<dd>When <b>group/service</b> is in a failure state, acknowledges this with <b>text</b>, and disables all further alerts during this failure period.</dd> 
<dt>loadstate ( state )</dt> 
<dd>Loads <b>state</b>.</dd> 
<dt>savestate ( state )</dt> 
<dd>Saves <b>state</b>.</dd> 
<dt>servertime</dt> 
<dd>Returns the time on the server using the same output as the <b><a href="/docs/linux/man/2-time/">time</a></b>(2) system call.</dd> 
<dt>send_trap ( %vars )</dt> 
<dd>Sends a trap to a remote mon server. Here is an example:  <pre>    $mon-&gt;send_trap (
        group           =&gt; &quot;remote-group&quot;,
        service         =&gt; &quot;remote-service&quot;,
        retval          =&gt; 1,
        opstatus        =&gt; &quot;fail&quot;,
        summary         =&gt; &quot;hosta hostb hostc&quot;,
        detail          =&gt; &quot;hosta hostb and hostc are unresponsive&quot;,
    );
    </pre> <p><i>retval</i> must be a nonnegative integer.</p> <p><i>opstatus</i> must be one of <i>fail</i>, <i>ok</i>, <i>coldstart</i>, <i>warmstart</i>, <i>linkdown</i>, <i>unknown</i>, <i>timeout</i>, <i>untested</i>.</p> <p>Returns <i>undef</i> on error.</p> </dd>
</dl>
