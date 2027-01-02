---
title: "App::Sqitch::Engine(3)"
name: "app-sqitch-engine"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-engine/"
description: "App::Sqitch::Engine – Sqitch Deployment Engine"
---

<p>App::Sqitch::Engine - Sqitch Deployment Engine</p> <h2>Synopsis</h2>
<pre><code>  my $engine = App::Sqitch::Engine-&gt;new( sqitch =&gt; $sqitch );</code></pre><h2>Description</h2>
<p>App::Sqitch::Engine provides the base class for all Sqitch storage engines. Most likely this will not be of much interest to you unless you are hacking on the engine code.</p> <h2>Interface</h2> <h3>Class Methods</h3>
<p><i>&quot;key&quot;</i><i></i></p>

<pre>  my $name = App::Sqitch::Engine-&gt;key;
</pre>
<p>The key name of the engine. Should be the last part of the package name.</p>
<p><i>&quot;name&quot;</i><i></i></p>

<pre>  my $name = App::Sqitch::Engine-&gt;name;
</pre>
<p>The name of the engine. Returns the same value as &quot;key&quot; by default, but should probably be overridden to return a display name for the engine.</p>
<p><i>&quot;default_registry&quot;</i><i></i></p>

<pre>  my $reg = App::Sqitch::Engine-&gt;default_registry;
</pre>
<p>Returns the name of the default registry for the engine. Most engines just inherit the default value, &quot;sqitch&quot;, but some must do more munging, such as specifying a file name, to determine the default registry name.</p>
<p><i>&quot;default_client&quot;</i><i></i></p>

<pre>  my $cli = App::Sqitch::Engine-&gt;default_client;
</pre>
<p>Returns the name of the default client for the engine. Must be implemented by each engine.</p>
<p><i>&quot;driver&quot;</i><i></i></p>

<pre>  my $driver = App::Sqitch::Engine-&gt;driver;
</pre>
<p>The name and version of the database driver to use with the engine, returned as a string suitable for passing to &quot;use&quot;. Used internally by use_driver() to &quot;use&quot; the driver and, if it dies, to display an appropriate error message. Must be overridden by subclasses.</p>
<p><i>&quot;use_driver&quot;</i><i></i></p>

<pre>  App::Sqitch::Engine-&gt;use_driver;
</pre>
<p>Uses the driver and version returned by &quot;driver&quot;. Returns an error on failure and returns true on success.</p>
<p><i>&quot;config_vars&quot;</i><i></i></p>

<pre>  my %vars = App::Sqitch::Engine-&gt;config_vars;
</pre>
<p>Returns a hash of names and types to use for configuration variables for the engine. These can be set under the &quot;engine.$engine_name&quot; section in any configuration file.</p>
<p>The keys in the returned hash are the names of the variables. The values are the data types. Valid data types include:</p>
<dl> 
<dt>&quot;any&quot;</dt> 
 
<dt>&quot;int&quot;</dt> 
 
<dt>&quot;num&quot;</dt> 
 
<dt>&quot;bool&quot;</dt> 
 
<dt>&quot;bool-or-int&quot;</dt> 

</dl>
<p>Values ending in &quot;+&quot; (a plus sign) may be specified multiple times. Example:</p>

<pre>  (
      client =&gt; 'any',
      host   =&gt; 'any',
      port   =&gt; 'int',
      set    =&gt; 'any+',
  )
</pre>
<p>In this example, the &quot;port&quot; variable will be stored and retrieved as an integer. The &quot;set&quot; variable may be of any type and may be included multiple times. All the other variables may be of any type.</p>
<p>By default, App::Sqitch::Engine returns:</p>

<pre>  (
      target   =&gt; 'any',
      registry =&gt; 'any',
      client   =&gt; 'any',
  )
</pre>
<p>Subclasses for supported engines will return more.</p>
<p><i>&quot;registry_release&quot;</i><i></i></p>
<p>Returns the version of the registry understood by this release of Sqitch. The needs_upgrade() method compares this value to that returned by registry_version() to determine whether the target's registry needs upgrading.</p>
<p><i>&quot;default_lock_timeout&quot;</i><i></i></p>
<p>Returns 60, the default value for the &quot;lock_timeout&quot; attribute.</p> <h3>Constructors</h3>
<p><i>&quot;load&quot;</i><i></i></p>

<pre>  my $cmd = App::Sqitch::Engine-&gt;load(%params);
</pre>
<p>A factory method for instantiating Sqitch engines. It loads the subclass for the specified engine and calls &quot;new&quot;, passing the Sqitch object. Supported parameters are:</p>
<dl> 
<dt>&quot;sqitch&quot;</dt> 
<dd>The App::Sqitch object driving the whole thing.</dd>
</dl>
<p><i>&quot;new&quot;</i><i></i></p>

