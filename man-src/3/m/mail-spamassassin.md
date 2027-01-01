---
title: "Mail::SpamAssassin(3)"
name: "mail-spamassassin"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin/"
description: "Mail::SpamAssassin – Spam detector and markup engine"
---

<p>Mail::SpamAssassin – Spam detector and markup engine</p> <h2>SYNOPSIS</h2>
<pre><code>  my $spamtest = Mail::SpamAssassin-&gt;new();
  my $mail = $spamtest-&gt;parse($message);
  my $status = $spamtest-&gt;check($mail);
  if ($status-&gt;is_spam()) {
    $message = $status-&gt;rewrite_mail();
  }
  else {
    ...
  }
  ...
  $status-&gt;finish();
  $mail-&gt;finish();
  $spamtest-&gt;finish();</code></pre><h2>DESCRIPTION</h2>
<p>Mail::SpamAssassin is a module to identify spam using several methods including text analysis, internet-based realtime blocklists, statistical analysis, and internet-based hashing algorithms.</p>
<p>Using its rule base, it uses a wide range of heuristic tests on mail headers and body text to identify &quot;spam&quot;, also known as unsolicited bulk email. Once identified as spam, the mail can then be tagged as spam for later filtering using the user's own mail user agent application or at the mail transfer agent.</p>
<p>If you wish to use a command-line filter tool, try the &quot;spamassassin&quot; or the &quot;spamd&quot;/&quot;spamc&quot; tools provided.</p> <h2>METHODS</h2>
<dl> 
<dt>$t = Mail::SpamAssassin-&gt;new( { opt =&gt; val, ... } )</dt> 
<dd>Constructs a new &quot;Mail::SpamAssassin&quot; object. You may pass a hash reference to the constructor which may contain the following attribute- value pairs.</dd>
</dl> <dl> 
<dt>debug</dt> 
<dd>This is the debug options used to determine logging level. It exists to allow sections of debug messages (called &quot;facilities&quot;) to be enabled or disabled. If this is a string, it is treated as a comma-delimited list of the debug facilities. If it's a hash reference, then the keys are treated as the list of debug facilities and if it's a array reference, then the elements are treated as the list of debug facilities. <p>There are also two special cases: (1) if the special case of &quot;info&quot; is passed as a debug facility, then all informational messages are enabled; (2) if the special case of &quot;all&quot; is passed as a debug facility, then all debugging facilities are enabled.</p> </dd> 
<dt>rules_filename</dt> 
<dd>The filename/directory to load spam-identifying rules from. (optional)</dd> 
<dt>site_rules_filename</dt> 
<dd>The filename/directory to load site-specific spam-identifying rules from. (optional)</dd> 
<dt>userprefs_filename</dt> 
<dd>The filename to load preferences from. (optional)</dd> 
<dt>userstate_dir</dt> 
<dd>The directory user state is stored in. (optional)</dd> 
<dt>config_tree_recurse</dt> 
<dd>Set to 1 to recurse through directories when reading configuration files, instead of just reading a single level. (optional, default 0)</dd> 
<dt>config_text</dt> 
<dd>The text of all rules and preferences. If you prefer not to load the rules from files, read them in yourself and set this instead. As a result, this will override the settings for &quot;rules_filename&quot;, &quot;site_rules_filename&quot;, and &quot;userprefs_filename&quot;.</dd> 
<dt>pre_config_text</dt> 
<dd>Similar to &quot;config_text&quot;, this text is placed before config_text to allow an override of config files.</dd> 
<dt>post_config_text</dt> 
<dd>Similar to &quot;config_text&quot;, this text is placed after config_text to allow an override of config files.</dd> 
<dt>force_ipv4</dt> 
<dd>If set to 1, DNS or other network tests will prefer IPv4 and not attempt to use IPv6. Use if the existing tests for IPv6 availability produce incorrect results or crashes.</dd> 
<dt>force_ipv6</dt> 
<dd>For symmetry with force_ipv4: if set to 1, DNS or other network tests will prefer IPv6 and not attempt to use IPv4. Some plugins may disregard this setting and use whatever protocol family they are comfortable with.</dd> 
<dt>require_rules</dt> 
<dd>If set to 1, <b>init()</b> will die if no valid rules could be loaded. This is the default behaviour when called by &quot;spamassassin&quot; or &quot;spamd&quot;.</dd> 
<dt>languages_filename</dt> 
<dd>If you want to be able to use the language-guessing rule &quot;UNWANTED_LANGUAGE_BODY&quot;, and are using &quot;config_text&quot; instead of &quot;rules_filename&quot;, &quot;site_rules_filename&quot;, and &quot;userprefs_filename&quot;, you will need to set this. It should be the path to the <b>languages</b> file normally found in the SpamAssassin <b>rules</b> directory.</dd> 
<dt>local_tests_only</dt> 
<dd>If set to 1, no tests that require internet access will be performed. (default: 0)</dd> 
<dt>need_tags</dt> 
<dd>The option provides a way to avoid more expensive processing when it is known in advance that some information will not be needed by a caller. <p>A value of the option can either be a string (a comma-delimited list of tag names), or a reference to a list of individual tag names. A caller may provide the list in advance, specifying his intention to later collect the information through $pms-&gt;<b>get_tag()</b> calls. If a name of a tag starts with a 'NO' (case insensitive), it shows that a caller will not be interested in such tag, although there is no guarantee it would save any resources, nor that a tag value will be empty. Currently no built-in tags start with 'NO'. A later entry overrides previous one, e.g. ASN,NOASN,ASN,TIMING,NOASN is equivalent to TIMING,NOASN.</p> <p>For backward compatibility, all tags available as of version 3.2.4 will be available by default (unless disabled by NOtag), even if not requested through need_tags option. Future versions may provide new tags conditionally available.</p> <p>Currently the only tag that needs to be explicitly requested is 'TIMING'. Not requesting it can save a millisecond or two - it mostly serves to illustrate the usage of need_tags.</p> <p>Example: <br/> need_tags =&gt; 'TIMING,noLANGUAGES,RELAYCOUNTRY,ASN,noASNCIDR', or: <br/> need_tags =&gt; [qw(TIMING noLANGUAGES RELAYCOUNTRY ASN noASNCIDR)],</p> </dd> 
<dt>ignore_site_cf_files</dt> 
<dd>If set to 1, any rule files found in the &quot;site_rules_filename&quot; directory will be ignored. *.pre files (used for loading plugins) found in the &quot;site_rules_filename&quot; directory will still be used. (default: 0)</dd> 
<dt>dont_copy_prefs</dt> 
<dd>If set to 1, the user preferences file will not be created if it doesn't already exist. (default: 0)</dd> 
<dt>save_pattern_hits</dt> 
<dd>If set to 1, the patterns hit can be retrieved from the &quot;Mail::SpamAssassin::PerMsgStatus&quot; object. Used for debugging.</dd> 
<dt>home_dir_for_helpers</dt> 
<dd>If set, the <b>HOME</b> environment variable will be set to this value when using test applications that require their configuration data, such as Razor, Pyzor and DCC.</dd> 
<dt>username</dt> 
<dd>If set, the &quot;username&quot; attribute will use this as the current user's name. Otherwise, the default is taken from the runtime environment (ie. this process' effective UID under UNIX).</dd> 
<dt>skip_prng_reseeding</dt> 
<dd>If skip_prng_reseeding is set to true, the SpamAssassin library will <b>not</b> call <b>srand()</b> to reseed a pseudo-random number generator (PRNG). The <b>srand()</b> Perl function should be called during initialization of each child process, soon after forking. <p>Prior to version 3.4.0, calling <b>srand()</b> was handled by the SpamAssassin library.</p> <p>This setting requires the caller to decide when to call <b>srand()</b>. This choice may be desired to preserve the entropy of a PRNG. The default value of skip_prng_reseeding is false to maintain backward compatibility.</p> <p>This option should only be set by a caller if it calls <b>srand()</b> upon spawning child processes. Unless you are certain you need it, leave this setting as false.</p> <p>NOTE: The skip_prng_reseeding feature is implemented in spamd as of 3.4.0 which allows spamd to call <b>srand()</b> right after forking a child process.</p> </dd>
</dl> <p>If none of &quot;rules_filename&quot;, &quot;site_rules_filename&quot;, &quot;userprefs_filename&quot;, or &quot;config_text&quot; is set, the &quot;Mail::SpamAssassin&quot; module will search for the configuration files in the usual installed locations using the below variable definitions which can be passed in.</p>
<dl> 
<dt>PREFIX</dt> 
<dd>Used as the root for certain directory paths such as:  <pre>  '__prefix__/etc/mail/spamassassin'
  '__prefix__/etc/spamassassin'
    </pre> <p>Defaults to &quot;@@PREFIX@@&quot;.</p> </dd> 
