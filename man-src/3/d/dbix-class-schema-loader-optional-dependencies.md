---
title: "DBIx::Class::Schema::Loader::Optional::Dependencies(3)"
name: "dbix-class-schema-loader-optional-dependencies"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-loader-optional-dependencies/"
description: "$class – Optional module dependency specifications (for module authors) EOC"
---

<p>$class – Optional module dependency specifications (for module authors) EOC</p>
<p>#@@ #@@ SYNOPSIS HEADING #@@ <br/> push @chunks, &lt;&lt;&quot;EOC&quot;; =head1 SYNOPSIS</p>
<p>Somewhere in your build-file (e.g. ExtUtils::MakeMaker's Makefile.PL):</p>

<pre>  ...
  \$EUMM_ARGS{CONFIGURE_REQUIRES} = {
    \%{ \$EUMM_ARGS{CONFIGURE_REQUIRES} || {} },
    'DBIx::Class::Schema::Loader' =&gt; '$distver',
  };
  ...
  my %DBIC_CONFIG_AND_ORACLE_DEPS = %{ eval {
    require $class;
    $class-&gt;req_list_for([qw( dbicdump_config rdbms_oracle )]);
  } || {} };
  \$EUMM_ARGS{PREREQ_PM} = {
    \%DBIC_CONFIG_AND_ORACLE_DEPS,
    \%{ \$EUMM_ARGS{PREREQ_PM} || {} },
  };
  ...
  ExtUtils::MakeMaker::WriteMakefile(\%EUMM_ARGS);
</pre>
<p><b>Note</b>: The &quot;eval&quot; protection within the example is due to support for requirements during the &quot;configure&quot; build phase not being available on a sufficient portion of production installations of Perl. Robust support for such dependency requirements is available in the CPAN installer only since version &quot;1.94_56&quot; first made available for production with perl version 5.12. It is the belief of the current maintainer that support for requirements during the &quot;configure&quot; build phase will not be sufficiently ubiquitous until the <b>year 2020</b> at the earliest, hence the extra care demonstrated above. It should also be noted that some 3rd party installers (e.g. cpanminus) do the right thing with configure requirements independent from the versions of perl and CPAN available. EOC</p>
<p>#@@ #@@ DESCRIPTION HEADING #@@ <br/> push @chunks, &lt;&lt;'EOC'; =head1 DESCRIPTION</p>
<p>Some of the less-frequently used features of DBIx::Class::Schema::Loader have external module dependencies on their own. In order not to burden the average user with modules they will never use, these optional dependencies are not included in the base Makefile.PL. Instead an exception with a descriptive message is thrown when a specific feature can't find one or several modules required for its operation. This module is the central holding place for the current list of such dependencies, for DBIx::Class::Schema::Loader core authors, and DBIx::Class::Schema::Loader extension authors alike.</p>
<p>Dependencies are organized in groups where each group can list one or more required modules, with an optional minimum version (or 0 for any version). In addition groups prefixed with &quot;test_&quot; can specify a set of environment variables, some (or all) of which are marked as required for the group to be considered by &quot;req_list_for&quot;</p>
<p>Each group name (or a combination thereof) can be used in the public methods as described below. EOC</p>
<p>#@@ #@@ REQUIREMENT GROUPLIST HEADING #@@ <br/> push @chunks, '=head1 CURRENT REQUIREMENT GROUPS';</p>

<pre>  my $standalone_info;
  for my $group (sort keys %$dbic_reqs) {
    my $info = $standalone_info-&gt;{$group} ||= $class-&gt;_groups_to_reqs($group);
    next unless (
      $info-&gt;{modreqs_fully_documented}
        and
      ( $info-&gt;{augments} or $info-&gt;{modreqs} )
    );
    my $p = $dbic_reqs-&gt;{$group}{pod};
    push @chunks, (
      &quot;=head2 $p-&gt;{title}&quot;,
      &quot;=head3 $group&quot;,
      $p-&gt;{desc},
      '=over',
    );
    if ( keys %{ $info-&gt;{modreqs}||{} } ) {
      push @chunks, map
        { &quot;=item * $_&quot; . ($info-&gt;{modreqs}{$_} ? &quot; &gt;= $info-&gt;{modreqs}{$_}&quot; : '') }
        ( sort keys %{ $info-&gt;{modreqs} } )
      ;
    }
    else {
      push @chunks, '=item * No standalone requirements',
    }
    push @chunks, '=back';
    for my $ag ( sort keys %{ $info-&gt;{augments} || {} } ) {
      my $ag_info = $standalone_info-&gt;{$ag} ||= $class-&gt;_groups_to_reqs($ag);
      my $newreqs = $class-&gt;modreq_list_for([ $group, $ag ]);
      for (keys %$newreqs) {
        delete $newreqs-&gt;{$_} if (
          ( defined $info-&gt;{modreqs}{$_}    and $info-&gt;{modreqs}{$_}    == $newreqs-&gt;{$_} )
            or
          ( defined $ag_info-&gt;{modreqs}{$_} and $ag_info-&gt;{modreqs}{$_} == $newreqs-&gt;{$_} )
        );
      }
      if (keys %$newreqs) {
        push @chunks, (
          &quot;Combined with L&lt;/$ag&gt; additionally requires:&quot;,
          '=over',
          ( map
            { &quot;=item * $_&quot; . ($newreqs-&gt;{$_} ? &quot; &gt;= $newreqs-&gt;{$_}&quot; : '') }
            ( sort keys %$newreqs )
          ),
          '=back',
        );
      }
    }
  }
</pre>
<p>#@@ #@@ API DOCUMENTATION HEADING #@@ <br/> push @chunks, &lt;&lt;'EOC';</p> <h2>IMPORT-LIKE ACTIONS</h2>
<p>Even though this module is not an Exporter, it recognizes several &quot;actions&quot; supplied to its &quot;import&quot; method.</p> <h3>-skip_all_without</h3>
<dl> 
<dt>Arguments: @group_names</dt> 

</dl>
<p>A convenience wrapper for use during testing: EOC</p>

<pre>  push @chunks, &quot; use $class -skip_all_without =&gt; qw(admin test_rdbms_mysql);&quot;;
  push @chunks, 'Roughly equivalent to the following code:';
  push @chunks, sprintf &lt;&lt;'EOS', ($class) x 2;
 BEGIN {
   require %s;
   if ( my $missing = %s-&gt;req_missing_for(\@group_names_) ) {
     print &quot;1..0 # SKIP requirements not satisfied: $missing\n&quot;;
     exit 0;
   }
 }
EOS
  push @chunks, &lt;&lt;'EOC';
</pre>
<p>It also takes into account the &quot;RELEASE_TESTING&quot; environment variable and behaves like &quot;-die_without&quot; for any requirement groups marked as &quot;release_testing_mandatory&quot;.</p> <h3>-die_without</h3>
<dl> 
<dt>Arguments: @group_names</dt> 

</dl>
<p>A convenience wrapper around &quot;die_unless_req_ok_for&quot;: EOC</p>

<pre>  push @chunks, &quot; use $class -die_without =&gt; qw(deploy admin);&quot;;
  push @chunks, &lt;&lt;'EOC';
</pre> <h3>-list_missing</h3>
<dl> 
<dt>Arguments: @group_names</dt> 

</dl>
<p>A convenience wrapper around &quot;modreq_missing_for&quot;:</p>

<pre> perl -Ilib -MDBIx::Class::Schema::Loader::Optional::Dependencies=-list_missing,dbicdump_config,rdbms_oracle | cpanm
</pre> <h2>METHODS</h2> <h3>req_group_list</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: \%list_of_requirement_groups</dt> 

</dl>
<p>This method should be used by DBIx::Class::Schema::Loader packagers, to get a hashref of all dependencies <b>keyed</b> by dependency group. Each key (group name), or a combination thereof (as an arrayref) can be supplied to the methods below. The <b>values</b> of the returned hash are currently a set of options <b>without a</b> <b>well defined structure</b>. If you have use for any of the contents - contact the maintainers, instead of treating this as public (left alone stable) API.</p> <h3>req_list_for</h3>
<dl> 
<dt>Arguments: $group_name | \@group_names</dt> 
 
<dt>Return Value: \%set_of_module_version_pairs</dt> 

</dl>
<p>This method should be used by DBIx::Class::Schema::Loader extension authors, to determine the version of modules a specific set of features requires for this version of DBIx::Class::Schema::Loader (regardless of their availability on the system). See the &quot;SYNOPSIS&quot; for a real-world example.</p>
<p>When handling &quot;test_*&quot; groups this method behaves <b>differently</b> from &quot;modreq_list_for&quot; below (and is the only such inconsistency among the &quot;req_*&quot; methods). If a particular group declares as requirements some &quot;environment variables&quot; and these requirements are not satisfied (the envvars are unset) - then the &quot;module requirements&quot; of this group are not included in the returned list.</p> <h3>modreq_list_for</h3>
<dl> 
<dt>Arguments: $group_name | \@group_names</dt> 
 
<dt>Return Value: \%set_of_module_version_pairs</dt> 

</dl>
<p>Same as &quot;req_list_for&quot; but does not take into consideration any &quot;environment variable requirements&quot; - returns just the list of required modules.</p> <h3>req_ok_for</h3>
<dl> 
<dt>Arguments: $group_name | \@group_names</dt> 
 
<dt>Return Value: 1|0</dt> 

</dl>
<p>Returns true or false depending on whether all modules/envvars required by the group(s) are loadable/set on the system.</p> <h3>req_missing_for</h3>
<dl> 
<dt>Arguments: $group_name | \@group_names</dt> 
 
<dt>Return Value: $error_message_string</dt> 

</dl>
<p>Returns a single-line string suitable for inclusion in larger error messages. This method would normally be used by DBIx::Class::Schema::Loader core features, to indicate to the user that they need to install specific modules and/or set specific environment variables before being able to use a specific feature set.</p>
<p>For example if some of the requirements for &quot;deploy&quot; are not available, the returned string could look like: EOC</p>

<pre>  push @chunks, qq{ &quot;Moose~$moosever&quot; (see $class documentation for details)};
  push @chunks, &lt;&lt;'EOC';
The author is expected to prepend the necessary text to this message before
returning the actual error seen by the user. See also L&lt;/modreq_missing_for&gt;
</pre> <h3>modreq_missing_for</h3>
<dl> 
<dt>Arguments: $group_name | \@group_names</dt> 
 
<dt>Return Value: $error_message_string</dt> 

</dl>
<p>Same as &quot;req_missing_for&quot; except that the error string is guaranteed to be either empty, or contain a set of module requirement specifications suitable for piping to e.g. cpanminus. The method explicitly does not attempt to validate the state of required environment variables (if any).</p>
<p>For instance if some of the requirements for &quot;deploy&quot; are not available, the returned string could look like: EOC</p>

<pre>  push @chunks, qq{ &quot;Moose~$moosever&quot;};
  push @chunks, &lt;&lt;'EOC';
</pre>
<p>See also &quot;-list_missing&quot;.</p> <h3>skip_without</h3>
<dl> 
<dt>Arguments: $group_name | \@group_names</dt> 

</dl>
<p>A convenience wrapper around skip. It does not take neither a reason (it is generated by &quot;req_missing_for&quot;) nor an amount of skipped tests (it is always 1, thus mandating unconditional use of done_testing). Most useful in combination with ad hoc requirement specifications: EOC</p>

<pre>  push @chunks, &lt;&lt;EOC;
  SKIP: {
    $class-&gt;skip_without([ deploy YAML&gt;=0.90 ]);
    ...
  }
EOC
  push @chunks, &lt;&lt;'EOC';
</pre> <h3>die_unless_req_ok_for</h3>
<dl> 
<dt>Arguments: $group_name | \@group_names</dt> 

</dl>
<p>Checks if &quot;req_ok_for&quot; passes for the supplied group(s), and in case of failure throws an exception including the information from &quot;req_missing_for&quot;. See also &quot;-die_without&quot;.</p> <h3>modreq_errorlist_for</h3>
<dl> 
<dt>Arguments: $group_name | \@group_names</dt> 
 
<dt>Return Value: \%set_of_loaderrors_per_module</dt> 

</dl>
<p>Returns a hashref containing the actual errors that occurred while attempting to load each module in the requirement group(s).</p> <h3>req_errorlist_for</h3>
<p>Deprecated method name, equivalent (via proxy) to &quot;modreq_errorlist_for&quot;.</p>
<p>EOC</p>
<p>#@@ #@@ FOOTER #@@ <br/> push @chunks, &lt;&lt;'EOC'; =head1 FURTHER QUESTIONS?</p>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class::Schema::Loader (DBICSL) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class::Schema::Loader library. EOC</p>

<pre>  eval {
    open (my $fh, '&gt;', $podfn) or die;
    print $fh join (&quot;\n\n&quot;, @chunks) or die;
    print $fh &quot;\n&quot; or die;
    close ($fh) or die;
  } or croak( &quot;Unable to write $podfn: &quot; . ( $! || $@ || 'unknown error') );
}
</pre>
<p>1;</p>
