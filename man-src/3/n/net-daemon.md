---
title: "Net::Daemon(3)"
name: "net-daemon"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-daemon/"
description: "Net::Daemon – Perl extension for portable daemons"
---

<p>Net::Daemon – Perl extension for portable daemons</p> <h2>SYNOPSIS</h2>
<pre><code>  # Create a subclass of Net::Daemon
  require Net::Daemon;
  package MyDaemon;
  @MyDaemon::ISA = qw(Net::Daemon);
  sub Run ($) {
    # This function does the real work; it is invoked whenever a
    # new connection is made.
  }</code></pre><h2>DESCRIPTION</h2>
<p>Net::Daemon is an abstract base class for implementing portable server applications in a very simple way. The module is designed for Perl 5.006 and ithreads, but can work with <b>fork()</b> as well.</p>
<p>The Net::Daemon class offers methods for the most common tasks a daemon needs: Starting up, logging, accepting clients, authorization, restricting its own environment for security and doing the true work. You only have to override those methods that aren't appropriate for you, but typically inheriting will safe you a lot of work anyways.</p> <h3>Constructors</h3>
<pre>  $server = Net::Daemon-&gt;new($attr, $options);
  $connection = $server-&gt;Clone($socket);
</pre>
<p>Two constructors are available: The <b>new</b> method is called upon startup and creates an object that will basically act as an anchor over the complete program. It supports command line parsing via Getopt::Long (3).</p>
<p>Arguments of <b>new</b> are <i>$attr</i><i></i>, an hash ref of attributes (see below) and <i></i><i>$options</i><i></i> an array ref of options, typically command line arguments (for example <b>\@ARGV</b>) that will be passed to <b>Getopt::Long::GetOptions</b>.</p>
<p>The second constructor is <b>Clone</b>: It is called whenever a client connects. It receives the main server object as input and returns a new object. This new object will be passed to the methods that finally do the true work of communicating with the client. Communication occurs over the socket <b>$socket</b><b></b>, <b>Clone</b>'s argument.</p>
<p>Note that <b>Clone</b> does <i>not</i> call <b>new</b>; it creates a shallow copy of the server object. If your subclass needs to initialize per-connection state, override the <b>post_clone</b> method rather than checking for &quot;$self-&gt;{'parent'}&quot; inside <b>new</b>. <b>post_clone</b> is called by <b>Clone</b> after the new object is created and blessed. The default implementation is a no-op.</p>
<p>Possible object attributes and the corresponding command line arguments are:</p>
<dl> 
<dt><i>catchint</i> (<b>--nocatchint</b>)</dt> 
<dd>On some systems, in particular Solaris, the functions <b>accept()</b>, <b>read()</b> and so on are not safe against interrupts by signals. For example, if the user raises a USR1 signal (as typically used to reread config files), then the function returns an error EINTR. If the <i>catchint</i> option is on (by default it is, use <b>--nocatchint</b> to turn this off), then the package will ignore EINTR errors wherever possible.</dd> 
<dt><i>chroot</i> (<b>--chroot=dir</b>)</dt> 
<dd>(UNIX only) After doing a <b>bind()</b>, change root directory to the given directory by doing a <b>chroot()</b>. This is useful for security operations, but it restricts programming a lot. For example, you typically have to load external Perl extensions before doing a <b>chroot()</b>, or you need to create hard links to Unix sockets. This is typically done in the config file, see the --configfile option. See also the --group and --user options. <p>If you don't know <b>chroot()</b>, think of an FTP server where you can see a certain directory tree only after logging in.</p> </dd> 
<dt><i>clients</i></dt> 
<dd>An array ref with a list of clients. Clients are hash refs, the attributes <i>accept</i> (0 for denying access and 1 for permitting) and <i>mask</i>, a Perl regular expression for the clients IP number or its host name. See &quot;Access control&quot; below.</dd> 
<dt><i>configfile</i> (<b>--configfile=file</b>)</dt> 
<dd>Net::Daemon supports the use of config files. These files are assumed to contain a single hash ref that overrides the arguments of the new method. However, command line arguments in turn take precedence over the config file. See the &quot;Config File&quot; section below for details on the config file.</dd> 
<dt><i>debug</i> (<b>--debug</b>)</dt> 
<dd>Turn debugging mode on. Mainly this asserts that logging messages of level &quot;debug&quot; are created.</dd> 
<dt><i>facility</i> (<b>--facility=mode</b>)</dt> 
<dd>(UNIX only) Facility to use for Sys::Syslog (3). The default is <b>daemon</b>.</dd> 
<dt><i>group</i> (<b>--group=gid</b>)</dt> 
<dd>After doing a <b>bind()</b>, change the real and effective GID to the given. This is useful, if you want your server to bind to a privileged port (&lt;1024), but don't want the server to execute as root. See also the --user option. <p>GID's can be passed as group names or numeric values.</p> </dd> 
<dt><i>localaddr</i> (<b>--localaddr=ip</b>)</dt> 
<dd>By default a daemon is listening to any IP number that a machine has. This attribute allows to restrict the server to the given IP number.</dd> 
<dt><i>localpath</i> (<b>--localpath=path</b>)</dt> 
<dd>If you want to restrict your server to local services only, you'll prefer using Unix sockets, if available. In that case you can use this option for setting the path of the Unix socket being created. This option implies <b>--proto=unix</b>.</dd> 
<dt><i>localport</i> (<b>--localport=port</b>)</dt> 
<dd>This attribute sets the port on which the daemon is listening. It must be given somehow, as there's no default.</dd> 
<dt><i>logfile</i> (<b>--logfile=file</b>)</dt> 
<dd>By default logging messages will be written to the syslog (Unix) or to the event log (Windows NT). On other operating systems you need to specify a log file. The special value &quot;STDERR&quot; forces logging to stderr.</dd> 
<dt><i>loop-child</i> (<b>--loop-child</b>)</dt> 
<dd>This option forces creation of a new child for loops. (See the <i>loop-timeout</i> option.) By default the loops are serialized.</dd> 
<dt><i>loop-timeout</i> (<b>--loop-timeout=secs</b>)</dt> 
<dd>Some servers need to take an action from time to time. For example the Net::Daemon::Spooler attempts to empty its spooling queue every 5 minutes. If this option is set to a positive value (zero being the default), then the server will call its Loop method every &quot;loop-timeout&quot; seconds. <p>Don't trust too much on the precision of the interval: It depends on a number of factors, in particular the execution time of the <b>Loop()</b> method. The loop is implemented by using the <i>select</i> function. If you need an exact interval, you should better try to use the <b>alarm()</b> function and a signal handler. (And don't forget to look at the <i>catchint</i> option!)</p> <p>It is recommended to use the <i>loop-child</i> option in conjunction with <i>loop-timeout</i>.</p> </dd> 
<dt><i>mode</i> (<b>--mode=modename</b>)</dt> 
<dd>The Net::Daemon server can run in three different modes, depending on the environment. <p>If you are running Perl 5.10 or later with ithreads support on a non-Windows platform, the server will create a new thread for each connection. The thread will execute the server's <b>Run()</b> method and then terminate. This mode is the default on Unix-like systems; you can force it with &quot;--mode=ithreads&quot;.</p> <p><b>Note:</b> Ithreads mode is not auto-detected on Windows because Perl uses DuplicateHandle() to clone socket file descriptors into new threads, whereas Winsock requires WSADuplicateSocket(). The duplicated client sockets become corrupted, causing I/O errors. You may still pass &quot;--mode=ithreads&quot; explicitly, but expect failures under concurrent load. See &lt;https://github.com/cpan-authors/Net-Daemon/issues/19&gt;.</p> <p>If threads are not available, but you have a working <b>fork()</b>, then the server will behave similar by creating a new process for each connection. This mode will be used automatically in the absence of threads or if you use the &quot;--mode=fork&quot; option.</p> <p>Finally there's a single-connection mode: If the server has accepted a connection, he will enter the <b>Run()</b> method. No other connections are accepted until the <b>Run()</b> method returns. This operation mode is useful if you have neither threads nor <b>fork()</b>, for example on Windows. For debugging purposes you can force this mode with &quot;--mode=single&quot;.</p> <p>When running in mode single, you can still handle multiple clients at a time by preforking multiple child processes. The number of childs is configured with the option &quot;--childs&quot;.</p> </dd> 
<dt><i>childs</i></dt> 
<dd>Use this parameter to let Net::Daemon run in prefork mode, which means it forks the number of childs processes you give with this parameter, and all child handle connections concurrently. The difference to fork mode is, that the child processes continue to run after a connection has terminated and are able to accept a new connection. This is useful for caching inside the childs process (e.g. DBI::ProxyServer connect_cached attribute)</dd> 
<dt><i>options</i></dt> 
<dd>Array ref of Command line options that have been passed to the server object via the <b>new</b> method.</dd> 
<dt><i>parent</i></dt> 
<dd>When creating an object with <b>Clone</b> the original object becomes the parent of the new object. Objects created with <b>new</b> usually don't have a parent, thus this attribute is not set.</dd> 
<dt><i>pidfile</i> (<b>--pidfile=file</b>)</dt> 
<dd>(UNIX only) If this option is present, a PID file will be created at the given location.</dd> 
<dt><i>proto</i> (<b>--proto=proto</b>)</dt> 
<dd>The transport layer to use, by default <i>tcp</i> or <i>unix</i> for a Unix socket. It is not yet possible to combine both.</dd> 
<dt><i>socket</i></dt> 
<dd>The socket that is connected to the client; passed as <b>$client</b><b></b> argument to the <b>Clone</b> method. If the server object was created with <b>new</b>, this attribute can be undef, as long as the <b>Bind</b> method isn't called. Sockets are assumed to be IO::Socket objects.</dd> 
<dt><i>user</i> (<b>--user=uid</b>)</dt> 
<dd>After doing a <b>bind()</b>, change the real and effective UID to the given. This is useful, if you want your server to bind to a privileged port (&lt;1024), but don't want the server to execute as root. See also the --group and the --chroot options. <p>UID's can be passed as group names or numeric values.</p> </dd> 
<dt><i>version</i> (<b>--version</b>)</dt> 
<dd>Supresses startup of the server; instead the version string will be printed and the program exits immediately.</dd>
</dl>
<p>Note that most of these attributes (facility, mode, localaddr, localport, pidfile, version) are meaningfull only at startup. If you set them later, they will be simply ignored. As almost all attributes have appropriate defaults, you will typically use the <b>localport</b> attribute only.</p> <h3>Command Line Parsing</h3>
<pre>  my $optionsAvailable = Net::Daemon-&gt;Options();
  print Net::Daemon-&gt;Version(), &quot;\n&quot;;
  Net::Daemon-&gt;Usage();
