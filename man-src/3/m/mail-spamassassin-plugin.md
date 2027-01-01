---
title: "Mail::SpamAssassin::Plugin(3)"
name: "mail-spamassassin-plugin"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin/"
description: "Mail::SpamAssassin::Plugin – SpamAssassin plugin base class"
---

<p>Mail::SpamAssassin::Plugin – SpamAssassin plugin base class</p> <h2>SYNOPSIS</h2>
<h3>SpamAssassin configuration:</h3><pre><code>  loadplugin MyPlugin /path/to/myplugin.pm</code></pre><h3>Perl code:</h3><pre><code>  package MyPlugin;
  use Mail::SpamAssassin::Plugin;
  our @ISA = qw(Mail::SpamAssassin::Plugin);
  sub new {
    my ($class, $mailsa) = @_;
    # the usual perlobj boilerplate to create a subclass object
    $class = ref($class) || $class;
    my $self = $class-&gt;SUPER::new($mailsa);
    bless ($self, $class);
    # then register an eval rule, if desired...
    $self-&gt;register_eval_rule ("check_for_foo");
    # and return the new plugin object
    return $self;
  }
  ...methods...
  1;</code></pre><h2>DESCRIPTION</h2>
<p>This is the base class for SpamAssassin plugins; all plugins must be objects that implement this class.</p>
<p>This class provides no-op stub methods for all the callbacks that a plugin can receive. It is expected that your plugin will override one or more of these stubs to perform its actions.</p>
<p>SpamAssassin implements a plugin chain; each callback event is passed to each of the registered plugin objects in turn. Any plugin can call &quot;$self-&gt;inhibit_further_callbacks()&quot; to block delivery of that event to later plugins in the chain. This is useful if the plugin has handled the event, and there will be no need for later plugins to handle it as well.</p>
<p>If you're looking to write a simple eval rule, skip straight to register_eval_rule(), below.</p> <h2>INTERFACE</h2>
<p>In all the plugin APIs below, &quot;options&quot; refers to a reference to a hash containing name-value pairs. This is used to ensure future-compatibility, in that we can add new options in future without affecting objects built to an earlier version of the API.</p>
<p>For example, here would be how to print out the &quot;line&quot; item in a parse_config() method:</p>

<pre>  sub parse_config {
    my ($self, $opts) = @_;
    print &quot;MyPlugin: parse_config got &quot;.$opts-&gt;{line}.&quot;\n&quot;;
  }
</pre> <h2>METHODS</h2>
<p>The following methods can be overridden by subclasses to handle events.</p>
<dl> 
<dt>$plugin = MyPluginClass-&gt;new ($mailsaobject)</dt> 
<dd>Constructor. Plugins that need to register themselves will need to define their own; the default super-class constructor will work fine for plugins that just override a method. <p>Note that subclasses must provide the $mailsaobject to the superclass constructor, like so:</p>  <pre>  my $self = $class-&gt;SUPER::new($mailsaobject);
    </pre> <p>Lifecycle note: plugins that will need to store per-scan state should not store that on the Plugin object; instead this should be stored on the PerMsgStatus object, see check_start() below. It is also likewise recommended that configuration settings be stored on the Conf object; see parse_config().</p> </dd> 