<pre>  my $engine = App::Sqitch::Engine-&gt;new(%params);
</pre>
<p>Instantiates and returns a App::Sqitch::Engine object.</p> <h3>Instance Accessors</h3>
<p><i>&quot;sqitch&quot;</i><i></i></p>
<p>The current Sqitch object.</p>
<p><i>&quot;target&quot;</i><i></i></p>
<p>An App::Sqitch::Target object identifying the database target, usually derived from the name of target specified on the command-line, or the default.</p>
<p><i>&quot;uri&quot;</i><i></i></p>
<p>A URI::db object representing the target database. Defaults to a URI constructed from the App::Sqitch &quot;db_*&quot; attributes.</p>
<p><i>&quot;destination&quot;</i><i></i></p>
<p>A string identifying the target database. Usually the same as the &quot;target&quot;, unless it's a URI with the password included, in which case it returns the value of &quot;uri&quot; with the password removed.</p>
<p><i>&quot;registry&quot;</i><i></i></p>
<p>The name of the registry schema or database.</p>
<p><i>&quot;start_at&quot;</i><i></i></p>
<p>The point in the plan from which to start deploying changes.</p>
<p><i>&quot;log_only&quot;</i><i></i></p>
<p>Boolean indicating whether or not to log changes <i>without running deploy or</i> <i>revert scripts</i>. This is useful for an existing database schema that needs to be converted to Sqitch. False by default.</p>
<p><i>&quot;with_verify&quot;</i><i></i></p>
<p>Boolean indicating whether or not to run the verification script after each deploy script. False by default.</p>
<p><i>&quot;variables&quot;</i><i></i></p>
<p>A hash of engine client variables to be set. May be set and retrieved as a list.</p> <h3>Instance Methods</h3>
<p><i>&quot;username&quot;</i><i></i></p>

<pre>  my $username = $engine-&gt;username;
</pre>
<p>The username to use to connect to the database, for engines that require authentication. The username is looked up in the following places, returning the first to have a value:</p>
<p><i>&quot;lock_timeout&quot;</i><i></i></p>
<p>Number of seconds to lock_destination() to wait to acquire a lock before timing out. Defaults to 60.</p>
<dl> 
<dt>1.</dt> 
<dd>The $SQITCH_USERNAME environment variable.</dd> 
<dt>2.</dt> 
<dd>The username from the target URI.</dd> 
<dt>3.</dt> 
<dd>An engine-specific default password, which may be derived from an environment variable, engine configuration file, the system user, or none at all.</dd>
</dl>
<p>See sqitch-authentication for details and best practices for Sqitch engine authentication.</p>
<p><i>&quot;password&quot;</i><i></i></p>

<pre>  my $password = $engine-&gt;password;
</pre>
<p>The password to use to connect to the database, for engines that require authentication. The password is looked up in the following places, returning the first to have a value:</p>
<dl> 
<dt>1.</dt> 
<dd>The $SQITCH_PASSWORD environment variable.</dd> 
<dt>2.</dt> 
<dd>The password from the target URI.</dd> 
<dt>3.</dt> 
<dd>An engine-specific default password, which may be derived from an environment variable, engine configuration file, or none at all.</dd>
</dl>
<p>See sqitch-authentication for details and best practices for Sqitch engine authentication.</p>
<p><i>&quot;registry_destination&quot;</i><i></i></p>

<pre>  my $registry_destination = $engine-&gt;registry_destination;
</pre>
<p>Returns the name of the registry database. In other words, the database in which Sqitch's own data is stored. It will usually be the same as target(), but some engines, such as SQLite, may use a separate database. Used internally to name the target when the registration tables are created.</p>
<p><i>&quot;variables&quot;</i><i></i></p>
<p><i>&quot;set_variables&quot;</i><i></i></p>
<p><i>&quot;clear_variables&quot;</i><i></i></p>

<pre>  my %vars = $engine-&gt;variables;
  $engine-&gt;set_variables(foo =&gt; 'bar', baz =&gt; 'hi there');
  $engine-&gt;clear_variables;
</pre>
<p>Get, set, and clear engine variables. Variables are defined as key/value pairs to be passed to the engine client in calls to &quot;deploy&quot; and &quot;revert&quot;, if the client supports variables. For example, the PostgreSQL and Vertica engines pass all the variables to their &quot;psql&quot; and &quot;vsql&quot; clients via the &quot;--set&quot; option, while the MySQL engine engine sets them via the &quot;SET&quot; command and the Oracle engine engine sets them via the SQL*Plus &quot;DEFINE&quot; command.</p>
<p><i>&quot;deploy&quot;</i><i></i></p>

<pre>  $engine-&gt;deploy($to_change);
  $engine-&gt;deploy($to_change, $mode);
  $engine-&gt;deploy($to_change, $mode);
</pre>
<p>Deploys changes to the target database, starting with the current deployment state, and continuing to $to_change. $to_change must be a valid change specification as passable to the index_of() method of App::Sqitch::Plan. If $to_change is not specified, all changes will be applied.</p>
<p>The second argument specifies the reversion mode in the case of deployment failure. The allowed values are:</p>
<dl> 
<dt>&quot;all&quot;</dt> 
<dd>In the event of failure, revert all deployed changes, back to the point at which deployment started. This is the default.</dd> 
<dt>&quot;tag&quot;</dt> 
<dd>In the event of failure, revert all deployed changes to the last successfully-applied tag. If no tags were applied during this deployment, all changes will be reverted to the pint at which deployment began.</dd> 
<dt>&quot;change&quot;</dt> 
<dd>In the event of failure, no changes will be reverted. This is on the assumption that a change failure is total, and the change may be applied again.</dd>
</dl>
<p>Note that, in the event of failure, if a reversion fails, the target database <b>may be left in a corrupted state</b>. Write your revert scripts carefully!</p>
<p><i>&quot;revert&quot;</i><i></i></p>

