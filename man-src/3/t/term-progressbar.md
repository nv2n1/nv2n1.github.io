---
title: "Term::ProgressBar(3)"
name: "term-progressbar"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-progressbar/"
description: "Term::ProgressBar – provide a progress meter on a standard terminal"
---

<p>Term::ProgressBar – provide a progress meter on a standard terminal</p> <h2>VERSION</h2>
<p>Version 2.23</p> <h2>SYNOPSIS</h2>
<pre><code>    use Term::ProgressBar;
    my $progress = Term::ProgressBar-&gt;new ({count =&gt; 10_000});
    $progress-&gt;update(5_000);</code></pre><h2>DESCRIPTION</h2>
<p>Term::ProgressBar provides a simple progress bar on the terminal, to let the user know that something is happening, roughly how much stuff has been done, and maybe an estimate at how long remains.</p>
<p>A typical use sets up the progress bar with a number of items to do, and then calls update to update the bar whenever an item is processed.</p>
<p>Often, this would involve updating the progress bar many times with no user-visible change. To avoid unnecessary work, the update method returns a value, being the update value at which the user will next see a change. By only calling update when the current value exceeds the next update value, the call overhead is reduced.</p>
<p>Remember to call the &quot;$progress-&gt;update($max_value)&quot; when the job is done to get a nice 100% done bar.</p>
<p>A progress bar by default is simple; it just goes from left-to-right, filling the bar with '=' characters. These are called <b>major</b> characters. For long-running jobs, this may be too slow, so two additional features are available: a linear completion time estimator, and/or a <b>minor</b> character: this is a character that <i>moves</i> from left-to-right on the progress bar (it does not fill it as the major character does), traversing once for each major-character added. This exponentially increases the granularity of the bar for the same width.</p> <h2>EXAMPLES</h2> <h3>A really simple use</h3>
<pre>    #!/usr/bin/perl
    use Term::ProgressBar 2.00;
    use constant MAX =&gt; 100_000;
    my $progress = Term::ProgressBar-&gt;new(MAX);
    for (0..MAX) {
        my $is_power = 0;
        for (my $i = 0; 2**$i &lt;= $_; $i++) {
            $is_power = 1 if 2**$i == $_;
        }
        if ($is_power) {
            $progress-&gt;update($_);
        }
    }
</pre>
<p>see eg/simle_use.pl</p>
<p>Here is a simple example. The process considers all the numbers between 0 and MAX, and updates the progress bar whenever it finds one. Note that the progress bar update will be very erratic. See below for a smoother example. Note also that the progress bar will never complete; see below to solve this.</p>
<p>The complete text of this example is in <i>examples/powers</i> in the distribution set (it is not installed as part of the module).</p> <h3>A smoother bar update</h3>
<pre>    my $progress = Term::ProgressBar-&gt;new($max);
    for (0..$max) {
        my $is_power = 0;
        for (my $i = 0; 2**$i &lt;= $_; $i++) {
            $is_power = 1 if 2**$i == $_;
        }
        $progress-&gt;update($_)
    }