<dt>$plugin-&gt;parse_config ( { options ... } )</dt> 
<dd>Parse a configuration line that hasn't already been handled. &quot;options&quot; is a reference to a hash containing these options:</dd>
</dl> <dl> 
<dt>line</dt> 
<dd>The line of configuration text to parse. This has leading and trailing whitespace, and comments, removed.</dd> 
<dt>key</dt> 
<dd>The configuration key; ie. the first &quot;word&quot; on the line.</dd> 
<dt>value</dt> 
<dd>The configuration value; everything after the first &quot;word&quot; and any whitespace after that.</dd> 
<dt>conf</dt> 
<dd>The &quot;Mail::SpamAssassin::Conf&quot; object on which the configuration data should be stored.</dd> 
<dt>user_config</dt> 
<dd>A boolean: 1 if reading a user's configuration, 0 if reading the system-wide configuration files.</dd>
</dl> <p>If the configuration line was a setting that is handled by this plugin, the method implementation should call &quot;$self-&gt;inhibit_further_callbacks()&quot;.</p>
<p>If the setting is not handled by this plugin, the method should return 0 so that a later plugin may handle it, or so that SpamAssassin can output a warning message to the user if no plugin understands it.</p>
<p>Lifecycle note: it is suggested that configuration be stored on the &quot;Mail::SpamAssassin::Conf&quot; object in use, instead of the plugin object itself. That can be found as &quot;$plugin-&gt;{main}-&gt;{conf}&quot;, or as &quot;conf&quot; in the $options hash reference above. By storing it on &quot;conf&quot;, this allows per-user and system-wide configuration precedence to be dealt with correctly.</p> <dl> 
<dt>$plugin-&gt;finish_parsing_start ( { options ... } )</dt> 
<dd>Signals that the system-wide configuration has been completely read, but internal data structures are not yet created. It is possible to use this hook to dynamically change the configuration already read in or add new config options. <p>&quot;options&quot; is a reference to a hash containing these options:</p> </dd>
</dl> <dl> 
<dt>conf</dt> 
<dd>The &quot;Mail::SpamAssassin::Conf&quot; object on which the configuration data should be stored.</dd>
</dl> <p>Note: there are no guarantees that the internal data structures of SpamAssassin will not change from release to release. In particular to this plugin hook, if you modify the rules data structures in a third-party plugin, all bets are off until such time that an API is present for modifying that configuration data.</p> <dl> 
<dt>$plugin-&gt;finish_parsing_end ( { options ... } )</dt> 
<dd>Signals that the system-wide configuration parsing has just finished, and SpamAssassin is nearly ready to check messages. <p>&quot;options&quot; is a reference to a hash containing these options:</p> </dd>
</dl> <dl> 
<dt>conf</dt> 
<dd>The &quot;Mail::SpamAssassin::Conf&quot; object on which the configuration data should be stored.</dd>
</dl> <p>Note: there are no guarantees that the internal data structures of SpamAssassin will not change from release to release. In particular to this plugin hook, if you modify the rules data structures in a third-party plugin, all bets are off until such time that an API is present for modifying that configuration data.</p> <dl> 
<dt>$plugin-&gt;user_conf_parsing_start ( { options ... } )</dt> 
<dd>Signals that the per-user configuration has been completely read, but not converted to internal data structures. It is possible to use this hook to dynamically change the configuration already read in or add new config options. <p>If &quot;allow_user_rules&quot; is enabled in the configuration, it is possible that additional rules have been added since the &quot;finish_parsing_start&quot; plugin hook invocation was called.</p> </dd>
</dl> <dl> 
<dt>conf</dt> 
<dd>The &quot;Mail::SpamAssassin::Conf&quot; object on which the configuration data should be stored.</dd>
</dl> <p>Note: there are no guarantees that the internal data structures of SpamAssassin will not change from release to release. In particular to this plugin hook, if you modify the rules data structures in a third-party plugin, all bets are off until such time that an API is present for modifying that configuration data.</p> <dl> 
<dt>$plugin-&gt;user_conf_parsing_end ( { options ... } )</dt> 
<dd>Signals that the per-user configuration parsing has just finished, and SpamAssassin is nearly ready to check messages. If &quot;allow_user_rules&quot; is enabled in the configuration, it is possible that additional rules have been added since the &quot;finish_parsing_end&quot; plugin hook invocation was called. <p>&quot;options&quot; is a reference to a hash containing these options:</p> </dd>
</dl> <dl> 
<dt>conf</dt> 
<dd>The &quot;Mail::SpamAssassin::Conf&quot; object on which the configuration data should be stored.</dd>
</dl> <p>Note: there are no guarantees that the internal data structures of SpamAssassin will not change from release to release. In particular to this plugin hook, if you modify the rules data structures in a third-party plugin, all bets are off until such time that an API is present for modifying that configuration data.</p> <dl> 
<dt>$plugin-&gt;signal_user_changed ( { options ... } )</dt> 
<dd>Signals that the current user has changed for a new one.</dd>
</dl> <dl> 
<dt>username</dt> 
<dd>The new user's username.</dd> 
<dt>user_dir</dt> 
<dd>The new user's home directory. (equivalent to &quot;~&quot;.)</dd> 
<dt>userstate_dir</dt> 
<dd>The new user's storage directory. (equivalent to &quot;~/.spamassassin&quot;.)</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;services_authorized_for_username ( { options ... } )</dt> 
<dd>Validates that a given username is authorized to use certain services. <p>In order to authorize a user, the plugin should first check that it can handle any of the services passed into the method and then set the value for each allowed service to true (or any non-negative value).</p> <p>The current supported services are: bayessql</p> </dd>
</dl> <dl> 
<dt>username</dt> 
<dd>A username</dd> 
<dt>services</dt> 
<dd>Reference to a hash containing the services you want to check. <p>{</p>  <pre>  'bayessql' =&gt; 0
    </pre> <p>}</p> </dd> 