<pre>  $engine-&gt;revert;
  $engine-&gt;revert($tag);
  $engine-&gt;revert($tag);
</pre>
<p>Reverts the App::Sqitch::Plan::Tag from the database, including all of its associated changes.</p>
<p>Note that this method does not respect the &quot;$cmd.strict&quot; configuration variables, which therefore must be checked by the caller.</p>
<p><i>&quot;verify&quot;</i><i></i></p>

<pre>  $engine-&gt;verify;
  $engine-&gt;verify( $from );
  $engine-&gt;verify( $from, $to );
  $engine-&gt;verify( undef, $to );
</pre>
<p>Verifies the database against the plan. Pass in change identifiers, as described in sqitchchanges, to limit the changes to verify. For each change, information will be emitted if:</p>
<ul> <li>It does not appear in the plan.</li> <li>It has not been deployed to the database.</li> <li>It has been deployed out-of-order relative to the plan.</li> <li>Its verify script fails.</li>
</ul>
<p>Changes without verify scripts will emit a warning, but not constitute a failure. If there are any failures, an exception will be thrown once all verifications have completed.</p>
<p><i>&quot;check&quot;</i><i></i></p>

<pre>  $engine-&gt;check;
  $engine-&gt;check( $from );
  $engine-&gt;check( $from, $to );
  $engine-&gt;check( undef, $to );
</pre>
<p>Compares the state of the working directory and the database by comparing the SHA1 hashes of the deploy scripts. Fails and reports divergence for all changes with non-matching hashes, indicating that the project deploy scripts differ from the scripts that were used to deploy to the database.</p>
<p>Pass in change identifiers, as described in sqitchchanges, to limit the changes to check. For each change, information will be emitted if the SHA1 digest of the current deploy script does not match its SHA1 digest at the time of deployment.</p>
<p><i>&quot;check_deploy_dependencies&quot;</i><i></i></p>

<pre>  $engine-&gt;check_deploy_dependencies;
  $engine-&gt;check_deploy_dependencies($to_index);
</pre>
<p>Validates that all dependencies will be met for all changes to be deployed, starting with the currently-deployed change up to the specified index, or to the last change in the plan if no index is passed. If any of the changes to be deployed would conflict with previously-deployed changes or are missing any required changes, an exception will be thrown. Used internally by deploy() to ensure that dependencies will be satisfied before deploying any changes.</p>
<p><i>&quot;check_revert_dependencies&quot;</i><i></i></p>

<pre>  $engine-&gt;check_revert_dependencies(@changes);
</pre>
<p>Validates that the list of changes to be reverted, which should be passed in the order in which they will be reverted, are not depended upon by other changes. If any are depended upon by other changes, an exception will be thrown listing the changes that cannot be reverted and what changes depend on them. Used internally by revert() to ensure no dependencies will be violated before revering any changes.</p>
<p><i>&quot;deploy_change&quot;</i><i></i></p>

<pre>  $engine-&gt;deploy_change($change);
  $engine-&gt;deploy_change($change);
</pre>
<p>Used internally by deploy() to deploy an individual change.</p>
<p><i>&quot;revert_change&quot;</i><i></i></p>

<pre>  $engine-&gt;revert_change($change);
  $engine-&gt;revert_change($change);
</pre>
<p>Used internally by revert() (and, by deploy() when a deploy fails) to revert an individual change.</p>
<p><i>&quot;verify_change&quot;</i><i></i></p>

<pre>  $engine-&gt;verify_change($change);
</pre>
<p>Used internally by deploy_change() to verify a just-deployed change if &quot;with_verify&quot; is true.</p>
<p><i>&quot;is_deployed&quot;</i><i></i></p>

<pre>  say &quot;Tag deployed&quot;  if $engine-&gt;is_deployed($tag);
  say &quot;Change deployed&quot; if $engine-&gt;is_deployed($change);
</pre>
<p>Convenience method that dispatches to is_deployed_tag() or is_deployed_change() as appropriate to its argument.</p>
<p><i>&quot;earliest_change&quot;</i><i></i></p>

<pre>  my $change = $engine-&gt;earliest_change;
  my $change = $engine-&gt;earliest_change($offset);
</pre>
<p>Returns the App::Sqitch::Plan::Change object representing the earliest applied change. With the optional $offset argument, the returned change will be the offset number of changes following the earliest change.</p>
<p><i>&quot;latest_change&quot;</i><i></i></p>

<pre>  my $change = $engine-&gt;latest_change;
  my $change = $engine-&gt;latest_change($offset);
</pre>
<p>Returns the App::Sqitch::Plan::Change object representing the latest applied change. With the optional $offset argument, the returned change will be the offset number of changes before the latest change.</p>
<p><i>&quot;change_for_key&quot;</i><i></i></p>

<pre>  my $change = if $engine-&gt;change_for_key($key);
</pre>
<p>Searches the deployed changes for a change corresponding to the specified key, which should be in a format as described in sqitchchanges. Throws an exception if the key matches more than one changes. Returns &quot;undef&quot; if it matches no changes.</p>
<p><i>&quot;change_id_for_key&quot;</i><i></i></p>

