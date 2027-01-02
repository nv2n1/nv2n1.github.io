---
title: "mini-buildd-api(1)"
name: "mini-buildd-api"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mini-buildd-api/"
description: "mini-buildd-api – Run API calls against a mini-buildd instance"
---

<p>mini-buildd-api – Run API calls against a mini-buildd instance</p> <h2>DESCRIPTION</h2>
<p>usage: mini-buildd-api [-h] [--version] [-l LOG_LEVEL] [-J] [--auto-confirm]</p>
<dl> 
<dt>[--auto-save-passwords] [--script-mode]</dt> 
<dd>&lt;call&gt; [options] ...</dd>
</dl>
<p>Run API calls against a mini-buildd instance</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-l</b>, <b>--log-level</b> LOG_LEVEL</dt> 
<dd>set log level (if none given, ['WARNING', 'mini_buildd.INFO'] is applied by default). May also be given as ``&lt;logger&gt;.&lt;level&gt;`` to effect individual loggers only, and multiple times (check existing logs for actual logger names). (default: None)</dd> 
<dt><b>-J</b>, <b>--json</b></dt> 
<dd>use parsable json output (default: False)</dd> 
<dt><b>--auto-confirm</b></dt> 
<dd>force-bypass extra confirmation (for confirmable calls) (default: False)</dd> 
<dt><b>--auto-save-passwords</b></dt> 
<dd>don't ask before saving passwords (via python3-keyring) (default: False)</dd> 
<dt><b>--script-mode</b></dt> 
<dd>force not to be interactive (default: False)</dd>
</dl> <h3>API calls (run 'mini-buildd-api &lt;call&gt; --help' for full single call help):</h3>
<dl> 
 
<dd>&lt;call&gt; [options]</dd>
</dl>
<dl> 
<dt>status</dt> 
<dd>Get status of this instance</dd>
<dd>JSON result description:</dd></dl>
<dl> 
<dt>{</dt> 
<dd>&quot;version&quot;: mini-buildd's version &quot;identity&quot;: Instance identity &quot;url&quot;: Instance URL (HTTP) &quot;incoming_url&quot;: Incoming URL (currently FTP) &quot;load&quot;: Instance's (0 =&lt; load &lt;= 1). If negative, the instance is stopped &quot;chroots&quot;: List of active chroots &quot;remotes&quot;: Active or auto-reactivatable remotes [&quot;repositories&quot;: Simplified structural representation of all repositories]</dd>
<dd>}</dd></dl>
<dl> 
<dt>Authorization: NONE</dt> 
<dd>.</dd> 
<dt>pub_key</dt> 
<dd>Get ASCII-armored GnuPG public key of this instance</dd>
<dd>Used to sign the APT repositories ('APT key') and for authorization across instances.</dd></dl>
<dl> 
<dt>See ``Customer's</dt> 
<dd>Manual, APT Bootstrap`` for ways to employ the APT key on yor local system.</dd> 
<dt>Authorization: NONE</dt> 
<dd>.</dd> 
<dt>dput_conf</dt> 
<dd>Get recommended dput config snippet</dd> 
<dt>Usually, this is for integration in your personal ``~/.dput.cf`` (which will work</dt> 
<dd>for both, ``dput`` and ``dput-ng``).</dd>
<dd>Administrators may add custom site targets via ``~mini-buildd/etc/dput.cf``.</dd></dl>
<dl> 
<dt>Authorization: NONE</dt> 
<dd>.</dd> 
<dt>sources_list</dt> 
<dd>Get sources.list (apt lines)</dd>
<dd>Usually, this output is put to a file like ``/etc/apt/sources.list.d/mini-buildd-xyz.list``.</dd></dl>
<dl> 
<dt>Authorization: NONE</dt> 
<dd>.</dd> 
<dt>ls</dt> 
<dd>List source package in repository</dd> 
<dt>Authorization: NONE</dt> 
<dd>.</dd> 
<dt>show</dt> 
<dd>Show source package in repository</dd> 
<dt>Authorization: NONE</dt> 
<dd>.</dd> 
<dt>search</dt> 
<dd>Search for source or binary package names in ``repositories``, ``builds`` and ``events``</dd>
<dd>Be cautious with binary package files found outside of ``repositories``:</dd></dl>
<dl> 
<dt>* Matches only found in ``builds`` usually failed installation as some criteria is not met.</dt> 
<dd>* Matches found in ``events`` originate from the initial (non source-only) user upload (and thus are local builds).</dd> 
<dt>Authorization: NONE</dt> 
<dd>.</dd> 
<dt>debdiff</dt> 
<dd>Compare two internal source packages</dd> 
<dt>Authorization: NONE</dt> 
<dd>.</dd> 
<dt>migrate</dt> 
<dd>Migrate source package</dd> 
<dt>Migrates a source package along with all its binary packages. If</dt> 
<dd>run for a rollback distribution, this will perform a rollback restore.</dd> 
<dt>Authorization: STAFF</dt> 
<dd>.</dd> 
<dt>remove</dt> 
<dd>Remove source package</dd>
<dd>Removes a source package along with all its binary packages.</dd></dl>
<dl> 
<dt>Authorization: ADMIN</dt> 
<dd>.</dd> 
<dt>port</dt> 
<dd>Port internal source package</dd> 
<dt>An internal 'port' is a no-changes (i.e., only the changelog will be adapted)</dt> 
<dd>rebuild of the given locally-installed package.</dd>
<dd>When ``from_distribution`` equals ``to_distribution``, a rebuild will be done.</dd></dl>
<dl> 
<dt>Authorization: STAFF</dt> 
<dd>.</dd> 
<dt>port_ext</dt> 
<dd>Port external source package</dd> 
<dt>An external 'port' is a no-changes (i.e., only the changelog will be adapted)</dt> 
<dd>rebuild of any given source package.</dd> 
<dt>Authorization: STAFF</dt> 
<dd>.</dd> 
<dt>retry</dt> 
<dd>Retry a previously failed source package</dd>
<dd>JSON result description:</dd> 
 