</pre>
<p>The <b>Options</b> method returns a hash ref of possible command line options. The keys are option names, the values are again hash refs with the following keys:</p>
<dl> 
<dt>template</dt> 
<dd>An option template that can be passed to <b>Getopt::Long::GetOptions</b>.</dd> 
<dt>description</dt> 
<dd>A description of this option, as used in <b>Usage</b></dd>
</dl>
<p>The <b>Usage</b> method prints a list of all possible options and returns. It uses the <b>Version</b> method for printing program name and version.</p> <h3>Config File</h3>
<p>If the config file option is set in the command line options or in the in the &quot;new&quot; args, then the method</p>

<pre>  $server-&gt;ReadConfigFile($file, $options, $args)
</pre>
<p>is invoked. By default the config file is expected to contain Perl source that returns a hash ref of options. These options override the &quot;new&quot; args and will in turn be overwritten by the command line options, as present in the $options hash ref.</p>
<p>A typical config file might look as follows, we use the DBI::ProxyServer as an example:</p>

<pre>    # Load external modules; this is not required unless you use
    # the chroot() option.
    #require DBD::mysql;
    #require DBD::CSV;
    {
        # 'chroot' =&gt; '/var/dbiproxy',
        'facility' =&gt; 'daemon',
        'pidfile' =&gt; '/var/dbiproxy/dbiproxy.pid',
        'user' =&gt; 'nobody',
        'group' =&gt; 'nobody',
        'localport' =&gt; '1003',
        'mode' =&gt; 'fork',
        # Access control
        'clients' =&gt; [
            # Accept the local
            {
                'mask' =&gt; '^192\.168\.1\.\d+$',
                'accept' =&gt; 1
            },
            # Accept myhost.company.com
            {
                'mask' =&gt; '^myhost\.company\.com$',
                'accept' =&gt; 1
            },
            # Deny everything else
            {
                'mask' =&gt; '.*',
                'accept' =&gt; 0
            }
        ]
    }