<pre>  my $change_id = if $engine-&gt;change_id_for_key($key);
</pre>
<p>Searches the deployed changes for a change corresponding to the specified key, which should be in a format as described in sqitchchanges, and returns the change's ID. Throws an exception if the key matches more than one change. Returns &quot;undef&quot; if it matches no changes.</p>
<p><i>&quot;change_for_key&quot;</i><i></i></p>

<pre>  my $change = if $engine-&gt;change_for_key($key);
</pre>
<p>Searches the list of deployed changes for a change corresponding to the specified key, which should be in a format as described in sqitchchanges. Throws an exception if the key matches multiple changes.</p>
<p><i>&quot;change_id_for_depend&quot;</i><i></i></p>

<pre>  say 'Dependency satisfied' if $engine-&gt;change_id_for_depend($depend);
</pre>
<p>Returns the change ID for a dependency, if the dependency resolves to a change currently deployed to the database. Returns &quot;undef&quot; if the dependency resolves to no currently-deployed change.</p>
<p><i>&quot;find_change&quot;</i><i></i></p>

<pre>  my $change = $engine-&gt;find_change(%params);
</pre>
<p>Finds and returns a deployed change, or &quot;undef&quot; if the change has not been deployed. The supported parameters are:</p>
<dl> 
<dt>&quot;change_id&quot;</dt> 
<dd>The change ID.</dd> 
<dt>&quot;change&quot;</dt> 
<dd>A change name.</dd> 
<dt>&quot;tag&quot;</dt> 
<dd>A tag name.</dd> 
<dt>&quot;project&quot;</dt> 
<dd>A project name. Defaults to the current project.</dd> 
<dt>&quot;offset&quot;</dt> 
<dd>The number of changes offset from the change found by the other parameters should actually be returned. May be positive or negative.</dd>
</dl>
<p>The order of precedence for the search is:</p>
<dl> 
<dt>1.</dt> 
<dd>Search by change ID, if passed.</dd> 
<dt>2.</dt> 
<dd>Search by change name as of tag, if both are passed.</dd> 
<dt>3.</dt> 
<dd>Search by change name or tag.</dd>
</dl>
<p>The offset, if passed, will be applied relative to whatever change is found by the above algorithm.</p>
<p><i>&quot;find_change_id&quot;</i><i></i></p>

<pre>  my $change_id = $engine-&gt;find_change_id(%params);
</pre>
<p>Like find_change(), taking the same parameters, but returning an ID instead of a change.</p>
<p><i>&quot;run_deploy&quot;</i><i></i></p>

<pre>  $engine-&gt;run_deploy($deploy_file);
</pre>
<p>Runs a deploy script. The implementation is just an alias for run_file(); subclasses may override as appropriate.</p>
<p><i>&quot;run_revert&quot;</i><i></i></p>

<pre>  $engine-&gt;run_revert($revert_file);
</pre>
<p>Runs a revert script. The implementation is just an alias for run_file(); subclasses may override as appropriate.</p>
<p><i>&quot;run_verify&quot;</i><i></i></p>

<pre>  $engine-&gt;run_verify($verify_file);
</pre>
<p>Runs a verify script. The implementation is just an alias for run_file(); subclasses may override as appropriate.</p>
<p><i>&quot;run_upgrade&quot;</i><i></i></p>

<pre>  $engine-&gt;run_upgrade($upgrade_file);
</pre>
<p>Runs an upgrade script. The implementation is just an alias for run_file(); subclasses may override as appropriate.</p>
<p><i>&quot;needs_upgrade&quot;</i><i></i></p>

<pre>  if ($engine-&gt;needs_upgrade) {
      $engine-&gt;upgrade_registry;
  }
</pre>
<p>Determines if the target's registry needs upgrading and returns true if it does.</p>
<p><i>&quot;upgrade_registry&quot;</i><i></i></p>

<pre>  $engine-&gt;upgrade_registry;
</pre>
<p>Upgrades the target's registry, if it needs upgrading. Used by the &quot;upgrade&quot; command.</p>
<p><i>&quot;lock_destination&quot;</i><i></i></p>

<pre>  $engine-&gt;lock_destination;
</pre>
<p>This method is called before deploying or reverting changes. It attempts to acquire a lock in the destination database to ensure that no other instances of Sqitch can act on the database at the same time. If it fails to acquire the lock, it emits a message to that effect, then tries again and waits. If it acquires the lock, it continues its work. If the attempt times out after &quot;lock_timeout&quot; seconds, it exits with an error.</p>
<p>The default implementation is effectively a no-op; consult the documentation for specific engines to determine whether they have implemented support for destination locking (by overriding try_lock() and wait_lock()).</p>
<p><i>&quot;initialized&quot;</i><i></i></p>

<pre>  $engine-&gt;initialize unless $engine-&gt;initialized;
</pre>
<p>Returns true if the database has been initialized for Sqitch, and false if it has not.</p>
<p><i>&quot;initialize&quot;</i><i></i></p>

