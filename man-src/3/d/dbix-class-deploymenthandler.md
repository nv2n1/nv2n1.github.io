---
title: "DBIx::Class::DeploymentHandler(3)"
name: "dbix-class-deploymenthandler"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-deploymenthandler/"
description: "DBIx::Class::DeploymentHandler – Extensible DBIx::Class deployment"
---

<p>DBIx::Class::DeploymentHandler – Extensible DBIx::Class deployment</p> <h2>SYNOPSIS</h2>
<pre><code> use aliased 'DBIx::Class::DeploymentHandler' =&gt; 'DH';
 my $s = My::Schema-&gt;connect(...);
 my $dh = DH-&gt;new({
   schema              =&gt; $s,
   databases           =&gt; 'SQLite',
   sql_translator_args =&gt; { add_drop_table =&gt; 0 },
 });
 $dh-&gt;prepare_install;
 $dh-&gt;install;</code></pre><p>or for upgrades:</p><pre><code> use aliased 'DBIx::Class::DeploymentHandler' =&gt; 'DH';
 my $s = My::Schema-&gt;connect(...);
 my $dh = DH-&gt;new({
   schema              =&gt; $s,
   databases           =&gt; 'SQLite',
   sql_translator_args =&gt; { add_drop_table =&gt; 0 },
 });
 $dh-&gt;prepare_deploy;
 $dh-&gt;prepare_upgrade({
   from_version =&gt; 1,
   to_version   =&gt; 2,
 });
 $dh-&gt;upgrade;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;DBIx::Class::DeploymentHandler&quot; is, as its name suggests, a tool for deploying and upgrading databases with DBIx::Class. It is designed to be much more flexible than DBIx::Class::Schema::Versioned, hence the use of Moose and lots of roles.</p>
<p>&quot;DBIx::Class::DeploymentHandler&quot; itself is just a recommended set of roles that we think will not only work well for everyone, but will also yield the best overall mileage. Each role it uses has its own nuances and documentation, so I won't describe all of them here, but here are a few of the major benefits over how DBIx::Class::Schema::Versioned worked (and DBIx::Class::DeploymentHandler::Deprecated tries to maintain compatibility with):</p>
<ul> <li>Downgrades in addition to upgrades.</li> <li>Multiple sql files files per upgrade/downgrade/install.</li> <li>Perl scripts allowed for upgrade/downgrade/install.</li> <li>Just one set of files needed for upgrade, unlike before where one might need to generate &quot;factorial(scalar @versions)&quot;, which is just silly.</li> <li>And much, much more!</li>
</ul>
<p>That's really just a taste of some of the differences. Check out each role for all the details.</p> <h2>ATTRIBUTES</h2>
<p>This is just a &quot;stub&quot; section to make clear that the bulk of implementation is documented somewhere else.</p> <h3>Attributes passed to DBIx::Class::DeploymentHandler::HandlesDeploy</h3>
<ul> <li>&quot;ignore_ddl&quot; in DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator</li> <li>&quot;databases&quot; in DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator</li> <li>&quot;script_directory&quot; in DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator</li> <li>&quot;sql_translator_args&quot; in DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator</li> <li>&quot;force_overwrite&quot; in DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator</li> <li>&quot;txn_prep&quot; in DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator</li> <li>&quot;txn_wrap&quot; in DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator</li>
</ul> <h3>Attributes passed to DBIx::Class::DeploymentHandler::HandlesVersioning</h3>
<ul> <li>initial_version</li> <li>&quot;schema_version&quot; in DBIx::Class::DeploymentHandler::Dad</li> <li>&quot;to_version&quot; in DBIx::Class::DeploymentHandler::Dad</li>
</ul> <h3>Attributes passed to DBIx::Class::DeploymentHandler::HandlesVersionStorage</h3>
<ul> <li>version_source</li> <li>version_class</li>
</ul> <h3>Attributes Inherited from Parent Class</h3>
<p>See &quot;ATTRIBUTES&quot; in DBIx::Class::DeploymentHandler::Dad and &quot;ORTHODOX METHODS&quot; in DBIx::Class::DeploymentHandler::Dad for the remaining available attributes to pass to &quot;new&quot;.</p> <h2>WHERE IS ALL THE DOC?!</h2>
<p>To get up and running fast, your best place to start is DBIx::Class::DeploymentHandler::Manual::Intro and then DBIx::Class::DeploymentHandler::Manual::CatalystIntro if your intending on using this with Catalyst.</p>
<p>For the full story you should realise that &quot;DBIx::Class::DeploymentHandler&quot; extends DBIx::Class::DeploymentHandler::Dad, so that's probably the first place to look when you are trying to figure out how everything works.</p>
<p>Next would be to look at all the pieces that fill in the blanks that DBIx::Class::DeploymentHandler::Dad expects to be filled. They would be DBIx::Class::DeploymentHandler::DeployMethod::SQL::Translator, DBIx::Class::DeploymentHandler::VersionHandler::Monotonic, DBIx::Class::DeploymentHandler::VersionStorage::Standard, and DBIx::Class::DeploymentHandler::WithReasonableDefaults.</p> <h2>WHY IS THIS SO WEIRD</h2>
<p>&quot;DBIx::Class::DeploymentHandler&quot; has a strange structure. The gist is that it delegates to three small objects that are proxied to via interface roles that then create the illusion of one large, monolithic object. Here is a diagram that might help:</p>
<p>The nice thing about this is that we have well defined interfaces for the objects that comprise the &quot;DeploymentHandler&quot;, the smaller objects can be tested in isolation, and the smaller objects can even be swapped in easily. But the real win is that you can subclass the &quot;DeploymentHandler&quot; without knowing about the underlying delegation; you just treat it like normal Perl and write methods that do what you want.</p> <h2>THIS SUCKS</h2>
<p>You started your project and weren't using &quot;DBIx::Class::DeploymentHandler&quot;? Lucky for you I had you in mind when I wrote this doc.</p>
<p>First, define the version in your main schema file (maybe using $VERSION).</p>
<p>Then you'll want to just install the version_storage:</p>

