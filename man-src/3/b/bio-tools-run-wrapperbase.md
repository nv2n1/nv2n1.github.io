---
title: "Bio::Tools::Run::WrapperBase(3)"
name: "bio-tools-run-wrapperbase"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-run-wrapperbase/"
description: "Bio::Tools::Run::WrapperBase – A Base object for wrappers around executables"
---

<p>Bio::Tools::Run::WrapperBase – A Base object for wrappers around executables</p> <h2>SYNOPSIS</h2>
<pre><code>  # do not use this object directly, it provides the following methods
  # for its subclasses
  my $errstr = $obj-&gt;error_string();
  my $exe    = $obj-&gt;executable();
  $obj-&gt;save_tempfiles($booleanflag)
  my $outfile= $obj-&gt;outfile_name();
  my $tempdir= $obj-&gt;tempdir(); # get a temporary dir for executing
  my $io     = $obj-&gt;io;  # Bio::Root::IO object
  my $cleanup= $obj-&gt;cleanup(); # remove tempfiles
  $obj-&gt;run({-arg1 =&gt; $value});</code></pre><h2>DESCRIPTION</h2>
<p>This is a basic module from which to build executable wrapper modules. It has some basic methods to help when implementing new modules.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason-at-bioperl.org</p> <h2>CONTRIBUTORS</h2>
<p>Sendu Bala, bix@sendu.me.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>run</h3>
<pre> Title   : run
 Usage   : $wrapper-&gt;run({ARGS HERE});
 Function: Support generic running with args passed in
           as a hashref
 Returns : Depends on the implementation, status OR data
 Args    : hashref of named arguments
</pre> <h3>error_string</h3>
<pre> Title   : error_string
 Usage   : $obj-&gt;error_string($newval)
 Function: Where the output from the last analysis run is stored.
 Returns : value of error_string
 Args    : newvalue (optional)
</pre> <h3>arguments</h3>
<pre> Title   : arguments
 Usage   : $obj-&gt;arguments($newval)
 Function: Commandline parameters
 Returns : value of arguments
 Args    : newvalue (optional)
</pre> <h3>no_param_checks</h3>
<pre> Title   : no_param_checks
 Usage   : $obj-&gt;no_param_checks($newval)
 Function: Boolean flag as to whether or not we should
           trust the sanity checks for parameter values
 Returns : value of no_param_checks
 Args    : newvalue (optional)
</pre> <h3>save_tempfiles</h3>
<pre> Title   : save_tempfiles
 Usage   : $obj-&gt;save_tempfiles($newval)
 Function: Get/set the choice of if tempfiles in the temp dir (see tempdir())
           are kept or cleaned up. Default is '0', ie. delete temp files.
           NB: This must be set to the desired value PRIOR to first creating
           a temp dir with tempdir(). Any attempt to set this after tempdir creation will get a warning.
 Returns : boolean
 Args    : none to get, boolean to set
</pre> <h3>outfile_name</h3>
<pre> Title   : outfile_name
 Usage   : my $outfile = $wrapper-&gt;outfile_name();
 Function: Get/Set the name of the output file for this run
           (if you wanted to do something special)
 Returns : string
 Args    : [optional] string to set value to
</pre> <h3>tempdir</h3>
<pre> Title   : tempdir
 Usage   : my $tmpdir = $self-&gt;tempdir();
 Function: Retrieve a temporary directory name (which is created)
 Returns : string which is the name of the temporary directory
 Args    : none
</pre> <h3>cleanup</h3>
<pre> Title   : cleanup
 Usage   : $wrapper-&gt;cleanup();
 Function: Will cleanup the tempdir directory
 Returns : none
 Args    : none
</pre> <h3>io</h3>
<pre> Title   : io
 Usage   : $obj-&gt;io($newval)
 Function: Gets a Bio::Root::IO object
 Returns : Bio::Root::IO object
 Args    : none
</pre> <h3>version</h3>
<pre> Title   : version
 Usage   : $version = $wrapper-&gt;version()
 Function: Returns the program version (if available)
 Returns : string representing version of the program
 Args    : [Optional] value to (re)set version string
</pre> <h3>executable</h3>
<pre> Title   : executable
 Usage   : my $exe = $factory-&gt;executable();
 Function: Finds the full path to the executable
 Returns : string representing the full path to the exe
 Args    : [optional] name of executable to set path to
           [optional] boolean flag whether or not warn when exe is not found
</pre> <h3>program_path</h3>
<pre> Title   : program_path
 Usage   : my $path = $factory-&gt;program_path();
 Function: Builds path for executable
 Returns : string representing the full path to the exe
 Args    : none
</pre> <h3>program_dir</h3>
<pre> Title   : program_dir
 Usage   : my $dir = $factory-&gt;program_dir();
 Function: Abstract get method for dir of program. To be implemented
           by wrapper.
 Returns : string representing program directory
 Args    : none
</pre> <h3>program_name</h3>
<pre> Title   : program_name
 Usage   : my $name = $factory-&gt;program_name();
 Function: Abstract get method for name of program. To be implemented
           by wrapper.
 Returns : string representing program name
 Args    : none
</pre> <h3>quiet</h3>
<pre> Title   : quiet
 Usage   : $factory-&gt;quiet(1);
           if ($factory-&gt;quiet()) { ... }
 Function: Get/set the quiet state. Can be used by wrappers to control if
           program output is printed to the console or not.
 Returns : boolean
 Args    : none to get, boolean to set
</pre> <h3><b>_setparams()</b></h3>
<pre> Title   : _setparams
 Usage   : $params = $self-&gt;_setparams(-params =&gt; [qw(window evalue_cutoff)])
 Function: For internal use by wrapper modules to build parameter strings
           suitable for sending to the program being wrapped. For each method
           name supplied, calls the method and adds the method name (as modified
           by optional things) along with its value (unless a switch) to the
           parameter string
 Example : $params = $self-&gt;_setparams(-params =&gt; [qw(window evalue_cutoff)],
                                       -switches =&gt; [qw(simple large all)],
                                       -double_dash =&gt; 1,
                                       -underscore_to_dash =&gt; 1);
           If window() and simple() had not been previously called, but
           evalue_cutoff(0.5), large(1) and all(0) had been called, $params
           would be ' --evalue-cutoff 0.5 --large'
 Returns : parameter string
 Args    : -params =&gt; [] or {}  # array ref of method names to call,
                                  or hash ref where keys are method names and
                                  values are how those names should be output
                                  in the params string
           -switches =&gt; [] or {}# as for -params, but no value is printed for
                                  these methods
           -join =&gt; string      # define how parameters and their values are
                                  joined, default ' '. (eg. could be '=' for
                                  param=value)
           -lc =&gt; boolean       # lc() method names prior to output in string
           -dash =&gt; boolean     # prefix all method names with a single dash
           -double_dash =&gt; bool # prefix all method names with a double dash
           -mixed_dash =&gt; bool  # prefix single-character method names with a
                                # single dash, and multi-character method names
                                # with a double-dash
           -underscore_to_dash =&gt; boolean # convert all underscores in method
                                            names to dashes
</pre>