<pre>  $engine-&gt;initialize;
</pre>
<p>Initializes the target database for Sqitch by installing the Sqitch registry schema and/or tables. Should be overridden by subclasses. This implementation throws an exception</p> <h3>Abstract Instance Methods</h3>
<p>These methods must be overridden in subclasses.</p>
<p><i>&quot;try_lock&quot;</i><i></i></p>

<pre>  $engine-&gt;try_lock;
</pre>
<p>This method is called by &quot;lock_destination&quot;, and this default implementation simply returns true. May be overridden in subclasses to acquire a database lock that would prevent any other instance of Sqitch from making changes at the same time. If it cannot acquire the lock, it should immediately return false without waiting.</p>
<p><i>&quot;wait_lock&quot;</i><i></i></p>

<pre>  $engine-&gt;wait_lock;
</pre>
<p>This method is called by &quot;lock_destination&quot; when &quot;try_lock&quot; returns false. It must be implemented if &quot;try_lock&quot; is overridden; otherwise it throws an error when &quot;try_lock&quot; returns false. It should attempt to acquire the same lock as &quot;try_lock&quot;, but wait for it and time out after &quot;lock_timeout&quot; seconds.</p>
<p><i>&quot;begin_work&quot;</i><i></i></p>

<pre>  $engine-&gt;begin_work($change);
</pre>
<p>This method is called just before a change is deployed or reverted. It should create a lock to prevent any other processes from making changes to the database, to be freed in &quot;finish_work&quot; or &quot;rollback_work&quot;. Unlike &quot;lock_destination&quot;, this method generally starts a transaction for the duration of the deployment or reversion of a single change.</p>
<p><i>&quot;finish_work&quot;</i><i></i></p>

<pre>  $engine-&gt;finish_work($change);
</pre>
<p>This method is called after a change has been deployed or reverted. It should unlock the lock created by &quot;begin_work&quot;.</p>
<p><i>&quot;rollback_work&quot;</i><i></i></p>

<pre>  $engine-&gt;rollback_work($change);
</pre>
<p>This method is called after a change has been deployed or reverted and the logging of that change has failed. It should rollback changes started by &quot;begin_work&quot;.</p>
<p><i>&quot;_initialized&quot;</i><i></i></p>
<p>Returns true if the database has been initialized for Sqitch, and false if it has not.</p>
<p><i>&quot;_initialize&quot;</i><i></i></p>
<p>Initializes the target database for Sqitch by installing the Sqitch registry schema and/or tables. Should be overridden by subclasses. This implementation throws an exception.</p>
<p><i>&quot;register_project&quot;</i><i></i></p>

<pre>  $engine-&gt;register_project;
</pre>
<p>Registers the current project plan in the registry database. The implementation should insert the project name and URI if they have not already been inserted. If a project already exists with the same name but different URI, or a different name and the same URI, an exception should be thrown.</p>
<p><i>&quot;is_deployed_tag&quot;</i><i></i></p>

<pre>  say 'Tag deployed' if $engine-&gt;is_deployed_tag($tag);
</pre>
<p>Should return true if the tag has been applied to the database, and false if it has not.</p>
<p><i>&quot;is_deployed_change&quot;</i><i></i></p>

<pre>  say 'Change deployed' if $engine-&gt;is_deployed_change($change);
</pre>
<p>Should return true if the change has been deployed to the database, and false if it has not.</p>
<p><i>&quot;are_deployed_changes&quot;</i><i></i></p>

<pre>  say &quot;Change $_ is deployed&quot; for $engine-&gt;are_deployed_change(@changes);
</pre>
<p>Should return the IDs of any of the changes passed in that are currently deployed. Used by &quot;deploy&quot; to ensure that no changes already deployed are re-deployed.</p>
<p><i>&quot;change_id_for&quot;</i><i></i></p>

<pre>  say $engine-&gt;change_id_for(
      change  =&gt; $change_name,
      tag     =&gt; $tag_name,
      project =&gt; $project,
  );
</pre>
<p>Searches the database for the change with the specified name, tag, project, or ID. Returns &quot;undef&quot; if it matches no changes. If it matches more than one change, it returns the earliest deployed change if the &quot;first&quot; parameter is passed; otherwise it throws an exception The parameters are as follows:</p>
<dl> 
<dt>&quot;change&quot;</dt> 
<dd>The name of a change. Required unless &quot;tag&quot; or &quot;change_id&quot; is passed.</dd> 
<dt>&quot;change_id&quot;</dt> 
<dd>The ID of a change. Required unless &quot;tag&quot; or &quot;change&quot; is passed. Useful to determine whether an ID in a plan has been deployed to the database.</dd> 
<dt>&quot;tag&quot;</dt> 
<dd>The name of a tag. Required unless &quot;change&quot; is passed.</dd> 
<dt>&quot;project&quot;</dt> 
<dd>The name of the project to search. Defaults to the current project.</dd> 
<dt>&quot;first&quot;</dt> 
<dd>Return the earliest deployed change ID if the search matches more than one change. If false or not passed and more than one change is found, an exception will be thrown.</dd>
</dl>
<p>If both &quot;change&quot; and &quot;tag&quot; are passed, &quot;find_change_id&quot; will search for the last instance of the named change deployed <i>before</i> the tag.</p>
<p><i>&quot;changes_requiring_change&quot;</i><i></i></p>

