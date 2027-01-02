---
title: "MCE::Core(3)"
name: "mce-core"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mce-core/"
description: "MCE::Core – Documentation describing the core MCE API"
---

<p>MCE::Core – Documentation describing the core MCE API</p> <h2>VERSION</h2>
<p>This document describes MCE::Core version 1.902</p> <h2>SYNOPSIS</h2>
<p>This is a simplistic use case of MCE running with 5 workers.</p><pre><code> # Construction using the Core API
 use MCE;
 my $mce = MCE-&gt;new(
    max_workers =&gt; 5,
    user_func =&gt; sub {
       my ($mce) = @_;
       $mce-&gt;say("Hello from " . $mce-&gt;wid);
    }
 );
 $mce-&gt;run;
 # Construction using a MCE model
 use MCE::Flow max_workers =&gt; 5;
 mce_flow sub {
    my ($mce) = @_;
    MCE-&gt;say("Hello from " . MCE-&gt;wid);
 };
 -- Output
 Hello from 2
 Hello from 4
 Hello from 5
 Hello from 1
 Hello from 3</code></pre><h3>MCE-&gt;new ( [ options ] )</h3><p>Below, a new instance is configured with all available options.</p><pre><code> use MCE;
 my $mce = MCE-&gt;new(
    max_workers =&gt; 8,                   # Default 1
       # Number of workers to spawn.
       # MCE sets an upper-limit of 8 for 'auto'. MCE 1.521+.
       # max_workers =&gt; 'auto',         # # of lcores, 8 maximum
       # max_workers =&gt; 'auto-1',       # 7 on HW with 16 lcores
       # max_workers =&gt; 'auto-1',       # 3 on HW with  4 lcores
       # Specify a percentage. MCE 1.875+.
       # max_workers =&gt; '25%',          # 4 on HW with 16 lcores
       # max_workers =&gt; '50%',          # 8 on HW with 16 lcores
       # Run on all logical cores.
       # max_workers =&gt; MCE::Util::get_ncpu(),
    chunk_size =&gt; 2000,                 # Default 1
       # Can also take a suffix; k (kibiBytes) or m (mebiBytes).
       # The default is 1 when using the Core API and 'auto' for
       # MCE Models. For arrays or queues, chunk_size means the
       # number of records per chunk. For iterators, MCE will not
       # use chunk_size, though the iterator may use it to determine
       # how much to return per iteration. For files, smaller than or
       # equal to 8192 is the number of records.  Greater than 8192
       # is the number of bytes. MCE reads until the end of record
       # before calling user_func.
       # chunk_size =&gt; 1,               # Consists of 1 record
       # chunk_size =&gt; 1000,            # Consists of 1000 records
       # chunk_size =&gt; '16k',           # Approximate 16 kibiBytes (KiB)
       # chunk_size =&gt; '20m',           # Approximate 20 mebiBytes (MiB)
    tmp_dir =&gt; $tmp_dir,                # Default $MCE::Signal::tmp_dir
       # Default is $MCE::Signal::tmp_dir which points to
       # $ENV{TEMP} if defined. Otherwise, tmp_dir points
       # to a location under /tmp.
    freeze =&gt; \&amp;encode_sereal,          # Default \&amp;Storable::freeze
    thaw   =&gt; \&amp;decode_sereal,          # Default \&amp;Storable::thaw
       # Release 1.412 allows freeze and thaw to be overridden.
       # Simply include a serialization module prior to loading
       # MCE. Configure freeze/thaw options.
       # use Sereal qw( encode_sereal decode_sereal );
       # use CBOR::XS qw( encode_cbor decode_cbor );
       # use JSON::XS qw( encode_json decode_json );
       #
       # use MCE;
    gather =&gt; \@a,                      # Default undef
       # Release 1.5 allows for gathering of data to an array or
       # hash reference, a MCE::Queue/Thread::Queue object, or code
       # reference. One invokes gathering by calling the gather
       # method as often as needed.
       # gather =&gt; \@array,
       # gather =&gt; \%hash,
       # gather =&gt; $queue,
       # gather =&gt; \&amp;order,
    init_relay =&gt; 0,                    # Default undef
       # For specifying the initial relay value. Allowed values
       # are array_ref, hash_ref, or scalar. The MCE::Relay module
       # is loaded automatically when specified.
       # init_relay =&gt; \@array,
       # init_relay =&gt; \%hash,
       # init_relay =&gt; scalar,
    input_data =&gt; $input_file,          # Default undef
    RS         =&gt; "\n&gt;",                # Default undef
       # input_data =&gt; '/path/to/file'  # Process file
       # input_data =&gt; \@array          # Process array
       # input_data =&gt; \*FILE_HNDL      # Process file handle
       # input_data =&gt; $io              # Process IO::All { File, Pipe, STDIO }
       # input_data =&gt; \$scalar         # Treated like a file
       # input_data =&gt; \&amp;iterator       # User specified iterator
       # The RS option (for input record separator) applies to files
       # and file handles.
       # MCE applies additional logic when RS begins with a newline
       # character; e.g. RS =&gt; "\n&gt;". It trims away characters after
       # the newline and prepends them to the next record.
       #
       # Typically, the left side is what happens for $/ = "\n&gt;".
       # The right side is what user_func receives.
       #
       # All records begin with &gt; and end with \n
       #    Record 1:  &gt;seq1 ... \n&gt;   (to)   &gt;seq1 ... \n
       #    Record 2:  seq2  ... \n&gt;          &gt;seq2 ... \n
       #    Record 3:  seq3  ... \n&gt;          &gt;seq3 ... \n
       #    Last Rec:  seqN  ... \n           &gt;seqN ... \n
    loop_timeout =&gt; 20,                 # Default 0
       # Added in 1.7, enables the manager process to timeout of a read
       # operation on channel 0 (UNIX platforms only). The manager process
       # decrements the total workers running for any worker which have
       # died in an uncontrollable manner. Specify this option if on
       # occassion a worker dies unexpectedly (i.e. from an XS module).
       # Option works with init_relay on UNIX platforms since MCE 1.844.
       # A number smaller than 5 is silently increased to 5.
    max_retries =&gt; 2,                   # Default 0
       # This option, added in 1.7, causes MCE to retry a failed
       # chunk from a worker dying while processing input data or
       # sequence of numbers.
    parallel_io =&gt; 1,                   # Default 0
    posix_exit  =&gt; 1,                   # Default 0
    use_slurpio =&gt; 1,                   # Default 0
       # The parallel_io option enables parallel reads during large
       # slurpio, useful when reading from fast storage. Do not enable
       # parallel_io when running MCE on many nodes with input coming
       # from shared storage.
       # Set posix_exit to avoid all END and destructor processing.
       # Constructing MCE inside a thread implies 1 or if present CGI,
       # FCGI, Coro, Curses, Gearman::Util, Gearman::XS, LWP::UserAgent,
       # Mojo::IOLoop, STFL, Tk, Wx, or Win32::GUI.
       # Enable slurpio to pass the raw chunk (scalar ref) to the user
       # function when reading input files.
    use_threads =&gt; 1,                   # Auto 0 or 1
       # By default MCE spawns child processes on UNIX platforms and
       # threads on Windows (i.e. $^O eq 'MSWin32').
       # MCE supports threads via two threading libraries if threads
       # is preferred over child processes. The use of threads requires
       # a thread library prior to loading MCE, causing the use_threads
       # option to default to 1. Specify 0 for child processes.
       #
       #   use threads;              use forks;
       #   use threads::shared;      use forks::shared;
       #   use MCE              (or) use MCE;           (or) use MCE;
    spawn_delay  =&gt; 0.045,              # Default undef
    submit_delay =&gt; 0.015,              # Default undef
    job_delay    =&gt; 0.060,              # Default undef
       # Time to wait in fractional seconds after spawning a worker,
       # after submitting parameters to worker (MCE-&gt;run, MCE-&gt;process),
       # and worker running (one time staggered delay).
       # Specify job_delay to stagger workers connecting to a database.
    on_post_exit =&gt; \&amp;on_post_exit,     # Default undef
    on_post_run  =&gt; \&amp;on_post_run,      # Default undef
       # Execute the code block after a worker exits or dies.
       # (i.e. MCE-&gt;exit, exit, die)
       # Execute the code block after running.
       # (i.e. MCE-&gt;process, MCE-&gt;run)
    progress =&gt; sub { ... },            # Default undef
       # A code block for receiving info on the progress made.
       # See section labeled "MCE PROGRESS DEMONSTRATIONS" at the
       # end of this document.
    user_args =&gt; { env =&gt; 'test' },     # Default undef
       # MCE release 1.4 added a new parameter to allow one to
       # specify arbitrary arguments such as a string, an ARRAY
       # or HASH reference. Workers can access this directly.
       # (i.e. my $args = $mce-&gt;{user_args} or MCE-&gt;user_args)
    user_begin =&gt; \&amp;user_begin,         # Default undef
    user_func =&gt; \&amp;user_func,           # Default undef
    user_end =&gt; \&amp;user_end,             # Default undef
       # Think of user_begin, user_func, and user_end as in
       # the awk scripting language:
       # awk 'BEGIN { begin } { func } { func } ... END { end }'
       # MCE workers call user_begin once at the start of a job,
       # then user_func repeatedly until no chunks remain.
       # Afterwards, user_end is called.
    user_error =&gt; \&amp;user_error,         # Default undef
    user_output =&gt; \&amp;user_output,       # Default undef
       # MCE will forward data to user_error/user_output,
       # when defined, for the following methods.
       # MCE-&gt;sendto(\*STDERR, "sent to user_error\n");
       # MCE-&gt;printf(\*STDERR, "%s\n", "sent to user_error");
       # MCE-&gt;print(\*STDERR, "sent to user_error\n");
       # MCE-&gt;say(\*STDERR, "sent to user_error");
       # MCE-&gt;sendto(\*STDOUT, "sent to user_output\n");
       # MCE-&gt;printf("%s\n", "sent to user_output");
       # MCE-&gt;print("sent to user_output\n");
       # MCE-&gt;say("sent to user_output");
    stderr_file =&gt; 'err_file',          # Default STDERR
    stdout_file =&gt; 'out_file',          # Default STDOUT
       # Or to file; user_error and user_output take precedence.
    flush_file   =&gt; 0,                  # Default 1
    flush_stderr =&gt; 0,                  # Default 1
    flush_stdout =&gt; 0,                  # Default 1
       # Flush sendto file, standard error, or standard output.
    interval =&gt; {
        delay =&gt; 0.007 [, max_nodes =&gt; 4, node_id =&gt; 1 ]
    },
       # For use with the yield method introduced in MCE 1.5.
       # Both max_nodes &amp; node_id are optional and default to 1.
       # Delay is the amount of time between intervals.
       # interval =&gt; 0.007              # Shorter; MCE 1.506+
    sequence =&gt; {                       # Default undef
        begin =&gt; -1, end =&gt; 1 [, step =&gt; 0.1 [, format =&gt; "%4.1f" ] ]
    },
    bounds_only =&gt; 1,                   # Default undef
       # For looping through a sequence of numbers in parallel.
       # STEP, if omitted, defaults to 1 if BEGIN is smaller than
       # END or -1 if BEGIN is greater than END. The FORMAT string
       # is passed to sprintf behind the scene (% may be omitted).
       # e.g. $seq_n_formatted = sprintf("%4.1f", $seq_n);
       # Do not specify both options; input_data and sequence.
       # Release 1.4 allows one to specify an array reference.
       # e.g. sequence =&gt; [ -1, 1, 0.1, "%4.1f" ]
       # The bounds_only =&gt; 1 option will compute the 'begin' and
       # 'end' items only for the chunk and not the items in between
       # (hence boundaries only). This option has no effect when
       # sequence is not specified or chunk_size equals 1.
       # my $begin = $chunk_ref-&gt;[0]; my $end = $chunk_ref-&gt;[1];
    task_end =&gt; \&amp;task_end,             # Default undef
       # This is called by the manager process after the task
       # has completed processing. MCE 1.5 allows this option
       # to be specified at the top level.
    task_name =&gt; 'string',              # Default 'MCE'
       # Added in MCE 1.5 and mainly beneficial for user_tasks.
       # One may specify a unique name per each sub-task.
       # The string is passed as the 3rd arg to task_end.
    user_tasks =&gt; [                     # Default undef
       { ... },                         # Options for task 0
       { ... },                         # Options for task 1
       { ... },                         # Options for task 2
    ],
       # Takes a list of hash references, each allowing up to 17
       # options. All other MCE options are ignored. The init_relay,
       # input_data, RS, and use_slurpio options are applicable to
       # the first task only.
       # max_workers, chunk_size, input_data, interval, sequence,
       # bounds_only, user_args, user_begin, user_end, user_func,
       # gather, task_end, task_name, use_slurpio, use_threads,
       # init_relay, RS
       # Options not specified here will default to same option
       # specified at the top level.
 );</code></pre><h3>EXPORT_CONST, CONST</h3><p>There are 3 constants which are exportable. Using the constants in lieu of 0,1,2 makes it more legible when accessing the user_func arguments directly.</p><p>SELF CHUNK CID - MCE CONSTANTS</p><p>Exports SELF =&gt; 0, CHUNK =&gt; 1, and CID =&gt; 2.</p><pre><code> use MCE export_const =&gt; 1;
 use MCE const =&gt; 1;                    # Shorter; MCE 1.415+
 user_func =&gt; sub {
  # my ($mce, $chunk_ref, $chunk_id) = @_;
    print "Hello from ", $_[SELF]-&gt;wid, "\n";
 }</code></pre><p>MCE 1.5 allows all public method to be called directly.</p><pre><code> use MCE;
 user_func =&gt; sub {
  # my ($mce, $chunk_ref, $chunk_id) = @_;
    print "Hello from ", MCE-&gt;wid, "\n";
 }</code></pre><h3>OVERRIDING DEFAULTS</h3><p>The following list options which may be overridden when loading the module.</p><pre><code> use Sereal qw( encode_sereal decode_sereal );
 use CBOR::XS qw( encode_cbor decode_cbor );
 use JSON::XS qw( encode_json decode_json );
 use MCE
     max_workers =&gt; 4,                  # Default 1
     chunk_size =&gt; 100,                 # Default 1
     tmp_dir =&gt; "/path/to/app/tmp",     # $MCE::Signal::tmp_dir
     freeze =&gt; \&amp;encode_sereal,         # \&amp;Storable::freeze
     thaw =&gt; \&amp;decode_sereal,           # \&amp;Storable::thaw
     init_relay =&gt; 0,                   # Default undef; MCE 1.882+
     use_threads =&gt; 0,                  # Default undef; MCE 1.882+
 ;
 my $mce = MCE-&gt;new( ... );</code></pre><p>From MCE 1.8 onwards, Sereal 3.015+ is loaded automatically if available. Specify "Sereal =&gt; 0" to use Storable instead.</p><pre><code> use MCE Sereal =&gt; 0;</code></pre><h3>RUNNING</h3><p>Run calls spawn, submits the job; workers call user_begin, user_func, and user_end. Run shuts down workers afterwards. Call spawn whenever the need arises for large data structures prior to running.</p><pre><code> $mce-&gt;spawn;                           # Call early if desired
 $mce-&gt;run;                             # Call run or process below
 # Acquire data arrays and/or input_files. Workers persist after
 # processing.
 $mce-&gt;process(\@input_data_1);         # Process array
 $mce-&gt;process(\@input_data_2);
 $mce-&gt;process(\@input_data_n);
 $mce-&gt;process(\%input_hash_1);         # Process hash, current API
 $mce-&gt;process(\%input_hash_2);         # available since 1.828
 $mce-&gt;process(\%input_hash_n);
 $mce-&gt;process('input_file_1');         # Process file
 $mce-&gt;process('input_file_2');
 $mce-&gt;process('input_file_n');
 $mce-&gt;shutdown;                        # Shutdown workers</code></pre><h3>SYNTAX for ON_POST_EXIT</h3><p>Often times, one may want to capture the exit status. The on_post_exit option, if defined, is executed immediately by the manager process after a worker exits via exit (children only), MCE-&gt;exit (children and threads), or die.</p><p>The format of $e-&gt;{pid} is PID_123 for children and THR_123 for threads.</p><pre><code> my $restart_flag = 1;
 sub on_post_exit {
    my ($mce, $e) = @_;
    # Display all possible hash elements.
    print "$e-&gt;{wid}: $e-&gt;{pid}: $e-&gt;{status}: $e-&gt;{msg}: $e-&gt;{id}\n";
    # Restart this worker if desired.
    if ($restart_flag &amp;&amp; $e-&gt;{wid} == 2) {
       $mce-&gt;restart_worker;
       $restart_flag = 0;
    }
 }
 sub user_func {
    my ($mce) = @_;
    MCE-&gt;exit(0, 'msg_foo', 1000 + MCE-&gt;wid);  # Args, not necessary
 }
 my $mce = MCE-&gt;new(
    on_post_exit =&gt; \&amp;on_post_exit,
    user_func =&gt; \&amp;user_func,
    max_workers =&gt; 3
 );
 $mce-&gt;run;
 -- Output (child processes)
 2: PID_33223: 0: msg_foo: 1002
 1: PID_33222: 0: msg_foo: 1001
 3: PID_33224: 0: msg_foo: 1003
 2: PID_33225: 0: msg_foo: 1002
 -- Output (running with threads)
 3: TID_3: 0: msg_foo: 1003
 2: TID_2: 0: msg_foo: 1002
 1: TID_1: 0: msg_foo: 1001
 2: TID_4: 0: msg_foo: 1002</code></pre><h3>SYNTAX for ON_POST_RUN</h3><p>The on_post_run option, if defined, is executed immediately by the manager process after running MCE-&gt;process or MCE-&gt;run. This option receives an array reference of hashes.</p><p>The difference between on_post_exit and on_post_run is that the former is called immediately whereas the latter is called after all workers have completed running.</p><pre><code> sub on_post_run {
    my ($mce, $status_ref) = @_;
    foreach my $e ( @{ $status_ref } ) {
       # Display all possible hash elements.
       print "$e-&gt;{wid}: $e-&gt;{pid}: $e-&gt;{status}: $e-&gt;{msg}: $e-&gt;{id}\n";
    }
 }
 sub user_func {
    my ($mce) = @_;
    MCE-&gt;exit(0, 'msg_foo', 1000 + MCE-&gt;wid);  # Args, not necessary
 }
 my $mce = MCE-&gt;new(
    on_post_run =&gt; \&amp;on_post_run,
    user_func =&gt; \&amp;user_func,
    max_workers =&gt; 3
 );
 $mce-&gt;run;
 -- Output (child processes)
 3: PID_33174: 0: msg_foo: 1003
 1: PID_33172: 0: msg_foo: 1001
 2: PID_33173: 0: msg_foo: 1002
 -- Output (running with threads)
 2: TID_2: 0: msg_foo: 1002
 3: TID_3: 0: msg_foo: 1003
 1: TID_1: 0: msg_foo: 1001</code></pre><h3>SYNTAX for INPUT_DATA</h3><p>MCE supports many ways to specify input_data. Support for iterators was added in MCE 1.505. The RS option allows one to specify the record separator when processing files.</p><p>MCE is a chunking engine. Therefore, chunk_size is applicable to input_data. Specifying 1 for use_slurpio causes user_func to receive a scalar reference containing the raw data (applicable to files only) instead of an array reference.</p><p>"IO::All" { File, Pipe, STDIO } is supported since MCE 1.845.</p><pre><code> input_data  =&gt; '/path/to/file',  # process file
 input_data  =&gt; \@array,          # process array
 input_data  =&gt; \%hash,           # process hash, API since 1.828
 input_data  =&gt; \*FILE_HNDL,      # process file handle
 input_data  =&gt; $fh,              # open $fh, "&lt;", "file"
 input_data  =&gt; $fh,              # IO::File "file", "r"
 input_data  =&gt; $fh,              # IO::Uncompress::Gunzip "file.gz"
 input_data  =&gt; $io,              # IO::All { File, Pipe, STDIO }
 input_data  =&gt; \$scalar,         # treated like a file
 input_data  =&gt; \&amp;iterator,       # user specified iterator
 chunk_size  =&gt; 1,                # &gt;1 means looping inside user_func
 use_slurpio =&gt; 1,                # $chunk_ref is a scalar ref
 RS          =&gt; "\n&gt;",            # input record separator</code></pre><p>The chunk_size value determines the chunking mode to use when processing files. Otherwise, chunk_size is the number of elements for arrays. For files, a chunk size value of &lt;= 8192 is how many records to read. Greater than 8192 is how many bytes to read. MCE appends (the rest) up to the next record separator.</p><pre><code> chunk_size  =&gt; 8192,             # Consists of 8192 records
 chunk_size  =&gt; 8193,             # Approximate 8193 bytes for files
 chunk_size  =&gt; 1,                # Consists of 1 record or element
 chunk_size  =&gt; 1000,             # Consists of 1000 records
 chunk_size  =&gt; '16k',            # Approximate 16 kibiBytes (KiB)
 chunk_size  =&gt; '20m',            # Approximate 20 mebiBytes (MiB)</code></pre><p>The construction for user_func when chunk_size &gt; 1 and assuming use_slurpio equals 0.</p><pre><code> user_func =&gt; sub {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    # $_ is $chunk_ref-&gt;[0] when chunk_size equals 1
    # $_ is $chunk_ref otherwise; $_ can be used below
    for my $record ( @{ $chunk_ref } ) {
       print "$chunk_id: $record\n";
    }
 }
 # input_data =&gt; \%hash
 # current API available since 1.828
 user_func =&gt; sub {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    # $_ points to $chunk_ref regardless of chunk_size
    for my $key ( keys %{ $chunk_ref } ) {
       print "$key: ", $chunk_ref-&gt;{$key}, "\n";
    }
 }</code></pre><p>Specifying a value for input_data is straight forward for arrays and files. The next several examples specify an iterator reference for input_data.</p><pre><code> use MCE;
 # A factory function which creates a closure (the iterator itself)
 # for generating a sequence of numbers. The external variables
 # ($n, $max, $step) are used for keeping state across successive
 # calls to the closure. The iterator simply returns when $n &gt; max.
 sub input_iterator {
    my ($n, $max, $step) = @_;
    return sub {
       return if $n &gt; $max;
       my $current = $n;
       $n += $step;
       return $current;
    };
 }
 # Run user_func in parallel. Input data can be specified during
 # the construction or as an argument to the process method.
 my $mce = MCE-&gt;new(
  # input_data =&gt; input_iterator(10, 30, 2),
    chunk_size =&gt; 1, max_workers =&gt; 4,
    user_func =&gt; sub {
       my ($mce, $chunk_ref, $chunk_id) = @_;
       MCE-&gt;print("$_: ", $_ * 2, "\n");
    }
 )-&gt;spawn;
 $mce-&gt;process( input_iterator(10, 30, 2) );
 -- Output   Note that output order is not guaranteed
             Take a look at iterator.pl for ordered output
 10: 20
 12: 24
 16: 32
 20: 40
 14: 28
 22: 44
 18: 36
 24: 48
 26: 52
 28: 56
 30: 60</code></pre><p>The following example queries the DB for the next 1000 rows. Notice the use of fetchall_arrayref. The iterator function itself receives one argument which is chunk_size (added in MCE 1.510) to determine how much to return per iteration. The default is 1 for the Core API and MCE Models.</p><pre><code> use DBI;
 use MCE;
 sub db_iter {
    my $dsn = "DBI:Oracle:host=db_server;port=db_port;sid=db_name";
    my $dbh = DBI-&gt;connect($dsn, 'db_user', 'db_passwd') ||
              die "Could not connect to database: $DBI::errstr";
    my $sth = $dbh-&gt;prepare('select color, desc from table');
    $sth-&gt;execute;
    return sub {
       my ($chunk_size) = @_;
       if (my $aref = $sth-&gt;fetchall_arrayref(undef, $chunk_size)) {
          return @{ $aref };
       }
       return;
    };
 }
 # Let's enumerate column indexes for easy column retrieval.
 my ($i_color, $i_desc) = (0 .. 1);
 my $mce = MCE-&gt;new(
    max_workers =&gt; 3, chunk_size =&gt; 1000,
    input_data =&gt; db_iter(),
    user_func =&gt; sub {
       my ($mce, $chunk_ref, $chunk_id) = @_;
       my $ret = '';
       foreach my $row (@{ $chunk_ref }) {
          $ret .= $row-&gt;[$i_color] .": ". $row-&gt;[$i_desc] ."\n";
       }
       MCE-&gt;print($ret);
    }
 );
 $mce-&gt;run;</code></pre><p>There are many modules on CPAN which return an iterator reference. Showing one such example below. The demonstration ensures MCE workers are spawned before obtaining the iterator. Note the worker_id value (left column) in the output.</p><pre><code> use Path::Iterator::Rule;
 use MCE;
 my $start_dir = shift
    or die "Please specify a starting directory";
 -d $start_dir
    or die "Cannot open ($start_dir): No such file or directory";
 my $mce = MCE-&gt;new(
    max_workers =&gt; 'auto',
    user_func =&gt; sub { MCE-&gt;say( MCE-&gt;wid . ": $_" ) }
 )-&gt;spawn;
 my $rule = Path::Iterator::Rule-&gt;new-&gt;file-&gt;name( qr/[.](pm)$/ );
 my $iterator = $rule-&gt;iter(
    $start_dir, { follow_symlinks =&gt; 0, depthfirst =&gt; 1 }
 );
 $mce-&gt;process( $iterator );
 -- Output
 8: lib/MCE/Core/Input/Generator.pm
 5: lib/MCE/Core/Input/Handle.pm
 6: lib/MCE/Core/Input/Iterator.pm
 2: lib/MCE/Core/Input/Request.pm
 3: lib/MCE/Core/Manager.pm
 4: lib/MCE/Core/Input/Sequence.pm
 7: lib/MCE/Core/Validation.pm
 1: lib/MCE/Core/Worker.pm
 8: lib/MCE/Flow.pm
 5: lib/MCE/Grep.pm
 6: lib/MCE/Loop.pm
 2: lib/MCE/Map.pm
 3: lib/MCE/Queue.pm
 4: lib/MCE/Signal.pm
 7: lib/MCE/Stream.pm
 1: lib/MCE/Subs.pm
 8: lib/MCE/Util.pm
 5: lib/MCE.pm</code></pre><p>Although MCE supports arrays, extra measures are needed to use a "lazy" array as input data. The reason for this is that MCE needs the size of the array before processing which may be unknown for lazy arrays. Therefore, closures provides an excellent mechanism for this.</p><p>The code block belonging to the lazy array must return undef after exhausting its input data. Otherwise, the process will never end.</p><pre><code> use Tie::Array::Lazy;
 use MCE;
 tie my @a, 'Tie::Array::Lazy', [], sub {
    my $i = $_[0]-&gt;index;
    return ($i &lt; 10) ? $i : undef;
 };
 sub make_iterator {
    my $i = 0; my $a_ref = shift;
    return sub {
       return $a_ref-&gt;[$i++];
    };
 }
 my $mce = MCE-&gt;new(
    max_workers =&gt; 4, input_data =&gt; make_iterator(\@a),
    user_func =&gt; sub {
       my ($mce, $chunk_ref, $chunk_id) = @_;
       MCE-&gt;say($_);
    }
 )-&gt;run;
 -- Output
 0
 1
 2
 3
 4
 6
 7
 8
 5
 9</code></pre><p>The following demonstrates how to retrieve a chunk from the lazy array per each successive call. Here, undef is sent by the iterator block when $i is greater than $max. Iterators may optionally use chunk_size to determine how much to return per iteration.</p><pre><code> use Tie::Array::Lazy;
 use MCE;
 tie my @a, 'Tie::Array::Lazy', [], sub {
    $_[0]-&gt;index;
 };
 sub make_iterator {
    my $j = 0; my ($a_ref, $max) = @_;
    return sub {
       my ($chunk_size) = @_;
       my $i = $j;  $j += $chunk_size;
       return if $i &gt; $max;
       return $j &lt;= $max ? @$a_ref[$i .. $j - 1] : @$a_ref[$i .. $max];
    };
 }
 my $mce = MCE-&gt;new(
    chunk_size =&gt; 15, max_workers =&gt; 4,
    input_data =&gt; make_iterator(\@a, 100),
    user_func =&gt; sub {
       my ($mce, $chunk_ref, $chunk_id) = @_;
       MCE-&gt;say("$chunk_id: " . join(' ', @{ $chunk_ref }));
    }
 )-&gt;run;
 -- Output
 1: 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14
 2: 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29
 3: 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44
 4: 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59
 5: 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74
 6: 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89
 7: 90 91 92 93 94 95 96 97 98 99 100</code></pre><h3>SYNTAX for SEQUENCE</h3><p>The 1.3 release and above allows workers to loop through a sequence of numbers computed mathematically without the overhead of an array. The sequence can be specified separately per each user_task entry unlike input_data which is applicable to the first task only.</p><p>See the seq_demo.pl example, included with this distribution, on applying sequences with the user_tasks option.</p><p>Sequence can be defined using an array or a hash reference.</p><pre><code> use MCE;
 my $mce = MCE-&gt;new(
    max_workers =&gt; 3,
  # sequence =&gt; [ 10, 19, 0.7, "%4.1f" ],  # up to 4 options
    sequence =&gt; {
       begin =&gt; 10, end =&gt; 19, step =&gt; 0.7, format =&gt; "%4.1f"
    },
    user_func =&gt; sub {
       my ($mce, $n, $chunk_id) = @_;
       print $n, " from ", MCE-&gt;wid, " id ", $chunk_id, "\n";
    }
 );
 $mce-&gt;run;
 -- Output (sorted afterwards, notice wid and chunk_id in output)
 10.0 from 1 id 1
 10.7 from 2 id 2
 11.4 from 3 id 3
 12.1 from 1 id 4
 12.8 from 2 id 5
 13.5 from 3 id 6
 14.2 from 1 id 7
 14.9 from 2 id 8
 15.6 from 3 id 9
 16.3 from 1 id 10
 17.0 from 2 id 11
 17.7 from 3 id 12
 18.4 from 1 id 13</code></pre><p>The 1.5 release includes a new option (bounds_only). This option tells the sequence engine to compute 'begin' and 'end' items only, for the chunk, and not the items in between (hence boundaries only). This option applies to sequence only and has no effect when chunk_size equals 1.</p><p>The time to run is 0.006s below. This becomes 0.827s without the bounds_only option due to computing all items in between, thus creating a very large array. Basically, specify bounds_only =&gt; 1 when boundaries is all you need for looping inside the block; e.g. Monte Carlo simulations.</p><p>Time was measured using 1 worker to emphasize the difference.</p><pre><code> use MCE;
 my $mce = MCE-&gt;new(
    max_workers =&gt; 1, chunk_size =&gt; 1_250_000,
    sequence =&gt; { begin =&gt; 1, end =&gt; 10_000_000 },
    bounds_only =&gt; 1,
    # For sequence, the input scalar $_ points to $chunk_ref
    # when chunk_size &gt; 1, otherwise $chunk_ref-&gt;[0].
    #
    # user_func =&gt; sub {
    #    my $begin = $_-&gt;[0]; my $end = $_-&gt;[-1];
    #
    #    for ($begin .. $end) {
    #       ...
    #    }
    # },
    user_func =&gt; sub {
       my ($mce, $chunk_ref, $chunk_id) = @_;
       # $chunk_ref contains 2 items, not 1_250_000
       my $begin = $chunk_ref-&gt;[ 0];
       my $end   = $chunk_ref-&gt;[-1];   # or $chunk_ref-&gt;[1]
       MCE-&gt;printf("%7d .. %8d\n", $begin, $end);
    }
 );
 $mce-&gt;run;
 -- Output
       1 ..  1250000
 1250001 ..  2500000
 2500001 ..  3750000
 3750001 ..  5000000
 5000001 ..  6250000
 6250001 ..  7500000
 7500001 ..  8750000
 8750001 .. 10000000</code></pre><h3>SYNTAX for MAX_RETRIES</h3><p>The max_retries option, added in 1.7, allows MCE to retry a failed chunk from a worker dying while processing input data or a sequence of numbers.</p><p>When max_retries is set, MCE configures the on_post_exit option automatically using the following code before running. Specify on_post_exit explicitly for any further tailoring. The restart_worker line is necessary, obviously.</p><pre><code> on_post_exit =&gt; sub {
    my ( $mce, $e, $retry_cnt ) = @_;
    if ( $e-&gt;{id} ) {
       my $cnt = $retry_cnt + 1;
       my $msg = "Error: chunk $e-&gt;{id} failed";
       if ( defined $mce-&gt;{init_relay} ) {
          print {*STDERR} "$msg, retrying chunk attempt # $cnt\n"
             if ( $retry_cnt &lt; $mce-&gt;{max_retries} );
       }
       else {
          ( $retry_cnt &lt; $mce-&gt;{max_retries} )
             ? print {*STDERR} "$msg, retrying chunk attempt # $cnt\n"
             : print {*STDERR} "$msg\n";
       }
       $mce-&gt;restart_worker;
    }
 }</code></pre><p>We let MCE handle on_post_exit automatically below, which is essentially the same code shown above. For max_retries to work, the worker must die, abnormally included, or call MCE-&gt;exit. Notice that we pass the chunk_id value for the 3rd argument to MCE-&gt;exit (defaults to chunk_id if omitted since MCE 1.844).</p><pre><code> # max_retries demonstration
 use strict;
 use warnings;
 use MCE;
 sub user_func {
    my ( $mce, $chunk_ref, $chunk_id ) = @_;
    # die "Died : chunk_id = 3\n"  if $chunk_id == 3;
    MCE-&gt;exit(1, undef, $chunk_id) if $chunk_id == 3;
    print "$chunk_id\n";
 }
 my $mce = MCE-&gt;new(
    max_workers =&gt; 1,
    max_retries =&gt; 2,
    user_func   =&gt; \&amp;user_func,
 )-&gt;spawn;
 my $input_data = [ 0..7 ];
 $mce-&gt;process( { chunk_size =&gt; 1 }, $input_data );
 $mce-&gt;shutdown;
 -- Output
 1
 2
 Error: chunk 3 failed, retrying chunk attempt # 1
 Error: chunk 3 failed, retrying chunk attempt # 2
 Error: chunk 3 failed
 4
 5
 6
 7
 8</code></pre><p>Orderly output with max_retries is possible since MCE 1.844. Below, chunk 3 succeeds whereas chunk 5 fails due to exceeding the number of retries. Be sure to call MCE::relay inside "user_func" and near the end of the block.</p><pre><code> # max_retries demonstration with init_relay
 use strict;
 use warnings;
 use MCE;
 use MCE::Shared;
 tie my $retries1, 'MCE::Shared', 0;
 tie my $retries2, 'MCE::Shared', 0;
 MCE-&gt;new(
    max_workers  =&gt; 4,
    input_data   =&gt; [ 1..7 ],
    chunk_size   =&gt; 1,
    max_retries  =&gt; 2,
    init_relay   =&gt; 0,
    user_func    =&gt; sub {
       if ( MCE-&gt;chunk_id == 3 ) {
          MCE-&gt;exit if ++$retries1 &lt;= 2;
       }
       if ( MCE-&gt;chunk_id == 5 ) {
          MCE-&gt;exit if ++$retries2 &lt;= 3;
       }
       MCE::relay {
          $_ += 1;
          print MCE-&gt;chunk_id, "\n";
       };
    }
 )-&gt;run;
 print "final: ", MCE::relay_final(), "\n";
 -- Output
 1
 2
 Error: chunk 3 failed, retrying chunk attempt # 1
 Error: chunk 5 failed, retrying chunk attempt # 1
 Error: chunk 3 failed, retrying chunk attempt # 2
 Error: chunk 5 failed, retrying chunk attempt # 2
 3
 4
 Error: chunk 5 failed
 6
 7
 final: 6</code></pre><h3>SYNTAX for USER_BEGIN and USER_END</h3><p>The user_begin and user_end options, if specified, behave similarly to awk 'BEGIN { begin } { func } { func } ... END { end }'. These are called once per worker during each run.</p><p>MCE 1.510 passes 2 additional parameters ($task_id and $task_name).</p><pre><code> sub user_begin {                   # Called once at the beginning
    my ($mce, $task_id, $task_name) = @_;
    $mce-&gt;{wk_total_rows} = 0;
 }
 sub user_func {                    # Called while processing
    my $mce = shift;
    $mce-&gt;{wk_total_rows} += 1;
 }
 sub user_end {                     # Called once at the end
    my ($mce, $task_id, $task_name) = @_;
    printf "## %d: Processed %d rows\n",
       MCE-&gt;wid, $mce-&gt;{wk_total_rows};
 }
 my $mce = MCE-&gt;new(
    user_begin =&gt; \&amp;user_begin,
    user_func  =&gt; \&amp;user_func,
    user_end   =&gt; \&amp;user_end
 );
 $mce-&gt;run;</code></pre><h3>SYNTAX for USER_FUNC with USE_SLURPIO =&gt; 0</h3><p>When processing input data, MCE can pass an array of rows or a slurped chunk. Below, a reference to an array containing the chunk data is processed.</p><p>e.g. $chunk_ref = [ record1, record2, record3, ... ]</p><pre><code> sub user_func {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    foreach my $row ( @{ $chunk_ref } ) {
       $mce-&gt;{wk_total_rows} += 1;
       print $row;
    }
 }
 my $mce = MCE-&gt;new(
    chunk_size  =&gt; 100,
    input_data  =&gt; "/path/to/file",
    user_func   =&gt; \&amp;user_func,
    use_slurpio =&gt; 0
 );
 $mce-&gt;run;</code></pre><h3>SYNTAX for USER_FUNC with USE_SLURPIO =&gt; 1</h3><p>Here, a reference to a scalar containing the raw chunk data is processed.</p><pre><code> sub user_func {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    my $count = () = $$chunk_ref =~ /abc/;
 }
 my $mce = MCE-&gt;new(
    chunk_size  =&gt; 16000,
    input_data  =&gt; "/path/to/file",
    user_func   =&gt; \&amp;user_func,
    use_slurpio =&gt; 1
 );
 $mce-&gt;run;</code></pre><h3>SYNTAX for USER_ERROR and USER_OUTPUT</h3><p>Output from MCE-&gt;sendto('STDERR/STDOUT', ...), MCE-&gt;printf, MCE-&gt;print, and MCE-&gt;say can be intercepted by specifying the user_error and user_output options. MCE on receiving output will forward to user_error or user_output in a serialized fashion.</p><p>Handy when wanting to filter, modify, and/or direct the output elsewhere.</p><pre><code> sub user_error {                   # Redirect STDERR to STDOUT
    my $error = shift;
    print {*STDOUT} $error;
 }
 sub user_output {                  # Redirect STDOUT to STDERR
    my $output = shift;
    print {*STDERR} $output;
 }
 sub user_func {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    my $count = 0;
    foreach my $row ( @{ $chunk_ref } ) {
       MCE-&gt;print($row);
       $count += 1;
    }
    MCE-&gt;print(\*STDERR, "$chunk_id: processed $count rows\n");
 }
 my $mce = MCE-&gt;new(
    chunk_size  =&gt; 1000,
    input_data  =&gt; "/path/to/file",
    user_error  =&gt; \&amp;user_error,
    user_output =&gt; \&amp;user_output,
    user_func   =&gt; \&amp;user_func
 );
 $mce-&gt;run;</code></pre><h3>SYNTAX for USER_TASKS and TASK_END</h3><p>This option takes an array of tasks. Each task allows up to 17 options. The init_relay, input_data, RS, and use_slurpio options may be defined inside the first task or at the top level, otherwise ignored under other sub-tasks.</p><pre><code> max_workers, chunk_size, input_data, interval, sequence,
 bounds_only, user_args, user_begin, user_end, user_func,
 gather, task_end, task_name, use_slurpio, use_threads,
 init_relay, RS</code></pre><p>Sequence and chunk_size were added in 1.3. User_args was introduced in 1.4. Name and input_data are new options allowed in 1.5. In addition, one can specify task_end at the top level. Task_end also receives 2 additional arguments $task_id and $task_name (shown below).</p><p>Options not specified here will default to the same option specified at the top level. The task_end option is called by the manager process when all workers for that sub-task have completed processing.</p><p>Forking and threading can be intermixed among tasks unless running Cygwin. The run method will continue running until all workers have completed processing.</p><pre><code> use threads;
 use threads::shared;
 use MCE;
 sub parallel_task1 { sleep 2; }
 sub parallel_task2 { sleep 1; }
 my $mce = MCE-&gt;new(
    task_end =&gt; sub {
       my ($mce, $task_id, $task_name) = @_;
       print "Task [$task_id -- $task_name] completed processing\n";
    },
    user_tasks =&gt; [{
       task_name   =&gt; 'foo',
       max_workers =&gt; 2,
       user_func   =&gt; \&amp;parallel_task1,
       use_threads =&gt; 0             # Not using threads
    },{
       task_name   =&gt; 'bar',
       max_workers =&gt; 4,
       user_func   =&gt; \&amp;parallel_task2,
       use_threads =&gt; 1             # Yes, threads
    }]
 );
 $mce-&gt;run;
 -- Output
 Task [1 -- bar] completed processing
 Task [0 -- foo] completed processing</code></pre><h2>DEFAULT INPUT SCALAR</h2>
