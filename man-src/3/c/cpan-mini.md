---
title: "CPAN::Mini(3)"
name: "cpan-mini"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-mini/"
description: "CPAN::Mini – create a minimal mirror of CPAN"
---

<p>CPAN::Mini – create a minimal mirror of CPAN</p> <h2>VERSION</h2>
<p>version 1.111017</p> <h2>SYNOPSIS</h2>
<pre><code>(If you're not going to do something weird, you probably want to look at the minicpan command, instead.)
  use CPAN::Mini;
  CPAN::Mini-&gt;update_mirror(
    remote =&gt; "http://cpan.mirrors.comintern.su",
    local  =&gt; "/usr/share/mirrors/cpan",
    log_level =&gt; 'debug',
  );</code></pre><h2>DESCRIPTION</h2>
<p>CPAN::Mini provides a simple mechanism to build and update a minimal mirror of the CPAN on your local disk. It contains only those files needed to install the newest version of every distribution. Those files are:</p>
<ul> <li>01mailrc.txt.gz</li> <li>02packages.details.txt.gz</li> <li>03modlist.data.gz</li> <li>the last non-developer release of every dist for every author</li>
</ul> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>update_mirror</h3>
<pre>  CPAN::Mini-&gt;update_mirror(
    remote =&gt; &quot;http://cpan.mirrors.comintern.su&quot;,
    local  =&gt; &quot;/usr/share/mirrors/cpan&quot;,
    force  =&gt; 0,
    log_level =&gt; 'debug',
  );
</pre>
<p>This is the only method that need be called from outside this module. It will update the local mirror with the files from the remote mirror.</p>
<p>If called as a class method, &quot;update_mirror&quot; creates an ephemeral CPAN::Mini object on which other methods are called. That object is used to store mirror location and state.</p>
<p>This method returns the number of files updated.</p>
<p>The following options are recognized:</p>
<ul> <li>&quot;local&quot; <p>This is the local file path where the mirror will be written or updated.</p> </li> <li>&quot;remote&quot; <p>This is the URL of the CPAN mirror from which to work. A reasonable default will be picked by default. A list of CPAN mirrors can be found at &lt;http://www.cpan.org/SITES.html&gt;</p> </li> <li>&quot;dirmode&quot; <p>Generally an octal number, this option sets the permissions of created directories. It defaults to 0711.</p> </li> <li>&quot;exact_mirror&quot; <p>If true, the &quot;file_allowed&quot; method will allow all extra files to be mirrored.</p> </li> <li>&quot;ignore_source_control&quot; <p>If true, CPAN::Mini will not try to remove source control files during cleanup. See &quot;clean_unmirrored&quot; for details.</p> </li> <li>&quot;force&quot; <p>If true, this option will cause CPAN::Mini to read the entire module list and update anything out of date, even if the module list itself wasn't out of date on this run.</p> </li> <li>&quot;skip_perl&quot; <p>If true, CPAN::Mini will skip the major language distributions: perl, parrot, and ponie. It will also skip embperl, sybperl, bioperl, and kurila.</p> </li> <li>&quot;log_level&quot; <p>This defines the minimum level of message to log: debug, info, warn, or fatal</p> </li> <li>&quot;errors&quot; <p>If true, CPAN::Mini will warn with status messages on errors. (default: true)</p> </li> <li>&quot;path_filters&quot; <p>This options provides a set of rules for filtering paths. If a distribution matches one of the rules in &quot;path_filters&quot;, it will not be mirrored. A regex rule is matched if the path matches the regex; a code rule is matched if the code returns 1 when the path is passed to it. For example, the following setting would skip all distributions from RJBS and SUNGO:</p>  <pre> path_filters =&gt; [
   qr/RJBS/,
   sub { $_[0] =~ /SUNGO/ }
 ]
    </pre> </li> <li>&quot;module_filters&quot; <p>This option provides a set of rules for filtering modules. It behaves like path_filters, but acts only on module names. (Since most modules are in distributions with more than one module, this setting will probably be less useful than &quot;path_filters&quot;.) For example, this setting will skip any distribution containing only modules with the word &quot;Acme&quot; in them:</p>  <pre> module_filters =&gt; [ qr/Acme/i ]
    </pre> </li> <li>&quot;also_mirror&quot; <p>This option should be an arrayref of extra files in the remote CPAN to mirror locally.</p> </li> <li>&quot;skip_cleanup&quot; <p>If this option is true, CPAN::Mini will not try delete unmirrored files when it has finished mirroring</p> </li> <li>&quot;offline&quot; <p>If offline, CPAN::Mini will not attempt to contact remote resources.</p> </li> <li>&quot;no_conn_cache&quot; <p>If true, no connection cache will be established. This is mostly useful as a workaround for connection cache failures.</p> </li>