<dt>DEF_RULES_DIR</dt> 
<dd>Location where the default rules are installed. Defaults to &quot;@@DEF_RULES_DIR@@&quot;.</dd> 
<dt>LOCAL_RULES_DIR</dt> 
<dd>Location where the local site rules are installed. Defaults to &quot;@@LOCAL_RULES_DIR@@&quot;.</dd> 
<dt>LOCAL_STATE_DIR</dt> 
<dd>Location of the local state directory, mainly used for installing updates via &quot;sa-update&quot; and compiling rulesets to native code. Defaults to &quot;@@LOCAL_STATE_DIR@@&quot;.</dd>
</dl> 
<dl> 
<dt>parse($message, $parse_now [, $suppl_attrib])</dt> 
<dd>Parse will return a Mail::SpamAssassin::Message object with just the headers parsed. When calling this function, there are two optional parameters that can be passed in: $message is either undef (which will use STDIN), a scalar - a string containing an entire message, a reference to such string, an array reference of the message with one line per array element, or either a file glob or an IO::File object which holds the entire contents of the message; and $parse_now, which specifies whether or not to create a MIME tree at parse time or later as necessary. <p>The <i>$parse_now</i><i></i> option, by default, is set to false (0). This allows SpamAssassin to not have to generate the tree of internal data nodes if the information is not going to be used. This is handy, for instance, when running &quot;spamassassin -d&quot;, which only needs the pristine header and body which is always parsed and stored by this function.</p> <p>The optional last argument <i>$suppl_attrib</i><i></i> provides a way for a caller to pass additional information about a message to SpamAssassin. It is either undef, or a ref to a hash where each key/value pair provides some supplementary attribute of the message, typically information that cannot be deduced from the message itself, or is hard to do so reliably, or would represent unnecessary work for SpamAssassin to obtain it. The argument will be stored to a Mail::SpamAssassin::Message object as 'suppl_attrib', thus made available to the rest of the code as well as to plugins. Possible attributes are:</p> </dd>
</dl> <dl> 
<dt>arc_signatures</dt> 
<dd>An array reference of ARC signatures. If this attribute is provided, SpamAssassin will not attempt to verify ARC signatures itself, but will use the provided signatures instead. This is useful when the caller has already verified the signatures and wants to avoid the overhead of verifying them again or if the message was truncated before being passed to SpamAssassin.</dd> 
<dt>body_size</dt> 
<dd>The original message body size. The caller may wish to provide this value if the message was truncated before being passed to SpamAssassin. The value will be stored as <i>$msg</i><i>-&gt;{pristine_body_length}</i> and used by an eval test &quot;check_body_length&quot;</dd> 
<dt>dkim_signatures</dt> 
<dd>An array reference of DKIM signatures. If this attribute is provided, SpamAssassin will not attempt to verify DKIM signatures itself, but will use the provided signatures instead. This is useful when the caller has already verified the signatures and wants to avoid the overhead of verifying them again or if the message was truncated before being passed to SpamAssassin.</dd> 
<dt>master_deadline</dt> 
<dd>This attribute is used to set a limit on the time SpamAssassin is allowed to spend before retuning a result. The value is a floating point number representing the time in seconds since the epoch. See the &quot;time_limit&quot; configuration option in &quot;MISCELLANEOUS OPTIONS&quot; in Mail::SpamAssassin::Conf for more details.</dd> 
<dt>mimepart_digests</dt> 
<dd>An array reference of digest codes (e.g. SHA1) of each MIME part. The caller may wish to provide this value if the message was truncated before being passed to SpamAssassin.</dd> 
<dt>originating</dt> 
<dd>A boolean value that indicates whether the message originated from the local system or, likewise, an authenticated roaming user. If this is set to true, SpamAssassin will consider all relays as trusted.</dd> 
<dt>return_path</dt> 
<dd>This attribute is used to set the Envelope From address that is used by the &quot;EnvelopeFrom&quot; pseudo-header and for various rules such as &quot;welcomelist_from&quot; and SPF checking. If this attribute is not provided, SpamAssassin will attempt to determine the Envelope From address from the message headers. If the caller knows the Envelope From address, it can be provided here to avoid any ambiguity. If the address is surrounded by angle brackets, they will be stripped.</dd> 
<dt>rule_hits</dt> 
<dd>A array reference of rule hits. Each element is a hash reference with the following keys: 'rule', 'area', 'score', 'defscore', 'value', 'ruletype', 'tflags', 'descr'. This is useful when the caller wants to include additional hits on the message that are not defined by SpamAssassin rules. For example, this can be used to include hits from external sources such as virus scanners or other spam filters.</dd>
</dl> <p>Example:</p>