<p>Beginning with MCE 1.5, the input scalar $_ is localized prior to calling user_func for input_data and sequence of numbers. The following applies.</p>
<dl> 
<dt>use_slurpio =&gt; 1</dt> 
<dd> <pre> $_ is a reference to the buffer e.g. $_ = \$_buffer;
 $_ is a reference regardless of whether chunk_size is 1 or greater
 user_func =&gt; sub {
  # my ($mce, $chunk_ref, $chunk_id) = @_;
    print ${ $_ };    # $_ is same as $chunk_ref
 }
    </pre> </dd> 
<dt>chunk_size is greater than 1, use_slurpio =&gt; 0</dt> 
<dd> <pre> $_ is a reference to an array. $_ = \@_records; $_ = \@_seq_n;
 $_ is same as $chunk_ref or $_[CHUNK]
 user_func =&gt; sub {
  # my ($mce, $chunk_ref, $chunk_id) = @_;
    for my $row ( @{ $_ } ) {
       print $row, &quot;\n&quot;;
    }
 }
 use MCE const =&gt; 1;
 user_func =&gt; sub {
  # my ($mce, $chunk_ref, $chunk_id) = @_;
    for my $row ( @{ $_[CHUNK] } ) {
       print $row, &quot;\n&quot;;
    }
 }
    </pre> </dd> 