<pre>  my @requiring = $engine-&gt;changes_requiring_change($change);
</pre>
<p>Returns a list of hash references representing currently deployed changes that require the passed change. When this method returns one or more hash references, the change should not be reverted. Each hash reference should contain the following keys:</p>
<dl> 
<dt>&quot;change_id&quot;</dt> 
<dd>The requiring change ID.</dd> 
<dt>&quot;change&quot;</dt> 
<dd>The requiring change name.</dd> 
<dt>&quot;project&quot;</dt> 
<dd>The project the requiring change is from.</dd> 
<dt>&quot;asof_tag&quot;</dt> 
<dd>Name of the first tag to be applied after the requiring change was deployed, if any.</dd>
</dl>
<p><i>&quot;log_deploy_change&quot;</i><i></i></p>

<pre>  $engine-&gt;log_deploy_change($change);
</pre>
<p>Should write the records to the registry necessary to indicate that the change has been deployed.</p>
<p><i>&quot;log_fail_change&quot;</i><i></i></p>

<pre>  $engine-&gt;log_fail_change($change);
</pre>
<p>Should write to the database event history a record reflecting that deployment of the change failed.</p>
<p><i>&quot;log_revert_change&quot;</i><i></i></p>

<pre>  $engine-&gt;log_revert_change($change);
</pre>
<p>Should write to and/or remove from the registry the records necessary to indicate that the change has been reverted.</p>
<p><i>&quot;log_new_tags&quot;</i><i></i></p>

<pre>  $engine-&gt;log_new_tags($change);
</pre>
<p>Given a change, if it has any tags that are not currently logged in the database, they should be logged. This is assuming, of course, that the change itself has previously been logged.</p>
<p><i>&quot;earliest_change_id&quot;</i><i></i></p>

<pre>  my $change_id = $engine-&gt;earliest_change_id($offset);
</pre>
<p>Returns the ID of the earliest applied change from the current project. With the optional $offset argument, the ID of the change the offset number of changes following the earliest change will be returned.</p>
<p><i>&quot;latest_change_id&quot;</i><i></i></p>

<pre>  my $change_id = $engine-&gt;latest_change_id;
  my $change_id = $engine-&gt;latest_change_id($offset);
</pre>
<p>Returns the ID of the latest applied change from the current project. With the optional $offset argument, the ID of the change the offset number of changes before the latest change will be returned.</p>
<p><i>&quot;deployed_changes&quot;</i><i></i></p>

<pre>  my @change_hashes = $engine-&gt;deployed_changes;
</pre>
<p>Returns a list of hash references, each representing a change from the current project in the order in which they were deployed. The keys in each hash reference must be:</p>
<dl> 
<dt>&quot;id&quot;</dt> 
<dd>The change ID.</dd> 
<dt>&quot;name&quot;</dt> 
<dd>The change name.</dd> 
<dt>&quot;project&quot;</dt> 
<dd>The name of the project with which the change is associated.</dd> 
<dt>&quot;note&quot;</dt> 
<dd>The note attached to the change.</dd> 
<dt>&quot;planner_name&quot;</dt> 
<dd>The name of the user who planned the change.</dd> 
<dt>&quot;planner_email&quot;</dt> 
<dd>The email address of the user who planned the change.</dd> 
<dt>&quot;timestamp&quot;</dt> 
<dd>An App::Sqitch::DateTime object representing the time the change was planned.</dd> 
<dt>&quot;tags&quot;</dt> 
<dd>An array reference of the tag names associated with the change.</dd>
</dl>
<p><i>&quot;deployed_changes_since&quot;</i><i></i></p>

<pre>  my @change_hashes = $engine-&gt;deployed_changes_since($change);
</pre>
<p>Returns a list of hash references, each representing a change from the current project deployed after the specified change. The keys in the hash references should be the same as for those returned by deployed_changes().</p>
<p><i>&quot;name_for_change_id&quot;</i><i></i></p>

<pre>  my $change_name = $engine-&gt;name_for_change_id($change_id);
</pre>
<p>Returns the tag-qualified name of the change identified by the ID. If a tag was applied to a change after that change, the name will be returned with the tag qualification, e.g., &quot;app_user@beta&quot;. Otherwise, it will include the symbolic tag @HEAD. e.g., &quot;widgets@HEAD&quot;. This value should be suitable for uniquely identifying the change, and passing to the &quot;get&quot; or &quot;index_of&quot; methods of App::Sqitch::Plan.</p>
<p><i>&quot;registered_projects&quot;</i><i></i></p>

<pre>  my @projects = $engine-&gt;registered_projects;
</pre>
<p>Returns a list of the names of Sqitch projects registered in the database.</p>
<p><i>&quot;current_state&quot;</i><i></i></p>

<pre>  my $state = $engine-&gt;current_state;
  my $state = $engine-&gt;current_state($project);
