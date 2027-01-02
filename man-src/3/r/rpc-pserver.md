---
title: "RPC::pServer(3)"
name: "rpc-pserver"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc-pserver/"
description: "RPC::pServer – Perl extension for writing pRPC servers"
---

<p>RPC::pServer – Perl extension for writing pRPC servers</p> <h2>SYNOPSIS</h2>
<pre><code>  use RPC::pServer;
 
  $sock = IO::Socket::INET-&gt;new('LocalPort' =&gt; 9000,
                                'Proto' =&gt; 'tcp',
                                'Listen' = 5,
                                'Reuse' =&gt; 1);
  $connection = new RPC::pServer('sock' =&gt; $sock,
                                      'configFile' =&gt; $file,
                                      'funcTable' =&gt; $funcTableRef,
                                      # other attributes #
                                     );
  while ($running) {
      $connection-&gt;Loop();
      if ($connection-&gt;error) {
          # Do something
      }
  }</code></pre><h2>DESCRIPTION</h2>
<p>pRPC (Perl RPC) is a package that simplifies the writing of Perl based client/server applications. RPC::pServer is the package used on the server side, and you guess what Net::pRPC::Client is for. See <b>Net::pRPC::Client</b>(3) for this part.</p>
<p>pRPC works by defining a set of of functions that may be executed by the client. For example, the server might offer a function &quot;multiply&quot; to the client. Now a function call</p>

<pre>    @result = $con-&gt;Call('multiply', $a, $b);
</pre>
<p>on the client will be mapped to a corresponding call</p>

<pre>    multiply($con, $data, $a, $b);
</pre>
<p>on the server. (See the <i>funcTable</i> description below for $data.) The function call's result will be returned to the client and stored in the array @result. Simple, eh? :-)</p> <h3>Server methods</h3>
<dl> 
<dt>new</dt> 
<dd>The server constructor. Unlike the usual constructors, this one will in general not return immediately, at least not for a server running as a daemon. Instead it will return if a connection is established with a connection object as result. The result will be an error string or the connection object, thus you will typically do a  <pre>    $con = RPC::pServer-&gt;new ( ...);
    if (!ref($con)) {
        print &quot;Error $con.\n&quot;;
    } else {
        # Accept connection
        ...
    }
    </pre> </dd> 
<dt>Accept</dt> 
 
<dt>Deny</dt> 
<dd>After a connection is established, the server should call either of these methods. If he calls <b>Accept()</b>, he should continue with calling the <b>Loop()</b> method for processing the clients requests.</dd> 
<dt>Loop</dt> 
<dd>When a connection is established, the Loop method must be called. It will process the client's requests. If <b>Loop()</b> returns FALSE, an error occurred. It is the main programs task to decide what to do in that case.</dd> 
<dt>Encrypt</dt> 
<dd>This method can be used to get or set the <i>cipher</i> attribute, thus the encryption mode. If the method is passed an argument, the argument will be used as the new encryption mode. ('undef' for no encryption.) In either case the current encryption mode will be returned. Example:  <pre>    # Get the current encryption mode
    $mode = $server-&gt;Encrypt();
    # Currently disable encryption
    $server-&gt;Encrypt(undef);
    # Switch back to the old mode
    $server-&gt;Encrypt($mode);
    </pre> </dd>
