---

title: "cpancover(1)"
name: "cpancover"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpancover/"
description: "cpancover – report coverage statistics on CPAN modules"
---

<p>cpancover – report coverage statistics on CPAN modules</p> <h2>VERSION</h2>
<p>version 1.52</p> <h2>SYNOPSIS</h2>
<pre><code>  cpancover --help --info --version
            --collect --redo_cpancover_html --redo_html --force --dryrun
            --modules module_name
            --results_dir /path/to/dir
            --outputdir /path/to/dir
            --outputfile filename.html
            --report report_name
            --generate_html
            --compress_old_versions number_to_keep
            --local
            --local_build</code></pre> <h2>OPTIONS</h2>
<p>The following command line options are supported:</p>

<pre>  -h --help               - show help
  -i --info               - show documentation
  -v --version            - show version
  --collect               - collect coverage from modules       (on)
  --compress_old_versions - compress data older than n versions (3)
  --directory             - location of the modules             ($cwd)
  --dryrun                - don't execute (for some commands)   (off)
  --force                 - recollect coverage                  (off)
  --generate_html         - generate html                       (off)
  --local                 - use local (uninstalled) code        (off)
  --local_build           - build coveraage for all the modules (off)
  --modules               - modules to use                      (all in $dir)
  --outputdir             - where to store output               ($directory)
  --outputfile            - top level index                     (coverage.html)
  --redo_cpancover_html   - don't set default modules           (off)
  --redo_html             - force html generation for modules   (off)
  --report                - report to use                       (html_basic)
</pre>  <h2>REQUIREMENTS</h2>
<p>Collect coverage for results and create html, csv and json output.</p>
<p>The modules Template and Parallel::Iterator are required.</p> <h2>EXIT STATUS</h2>
<p>The following exit values are returned:</p>
<dl> 
<dt>0</dt> 
<dd>All operations were completed successfully.</dd> 
<dt>&gt;0</dt> 
<dd>An error occurred.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Devel::Cover</p> <h2>LICENCE</h2>
<p>Copyright 2002-2026, Paul Johnson (paul@pjcj.net)</p>
<p>This software is free. It is licensed under the same terms as Perl itself.</p>
<p>The latest version of this software should be available from my homepage: https://pjcj.net</p>
