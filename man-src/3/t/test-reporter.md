---
title: "Test::Reporter(3)"
name: "test-reporter"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-reporter/"
description: "Test::Reporter – sends test results to cpan-testers@perl.org"
---

<p>Test::Reporter – sends test results to cpan-testers@perl.org</p> <h2>VERSION</h2>
<p>version 1.62</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::Reporter;
  my $reporter = Test::Reporter-&gt;new(
      transport =&gt; 'File',
      transport_args =&gt; [ '/tmp' ],
  );
  $reporter-&gt;grade('pass');
  $reporter-&gt;distribution('Mail-Freshmeat-1.20');
  $reporter-&gt;send() || die $reporter-&gt;errstr();
  # or
  my $reporter = Test::Reporter-&gt;new(
      transport =&gt; 'File',
      transport_args =&gt; [ '/tmp' ],
  );
  $reporter-&gt;grade('fail');
  $reporter-&gt;distribution('Mail-Freshmeat-1.20');
  $reporter-&gt;comments('output of a failed make test goes here...');
  $reporter-&gt;edit_comments(); # if you want to edit comments in an editor
  $reporter-&gt;send() || die $reporter-&gt;errstr();
  # or
  my $reporter = Test::Reporter-&gt;new(
      transport =&gt; 'File',
      transport_args =&gt; [ '/tmp' ],
      grade =&gt; 'fail',
      distribution =&gt; 'Mail-Freshmeat-1.20',
      from =&gt; 'whoever@wherever.net (Whoever Wherever)',
      comments =&gt; 'output of a failed make test goes here...',
      via =&gt; 'CPANPLUS X.Y.Z',
  );
  $reporter-&gt;send() || die $reporter-&gt;errstr();</code></pre><h2>DESCRIPTION</h2>
<p>Test::Reporter reports the test results of any given distribution to the CPAN Testers project. Test::Reporter has wide support for various perl5's and platforms.</p>
<p>CPAN Testers no longer receives test reports by email, but reports still resemble an email message. This module has numerous legacy &quot;features&quot; left over from the days of email transport.</p> <h3>Transport mechanism</h3>
<p>The choice of transport is set with the &quot;transport&quot; argument. CPAN Testers should usually install Test::Reporter::Transport::Metabase and use 'Metabase' as the &quot;transport&quot;. See that module for necessary transport arguments. Advanced testers may wish to test on a machine different from the one used to send reports. Consult the CPAN Testers Wiki &lt;http://wiki.cpantesters.org/&gt; for examples using other transport classes.</p>
<p>The legacy email-based transports have been split out into a separate Test::Reporter::Transport::Legacy distribution and methods solely related to email have been deprecated.</p> <h2>ATTRIBUTES</h2> <h3>Required attributes</h3>
<ul> <li><b>distribution</b> <p>Gets or sets the name of the distribution you're working on, for example Foo-Bar-0.01. There are no restrictions on what can be put here.</p> </li> <li><b>from</b> <p>Gets or sets the e-mail address of the individual submitting the test report, i.e. &quot;John Doe &lt;jdoe@example.com&gt;&quot;.</p> </li> <li><b>grade</b> <p>Gets or sets the success or failure of the distributions's 'make test' result. This must be one of:</p>  <pre>  grade     meaning
  -----     -------
  pass      all tests passed
  fail      one or more tests failed
  na        distribution will not work on this platform
  unknown   tests did not exist or could not be run
    </pre> </li>
</ul> <h3>Transport attributes</h3>
<ul> <li><b>transport</b> <p>Gets or sets the transport type. The transport type argument is refers to a 'Test::Reporter::Transport' subclass. The default is 'Null', which uses the Test::Reporter::Transport::Null class and does nothing when &quot;send&quot; is called.</p> <p>You can add additional arguments after the transport selection. These will be passed to the constructor of the lower-level transport. See &quot;transport_args&quot;.</p>  <pre> $reporter-&gt;transport(
     'File', '/tmp'
 );
    </pre> <p>This is not designed to be an extensible platform upon which to build transport plugins. That functionality is planned for the next-generation release of Test::Reporter, which will reside in the CPAN::Testers namespace.</p> </li> <li><b>transport_args</b> <p>Optional. Gets or sets transport arguments that will used in the constructor for the selected transport, as appropriate.</p> </li>