</dl> <h3>Server attributes</h3>
<p>Server attributes will typically be supplied with the &quot;new&quot; constructor.</p>
<dl> 
<dt>configFile</dt> 
<dd>RPC::pServer has a builtin authorization mechanism based on a configuration file. If you want to use this mechanism, just supply the name of a configuration file with the attribute configFile and the server will accept or deny connections based on the configuration file. <p>The authorization scheme is host based, but you may add user based functionality with the user and password attributes. See &quot;CONFIGURATION FILE&quot; below.</p> </dd> 
<dt>client</dt> 
<dd>This attribute is useful in conjunction with the <i>configFile</i>. If the server has authorized a client by using the config file, he will create a hash ref with all the client attributes and store a reference to this hash under the key <i>client</i>. Thus you can easily extend the configuration file for your own purposes, at least as long as host based configuration is sufficient for you.</dd> 
<dt>sock</dt> 
<dd>An object of type IO::Socket, if this program is running as a daemon. An <b>accept()</b> call will be executed on this socket in order to wait for connections. See <b>IO::Socket</b>(3). <p>An inetd based server should leave this attribute empty: The method will use STDIN and STDOUT instead.</p> <p><b>Note:</b> The latter is not yet functionable, I first need to work out how to create an object of type IO::socket for an inetd based server's STDIN and STDOUT. It seems this is currently not supported by IO::Socket.</p> </dd> 
<dt>cipher</dt> 
<dd>This attribute can be used to add encryption quite easily. pRPC is not bound to a certain encryption method, but to a block encryption API. The attribute is an object supporting the methods <i>blocksize</i>, <i>encrypt</i> and <i>decrypt</i>. For example, the modules Crypt::DES and Crypt::IDEA support such an interface. <p>Do <b>not</b> modify this attribute directly, use the <i>encrypt</i> method instead! However, it is legal to pass the attribute to the constructor.</p> <p>Example:</p>  <pre>    use Crypt::DES;
    $crypt = DES-&gt;new(pack(&quot;H*&quot;, &quot;0123456789abcdef&quot;));
    $client-&gt;Encrypt($crypt);
    # or, to stop encryption
    $client-&gt;Encrypt(undef);
    </pre> <p>You might prefer encryption being client dependent, so there is the additional possibility to setup encryption in the server configuration file. See &quot;CONFIGURATION FILE&quot;. Client encryption definitions take precedence over the <i>cipher</i> attribute.</p> <p>However, you can set or remove encryption on the fly (putting &quot;undef&quot; as attribute value will stop encryption), but you have to be sure, that both sides change the encryption mode.</p> </dd> 
<dt>funcTable</dt> 
<dd>This attribute is a hash reference. The hash keys are the names of methods, that the client may execute on the server. The hash values are hash references (again). The RPC::pServer module will use the key 'code' only: It contains a code reference to the function performing the clients function call. The first argument of the function call will be the connection object itself, the second will be the 'funcTable' value. You are free to use this hash reference in any way you want, the exception being the 'code' key. The function must return a list: In case of errors the results will be the values 0, followed by a textual error message. In case of success, it ought to return nonzero, followed by the result list being sent to the client.</dd> 
<dt>stderr</dt> 
<dd>a value of TRUE will enable logging messages to STDERR, the default is using <b>syslog()</b>; if the stderr attribute is FALSE, you might call <b>openlog()</b> to configure the application name and facility. See <b>Sys::Syslog</b>(3).</dd> 
<dt>debug</dt> 
<dd>this will cause the server to log debugging information about client requests using the <i>Log</i> method. A value of 0 disables debugging.</dd> 
<dt>application</dt> 
 
<dt>version</dt> 
 
<dt>user</dt> 
 
<dt>password</dt> 
<dd>it is part of the pRPC authorization process, that the client must obeye a login procedure where he will pass an application name, a protocol version and optionally a user name and password. These are not used by pRPC, but when the new method returns with a connection object, the main program may use these for additional authorization. <p>These attributes are read-only.</p> </dd> 
<dt>io</dt> 
<dd>this attribute is a Storable object created for communication with the client. You may use this, for example, when you want to change the encryption mode with <b>Storable::Encrypt()</b>. See <b><a href="/docs/linux/man/3-storable/">Storable</a></b>(3).</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The server configuration file is currently not much more than a collection of client names or ip numbers that should be permitted or denied to connect to the server. Any client is represented by a definition like the following:</p>

<pre>        accept .*\.neckar-alb\.de
            encryption    DES
            key           063fde7982defabc
            encryptModule Crypt::DES
        deny .*
</pre>
<p>In other words a client definition begins with either &quot;accept pattern&quot; or &quot;deny pattern&quot;, followed by some client attributes, each of the attributes being on a separate line, followed by the attribute value. The &quot;pattern&quot; is a perl regular expression matching either the clients host name or IP number. In particular this means that you have to escape dots, for example a client with IP number 194.77.118.1 is represented by the pattern &quot;194\.77\.118\.1&quot;.</p>
<p>Currently known attributes are:</p>
<dl> 
<dt>encryption</dt> 
 
<dt>key</dt> 
 
