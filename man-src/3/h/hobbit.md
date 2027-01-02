---
title: "Hobbit(3)"
name: "hobbit"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hobbit/"
description: "Hobbit.pm – Perl module to easily write Hobbit/Xymon tests"
---

<p>Hobbit.pm -- Perl module to easily write Hobbit/Xymon tests</p> <h2>SYNOPSIS</h2>
<pre><code> use Hobbit;
 my $bb = new Hobbit('testname');
 if (somethings_is_not_so_good) {
    $bb-&gt;color_line('yellow', 'Something is not so good');
 }
 if (somethings_is_really_bad) {
    $bb-&gt;color_line('red', 'Something is really bad');
 }
 $bb-&gt;send();</code></pre><h2>DESCRIPTION</h2>
<p>Hobbit.pm is part of the Debian package hobbit-plugins and was written to gather common tasks needed when writing tests for the Xymon monitoring system (formerly known as Hobbit).</p> <h2>EXPORTABLE HELPER FUNCTIONS</h2> <h3>@regexps = file_to_list_of_regexps($file)</h3> <h3>@globs = file_to_list_of_globs($file)</h3> <h2>INTERNAL FUNCTIONS</h2> <h3>$max_color = max_color($color1, $color)</h3>
<p>Out of two colors, returns the color with the highest severity.</p> <h2>METHODS</h2> <h3>Constructor: new Hobbit('testname');</h3> <h3>Constructor: new Hobbit({ test =&gt; 'testname', ttl =&gt; 60, ...});</h3>
<p>Creates a new Hobbit object.</p>
<p><i>Common use cases</i></p>

<pre>  my $bb = new Hobbit('sometest');
  my $bb = new Hobbit({ test      =&gt; 'testname',
                        color     =&gt; 'green',
                        hostname  =&gt; 'host.example.com',
                        text      =&gt; 'Test successful',
                        title     =&gt; 'Some Test',
                        ttl       =&gt; 60,
                        type      =&gt; 'status',
                        dont_moan =&gt; 1 });
</pre>
<p><i>Available parameters</i></p>
<dl> 
<dt>color</dt> 
<dd>The initial color of the test. (Default: &quot;clear&quot;)</dd> 
<dt>dont_moan</dt> 
<dd>Disable <b>moan()</b> and <b>croak()</b> (see below). Needed if e.g. another used Perl module throws a lot of warnings but works fine otherwise, etc.</dd> 
<dt>hostname</dt> 
<dd>The hostname for which the test should report. (Default: $ENV{CLIENTHOSTNAME} || $ENV{MACHINEDOTS} || $ENV{MACHINE} || 'unknown')</dd> 
<dt>test</dt> 
<dd>The name of the test, i.e. the name of the column on the hobbit status web pages. (Mandatory)</dd> 
<dt>text</dt> 
<dd>Text which is prepended to generated report. (Default: the empty string)</dd> 
<dt>title</dt> 
<dd>The summary of the test. (Default: &quot;$test OK&quot; respectively &quot;$test NOT ok&quot;)</dd> 
<dt>ttl</dt> 
<dd>How long the test result is valid before the test state is changed to purple by the xymon daemon if no newer test results have been received. <p>The default value is set on the xymon server and is 300 seconds by default.</p> <p>Values without unit are interpreted as minutes. Valid units are h for hours, d for days, and w for weeks. No space between value and unit allowed.</p> </dd> 
<dt>type</dt> 
<dd>Allows one to send messages of other types than &quot;status&quot;, e.g. data, notify, disable, enable, etc. <p>May not yet work with all of these types properly. Please report bugs via the Debian Bug Tracking system.</p> </dd>
</dl> <h3>Constructor: Hobbit::trends;</h3> <h3>Constructor: Hobbit::trends ('hostname');</h3>
<p>Creates a new Hobbit trends object. This is a shorthand for new Hobbit({ type = 'data', test = 'trends', hostname = $hostname, dont_moan =&gt; 1 });</p>
<p><i>Common use case</i></p>

<pre>  my $trends = Hobbit::trends;
  $trends-&gt;print (&quot;[$bb-&gt;{test},extralabel.rrd]\n&quot;);
  $trends-&gt;print (&quot;DS:lambda:GAUGE:600:U:U $value\n&quot;);
  $trends-&gt;send;
</pre> <h3>add_color('somecolor')</h3>
<p>Minutes that a sub test caused the given color state. Adjusts the overall resulting color accordingly.</p> <h3>print('some text')</h3>
<p>Adds the given text to the end of the current report without changing the current color.</p> <h3>sprintf('format', args ...)</h3>
<p>Like the <b>print()</b> method, but using <b>sprintf()</b> with format string and arguments.</p> <h3>color_print('somecolor', 'some text')</h3>
<p>Adds the given text to the end of the current report and minutes that a sub test caused the given color state. Adjusts the overall resulting color accordingly.</p> <h3>color_line('somecolor', 'some text')</h3>
<p>Adds the given text to the end of the current report and minutes that a sub test caused the given color state. Prepends that text with an accordingly colored Xymon icon and adjusts the overall resulting color accordingly.</p> <h3>graph('graphname')</h3>
<p>Adds HTML for showing a graph. Xymon itself can only show a single graph per test (others can be added to the &quot;trends&quot; column). This method works around that limitation by manually linking to the graph CGI.</p> <h3><b>send()</b></h3>
<p>Sends the report to the xymon server.</p> <h2>FUNCTIONS</h2> <h3>grep(<i>tag</i>)</h3>
<p>Run a xymongrep (bbhostgrep) query and return an array reference of hashes with keys <b>ip</b> (string), <b>hostname</b> (string), and <b>tags</b> (array reference).</p>

<pre>  my $list = Hobbit::grep('foobar');
  foreach my $host (@$list) {
    print &quot;$host-&gt;{ip} $host-&gt;{hostname}\n&quot;;
  }
</pre> <h2>INTERNAL METHODS</h2> <h3><b>moan()</b></h3>
<p>If the check issues a Perl warning, this warning is added to the report with color state &quot;yellow&quot;.</p>
<p>Set dont_moan to 1 to disable this feature.</p> <h3><b>croak()</b></h3>
<p>If the check issues a Perl error, this error is added to the report with color state &quot;red&quot;.</p>
<p>Set dont_moan to 1 to disable this feature.</p> <h2>AUTHORS AND COPYRIGHT</h2>
<pre> Copyright (C) 2008-2011  Christoph Berg &lt;myon@debian.org&gt;
 Copyright (C) 2011       Axel Beckert &lt;abe@debian.org&gt;
</pre> <h2>SEE ALSO</h2>
<p>&lt;http://www.xymon.org/&gt; <b>bb</b>(5), <b>xymon</b>(1)</p>