</ul> <h3>new</h3>
<pre>  my $minicpan = CPAN::Mini-&gt;new;
</pre>
<p>This method constructs a new CPAN::Mini object. Its parameters are described above, under &quot;update_mirror&quot;.</p> <h3>mirror_indices</h3>
<pre>  $minicpan-&gt;mirror_indices;
</pre>
<p>This method updates the index files from the CPAN.</p> <h3>mirror_file</h3>
<pre>  $minicpan-&gt;mirror_file($path, $skip_if_present)
</pre>
<p>This method will mirror the given file from the remote to the local mirror, overwriting any existing file unless $skip_if_present is true.</p> <h3>file_allowed</h3>
<pre>  next unless $minicpan-&gt;file_allowed($filename);
</pre>
<p>This method returns true if the given file is allowed to exist in the local mirror, even if it isn't one of the required mirror files.</p>
<p>By default, only dot-files are allowed. If the &quot;exact_mirror&quot; option is true, all files are allowed.</p> <h3>clean_unmirrored</h3>
<pre>  $minicpan-&gt;clean_unmirrored;
</pre>
<p>This method looks through the local mirror's files. If it finds a file that neither belongs in the mirror nor is allowed (see the &quot;file_allowed&quot; method), &quot;clean_file&quot; is called on the file.</p>
<p>If you set &quot;ignore_source_control&quot; to a true value, then this doesn't clean up files that belong to source control systems. Currently this ignores:</p>

<pre>        .cvs .cvsignore
        .svn .svnignore
        .git .gitignore
</pre>
<p>Send patches for other source control files that you would like to have added.</p> <h3>clean_file</h3>
<pre>  $minicpan-&gt;clean_file($filename);
</pre>
<p>This method, called by &quot;clean_unmirrored&quot;, deletes the named file. It returns true if the file is successfully unlinked. Otherwise, it returns false.</p> <h3>log_warn</h3> <h3>log</h3> <h3>log_debug</h3>
<pre>  $minicpan-&gt;log($message);
</pre>
<p>This will log (print) the given message unless the log level is too low.</p>
<p>&quot;log&quot;, which logs at the <i>info</i> level, may also be called as &quot;trace&quot; for backward compatibility reasons.</p> <h3>read_config</h3>
<pre>  my %config = CPAN::Mini-&gt;read_config(\%options);
</pre>
<p>This routine returns a set of arguments that can be passed to CPAN::Mini's &quot;new&quot; or &quot;update_mirror&quot; methods. It will look for a file called <i>.minicpanrc</i> in the user's home directory as determined by File::HomeDir.</p> <h3>config_file</h3>
<pre>  my $config_file = CPAN::Mini-&gt;config_file( { options } );
</pre>
<p>This routine returns the config file name. It first looks at for the &quot;config_file&quot; setting, then the &quot;CPAN_MINI_CONFIG&quot; environment variable, then the default <i>~/.minicpanrc</i>, and finally the <i>CPAN/Mini/minicpan.conf</i>. It uses the first defined value it finds. If the filename it selects does not exist, it returns false.</p>
<p>OPTIONS is an optional hash reference of the &quot;CPAN::Mini&quot; config hash.</p> <h3>remote_from</h3>
<pre>  my $remote = CPAN::Mini-&gt;remote_from( $remote_from, $orig_remote, $quiet );
</pre>
<p>This routine take an string argument and turn it into a method call to handle to retrieve the a cpan mirror url from a source. Currently supported methods:</p>

<pre>    cpan     - fetch the first mirror from your CPAN.pm config
    cpanplus - fetch the first mirror from your CPANPLUS.pm config
</pre> <h3>remote_from_cpan</h3>
<pre>  my $remote = CPAN::Mini-&gt;remote_from_cpan;
</pre>
<p>This routine loads your CPAN.pm config and returns the first mirror in mirror list. You can set this as your default by setting remote_from:cpan in your <i>.minicpanrc</i> file.</p> <h3>remote_from_cpanplus</h3>
<pre>  my $remote = CPAN::Mini-&gt;remote_from_cpanplus;
</pre>
<p>This routine loads your CPANPLUS.pm config and returns the first mirror in mirror list. You can set this as your default by setting remote_from:cpanplus in your <i>.minicpanrc</i> file.</p> <h2>SEE ALSO</h2>
<p>Randal Schwartz's original article on minicpan, here:</p>

<pre>        http://www.stonehenge.com/merlyn/LinuxMag/col42.html
</pre>
<p>CPANPLUS::Backend, which provides the &quot;local_mirror&quot; method, which performs the same task as this module.</p> <h2>THANKS</h2>
<p>Thanks to David Dyck for letting me know about my stupid documentation errors.</p>
<p>Thanks to Roy Fulbright for finding an obnoxious bug on Win32.</p>
<p>Thanks to Shawn Sorichetti for fixing a stupid octal-number-as-string bug.</p>
<p>Thanks to sungo for implementing the filters, so I can finally stop mirroring bioperl, and Robert Rothenberg for suggesting adding coderef rules.</p>
<p>Thanks to Adam Kennedy for noticing and complaining about a lot of stupid little design decisions.</p>
<p>Thanks to Michael Schwern and Jason Kohles, for pointing out missing documentation.</p>
<p>Thanks to David Golden for some important bugfixes and refactoring.</p> <h2>AUTHORS</h2>
<ul> <li>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</li> <li>Randal Schwartz &lt;merlyn@stonehenge.com&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Brian Wightman &lt;MidLifeXis@wightmanfam.org&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Fabrice Gabolde &lt;fgabolde@weborama.com&gt;</li> <li>Gabor Szabo &lt;gabor@szabgab.com&gt;</li> <li>Jeff Bisbee &lt;jbisbee@cpan.org&gt;</li> <li>Jeffrey Thalhammer &lt;jeff@imaginative-software.com&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Stephen Thirlwall &lt;sdt@dr.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