</pre>
<p>Returns a hash reference representing the current project deployment state of the database, or &quot;undef&quot; if the database has no changes deployed. If a project name is passed, the state will be returned for that project. Otherwise, the state will be returned for the local project.</p>
<p>The hash contains information about the last successfully deployed change, as well as any associated tags. The keys to the hash should include:</p>
<dl> 
<dt>&quot;project&quot;</dt> 
<dd>The name of the project for which the state is reported.</dd> 
<dt>&quot;change_id&quot;</dt> 
<dd>The current change ID.</dd> 
<dt>&quot;script_hash&quot;</dt> 
<dd>The deploy script SHA-1 hash.</dd> 
<dt>&quot;change&quot;</dt> 
<dd>The current change name.</dd> 
<dt>&quot;note&quot;</dt> 
<dd>A brief description of the change.</dd> 
<dt>&quot;tags&quot;</dt> 
<dd>An array reference of the names of associated tags.</dd> 
<dt>&quot;committed_at&quot;</dt> 
<dd>An App::Sqitch::DateTime object representing the date and time at which the change was deployed.</dd> 
<dt>&quot;committer_name&quot;</dt> 
<dd>Name of the user who deployed the change.</dd> 
<dt>&quot;committer_email&quot;</dt> 
<dd>Email address of the user who deployed the change.</dd> 
<dt>&quot;planned_at&quot;</dt> 
<dd>An App::Sqitch::DateTime object representing the date and time at which the change was added to the plan.</dd> 
<dt>&quot;planner_name&quot;</dt> 
<dd>Name of the user who added the change to the plan.</dd> 
<dt>&quot;planner_email&quot;</dt> 
<dd>Email address of the user who added the change to the plan.</dd>
</dl>
<p><i>&quot;current_changes&quot;</i><i></i></p>

<pre>  my $iter = $engine-&gt;current_changes;
  my $iter = $engine-&gt;current_changes($project);
  while (my $change = $iter-&gt;()) {
      say '* ', $change-&gt;{change};
  }
</pre>
<p>Returns a code reference that iterates over a list of the currently deployed changes in reverse chronological order. If a project name is not passed, the current project will be assumed. Each change is represented by a hash reference containing the following keys:</p>
<dl> 
<dt>&quot;change_id&quot;</dt> 
<dd>The current change ID.</dd> 
<dt>&quot;script_hash&quot;</dt> 
<dd>The deploy script SHA-1 hash.</dd> 
<dt>&quot;change&quot;</dt> 
<dd>The current change name.</dd> 
<dt>&quot;committed_at&quot;</dt> 
<dd>An App::Sqitch::DateTime object representing the date and time at which the change was deployed.</dd> 
<dt>&quot;committer_name&quot;</dt> 
<dd>Name of the user who deployed the change.</dd> 
<dt>&quot;committer_email&quot;</dt> 
<dd>Email address of the user who deployed the change.</dd> 
<dt>&quot;planned_at&quot;</dt> 
<dd>An App::Sqitch::DateTime object representing the date and time at which the change was added to the plan.</dd> 
<dt>&quot;planner_name&quot;</dt> 
<dd>Name of the user who added the change to the plan.</dd> 
<dt>&quot;planner_email&quot;</dt> 
<dd>Email address of the user who added the change to the plan.</dd>
</dl>
<p><i>&quot;current_tags&quot;</i><i></i></p>

<pre>  my $iter = $engine-&gt;current_tags;
  my $iter = $engine-&gt;current_tags($project);
  while (my $tag = $iter-&gt;()) {
      say '* ', $tag-&gt;{tag};
  }
</pre>
<p>Returns a code reference that iterates over a list of the currently deployed tags in reverse chronological order. If a project name is not passed, the current project will be assumed. Each tag is represented by a hash reference containing the following keys:</p>
<dl> 
<dt>&quot;tag_id&quot;</dt> 
<dd>The tag ID.</dd> 
<dt>&quot;tag&quot;</dt> 
<dd>The name of the tag.</dd> 
<dt>&quot;committed_at&quot;</dt> 
<dd>An App::Sqitch::DateTime object representing the date and time at which the tag was applied.</dd> 
<dt>&quot;committer_name&quot;</dt> 
<dd>Name of the user who applied the tag.</dd> 
<dt>&quot;committer_email&quot;</dt> 
<dd>Email address of the user who applied the tag.</dd> 
<dt>&quot;planned_at&quot;</dt> 
<dd>An App::Sqitch::DateTime object representing the date and time at which the tag was added to the plan.</dd> 
<dt>&quot;planner_name&quot;</dt> 
<dd>Name of the user who added the tag to the plan.</dd> 
<dt>&quot;planner_email&quot;</dt> 
<dd>Email address of the user who added the tag to the plan.</dd>
</dl>
<p><i>&quot;search_events&quot;</i><i></i></p>

<pre>  my $iter = $engine-&gt;search_events( %params );
  while (my $change = $iter-&gt;()) {
      say '* $change-&gt;{event}ed $change-&gt;{change}&quot;;
  }
