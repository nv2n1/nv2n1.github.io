---
title: "Debbugs::Config(3)"
name: "debbugs-config"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-config/"
description: "Debbugs::Config – Configuration information for debbugs"
---

<p>Debbugs::Config -- Configuration information for debbugs</p> <h2>SYNOPSIS</h2>
<pre><code> use Debbugs::Config;</code></pre><p># to get the compatiblity interface</p><pre><code> use Debbugs::Config qw(:globals);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides configuration variables for all of debbugs.</p> <h2>CONFIGURATION FILES</h2>
<p>The default configuration file location is /etc/debbugs/config; this configuration file location can be set by modifying the DEBBUGS_CONFIG_FILE env variable to point at a different location.</p> <h2>CONFIGURATION VARIABLES</h2> <h3>General Configuration</h3>
<dl> 
<dt>email_domain $gEmailDomain</dt> 
<dd>The email domain of the bts</dd> 
<dt>list_domain $gListDomain</dt> 
<dd>The list domain of the bts, defaults to the email domain</dd> 
<dt>web_host $gWebHost</dt> 
<dd>The web host of the bts; defaults to the email domain</dd> 
<dt>web_host_bug_dir $gWebHostDir</dt> 
<dd>The directory of the web host on which bugs are kept, defaults to ''</dd> 
<dt>web_domain $gWebDomain</dt> 
<dd>Full path of the web domain where bugs are kept including the protocol (http:// or https://). Defaults to the concatenation of 'http://', &quot;web_host&quot; and &quot;web_host_bug_dir&quot;</dd> 
<dt>html_suffix $gHTMLSuffix</dt> 
<dd>Suffix of html pages, defaults to .html</dd> 
<dt>cgi_domain $gCGIDomain</dt> 
<dd>Full path of the web domain where cgi scripts are kept. Defaults to the concatentation of &quot;web_domain&quot; and cgi.</dd> 
<dt>mirrors @gMirrors</dt> 
<dd>List of mirrors [What these mirrors are used for, no one knows.]</dd> 
<dt>package_pages $gPackagePages</dt> 
<dd>Domain where the package pages are kept; links should work in a package_pages/foopackage manner. Defaults to undef, which means that package links will not be made. Should be prefixed with the appropriate protocol (http/https).</dd> 
<dt>package_tracking_domain $gPackageTrackingDomain</dt> 
<dd>Domain where the package pages are kept; links should work in a package_tracking_domain/foopackage manner. Defaults to undef, which means that package links will not be made. Should be prefixed with the appropriate protocol (http or https).</dd> 
<dt>package_pages $gUsertagPackageDomain</dt> 
<dd>Domain where where usertags of packages belong; defaults to $gPackagePages</dd> 
<dt>subscription_domain $gSubscriptionDomain</dt> 
<dd>Domain where subscriptions to package lists happen</dd> 
<dt>cc_all_mails_to_addr $gCcAllMailsToAddr</dt> 
<dd>Address to Cc (well, Bcc) all e-mails to</dd> 
<dt>cve_tracker $gCVETracker</dt> 
<dd>URI to CVE security tracker; in bugreport.cgi, CVE-2001-0002 becomes linked to $config{cve_tracker}CVE-2001-002 <p>Default: https://security-tracker.debian.org/tracker/</p> </dd>
</dl> <h3>Project Identification</h3>
<dl> 
<dt>project $gProject</dt> 
<dd>Name of the project <p>Default: 'Something'</p> </dd> 
<dt>project_title $gProjectTitle</dt> 
<dd>Name of this install of Debbugs, defaults to &quot;&quot;project&quot; Debbugs Install&quot; <p>Default: &quot;$config{project} Debbugs Install&quot;</p> </dd> 
<dt>maintainer $gMaintainer</dt> 
<dd>Name of the maintainer of this debbugs install <p>Default: 'Local DebBugs Owner's</p> </dd> 
<dt>maintainer_webpage $gMaintainerWebpage</dt> 
<dd>Webpage of the maintainer of this install of debbugs <p>Default: &quot;$config{web_domain}/~owner&quot;</p> </dd> 
<dt>maintainer_email $gMaintainerEmail</dt> 
<dd>Email address of the maintainer of this Debbugs install <p>Default: 'root@'.$config{email_domain}</p> </dd> 
<dt>unknown_maintainer_email</dt> 
<dd>Email address where packages with an unknown maintainer will be sent <p>Default: $config{maintainer_email}</p> </dd> 
<dt>machine_name</dt> 
<dd>The name of the machine that this instance of debbugs is running on (currently used for debbuging purposes and web page output.) <p>Default: <b>Sys::Hostname::hostname()</b></p> </dd>
</dl> <h3>BTS Mailing Lists</h3>
<dl> 
<dt>submit_list</dt> 
 
<dt>maint_list</dt> 
 
<dt>forward_list</dt> 
 
<dt>done_list</dt> 
 
<dt>request_list</dt> 
 
<dt>submitter_list</dt> 
 
<dt>control_list</dt> 
 
<dt>summary_list</dt> 
 
<dt>mirror_list</dt> 
 
<dt>strong_list</dt> 
 
<dt>bug_subscription_domain</dt> 
<dd>Domain of list for messages regarding a single bug; prefixed with bug=${bugnum}@ when bugs are actually sent out. Set to undef or '' to disable sending messages to the bug subscription list. <p>Default: list_domain</p> </dd>
</dl> <h3>Misc Options</h3>
<dl> 
<dt>mailer</dt> 
<dd>Name of the mailer to use <p>Default: exim</p> </dd> 
<dt>bug</dt> 
<dd>Default: bug</dd> 
<dt>ubug</dt> 
<dd>Default: ucfirst($config{bug});</dd> 
<dt>bugs</dt> 
<dd>Default: bugs</dd> 
<dt>ubugs</dt> 
<dd>Default: ucfirst($config{ubugs});</dd> 
<dt>remove_age</dt> 
<dd>Age at which bugs are archived/removed <p>Default: 28</p> </dd> 
<dt>save_old_bugs</dt> 
<dd>Whether old bugs are saved or deleted <p>Default: 1</p> </dd> 
<dt>distribution_aliases</dt> 
<dd>Map of distribution aliases to the distribution name <p>Default: <br/> {experimental =&gt; 'experimental', 	 unstable =&gt; 'unstable', 	 testing =&gt; 'testing', 	 stable =&gt; 'stable', 	 oldstable =&gt; 'oldstable', 	 sid =&gt; 'unstable', 	 lenny =&gt; 'testing', 	 etch =&gt; 'stable', 	 sarge =&gt; 'oldstable', 	 }</p> </dd> 
<dt>distributions</dt> 
<dd>List of valid distributions <p>Default: The values of the distribution aliases map.</p> </dd> 
<dt>default_architectures</dt> 
<dd>List of default architectures to use when architecture(s) are not specified <p>Default: i386 amd64 arm ppc sparc alpha</p> </dd> 
<dt>affects_distribution_tags</dt> 
<dd>List of tags which restrict the buggy state to a set of distributions. <p>The set of distributions that are buggy is the intersection of the set of distributions that would be buggy without reference to these tags and the set of these tags that are distributions which are set on a bug.</p> <p>Setting this to [] will remove this feature.</p> <p>Default: @{$config{distributions}}</p> </dd> 
<dt>removal_unremovable_tags</dt> 
<dd>Bugs which have these tags set cannot be archived <p>Default: []</p> </dd> 
<dt>removal_distribution_tags</dt> 
<dd>Tags which specifiy distributions to check <p>Default: @{$config{distributions}}</p> </dd> 
<dt>removal_default_distribution_tags</dt> 
<dd>For removal/archival purposes, all bugs are assumed to have these tags set. <p>Default: qw(experimental unstable testing);</p> </dd> 
<dt>removal_strong_severity_default_distribution_tags</dt> 
<dd>For removal/archival purposes, all bugs with strong severity are assumed to have these tags set. <p>Default: qw(experimental unstable testing stable);</p> </dd> 
<dt>removal_architectures</dt> 
<dd>For removal/archival purposes, these architectures are consulted if there is more than one architecture applicable. If the bug is in a package not in any of these architectures, the architecture actually checked is undefined. <p>Default: value of default_architectures</p> </dd> 
<dt>package_name_re</dt> 
<dd>The regex which will match a package name <p>Default: '[a-z0-9][a-z0-9\.+-]+'</p> </dd> 
<dt>package_version_re</dt> 
<dd>The regex which will match a package version <p>Default: '[A-Za-z0-9:+\.-]+'</p> </dd> 
<dt>default_package</dt> 
<dd>This is the name of the default package. If set, bugs assigned to packages without a maintainer and bugs missing a Package: pseudoheader will be assigned to this package instead. <p>Defaults to unset, which is the traditional debbugs behavoir</p> </dd> 
<dt>control_internal_requester</dt> 
<dd>This address is used by Debbugs::Control as the request address which sent a control request for faked log messages. <p>Default:&quot;Debbugs Internal Request &lt;$config{maintainer_email}&gt;&quot;</p> </dd> 
<dt>control_internal_request_addr</dt> 
<dd>This address is used by Debbugs::Control as the address to which a faked log message request was sent. <p>Default: &quot;internal_control\@$config{email_domain}&quot;;</p> </dd> 
<dt>exclude_from_control</dt> 
<dd>Addresses which are not allowed to send messages to control</dd> 
<dt>default_severity</dt> 
<dd>The default severity of bugs which have no severity set <p>Default: normal</p> </dd> 
<dt>severity_display</dt> 
<dd>A hashref of severities and the informative text which describes them. <p>Default:</p>  <pre> {critical =&gt; &quot;Critical $config{bugs}&quot;,
  grave    =&gt; &quot;Grave $config{bugs}&quot;,
  normal   =&gt; &quot;Normal $config{bugs}&quot;,
  wishlist =&gt; &quot;Wishlist $config{bugs}&quot;,
 }
    </pre> </dd> 
<dt>show_severities</dt> 
<dd>A scalar list of the severities to show <p>Defaults to the concatenation of the keys of the severity_display hashlist with ', ' above.</p> </dd> 
<dt>strong_severities</dt> 
<dd>An arrayref of the serious severities which shoud be emphasized <p>Default: [qw(critical grave)]</p> </dd> 
<dt>severity_list</dt> 
<dd>An arrayref of a list of the severities <p>Defaults to the keys of the severity display hashref</p> </dd> 
<dt>obsolete_severities</dt> 
<dd>A hashref of obsolete severities with the replacing severity <p>Default: {}</p> </dd> 
<dt>tags</dt> 
<dd>An arrayref of the tags used <p>Default: [qw(patch wontfix moreinfo unreproducible fixed)] and also includes the distributions.</p> </dd> 
<dt>usertag_dir</dt> 
<dd>Directory which contains the usertags <p>Default: $config{spool_dir}/user</p> </dd> 
<dt>web_dir $gWebDir</dt> 
<dd>Directory where base html files are kept. Should normally be the same as the web server's document root. <p>Default: /var/lib/debbugs/www</p> </dd> 
<dt>template_dir</dt> 
<dd>directory of templates; defaults to /usr/share/debbugs/templates.</dd> 
<dt>simple_versioning</dt> 
<dd>If true this causes debbugs to ignore version information and just look at whether a bug is done or not done. Primarily of interest for debbugs installs which don't track versions. defaults to false.</dd> 
<dt>version_packages_dir</dt> 
<dd>Location where the version package information is kept; defaults to spool_dir/../versions/pkg</dd> 
<dt>version_time_index</dt> 
<dd>Location of the version/time index file. Defaults to spool_dir/../versions/idx/versions_time.idx if spool_dir/../versions exists; otherwise defaults to undef.</dd> 
<dt>version_index</dt> 
<dd>Location of the version index file. Defaults to spool_dir/../versions/indices/versions.idx if spool_dir/../versions exists; otherwise defaults to undef.</dd> 
<dt>binary_source_map</dt> 
<dd>Location of the binary -&gt; source map. Defaults to spool_dir/../versions/indices/bin2src.idx if spool_dir/../versions exists; otherwise defaults to undef.</dd> 
<dt>source_binary_map</dt> 
<dd>Location of the source -&gt; binary map. Defaults to spool_dir/../versions/indices/src2bin.idx if spool_dir/../versions exists; otherwise defaults to undef.</dd> 
<dt>sendmail</dt> 
<dd>Sets the sendmail binary to execute; defaults to /usr/lib/sendmail</dd> 
<dt>sendmail_arguments</dt> 
<dd>Default arguments to pass to sendmail. Defaults to &quot;qw(-oem -oi)&quot;.</dd> 
<dt>envelope_from</dt> 
<dd>Envelope from to use for sent messages. If not set, whatever sendmail picks is used.</dd> 
<dt>spam_scan</dt> 
<dd>Whether or not spamscan is being used; defaults to 0 (not being used</dd> 
<dt>spam_crossassassin_db</dt> 
<dd>Location of the crosassassin database, defaults to spool_dir/../CrossAssassinDb</dd> 
<dt>spam_max_cross</dt> 
<dd>Maximum number of cross-posted messages</dd> 
<dt>spam_spams_per_thread</dt> 
<dd>Number of spams for each thread (on average). Defaults to 200</dd> 
<dt>spam_max_threads</dt> 
<dd>Maximum number of threads to start. Defaults to 20</dd> 
<dt>spam_keep_running</dt> 
<dd>Maximum number of seconds to run without restarting. Defaults to 3600.</dd> 
<dt>spam_mailbox</dt> 
<dd>Location to store spam messages; is run through strftime to allow for %d,%m,%Y, et al. Defaults to 'spool_dir/../mail/spam/assassinated.%Y-%m-%d'</dd> 
<dt>spam_crossassassin_mailbox</dt> 
<dd>Location to store crossassassinated messages; is run through strftime to allow for %d,%m,%Y, et al. Defaults to 'spool_dir/../mail/spam/crossassassinated.%Y-%m-%d'</dd> 
<dt>spam_local_tests_only</dt> 
<dd>Whether only local tests are run, defaults to 0</dd> 
<dt>spam_user_prefs</dt> 
<dd>User preferences for spamassassin, defaults to $ENV{HOME}/.spamassassin/user_prefs</dd> 
<dt>spam_rules_dir</dt> 
<dd>Site rules directory for spamassassin, defaults to '/etc/spamassassin'</dd>
</dl> <h3>CGI Options</h3>
<dl> 
<dt>libravatar_uri $gLibravatarUri</dt> 
<dd>URI to a libravatar configuration. If empty or undefined, libravatar support will be disabled. Defaults to libravatar.cgi, our internal federated libravatar system.</dd> 
<dt>libravatar_uri_options $gLibravatarUriOptions</dt> 
<dd>Options to append to the md5_hex of the e-mail. This sets the default avatar used when an avatar isn't available. Currently defaults to '?d=retro', which causes a bitmap-looking avatar to be displayed for unknown e-mails. <p>Other options which make sense include ?d=404, ?d=wavatar, etc. See the API of libravatar for details.</p> </dd> 
<dt>libravatar_default_image</dt> 
<dd>Default image to serve for libravatar if there is no avatar for an e-mail address. By default, this is a 1x1 png. [This will also be the image served if someone specifies avatar=no.] <p>Default: $config{web_dir}/1x1.png</p> </dd> 
<dt>libravatar_cache_dir</dt> 
<dd>Directory where cached libravatar images are stored <p>Default: $config{web_dir}/libravatar/</p> </dd> 
<dt>libravatar_blacklist</dt> 
<dd>Array of regular expressions to match against emails, domains, or images to only show the default image <p>Default: empty array</p> </dd>
</dl> <h3>Text Fields</h3>
<p>The following are the only text fields in general use in the scripts; a few additional text fields are defined in text.in, but are only used in db2html and a few other specialty scripts.</p>
<p>Earlier versions of debbugs defined these values in /etc/debbugs/text, but now they are required to be in the configuration file. [Eventually the longer ones will move out into a fully fledged template system.]</p>
<dl> 
<dt>bad_email_prefix</dt> 
<dd>This prefixes the text of all lines in a bad e-mail message ack.</dd> 
<dt>text_instructions</dt> 
<dd>This gives more information about bad e-mails to receive.in</dd> 
<dt>html_tail</dt> 
<dd>This shows up at the end of (most) html pages <p>In many pages this has been replaced by the html/tail template.</p> </dd> 
<dt>html_expire_note</dt> 
<dd>This message explains what happens to archive/remove-able bugs</dd>
</dl>