<dt>conf</dt> 
<dd>The &quot;Mail::SpamAssassin::Conf&quot; object on which the configuration data should be stored.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;compile_now_start ( { options ... } )</dt> 
<dd>This is called at the beginning of <b>Mail::SpamAssassin::compile_now()</b> so plugins can do any necessary initialization for multi-process SpamAssassin (such as spamd or mass-check -j).</dd>
</dl> <dl> 
<dt>use_user_prefs</dt> 
<dd>The value of $use_user_prefs option in <b>compile_now()</b>.</dd> 
<dt>keep_userstate</dt> 
<dd>The value of $keep_userstate option in <b>compile_now()</b>.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;compile_now_finish ( { options ... } )</dt> 
<dd>This is called at the end of <b>Mail::SpamAssassin::compile_now()</b> so plugins can do any necessary initialization for multi-process SpamAssassin (such as spamd or mass-check -j).</dd>
</dl> <dl> 
<dt>use_user_prefs</dt> 
<dd>The value of $use_user_prefs option in <b>compile_now()</b>.</dd> 
<dt>keep_userstate</dt> 
<dd>The value of $keep_userstate option in <b>compile_now()</b>.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;check_start ( { options ... } )</dt> 
<dd>Signals that a message check operation is starting.</dd>
</dl> <dl> 
<dt>permsgstatus</dt> 
<dd>The &quot;Mail::SpamAssassin::PerMsgStatus&quot; context object for this scan. <p>Lifecycle note: it is recommended that rules that need to track test state on a per-scan basis should store that state on this object, not on the plugin object itself, since the plugin object will be shared between all active scanners.</p> <p>The message being scanned is accessible through the &quot;$permsgstatus-&gt;get_message()&quot; API; there are a number of other public APIs on that object, too. See &quot;Mail::SpamAssassin::PerMsgStatus&quot; perldoc.</p> </dd>
</dl> 
<dl> 
<dt>$plugin-&gt;check_main ( { options ... } )</dt> 
<dd>Signals that a message should be checked. Note that implementations of this hook should return 1.</dd>
</dl> <dl> 
<dt>permsgstatus</dt> 
<dd>The &quot;Mail::SpamAssassin::PerMsgStatus&quot; context object for this scan.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;check_tick ( { options ... } )</dt> 
<dd>Called periodically during a message check operation. A callback set for this method is a good place to run through an event loop dealing with network events triggered in a &quot;parse_metadata&quot; method, for example.</dd>
</dl> <dl> 
<dt>permsgstatus</dt> 
<dd>The &quot;Mail::SpamAssassin::PerMsgStatus&quot; context object for this scan.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;check_dnsbl ( { options ... } )</dt> 
<dd>Called when DNSBL or other network lookups are being launched, implying current running priority of -100. This is the place to start your own asynchronously-started network lookups.</dd>
</dl> <dl> 
<dt>permsgstatus</dt> 
<dd>The &quot;Mail::SpamAssassin::PerMsgStatus&quot; context object for this scan.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;check_post_dnsbl ( { options ... } )</dt> 
<dd>Called after the DNSBL results have been harvested. This is a good place to harvest your own asynchronously-started network lookups.</dd>
</dl> <dl> 
<dt>permsgstatus</dt> 
<dd>The &quot;Mail::SpamAssassin::PerMsgStatus&quot; context object for this scan.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;check_cleanup ( { options ... } )</dt> 
<dd>Called just before message check is finishing and before possible auto-learning. This is guaranteed to be always called, unlike check_tick and check_post_dnsbl. Used for cleaning up left callbacks or forked children etc, last chance to make rules hit.</dd>
</dl> <dl> 
<dt>permsgstatus</dt> 
<dd>The &quot;Mail::SpamAssassin::PerMsgStatus&quot; context object for this scan.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;check_post_learn ( { options ... } )</dt> 
<dd>Called after auto-learning may (or may not) have taken place. If you wish to perform additional learning, whether or not auto-learning happens, this is the place to do it.</dd>
</dl> <dl> 
<dt>permsgstatus</dt> 
<dd>The &quot;Mail::SpamAssassin::PerMsgStatus&quot; context object for this scan.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;check_end ( { options ... } )</dt> 
<dd>Signals that a message check operation has just finished, and the results are about to be returned to the caller.</dd>
</dl> <dl> 
<dt>permsgstatus</dt> 
<dd>The &quot;Mail::SpamAssassin::PerMsgStatus&quot; context object for this scan. The current score, names of rules that hit, etc. can be retrieved using the public APIs on this object.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;finish_tests ( { options ... } )</dt> 
<dd>Called via &quot;Mail::SpamAssassin::finish&quot;. This should clear up any tests that a plugin has added to the namespace. <p>In certain circumstances, plugins may find it useful to compile perl functions from the ruleset, on the fly. It is important to remove these once the &quot;Mail::SpamAssassin&quot; object is deleted, however, and this API allows this.</p> <p>Each plugin is responsible for its own generated perl functions.</p> </dd>
</dl> <dl> 
<dt>conf</dt> 
<dd>The &quot;Mail::SpamAssassin::Conf&quot; object on which the configuration data should be stored.</dd>
</dl> <p>See also the &quot;register_generated_rule_method&quot; helper API, below.</p> <dl> 
<dt>$plugin-&gt;extract_metadata ( { options ... } )</dt> 
<dd>Signals that a message is being mined for metadata. Some plugins may wish to add their own metadata as well.</dd>
</dl> <dl> 
<dt>msg</dt> 
<dd>The &quot;Mail::SpamAssassin::Message&quot; object for this message.</dd> 
<dt>permsgstatus</dt> 
<dd>The &quot;Mail::SpamAssassin::PerMsgStatus&quot; context object for this scan.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;parsed_metadata ( { options ... } )</dt> 
<dd>Signals that a message's metadata has been parsed, and can now be accessed by the plugin.</dd>
</dl> <dl> 
<dt>permsgstatus</dt> 
<dd>The &quot;Mail::SpamAssassin::PerMsgStatus&quot; context object for this scan.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;start_rules ( { options ... } )</dt> 
<dd>Called before testing a set of rules of a given type and priority.</dd>
</dl> <dl> 
<dt>permsgstatus</dt> 
<dd>The &quot;Mail::SpamAssassin::PerMsgStatus&quot; context object for this scan.</dd> 
<dt>ruletype</dt> 
<dd>The type of the rules about to be performed.</dd> 
<dt>priority</dt> 
<dd>The priority level of the rules about to be performed.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;hit_rule ( { options ... } )</dt> 
<dd>Called when a rule fires.</dd>
</dl> <dl> 
<dt>permsgstatus</dt> 
<dd>The &quot;Mail::SpamAssassin::PerMsgStatus&quot; context object for this scan.</dd> 
<dt>ruletype</dt> 
<dd>The type of the rule that fired.</dd> 
<dt>rulename</dt> 
<dd>The name of the rule that fired.</dd> 
<dt>score</dt> 
<dd>The rule's score in the active scoreset.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;ran_rule ( { options ... } )</dt> 
<dd>Called after a rule has been tested, whether or not it fired. When the rule fires, the hit_rule callback is always called before this.</dd>
</dl> <dl> 
<dt>permsgstatus</dt> 
<dd>The &quot;Mail::SpamAssassin::PerMsgStatus&quot; context object for this scan.</dd> 
<dt>ruletype</dt> 
<dd>The type of the rule that was tested.</dd> 
<dt>rulename</dt> 
<dd>The name of the rule that was tested.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;autolearn_discriminator ( { options ... } )</dt> 
<dd>Control whether a just-scanned message should be learned as either spam or ham. This method should return one of 1 to learn the message as spam, 0 to learn as ham, or &quot;undef&quot; to not learn from the message at all.</dd>
</dl> <dl> 
<dt>permsgstatus</dt> 
<dd>The &quot;Mail::SpamAssassin::PerMsgStatus&quot; context object for this scan.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;autolearn ( { options ... } )</dt> 
<dd>Signals that a message is about to be auto-learned as either ham or spam.</dd>
</dl> <dl> 
<dt>permsgstatus</dt> 
<dd>The &quot;Mail::SpamAssassin::PerMsgStatus&quot; context object for this scan.</dd> 
<dt>isspam</dt> 
<dd>1 if the message is spam, 0 if ham.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;per_msg_finish ( { options ... } )</dt> 
<dd>Signals that a &quot;Mail::SpamAssassin::PerMsgStatus&quot; object is being destroyed, and any per-scan context held on that object by this plugin should be destroyed as well. <p>Normally, any member variables on the &quot;PerMsgStatus&quot; object will be cleaned up automatically -- but if your plugin has made a circular reference on that object, this is the place to break them so that garbage collection can operate correctly.</p> </dd>
</dl> <dl> 
<dt>permsgstatus</dt> 
<dd>The &quot;Mail::SpamAssassin::PerMsgStatus&quot; context object for this scan.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;have_shortcircuited ( { options ... } )</dt> 
<dd>Has the current scan operation 'short-circuited'? In other words, can further scanning be skipped, since the message is already definitively classified as either spam or ham? <p>Plugins should return 0 to indicate that scanning should continue, or 1 to indicate that short-circuiting has taken effect.</p> </dd>
</dl> <dl> 
<dt>permsgstatus</dt> 
<dd>The &quot;Mail::SpamAssassin::PerMsgStatus&quot; context object for this scan.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;bayes_learn ( { options ... } )</dt> 
<dd>Called at the end of a bayes learn operation. <p>This phase is the best place to map the raw (original) token value to the SHA1 hashed value.</p> </dd>
</dl> <dl> 
<dt>toksref</dt> 
<dd>Reference to hash returned by call to tokenize. The hash takes the format of:  <pre>  {
    'SHA1 Hash Value' =&gt; 'raw (original) value',
    ...
  }
    </pre> <p>NOTE: This data structure has changed since it was originally introduced in version 3.0.0. The values are no longer perl anonymous hashes, they are a single string containing the raw token value. You can test for backward compatibility by checking to see if the value for a key is a reference to a perl HASH, for instance:</p> <p>if (ref($toksref-&gt;{$sometokenkey}) eq 'HASH') {...</p> <p>If it is, then you are using the old interface, otherwise you are using the current interface.</p> </dd> 
<dt>isspam</dt> 
<dd>Boolean value stating what flavor of message the tokens represent, if true then message was specified as spam, false is nonspam. Note, when function is scan then isspam value is not valid.</dd> 
<dt>msgid</dt> 
<dd>Generated message id of the message just learned.</dd> 
<dt>msgatime</dt> 
<dd>Received date of the current message or current time if received date could not be determined. In addition, if the receive date is more than 24 hrs into the future it will be reset to current datetime.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;bayes_forget ( { options ... } )</dt> 
<dd>Called at the end of a bayes forget operation.</dd>
</dl> <dl> 
<dt>toksref</dt> 
<dd>Reference to hash returned by call to tokenize. See bayes_learn documentation for additional information on the format.</dd> 
<dt>isspam</dt> 
<dd>Boolean value stating what flavor of message the tokens represent, if true then message was specified as spam, false is nonspam. Note, when function is scan then isspam value is not valid.</dd> 
<dt>msgid</dt> 
<dd>Generated message id of the message just forgotten.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;bayes_scan ( { options ... } )</dt> 
<dd>Called at the end of a bayes scan operation. NOTE: Will not be called in case of error or if the message is otherwise skipped.</dd>
</dl> <dl> 
<dt>toksref</dt> 
<dd>Reference to hash returned by call to tokenize. See bayes_learn documentation for additional information on the format.</dd> 
<dt>probsref</dt> 
<dd>Reference to hash of calculated probabilities for tokens found in the database.  <pre>  {
    'SHA1 Hash Value' =&gt; {
            'prob' =&gt; 'calculated probability',
            'spam_count' =&gt; 'Total number of spam msgs w/ token',
            'ham_count' =&gt; 'Total number of ham msgs w/ token',
            'atime' =&gt; 'Atime value for token in database'
          }
  }
    </pre> </dd> 
<dt>score</dt> 
<dd>Score calculated for this particular message.</dd> 
<dt>msgatime</dt> 
<dd>Calculated atime of the message just learned, note it may have been adjusted if it was determined to be too far into the future.</dd> 
<dt>significant_tokens</dt> 
<dd>Array ref of the tokens found to be significant in determining the score for this message.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;plugin_report ( { options ... } )</dt> 
<dd>Called if the message is to be reported as spam. If the reporting system is available, the variable &quot;$options-&gt;{report}-&gt;report_available}&quot; should be set to 1; if the reporting system successfully reported the message, the variable &quot;$options-&gt;{report}-&gt;report_return}&quot; should be set to 1.</dd>
</dl> <dl> 
<dt>report</dt> 
<dd>Reference to the Reporter object (&quot;$options-&gt;{report}&quot; in the paragraph above.)</dd> 
<dt>text</dt> 
<dd>Reference to a markup removed copy of the message in scalar string format.</dd> 
<dt>msg</dt> 
<dd>Reference to the original message object.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;plugin_revoke ( { options ... } )</dt> 
<dd>Called if the message is to be reported as ham (revokes a spam report). If the reporting system is available, the variable &quot;$options-&gt;{revoke}-&gt;revoke_available}&quot; should be set to 1; if the reporting system successfully revoked the message, the variable &quot;$options-&gt;{revoke}-&gt;revoke_return}&quot; should be set to 1.</dd>
</dl> <dl> 
<dt>revoke</dt> 
<dd>Reference to the Reporter object (&quot;$options-&gt;{revoke}&quot; in the paragraph above.)</dd> 
<dt>text</dt> 
<dd>Reference to a markup removed copy of the message in scalar string format.</dd> 
<dt>msg</dt> 
<dd>Reference to the original message object.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;welcomelist_address( { options ... } )</dt> 
<dd>Previously whitelist_address which will work interchangeably until 4.1. <p>Called when a request is made to add an address to a persistent address list.</p> </dd>
</dl> <dl> 
<dt>address</dt> 
<dd>Address you wish to add.</dd> 
<dt>cli_p</dt> 
<dd>Indicate if the call is being made from a command line interface.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;blocklist_address( { options ... } )</dt> 
<dd>Previously blacklist_address which will work interchangeably until 4.1. <p>Called when a request is made to add an address to a persistent address list.</p> </dd>
</dl> <dl> 
<dt>address</dt> 
<dd>Address you wish to add.</dd> 
<dt>cli_p</dt> 
<dd>Indicate if the call is being made from a command line interface.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;remove_address( { options ... } )</dt> 
<dd>Called when a request is made to remove an address to a persistent address list.</dd>
</dl> <dl> 
<dt>address</dt> 
<dd>Address you wish to remove.</dd> 
<dt>cli_p</dt> 
<dd>Indicate if the call is being made from a command line interface.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;spamd_child_init ()</dt> 
<dd>Called in each new child process when it starts up under spamd.</dd> 
<dt>$plugin-&gt;log_scan_result ( { options ... } )</dt> 
<dd>Called when spamd has completed scanning a message. Currently, only spamd calls this API.</dd>
</dl> <dl> 
<dt>result</dt> 
<dd>The 'result: ...' line for this scan. Format is as described at <b>https://wiki.apache.org/spamassassin/SpamdSyslogFormat</b>.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;spamd_child_post_connection_close ()</dt> 
<dd>Called when child returns from handling a connection. <p>If there was an accept failure, the child will die and this code will not be called.</p> </dd> 
<dt>$plugin-&gt;finish ()</dt> 
<dd>Called when the &quot;Mail::SpamAssassin&quot; object is destroyed.</dd> 
<dt>$plugin-&gt;learner_new ()</dt> 
<dd>Used to support human-trained probabilistic classifiers like the BAYES_* ruleset. Called when a new &quot;Mail::SpamAssassin::Bayes&quot; object has been created; typically when a new user's scan is about to start.</dd> 
<dt>$plugin-&gt;learn_message ()</dt> 
<dd>Train the classifier with a training message.</dd>
</dl> <dl> 
<dt>isspam</dt> 
<dd>1 if the message is spam, 0 if it's non-spam.</dd> 
<dt>msg</dt> 
<dd>The message's &quot;Mail::SpamAssassin::Message&quot; object.</dd> 
<dt>id</dt> 
<dd>An optional message-identification string, used internally to tag the message. If it is &quot;undef&quot;, one will be generated. It should be unique to that message.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;forget_message ()</dt> 
<dd>Tell the classifier to 'forget' its training about a specific message.</dd>
</dl> <dl> 
<dt>msg</dt> 
<dd>The message's &quot;Mail::SpamAssassin::Message&quot; object.</dd> 
<dt>id</dt> 
<dd>An optional message-identification string, used internally to tag the message. If it is &quot;undef&quot;, one will be generated. It should be unique to that message.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;learner_sync ()</dt> 
<dd>Tell the classifier to 'sync' any pending changes against the current user's training database. This is called by &quot;sa-learn --sync&quot;. <p>If you do not need to implement these for your classifier, create an implementation that just contains &quot;return 1&quot;.</p> </dd> 
<dt>$plugin-&gt;learner_expire_old_training ()</dt> 
<dd>Tell the classifier to perform infrequent, time-consuming cleanup of the current user's training database. This is called by &quot;sa-learn --force-expire&quot;. <p>If you do not need to implement these for your classifier, create an implementation that just contains &quot;return 1&quot;.</p> </dd> 
<dt>$plugin-&gt;learner_is_scan_available ()</dt> 
<dd>Should return 1 if it is possible to use the current user's training data for a message-scan operation, or 0 otherwise.</dd> 
<dt>$plugin-&gt;learner_dump_database ()</dt> 
<dd>Dump information about the current user's training data to &quot;stdout&quot;. This is called by &quot;sa-learn --dump&quot;.</dd>
</dl> <dl> 
<dt>magic</dt> 
<dd>Set to 1 if &quot;magic&quot; name-value metadata should be dumped.</dd> 
<dt>toks</dt> 
<dd>Set to 1 if the database of tokens should be dumped.</dd> 
<dt>regex</dt> 
<dd>Either &quot;undef&quot; to dump all tokens, or a value which specifies a regular expression subset of the tokens to dump.</dd>
</dl> 
<dl> 
<dt>$plugin-&gt;learner_close ()</dt> 
<dd>Close any open databases.</dd>
</dl> <dl> 
<dt>quiet</dt> 
<dd>Set to 1 if warning messages should be suppressed.</dd>
</dl>  <h2>HELPER APIS</h2>
<p>These methods provide an API for plugins to register themselves to receive specific events, or control the callback chain behaviour.</p>
<dl> 
<dt>$plugin-&gt;register_eval_rule ($nameofevalsub, $ruletype)</dt> 
<dd>Plugins that implement an eval test will need to call this, so that SpamAssassin calls into the object when that eval test is encountered. See the <b>REGISTERING EVAL RULES</b> section for full details. <p>Since 4.0, optional $ruletype can be specified to enforce that eval function cannot be called with wrong ruletype from configuration, for example user using &quot;header FOO <b>eval:foobar()</b>&quot; instead of &quot;body FOO <b>eval:foobar()</b>&quot;. Mismatch will result in lint failure. $ruletype can be one of:</p>  <pre>  $Mail::SpamAssassin::Conf::TYPE_HEAD_EVALS
  $Mail::SpamAssassin::Conf::TYPE_BODY_EVALS  (allows both body and rawbody)
  $Mail::SpamAssassin::Conf::TYPE_RAWBODY_EVALS
  $Mail::SpamAssassin::Conf::TYPE_FULL_EVALS
    </pre> </dd> 
