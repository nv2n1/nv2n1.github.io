---
title: "DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator::Deprecated(3)"
name: "dbix-class-deploymenthandler-deploymethod-sql-translator-deprecated"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-deploymenthandler-deploymethod-sql-translator-deprecated/"
description: "DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator::Deprecated – (DEPRECATED) Use this if you are stuck in the past"
---

<p>DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator::Deprecated – (DEPRECATED) Use this if you are stuck in the past</p> <h2>DESCRIPTION</h2>
<p>All this module does is override a few parts of DBIx::Class::DeployMethd::SQL::Translator so that the files generated with DBIx::Class::Schema::Versioned will work with this out of the box.</p> <h2>DEPRECATED</h2>
<p>I begrudgingly made this module (and other related modules) to keep porting from DBIx::Class::Schema::Versioned relatively simple. I will make changes to ensure that it works with output from DBIx::Class::Schema::Versioned etc, but I will not add any new features to it.</p>
<p>Once I hit major version 1 usage of this module will emit a warning. On version 2 it will be removed entirely.</p> <h2>THIS SUCKS</h2>
<p>Yeah, this old Deprecated thing is a drag. It can't do downgrades, it can only use a single .sql file for migrations, it has no .pl support. You should totally switch! Here's how:</p>

<pre> my $init_part = ref $schema;
 $init_part =~ s/::/-/g;
 opendir my $dh, 'sql';
 for (readdir $dh) {
   if (/\Q$init_part\E-(.*)-(.*)(?:-(.*))?/) {
    if (defined $3) {
      cp $_, $dh-&gt;deploy_method-&gt;_ddl_schema_up_produce_filename($3, [$1, $2]);
    } else {
      cp $_, $dh-&gt;deploy_method-&gt;_ddl_schema_produce_filename($2, $1);
    }
  }
 }
</pre> <h2>OVERRIDDEN METHODS</h2>
<ul> <li>&quot;_ddl_schema_consume_filenames&quot; in DBIx::Class::DeployMethod::SQL::Translator</li> <li>&quot;_ddl_schema_produce_filename&quot; in DBIx::Class::DeployMethod::SQL::Translator</li> <li>&quot;_ddl_schema_up_produce_filename&quot; in DBIx::Class::DeployMethod::SQL::Translator</li> <li>&quot;_ddl_schema_up_consume_filenames&quot; in DBIx::Class::DeployMethod::SQL::Translator</li>
</ul> <h2>SEE ALSO</h2>
<p>This class is an implementation of DBIx::Class::DeploymentHandler::HandlesDeploy. Pretty much all the documentation is there.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
