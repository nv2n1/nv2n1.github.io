---
title: "Parallel::ForkManager(3)"
name: "parallel-forkmanager"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parallel-forkmanager/"
description: "Parallel::ForkManager – A simple parallel processing fork manager"
---

<p>Parallel::ForkManager – A simple parallel processing fork manager</p> <h2>VERSION</h2>
<p>version 2.04</p> <h2>SYNOPSIS</h2>
<pre><code>  use Parallel::ForkManager;
  my $pm = Parallel::ForkManager-&gt;new($MAX_PROCESSES);
  DATA_LOOP:
  foreach my $data (@all_data) {
    # Forks and returns the pid for the child:
    my $pid = $pm-&gt;start and next DATA_LOOP;
    ... do some work with $data in the child process ...
    $pm-&gt;finish; # Terminates the child process
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module is intended for use in operations that can be done in parallel where the number of processes to be forked off should be limited. Typical use is a downloader which will be retrieving hundreds/thousands of files.</p>
<p>The code for a downloader would look something like this:</p>

<pre>  use LWP::Simple;
  use Parallel::ForkManager;
  ...
  my @links=(
    [&quot;http://www.foo.bar/rulez.data&quot;,&quot;rulez_data.txt&quot;],
    [&quot;http://new.host/more_data.doc&quot;,&quot;more_data.doc&quot;],
    ...
  );
  ...
  # Max 30 processes for parallel download
  my $pm = Parallel::ForkManager-&gt;new(30);
  LINKS:
  foreach my $linkarray (@links) {
    $pm-&gt;start and next LINKS; # do the fork
    my ($link, $fn) = @$linkarray;
    warn &quot;Cannot get $fn from $link&quot;
      if getstore($link, $fn) != RC_OK;
    $pm-&gt;finish; # do the exit in the child process
  }
  $pm-&gt;wait_all_children;
</pre>
<p>First you need to instantiate the ForkManager with the &quot;new&quot; constructor. You must specify the maximum number of processes to be created. If you specify 0, then NO fork will be done; this is good for debugging purposes.</p>
<p>Next, use $pm-&gt;start to do the fork. $pm returns 0 for the child process, and child pid for the parent process (see also &quot;fork&quot; in perlfunc). The &quot;and next&quot; skips the internal loop in the parent process. NOTE: $pm-&gt;start dies if the fork fails.</p>
<p>$pm-&gt;finish terminates the child process (assuming a fork was done in the &quot;start&quot;).</p>
<p>NOTE: You cannot use $pm-&gt;start if you are already in the child process. If you want to manage another set of subprocesses in the child process, you must instantiate another Parallel::ForkManager object!</p> <h2>METHODS</h2>
<p>The comment letter indicates where the method should be run. P for parent, C for child.</p>
<dl> 
<dt>new $processes</dt> 
<dd>Instantiate a new Parallel::ForkManager object. You must specify the maximum number of children to fork off. If you specify 0 (zero), then no children will be forked. This is intended for debugging purposes. <p>The optional second parameter, $tempdir, is only used if you want the children to send back a reference to some data (see RETRIEVING DATASTRUCTURES below). If not provided, it is set via a call to File::Temp::<b>tempdir()</b>.</p> <p>The new method will die if the temporary directory does not exist or it is not a directory.</p> <p>Since version 2.00, the constructor can also be called in the typical Moo/Moose fashion. I.e.</p>  <pre>    my $fm = Parallel::ForkManager-&gt;new(
        max_proc =&gt; 4,
        tempdir =&gt; '...',
        child_role =&gt; 'Parallel::ForkManager::CustomChild',
    );
    </pre> </dd> 
<dt>child_role</dt> 
<dd>Returns the name of the role consumed by the ForkManager object in child processes. Defaults to Parallel::ForkManager::Child and can be set to something else via the constructor.</dd> 
<dt>start [ $process_identifier ]</dt> 
<dd>This method does the fork. It returns the pid of the child process for the parent, and 0 for the child process. If the $processes parameter for the constructor is 0 then, assuming you're in the child process, $pm-&gt;start simply returns 0. <p>An optional $process_identifier can be provided to this method... It is used by the &quot;run_on_finish&quot; callback (see CALLBACKS) for identifying the finished process.</p> </dd> 
<dt>start_child [ $process_identifier, ] \&amp;callback</dt> 
<dd>Like &quot;start&quot;, but will run the &amp;callback as the child. If the callback returns anything, it'll be passed as the data to transmit back to the parent process via finish().</dd> 
<dt>finish [ $exit_code [, $data_structure_reference] ]</dt> 
<dd>Closes the child process by exiting and accepts an optional exit code (default exit code is 0) which can be retrieved in the parent via callback. If the second optional parameter is provided, the child attempts to send its contents back to the parent. If you use the program in debug mode ($processes == 0), this method just calls the callback. <p>If the $data_structure_reference is provided, then it is serialized and passed to the parent process. See RETRIEVING DATASTRUCTURES for more info.</p> </dd> 
<dt>set_max_procs $processes</dt> 
<dd>Allows you to set a new maximum number of children to maintain.</dd> 
<dt>wait_all_children</dt> 
<dd>You can call this method to wait for all the processes which have been forked. This is a blocking wait.</dd> 
<dt>reap_finished_children</dt> 
<dd>This is a non-blocking call to reap children and execute callbacks independent of calls to &quot;start&quot; or &quot;wait_all_children&quot;. Use this in scenarios where &quot;start&quot; is called infrequently but you would like the callbacks executed quickly.</dd> 
<dt>is_parent</dt> 
<dd>Returns &quot;true&quot; if within the parent or &quot;false&quot; if within the child.</dd> 
<dt>is_child</dt> 
<dd>Returns &quot;true&quot; if within the child or &quot;false&quot; if within the parent.</dd> 
<dt>max_procs</dt> 
<dd>Returns the maximal number of processes the object will fork.</dd> 
<dt>running_procs</dt> 
<dd>Returns the pids of the forked processes currently monitored by the &quot;Parallel::ForkManager&quot;. Note that children are still reported as running until the fork manager harvest them, via the next call to &quot;start&quot; or &quot;wait_all_children&quot;.  <pre>    my @pids = $pm-&gt;running_procs;
    my $nbr_children = $pm-&gt;running_procs;
    </pre> </dd> 
<dt>running_procs_with_identifiers</dt> 
<dd>Returns a list of pairs. The keys are the pids of forked processes (as returned by &quot;running_procs&quot; and the values are the identifiers given to those pids by &quot;start&quot;. If no identifier was given for a process, the value for that pid will be undefined.</dd> 
<dt>wait_for_available_procs( $n )</dt> 
<dd>Wait until $n available process slots are available. If $n is not given, defaults to <i>1</i>.</dd> 
<dt>waitpid_blocking_sleep</dt> 
<dd>Returns the sleep period, in seconds, of the pseudo-blocking calls. The sleep period can be a fraction of second. <p>Returns 0 if disabled.</p> <p>Defaults to 1 second.</p> <p>See <i>BLOCKING CALLS</i> for more details.</p> </dd> 
<dt>set_waitpid_blocking_sleep $seconds</dt> 
<dd>Sets the the sleep period, in seconds, of the pseudo-blocking calls. Set to 0 to disable. <p>See <i>BLOCKING CALLS</i> for more details.</p> </dd>
</dl> <h2>CALLBACKS</h2>
<p>You can define callbacks in the code, which are called on events like starting a process or upon finish. Declare these before the first call to <b>start()</b>.</p>
<p>The callbacks can be defined with the following methods:</p>
<dl> 
<dt>run_on_finish $code [, $pid ]</dt> 
<dd>You can define a subroutine which is called when a child is terminated. It is called in the parent process. <p>The parameters of the $code are the following:</p>  <pre>  - pid of the process, which is terminated
  - exit code of the program
  - identification of the process (if provided in the &quot;start&quot; method)
  - exit signal (0-127: signal name)
  - core dump (1 if there was core dump at exit)
  - datastructure reference or undef (see RETRIEVING DATASTRUCTURES)
    </pre> </dd> 
<dt>run_on_start $code</dt> 
<dd>You can define a subroutine which is called when a child is started. It called after the successful startup of a child in the parent process. <p>The parameters of the $code are the following:</p>  <pre>  - pid of the process which has been started
  - identification of the process (if provided in the &quot;start&quot; method)
    </pre> </dd> 
<dt>run_on_wait $code, [$period]</dt> 
<dd>You can define a subroutine which is called when the child process needs to wait for the startup. If $period is not defined, then one call is done per child. If $period is defined, then $code is called periodically and the module waits for $period seconds between the two calls. Note, $period can be fractional number also. The exact &quot;$period seconds&quot; is not guaranteed, signals can shorten and the process scheduler can make it longer (on busy systems). <p>The $code called in the &quot;start&quot; and the &quot;wait_all_children&quot; method also.</p> <p>No parameters are passed to the $code on the call.</p> </dd>
</dl> <h2>BLOCKING CALLS</h2>
<p>When it comes to waiting for child processes to terminate, &quot;Parallel::ForkManager&quot; is between a fork and a hard place (if you excuse the terrible pun). The underlying Perl &quot;waitpid&quot; function that the module relies on can block until either one specific or any child process terminate, but not for a process part of a given group.</p>
<p>This means that the module can do one of two things when it waits for one of its child processes to terminate:</p>
<dl> 
<dt>Only wait for its own child processes</dt> 
<dd>This is done via a loop using a &quot;waitpid&quot; non-blocking call and a sleep statement. The code does something along the lines of  <pre>    while(1) {
        if ( any of the P::FM child process terminated ) {
            return its pid
        }
        sleep $sleep_period
    }
    </pre> <p>This is the default behavior that the module will use. This is not the most efficient way to wait for child processes, but it's the safest way to ensure that &quot;Parallel::ForkManager&quot; won't interfere with any other part of the codebase.</p> <p>The sleep period is set via the method &quot;set_waitpid_blocking_sleep&quot;.</p> </dd> 
<dt>Block until any process terminate</dt> 
<dd>Alternatively, &quot;Parallel::ForkManager&quot; can call &quot;waitpid&quot; such that it will block until any child process terminate. If the child process was not one of the monitored subprocesses, the wait will resume. This is more efficient, but mean that &quot;P::FM&quot; can captures (and discards) the termination notification that a different part of the code might be waiting for. <p>If this is a race condition that doesn't apply to your codebase, you can set the <i>waitpid_blocking_sleep</i> period to 0, which will enable &quot;waitpid&quot; call blocking.</p>  <pre>    my $pm = Parallel::ForkManager-&gt;new( 4 );
    $pm-&gt;set_waitpid_blocking_sleep(0);  # true blocking calls enabled
    for ( 1..100 ) {
        $pm-&gt;start and next;
        ...; # do work
        $pm-&gt;finish;
    }
    </pre> </dd>
</dl> <h2>RETRIEVING DATASTRUCTURES from child processes</h2>
<p>The ability for the parent to retrieve data structures is new as of version 0.7.6.</p>
<p>Each child process may optionally send 1 data structure back to the parent. By data structure, we mean a reference to a string, hash or array. The contents of the data structure are written out to temporary files on disc using the Storable modules' <b>store()</b> method. The reference is then retrieved from within the code you send to the run_on_finish callback.</p>
<p>The data structure can be any scalar perl data structure which makes sense: string, numeric value or a reference to an array, hash or object.</p>
<p>There are 2 steps involved in retrieving data structures:</p>
<p>1) A reference to the data structure the child wishes to send back to the parent is provided as the second argument to the <b>finish()</b> call. It is up to the child to decide whether or not to send anything back to the parent.</p>
<p>2) The data structure reference is retrieved using the callback provided in the <b>run_on_finish()</b> method.</p>
<p>Keep in mind that data structure retrieval is not the same as returning a data structure from a method call. That is not what actually occurs. The data structure referenced in a given child process is serialized and written out to a file by Storable. The file is subsequently read back into memory and a new data structure belonging to the parent process is created. Please consider the performance penalty it can imply, so try to keep the returned structure small.</p> <h2>EXAMPLES</h2> <h3>Parallel get</h3>
<p>This small example can be used to get URLs in parallel.</p>

<pre>  use Parallel::ForkManager;
  use LWP::Simple;
  my $pm = Parallel::ForkManager-&gt;new(10);
  LINKS:
  for my $link (@ARGV) {
    $pm-&gt;start and next LINKS;
    my ($fn) = $link =~ /^.*\/(.*?)$/;
    if (!$fn) {
      warn &quot;Cannot determine filename from $fn\n&quot;;
    } else {
      $0 .= &quot; &quot; . $fn;
      print &quot;Getting $fn from $link\n&quot;;
      my $rc = getstore($link, $fn);
      print &quot;$link downloaded. response code: $rc\n&quot;;
    };
    $pm-&gt;finish;
  };
</pre> <h3>Callbacks</h3>
<p>Example of a program using callbacks to get child exit codes:</p>

<pre>  use strict;
  use Parallel::ForkManager;
  my $max_procs = 5;
  my @names = qw( Fred Jim Lily Steve Jessica Bob Dave Christine Rico Sara );
  # hash to resolve PID's back to child specific information
  my $pm = Parallel::ForkManager-&gt;new($max_procs);
  # Setup a callback for when a child finishes up so we can
  # get it's exit code
  $pm-&gt;run_on_finish( sub {
      my ($pid, $exit_code, $ident) = @_;
      print &quot;** $ident just got out of the pool &quot;.
        &quot;with PID $pid and exit code: $exit_code\n&quot;;
  });
  $pm-&gt;run_on_start( sub {
      my ($pid, $ident)=@_;
      print &quot;** $ident started, pid: $pid\n&quot;;
  });
  $pm-&gt;run_on_wait( sub {
      print &quot;** Have to wait for one children ...\n&quot;
    },
    0.5
  );
  NAMES:
  foreach my $child ( 0 .. $#names ) {
    my $pid = $pm-&gt;start($names[$child]) and next NAMES;
    # This code is the child process
    print &quot;This is $names[$child], Child number $child\n&quot;;
    sleep ( 2 * $child );
    print &quot;$names[$child], Child $child is about to get out...\n&quot;;
    sleep 1;
    $pm-&gt;finish($child); # pass an exit code to finish
  }
  print &quot;Waiting for Children...\n&quot;;
  $pm-&gt;wait_all_children;
  print &quot;Everybody is out of the pool!\n&quot;;
</pre> <h3>Data structure retrieval</h3>
<p>In this simple example, each child sends back a string reference.</p>

<pre>  use Parallel::ForkManager 0.7.6;
  use strict;
  my $pm = Parallel::ForkManager-&gt;new(2, '/server/path/to/temp/dir/');
  # data structure retrieval and handling
  $pm -&gt; run_on_finish ( # called BEFORE the first call to start()
    sub {
      my ($pid, $exit_code, $ident, $exit_signal, $core_dump, $data_structure_reference) = @_;
      # retrieve data structure from child
      if (defined($data_structure_reference)) {  # children are not forced to send anything
        my $string = ${$data_structure_reference};  # child passed a string reference
        print &quot;$string\n&quot;;
      }
      else {  # problems occurring during storage or retrieval will throw a warning
        print qq|No message received from child process $pid!\n|;
      }
    }
  );
  # prep random statement components
  my @foods = ('chocolate', 'ice cream', 'peanut butter', 'pickles', 'pizza', 'bacon', 'pancakes', 'spaghetti', 'cookies');
  my @preferences = ('loves', q|can't stand|, 'always wants more', 'will walk 100 miles for', 'only eats', 'would starve rather than eat');
  # run the parallel processes
  PERSONS:
  foreach my $person (qw(Fred Wilma Ernie Bert Lucy Ethel Curly Moe Larry)) {
    $pm-&gt;start() and next PERSONS;
    # generate a random statement about food preferences
    my $statement = $person . ' ' . $preferences[int(rand @preferences)] . ' ' . $foods[int(rand @foods)];
    # send it back to the parent process
    $pm-&gt;finish(0, \$statement);  # note that it's a scalar REFERENCE, not the scalar itself
  }
  $pm-&gt;wait_all_children;
</pre>
<p>A second datastructure retrieval example demonstrates how children decide whether or not to send anything back, what to send and how the parent should process whatever is retrieved.</p>

<pre>  use Parallel::ForkManager 0.7.6;
  use Data::Dumper;  # to display the data structures retrieved.
  use strict;
  my $pm = Parallel::ForkManager-&gt;new(20);  # using the system temp dir $L&lt;File::Temp::tempdir()
  # data structure retrieval and handling
  my %retrieved_responses = ();  # for collecting responses
  $pm -&gt; run_on_finish (
    sub {
      my ($pid, $exit_code, $ident, $exit_signal, $core_dump, $data_structure_reference) = @_;
      # see what the child sent us, if anything
      if (defined($data_structure_reference)) {  # test rather than assume child sent anything
        my $reftype = ref($data_structure_reference);
        print qq|ident &quot;$ident&quot; returned a &quot;$reftype&quot; reference.\n\n|;
        if (1) {  # simple on/off switch to display the contents
          print &amp;Dumper($data_structure_reference) . qq|end of &quot;$ident&quot; sent structure\n\n|;
        }
        # we can also collect retrieved data structures for processing after all children have exited
        $retrieved_responses{$ident} = $data_structure_reference;
      } else {
        print qq|ident &quot;$ident&quot; did not send anything.\n\n|;
      }
    }
  );
  # generate a list of instructions
  my @instructions = (  # a unique identifier and what the child process should send
    {'name' =&gt; '%ENV keys as a string', 'send' =&gt; 'keys'},
    {'name' =&gt; 'Send Nothing'},  # not instructing the child to send anything back to the parent
    {'name' =&gt; 'Childs %ENV', 'send' =&gt; 'all'},
    {'name' =&gt; 'Child chooses randomly', 'send' =&gt; 'random'},
    {'name' =&gt; 'Invalid send instructions', 'send' =&gt; 'Na Na Nana Na'},
    {'name' =&gt; 'ENV values in an array', 'send' =&gt; 'values'},
  );
  INSTRUCTS:
  foreach my $instruction (@instructions) {
    $pm-&gt;start($instruction-&gt;{'name'}) and next INSTRUCTS;  # this time we are using an explicit, unique child process identifier
    # last step in child processing
    $pm-&gt;finish(0) unless $instruction-&gt;{'send'};  # no data structure is sent unless this child is told what to send.
    if ($instruction-&gt;{'send'} eq 'keys') {
      $pm-&gt;finish(0, \join(', ', keys %ENV));
    } elsif ($instruction-&gt;{'send'} eq 'values') {
      $pm-&gt;finish(0, [values %ENV]);  # kinda useless without knowing which keys they belong to...
    } elsif ($instruction-&gt;{'send'} eq 'all') {
      $pm-&gt;finish(0, \%ENV);  # remember, we are not &quot;returning&quot; anything, just copying the hash to disc
    # demonstrate clearly that the child determines what type of reference to send
    } elsif ($instruction-&gt;{'send'} eq 'random') {
      my $string = q|I'm just a string.|;
      my @array = qw(I am an array);
      my %hash = (type =&gt; 'associative array', synonym =&gt; 'hash', cool =&gt; 'very :)');
      my $return_choice = ('string', 'array', 'hash')[int(rand 3)];  # randomly choose return data type
      $pm-&gt;finish(0, \$string) if ($return_choice eq 'string');
      $pm-&gt;finish(0, \@array) if ($return_choice eq 'array');
      $pm-&gt;finish(0, \%hash) if ($return_choice eq 'hash');
    # as a responsible child, inform parent that their instruction was invalid
    } else {
      $pm-&gt;finish(0, \qq|Invalid instructions: &quot;$instruction-&gt;{'send'}&quot;.|);  # ordinarily I wouldn't include invalid input in a response...
    }
  }
  $pm-&gt;wait_all_children;  # blocks until all forked processes have exited
  # post fork processing of returned data structures
  for (sort keys %retrieved_responses) {
    print qq|Post processing &quot;$_&quot;...\n|;
  }
</pre> <h2>USING <b>RAND()</b> IN FORKED PROCESSES</h2>
<p>A caveat worth noting is that all forked processes will use the same random seed, so potentially providing the same results (see &lt;http://blogs.perl.org/users/brian_phillips/2010/06/when-rand-isnt-random.html&gt;). If you are using rand() and want each forked child to use a different seed, you can add the following to your program:</p>

<pre>    $pm-&gt;run_on_start(sub { srand });
</pre> <h2>EXTENDING</h2>
<p>As of version 2.0.0, &quot;Parallel::ForkManager&quot; uses Moo under the hood. When a process is being forked from the parent object, the forked instance of the object will be modified to consume the Parallel::ForkManager::Child role. All of this makes extending Parallel::ForkManager to implement any storing/retrieving mechanism or any other behavior fairly easy.</p> <h3>Example: store and retrieve data via a web service</h3>
<pre>    {
        package Parallel::ForkManager::Web;
        use HTTP::Tiny;
        use Moo;
        extends 'Parallel::ForkManager';
        has ua =&gt; (
            is =&gt; 'ro',
            lazy =&gt; 1,
            default =&gt; sub {
                HTTP::Tiny-&gt;new;
            }
        );
        sub store {
            my( $self, $data ) = @_;
            $self-&gt;ua-&gt;post( &quot;http://.../store/$$&quot;, { body =&gt; $data } );
        }
        sub retrieve {
            my( $self, $kid_id ) = @_;
            $self-&gt;ua-&gt;get( &quot;http://.../store/$kid_id&quot; )-&gt;{content};
        }
    }
    my $fm = Parallel::ForkManager::Web-&gt;new(2);
    $fm-&gt;run_on_finish(sub{
        my $retrieved = $_[5];
        print &quot;got &quot;, $retrieved, &quot;\n&quot;;
    });
    $fm-&gt;start_child(sub {
        return $_**2;
    }) for 1..3;
    $fm-&gt;wait_all_children;
</pre> <h3>Example: have the child processes exit differently</h3>
<pre>    use Parallel::ForkManager;
    package Parallel::ForkManager::Child::PosixExit {
        use Moo::Role;
        with 'Parallel::ForkManager::Child';
        sub finish  { POSIX::_exit() };
    }
    my $fm = Parallel::ForkManager-&gt;new(
        max_proc   =&gt; 1,
        child_role =&gt; 'Parallel::ForkManager::Child::PosixExit'
    );
</pre> <h2>SECURITY</h2>
<p>Parallel::ForkManager uses temporary files when a child process returns information to its parent process. The filenames are based on the process of the parent and child processes, so they are fairly easy to guess. So if security is a concern in your environment, make sure the directory used by Parallel::ForkManager is restricted to the current user only (the default behavior is to create a directory, via File::Temp's &quot;tempdir&quot;, which does that).</p> <h2>TROUBLESHOOTING</h2> <h3>PerlIO::gzip and Parallel::ForkManager do not play nice together</h3>
<p>If you are using PerlIO::gzip in your child processes, you may end up with garbled files. This is not really P::FM's fault, but rather a problem between PerlIO::gzip and fork() (see &lt;https://rt.cpan.org/Public/Bug/Display.html?id=114557&gt;).</p>
<p>Fortunately, it seems there is an easy way to fix the problem by adding the &quot;unix&quot; layer? I.e.,</p>

<pre>    open(IN, '&lt;:unix:gzip', ...
</pre> <h2>BUGS AND LIMITATIONS</h2>
<p>Do not use Parallel::ForkManager in an environment where other child processes can affect the run of the main program; using this module is not recommended in an environment where <b>fork()</b> / <b>wait()</b> is already used.</p>
<p>If you want to use more than one copies of the Parallel::ForkManager, then you have to make sure that all children processes are terminated, before you use the second object in the main program.</p>
<p>You are free to use a new copy of Parallel::ForkManager in the child processes, although I don't think it makes sense.</p> <h2>CREDITS</h2>
<pre>  Michael Gang (bug report)
  Noah Robin &lt;sitz@onastick.net&gt; (documentation tweaks)
  Chuck Hirstius &lt;chirstius@megapathdsl.net&gt; (callback exit status, example)
  Grant Hopwood &lt;hopwoodg@valero.com&gt; (win32 port)
  Mark Southern &lt;mark_southern@merck.com&gt; (bugfix)
  Ken Clarke &lt;www.perlprogrammer.net&gt;  (datastructure retrieval)
</pre> <h2>AUTHORS</h2>
<ul> <li>dLux (Szabó, Balázs) &lt;dlux@dlux.hu&gt;</li> <li>Yanick Champoux &lt;yanick@cpan.org&gt;</li> <li>Gabor Szabo &lt;gabor@szabgab.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025, 2015 by Balázs Szabó.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