<dt>$plugin-&gt;register_generated_rule_method ($nameofsub)</dt> 
<dd>In certain circumstances, plugins may find it useful to compile perl functions from the ruleset, on the fly. It is important to remove these once the &quot;Mail::SpamAssassin&quot; object is deleted, however, and this API allows this. <p>Once the method $nameofsub has been generated, call this API with the name of the method (including full package scope). This indicates that it's a temporary piece of generated code, built from the SpamAssassin ruleset, and when Mail::SpamAssassin::finish() is called, the method will be destroyed.</p> <p>This API was added in SpamAssassin 3.2.0.</p> </dd> 
<dt>$plugin-&gt;register_method_priority($methodname, $priority)</dt> 
<dd>Indicate that the method named $methodname on the current object has a callback priority of $priority. <p>This is used by the plugin handler to determine the relative order of callbacks; plugins with lower-numbered priorities are called before plugins with higher-numbered priorities. Each method can have a different priority value. The default value is 0. The ordering of callbacks to methods with equal priority is undefined.</p> <p>Typically, you only need to worry about this if you need to ensure your plugin's method is called before another plugin's implementation of that method. It should be called from your plugin's constructor.</p> <p>This API was added in SpamAssassin 3.2.0.</p> </dd> 
<dt>$plugin-&gt;<b>inhibit_further_callbacks()</b></dt> 
<dd>Tells the plugin handler to inhibit calling into other plugins in the plugin chain for the current callback. Frequently used when parsing configuration settings using parse_config().</dd>
</dl> <h2>LOGGING</h2>
<dl> 
<dt>Mail::SpamAssassin::Plugin::dbg($message)</dt> 
<dd>Output a debugging message $message, if the SpamAssassin object is running with debugging turned on. <p><i>NOTE:</i> This function is not available in the package namespace of general plugins and can't be called via $self-&gt;<b>dbg()</b>. If a plugin wishes to output debug information, it should call Mail::SpamAssassin::Plugin::dbg($msg).</p> </dd> 
<dt>Mail::SpamAssassin::Plugin::info($message)</dt> 
<dd>Output an informational message $message, if the SpamAssassin object is running with informational messages turned on. <p><i>NOTE:</i> This function is not available in the package namespace of general plugins and can't be called via $self-&gt;<b>info()</b>. If a plugin wishes to output debug information, it should call Mail::SpamAssassin::Plugin::info($msg).</p> <p>In general, it is better for plugins to use the &quot;Mail::SpamAssassin::Logger&quot; module to import &quot;dbg&quot; and &quot;info&quot; directly, like so:</p>  <pre>  use Mail::SpamAssassin::Logger;
  dbg(&quot;some message&quot;);
  info(&quot;some other message&quot;);
    </pre> </dd>