</pre> <h3>Access control</h3>
<p>The Net::Daemon package supports a host based access control scheme. By default access is open for anyone. However, if you create an attribute $self-&gt;{'clients'}, typically in the config file, then access control is disabled by default. For any connection the client list is processed: The clients attribute is an array ref to a list of hash refs. Any of the hash refs may contain arbitrary attributes, including the following:</p>
<dl> 
<dt>mask</dt> 
<dd>A Perl regular expression that has to match the clients IP number or its host name. The list is processed from the left to the right, whenever a 'mask' attribute matches, then the related hash ref is chosen as client and processing the client list stops.</dd> 
<dt>accept</dt> 
<dd>This may be set to true or false (default when omitting the attribute), the former means accepting the client.</dd>
</dl> <h3>Event logging</h3>
<pre>  $server-&gt;Log($level, $format, @args);
  $server-&gt;Debug($format, @args);
  $server-&gt;Error($format, @args);
  $server-&gt;Fatal($format, @args);
</pre>
<p>The <b>Log</b> method is an interface to Sys::Syslog (3) or Win32::EventLog (3). It's arguments are <i>$level</i><i></i>, a syslog level like <b>debug</b>, <b>notice</b> or <b>err</b>, a format string in the style of printf and the format strings arguments.</p>
<p>The <b>Debug</b> and <b>Error</b> methods are shorthands for calling <b>Log</b> with a level of debug and err, respectively. The <b>Fatal</b> method is like <b>Error</b>, except it additionally throws the given message as exception.</p>
<p>See <b>Net::Daemon::Log</b>(3) for details.</p> <h3>Flow of control</h3>
<pre>  $server-&gt;Bind();
  # The following inside Bind():
  if ($connection-&gt;Accept()) {
      $connection-&gt;Run();
  } else {
      $connection-&gt;Log('err', 'Connection refused');
  }
