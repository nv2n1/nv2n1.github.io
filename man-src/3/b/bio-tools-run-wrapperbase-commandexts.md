---
title: "Bio::Tools::Run::WrapperBase::CommandExts(3)"
name: "bio-tools-run-wrapperbase-commandexts"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-run-wrapperbase-commandexts/"
description: "Bio::Tools::Run::WrapperBase::CommandExts – Extensions to WrapperBase for handling programs with commands *ALPHA*"
---

<p>Bio::Tools::Run::WrapperBase::CommandExts – Extensions to WrapperBase for handling programs with commands *ALPHA*</p> <h2>SYNOPSIS</h2>
<p>Devs, see "DEVELOPER INTERFACE". Users, see "USER INTERFACE".</p><h2>DESCRIPTION</h2>
<p>This is a developer-focused experimental module. The main idea is to extend Bio::Tools::Run::WrapperBase to make it relatively easy to create run wrappers around <i>suites</i> of related programs, like &quot;samtools&quot; or &quot;blast+&quot;.</p>
<p>Some definitions:</p>
<ul> <li>program <p>The program is the command-line frontend application. &quot;samtools&quot;, for example, is run from the command line as follows:</p>  <pre> $ samtools view -bS in.bam &gt; out.sam
 $ samtools faidx
    </pre> </li> <li>command <p>The command is the specific component of a suite run by executing the program. In the example above, &quot;view&quot; and &quot;faidx&quot; are commands.</p> </li> <li>command prefix <p>The command prefix is an abbreviation of the command name used internally by &quot;CommandExts&quot; method, and sometimes by the user of the factory for specifying command line parameters to subcommands of composite commands.</p> </li> <li>composite command <p>A composite command is a pipeline or script representing a series of separate executions of different commands. Composite commands can be specified by configuring &quot;CommandExts&quot; appropriately; the composite command can be run by the user from a factory in the same way as ordinary commands.</p> </li> <li>options, parameters, switches and filespecs <p>An option is any command-line option; i.e., a specification set off by a command-line by a specifier (like &quot;-v&quot; or &quot;--outfile&quot;). Parameters are command-line options that accept a value (&quot;-title mydb&quot;); switches are boolean flags (&quot;--no-filter&quot;). Filespecs are barewords at the end of the command line that usually indicate input or output files. In this module, this includes files that capture STDIN, STDOUT, or STDERR via redirection.</p> </li> <li>pseudo-program <p>A &quot;pseudo-program&quot; is a way to refer to a collection of related applications that are run independently from the command line, rather than via a frontend program. The &quot;blast+&quot; suite of programs is an example: &quot;blastn&quot;, &quot;makeblastdb&quot;, etc. &quot;CommandExts&quot; can be configured to create a single factory for a suite of related, independent programs that treats each independent program as a &quot;pseudo-program&quot; command.</p> </li>
</ul>
<p>This module essentially adds the non-assembler-specific wrapper machinery of fangly's Bio::Tools::Run::AssemblerBase to the Bio::Tools::Run::WrapperBase namespace, adding the general command-handling capability of Bio::Tools::Run::BWA. It creates run factories that are automatically Bio::ParameterBaseI compliant, meaning that available_parameters(), set_parameters(), &quot;get_parameters&quot;, reset_parameters(), and parameters_changed() are available.</p> <h2>DEVELOPER INTERFACE</h2>
<p>&quot;CommandExts&quot; is currently set up to read particular package globals which define the program, the commands available, command-line options for those commands, and human-readable aliases for those options.</p>
<p>The easiest way to use &quot;CommandExts&quot; is probably to create two modules:</p>

<pre> Bio::Tools::Run::YourRunPkg
 Bio::Tools::Run::YourRunPkg::Config
</pre>
<p>The package globals should be defined in the &quot;Config&quot; module, and the run package itself should begin with the following mantra:</p>

<pre> use YourRunPkg::Config;
 use Bio::Tools::Run::WrapperBase;
 use Bio::Tools::Run::WrapperBase::CommandExts;
 sub new {
     my $class = shift;
     my @args = @_;
     my $self = $class-&gt;SUPER::new(@args);
     ...
     return $self;
 }