<dt>encryptionModule</dt> 
<dd>These will be used for creating an encryption object which is used for communication with the client, see <b><a href="/docs/linux/man/3-storable/">Storable</a></b>(3) for details. The object is created with a sequence like  <pre>        use $encryptionModule;
        $cipher = $encryption-&gt;new(pack(&quot;H*&quot;, $key));
    </pre> <p><i>encryptionModule</i> defaults to <i>encryption</i>, the reason why we need both is the brain damaged design of the Crypt::IDEA and Crypt::DES modules, which use different module and package names without any obvious reason.</p> </dd>
</dl>
<p>You may add any other attribute you want, thus extending your authorization file. The RPC::pServer module will simply ignore them, but your main program will find them in the <i>client</i> attribute of the RPC::pServer object. This can be used for additional client dependent configuration.</p> <h2>PREDEFINED FUNCTIONS</h2>
<p>RPC::pServer offers some predefined methods which are designed for ease in work with objects. In short they allow creation of objects on the server, passing handles to the client and working with these handles in a fashion similar to the use of the true objects.</p>
<p>The handle functions need to share some common data, namely a hash array of object handles (keys) and objects (values). The problem is, how to allocate these variables. By keeping a multithreaded environment in mind, we suggest to store the hash on the stack of the server's main loop.</p>
<p>The handle functions get access to this loop, by looking into the 'handles' attribute of the respective entry in the 'funcTables' hash. See above for a description of the 'funcTables' hash.</p>
<p>See below for an example of using the handle functions.</p>
<dl> 
<dt>NewHandle</dt> 
<dd>This method can be inserted into the servers function table. The client may call this function to create objects and receive handles to the objects. The corresponding entry in the function table must have a key <i>classes</i>: This is a list reference with class names. The client is restricted to create objects of these classes only. <p>The <i>NewHandle</i> function expects, that the constructor returns an object in case of success or 'undef' otherwise. Note, that this isn't true in all cases, for example the RPC::pServer and Net::pRPC::Client classes behave different. In that cases you have to write your own constructor with a special error handling. The <i>StoreHandle</i> method below will help you. Constructors with a different name than <i>new</i> are another example when you need <i>StoreHandle</i> directly.</p> </dd> 
<dt>StoreHandle</dt> 
<dd>After you have created an object on behave of the clients request, you'd like to store it for later use. This is what <i>StoreHandle</i> does for you. It returns an object handle which may be passed back to the client. The client can pass the objects back to the server for use in <i>CallMethod</i> or <i>UseHandle</i>.</dd> 
<dt>NewHandle</dt> 
<dd>The <i>NewHandle</i> is mainly a wrapper for <i>StoreHandle</i>. It creates an object of the given class, passes it to <i>StoreHandle</i> and returns the result. The <i>NewHandle</i> method is designed for direct use within the servers function table.</dd> 
<dt>UseHandle</dt> 
<dd>This is the counterpart of <i>StoreHandle</i>: It gets an object handle, passed by the client, as argument and returns the corresponding object, if any. An 'undef' value will be returned for an invalid handle.</dd> 
<dt>CallMethod</dt> 
<dd>This function receives an object handle as argument and the name of a method being executed. The method will be invoked on the corresponding object and the result will be returned. <p>A special method is 'DESTROY', valid for any object handle. It disposes the object, the handle becomes invalid.</p> </dd>
</dl>
<p>All handle functions are demonstrated in the following example.</p> <h2>EXAMPLE</h2>
<p>Enough wasted time, spread the example, not the word. :-) Let's write a simple server, say a spreadsheet server. Of course we are not interested in the details of the spreadsheet part (which could well be implemented in a separate program), the spreadsheet example is chosen, because it is obvious, that such a server is dealing with complex data structures. For example, a &quot;sum&quot; method should be able to add over complete rows, columns or even rectangular regions of the spreadsheet. And another thing, obviously a spread- sheet could easily be represented by perl data structures: The spreadsheet itself could be a list of lists, the elements of the latter lists being hash references, each describing one column. You see, such a spreadsheet is an ideal object for the <b><a href="/docs/linux/man/3-storable/">Storable</a></b>(3) class. But now, for something completely different:</p>