<dt>chunk_size equals 1, use_slurpio =&gt; 0</dt> 
<dd> <pre> $_ contains the actual value. $_ = $_buffer; $_ = $seq_n;
 # Note that $_ and $chunk_ref are not the same below.
 # $chunk_ref is a reference to an array.
 user_func =&gt; sub {
  # my ($mce, $chunk_ref, $chunk_id) = @_;
    print $_, &quot;\n;    # Same as $chunk_ref-&gt;[0];
 }
 $mce-&gt;foreach(&quot;/path/to/file&quot;, sub {
  # my ($mce, $chunk_ref, $chunk_id) = @_;
    print $_;         # Same as $chunk_ref-&gt;[0];
 });
 # However, that is not the case for the forseq method.
 # Both $_ and $n_seq are the same when chunk_size =&gt; 1.
 $mce-&gt;forseq([ 1, 9 ], sub {
  # my ($mce, $n_seq, $chunk_id) = @_;
    print $_, &quot;\n&quot;;   # Same as $n_seq
 });
    </pre> <p>Sequence can also be specified using an array reference. The below is the same as the example afterwards.</p>  <pre> $mce-&gt;forseq( { begin =&gt; 10, end =&gt; 40, step =&gt; 2 }, ... );
    </pre> <p>The code block receives an array containing the next 5 sequences. Chunk 1 (chunk_id 1) contains 10,12,14,16,18. $n_seq is a reference to an array, same as $_, due to chunk_size being greater than 1.</p>  <pre> $mce-&gt;forseq( [ 10, 40000, 2 ], { chunk_size =&gt; 5 }, sub {
  # my ($mce, $n_seq, $chunk_id) = @_;
    my @result;
    for my $n ( @{ $_ } ) {
       ... do work, append to result for 5
    }
    ... do something with result afterwards
 });
    </pre> </dd>