<pre>    $msg = $sa-&gt;parse($message,0, {
        body_size       =&gt; 24284293,
        master_deadline =&gt; time() + 60,
        return_path     =&gt; 'foo@example.com',
        originating     =&gt; 0,
        rule_hits       =&gt; {
            rule   =&gt; '__TRUNCATED',
            score  =&gt; -0.1,
            area   =&gt; 'RAW: ',
            tflags =&gt; 'nice',
            descr  =&gt; &quot;Message size truncated to 10485760 B&quot; }
    });
</pre>
<p>If other attributes are provided, they will be silently ignored by SpamAssassin but will be available to plugins in &quot;$msg-&gt;{suppl_attrib}&quot;.</p> <dl> 
<dt>$status = $f-&gt;check ($mail)</dt> 
<dd>Check a mail, encapsulated in a &quot;Mail::SpamAssassin::Message&quot; object, to determine if it is spam or not. <p>Returns a &quot;Mail::SpamAssassin::PerMsgStatus&quot; object which can be used to test or manipulate the mail message.</p> <p>Note that the &quot;Mail::SpamAssassin&quot; object can be re-used for further messages without affecting this check; in OO terminology, the &quot;Mail::SpamAssassin&quot; object is a &quot;factory&quot;. However, if you do this, be sure to call the finish() method on the status objects when you're done with them.</p> </dd> 
<dt>$status = $f-&gt;check_message_text ($mailtext)</dt> 
<dd>Check a mail, encapsulated in a plain string $mailtext, to determine if it is spam or not. <p>Otherwise identical to check() above.</p> </dd> 
<dt>$status = $f-&gt;learn ($mail, $id, $isspam, $forget)</dt> 
<dd>Learn from a mail, encapsulated in a &quot;Mail::SpamAssassin::Message&quot; object. <p>If $isspam is set, the mail is assumed to be spam, otherwise it will be learnt as non-spam.</p> <p>If $forget is set, the attributes of the mail will be removed from both the non-spam and spam learning databases.</p> <p>$id is an optional message-identification string, used internally to tag the message. If it is &quot;undef&quot;, the Message-Id of the message will be used. It should be unique to that message.</p> <p>Returns a &quot;Mail::SpamAssassin::PerMsgLearner&quot; object which can be used to manipulate the learning process for each mail.</p> <p>Note that the &quot;Mail::SpamAssassin&quot; object can be re-used for further messages without affecting this check; in OO terminology, the &quot;Mail::SpamAssassin&quot; object is a &quot;factory&quot;. However, if you do this, be sure to call the finish() method on the learner objects when you're done with them.</p> <p>learn() and check() can be run using the same factory. init_learner() must be called before using this method.</p> </dd> 
<dt>$f-&gt;init_learner ( [ { opt =&gt; val, ... } ] )</dt> 
<dd>Initialise learning. You may pass the following attribute-value pairs to this method.</dd>
</dl> <dl> 
<dt>caller_will_untie</dt> 
<dd>Whether or not the code calling this method will take care of untie'ing from the Bayes databases (by calling finish_learner()) (optional, default 0).</dd> 
<dt>force_expire</dt> 
<dd>Should an expiration run be forced to occur immediately? (optional, default 0).</dd> 
<dt>learn_to_journal</dt> 
<dd>Should learning data be written to the journal, instead of directly to the databases? (optional, default 0).</dd> 
<dt>wait_for_lock</dt> 
<dd>Whether or not to wait a long time for locks to complete (optional, default 0).</dd> 
<dt>opportunistic_expire_check_only</dt> 
<dd>During the opportunistic journal sync and expire check, don't actually do the expire but report back whether or not it should occur (optional, default 0).</dd> 
<dt>no_relearn</dt> 
<dd>If doing a learn operation, and the message has already been learned as the opposite type, don't re-learn the message.</dd>
</dl> 
<dl> 
<dt>$f-&gt;rebuild_learner_caches ({ opt =&gt; val })</dt> 
<dd>Rebuild any cache databases; should be called after the learning process. Options include: &quot;verbose&quot;, which will output diagnostics to &quot;stdout&quot; if set to 1.</dd> 
<dt>$f-&gt;finish_learner ()</dt> 
<dd>Finish learning.</dd> 
<dt>$f-&gt;<b>dump_bayes_db()</b></dt> 
<dd>Dump the contents of the Bayes DB</dd> 
<dt>$f-&gt;signal_user_changed ( [ { opt =&gt; val, ... } ] )</dt> 
<dd>Signals that the current user has changed (possibly using &quot;setuid&quot;), meaning that SpamAssassin should close any per-user databases it has open, and re-open using ones appropriate for the new user. <p>Note that this should be called <i>after</i> reading any per-user configuration, as that data may override some paths opened in this method. You may pass the following attribute-value pairs:</p> </dd>
</dl> <dl> 
<dt>username</dt> 
<dd>The username of the user. This will be used for the &quot;username&quot; attribute.</dd> 
<dt>user_dir</dt> 
<dd>A directory to use as a 'home directory' for the current user's data, overriding the system default. This directory must be readable and writable by the process. Note that the resulting &quot;userstate_dir&quot; will be the &quot;.spamassassin&quot; subdirectory of this dir.</dd> 
<dt>userstate_dir</dt> 
<dd>A directory to use as a directory for the current user's data, overriding the system default. This directory must be readable and writable by the process. The default is &quot;user_dir/.spamassassin&quot;.</dd>
</dl> 
<dl> 
<dt>$f-&gt;report_as_spam ($mail, $options)</dt> 
<dd>Report a mail, encapsulated in a &quot;Mail::SpamAssassin::Message&quot; object, as human-verified spam. This will submit the mail message to live, collaborative, spam-blocker databases, allowing other users to block this message. <p>It will also submit the mail to SpamAssassin's Bayesian learner.</p> <p>Options is an optional reference to a hash of options. Currently these can be:</p> </dd>
</dl> <dl> 
<dt>dont_report_to_dcc</dt> 
<dd>Inhibits reporting of the spam to DCC.</dd> 
<dt>dont_report_to_pyzor</dt> 
<dd>Inhibits reporting of the spam to Pyzor.</dd> 
<dt>dont_report_to_razor</dt> 
<dd>Inhibits reporting of the spam to Razor.</dd> 
<dt>dont_report_to_spamcop</dt> 
<dd>Inhibits reporting of the spam to SpamCop.</dd>
</dl> 
<dl> 
<dt>$f-&gt;revoke_as_spam ($mail, $options)</dt> 
<dd>Revoke a mail, encapsulated in a &quot;Mail::SpamAssassin::Message&quot; object, as human-verified ham (non-spam). This will revoke the mail message from live, collaborative, spam-blocker databases, allowing other users to block this message. <p>It will also submit the mail to SpamAssassin's Bayesian learner as nonspam.</p> <p>Options is an optional reference to a hash of options. Currently these can be:</p> </dd>
</dl> <dl> 
<dt>dont_report_to_razor</dt> 
<dd>Inhibits revoking of the spam to Razor.</dd>
</dl> 
<dl> 
<dt>$f-&gt;add_address_to_welcomelist ($addr, $cli_p)</dt> 
<dd>Previously add_address_to_whitelist which will work interchangeably until 4.1. <p>Given a string containing an email address, add it to the automatic welcomelist database.</p> <p>If $cli_p is set then underlying plugin may give visual feedback on additions/failures.</p> </dd> 
<dt>$f-&gt;add_all_addresses_to_welcomelist ($mail, $cli_p)</dt> 
<dd>Previously add_all_addresses_to_whitelist which will work interchangeably until 4.1. <p>Given a mail message, find as many addresses in the usual headers (To, Cc, From etc.), and the message body, and add them to the automatic welcomelist database.</p> <p>If $cli_p is set then underlying plugin may give visual feedback on additions/failures.</p> </dd> 
<dt>$f-&gt;remove_address_from_welcomelist ($addr, $cli_p)</dt> 
<dd>Previously remove_address_from_whitelist which will work interchangeably until 4.1. <p>Given a string containing an email address, remove it from the automatic welcomelist database.</p> <p>If $cli_p is set then underlying plugin may give visual feedback on additions/failures.</p> </dd> 
<dt>$f-&gt;remove_all_addresses_from_welcomelist ($mail, $cli_p)</dt> 
<dd>Previously remove_all_addresses_from_whitelist which will work interchangeably until 4.1. <p>Given a mail message, find as many addresses in the usual headers (To, Cc, From etc.), and the message body, and remove them from the automatic welcomelist database.</p> <p>If $cli_p is set then underlying plugin may give visual feedback on additions/failures.</p> </dd> 
<dt>$f-&gt;add_address_to_blocklist ($addr, $cli_p)</dt> 
<dd>Previously add_address_to_blacklist which will work interchangeably until 4.1. <p>Given a string containing an email address, add it to the automatic welcomelist database with a high score, effectively blocklisting them.</p> <p>If $cli_p is set then underlying plugin may give visual feedback on additions/failures.</p> </dd> 
<dt>$f-&gt;add_all_addresses_to_blocklist ($mail, $cli_p)</dt> 
<dd>Previously add_all_addresses_to_blacklist which will work interchangeably until 4.1. <p>Given a mail message, find addresses in the From headers and add them to the automatic welcomelist database with a high score, effectively blocklisting them.</p> <p>Note that To and Cc addresses are not used.</p> <p>If $cli_p is set then underlying plugin may give visual feedback on additions/failures.</p> </dd> 
<dt>$text = $f-&gt;remove_spamassassin_markup ($mail)</dt> 
<dd>Returns the text of the message, with any SpamAssassin-added text (such as the report, or X-Spam-Status headers) stripped. <p>Note that the <b>$mail</b><b></b> object is not modified.</p> <p>Warning: if the input message in <b>$mail</b><b></b> contains a mixture of CR-LF (Windows-style) and LF (UNIX-style) line endings, it will be &quot;canonicalized&quot; to use one or the other consistently throughout.</p> </dd> 
<dt>$f-&gt;read_scoreonly_config ($filename)</dt> 
<dd>Read a configuration file and parse user preferences from it. <p>User preferences are as defined in the &quot;Mail::SpamAssassin::Conf&quot; manual page. In other words, they include scoring options, scores, welcomelists and blocklists, and so on, but do not include rule definitions, privileged settings, etc. unless &quot;allow_user_rules&quot; is enabled; and they never include the administrator settings.</p> </dd> 
<dt>$f-&gt;load_scoreonly_sql ($username)</dt> 
<dd>Read configuration parameters from SQL database and parse scores from it. This will only take effect if the perl &quot;DBI&quot; module is installed, and the configuration parameters &quot;user_scores_dsn&quot;, &quot;user_scores_sql_username&quot;, and &quot;user_scores_sql_password&quot; are set correctly. <p>The username in $username will also be used for the &quot;username&quot; attribute of the Mail::SpamAssassin object.</p> </dd> 
<dt>$f-&gt;load_scoreonly_ldap ($username)</dt> 
<dd>Read configuration parameters from an LDAP server and parse scores from it. This will only take effect if the perl &quot;Net::LDAP&quot; and &quot;URI&quot; modules are installed, and the configuration parameters &quot;user_scores_dsn&quot;, &quot;user_scores_ldap_username&quot;, and &quot;user_scores_ldap_password&quot; are set correctly. <p>The username in $username will also be used for the &quot;username&quot; attribute of the Mail::SpamAssassin object.</p> </dd> 
<dt>$f-&gt;set_persistent_address_list_factory ($factoryobj)</dt> 
<dd>Set the persistent address list factory, used to create objects for the automatic welcomelist algorithm's persistent-storage back-end. See &quot;Mail::SpamAssassin::PersistentAddrList&quot; for the API these factory objects must implement, and the API the objects they produce must implement.</dd> 
<dt>$f-&gt;compile_now ($use_user_prefs, $keep_userstate)</dt> 
<dd>Compile all patterns, load all configuration files, and load all possibly-required Perl modules. <p>Normally, Mail::SpamAssassin uses lazy evaluation where possible, but if you plan to <b>fork()</b> or start a new perl interpreter thread to process a message, this is suboptimal, as each process/thread will have to perform these actions.</p> <p>Call this function in the master thread or process to perform the actions straight away, so that the sub-processes will not have to.</p> <p>If $use_user_prefs is 0, this will initialise the SpamAssassin configuration without reading the per-user configuration file and it will assume that you will call &quot;read_scoreonly_config&quot; at a later point.</p> <p>If $keep_userstate is true, <b>compile_now()</b> will revert any configuration options which have a default with <i>__userstate__</i> in it post-<b>init()</b>, and then re-change the option before returning. This lets you change <i>$ENV</i><i>{'HOME'}</i> to a temp directory, have <b>compile_now()</b> and create any files there as necessary without disturbing the actual files as changed by a configuration option. By default, this is disabled.</p> </dd> 
<dt>$f-&gt;debug_diagnostics ()</dt> 
<dd>Output some diagnostic information, useful for debugging SpamAssassin problems.</dd> 
<dt>$failed = $f-&gt;lint_rules ()</dt> 
<dd>Syntax-check the current set of rules. Returns the number of syntax errors discovered, or 0 if the configuration is valid.</dd> 
<dt>$f-&gt;<b>finish()</b></dt> 
<dd>Destroy this object, so that it will be garbage-collected once it goes out of scope. The object will no longer be usable after this method is called.</dd> 
<dt>$fullpath = $f-&gt;find_rule_support_file ($filename)</dt> 
<dd>Find a rule-support file, such as &quot;languages&quot; or &quot;triplets.txt&quot;, in the system-wide rules directory, and return its full path if it exists, or undef if it doesn't exist. <p>(This API was added in SpamAssassin 3.1.1.)</p> </dd> 
<dt>$f-&gt;create_default_prefs ($filename, $username [ , $userdir ] )</dt> 
<dd>Copy default preferences file into home directory for later use and modification, if it does not already exist and &quot;dont_copy_prefs&quot; is not set.</dd> 
<dt>$f-&gt;copy_config ( [ $source ], [ $dest ] )</dt> 
<dd>Used for daemons to keep a persistent Mail::SpamAssassin object's configuration correct if switching between users. Pass an associative array reference as either $source or $dest, and set the other to 'undef' so that the object will use its current configuration. i.e.:  <pre>  # create object w/ configuration
  my $spamtest = Mail::SpamAssassin-&gt;new( ... );
  # backup configuration to %conf_backup
  my %conf_backup;
  $spamtest-&gt;copy_config(undef, \%conf_backup) ||
    die &quot;config: error returned from copy_config!\n&quot;;
  ... do stuff, perhaps modify the config, etc ...
  # reset the configuration back to the original
  $spamtest-&gt;copy_config(\%conf_backup, undef) ||
    die &quot;config: error returned from copy_config!\n&quot;;
    </pre> <p>Note that the contents of the associative arrays should be considered opaque by calling code.</p> </dd> 