<pre> my $s = My::Schema-&gt;connect(...);
 my $dh = DBIx::Class::DeploymentHandler-&gt;new({ schema =&gt; $s });
 $dh-&gt;prepare_version_storage_install;
 $dh-&gt;install_version_storage;
</pre>
<p>Then set your database version:</p>

<pre> $dh-&gt;add_database_version({ version =&gt; $s-&gt;schema_version });
</pre>
<p>Now you should be able to use &quot;DBIx::Class::DeploymentHandler&quot; like normal!</p> <h2>LOGGING</h2>
<p>This is a complex tool, and because of that sometimes you'll want to see what exactly is happening. The best way to do that is to use the built in logging functionality. It the standard six log levels; &quot;fatal&quot;, &quot;error&quot;, &quot;warn&quot;, &quot;info&quot;, &quot;debug&quot;, and &quot;trace&quot;. Most of those are pretty self explanatory. Generally a safe level to see what all is going on is debug, which will give you everything except for the exact SQL being run.</p>
<p>To enable the various logging levels all you need to do is set an environment variables: &quot;DBICDH_FATAL&quot;, &quot;DBICDH_ERROR&quot;, &quot;DBICDH_WARN&quot;, &quot;DBICDH_INFO&quot;, &quot;DBICDH_DEBUG&quot;, and &quot;DBICDH_TRACE&quot;. Each level can be set on its own, but the default is the first three on and the last three off, and the levels cascade, so if you turn on trace the rest will turn on automatically.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, don't give me a donation. I spend a lot of free time creating free software, but I do it because I love it.</p>
<p>Instead, consider donating to someone who might actually need it. Obviously you should do research when donating to a charity, so don't just take my word on this. I like Matthew 25: Ministries: &lt;http://www.m25m.org/&gt;, but there are a host of other charities that can do much more good than I will with your money. (Third party charity info here: &lt;http://www.charitynavigator.org/index.cfm?bay=search.summary&amp;orgid=6901&gt;</p> <h2>METHODS</h2>
<p>This is just a &quot;stub&quot; section to make clear that the bulk of implementation is documented in DBIx::Class::DeploymentHandler::Dad. Since that is implemented using Moose class, see &quot;ATTRIBUTES&quot; in DBIx::Class::DeploymentHandler::Dad and &quot;ORTHODOX METHODS&quot; in DBIx::Class::DeploymentHandler::Dad for methods callable on the resulting object.</p> <h3>new</h3>
<pre>  my $s = My::Schema-&gt;connect(...);
  my $dh = DBIx::Class::DeploymentHandler-&gt;new({
    schema              =&gt; $s,
    databases           =&gt; 'SQLite',
    sql_translator_args =&gt; { add_drop_table =&gt; 0 },
  });
</pre> <h3>prepare_version_storage_install</h3>
<pre> $dh-&gt;prepare_version_storage_install
</pre>
<p>Creates the needed &quot;.sql&quot; file to install the version storage and not the rest of the tables</p> <h3>prepare_install</h3>
<pre> $dh-&gt;prepare_install
</pre>
<p>First prepare all the tables to be installed and the prepare just the version storage</p> <h3>install_version_storage</h3>
<pre> $dh-&gt;install_version_storage
</pre>
<p>Install the version storage and not the rest of the tables</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
