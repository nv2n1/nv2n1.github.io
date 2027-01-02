---
title: "Statistics::R(3)"
name: "statistics-r"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r/"
description: "Statistics::R – Perl interface with the R statistical program"
---

<p>Statistics::R – Perl interface with the R statistical program</p> <h2>DESCRIPTION</h2>
<p><i>Statistics::R</i> is a module to controls the R interpreter (R project for statistical computing: &lt;http://www.r-project.org/&gt;). It lets you start R, pass commands to it and retrieve their output. A shared mode allows several instances of <i>Statistics::R</i> to talk to the same R process.</p>
<p>The current <i>Statistics::R</i> implementation uses pipes (stdin, stdout and stderr) to communicate with R. This implementation is more efficient and reliable than that in versions &lt; 0.20, which relied on reading and writing intermediary files. As before, this module works on GNU/Linux, MS Windows and probably many more systems. <i>Statistics::R</i> has been tested with R version 2 and 3.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Statistics::R;
  
  # Create a communication bridge with R and start R
  my $R = Statistics::R-&gt;new();
  
  # Run simple R commands
  my $output_file = "file.ps";
  $R-&gt;run(qq`postscript("$output_file", horizontal=FALSE, width=500, height=500)`);
  $R-&gt;run(q`plot(c(1, 5, 10), type = "l")`);
  $R-&gt;run(q`dev.off()`);
  # Pass and retrieve data (scalars or arrays)
  my $input_value = 1;
  $R-&gt;set('x', $input_value);
  $R-&gt;run(q`y &lt;- x^2`);
  my $output_value = $R-&gt;get('y');
  print "y = $output_value\n";
  $R-&gt;stop();</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Build a <i>Statistics::R</i> bridge object connecting Perl and R. Available options are:</dd>
</dl> <dl> 
<dt>bin</dt> 
<dd>Specify the full path to the R executable, if it is not automatically found. See &quot;INSTALLATION&quot;.</dd> 
<dt>shared</dt> 
<dd>Start a shared bridge. When using a shared bridge, several instances of Statistics::R can communicate with the same unique R instance. Example:  <pre>   use Statistics::R;
   my $R1 = Statistics::R-&gt;new( shared =&gt; 1);
   my $R2 = Statistics::R-&gt;new( shared =&gt; 1);
   $R1-&gt;set( 'x', 'pear' );
   my $x = $R2-&gt;get( 'x' );
   print &quot;x = $x\n&quot;;
   $R1-&gt;stop; # or $R2-&gt;stop
    </pre> <p>Note that in shared mode, you are responsible for calling the <b><i>stop()</i></b><i></i> method from one of your Statistics::R instances when you are finished. But be careful not to call the <i></i><b><i>stop()</i></b><i></i> method if you still have processes that need to interact with R!</p> </dd>
</dl> 
<dl> 
<dt><b>run()</b></dt> 
<dd>First, <b><i>start()</i></b><i></i> R if it is not yet running. Then, execute R commands passed as a string and return the output as a string. If your commands failed to run in R, an error message will be displayed. <p>Example:</p>  <pre>   my $out = $R-&gt;run( q`print( 1 + 2 )` );
    </pre> <p>If you intend on runnning many R commands, it may be convenient to pass a list of commands or put multiple commands in an here-doc:</p>  <pre>   # List of R commands:
   my $out1 = $R-&gt;run(
      q`a &lt;- 2`,
      q`b &lt;- 5`,
      q`c &lt;- a * b`,
      q`print(&quot;ok&quot;)`
   );
   # Here-doc with multiple R commands:
   my $cmds = &lt;&lt;EOF;
   a &lt;- 2
   b &lt;- 5
   c &lt;- a * b
   print('ok')
   EOF
   my $out2 = $R-&gt;run($cmds);
    </pre> <p>Alternatively, to run commands from a file, use the <b><i>run_from_file()</i></b><i></i> method.</p> <p>The return value you get from <b><i>run()</i></b><i></i> is a combination of what R would display on the standard output and the standard error, but the exact order may differ.</p> <p>When loading modules, some may write numerous messages on standard error. You can disable this behavior using the following R command:</p>  <pre>   suppressPackageStartupMessages(library(library_to_load))
    </pre> <p>Note that older versions of R impose a limit on how many characters can be contained on a line: about 4076 bytes maximum. You will be warned if this occurs, with an error message stating:</p>  <pre>  '\0' is an unrecognized escape in character string starting &quot;...
    </pre> <p>In this case, try to break down your R code into several smaller, more manageable statements. Alternatively, adding newline characters &quot;\n&quot; at strategic places in the R statements will work around the issue.</p> </dd> 
<dt><b>run_from_file()</b></dt> 
<dd>Similar to <b><i>run()</i></b><i></i> but reads the R commands from the specified file. Internally, this method converts the filename to a format compatible with R and then passes it to the R <i></i><b><i>source()</i></b><i></i> command to read the file and execute the commands.</dd> 
<dt><b>result()</b></dt> 
<dd>Get the results from the last R command.</dd> 
<dt><b>set()</b></dt> 
<dd>Set the value of an R variable (scalar or vector). Example:  <pre>  # Create an R scalar
  $R-&gt;set( 'x', 'pear' );
    </pre> <p>or</p>  <pre>  # Create an R list
  $R-&gt;set( 'y', [1, 2, 3] );
    </pre> </dd> 
<dt><b>get()</b></dt> 
<dd>Get the value of an R variable (scalar or vector). Example:  <pre>  # Retrieve an R scalar. $x is a Perl scalar.
  my $x = $R-&gt;get( 'x' );
    </pre> <p>or</p>  <pre>  # Retrieve an R list. $x is a Perl arrayref.
  my $y = $R-&gt;get( 'y' );
    </pre> </dd> 
<dt><b>start()</b></dt> 
<dd>Explicitly start R. Most times, you do not need to do that because the first execution of <b><i>run()</i></b><i></i> or <i></i><b><i>set()</i></b><i></i> will automatically call <i></i><b><i>start()</i></b><i></i>.</dd> 
<dt><b>stop()</b></dt> 
<dd>Stop a running instance of R. You need to call this method after running a shared bridge. For a simple bridge, you do not need to do this because <b><i>stop()</i></b><i></i> is automatically called when the Statistics::R object goes out of scope.</dd> 
<dt><b>restart()</b></dt> 
<dd><b><i>stop()</i></b><i></i> and <i></i><b><i>start()</i></b><i></i> R.</dd> 
<dt><b>bin()</b></dt> 
<dd>Get or set the path to the R executable. Note that the path will be available only after <b>start()</b> has been called.</dd> 
<dt><b>version()</b></dt> 
<dd>Get the version number of R.</dd> 
<dt><b>is_shared()</b></dt> 
<dd>Was R started in shared mode?</dd> 
<dt><b>is_started()</b></dt> 
<dd>Is R running?</dd> 
<dt><b>pid()</b></dt> 
<dd>Return the PID of the running R process</dd>
</dl> <h2>INSTALLATION</h2>
<p>Since <i>Statistics::R</i> relies on R to work, you need to install R first. See this page for downloads, &lt;http://www.r-project.org/&gt;. If R is in your PATH environment variable, then it should be available from a terminal and be detected automatically by <i>Statistics::R</i>. This means that you don't have to do anything on Linux systems to get <i>Statistics::R</i> working. On Windows systems, in addition to the folders described in PATH, the usual suspects will be checked for the presence of the R binary, e.g. C:\Program Files\R. If <i>Statistics::R</i> does not find where R is installed, your last recourse is to specify its full path when calling <b>new()</b>:</p>

<pre>    my $R = Statistics::R-&gt;new( bin =&gt; $fullpath );
</pre>
<p>You also need to have the following CPAN Perl modules installed:</p>
<dl> 
<dt>IPC::Run</dt> 
 
<dt>Regexp::Common</dt> 
 
<dt>Text::Balanced (&gt;= 1.97)</dt> 
 
<dt>Text::Wrap</dt> 
 
<dt>version (&gt;= 0.77)</dt> 

</dl> <h2>SEE ALSO</h2>
<ul> <li>Statistics::R::Win32</li> <li>Statistics::R::Legacy</li> <li>The R-project web site: &lt;http://www.r-project.org/&gt;</li> <li>Statistics::* modules for Perl: &lt;http://search.cpan.org/search?query=Statistics&amp;mode=module&gt;</li>
</ul> <h2>AUTHORS</h2>
<p>Florent Angly &lt;florent.angly@gmail.com&gt; (2011 rewrite)</p>
<p>Graciliano M. P. &lt;gm@virtuasites.com.br&gt; (original code)</p> <h2>MAINTAINERS</h2>
<p>Florent Angly &lt;florent.angly@gmail.com&gt;</p>
<p>Brian Cassidy &lt;bricas@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this program is no exception. If you find a bug, please report it on the CPAN Tracker of Statistics::R: &lt;http://rt.cpan.org/Dist/Display.html?Name=Statistics-R&gt;</p>
<p>Bug reports, suggestions and patches are welcome. The Statistics::R code is developed on Github (&lt;http://github.com/bricas/statistics-r&gt;) and is under Git revision control. To get the latest revision, run:</p>

<pre>   git clone git://github.com/bricas/statistics-r.git
</pre>