</dl> <h2>METHODS for the MANAGER PROCESS and WORKERS</h2>
<p>The methods listed below are callable by the main process and workers.</p> <h3>MCE-&gt;abort ( void )</h3> <h3>$mce-&gt;abort ( void )</h3>
<p>The 'abort' method is applicable when processing input_data only. This causes all workers to abort after processing the current chunk.</p>
<p>Workers write the next offset position to the queue socket for the next available worker. In essence, the 'abort' method writes the last offset position. Workers, on requesting the next offset position, will think the end of input_data has been reached and leave the chunking loop.</p>

<pre> MCE-&gt;abort;
 $mce-&gt;abort;
</pre> <h3>MCE-&gt;chunk_id ( void )</h3> <h3>$mce-&gt;chunk_id ( void )</h3>
<p>Returns the chunk_id for the current chunk. The value starts at 1. Chunking applies to input_data or sequence. The value is 0 for the manager process.</p>

<pre> my $chunk_id = MCE-&gt;chunk_id;
 my $chunk_id = $mce-&gt;chunk_id;
</pre> <h3>MCE-&gt;chunk_size ( void )</h3> <h3>$mce-&gt;chunk_size ( void )</h3>
<p>Getter method for chunk_size used by MCE.</p>

<pre> my $chunk_size = MCE-&gt;chunk_size;
 my $chunk_size = $mce-&gt;chunk_size;