</pre>
<p>The following globals can/should be defined in the &quot;Config&quot; module:</p>

<pre>  $program_name
  $program_dir
  $use_dash
  $join
  @program_commands
  %command_prefixes
  @program_params
  @program_switches
  %param_translation
  %composite_commands
  %command_files
</pre>
<p>See &quot;Config Globals&quot; for detailed descriptions.</p>
<p>The work of creating a run wrapper with &quot;CommandExts&quot; lies mainly in setting up the globals. The key methods for the developer interface are:</p>
<ul> <li>program_dir($path_to_programs) <p>Set this to point the factory to the executables.</p> </li> <li>_run(@file_args) <p>Runs an instantiated factory with the given file args. Use in the <br/> run() method override.</p> </li> <li><b>_create_factory_set()</b> <p>Returns a hash of instantiated factories for each true command from a composite command factory. The hash keys are the true command names, so you could do</p>  <pre> $cmds = $composite_fac-&gt;_create_factory_set;
 for (@true_commands) {
    $cmds-&gt;{$_}-&gt;_run(@file_args);
 }
    </pre> </li> <li>executables($cmd,[$fullpath]) <p>For pseudo-programs, this gets/sets the full path to the executable of the true program corresponding to the command $cmd.</p> </li>
</ul> <h3>Implementing Composite Commands</h3> <h3>Implementing Pseudo-programs</h3>
<p>To indicate that a package wraps disparate programs under a single pseudo program, use an asterisk before the program name:</p>

<pre> package Bio::Tools::Run::YourPkg::Config;
 ...
 our $program_name = '*blast+';
</pre>
<p>and &quot;_run&quot; will know what to do. Specify the rest of the globals as if the desired programs were commands. Use the basename of the programs for the command names.</p>
<p>If all the programs can be found in a single directory, just specify that directory in program_dir(). If not, use executables() to set the paths to each program explicitly:</p>

<pre> foreach (keys %cmdpaths) {
    $self-&gt;executables($_, $cmdpaths{$_});
 }
</pre> <h3>Config Globals</h3>
<p>Here is an example config file. Further details in prose are below.</p>

<pre> package Dummy::Config;
 use strict;
 use warnings;
 no warnings qw(qw);
 use Exporter;
 our (@ISA, @EXPORT, @EXPORT_OK);
 push @ISA, 'Exporter';
 @EXPORT = qw(
              $program_name
              $program_dir
              $use_dash
              $join
              @program_commands
              %command_prefixes
              @program_params
              @program_switches
              %param_translation
              %command_files
              %composite_commands
             );
 our $program_name = '*flurb';
 our $program_dir = 'C:\cygwin\usr\local\bin';
 our $use_dash = 'mixed';
 our $join = ' ';
 our @program_commands = qw(
  rpsblast
  find
  goob
  blorb
  multiglob
   );
 our %command_prefixes = (
     blastp =&gt; 'blp',
     tblastn =&gt; 'tbn',
     goob =&gt; 'g',
     blorb =&gt; 'b',
     multiglob =&gt; 'm'
     );
 our @program_params = qw(
     command
     g|narf
     g|schlurb
     b|scroob
     b|frelb
     m|trud
 );
 our @program_switches = qw(
     g|freen
     b|klep
 );
 our %param_translation = (
     'g|narf'     =&gt; 'n',
     'g|schlurb'  =&gt; 'schlurb',
     'g|freen'    =&gt; 'f',
     'b|scroob'   =&gt; 's',
     'b|frelb'    =&gt; 'frelb'
     );
 our %command_files = (
     'goob'       =&gt; [qw( fas faq )],
     );
 our %composite_commands = (
     'multiglob' =&gt; [qw( blorb goob )]
     );
 1;
</pre>
<p>$use_dash can be one of &quot;single&quot;, &quot;double&quot;, or &quot;mixed&quot;. See Bio::Tools::Run::WrapperBase.</p>
<p>There is a syntax for the %command_files specification. The token matching &quot;[a-zA-Z0-9_]+&quot; in each element of each arrayref becomes the named filespec parameter for the _run() method in the wrapper class. Additional symbols surrounding this token indicate how this argument should be handled. Some examples:</p>