<pre>    #!/usr/local/bin/perl -wT # Note the -T switch! I mean it!
    use 5.0004;               # Yes, this really *is* required.
    use strict;               # Always a good choice.
    use IO::Socket();
    use RPC::pServer;
    # Constants
    $MY_APPLICATION = &quot;Test Application&quot;;
    $MY_VERSION = 1.0;
    # Functions that the clients may execute; for simplicity
    # these aren't designed in an object oriented manner.
    # Function returning a simple scalar
    sub sum ($$$$$) {
        my($con, $data, $spreadsheet, $from, $to) = @_;
        # Example: $from = A3, $to = B5
        my($sum) = SpreadSheet::Sum($spreadsheet, $from, $to);
        return (1, $sum);
    }
    # Function returning another spreadsheet, thus a complex object
    sub double ($$$$$) {
        my($con, $data, $spreadsheet, $from, $to);
        # Doubles the region given by $from and $to, returns
        # a spreadsheet
        my($newSheet) = SpreadSheet::Double($spreadsheet, $from, $to);
        (1, $newSheet);
    }
    # Quit function; showing the use of $data
    sub quit ($$) {
        my($con, $data) = @_;
        $$data = 0;   # Tell the server's Loop() method, that we
                      # are done.
        (1, &quot;Bye!&quot;);
    }
    # Now we give the handle functions a try. First of all, a
    # spreadsheet constructor:
    sub spreadsheet ($$$$) {
        my ($con, $data, $rows, $cols) = @_;
        my ($sheet, $handle);
        if (!defined($sheet = SpreadSheet::Empty($rows, $cols))) {
            $con-&gt;error = &quot;Cannot create spreadsheet&quot;;
            return (0, $con-&gt;error);
        }
        if (!defined($handle = StoreHandle($con, $data, $sheet))) {
            return (0, $con-&gt;error); # StoreHandle stored error message
        }
        (1, $handle);
    }
    # Now a similar function to &quot;double&quot;, except that a spreadsheet
    # is doubled, which is stored locally on the server and not
    # remotely on the client
    sub rdouble ($$$$$) {
        my($con, $data, $sHandle, $from, $to);
        my($spreadsheet) = UseHandle($con, $data, $sHandle);
        if (!defined($spreadsheet)) {
            return (0, $con-&gt;error); # UseHandle stored an error message
        }
        # Doubles the region given by $from and $to, returns
        # a spreadsheet
        my($newSheet) = SpreadSheet::Double($spreadsheet, $from, $to);
        my($handle);
        if (!defined($handle = StoreHandle($con, $data, $newSheet))) {
            return (0, $con-&gt;error); # StoreHandle stored error message
        }
        (1, $newSheet);
    }
    # This function is called for any valid connection to a client
    # In a loop it processes the clients requests.
    #
    # Note, that we are using local data only, thus we should be
    # safe in a multithreaded environment. (Of course, no one knows
    # about the spreadsheet functions ... ;-)
    sub Server ($) {
        my($con) = shift;
        my($con, $configFile, %funcTable);
        my($running) = 1;
        my(%handles) = (); # Note: handle hash is on the local stack
        # First, create the servers function table. Note the
        # references to the handle hash in entries that access
        # the handle functions.
        %funcTable = {
            'sum'         =&gt; { 'code' =&gt; &amp;sum },
            'double'      =&gt; { 'code' =&gt; &amp;list },
            'quit'        =&gt; { 'code' =&gt; &amp;quit,
                               'data' = \$running }
            'spreadsheet' =&gt; { 'code' =&gt; \&amp;spreadsheet,
                               'handles' =&gt; \%handles },
            'rdouble'     =&gt; { 'code' =&gt; \&amp;rdouble,
                               'handles' = \%handles },
            # An alternative to the 'spreadsheet' entry above;
            'NewHandle'   =&gt; { 'code' =&gt; \&amp;RPC::pServer::NewHandle,
                               'handles' =&gt; \%handles,
                               'classes' =&gt; [ 'Spreadsheet' ] },
            # Give client access to *all* (!) spreadsheet methods
            'CallMethod'  =&gt; { 'code' =&gt; \&amp;RPC::pServer::CallMethod,
                               'handles' =&gt; \%handles }
        };
        $con-&gt;{'funcTable'} = \%funcTable;
        while($running) {
            if (!$con-&gt;Loop()) {
                $con-&gt;Log('err', &quot;Exiting.\n&quot;); # Error already logged
                exit 10;
            }
        }
        $con-&gt;Log('notice', &quot;Client quits.\n&quot;);
        exit 0;
    }
    # Avoid Zombie ball ...
    sub childGone { my $pid = wait; $SIG{CHLD} = \&amp;childGone; }
    # Now for main
    {
        my ($iAmDaemon, $sock);
        # Process command line arguments ...
        ...
        # If running as daemon: Create a socket object.
        if ($iAmDaemon) {
            $sock = IO::Socket-&gt;new('Proto' =&gt; 'tcp',
                                    'Listen' =&gt; SOMAXCONN,
                                    'LocalPort' =&gt; 'wellKnownPort(42)',
                                    'LocalAddr' =&gt; Socket::INADDR_ANY
                                   );
        } else {
            $sock = undef; # Let RPC::pServer create a sock object
        }
        while (1) {
            # Wait for a client establishing a connection
            my $con = RPC::pServer('sock' =&gt; $sock,
                                   'configFile' =&gt; 'testapp.conf');
            if (!ref($con)) {
                print STDERR &quot;Cannot create server: $con\n&quot;;
            } else {
                if ($con-&gt;{'application'} ne $MY_APPLICATION) {
                    # Whatever this client wants to connect to:
                    # It's not us :-)
                    $con-&gt;Deny(&quot;This is a $MY_APPLICATION server. Go away&quot;);
                } elsif ($con-&gt;{'version'} &gt; $MY_VERSION) {
                    # We are running an old version of the protocol :-(
                    $con-&gt;Deny(&quot;Sorry, but this is version $MY_VERSION&quot;);
                } elsif (!IsAuthorizedUser($con-&gt;{'user'},
                                           $con-&gt;{'password'})) {
                    $con-&gt;Deny(&quot;Access denied&quot;);
                } else {
                    # Ok, we accept the client. Spawn a child and let
                    # the child do anything else.
                    my $pid = fork();
                    if (!defined($pid)) {
                        $con-&gt;Deny(&quot;Cannot fork: $!&quot;);
                    } elsif ($pid == 0) {
                        # I am the child
                        $con-&gt;Accept(&quot;Welcome to the pleasure dome ...&quot;);
                        Server();
                    }
                }
            }
        }                       
    }