</pre> <h3>MCE-&gt;do ( 'callback_func' [, $arg1, ... ] )</h3> <h3>$mce-&gt;do ( 'callback_func' [, $arg1, ... ] )</h3>
<p>MCE serializes data transfers from a worker process via helper functions do &amp; sendto to the manager process. The callback function can optionally return a reply. Support for calling by the manager process was enabled in MCE 1.839.</p>

<pre> [ $reply = ] MCE-&gt;do('callback' [, $arg1, ... ]);
</pre>
<p>Passing args to a callback function using references &amp; scalar.</p>

<pre> sub callback {
    my ($array_ref, $hash_ref, $scalar_ref, $scalar) = @_;
    ...
 }
 MCE-&gt;do('main::callback', \@a, \%h, \$s, 'foo');
 MCE-&gt;do('callback', \@a, \%h, \$s, 'foo');
</pre>
<p>MCE knows if wanting a void, list, hash, or a scalar return value.</p>

<pre> MCE-&gt;do('callback' [, $arg1, ... ]);
 my @array  = MCE-&gt;do('callback' [, $arg1, ... ]);
 my %hash   = MCE-&gt;do('callback' [, $arg1, ... ]);
 my $scalar = MCE-&gt;do('callback' [, $arg1, ... ]);
</pre> <h3>MCE-&gt;freeze ( $object_ref )</h3> <h3>$mce-&gt;freeze ( $object_ref )</h3>
<p>Calls the internal freeze method to serialize an object. The default serialization routines are handled by Sereal if available or Storable.</p>

<pre> my $frozen = MCE-&gt;freeze([ 0, 2, 4 ]);
 my $frozen = $mce-&gt;freeze([ 0, 2, 4 ]);
</pre> <h3>MCE-&gt;max_retries ( void )</h3> <h3>$mce-&gt;max_retries ( void )</h3>
<p>Getter method for max_retries used by MCE.</p>

<pre> my $max_retries = MCE-&gt;max_retries;
 my $max_retries = $mce-&gt;max_retries;
</pre> <h3>MCE-&gt;max_workers ( void )</h3> <h3>$mce-&gt;max_workers ( void )</h3>
<p>Getter method for max_workers used by MCE.</p>

<pre> my $max_workers = MCE-&gt;max_workers;
 my $max_workers = $mce-&gt;max_workers;
</pre> <h3>MCE-&gt;pid ( void )</h3> <h3>$mce-&gt;pid ( void )</h3>
<p>Returns the Process ID. Threads have thread ID attached to the value.</p>

<pre> my $pid = MCE-&gt;pid;    # 16180 (pid) ; 16180.2 (pid.tid)
 my $pid = $mce-&gt;pid;
</pre> <h3>MCE-&gt;printf ( $format, $list [, ... ] )</h3> <h3>MCE-&gt;print ( $list [, ... ] )</h3> <h3>MCE-&gt;say ( $list [, ... ] )</h3> <h3>$mce-&gt;printf ( $format, $list [, ... ] )</h3> <h3>$mce-&gt;print ( $list [, ... ] )</h3> <h3>$mce-&gt;say ( $list [, ... ] )</h3>
<p>Use the printf, print, and say methods when wanting to serialize output among workers and the manager process. These are sugar syntax for the sendto method. These behave similar to the native subroutines in Perl with the exception that barewords must be passed as a reference and require the comma after it including file handles.</p>
<p>Say is like print, but implicitly appends a newline.</p>

<pre> MCE-&gt;printf(\*STDOUT, &quot;%s: %d\n&quot;, $name, $age);
 MCE-&gt;printf($fh, &quot;%s: %d\n&quot;, $name, $age);
 MCE-&gt;printf(&quot;%s: %d\n&quot;, $name, $age);
 MCE-&gt;print(\*STDERR, &quot;$error_msg\n&quot;);
 MCE-&gt;print($fh, $log_msg.&quot;\n&quot;);
 MCE-&gt;print(&quot;$output_msg\n&quot;);
 MCE-&gt;say(\*STDERR, $error_msg);
 MCE-&gt;say($fh, $log_msg);
 MCE-&gt;say($output_msg);
</pre>
<p>Caveat: Use the following syntax when passing a reference not a glob or file handle. Otherwise, MCE will error indicating the first argument is not a glob reference.</p>

<pre> MCE-&gt;print(\*STDOUT, \@array, &quot;\n&quot;);
 MCE-&gt;print(&quot;&quot;, \@array, &quot;\n&quot;);         # ok
</pre>
<p>Sending to &quot;IO::All&quot; { File, Pipe, STDIO } is supported since MCE 1.845.</p>

<pre> use IO::All;
 my $out = io-&gt;stdout;
 my $err = io-&gt;stderr;
 MCE-&gt;printf($out, &quot;%s\n&quot;, &quot;sent to stdout&quot;);
 MCE-&gt;printf($err, &quot;%s\n&quot;, &quot;sent to stderr&quot;);
 MCE-&gt;print($out, &quot;sent to stdout\n&quot;);
 MCE-&gt;print($err, &quot;sent to stderr\n&quot;);
 MCE-&gt;say($out, &quot;sent to stdout&quot;);
 MCE-&gt;say($err, &quot;sent to stderr&quot;);
</pre> <h3>MCE-&gt;seed ( void )</h3> <h3>$mce-&gt;seed ( void )</h3>
<p>Returns the internal random generated seed or undefined. The seed is generated each time, prior to spawning a MCE session.</p>
<p>Current API available since 1.895.</p> <h3>MCE-&gt;sess_dir ( void )</h3> <h3>$mce-&gt;sess_dir ( void )</h3>
<p>Returns the session directory used by the MCE instance. This is defined during spawning and removed during shutdown.</p>

<pre> my $sess_dir = MCE-&gt;sess_dir;
 my $sess_dir = $mce-&gt;sess_dir;
</pre> <h3>MCE-&gt;task_id ( void )</h3> <h3>$mce-&gt;task_id ( void )</h3>
<p>Returns the task ID. This applies to the user_tasks option (starts at 0).</p>

<pre> my $task_id = MCE-&gt;task_id;
 my $task_id = $mce-&gt;task_id;
</pre> <h3>MCE-&gt;task_name ( void )</h3> <h3>$mce-&gt;task_name ( void )</h3>
<p>Returns the task_name value specified via the task_name option when configuring MCE.</p>

<pre> my $task_name = MCE-&gt;task_name;
 my $task_name = $mce-&gt;task_name;
</pre> <h3>MCE-&gt;task_wid ( void )</h3> <h3>$mce-&gt;task_wid ( void )</h3>
<p>Returns the task worker ID (applies to user_tasks). The value starts at 1 per each task configured within user_tasks. The value is 0 for the manager process.</p>

<pre> my $task_wid = MCE-&gt;task_wid;
 my $task_wid = $mce-&gt;task_wid;
</pre> <h3>MCE-&gt;thaw ( $frozen )</h3> <h3>$mce-&gt;thaw ( $frozen )</h3>
<p>Calls the internal thaw method to un-serialize the frozen object.</p>

<pre> my $object_ref = MCE-&gt;thaw($frozen);
 my $object_ref = $mce-&gt;thaw($frozen);
</pre> <h3>MCE-&gt;tmp_dir ( void )</h3> <h3>$mce-&gt;tmp_dir ( void )</h3>
<p>Returns the temporary directory used by MCE.</p>

<pre> my $tmp_dir = MCE-&gt;tmp_dir;
 my $tmp_dir = $mce-&gt;tmp_dir;
</pre> <h3>MCE-&gt;user_args ( void )</h3> <h3>$mce-&gt;user_args ( void )</h3>
<p>Returns the arguments specified via the user_args option.</p>

<pre> my ($arg1, $arg2, $arg3) = MCE-&gt;user_args;
 my ($arg1, $arg2, $arg3) = $mce-&gt;user_args;
</pre> <h3>MCE-&gt;wid ( void )</h3> <h3>$mce-&gt;wid ( void )</h3>
<p>Returns the MCE worker ID. Starts at 1 per each MCE instance. The value is 0 for the manager process.</p>

<pre> my $wid = MCE-&gt;wid;
 my $wid = $mce-&gt;wid;
</pre> <h2>METHODS for the MANAGER PROCESS only</h2>
<p>Methods listed below are callable by the main process only.</p> <h3>MCE-&gt;forchunk ( $input_data [, { options } ], sub { ... } )</h3> <h3>MCE-&gt;foreach ( $input_data [, { options } ], sub { ... } )</h3> <h3>MCE-&gt;forseq ( $sequence_spec [, { options } ], sub { ... } )</h3> <h3>$mce-&gt;forchunk ( $input_data [, { options } ], sub { ... } )</h3> <h3>$mce-&gt;foreach ( $input_data [, { options } ], sub { ... } )</h3> <h3>$mce-&gt;forseq ( $sequence_spec [, { options } ], sub { ... } )</h3>
<p>Forchunk, foreach, and forseq are sugar methods and described in MCE::Candy. Stubs exist in MCE which load MCE::Candy automatically.</p> <h3>MCE-&gt;process ( $input_data [, { options } ] )</h3> <h3>$mce-&gt;process ( $input_data [, { options } ] )</h3>
<p>The process method will spawn workers automatically if not already spawned. It will set input_data =&gt; $input_data. It calls <b>run</b>(0) to not auto-shutdown workers. Specifying options is optional.</p>
<p>Allowable options { key =&gt; value, ... } are:</p>

<pre> chunk_size input_data job_delay spawn_delay submit_delay
 flush_file flush_stderr flush_stdout stderr_file stdout_file
 on_post_exit on_post_run sequence user_args user_begin user_end
 user_func user_error user_output use_slurpio RS
</pre>
<p>Options remain persistent going forward unless changed. Setting user_begin, user_end, or user_func will cause already spawned workers to shut down and re-spawn automatically. Therefore, define these during instantiation.</p>
<p>The below will cause workers to re-spawn after running.</p>