<pre> &gt;out  : stdout is redirected into the file
         specified by (..., -out =&gt; $file,... )
 &lt;in   : stdin is accepted from the file
         specified by (..., -in =&gt; $file,... )
 2&gt;log : stderr is redirected into the file
         specified by (..., -log =&gt; $file,... )
 #opt  : this filespec argument is optional
         (no throw if -opt =&gt; $option is missing)
 2&gt;#log: if -log is not specified in the arguments, the stderr()
         method will capture stderr
 *lst  : this filespec can take multiple arguments,
         specify using an arrayref (..., -lst =&gt; [$file1, $file2], ...)
 *#lst : an optional list
</pre>
<p>The tokens above are examples; they can be anything matching the above regexp.</p> <h2>USER INTERFACE</h2>
<p>Using a wrapper created with &quot;Bio::Tools::Run::WrapperBase::CommandExts&quot;:</p>
<ul> <li>Getting a list of available commands, parameters, and filespecs: <p>To get a list of commands, simply:</p>  <pre> @commands = Bio::Tools::Run::ThePkg-&gt;available_commands;
    </pre> <p>The wrapper will generally have human-readable aliases for each of the command-line options for the wrapped program and commands. To obtain a list of the parameters and switches available for a particular command, do</p>  <pre> $factory = Bio::Tools::Run::ThePkg-&gt;new( -command =&gt; 'glurb' );
 @params = $factory-&gt;available_parameters('params');
 @switches = $factory-&gt;available_parameters('switches');
 @filespec = $factory-&gt;available_parameters('filespec');
 @filespec = $factory-&gt;filespec; # alias
    </pre> </li> <li>Create factories <p>The factory is a handle on the program and command you wish to run. Create a factory using &quot;new&quot; to set command-line parameters:</p>  <pre> $factory = Bio::Tools::Run::ThePkg-&gt;new( -command =&gt; 'glurb',
                                          -freen =&gt; 1,
                                          -furschlugginer =&gt; 'vreeble' );
    </pre> <p>A shorthand for this is:</p>  <pre> $factory = Bio::Tools::Run::ThePkg-&gt;new_glurb(
                                       -freen =&gt; 1,
                                       -furschlugginer =&gt; 'vreeble' );
    </pre> </li> <li>Running programs <p>To run the program, use the &quot;run&quot; method, providing filespecs as arguments</p>  <pre> $factory = Bio::Tools::Run::ThePkg-&gt;new_assemble( -min_qual =&gt; 63 );
 $factory-&gt;run( -faq1 =&gt; 'read1.fq', -faq2 =&gt; 'read2.fq',
                -ref =&gt; 'refseq.fas', -out =&gt; 'new.sam' );
 # do another
 $factory-&gt;run( -faq1 =&gt; 'read-old1.fq', -faq2 =&gt; 'read-old2.fq',
                -ref =&gt; 'refseq.fas', -out =&gt; 'old.sam' );
    </pre> <p>Messages on STDOUT and STDERR are dumped into their respective attributes:</p>  <pre> $stdout = $factory-&gt;stdout;
 $stderr = $factory-&gt;stderr;
    </pre> <p>unless STDOUT and/or STDERR are part of the named files in the filespec.</p> </li> <li>Setting/getting/resetting/polling parameters. <p>A &quot;CommandExts&quot;-based factory is always Bio::ParameterBaseI compliant. That means that you may set, get, and reset parameters using set_parameters(), get_parameters(), and &quot;reset_parameters&quot;. You can ask whether parameters have changed since they were last accessed by using the predicate &quot;parameters_changed&quot;. See Bio::ParameterBaseI for more details.</p> <p>Once set, parameters become attributes of the factory. Thus, you can get their values as follows:</p>  <pre> if ($factory-&gt;freen) {
    $furs = $factory-&gt;furshlugginer;
    #...
 }
    </pre> </li>