</pre>
<p>See eg/smooth_bar.pl</p>
<p>This example calls update for each value considered. This will result in a much smoother progress update, but more program time is spent updating the bar than doing the &quot;real&quot; work. See below to remedy this. This example does <i>not</i> call &quot;$progress-&gt;update($max);&quot; at the end, since it is unnecessary, and ProgressBar will throw an exception at an attempt to update a finished bar.</p>
<p>The complete text of this example is in <i>examples/powers2</i> in the distribution set (it is not installed as part of the module.</p> <h3>A (much) more efficient update</h3>
<pre>    my $progress = Term::ProgressBar-&gt;new({name =&gt; 'Powers', count =&gt; $max, remove =&gt; 1});
    $progress-&gt;minor(0);
    my $next_update = 0;
    for (0..$max) {
        my $is_power = 0;
        for (my $i = 0; 2**$i &lt;= $_; $i++) {
            $is_power = 1 if 2**$i == $_;
        }
        $next_update = $progress-&gt;update($_) if $_ &gt;= $next_update;
    }
    $progress-&gt;update($max) if $max &gt;= $next_update;
</pre>
<p>This example does two things to improve efficiency: firstly, it uses the value returned by update to only call it again when needed; secondly, it switches off the use of minor characters to update a lot less frequently (&quot;$progress-&gt;minor(0);&quot;. The use of the return value of update means that the call of &quot;$progress-&gt;update($max);&quot; at the end is required to ensure that the bar ends on 100%, which gives the user a nice feeling.</p>
<p>This example also sets the name of the progress bar.</p>
<p>This example also demonstrates the use of the 'remove' flag, which removes the progress bar from the terminal when done.</p>
<p>The complete text of this example is in <i>examples/powers3</i> in the distribution set (it is not installed as part of the module.</p> <h3>When the maximum number of items is sometimes unknown</h3>
<p>Sometimes you may wish to use the progress bar when the number of items may or may not be known. One common example is when you write a script that can take input piped from the output of another command, and then pipe the output to yet another command. eg:</p>

<pre>  some_command --arg value | my_script.pl | some_other_command
</pre>
<p>Or ...</p>

<pre>  my_script.pl input_file output_file
</pre>
<p>This example shows how you can iterate over a file specified on the command line with the progress bar. Since the input file may be read from STDIN, the number of lines may not be known. Term::ProgressBar handles this by just taking '-1' as the count value and with no further changes to the code. By calling update with the same count value, you ensure the progress bar is removed afterwards.</p>

<pre>    my $input_file = shift;
    my $output_file = shift;
    my $in_fh = \*STDIN;
    my $out_fh = \*STDOUT;
    my $message_fh = \*STDERR;
    my $num_lines = -1;
    if (defined($input_file) and $input_file ne '-') {
        open($in_fh, $input_file) or die &quot;Couldn't open file, '$input_file': $!&quot;;
        my $wc_output = `wc -l $input_file`;
        chomp($wc_output);
        $wc_output =~ /^\s*(\d+)(\D.*)?/ or die &quot;Couldn't parse wc output: $wc_output&quot;;
        $num_lines = $1;
    }
    if(defined($output_file)) {
        !-f $output_file or die &quot;Specified output file, '$output_file', already exists&quot;;
        open($out_fh, '&gt;', $output_file) or die &quot;Couldn't open output file, '$output_file': $!&quot;;
    }
    my $progress = Term::ProgressBar-&gt;new({
        name   =&gt; 'file processor',
        count  =&gt; $num_lines,
        remove =&gt; 1,
        fh     =&gt; $message_fh,
    });
    while (my $line = &lt;$in_fh&gt;) {
        chomp($line);
        print $out_fh &quot;I found a line: $line\n&quot;;
        $progress-&gt;message(&quot;Found 10000!&quot;) if($line =~ /10000/);
        $progress-&gt;update();
    }
    $progress-&gt;update($num_lines);
    print $message_fh &quot;Finished\n&quot;;
</pre>
<p>When the file is defined explicitly, the progress bar displays the linewise progress through the file. Since the progress bar by default prints output to stderr, your scripts output to STDOUT will not be affected.</p> <h3>Using Completion Time Estimation</h3>
<pre>    my $progress = Term::ProgressBar-&gt;new({
        name  =&gt; 'Powers',
        count =&gt; $max,
        ETA   =&gt; 'linear',
    });
    $progress-&gt;max_update_rate(1);
    my $next_update = 0;
    for (0..$max) {
        my $is_power = 0;
        for (my $i = 0; 2**$i &lt;= $_; $i++) {
        if ( 2**$i == $_ ) {
            $is_power = 1;
            $progress-&gt;message(sprintf &quot;Found %8d to be 2 ** %2d&quot;, $_, $i);
        }
    }
    $next_update = $progress-&gt;update($_)
      if $_ &gt; $next_update;
  }
  $progress-&gt;update($max)
      if $max &gt;= $next_update;
</pre>
<p>This example uses the ETA option to switch on completion estimation. Also, the update return is tuned to try to update the bar approximately once per second, with the max_update_rate call. See the documentation for the new method for details of the format(s) used.</p>
<p>This example also provides an example of the use of the message function to output messages to the same filehandle whilst keeping the progress bar intact</p>
<p>The complete text of this example is in <i>examples/powers5</i> in the distribution set (it is not installed as part of the module.</p> <h2>INSTANCE CONSTRUCTION</h2> <h3>new</h3>
<p>Create &amp; return a new Term::ProgressBar instance.</p>
<dl> 
<dt>ARGUMENTS</dt> 
<dd>If one argument is provided, and it is a hashref, then the hash is treated as a set of key/value pairs, with the following keys; otherwise, it is treated as a number, being equivalent to the &quot;count&quot; key.</dd>
</dl> <dl> 
<dt>count</dt> 
<dd>The item count. The progress is marked at 100% when update <i>count</i> is invoked, and proportionally until then. <p>If you specify a count less than zero, just the name (if specified) will be displayed and (if the remove flag is set) removed when the progress bar is updated with a number lower than zero. This allows you to use the progress bar when the count is sometimes known and sometimes not without making multiple changes throughout your code.</p> </dd> 
<dt>name</dt> 
<dd>A name to prefix the progress bar with.</dd> 
<dt>fh</dt> 
<dd>The filehandle to output to. Defaults to stderr. Do not try to use *foo{THING} syntax if you want Term capabilities; it does not work. Pass in a globref instead.</dd> 
<dt>term_width</dt> 
<dd>Sometimes we can't correctly determine the terminal width. You can use this parameter to force a term width of a particular size. Use a positive integer, please :)</dd> 
<dt>silent</dt> 
<dd>If passed a true value, Term::ProgressBar will do nothing at all. Useful in scripts where the progress bar is optional (or just plain doesn't work due to issues with modules it relies on). <p>Instead, tell the constructor you want it to be silent and you don't need to change the rest of your program:</p>  <pre>    my $progress = Term::ProgressBar-&gt;new( { count =&gt; $count, silent =&gt; $silent } );
    # later
    $progress-&gt;update; # does nothing
    </pre> </dd> 
<dt>ETA</dt> 
<dd>A total time estimation to use. If enabled, a time finished estimation is printed on the RHS (once sufficient updates have been performed to make such an estimation feasible). Naturally, this is an <i>estimate</i>; no guarantees are made. The format of the estimate <p>Note that the format is intended to be as compact as possible while giving over the relevant information. Depending upon the time remaining, the format is selected to provide some resolution whilst remaining compact. Since the time remaining decreases, the format typically changes over time.</p> <p>As the ETA approaches, the format will state minutes &amp; seconds left. This is identifiable by the word 'Left' at the RHS of the line. If the ETA is further away, then an estimate time of completion (rather than time left) is given, and is identifiable by 'ETA' at the LHS of the ETA box (on the right of the progress bar). A time or date may be presented; these are of the form of a 24 hour clock, e.g. '13:33', a time plus days (e.g., ' 7PM+3' for around in over 3 days time) or a day/date, e.g. ' 1Jan' or '27Feb'.</p> <p>If ETA is switched on, the return value of update is also affected: the idea here is that if the progress bar seems to be moving quicker than the eye would normally care for (and thus a great deal of time is spent doing progress updates rather than &quot;real&quot; work), the next value is increased to slow it. The maximum rate aimed for is tunable via the max_update_rate component.</p> <p>The available values for this are:</p> </dd>
</dl> <dl> 
<dt>undef</dt> 
<dd>Do not do estimation. The default.</dd> 
<dt>linear</dt> 
<dd>Perform linear estimation. This is simply that the amount of time between the creation of the progress bar and now is divided by the current amount done, and completion estimated linearly.</dd>
</dl>  
<dl> 
<dt>EXAMPLES</dt> 
<dd> <pre>  my $progress = Term::ProgressBar-&gt;new(100); # count from 1 to 100
  my $progress = Term::ProgressBar-&gt;new({ count =&gt; 100 }); # same
  # Count to 200 thingies, outputting to stdout instead of stderr,
  # prefix bar with 'thingy'
  my $progress = Term::ProgressBar-&gt;new({ count =&gt; 200,
                                          fh    =&gt; \*STDOUT,
                                          name  =&gt; 'thingy' });
    </pre> </dd>
</dl> <h2>INSTANCE COMPONENTS</h2> <h3>Scalar Components.</h3>
<p>See &quot;get_set&quot; in Class::MethodMaker for usage.</p>
<dl> 
<dt>target</dt> 
<dd>The final target. Updates are measured in terms of this. Changes will have no effect until the next update, but the next update value should be relative to the new target. So  <pre>  $p = Term::ProgressBar({count =&gt; 20});
  # Halfway
  $p-&gt;update(10);
  # Double scale
  $p-&gt;target(40)
  $p-&gt;update(21);
    </pre> <p>will cause the progress bar to update to 52.5%</p> </dd> 
<dt>max_update_rate</dt> 
<dd>This value is taken as being the maximum speed between updates to aim for. <b>It is only meaningful if ETA is switched on.</b> It defaults to 0.5, being the number of seconds between updates.</dd>
</dl> <h3>Boolean Components</h3>
<p>See &quot;get_set&quot; in Class::MethodMaker for usage.</p>
<dl> 
<dt>minor</dt> 
<dd>Default: set. If unset, no minor scale will be calculated or updated. <p>Minor characters are used on the progress bar to give the user the idea of progress even when there are so many more tasks than the terminal is wide that the granularity would be too great. By default, Term::ProgressBar makes a guess as to when minor characters would be valuable. However, it may not always guess right, so this method may be called to force it one way or the other. Of course, the efficiency saving is minimal unless the client is utilizing the return value of update.</p> <p>See <i>examples/powers4</i> and <i>examples/powers3</i> to see minor characters in action, and not in action, respectively.</p> </dd>
</dl> <h3>Configuration</h3>
<dl> 
<dt>lbrack</dt> 
<dd>Left bracket ( defaults to [ )  <pre> $progress-&gt;lbrack('&lt;');
    </pre> </dd> 
<dt>rbrack</dt> 
<dd>Right bracket ( defaults to ] )  <pre> $progress-&gt;rbrack('&gt;');
    </pre> </dd>
</dl> <h2>INSTANCE HIGHER-LEVEL PROCEDURES</h2> <h3>update</h3>
<p>Update the progress bar.</p>
<dl> 
<dt>ARGUMENTS</dt> 

</dl> <dl> 
<dt>so_far</dt> 
<dd>Current progress point, in whatever units were passed to &quot;new&quot;. <p>If not defined, assumed to be 1+ whatever was the value last time &quot;update&quot; was called (starting at 0).</p> </dd>
</dl> 
<dl> 
<dt>RETURNS</dt> 

</dl> <dl> 
<dt>next_call</dt> 
<dd>The next value of so_far at which to call &quot;update&quot;.</dd>
</dl>  <h3>message</h3>
<p>Output a message. This is very much like print, but we try not to disturb the terminal.</p>
<dl> 
<dt>ARGUMENTS</dt> 

</dl> <dl> 
<dt>string</dt> 
<dd>The message to output.</dd>
</dl>  <h2>REPORTING BUGS</h2>
<p>via RT: &lt;https://rt.cpan.org/Dist/Display.html?Name=Term-ProgressBar&gt;</p> <h2>COMPATIBILITY</h2>
<p>If exactly two arguments are provided, then new operates in v1 compatibility mode: the arguments are considered to be name, and item count. Various other defaults are set to emulate version one (e.g., the major output character is '#', the bar width is set to 50 characters and the output filehandle is not treated as a terminal). This mode is deprecated.</p> <h2>AUTHOR</h2>
<p>Martyn J. Pearce fluffy@cpan.org</p>
<p>Significant contributions from Ed Avis, amongst others.</p> <h2>MAINTAINER</h2>
<p>Gabor Szabo &lt;http://szabgab.com/&gt; &lt;http://perlmaven.com/&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2001, 2002, 2003, 2004, 2005 Martyn J. Pearce. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