<pre> my $mce = MCE-&gt;new( max_workers =&gt; 'auto' );
 $mce-&gt;process( {
    user_begin =&gt; sub { # connect to DB },
    user_func  =&gt; sub { # process each row },
    user_end   =&gt; sub { # close handle to DB },
 }, \@input_data );
 $mce-&gt;process( {
    user_begin =&gt; sub { # connect to DB },
    user_func  =&gt; sub { # process each file },
    user_end   =&gt; sub { # close handle to DB },
 }, &quot;/list/of/files&quot; );
</pre>
<p>Do the following if wanting workers to persist between jobs.</p>

<pre> use MCE max_workers =&gt; 'auto';
 my $mce = MCE-&gt;new(
    user_begin =&gt; sub { # connect to DB },
    user_func  =&gt; sub { # process each chunk or row or host },
    user_end   =&gt; sub { # close handle to DB },
 );
 $mce-&gt;spawn;           # Spawn early if desired
 $mce-&gt;process(&quot;/one/very_big_file/_mce_/will_chunk_in_parallel&quot;);
 $mce-&gt;process(\@array_of_files_to_grep);
 $mce-&gt;process(&quot;/path/to/host/list&quot;);
 $mce-&gt;process($array_ref);
 $mce-&gt;process($array_ref, { stdout_file =&gt; $output_file });
 # This was not allowed before. Fixed in 1.415.
 $mce-&gt;process({ sequence =&gt; { begin =&gt; 10, end =&gt; 90, step 2 } });
 $mce-&gt;process({ sequence =&gt; [ 10, 90, 2 ] });
 $mce-&gt;shutdown;
</pre> <h3>MCE-&gt;relay_final ( void )</h3> <h3>$mce-&gt;relay_final ( void )</h3>
<p>The relay methods are described in MCE::Relay. Relay capabilities are enabled by specifying the &quot;init_relay&quot; MCE option.</p> <h3>MCE-&gt;restart_worker ( void )</h3> <h3>$mce-&gt;restart_worker ( void )</h3>
<p>One can restart a worker who has died or exited. The job never ends below due to restarting each time. Recommended is to call MCE-&gt;exit or $mce-&gt;exit instead of the native exit function for better handling, especially under the Windows environment.</p>
<p>The $e-&gt;{wid} argument is no longer necessary starting with the 1.5 release.</p>
<p>Press [ctrl-c] to terminate the script.</p>

<pre> my $mce = MCE-&gt;new(
    on_post_exit =&gt; sub {
       my ($mce, $e) = @_;
       print &quot;$e-&gt;{wid}: $e-&gt;{pid}: status $e-&gt;{status}: $e-&gt;{msg}&quot;;
     # $mce-&gt;restart_worker($e-&gt;{wid});    # MCE-1.415 and below
       $mce-&gt;restart_worker;               # MCE-1.500 and above
    },
    user_begin =&gt; sub {
       my ($mce, $task_id, $task_name) = @_;
       # Not interested in die messages going to STDERR,
       # because the die handler calls MCE-&gt;exit(255, $_[0]).
       close STDERR;
    },
    user_tasks =&gt; [{
       max_workers =&gt; 5,
       user_func =&gt; sub {
          my ($mce) = @_; sleep MCE-&gt;wid;
          MCE-&gt;exit(3, &quot;exited from &quot; . MCE-&gt;wid . &quot;\n&quot;);
       }
    },{
       max_workers =&gt; 4,
       user_func =&gt; sub {
          my ($mce) = @_; sleep MCE-&gt;wid;
          die(&quot;died from &quot; . MCE-&gt;wid . &quot;\n&quot;);
       }
    }]
 );
 $mce-&gt;run;
 -- Output
 1: PID_85388: status 3: exited from 1
 2: PID_85389: status 3: exited from 2
 1: PID_85397: status 3: exited from 1
 3: PID_85390: status 3: exited from 3
 1: PID_85399: status 3: exited from 1
 4: PID_85391: status 3: exited from 4
 2: PID_85398: status 3: exited from 2
 1: PID_85401: status 3: exited from 1
 5: PID_85392: status 3: exited from 5
 1: PID_85404: status 3: exited from 1
 6: PID_85393: status 255: died from 6
 3: PID_85400: status 3: exited from 3
 2: PID_85403: status 3: exited from 2
 1: PID_85406: status 3: exited from 1
 7: PID_85394: status 255: died from 7
 1: PID_85410: status 3: exited from 1
 8: PID_85395: status 255: died from 8
 4: PID_85402: status 3: exited from 4
 2: PID_85409: status 3: exited from 2
 1: PID_85412: status 3: exited from 1
 9: PID_85396: status 255: died from 9
 3: PID_85408: status 3: exited from 3
 1: PID_85416: status 3: exited from 1
 ...
</pre> <h3>MCE-&gt;run ( [ $auto_shutdown [, { options } ] ] )</h3> <h3>$mce-&gt;run ( [ $auto_shutdown [, { options } ] ] )</h3>
<p>The run method, by default, spawns workers, processes once, and shuts down afterwards. Specify 0 for $auto_shutdown when wanting workers to persist after running (default 1).</p>
<p>Specifying options is optional. Valid options are the same as for the process method.</p>

<pre> my $mce = MCE-&gt;new( ... );
 # Disables auto-shutdown
 $mce-&gt;run(0);
</pre> <h3>MCE-&gt;send ( $data_ref )</h3> <h3>$mce-&gt;send ( $data_ref )</h3>
<p>The 'send' method is useful when wanting to spawn workers early to minimize memory consumption and afterwards send data individually to each worker. One cannot send more than the total workers spawned. Workers store the received data as $mce-&gt;{user_data}.</p>
<p>The data which can be sent is restricted to an ARRAY, HASH, or PDL reference. Workers begin processing immediately after receiving data. Workers set $mce-&gt;{user_data} to undef after processing. One cannot specify input_data, sequence, or user_tasks when using the &quot;send&quot; method.</p>
<p>Passing any options e.g. run(0, { options }) is ignored due to workers running immediately after receiving user data. There is no guarantee to which worker will receive data first. It depends on which worker is available awaiting data.</p>

<pre> use MCE;
 my $mce = MCE-&gt;new(
    max_workers =&gt; 5,
    user_func =&gt; sub {
       my ($mce) = @_;
       my $data = $mce-&gt;{user_data};
       my $first_name = $data-&gt;{first_name};
       print MCE-&gt;wid, &quot;: Hello from $first_name\n&quot;;
    }
 );
 $mce-&gt;spawn;     # Optional, send will spawn if necessary.
 $mce-&gt;send( { first_name =&gt; &quot;Theresa&quot; } );
 $mce-&gt;send( { first_name =&gt; &quot;Francis&quot; } );
 $mce-&gt;send( { first_name =&gt; &quot;Padre&quot;   } );
 $mce-&gt;send( { first_name =&gt; &quot;Anthony&quot; } );
 $mce-&gt;run;       # Wait for workers to complete processing.
 -- Output
 2: Hello from Theresa
 5: Hello from Anthony
 3: Hello from Francis
 4: Hello from Padre
</pre> <h3>MCE-&gt;shutdown ( void )</h3> <h3>$mce-&gt;shutdown ( void )</h3>
<p>The run method will automatically spawn workers, run once, and shutdown workers automatically. Workers persist after running below. Shutdown may be called as needed or prior to exiting.</p>

<pre> my $mce = MCE-&gt;new( ... );
 $mce-&gt;spawn;
 $mce-&gt;process(\@input_data_1);         # Processing multiple arrays
 $mce-&gt;process(\@input_data_2);
 $mce-&gt;process(\@input_data_n);
 $mce-&gt;shutdown;
 $mce-&gt;process('input_file_1');         # Processing multiple files
 $mce-&gt;process('input_file_2');
 $mce-&gt;process('input_file_n');
 $mce-&gt;shutdown;
</pre> <h3>MCE-&gt;spawn ( void )</h3> <h3>$mce-&gt;spawn ( void )</h3>
<p>Workers are normally spawned automatically. The spawn method allows one to spawn workers early if so desired.</p>

<pre> my $mce = MCE-&gt;new( ... );
 $mce-&gt;spawn;
</pre> <h3>MCE-&gt;status ( void )</h3> <h3>$mce-&gt;status ( void )</h3>
<p>The greatest exit status is saved among workers while running. Look at the on_post_exit or on_post_run options for callback support.</p>

<pre> my $mce = MCE-&gt;new( ... );
 $mce-&gt;run;
 my $exit_status = $mce-&gt;status;
</pre> <h2>METHODS for WORKERS only</h2>
<p>Methods listed below are callable by workers only.</p> <h3>MCE-&gt;exit ( [ $status [, $message [, $id ] ] ] )</h3> <h3>$mce-&gt;exit ( [ $status [, $message [, $id ] ] ] )</h3>
<p>A worker exits from MCE entirely. $id (optional) can be used for passing the primary key or a string along with the message. Look at the on_post_exit or on_post_run options for callback support.</p>

<pre> MCE-&gt;exit;           # default 0
 MCE-&gt;exit(1);
 MCE-&gt;exit(2, 'chunk failed', $chunk_id);
 MCE-&gt;exit(0, 'msg_foo', 'id_1000');
</pre> <h3>MCE-&gt;gather ( $arg1, [, $arg2, ... ] )</h3> <h3>$mce-&gt;gather ( $arg1, [, $arg2, ... ] )</h3>
<p>A worker can submit data to the location specified via the gather option by calling this method. See MCE::Flow and MCE::Loop for additional use-case.</p>

<pre> use MCE;
 my @hosts = qw(
    hosta hostb hostc hostd hoste
 );
 my $mce = MCE-&gt;new(
    chunk_size =&gt; 1, max_workers =&gt; 3,
    user_func =&gt; sub {
     # my ($mce, $chunk_ref, $chunk_id) = @_;
       my ($output, $error, $status); my $host = $_;
       # Do something with $host;
       $output = &quot;Worker &quot;. MCE-&gt;wid .&quot;: Hello from $host&quot;;
       if (MCE-&gt;chunk_id % 3 == 0) {
          # Simulating an error condition
          local $? = 1; $status = $?;
          $error = &quot;Error from $host&quot;
       }
       else {
          $status = 0;
       }
       # Ensure unique keys (key, value) when gathering to a
       # hash.
       MCE-&gt;gather(&quot;$host.out&quot;, $output, &quot;$host.sta&quot;, $status);
       MCE-&gt;gather(&quot;$host.err&quot;, $error) if (defined $error);
    }
 );
 my %h; $mce-&gt;process(\@hosts, { gather =&gt; \%h });
 foreach my $host (@hosts) {
    print $h{&quot;$host.out&quot;}, &quot;\n&quot;;
    print $h{&quot;$host.err&quot;}, &quot;\n&quot; if (exists $h{&quot;$host.err&quot;});
    print &quot;Exit status: &quot;, $h{&quot;$host.sta&quot;}, &quot;\n\n&quot;;
 }
 -- Output
 Worker 2: Hello from hosta
 Exit status: 0
 Worker 1: Hello from hostb
 Exit status: 0
 Worker 3: Hello from hostc
 Error from hostc
 Exit status: 1
 Worker 2: Hello from hostd
 Exit status: 0
 Worker 1: Hello from hoste
 Exit status: 0
</pre> <h3>MCE-&gt;last ( void )</h3> <h3>$mce-&gt;last ( void )</h3>
<p>Worker leaves the chunking loop or user_func block immediately. Callable from inside foreach, forchunk, forseq, and user_func.</p>

<pre> use MCE;
 my $mce = MCE-&gt;new(
    max_workers =&gt; 5
 );
 my @list = (1 .. 80);
 $mce-&gt;forchunk(\@list, { chunk_size =&gt; 2 }, sub {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    MCE-&gt;last if ($chunk_id &gt; 4);
    my @output = ();
    foreach my $rec ( @{ $chunk_ref } ) {
       push @output, $rec, &quot;\n&quot;;
    }
    MCE-&gt;print(@output);
 });
 -- Output (each chunk above consists of 2 elements)
 3
 4
 1
 2
 7
 8
 5
 6
</pre> <h3>MCE-&gt;next ( void )</h3> <h3>$mce-&gt;next ( void )</h3>
<p>Worker starts the next iteration of the chunking loop. Callable from inside foreach, forchunk, forseq, and user_func.</p>

<pre> use MCE;
 my $mce = MCE-&gt;new(
    max_workers =&gt; 5
 );
 my @list = (1 .. 80);
 $mce-&gt;forchunk(\@list, { chunk_size =&gt; 4 }, sub {
    my ($mce, $chunk_ref, $chunk_id) = @_;
    MCE-&gt;next if ($chunk_id &lt; 20);
    my @output = ();
    foreach my $rec ( @{ $chunk_ref } ) {
       push @output, $rec, &quot;\n&quot;;
    }
    MCE-&gt;print(@output);
 });
 -- Output (each chunk above consists of 4 elements)
 77
 78
 79
 80
</pre> <h3>MCE::relay { code }</h3> <h3>MCE-&gt;relay ( sub { code } )</h3> <h3>MCE-&gt;relay_recv ( void )</h3> <h3>$mce-&gt;relay ( sub { code } )</h3> <h3>$mce-&gt;relay_recv ( void )</h3>
<p>The relay methods are described in MCE::Relay. Relay capabilities are enabled by specifying the &quot;init_relay&quot; MCE option.</p> <h3>MCE-&gt;sendto ( $to, $arg1, ... )</h3> <h3>$mce-&gt;sendto ( $to, $arg1, ... )</h3>
<p>The sendto method is called by workers for serializing data to standard output, standard error, or end of file. The action is done by the manager process.</p>
<p>Release 1.00x supported 1 data argument, not more.</p>

<pre> MCE-&gt;sendto('file', \@array, '/path/to/file');
 MCE-&gt;sendto('file', \$scalar, '/path/to/file');
 MCE-&gt;sendto('file', $scalar, '/path/to/file');
 MCE-&gt;sendto('STDERR', \@array);
 MCE-&gt;sendto('STDERR', \$scalar);
 MCE-&gt;sendto('STDERR', $scalar);
 MCE-&gt;sendto('STDOUT', \@array);
 MCE-&gt;sendto('STDOUT', \$scalar);
 MCE-&gt;sendto('STDOUT', $scalar);
</pre>
<p>Release 1.100 added the ability to pass multiple arguments. Notice the syntax change for sending to a file. Passing a reference to an array is no longer necessary.</p>

<pre> MCE-&gt;sendto('file:/path/to/file', $arg1 [, $arg2, ... ]);
 MCE-&gt;sendto('STDERR', $arg1 [, $arg2, ... ]);
 MCE-&gt;sendto('STDOUT', $arg1 [, $arg2, ... ]);
 MCE-&gt;sendto('STDOUT', @a, &quot;\n&quot;, %h, &quot;\n&quot;, $s, &quot;\n&quot;);
</pre>
<p>To retain 1.00x compatibility, sendto outputs the content when a single data reference is specified. Otherwise, the reference for \@array or \$scalar is shown in 1.500, not the content.</p>

<pre> MCE-&gt;sendto('STDERR', \@array);        # 1.00x behavior, content
 MCE-&gt;sendto('STDOUT', \$scalar);
 MCE-&gt;sendto('file:/path/to/file', \@array);
 # Output matches the print statement
 MCE-&gt;sendto(\*STDERR, \@array);        # 1.500 behavior, reference
 MCE-&gt;sendto(\*STDOUT, \$scalar);
 MCE-&gt;sendto($fh, \@array);
 MCE-&gt;sendto('STDOUT', \@array, &quot;\n&quot;, \$scalar, &quot;\n&quot;);
 print {*STDOUT} \@array, &quot;\n&quot;, \$scalar, &quot;\n&quot;;
</pre>
<p>MCE 1.500 added support for sending to a glob reference, file descriptor, and file handle.</p>

<pre> MCE-&gt;sendto(\*STDERR, &quot;foo\n&quot;, \@array, \$scalar, &quot;\n&quot;);
 MCE-&gt;sendto('fd:2', &quot;foo\n&quot;, \@array, \$scalar, &quot;\n&quot;);
 MCE-&gt;sendto($fh, &quot;foo\n&quot;, \@array, \$scalar, &quot;\n&quot;);
</pre> <h3>MCE-&gt;sync ( void )</h3> <h3>$mce-&gt;sync ( void )</h3>
<p>A barrier sync operation means any worker must stop at this point until all workers reach this barrier. Barrier syncing is useful for many computer algorithms.</p>
<p>Barrier synchronization is supported for task 0 only or omitting user_tasks. All workers assigned task_id 0 must call sync whenever barrier syncing.</p>

<pre> use MCE;
 sub user_func {
    my ($mce) = @_;
    my $wid = MCE-&gt;wid;
    MCE-&gt;sendto(&quot;STDOUT&quot;, &quot;a: $wid\n&quot;);   # MCE 1.0+
    MCE-&gt;sync;
    MCE-&gt;sendto(\*STDOUT, &quot;b: $wid\n&quot;);   # MCE 1.5+
    MCE-&gt;sync;
    MCE-&gt;print(&quot;c: $wid\n&quot;);              # MCE 1.5+
    MCE-&gt;sync;
    return;
 }
 my $mce = MCE-&gt;new(
    max_workers =&gt; 4, user_func =&gt; \&amp;user_func
 )-&gt;run;
 -- Output (without barrier synchronization)
 a: 1
 a: 2
 b: 1
 b: 2
 c: 1
 c: 2
 a: 3
 b: 3
 c: 3
 a: 4
 b: 4
 c: 4
 -- Output (with barrier synchronization)
 a: 1
 a: 2
 a: 4
 a: 3
 b: 2
 b: 1
 b: 3
 b: 4
 c: 1
 c: 4
 c: 2
 c: 3
</pre>
<p>Consider the following example. The MCE-&gt;sync operation is done inside a loop along with MCE-&gt;do. A stall may occur for workers calling sync the 2nd or 3rd time while other workers are sending results via MCE-&gt;do or MCE-&gt;sendto.</p>
<p>It requires another semaphore lock in MCE to solve this which was not done in order to keep resources low. Therefore, please keep this in mind when mixing MCE-&gt;sync with MCE-&gt;do or output serialization methods inside a loop.</p>

<pre> sub user_func {
    my ($mce) = @_;
    my @result;
    for (1 .. 3) {
       ... compute algorithm ...
       MCE-&gt;sync;
       ... compute algorithm ...
       MCE-&gt;sync;
       MCE-&gt;do('aggregate_result', \@result);  # or MCE-&gt;sendto
       MCE-&gt;sync;      # The sync operation is also needed here to
                       # prevent MCE from stalling.
    }
 }
</pre> <h3>MCE-&gt;yield ( void )</h3> <h3>$mce-&gt;yield ( void )</h3>
<p>There may be on occasion when the MCE driven app is too fast. The interval option combined with the yield method, both introduced with MCE 1.5, allows one to throttle the app. It adds a &quot;grace&quot; factor to the design.</p>
<p>A use case is an app configured with 100 workers running on a 24 logical way box. Data is polled from a database containing over 2.5 million rows. Workers chunk away at 300 rows per chunk performing SNMP gets (300 sockets per worker) polling 25 metrics from each device. With this scenario, the load on the box may rise beyond 90+. In addition, IP_Tables may reach its contention point causing the entire application to fail.</p>
<p>The scenario above is solved by simply having workers yield among themselves in a synchronized fashion. A delay of 0.007 seconds between intervals is all that's needed. The load on the box will hover between 23 ~ 27 for the duration of the run. Polling completes in under 17 minutes time. This is quite fast considering the app polls 62.5 million metrics combined. The math equates to 3,676,470 per minute or rather 61,275 per second from a single box.</p>

<pre> # Both max_nodes and node_id are optional (default 1).
 interval =&gt; {
    delay =&gt; 0.007, max_nodes =&gt; $max_nodes, node_id =&gt; $node_id
 }
</pre>
<p>A 4 node setup can poll 10 million devices without the additional overhead of a distribution agent. The difference between the 4 nodes are simply node_id and the where clause used to query the database. The mac addresses are random such that the data divides equally to any power of 2. The distribution key lies in the mac address itself. In fact, the 2nd character from the right is sufficient for maximizing on the power of randomness for equal distribution.</p>

<pre> Query NodeID 1: ... AND substr(MAC, -2, 1) IN ('0', '1', '2', '3')
 Query NodeID 2: ... AND substr(MAC, -2, 1) IN ('4', '5', '6', '7')
 Query NodeID 3: ... AND substr(MAC, -2, 1) IN ('8', '9', 'A', 'B')
 Query NodeID 4: ... AND substr(MAC, -2, 1) IN ('C', 'D', 'E', 'F')
</pre>
<p>Below, the user_tasks is configured to simulate 4 nodes. This demonstration uses 2 workers to minimize the output size. Input is from the sequence option.</p>

<pre> use Time::HiRes qw(time);
 use MCE;
 my $d = shift || 0.1;
 local $| = 1;
 sub create_task {
    my ($node_id) = @_;
    my $seq_size  = 6;
    my $seq_start = ($node_id - 1) * $seq_size + 1;
    my $seq_end   = $seq_start + $seq_size - 1;
    return {
       max_workers =&gt; 2, sequence =&gt; [ $seq_start, $seq_end ],
       interval =&gt; { delay =&gt; $d, max_nodes =&gt; 4, node_id =&gt; $node_id }
    };
 }
 sub user_begin {
    my ($mce, $task_id, $task_name) = @_;
    # The yield method causes this worker to wait for its next time
    # interval slot before running. Yield has no effect without the
    # 'interval' option.
    # Yielding is beneficial inside a user_begin block. A use case
    # is staggering database connections among workers in order
    # to not impact the DB server.
    MCE-&gt;yield;
    MCE-&gt;printf(
       &quot;Node %2d: %0.5f -- Worker %2d: %12s -- Started\n&quot;,
       MCE-&gt;task_id + 1, time, MCE-&gt;task_wid, ''
    );
    return;
 }
 {
    my $prev_time = time;
    sub user_func {
       my ($mce, $seq_n, $chunk_id) = @_;
       # Yield simply waits for the next time interval.
       MCE-&gt;yield;
       # Calculate how long this worker has waited.
       my $curr_time = time;
       my $time_waited = $curr_time - $prev_time;
       $prev_time = $curr_time;
       MCE-&gt;printf(
          &quot;Node %2d: %0.5f -- Worker %2d: %12.5f -- Seq_N %3d\n&quot;,
          MCE-&gt;task_id + 1, time, MCE-&gt;task_wid, $time_waited, $seq_n
       );
       return;
    }
 }
 # Simulate a 4 node environment passing node_id to create_task.
 print &quot;Node_ID  Current_Time        Worker_ID  Time_Waited     Comment\n&quot;;
 MCE-&gt;new(
    user_begin =&gt; \&amp;user_begin,
    user_func  =&gt; \&amp;user_func,
    user_tasks =&gt; [
       create_task(1),
       create_task(2),
       create_task(3),
       create_task(4)
    ]
 )-&gt;run;
 -- Output (notice Current_Time below, stays 0.10 apart)
 Node_ID  Current_Time        Worker_ID  Time_Waited     Comment
 Node  1: 1374807976.74634 -- Worker  1:              -- Started
 Node  2: 1374807976.84634 -- Worker  1:              -- Started
 Node  3: 1374807976.94638 -- Worker  1:              -- Started
 Node  4: 1374807977.04639 -- Worker  1:              -- Started
 Node  1: 1374807977.14634 -- Worker  2:              -- Started
 Node  2: 1374807977.24640 -- Worker  2:              -- Started
 Node  3: 1374807977.34649 -- Worker  2:              -- Started
 Node  4: 1374807977.44657 -- Worker  2:              -- Started
 Node  1: 1374807977.54636 -- Worker  1:      0.90037 -- Seq_N   1
 Node  2: 1374807977.64638 -- Worker  1:      1.00040 -- Seq_N   7
 Node  3: 1374807977.74642 -- Worker  1:      1.10043 -- Seq_N  13
 Node  4: 1374807977.84643 -- Worker  1:      1.20045 -- Seq_N  19
 Node  1: 1374807977.94636 -- Worker  2:      1.30037 -- Seq_N   2
 Node  2: 1374807978.04638 -- Worker  2:      1.40040 -- Seq_N   8
 Node  3: 1374807978.14641 -- Worker  2:      1.50042 -- Seq_N  14
 Node  4: 1374807978.24644 -- Worker  2:      1.60045 -- Seq_N  20
 Node  1: 1374807978.34628 -- Worker  1:      0.79996 -- Seq_N   3
 Node  2: 1374807978.44631 -- Worker  1:      0.79996 -- Seq_N   9
 Node  3: 1374807978.54634 -- Worker  1:      0.79996 -- Seq_N  15
 Node  4: 1374807978.64636 -- Worker  1:      0.79997 -- Seq_N  21
 Node  1: 1374807978.74628 -- Worker  2:      0.79996 -- Seq_N   4
 Node  2: 1374807978.84632 -- Worker  2:      0.79997 -- Seq_N  10
 Node  3: 1374807978.94634 -- Worker  2:      0.79996 -- Seq_N  16
 Node  4: 1374807979.04636 -- Worker  2:      0.79996 -- Seq_N  22
 Node  1: 1374807979.14628 -- Worker  1:      0.80001 -- Seq_N   5
 Node  2: 1374807979.24631 -- Worker  1:      0.80000 -- Seq_N  11
 Node  3: 1374807979.34634 -- Worker  1:      0.80001 -- Seq_N  17
 Node  4: 1374807979.44636 -- Worker  1:      0.80000 -- Seq_N  23
 Node  1: 1374807979.54628 -- Worker  2:      0.80000 -- Seq_N   6
 Node  2: 1374807979.64631 -- Worker  2:      0.80000 -- Seq_N  12
 Node  3: 1374807979.74633 -- Worker  2:      0.80000 -- Seq_N  18
 Node  4: 1374807979.84636 -- Worker  2:      0.80000 -- Seq_N  24
</pre>
<p>The interval.pl example above is included with MCE.</p> <h2>MCE PROGRESS DEMONSTRATIONS</h2>
<p>The &quot;progress&quot; option takes a code block for receiving info on the progress made while processing input data; e.g. &quot;input_data&quot; or &quot;sequence&quot;. To make this work, one provides the &quot;progress&quot; option a closure block like so, passing along the size of the input_data; e.g &quot;scalar @array&quot; or &quot;-s /path/to/file&quot;.</p>
<p>Current API available since 1.813.</p>
<p>A worker, upon completing processing its chunk, notifies the manager-process with the size of the chunk. That could be the number of rows or literally the size of the chunk when processing an input file. The manager-process accumulates the size before calling the code block associated with the &quot;progress&quot; option.</p>
<p>When running many tasks simultaneously, via &quot;user_tasks&quot;, the call is initiated by workers at level 0 only or rather the first task, not shown here.</p>

<pre> use Time::HiRes 'sleep';
 use MCE;
 sub make_progress {
    my ($total_size) = @_;
    return sub {
       my ($completed_size) = @_;
       printf &quot;%0.1f%%\n&quot;, $completed_size / $total_size * 100;
    };
 }
 my @input = (1..150);
 MCE-&gt;new(
    chunk_size  =&gt; 10,
    max_workers =&gt; 4,
    input_data  =&gt; \@input,
    progress    =&gt; make_progress( scalar @input ),
    user_func   =&gt; sub { sleep 1.5 }
 )-&gt;run();
 -- Output
 6.7%
 13.3%
 20.0%
 26.7%
 33.3%
 40.0%
 46.7%
 53.3%
 60.0%
 66.7%
 73.3%
 80.0%
 86.7%
 93.3%
 100.0%
</pre>
<p>Next is the code using MCE::Flow and ProgressBar::Stack to do the same thing, practically.</p>

<pre> use Time::HiRes 'sleep';
 use ProgressBar::Stack;
 use MCE::Flow;
 sub make_progress {
    my ($total_size) = @_;
    init_progress();
    return sub {
       my ($completed_size) = @_;
       update_progress sprintf(&quot;%0.1f&quot;, $completed_size / $total_size * 100);
    };
 }
 my @input = (1..150);
 MCE::Flow-&gt;init(
    chunk_size  =&gt; 10,
    max_workers =&gt; 4,
    progress    =&gt; make_progress( scalar @input )
 );
 MCE::Flow-&gt;run( sub { sleep 1.5 }, \@input );
 MCE::Flow-&gt;finish();
 print &quot;\n&quot;;
 -- Output
 [################    ]  80.0% ETA: 0:01
</pre>
<p>For sequence of numbers, using the &quot;sequence&quot; option, one must account for &quot;step_size&quot;, typically set to 1 automatically.</p>

<pre> use Time::HiRes 'sleep';
 use MCE;
 sub make_progress {
    my ($total_size) = @_;
    return sub {
       my ($completed_size) = @_;
       printf &quot;%0.1f%%\n&quot;, $completed_size / $total_size * 100;
    };
 }
 MCE-&gt;new(
    chunk_size  =&gt; 10,
    max_workers =&gt; 4,
    sequence    =&gt; [ 1, 100, 2 ],
    progress    =&gt; make_progress( int( 100 / 2 + 0.5 ) ),
    user_func   =&gt; sub { sleep 1.5 }
 )-&gt;run();
 -- Output
 20.0%
 40.0%
 60.0%
 80.0%
 100.0%
</pre>
<p>Changing &quot;chunk_size&quot; to 1 means workers notify the manager process more often, thus increasing granularity. Take a look at the output.</p>

<pre> 2.0%
 4.0%
 6.0%
 8.0%
 10.0%
 ...
 92.0%
 94.0%
 96.0%
 98.0%
 100.0%
</pre>
<p>Here is the same thing using MCE::Flow together with ProgressBar::Stack.</p>

<pre> use Time::HiRes 'sleep';
 use ProgressBar::Stack;
 use MCE::Flow;
 sub make_progress {
    my ($total_size) = @_;
    init_progress();
    return sub {
       my ($completed_size) = @_;
       update_progress sprintf(&quot;%0.1f&quot;, $completed_size / $total_size * 100);
    };
 }
 MCE::Flow-&gt;init(
    chunk_size  =&gt; 1,
    max_workers =&gt; 4,
    progress    =&gt; make_progress( int( 100 / 2 + 0.5 ) )
 );
 MCE::Flow-&gt;run_seq( sub { sleep 0.5 }, 1, 100, 2 );
 MCE::Flow-&gt;finish();
 print &quot;\n&quot;;
 -- Output
 [#########           ]  48.0% ETA: 0:03
</pre>
<p>For files and file handles, workers send the actual size of the data read versus counting rows.</p>

<pre> use Time::HiRes 'sleep';
 use MCE;
 sub make_progress {
    my ($total_size) = @_;
    return sub {
       my ($completed_size) = @_;
       printf &quot;%0.1f%%\n&quot;, $completed_size / $total_size * 100;
    };
 }
 my $input_file = &quot;/path/to/input_file.txt&quot;;
 MCE-&gt;new(
    chunk_size  =&gt; 5,
    max_workers =&gt; 4,
    input_data  =&gt; $input_file,
    progress    =&gt; make_progress( -s $input_file ),
    user_func   =&gt; sub { sleep 0.03 }
 )-&gt;run();
</pre>
<p>For consistency, here is the example using MCE::Flow, again with ProgressBar::Stack.</p>

<pre> use Time::HiRes 'sleep';
 use ProgressBar::Stack;
 use MCE::Flow;
 sub make_progress {
    my ($total_size) = @_;
    init_progress();
    return sub {
       my ($completed_size) = @_;
       update_progress sprintf(&quot;%0.1f&quot;, $completed_size / $total_size * 100);
    };
 }
 my $input_file = &quot;/path/to/input_file.txt&quot;;
 MCE::Flow-&gt;init(
    chunk_size  =&gt; 5,
    max_workers =&gt; 4,
    progress    =&gt; make_progress( -s $input_file )
 );
 MCE::Flow-&gt;run_file( sub { sleep 0.03 }, $input_file );
 MCE::Flow-&gt;finish();
</pre>
<p>The next demonstration processes three arrays consecutively. For this one, MCE workers persist after running. This needs MCE 1.814 or later to run. Otherwise, the progress output is not shown in MCE 1.813.</p>

<pre> use Time::HiRes 'sleep';
 use ProgressBar::Stack;
 use MCE;
 sub make_progress {
    my ($total_size, $message) = @_;
    init_progress();
    return sub {
       my ($completed_size) = @_;
       update_progress(
          sprintf(&quot;%0.1f&quot;, $completed_size / $total_size * 100),
          $message
       );
    };
 }
 my $mce = MCE-&gt;new(
    chunk_size  =&gt; 10,
    max_workers =&gt; 4,
    user_func   =&gt; sub { sleep 0.5 }
 )-&gt;spawn();
 my @a1 = ( 1 .. 200 );
 my @a2 = ( 1 .. 500 );
 my @a3 = ( 1 .. 300 );
 $mce-&gt;process({ progress =&gt; make_progress(scalar(@a1), &quot;array 1&quot;) }, \@a1);
 print &quot;\n&quot;;
 $mce-&gt;process({ progress =&gt; make_progress(scalar(@a2), &quot;array 2&quot;) }, \@a2);
 print &quot;\n&quot;;
 $mce-&gt;process({ progress =&gt; make_progress(scalar(@a3), &quot;array 3&quot;) }, \@a3);
 print &quot;\n&quot;;
 $mce-&gt;shutdown;
 -- Output
 [####################] 100.0% ETA: 0:00 array 1
 [####################] 100.0% ETA: 0:00 array 2
 [####################] 100.0% ETA: 0:00 array 3
</pre>
<p>When size is not know, such as reading from &quot;STDIN&quot;, the only thing one can do is report the size completed thus far.</p>

<pre> # 1 kibibyte equals 1024 bytes
 progress =&gt; sub {
    my ($completed_size) = @_;
    printf &quot;%0.1f kibibytes\n&quot;, $completed_size / 1024;
 }
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>MCE::Examples</dd>
</dl> <h2>INDEX</h2>
<p>MCE</p> <h2>AUTHOR</h2>
<p>Mario E. Roy, &lt;marioeroy AT gmail DOT com&gt;</p>
