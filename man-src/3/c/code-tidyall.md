---
title: "Code::TidyAll(3)"
name: "code-tidyall"
section: "3"
letter: "c"
url: "/docs/linux/man/3-code-tidyall/"
description: "Code::TidyAll – Engine for tidyall, your all-in-one code tidier and validator"
---

<p>Code::TidyAll – Engine for tidyall, your all-in-one code tidier and validator</p> <h2>VERSION</h2>
<p>version 0.85</p> <h2>SYNOPSIS</h2>
<pre><code>    use Code::TidyAll;
    my $ct = Code::TidyAll-&gt;new_from_conf_file(
        '/path/to/conf/file',
        ...
    );
    # or
    my $ct = Code::TidyAll-&gt;new(
        root_dir =&gt; '/path/to/root',
        plugins  =&gt; {
            perltidy =&gt; {
                select =&gt; 'lib/**/*.(pl|pm)',
                argv =&gt; '-noll -it=2',
            },
            ...
        }
    );
    # then...
    $ct-&gt;process_paths($file1, $file2);</code></pre><h2>DESCRIPTION</h2>
<p>This is the engine used by tidyall - read that first to get an overview.</p>
<p>You can call this API from your own program instead of executing &quot;tidyall&quot;.</p> <h2>METHODS</h2>
<p>This class offers the following methods:</p> <h3>Code::TidyAll-&gt;new(%params)</h3>
<p>The regular constructor. Must pass at least <i>plugins</i> and <i>root_dir</i>.</p> <h3>$tidyall-&gt;new_from_conf_file( $conf_file, %params )</h3>
<p>Takes a conf file path, followed optionally by a set of key/value parameters. Reads parameters out of the conf file and combines them with the passed parameters (the latter take precedence), and calls the regular constructor.</p>
<p>If the conf file or params defines <i>tidyall_class</i>, then that class is constructed instead of &quot;Code::TidyAll&quot;.</p>
<p><i>Constructor parameters</i></p>
<ul> <li>plugins <p>Specify a hash of plugins, each of which is itself a hash of options. This is equivalent to what would be parsed out of the sections in the configuration file.</p> </li> <li>selected_plugins <p>An arrayref of plugins to be used. This overrides the &quot;mode&quot; parameter.</p> <p>This is really only useful if you're getting configuration from a config file and want to narrow the set of plugins to be run.</p> <p>Note that plugins will still only run on files which match their &quot;select&quot; and &quot;ignore&quot; configuration.</p> </li> <li>cache_model_class <p>The cache model class. Defaults to &quot;Code::TidyAll::CacheModel&quot;</p> </li> <li>cache <p>The cache instance (e.g. an instance of &quot;Code::TidyAll::Cache&quot; or a &quot;CHI&quot; instance.) An instance of &quot;Code::TidyAll::Cache&quot; is automatically instantiated by default.</p> </li> <li>backup_ttl</li> <li>check_only <p>If this is true, then we simply check that files pass validation steps and that tidying them does not change the file. Any changes from tidying are not actually written back to the file.</p> </li> <li>no_cleanup <p>A boolean indicating if we should skip cleaning temporary files or not. Defaults to false.</p> </li> <li>inc <p>An arrayref of directories to prepend to @INC. This can be set via the command-line as &quot;-I&quot;, but you can also set it in a config file.</p> <p>This affects both loading and running plugins.</p> </li> <li>data_dir</li> <li>iterations</li> <li>mode</li> <li>no_backups</li> <li>no_cache</li> <li>output_suffix</li> <li>quiet</li> <li>root_dir</li> <li>ignore</li> <li>verbose <p>These options are the same as the equivalent &quot;tidyall&quot; command-line options, replacing dashes with underscore (e.g. the &quot;backup-ttl&quot; option becomes &quot;backup_ttl&quot; here).</p> </li> <li>msg_outputter <p>This is a subroutine reference that is called whenever a message needs to be printed in some way. The sub receives a sprintf() format string followed by one or more parameters. The default sub used simply calls printf &quot;$format\n&quot;, @_ but Test::Code::TidyAll overrides this to use the &quot;Test::Builder-&gt;diag&quot; method.</p> </li>
</ul> <h3>$tidyall-&gt;process_paths( $path, ... )</h3>
<p>This method iterates through a list of paths, processing all the files it finds. It will descend into subdirectories if &quot;recursive&quot; flag is true. Returns a list of Code::TidyAll::Result objects, one for each file.</p> <h3>$tidyall-&gt;process_file( $file )</h3>
<p>Process the one <i>file</i>, meaning:</p>
<ul> <li>Check the cache and return immediately if file has not changed.</li> <li>Apply appropriate matching plugins.</li> <li>Print success or failure result to STDOUT, depending on quiet/verbose settings.</li> <li>Write to the cache if caching is enabled.</li> <li>Return a Code::TidyAll::Result object.</li>
</ul> <h3>$tidyall-&gt;process_source( $source, $path )</h3>
<p>Like &quot;process_file&quot;, but process the <i>source</i> string instead of a file, and does not read from or write to the cache. You must still pass the relative <i>path</i> from the root as the second argument, so that we know which plugins to apply. Returns a Code::TidyAll::Result object.</p> <h3>$tidyall-&gt;plugins_for_path($path)</h3>
<p>Given a relative <i>path</i> from the root, returns a list of Code::TidyAll::Plugin objects that apply to it, or an empty list if no plugins apply.</p> <h3>$tidyall-&gt;find_matched_files</h3>
<p>Returns a list of sorted files that match at least one plugin in configuration.</p> <h3>Code::TidyAll-&gt;find_conf_file( $conf_names, $start_dir )</h3>
<p>Start in the <i>start_dir</i> and work upwards, looking for a file matching one of the <i>conf_names</i>. Returns the pathname if found or throw an error if not found.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/perl-code-tidyall/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Code-TidyAll can be found at &lt;https://github.com/houseabsolute/perl-code-tidyall&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Adam Herzog &lt;adam@adamherzog.com&gt;</li> <li>Andreas Vögele &lt;andreas@andreasvoegele.com&gt;</li> <li>Andy Jack &lt;andyjack@cpan.org&gt;</li> <li>Bernhard Schmalhofer &lt;Bernhard.Schmalhofer@gmx.de&gt;</li> <li>Finn Smith &lt;finn@timeghost.net&gt;</li> <li>George Hartzell &lt;georgewh@gene.com&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>gregor herrmann &lt;gregoa@debian.org&gt;</li> <li>Gregory Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>Joe Crotty &lt;joe.crotty@returnpath.net&gt;</li> <li>Kenneth Ölwing &lt;kenneth.olwing@skatteverket.se&gt;</li> <li>Mark Fowler &lt;mark@twoshortplanks.com&gt;</li> <li>Mark Grimes &lt;mgrimes@cpan.org&gt;</li> <li>Martin Gruner &lt;martin.gruner@otrs.com&gt;</li> <li>mauke &lt;lukasmai.403@gmail.com&gt;</li> <li>Mohammad S Anwar &lt;mohammad.anwar@yahoo.com&gt;</li> <li>Nick Tonkin &lt;ntonkin@bur-ntonkin-m1.corp.endurance.com&gt;</li> <li>Olaf Alders &lt;olaf@wundersolutions.com&gt;</li> <li>Paulo Custodio &lt;pauloscustodio@gmail.com&gt;</li> <li>Pavel Dostál &lt;pdostal@suse.cz&gt;</li> <li>Pedro Melo &lt;melo@simplicidade.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Sergey Romanov &lt;sromanov-dev@yandex.ru&gt;</li> <li>Shlomi Fish &lt;shlomif@shlomifish.org&gt;</li> <li>timgimyee &lt;tim.gim.yee@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 - 2025 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
