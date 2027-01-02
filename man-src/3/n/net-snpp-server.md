---
title: "Net::SNPP::Server(3)"
name: "net-snpp-server"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-snpp-server/"
description: "Net::SNPP::Server – SNPP server library"
---

<p>Net::SNPP::Server – SNPP server library</p> <h2>DESCRIPTION</h2>
<p>An object interface for creating SNPP servers. Almost everything you need to create your very own SNPP server is here in this module. There is a <b>callback()</b> method that can replace default function with your own. them. Any SNPP command can be overridden or new/custom ones can be created using <b>custom_command()</b>. To disable commands you just don't want to deal with, use <b>disable_command()</b>.</p> <h2>SYNOPSIS</h2>
<pre><code>There may be a synopsis here someday ...</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Create a Net::SNPP::Server object listening on a port. By default, it only listens on the localhost (127.0.0.1) - specify MultiHomed to listen on all addresses or LocalAddr to listen on only one.  <pre> my $svr = Net::SNPP::Server-&gt;new(
    Port       =&gt; port to listen on
    BindTo     =&gt; interface address to bind to
    MultiHomed =&gt; listen on all interfaces if true (and BindTo is unset)
    Listen     =&gt; how many simultaneous connections to handle (SOMAXCONN)
    # the following two options are only used by handle_client()
    MaxErrors  =&gt; maximum number of errors before disconnecting client
    Timeout    =&gt; timeout while waiting for data (uses SIGARLM)
 );
    </pre> </dd> 
<dt><b>client()</b></dt> 
<dd>Calls <b>accept()</b> for you and returns a client handle. This method will block if there is no waiting client. The handle returned is a subclass of IO::Handle, so all IO::Handle methods should work. <br/> my $client = $server-&gt;<b>client()</b>;</dd> 
<dt><b>ip()</b></dt> 
<dd>Return the IP address associated with a client handle. <br/> printf &quot;connection from %s&quot;, $client-&gt;<b>ip()</b>;</dd> 
<dt><b>socket()</b></dt> 
<dd>Returns the raw socket handle. This mainly exists for use with <b>select()</b> or IO::Select. <br/> my $select = IO::Select-&gt;<b>new()</b>; <br/> $select-&gt;add( $server-&gt;<b>socket()</b> );</dd> 
<dt><b>connected()</b></dt> 
<dd>For use with a client handle. True if server socket is still alive.</dd> 
<dt><b>shutdown()</b></dt> 
<dd>Shuts down the server socket. <br/> $server-&gt;<b><a href="/docs/linux/man/2-shutdown/">shutdown</a></b>(2);</dd> 
<dt><b>callback()</b></dt> 
<dd>Insert a callback into Server.pm. <br/> $server-&gt;callback( 'process_page', \&amp;my_function ); <br/> $server-&gt;callback( 'validate_pager_id', \&amp;my_function ); <br/> $server-&gt;callback( 'validate_pager_pin', \&amp;my_function ); <br/> $server-&gt;callback( 'write_log', \&amp;my_function ); <br/> $server-&gt;callback( 'create_id_and_pin', \&amp;my_function );</dd>
</dl> <dl> 
<dt>process_page( $PAGER_ID, \%PAGE, \@RESULTS )</dt> 
<dd>$PAGER_ID = [ <br/> 0 =&gt; retval of validate_pager_id <br/> 1 =&gt; retval of validate_pager_pin ] $PAGE = { <br/> mess =&gt; $, <br/> responses =&gt; [], }</dd> 
<dt>validate_pager_id( PAGER_ID )</dt> 
<dd>The return value of this callback will be saved as the pager id that is passed to the process_page callback as the first list element of the first argument.</dd> 
<dt>validate_pager_pin( VALIDATED_PAGER_ID, PIN )</dt> 
<dd>The value returned by this callback will be saved as the second list element in the first argument to process_page. The PAGER_ID input to this callback is the output from the validate_pager_id callback. <p>NOTE: If you really care about the PIN, you must use this callback. The default callback will return 1 if the pin is not set.</p> </dd> 
<dt>write_log</dt> 
<dd>First argument is a Unix syslog level, such as &quot;warning&quot; or &quot;info.&quot; The rest of the arguments are the message. Return value is ignored.</dd> 
<dt>create_id_and_pin</dt> 
<dd>Create an ID and PIN for a 2way message.</dd>
</dl> 
<dl> 
<dt><b>custom_command()</b></dt> 
<dd>Create a custom command or override a default command in <b>handle_client()</b>. The command name must be 4 letters or numbers. The second argument is a coderef that should return a text command, i.e. &quot;250 OK&quot; and some &quot;defined&quot; value to continue the client loop. +++If no value is set, the client will be disconnected after executing your command.+++ If you need MSTA or KTAG, this is the hook you need to implement them. <p>The subroutine will be passed the command arguments, split on whitespace.</p>  <pre> sub my_MSTA_sub {
    my( $id, $password ) = @_;
    # ...
    return &quot;250 OK&quot;, 1;
 }
 $server-&gt;custom_command( &quot;MSTA&quot;, \&amp;my_MSTA_sub );
    </pre> </dd> 
<dt><b>disable_command()</b></dt> 
<dd>Specify a command to disable in the server. This is useful, for instance, if you don't want to support level 3 commands. <br/> $server-&gt;disable_command( &quot;2WAY&quot;, &quot;550 2WAY not supported here&quot; ); <p>The second argument is an optional custom error message. The default is: <br/> &quot;500 Command Not Implemented, Try Again&quot;</p> </dd> 
<dt><b>handle_client()</b></dt> 
<dd>Takes the result of $server-&gt;<b>client()</b> and takes care of parsing the user input. This should be quite close to being rfc1861 compliant. If you specified Timeout to be something other than 0 in <b>new()</b>, SIGARLM will be used to set a timeout. If you use this, make sure to take signals into account when writing your code. <b>fork()</b>'ing before calling handle_client is a good way to avoid interrupting code that shouldn't be interrupted.</dd> 
<dt><b>forked_server()</b></dt> 
<dd>Creates a server in a forked process. The return value is an array (or arrayref depending on context) containing a read-only pipe and the pid of the new process. Pages completed will be written to the pipe as a semicolon delimited array. <br/> my($pipe,$pid) = $server-&gt;<b>forked_server()</b>; <br/> my $line = $pipe-&gt;<b>getline()</b>; <br/> chomp( $line ); <br/> my( $pgr, $pgr, %pagedata ) = split( /;/, $line );</dd>
</dl> <h2>AUTHOR</h2>
<p>Al Tobey &lt;tobeya@tobert.org&gt;</p>
<p>Some ideas from Sendpage::SNPPServer <br/> Kees Cook &lt;cook@cpoint.net&gt; http://outflux.net/</p> <h2>TODO</h2>
<p>Add more hooks for callbacks</p>
<p>Implement the following level 2 and level 3 commands</p>

<pre> 4.5.1 LOGIn &lt;loginid&gt; [password]
 4.5.3 LEVEl &lt;ServiceLevel&gt;
 4.5.5 COVErage &lt;AlternateArea&gt;
 4.5.7 CALLerid &lt;CallerID&gt;
 4.6.3 EXPTag &lt;hours&gt;
 4.6.5 ACKRead &lt;0|1&gt;
 4.6.6 RTYPe &lt;Reply_Type_Code&gt;
</pre> <h2>SEE ALSO</h2>
<p>Net::Cmd Socket</p>
