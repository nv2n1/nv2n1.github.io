---
title: "Test::Valgrind::Session(3)"
name: "test-valgrind-session"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-valgrind-session/"
description: "Test::Valgrind::Session – Test::Valgrind session object."
---

<p>Test::Valgrind::Session – Test::Valgrind session object.</p> <h2>VERSION</h2>
<p>Version 1.19</p> <h2>DESCRIPTION</h2>
<p>This class supervises the execution of the &quot;valgrind&quot; process. It also acts as a dispatcher between the different components.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<pre>    my $tvs = Test::Valgrind::Session-&gt;new(
     search_dirs    =&gt; \@search_dirs,
     valgrind       =&gt; $valgrind,  # One candidate
     valgrind       =&gt; \@valgrind, # Several candidates
     min_version    =&gt; $min_version,
     regen_def_supp =&gt; $regen_def_supp,
     no_def_supp    =&gt; $no_def_supp,
     allow_no_supp  =&gt; $allow_no_supp,
     extra_supps    =&gt; \@extra_supps,
    );
</pre>
<p>The package constructor, which takes several options :</p>
<ul> <li>All the directories from @search_dirs will have <i>valgrind</i> appended to create a list of candidates for the &quot;valgrind&quot; executable. <p>Defaults to the current &quot;PATH&quot; environment variable.</p> </li> <li>If a simple scalar $valgrind is passed as the value to 'valgrind', it will be the only candidate. @search_dirs will then be ignored. <p>If an array reference &quot;\@valgrind&quot; is passed, its values will be <i>prepended</i> to the list of the candidates resulting from @search_dirs.</p> </li> <li>$min_version specifies the minimal &quot;valgrind&quot; version required. The constructor will croak if it's not able to find an adequate &quot;valgrind&quot; from the supplied candidates list and search path. <p>Defaults to none.</p> </li> <li>If $regen_def_supp is true, the default suppression file associated with the tool and the command will be forcefully regenerated. <p>Defaults to false.</p> </li> <li>If $no_def_supp is true, &quot;valgrind&quot; won't read the default suppression file associated with the tool and the command. <p>Defaults to false.</p> </li> <li>If $allow_no_supp is true, the command will always be run into &quot;valgrind&quot; even if no appropriate suppression file is available. <p>Defaults to false.</p> </li> <li>$extra_supps is a reference to an array of optional suppression files that will be passed to &quot;valgrind&quot;. <p>Defaults to none.</p> </li>
</ul> <h3>&quot;valgrind&quot;</h3>
<pre>    my $valgrind_path = $tvs-&gt;valgrind;
</pre>
<p>The path to the selected &quot;valgrind&quot; executable.</p> <h3>&quot;version&quot;</h3>
<pre>    my $valgrind_version = $tvs-&gt;version;
</pre>
<p>The Test::Valgrind::Version object associated to the selected &quot;valgrind&quot;.</p> <h3>&quot;regen_def_supp&quot;</h3>
<pre>    my $regen_def_supp = $tvs-&gt;regen_def_supp;
</pre>
<p>Read-only accessor for the &quot;regen_def_supp&quot; option.</p> <h3>&quot;no_def_supp&quot;</h3>
<pre>    my $no_def_supp = $tvs-&gt;no_def_supp;
</pre>
<p>Read-only accessor for the &quot;no_def_supp&quot; option.</p> <h3>&quot;allow_no_supp&quot;</h3>
<pre>    my $allow_no_supp = $tvs-&gt;allow_no_supp;
</pre>
<p>Read-only accessor for the &quot;allow_no_supp&quot; option.</p> <h3>&quot;extra_supps&quot;</h3>
<pre>    my @extra_supps = $tvs-&gt;extra_supps;
</pre>
<p>Read-only accessor for the &quot;extra_supps&quot; option.</p> <h3>&quot;run&quot;</h3>
<pre>    $tvs-&gt;run(
     action  =&gt; $action,
     tool    =&gt; $tool,
     command =&gt; $command,
    );