<dd>Changes file name that has been re-uploaded</dd></dl>
<dl> 
<dt>Authorization: STAFF</dt> 
<dd>.</dd> 
<dt>cancel</dt> 
<dd>Cancel an ongoing package build</dd> 
<dt>Authorization: STAFF</dt> 
<dd>.</dd> 
<dt>set_user_key</dt> 
<dd>Set a user's GnuPG public key</dd> 
<dt>Authorization: LOGIN</dt> 
<dd>.</dd> 
<dt>subscribe</dt> 
<dd>Subscribe to (email) notifications</dd> 
<dt>Authorization: LOGIN</dt> 
<dd>.</dd> 
<dt>unsubscribe</dt> 
<dd>Unsubscribe from (email) notifications</dd> 
<dt>Authorization: LOGIN</dt> 
<dd>.</dd> 
<dt>remake_chroots</dt> 
<dd>Remake chroots</dd>
<dd>Run actions 'remove', 'prepare', 'check' and 'activate'.</dd> 
 
<dd>This is a MAINTENANCE call: Daemon will be automatically STOPPED while running, any ongoing events will be CANCELED.</dd></dl>
<dl> 
<dt>Authorization: ADMIN</dt> 
<dd>.</dd> 
<dt>reindex</dt> 
<dd>Force repository reindex</dd> 
<dt>Usually, you reindex by doing an explicit ``check`` on a Repository</dt> 
<dd>instance <b>--</b> however, that method would not reindex in case the repository config is unchanged. Use this call if you feel you need it anyway for whatever reason.</dd> 
<dt>If you just upgraded from 2.2.x, it's recommended to run it once</dt> 
<dd>(2.4.x reindex additionally runs ``repreprop flood``, which may make some arch=all packages available for (subsequently) added architectures).</dd>
<dd>This is a MAINTENANCE call: Daemon will be automatically STOPPED while running, any ongoing events will be CANCELED.</dd></dl>
<dl> 
<dt>Authorization: ADMIN</dt> 
<dd>.</dd> 
<dt>start</dt> 
<dd>Start Daemon (accept incoming)</dd>
<dd>Does nothing if already started; will fail if Daemon instance is not activated.</dd></dl>
<dl> 
<dt>Authorization: ADMIN</dt> 
<dd>.</dd> 
<dt>stop</dt> 
<dd>Stop Daemon (stop accepting incoming)</dd>
<dd>Does nothing if already stopped. Any ongoing events will be CANCELED.</dd> 
 
<dd>This state is *not persisted*. Please *deactivate* the Daemon instance via :mbdpage:`setup` to persist over *mini-buildd service* restarts.</dd></dl>
<dl> 
<dt>Authorization: ADMIN</dt> 
<dd>.</dd> 
<dt>wake</dt> 
<dd>Wake a remote instance</dd> 
<dt>Authorization: STAFF</dt> 
<dd>.</dd> 
<dt>handshake</dt> 
<dd>Check if signed message matches a remote, reply our signed message on success</dd>
<dd>This is for internal use only.</dd></dl>
<dl> 
<dt>Authorization: NONE</dt> 
<dd>.</dd> 
<dt>cronjob</dt> 
<dd>Run a cron job now (out of schedule)</dd> 
<dt>Authorization: ADMIN</dt> 
<dd>.</dd> 
<dt>uploaders</dt> 
<dd>Get upload permissions for repositories</dd> 
<dt>Authorization: ADMIN</dt> 
<dd>.</dd> 
<dt>snapshot_ls</dt> 
<dd>Get list of repository snapshots for a distribution</dd> 
<dt>Authorization: NONE</dt> 
<dd>.</dd> 
<dt>snapshot_create</dt> 
<dd>Create a repository snapshot</dd> 
<dt>Authorization: ADMIN</dt> 
<dd>.</dd> 
<dt>snapshot_delete</dt> 
<dd>Delete a repository snapshot</dd> 
<dt>Authorization: ADMIN</dt> 
<dd>.</dd> 
<dt>debmirror</dt> 
<dd>Make local partial repository mirror via :debpkg:`debmirror`</dd> 
<dt>This may be useful if you plan on publishing a stripped-down (f.e., only certain repos,</dt> 
<dd>only ``stable``, omit rollbacks) variant of your repo somewhere remote.</dd> 
<dt>Authorization: ADMIN</dt> 
<dd>.</dd> 
<dt>keyring_packages</dt> 
<dd>Build keyring packages</dd> 
<dt>Authorization: ADMIN</dt> 
<dd>.</dd> 
<dt>test_packages</dt> 
<dd>Build test packages</dd> 
<dt>Authorization: ADMIN</dt> 
<dd>.</dd> 
<dt>setup</dt> 
<dd>Create, update or inspect your setup</dd>
<dd>This is a MAINTENANCE call: Daemon will be automatically STOPPED while running, any ongoing events will be CANCELED.</dd></dl>
<dl> 
<dt>Authorization: ADMIN</dt> 
<dd>.</dd>
</dl>
<p>Note: Uses ``python3-keyring`` to persist passwords (see ``man 1 keyring``)</p>