</pre> <h2>SECURITY</h2>
<p>It has to be said: pRPC based servers are a potential security problem! I did my best to avoid security problems, but it is more than likely, that I missed something. Security was a design goal, but not *the* design goal. (A well known problem ...)</p>
<p>I highly recommend the following design principles:</p> <h3>Protection against &quot;trusted&quot; users</h3>
<dl> 
<dt>perlsec</dt> 
<dd>Read the perl security FAQ (&quot;perldoc perlsec&quot;) and use the &quot;-T&quot; switch.</dd> 
<dt>taintperl</dt> 
<dd><b>Use</b> the &quot;-T&quot; switch. I mean it!</dd> 
<dt>Verify data</dt> 
<dd>Never untaint strings withouth verification, better verify twice. For example the <i>CallMethod</i> function first checks, whether an object handle is in a a proper format (currently integer numbers, but don't rely on that, it could change). If it is, then it will still be verified, that an object with the given handle exists.</dd> 
<dt>Be restrictive</dt> 
<dd>Think twice, before you give a client access to a function. In particular, think twice, before you give a client access to objects via the handle methods: If a client can coerce <b>CallMethod()</b> on an object, he has access to *all* methods of that object!</dd> 
<dt>perlsec</dt> 
<dd>And just in case I forgot it: Read the &quot;perlsec&quot; man page. :-)</dd>
</dl> <h3>Protection against untrusted users</h3>
<dl> 
<dt>Host based authorization</dt> 
<dd>pRPC has a builtin host based authorization scheme; use it! See &quot;CONFIGURATION FILE&quot;.</dd> 
<dt>User based authorization</dt> 
<dd>pRPC has no builtin user based authorization scheme; that doesn't mean, that you should not implement one.</dd> 
<dt>Encryption</dt> 
<dd>Using encryption with pRPC is extremely easy. There is absolutely no reason for communicating unencrypted with the clients. Even more: I recommend two phase encryption: The first phase is the login phase, where to use a host based key. As soon as the user has authorized, you should switch to a user based key. See the DBD::pNET agent for an example.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jochen Wiedmann, wiedmann@neckar-alb.de</p> <h2>SEE ALSO</h2>
<p><b>Net::pRPC::Client</b>(3), <b><a href="/docs/linux/man/3-storable/">Storable</a></b>(3), <b>Sys::Syslog</b>(3)</p>
<p>See <b>DBD::pNET</b>(3) for an example application.</p>