</pre>
<p>The <b>Bind</b> method is called by the application when the server should start. Typically this can be done right after creating the server object <b>$server</b><b></b>. <b>Bind</b> usually never returns, except in case of errors.</p>
<p>When a client connects, the server uses <b>Clone</b> to derive a connection object <b>$connection</b><b></b> from the server object. A new thread or process is created that uses the connection object to call your classes <b>Accept</b> method. This method is intended for host authorization and should return either FALSE (refuse the client) or TRUE (accept the client).</p>
<p>If the client is accepted, the <b>Run</b> method is called which does the true work. The connection is closed when <b>Run</b> returns and the corresponding thread or process exits.</p> <h3>Error Handling</h3>
<p>All methods are supposed to throw Perl exceptions in case of errors.</p> <h2>MULTITHREADING CONSIDERATIONS</h2>
<p>All methods are working with lexically scoped data and handle data only, the exception being the OpenLog method which is invoked before threading starts. Thus you are safe as long as you don't share handles between threads. I strongly recommend that your application behaves similar. (This doesn't apply to mode 'ithreads'.)</p> <h2>EXAMPLE</h2>
<p>As an example we'll write a simple calculator server. After connecting to this server you may type expressions, one per line. The server evaluates the expressions and prints the result. (Note this is an example, in real life we'd never implement such a security hole. :-)</p>
<p>For the purpose of example we add a command line option <i>--base</i> that takes 'hex', 'oct' or 'dec' as values: The servers output will use the given base.</p>