</dl> <h2>REGISTERING EVAL RULES</h2>
<p>Plugins that implement an eval test must register the methods that can be called from rules in the configuration files, in the plugin class' constructor.</p>
<p>For example,</p>

<pre>  $plugin-&gt;register_eval_rule ('check_for_foo', $Mail::SpamAssassin::Conf::TYPE_HEAD_EVALS)
</pre>
<p>will cause &quot;$plugin-&gt;check_for_foo()&quot; to be called for this SpamAssassin rule:</p>

<pre>  header   FOO_RULE     eval:check_for_foo()
</pre>
<p>Note that eval rules are passed the following arguments:</p>
<dl> 
<dt>- The plugin object itself</dt> 
 
<dt>- The &quot;Mail::SpamAssassin::PerMsgStatus&quot; object calling the rule</dt> 
 
<dt>- standard arguments for the rule type in use</dt> 
 
<dt>- any and all arguments as specified in the configuration file</dt> 

</dl>
<p>In other words, the eval test method should look something like this:</p>

<pre>  sub check_for_foo {
    my ($self, $permsgstatus, ...arguments...) = @_;
    ...code returning 0 (miss), 1 (hit), or undef (async function)
  }
</pre>
<p>The eval rule should return 1 for a hit, or 0 if the rule is not hit. Special case of &quot;return undef&quot; must be used when result is not yet ready and it will be later declared with PerMsgStatus functions <b>got_hit()</b> or <b>rule_ready()</b> - see their documentation for more info. Make sure not to return undef by mistake.</p>
<p>Note that the headers can be accessed using the get() method on the &quot;Mail::SpamAssassin::PerMsgStatus&quot; object, and the body by get_decoded_stripped_body_text_array() and other similar methods. Similarly, the &quot;Mail::SpamAssassin::Conf&quot; object holding the current configuration may be accessed through &quot;$permsgstatus-&gt;{main}-&gt;{conf}&quot;.</p>
<p>State for a single message being scanned should be stored on the $permsgstatus object, not on the $self object, since $self persists between scan operations. See the 'lifecycle note' on the check_start() method above.</p> <h2>STANDARD ARGUMENTS FOR RULE TYPES</h2>
<p>Plugins will be called with the same arguments as a standard EvalTest. Different rule types receive different information by default:</p>
<dl> 
<dt>- header tests: no extra arguments</dt> 
 
<dt>- body tests: fully rendered message as array reference</dt> 
 
<dt>- rawbody tests: fully decoded message as array reference</dt> 
 
<dt>- full tests: pristine message as scalar reference</dt> 

</dl>
<p>The configuration file arguments will be passed in after the standard arguments.</p> <h2>BACKWARD COMPATIBILITY</h2>
<p>Note that if you write a plugin and need to determine if a particular helper method is supported on &quot;Mail::SpamAssassin::Plugin&quot;, you can do this:</p>

<pre>    if ($self-&gt;can(&quot;name_of_method&quot;)) {
      eval {
        $self-&gt;name_of_method();        # etc.
      }
    } else {
      # take fallback action
    }
</pre>
<p>The same applies for the public APIs on objects of other types, such as &quot;Mail::SpamAssassin::PerMsgStatus&quot;.</p> <h2>SEE ALSO</h2>
<p><b>Mail::SpamAssassin</b>(3)</p>
<p><b>Mail::SpamAssassin::PerMsgStatus</b>(3)</p>
<p>https://wiki.apache.org/spamassassin/PluginWritingTips</p>
<p>https://bz.apache.org/SpamAssassin/show_bug.cgi?id=2163</p>