<dt>@plugins = $f-&gt;get_loaded_plugins_list ( )</dt> 
<dd>Return the list of plugins currently loaded by this SpamAssassin object's configuration; each entry in the list is an object of type &quot;Mail::SpamAssassin::Plugin&quot;. <p>(This API was added in SpamAssassin 3.2.0.)</p> </dd>
</dl> <h2>PREREQUISITES</h2>
<p>&quot;HTML::Parser&quot; &quot;Sys::Syslog&quot;</p> <h2>MORE DOCUMENTATION</h2>
<p>See also &lt;https://spamassassin.apache.org/&gt; and &lt;https://wiki.apache.org/spamassassin/&gt; for more information.</p> <h2>SEE ALSO</h2>
<p><b>Mail::SpamAssassin::Conf</b>(3) <b>Mail::SpamAssassin::PerMsgStatus</b>(3) <b><a href="/docs/linux/man/1-spamassassin/">spamassassin</a></b>(1) <b><a href="/docs/linux/man/1-sa-update/">sa-update</a></b>(1)</p> <h2>BUGS</h2>
<p>See &lt;https://bz.apache.org/SpamAssassin/&gt;</p> <h2>AUTHORS</h2>
<p>The SpamAssassin(tm) Project &lt;https://spamassassin.apache.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>SpamAssassin is distributed under the Apache License, Version 2.0, as described in the file &quot;LICENSE&quot; included with the distribution.</p> <h2>AVAILABILITY</h2>
<p>The latest version of this library is likely to be available from CPAN as well as:</p>
<p>&lt;https://spamassassin.apache.org/&gt;</p>