</pre>
<p>Searches the deployment event log and returns an iterator code reference with the results. If no parameters are provided, a list of all events will be returned from the iterator reverse chronological order. The supported parameters are:</p>
<dl> 
<dt>&quot;event&quot;</dt> 
<dd>An array of the type of event to search for. Allowed values are &quot;deploy&quot;, &quot;revert&quot;, and &quot;fail&quot;.</dd> 
<dt>&quot;project&quot;</dt> 
<dd>Limit the events to those with project names matching the specified regular expression.</dd> 
<dt>&quot;change&quot;</dt> 
<dd>Limit the events to those with changes matching the specified regular expression.</dd> 
<dt>&quot;committer&quot;</dt> 
<dd>Limit the events to those logged for the actions of the committers with names matching the specified regular expression.</dd> 
<dt>&quot;planner&quot;</dt> 
<dd>Limit the events to those with changes who's planner's name matches the specified regular expression.</dd> 
<dt>&quot;limit&quot;</dt> 
<dd>Limit the number of events to the specified number.</dd> 
<dt>&quot;offset&quot;</dt> 
<dd>Skip the specified number of events.</dd> 
<dt>&quot;direction&quot;</dt> 
<dd>Return the results in the specified order, which must be a value matching &quot;/^(:?a|de)sc/i&quot; for &quot;ascending&quot; or &quot;descending&quot;.</dd>
</dl>
<p>Each event is represented by a hash reference containing the following keys:</p>
<dl> 
<dt>&quot;event&quot;</dt> 
<dd>The type of event, which is one of:</dd>
</dl> <dl> 
<dt>&quot;deploy&quot;</dt> 
 
<dt>&quot;revert&quot;</dt> 
 
<dt>&quot;fail&quot;</dt> 

</dl> 
<dl> 
<dt>&quot;project&quot;</dt> 
<dd>The name of the project with which the change is associated.</dd> 
<dt>&quot;change_id&quot;</dt> 
<dd>The change ID.</dd> 
<dt>&quot;change&quot;</dt> 
<dd>The name of the change.</dd> 
<dt>&quot;note&quot;</dt> 
<dd>A brief description of the change.</dd> 
<dt>&quot;tags&quot;</dt> 
<dd>An array reference of the names of associated tags.</dd> 
<dt>&quot;requires&quot;</dt> 
<dd>An array reference of the names of any changes required by the change.</dd> 
<dt>&quot;conflicts&quot;</dt> 
<dd>An array reference of the names of any changes that conflict with the change.</dd> 
<dt>&quot;committed_at&quot;</dt> 
<dd>An App::Sqitch::DateTime object representing the date and time at which the event was logged.</dd> 
<dt>&quot;committer_name&quot;</dt> 
<dd>Name of the user who deployed the change.</dd> 
<dt>&quot;committer_email&quot;</dt> 
<dd>Email address of the user who deployed the change.</dd> 
<dt>&quot;planned_at&quot;</dt> 
<dd>An App::Sqitch::DateTime object representing the date and time at which the change was added to the plan.</dd> 
<dt>&quot;planner_name&quot;</dt> 
<dd>Name of the user who added the change to the plan.</dd> 
<dt>&quot;planner_email&quot;</dt> 
<dd>Email address of the user who added the change to the plan.</dd>
</dl>
<p><i>&quot;run_file&quot;</i><i></i></p>

<pre>  $engine-&gt;run_file($file);
</pre>
<p>Should execute the commands in the specified file. This will generally be an SQL file to run through the engine's native client.</p>
<p><i>&quot;run_handle&quot;</i><i></i></p>

<pre>  $engine-&gt;run_handle($file_handle);
</pre>
<p>Should execute the commands in the specified file handle. The file handle's contents should be piped to the engine's native client.</p>
<p><i>&quot;load_change&quot;</i><i></i></p>

<pre>  my $change = $engine-&gt;load_change($change_id);
</pre>
<p>Given a deployed change ID, loads an returns a hash reference representing the change in the database. The keys should be the same as those in the hash references returned by deployed_changes(). Returns &quot;undef&quot; if the change has not been deployed.</p>
<p><i>&quot;change_offset_from_id&quot;</i><i></i></p>

<pre>  my $change = $engine-&gt;change_offset_from_id( $change_id, $offset );
</pre>
<p>Given a change ID and an offset, returns a hash reference of the data for a deployed change (with the same keys as defined for deployed_changes()) in the current project that was deployed $offset steps before the change identified by $change_id. If $offset is 0 or &quot;undef&quot;, the change represented by $change_id should be returned (just like load_change()). Otherwise, the change returned should be $offset steps from that change ID, where $offset may be positive (later step) or negative (earlier step). Returns &quot;undef&quot; if the change was not found or if the offset is more than the number of changes before or after the change, as appropriate.</p>
<p><i>&quot;change_id_offset_from_id&quot;</i><i></i></p>

<pre>  my $id = $engine-&gt;change_id_offset_from_id( $change_id, $offset );
</pre>
<p>Like change_offset_from_id() but returns the change ID rather than the change object.</p>
<p><i>&quot;planned_deployed_common_ancestor_id&quot;</i><i></i></p>

<pre>  my $change_id = $engine-&gt;planned_deployed_common_ancestor_id;
</pre>
<p>Compares the SHA1 hashes of the deploy scripts to their values at the time of deployment to the database and returns the latest change ID prior to any changes for which the values diverge. Used for the &quot;--modified&quot; option to the &quot;revert&quot; and &quot;rebase&quot; commands.</p>
<p><i>&quot;registry_version&quot;</i><i></i></p>
<p>Should return the current version of the target's registry.</p> <h2>See Also</h2>
<dl> 
<dt>sqitch</dt> 
<dd>The Sqitch command-line client.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
