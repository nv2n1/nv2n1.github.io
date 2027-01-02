---
title: "CPAN::Uploader(3)"
name: "cpan-uploader"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-uploader/"
description: "CPAN::Uploader – upload things to the CPAN"
---

<p>CPAN::Uploader – upload things to the CPAN</p> <h2>VERSION</h2>
<p>version 0.103019</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>upload_file</h3>
<pre>  CPAN::Uploader-&gt;upload_file($file, \%arg);
  $uploader-&gt;upload_file($file);
</pre>
<p>Valid arguments are:</p>

<pre>  user        - (required) your CPAN / PAUSE id
  password    - (required) your CPAN / PAUSE password
  subdir      - the directory (under your home directory) to upload to
  http_proxy  - uri of the http proxy to use
  upload_uri  - uri of the upload handler; usually the default (PAUSE) is right
  debug       - if set to true, spew lots more debugging output
  retries     - number of retries to perform on upload failure (5xx response)
  retry_delay - number of seconds to wait between retries
</pre>
<p>This method attempts to actually upload the named file to the CPAN. It will raise an exception on error. &quot;upload_uri&quot; can also be set through the ENV variable &quot;CPAN_UPLOADER_UPLOAD_URI&quot;.</p> <h3>new</h3>
<pre>  my $uploader = CPAN::Uploader-&gt;new(\%arg);
</pre>
<p>This method returns a new uploader. You probably don't need to worry about this method.</p>
<p>Valid arguments are the same as those to &quot;upload_file&quot;.</p> <h3>read_config_file</h3>
<pre>  my $config = CPAN::Uploader-&gt;read_config_file( $filename );
</pre>
<p>This reads the config file and returns a hashref of its contents that can be used as configuration for CPAN::Uploader.</p>
<p>If no filename is given, it looks for <i>.pause</i> in the user's home directory (from the env var &quot;HOME&quot;, or the current directory if &quot;HOME&quot; isn't set).</p>
<p>See &quot;CONFIGURATION&quot; in cpan-upload for the config format.</p> <h3>log</h3>
<pre>  $uploader-&gt;log($message);
</pre>
<p>This method logs the given string. The default behavior is to print it to the screen. The message should not end in a newline, as one will be added as needed.</p> <h3>log_debug</h3>
<p>This method behaves like &quot;log&quot;, but only logs the message if the CPAN::Uploader is in debug mode.</p> <h2>ORIGIN</h2>
<p>This code is mostly derived from &quot;cpan-upload-http&quot; by Brad Fitzpatrick, which in turn was based on &quot;cpan-upload&quot; by Neil Bowers. I (<i>rjbs</i>) didn't want to have to use a &quot;system&quot; call to run either of those, so I refactored the code into this module.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Barbie &lt;barbie@missbarbell.co.uk&gt;</li> <li>Christian Walde &lt;walde.christian@googlemail.com&gt;</li> <li>David Caldwell &lt;david@porkrind.org&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>fREW Schmidt &lt;frioux@gmail.com&gt;</li> <li>Gabor Szabo &lt;szabgab@gmail.com&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Kent Fredric &lt;kentfredric@gmail.com&gt;</li> <li>Marcus Ramberg &lt;marcus.ramberg@gmail.com&gt;</li> <li>Mark Fowler &lt;mark@twoshortplanks.com&gt;</li> <li>Mike Doherty &lt;doherty@cs.dal.ca&gt;</li> <li>perlancar &lt;perlancar@gmail.com&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Shlomi Fish &lt;shlomif@shlomifish.org&gt;</li> <li>Steven Haryanto (on Asus Zenbook) &lt;stevenharyanto@gmail.com&gt;</li> <li>sungo &lt;sungo@sungo.us&gt;</li> <li>Thibault DUPONCHELLE &lt;thibault.duponchelle@amadeus.com&gt;</li> <li>Torsten Raudssus &lt;github@raudssus.de&gt;</li> <li>Vincent Pit &lt;perl@profvince.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