</ul> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p>bioperl-l@bioperl.org</p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Mark A. Jensen</h2>
<p>Email maj -at- fortinbras -dot- us</p>
<p>Describe contact details here</p> <h2>CONTRIBUTORS</h2>
<p>Dan Kortschak ( dan -dot- kortschak -at- adelaide -dot- edu -dot- au )</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3><b>new()</b></h3>
<pre> Title   : new
 Usage   :
 Function: constructor for WrapperBase::CommandExts ;
           correctly binds configuration variables
           to the WrapperBase object
 Returns : Bio::Tools::Run::WrapperBase object with command extensions
 Args    :
 Note    : this method subsumes the old _register_program_commands and
           _set_program_options, leaving out the assembler-specific
           parms ($qual_param and out_type())
</pre> <h3>program_name</h3>
<pre> Title   : program_name
 Usage   : $factory-&gt;program_name($name)
 Function: get/set the executable name
 Returns:  string
 Args    : string
</pre> <h3>program_dir</h3>
<pre> Title   : program_dir
 Usage   : $factory-&gt;program_dir($dir)
 Function: get/set the program dir
 Returns:  string
 Args    : string
</pre> <h3><b>_register_program_commands()</b></h3>
<pre> Title   : _register_program_commands
 Usage   : $factory-&gt;_register_program_commands( \@commands, \%prefixes )
 Function: Register the commands a program accepts (for programs that act
           as frontends for a set of commands, each command having its own
           set of params/switches)
 Returns : true on success
 Args    : arrayref to a list of commands (scalar strings),
           hashref to a translation table of the form
           { $prefix1 =&gt; $command1, ... } [optional]
 Note    : To implement a program with this kind of calling structure,
           include a parameter called 'command' in the
           @program_params global
 Note    : The translation table is used to associate parameters and
           switches specified in _set_program_options with the correct
           program command. In the globals @program_params and
           @program_switches, specify elements as 'prefix1|param' and
           'prefix1|switch', etc.
</pre> <h3>_set_program_options</h3>
<pre> Title   : _set_program_options
 Usage   : $factory-&gt;_set_program_options( \@ args );
 Function: Register the parameters and flags that an assembler takes.
 Returns : 1 for success
 Args    : - arguments passed by the user
           - parameters that the program accepts, optional (default: none)
           - switches that the program accepts, optional (default: none)
           - parameter translation, optional (default: no translation occurs)
           - dash option for the program parameters, [1|single|double|mixed],
             optional (default: yes, use single dashes only)
           - join, optional (default: ' ')
</pre> <h3>_translate_params</h3>
<pre> Title   : _translate_params
 Usage   : @options = @{$assembler-&gt;_translate_params( )};
 Function: Translate the Bioperl arguments into the arguments to pass to the
           program on the command line
 Returns : Arrayref of arguments
 Args    : none
</pre> <h3><b>executable()</b></h3>
<pre> Title   : executable
 Usage   :
 Function: find the full path to the main executable,
           or to the command executable for pseudo-programs
 Returns : full path, if found
 Args    : [optional] explicit path to the executable
           (will set the appropriate command exec if
            applicable)
           [optional] boolean flag whether or not to warn when exe no found
 Note    : overrides WrapperBase.pm
</pre> <h3><b>executables()</b></h3>
<pre> Title   : executables
 Usage   :
 Function: find the full path to a command's executable
 Returns : full path (scalar string)
 Args    : command (scalar string),
           [optional] explicit path to this command exe
           [optional] boolean flag whether or not to warn when exe no found
</pre> <h3><b>_find_executable()</b></h3>
<pre> Title   : _find_executable
 Usage   : my $exe_path = $fac-&gt;_find_executable($exe, $warn);
 Function: find the full path to a named executable,
 Returns : full path, if found
 Args    : name of executable to find
           [optional] boolean flag whether or not to warn when exe no found
 Note    : differs from executable and executables in not
           setting any object attributes
</pre> <h3><b>_register_composite_commands()</b></h3>
<pre> Title   : _register_composite_commands
 Usage   :
 Function: adds subcomand params and switches for composite commands
 Returns : true on success
 Args    : \%composite_commands,
           \@program_params,
           \@program_switches
</pre> <h3><b>_create_factory_set()</b></h3>
<pre> Title   : _create_factory_set
 Usage   : @facs = $self-&gt;_create_factory_set
 Function: instantiate a set of individual command factories for
           a given composite command
           Factories will have the correct parameter fields set for
           their own subcommand
 Returns : hash of factories: ( $subcmd_prefix =&gt; $subcmd_factory, ... )
 Args    : none