<pre>  # -*- perl -*-
  #
  # Calculator server
  #
  use strict;
  require Net::Daemon;
  package Calculator;
  our $VERSION = '0.52';
  our @ISA = qw(Net::Daemon); # to inherit from Net::Daemon
  sub Version ($) { 'Calculator Example Server, 0.01'; }
  # Add a command line option &quot;--base&quot;
  sub Options ($) {
      my($self) = @_;
      my($options) = $self-&gt;SUPER::Options();
      $options-&gt;{'base'} = { 'template' =&gt; 'base=s',
                             'description' =&gt; '--base                  '
                                    . 'dec (default), hex or oct'
                              };
      $options;
  }
  # Treat command line option in the constructor
  sub new ($$;$) {
      my($class, $attr, $args) = @_;
      my($self) = $class-&gt;SUPER::new($attr, $args);
      if ($self-&gt;{'options'}  &amp;&amp;  $self-&gt;{'options'}-&gt;{'base'}) {
          $self-&gt;{'base'} = $self-&gt;{'options'}-&gt;{'base'}
      }
      if (!$self-&gt;{'base'}) {
          $self-&gt;{'base'} = 'dec';
      }
      $self;
  }
  # Initialize per-connection state after Clone()
  sub post_clone ($) {
      my($self) = @_;
      $self-&gt;{'base'} = $self-&gt;{'parent'}-&gt;{'base'};
  }
  sub Run ($) {
      my($self) = @_;
      my($line, $sock);
      $sock = $self-&gt;{'socket'};
      while (1) {
          if (!defined($line = $sock-&gt;getline())) {
              if ($sock-&gt;error()) {
                  $self-&gt;Error(&quot;Client connection error %s&quot;,
                               $sock-&gt;error());
              }
              $sock-&gt;close();
              return;
          }
          $line =~ s/\s+$//; # Remove CRLF
          my($result) = eval $line;
          my($rc);
          if ($self-&gt;{'base'} eq 'hex') {
              $rc = printf $sock (&quot;%x\n&quot;, $result);
          } elsif ($self-&gt;{'base'} eq 'oct') {
              $rc = printf $sock (&quot;%o\n&quot;, $result);
          } else {
              $rc = printf $sock (&quot;%d\n&quot;, $result);
          }
          if (!$rc) {
              $self-&gt;Error(&quot;Client connection error %s&quot;,
                           $sock-&gt;error());
              $sock-&gt;close();
              return;
          }
      }
  }
  package main;
  my $server = Calculator-&gt;new({'pidfile' =&gt; 'none',
                                'localport' =&gt; 2000}, \@ARGV);
  $server-&gt;Bind();
</pre> <h2>KNOWN PROBLEMS</h2>
<p>Most, or even any, known problems are related to the Sys::Syslog module which is by default used for logging events under Unix. I'll quote some examples:</p>
<dl> 
<dt>Usage: Sys::Syslog::_PATH_LOG at ...</dt> 
<dd>This problem is treated in perl bug 20000712.003. A workaround is changing line 277 of Syslog.pm to  <pre>  my $syslog = &amp;_PATH_LOG() || croak &quot;_PATH_LOG not found in syslog.ph&quot;;
    </pre> </dd>
</dl> <h2>AUTHOR AND COPYRIGHT</h2>
<pre>  Net::Daemon is Copyright (C) 1998, Jochen Wiedmann
                                     Am Eisteich 9
                                     72555 Metzingen
                                     Germany
                                     Phone: +49 7123 14887
                                     Email: joe@ispsoft.de
  All rights reserved.
  You may distribute this package under the terms of either the GNU
  General Public License or the Artistic License, as specified in the
  Perl README file.
</pre> <h2>SEE ALSO</h2>
<p><b>RPC::pServer</b>(3), <b>Netserver::Generic</b>(3), <b>Net::Daemon::Log</b>(3), <b>Net::Daemon::Test</b>(3)</p>
