---
title: "DBIx::Class::Helper::Schema::LintContents(3)"
name: "dbix-class-helper-schema-lintcontents"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-schema-lintcontents/"
description: "DBIx::Class::Helper::Schema::LintContents – suite of methods to find violated \"constraints\""
---

<p>DBIx::Class::Helper::Schema::LintContents – suite of methods to find violated &quot;constraints&quot;</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema;
 use parent 'DBIx::Class::Schema';
 __PACKAGE__-&gt;load_components('Helper::Schema::LintContents');
 1;</code></pre><p>And later, somewhere else:</p><pre><code> say "Incorrectly Null Users:";
 for ($schema-&gt;null_check_source_auto('User')-&gt;all) {
    say '* ' . $_-&gt;id
 }
 say "Duplicate Users:";
 my $duplicates = $schema-&gt;dup_check_source_auto('User');
 for (keys %$duplicates) {
    say "Constraint: $_";
    for ($duplicates-&gt;{$_}-&gt;all) {
       say '* ' . $_-&gt;id
    }
 }
 say "Users with invalid FK's:";
 my $invalid_fks = $schema-&gt;fk_check_source_auto('User');
 for (keys %$invalid_fks) {
    say "Rel: $_";
    for ($invalid_fks-&gt;{$_}-&gt;all) {
       say '* ' . $_-&gt;id
    }
 }</code></pre><h2>DESCRIPTION</h2>
<p>Some people think that constraints make their databases slower. As silly as that is, I have been in a similar situation! I'm here to help you, dear developers! Basically this is a suite of methods that allow you to find violated &quot;constraints.&quot; To be clear, the constraints I mean are the ones you tell DBIx::Class about, real constraints are fairly sure to be followed.</p> <h2>METHODS</h2> <h3>fk_check_source</h3>
<pre> my $busted = $schema-&gt;fk_check_source(
   'User',
   'Group',
   { group_id =&gt; 'id' },
 );
</pre>
<p>&quot;fk_check_source&quot; takes three arguments, the first is the <b>from</b> source moniker of a relationship. The second is the <b>to</b> source or source moniker of a relationship. The final argument is a hash reference representing the columns of the relationship. The return value is a resultset of the <b>from</b> source that do not have a corresponding <b>to</b> row. To be clear, the example given above would return a resultset of &quot;User&quot; rows that have a &quot;group_id&quot; that points to a &quot;Group&quot; that does not exist.</p> <h3>fk_check_source_auto</h3>
<pre> my $broken = $schema-&gt;fk_check_source_auto('User');
</pre>
<p>&quot;fk_check_source_auto&quot; takes a single argument: the source to check. It will check all the foreign key (that is, &quot;belongs_to&quot;) relationships for missing... &quot;foreign&quot; rows. The return value will be a hashref where the keys are the relationship name and the values are resultsets of the respective violated relationship.</p> <h3>dup_check_source</h3>
<pre> my $smashed = $schema-&gt;fk_check_source( 'Group', ['id'] );
</pre>
<p>&quot;dup_check_source&quot; takes two arguments, the first is the source moniker to be checked. The second is an arrayref of columns that &quot;should be&quot; unique. The return value is a resultset of the source that duplicate the passed columns. So with the example above the resultset would return all groups that are &quot;duplicates&quot; of other groups based on &quot;id&quot;.</p> <h3>dup_check_source_auto</h3>
<pre> my $ruined = $schema-&gt;dup_check_source_auto('Group');
</pre>
<p>&quot;dup_check_source_auto&quot; takes a single argument, which is the name of the resultsource in which to check for duplicates. It will return a hashref where they keys are the names of the unique constraints to be checked. The values will be resultsets of the respective duplicate rows.</p> <h3>null_check_source</h3>
<pre> my $blarg = $schema-&gt;null_check_source('Group', ['id']);
</pre>
<p>&quot;null_check_source&quot; tales two arguments, the first is the name of the source to check. The second is an arrayref of columns that should contain no nulls. The return value is simply a resultset of rows that contain nulls where they shouldn't be.</p> <h3>null_check_source_auto</h3>
<pre> my $wrecked = $schema-&gt;null_check_source_auto('Group');
</pre>
<p>&quot;null_check_source_auto&quot; takes a single argument, which is the name of the resultsource in which to check for nulls. The return value is simply a resultset of rows that contain nulls where they shouldn't be. This method automatically uses the configured columns that have &quot;is_nullable&quot; set to false.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