</pre> <h3><b>_collate_subcmd_args()</b></h3>
<pre> Title   : _collate_subcmd_args
 Usage   : $args_hash = $self-&gt;_collate_subcmd_args
 Function: collate parameters and switches into command-specific
           arg lists for passing to new()
 Returns : hash of named argument lists
 Args    : [optional] composite cmd prefix (scalar string)
           [default is 'run']
</pre> <h3>_run</h3>
<pre> Title   : _run
 Usage   : $fac-&gt;_run( @file_args )
 Function: Run a command as specified during object construction
 Returns : true on success
 Args    : a specification of the files to operate on according
           to the filespec
</pre> <h3><b>no_throw_on_crash()</b></h3>
<pre> Title   : no_throw_on_crash
 Usage   :
 Function: prevent throw on execution error
 Returns :
 Args    : [optional] boolean
</pre> <h3><b>last_execution()</b></h3>
<pre> Title   : last_execution
 Usage   :
 Function: return the last executed command with options
 Returns : string of command line sent to IPC::Run
 Args    :
</pre> <h3><b>_dash_switch()</b></h3>
<pre> Title   : _dash_switch
 Usage   : $version = $fac-&gt;_dash_switch( $switch )
 Function: Returns an appropriately dashed switch for the executable
 Args    : A string containing a switch without dashes
 Returns : string containing an appropriately dashed switch for the current executable
</pre> <h3><b>stdout()</b></h3>
<pre> Title   : stdout
 Usage   : $fac-&gt;stdout()
 Function: store the output from STDOUT for the run,
           if no file specified in _run arguments
 Example :
 Returns : scalar string
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3><b>stderr()</b></h3>
<pre> Title   : stderr
 Usage   : $fac-&gt;stderr()
 Function: store the output from STDERR for the run,
           if no file is specified in _run arguments
 Example :
 Returns : scalar string
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3><b>is_pseudo()</b></h3>
<pre> Title   : is_pseudo
 Usage   : $obj-&gt;is_pseudo($newval)
 Function: returns true if this factory represents
           a pseudo-program
 Example :
 Returns : value of is_pseudo (boolean)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>AUTOLOAD</h3>
<p>AUTOLOAD permits</p>

<pre> $class-&gt;new_yourcommand(@args);
</pre>
<p>as an alias for</p>

<pre> $class-&gt;new( -command =&gt; 'yourcommand', @args );
</pre> <h2>Bio:ParameterBaseI compliance</h2> <h3><b>set_parameters()</b></h3>
<pre> Title   : set_parameters
 Usage   : $pobj-&gt;set_parameters(%params);
 Function: sets the parameters listed in the hash or array
 Returns : true on success
 Args    : [optional] hash or array of parameter/values.
</pre> <h3><b>reset_parameters()</b></h3>
<pre> Title   : reset_parameters
 Usage   : resets values
 Function: resets parameters to either undef or value in passed hash
 Returns : none
 Args    : [optional] hash of parameter-value pairs
</pre> <h3><b>parameters_changed()</b></h3>
<pre> Title   : parameters_changed
 Usage   : if ($pobj-&gt;parameters_changed) {...}
 Function: Returns boolean true (1) if parameters have changed
 Returns : Boolean (0 or 1)
 Args    : [optional] Boolean
</pre> <h3><b>available_parameters()</b></h3>
<pre> Title   : available_parameters
 Usage   : @params = $pobj-&gt;available_parameters()
 Function: Returns a list of the available parameters
 Returns : Array of parameters
 Args    : 'params' for settable program parameters
           'switches' for boolean program switches
           default: all
</pre> <h3><b>get_parameters()</b></h3>
<pre> Title   : get_parameters
 Usage   : %params = $pobj-&gt;get_parameters;
 Function: Returns list of key-value pairs of parameter =&gt; value
 Returns : List of key-value pairs
 Args    : [optional] A string is allowed if subsets are wanted or (if a
           parameter subset is default) 'all' to return all parameters
</pre>
