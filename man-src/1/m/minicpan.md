---
title: "minicpan(1)"
name: "minicpan"
section: "1"
letter: "m"
url: "/docs/linux/man/1-minicpan/"
description: "minicpan – uses CPAN::Mini to create or update a local mirror"
---

<p>minicpan – uses CPAN::Mini to create or update a local mirror</p> <h2>VERSION</h2>
<p>version 1.111017</p> <h2>SYNOPSIS</h2>
<pre><code> minicpan [options]
 Options
   -l LOCAL    - where is the local minicpan?     (required)
   -r REMOTE   - where is the remote cpan mirror? (required)
   -d 0###     - permissions (numeric) to use when creating directories
   -f          - check all directories, even if indices are unchanged
   -p          - mirror perl, ponie, and parrot distributions
   --debug     - run in debug mode (print even banal messages)
   -q          - run in quiet mode (don't print status)
   -qq         - run in silent mode (don't even print warnings)
   -c CLASS    - what class to use to mirror (default: CPAN::Mini)
   -C FILE     - what config file to use (default: ~/.minicpanrc)
   -h          - print help and exit
   -v          - print version and exit
   -x          - build an exact mirror, getting even normally disallowed files
   -t SEC      - timeout in sec. Defaults to 180 sec
   --offline   - operate in offline mode (generally: do nothing)
   --log-level - provide a log level; instead of --debug, -q, or -qq
   --remote-from TYPE - cpan remote from 'cpan' or 'cpanplus' configs</code></pre><h2>DESCRIPTION</h2>
<p>This simple shell script just updates (or creates) a miniature CPAN mirror as described in CPAN::Mini.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>CONFIGURATION FILE</h2>
<p>By default, &quot;minicpan&quot; will read a configuration file to get configuration information. The file is a simple set of names and values, as in the following example:</p>

<pre> local:  /home/rjbs/mirrors/minicpan/
 remote: http://your.favorite.cpan/cpan/
 exact_mirror: 1
</pre>
<p>&quot;minicpan&quot; tries to find a configuration file through the following process. It takes the first defined it finds:</p>
<ul> <li>Use the value specified by &quot;-C&quot; on the command line</li> <li>Use the value in the &quot;CPAN_MINI_CONFIG&quot; environment variable</li> <li>Use <i>~/.minicpanrc</i></li> <li>Use <i>CPAN/Mini/minicpan.conf</i></li>
</ul>
<p>If the selected file does not exist, &quot;minicpan&quot; does not keep looking.</p>
<p>You can override this process with a &quot;config_file&quot; method in your subclass.</p>
<p>See &quot;CPAN::Mini&quot; for a full listing of available options.</p> <h2>TO DO</h2>
<p>Improve command-line options.</p> <h2>SEE ALSO</h2>
<p>Randal Schwartz's original article, which can be found here:</p>

<pre>  http://www.stonehenge.com/merlyn/LinuxMag/col42.html
</pre> <h2>AUTHORS</h2>
<ul> <li>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</li> <li>Randal Schwartz &lt;merlyn@stonehenge.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