</pre>
<p>Runs the command $command through &quot;valgrind&quot; with the tool $tool, which will report to the action $action.</p>
<p>If the command is a Test::Valgrind::Command::Aggregate object, the action and the tool will be initialized once before running all the aggregated commands.</p> <h3>&quot;action&quot;</h3>
<p>Read-only accessor for the &quot;action&quot; associated to the current run.</p> <h3>&quot;tool&quot;</h3>
<p>Read-only accessor for the &quot;tool&quot; associated to the current run.</p> <h3>&quot;parser&quot;</h3>
<p>Read-only accessor for the &quot;parser&quot; associated to the current tool.</p> <h3>&quot;command&quot;</h3>
<p>Read-only accessor for the &quot;command&quot; associated to the current run.</p> <h3>&quot;do_suppressions&quot;</h3>
<p>Forwards to &quot;-&gt;action-&gt;do_suppressions&quot;.</p> <h3>&quot;parser_class&quot;</h3>
<p>Calls &quot;-&gt;tool-&gt;parser_class&quot; with the current session object as the unique argument.</p> <h3>&quot;report_class&quot;</h3>
<p>Calls &quot;-&gt;tool-&gt;report_class&quot; with the current session object as the unique argument.</p> <h3>&quot;def_supp_file&quot;</h3>
<p>Returns an absolute path to the default suppression file associated to the current session.</p>
<p>&quot;undef&quot; will be returned as soon as any of &quot;-&gt;command-&gt;suppressions_tag&quot; or &quot;-&gt;tool-&gt;suppressions_tag&quot; are also &quot;undef&quot;. Otherwise, the file part of the name is builded by joining those two together, and the directory part is roughly <i>File::HomeDir-&gt;my_home / .perl / Test-Valgrind / suppressions / </i><i>$VERSION</i>.</p> <h3>&quot;suppressions&quot;</h3>
<pre>    my @suppressions = $tvs-&gt;suppressions;
</pre>
<p>Returns the list of all the suppressions that will be passed to &quot;valgrind&quot;. Honors &quot;no_def_supp&quot; and &quot;extra_supps&quot;.</p> <h3>&quot;start&quot;</h3>
<pre>    $tvs-&gt;start;
</pre>
<p>Starts the action and tool associated to the current run. It's automatically called at the beginning of &quot;run&quot;.</p> <h3>&quot;abort&quot;</h3>
<pre>    $tvs-&gt;abort($msg);
</pre>
<p>Forwards to &quot;-&gt;action-&gt;abort&quot; after unshifting the session object to the argument list.</p> <h3>&quot;report&quot;</h3>
<pre>    $tvs-&gt;report($report);
</pre>
<p>Forwards to &quot;-&gt;action-&gt;report&quot; after unshifting the session object to the argument list.</p> <h3>&quot;finish&quot;</h3>
<pre>    $tvs-&gt;finish;
</pre>
<p>Finishes the action and tool associated to the current run. It's automatically called at the end of &quot;run&quot;.</p> <h3>&quot;status&quot;</h3>
<pre>    my $status = $tvs-&gt;status;
</pre>
<p>Returns the status code of the last run of the session.</p> <h2>SEE ALSO</h2>
<p>Test::Valgrind, Test::Valgrind::Action, Test::Valgrind::Command, Test::Valgrind::Tool, Test::Valgrind::Parser.</p>
<p>File::HomeDir.</p> <h2>AUTHOR</h2>
<p>Vincent Pit, &quot;&lt;perl at profvince.com&gt;&quot;, &lt;http://www.profvince.com&gt;.</p>
<p>You can contact me by mail or on &quot;irc.perl.org&quot; (vincent).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-valgrind at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Valgrind&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Valgrind::Session
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009,2010,2011,2013,2015,2016 Vincent Pit, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