</ul> <h3>Optional attributes</h3>
<ul> <li><b>comments</b> <p>Gets or sets the comments on the test report. This is most commonly used for distributions that did not pass a 'make test'.</p> </li> <li><b>debug</b> <p>Gets or sets the value that will turn debugging on or off. Debug messages are sent to STDERR. 1 for on, 0 for off. Debugging generates very verbose output and is useful mainly for finding bugs in Test::Reporter itself.</p> </li> <li><b>dir</b> <p>Defaults to the current working directory. This method specifies the directory that <b>write()</b> writes test report files to.</p> </li> <li><b>timeout</b> <p>Gets or sets the timeout value for the submission of test reports. Default is 120 seconds.</p> </li> <li><b>via</b> <p>Gets or sets the value that will be appended to X-Reported-Via, generally this is useful for distributions that use Test::Reporter to report test results. This would be something like &quot;CPANPLUS 0.036&quot;.</p> </li>
</ul> <h3>Deprecated attributes</h3>
<p>CPAN Testers no longer uses email for submitting reports. These attributes are deprecated.</p>
<ul> <li><b>address</b></li> <li><b>mail_send_args</b></li> <li><b>mx</b></li>
</ul> <h2>METHODS</h2>
<ul> <li><b>new</b> <p>This constructor returns a Test::Reporter object.</p> </li> <li><b>perl_version</b> <p>Returns a hashref containing _archname, _osvers, and _myconfig based upon the perl that you are using. Alternatively, you may supply a different perl (path to the binary) as an argument, in which case the supplied perl will be used as the basis of the above data. Make sure you protect it from the shell in case there are spaces in the path:</p>  <pre>  $reporter-&gt;perl_version(qq{&quot;$^X&quot;});
    </pre> </li> <li><b>subject</b> <p>Returns the subject line of a report, i.e. &quot;PASS Mail-Freshmeat-1.20 Darwin 6.0&quot;. 'grade' and 'distribution' must first be specified before calling this method.</p> </li> <li><b>report</b> <p>Returns the actual content of a report, i.e. &quot;This distribution has been tested as part of the cpan-testers...&quot;. 'comments' must first be specified before calling this method, if you have comments to make and expect them to be included in the report.</p> </li> <li><b>send</b> <p>Sends the test report to cpan-testers@perl.org via the defined &quot;transport&quot; mechanism. You must check <b>errstr()</b> on a <b>send()</b> in order to be guaranteed delivery.</p> </li> <li><b>edit_comments</b> <p>Allows one to interactively edit the comments within a text editor. <b>comments()</b> doesn't have to be first specified, but it will work properly if it was. Accepts an optional hash of arguments:</p> </li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>suffix</b> <p>Optional. Allows one to specify the suffix (&quot;extension&quot;) of the temp file used by <b>edit_comments</b>. Defaults to '.txt'.</p> </dd>
</dl> 
<ul> <li><b>errstr</b> <p>Returns an error message describing why something failed. You must check <b>errstr()</b> on a <b>send()</b> in order to be guaranteed delivery.</p> </li> <li><b>write and read</b> <p>These methods are used in situations where you wish to save reports locally rather than transmitting them to CPAN Testers immediately. You use <b>write()</b> on the machine that you are testing from, transfer the written test reports from the testing machine to the sending machine, and use <b>read()</b> on the machine that you actually want to submit the reports from. <b>write()</b> will write a file in an internal format that contains 'From', 'Subject', and the content of the report. The filename will be represented as: grade.distribution.archname.osvers.seconds_since_epoch.pid.rpt. <b>write()</b> uses the value of <b>dir()</b> if it was specified, else the cwd.</p> <p>On the machine you are testing from:</p>  <pre>  my $reporter = Test::Reporter-&gt;new
  (
    grade =&gt; 'pass',
    distribution =&gt; 'Test-Reporter-1.16',
  )-&gt;write();
    </pre> <p>On the machine you are submitting from:</p>  <pre>  # wrap in an opendir if you've a lot to submit
  my $reporter;
  $reporter = Test::Reporter-&gt;new()-&gt;read(
    'pass.Test-Reporter-1.16.i686-linux.2.2.16.1046685296.14961.rpt'
  )-&gt;send() || die $reporter-&gt;errstr();
    </pre> <p><b>write()</b> also accepts an optional filehandle argument:</p>  <pre>  my $fh; open $fh, '&gt;-';  # create a STDOUT filehandle object
  $reporter-&gt;write($fh);   # prints the report to STDOUT
    </pre> </li>
</ul> <h3>Deprecated methods</h3>
<dl> 
<dt>•</dt> 
<dd><b>message_id</b></dd>
</dl> <h2>CAVEATS</h2>
<p>If you experience a long delay sending reports with Test::Reporter, you may be experiencing a wait as Test::Reporter attempts to determine your email address. Always use the &quot;from&quot; parameter to set your email address explicitly.</p> <h2>SEE ALSO</h2>
<p>For more about CPAN Testers:</p>
<ul> <li>CPAN Testers reports &lt;http://www.cpantesters.org/&gt;</li> <li>CPAN Testers wiki &lt;http://wiki.cpantesters.org/&gt;</li>
</ul> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/cpan-testers/Test-Reporter/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/cpan-testers/Test-Reporter&gt;</p>

<pre>  git clone https://github.com/cpan-testers/Test-Reporter.git
</pre> <h2>AUTHORS</h2>
<ul> <li>Adam J. Foxson &lt;afoxson@pobox.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Kirrily &quot;Skud&quot; Robert &lt;skud@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Richard Soderberg &lt;rsod@cpan.org&gt;</li> <li>Kurt Starsinic &lt;Kurt.Starsinic@isinet.com&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Andreas Koenig &lt;andk@cpan.org&gt;</li> <li>Ed J &lt;mohawk2@users.noreply.github.com&gt;</li> <li>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</li> <li>Vincent Pit &lt;perl@profvince.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Authors and Contributors.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
