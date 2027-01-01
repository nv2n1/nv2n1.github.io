---
title: "yakeyrolld.conf(5)"
name: "yakeyrolld-conf"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yakeyrolld-conf/"
description: "yakeyrolld.conf – configuration file for yakeyrolld(8)."
---

<p>yakeyrolld.conf – configuration file for <i>yakeyrolld</i>(8).</p> <h2>SYNOPSIS</h2>
<pre><code>${SYSCONFDIR}/yadifa/yakeyrolld.conf</code></pre><h2>DESCRIPTION</h2>
<p>The configuration of yakeyrolld is consistent in a text file that can optionally include others. The general structure is a a sequence of containers: a sequence of lines of text starting with a &lt;container-name&gt; and ending with a &lt;/container-name&gt;. Each line between these delimitters is in the form: variable-name value. The format of the value is determined by the type of the variable.</p>
<p>There are 7 types:</p>
<dl> 
<dt><i>FQDN</i></dt> 
<dd>A fully-qualified domain name text string. e.g.: www.eurid.eu.</dd> 
<dt><i>GID</i></dt> 
<dd>Group ID. (Can be a number or a name)</dd> 
<dt><i>HOST(S)</i></dt> 
<dd>A (list of) host(s). A host is defined by an IP (v4 or v6) and can be followed by the word `port' and a port number. Elements of the list are separated by a `,' or a `;'.</dd> 
<dt><i>INTEGER / INT</i></dt> 
<dd>A base-ten integer.</dd> 
<dt><i>PATH / FILE</i></dt> 
<dd>A file or directory path. i.e.: &quot;/var/plans&quot;.</dd> 
<dt><i>STRING / STR</i></dt> 
<dd>A text string. Double quotes can be used but are not mandatory. Without quotes the string will be taken from the first non-blank character to the last non-blank character.</dd> 
<dt><i>UID</i></dt> 
<dd>User ID. (Can be a number or a name)</dd>
</dl> <h3>STANDARD SECTIONS</h3>
<p>There are 9 sections:</p>
<dl> 
<dt><b>&lt;yakeyrolld&gt;</b></dt> 
<dd>General container, contains all the configuration parameters needed to start up yakeyrolld.</dd>
</dl> <dl> 
<dt><b>domain </b><i> FQDN </i></dt> 
<dd>default: . <p>Names one domain to manage, can be used up to 200 times. In yadifad.conf, each of these domains must have rrsig-nsupdate-allowed enabled in their respective &lt;zone&gt; section.</p> </dd> 
<dt><b>log-path </b><i> PATH </i></dt> 
<dd>default: ${localstatedir}/log/yakeyrolld <p>The directory that will contain the log files.</p> </dd> 
<dt><b>keys-path </b><i> PATH </i></dt> 
<dd>default: ${localstatedir}/zones/keys <p>The directory the name server uses to read zone key file.</p> </dd> 
<dt><b>plan-path </b><i> PATH </i></dt> 
<dd>default: ${localstatedir}/plans <p>The directory of the step files.</p> </dd> 
<dt><b>pid-path </b><i> PATH </i></dt> 
<dd>default: ${localstatedir}/run <p>The directory of the pid file.</p> </dd> 
<dt><b>pid-file </b><i> STRING </i></dt> 
<dd>default: yakeyrolld.pid <p>The name of the pid file.</p> </dd> 
<dt><b>generate-from </b><i> STRING </i></dt> 
<dd>default: &quot;now&quot; <p>For plan generation, when to start the plan, can be overridden by the command line.</p> </dd> 
<dt><b>generate-until </b><i> STRING </i></dt> 
<dd>default: &quot;+1y&quot; <p>For plan generation, when to stop the plan, can be overridden by the command line.</p> </dd> 
<dt><b>server </b><i> HOST </i></dt> 
<dd>default: 127.0.0.1 <p>The address of the name server for queries and dynamic updates.</p> </dd> 
<dt><b>timeout </b><i> INT </i></dt> 
<dd>default: 3 <p>The number of seconds spent trying to communicate with the primary until it's considered a time-out.</p> </dd> 
<dt><b>ttl </b><i> INT </i></dt> 
<dd>default: 600 <p>The default <i>ttl</i> value to use when generating records.</p> </dd> 
<dt><b>update-apply-verify-retries </b><i> INT </i></dt> 
<dd>default: 60 <p>If an update isn't checked successfully, retries that many times.</p> </dd> 
<dt><b>update-apply-verify-retries-delay </b><i> INT </i></dt> 
<dd>default: 1 <p>Waits that many seconds between two update apply tries.</p> </dd> 
<dt><b>match-verify-retries </b><i> INT </i></dt> 
<dd>default: 60 <p>If a match test fails, retries that many times.</p> </dd> 
<dt><b>match-verify-retries-delay </b><i> INT </i></dt> 
<dd>default: 1 <p>Waits that many seconds between two match test tries.</p> </dd> 
<dt><b>policy </b><i> STRING </i></dt> 
<dd>default: undefined <p>The name of the policy to use when generating the plan.</p> </dd> 
<dt><b>uid </b><i> UID </i></dt> 
<dd>default: 0 <p>The uid to swich to. This should match the name server's.</p> </dd> 
<dt><b>gid </b><i> GID </i></dt> 
<dd>default: 0 <p>The gid to swich to. This should match the name server's.</p> </dd>
</dl> 
<dl> 
<dt><b>&lt;dnssec-policy&gt;</b></dt> 
<dd>Description of dnssec policies.</dd>
</dl>
 <dl> 
<dt><b>id </b><i>STR </i></dt> 
<dd>default: - <p><i>id</i> of the dnssec-policy section.</p> </dd> 
<dt><b>description </b><i>STR </i></dt> 
<dd>default: - <p>Description for the dnssec-policy section.</p> </dd> 
<dt><b>key-suite </b><i>STR </i></dt> 
<dd>default: - <p><i>id</i> of the <i>key-suite</i> to be used.</p> </dd>
</dl> 
<dl> 
<dt><b>&lt;key-suite&gt;</b></dt> 
<dd>Description of the key-suites needed if 'dnssec policies' are used.</dd>
</dl>
 <dl> 
<dt><b>id </b><i>STR </i></dt> 
<dd>default: - <p><i>id</i> of the key-suite section.</p> </dd> 
<dt><b>key-template </b><i>STR </i></dt> 
<dd>default: - <p><i>id</i> of the <i>key-template</i> to be used.</p> </dd> 
<dt><b>key-roll </b><i>STR </i></dt> 
<dd>default: - <p><i>id</i> of the <i>key-roll</i> to be used.</p> </dd>
</dl> 
<dl> 
<dt><b>&lt;key&gt;</b></dt> 
<dd>TSIG keys</dd>
</dl>
 <dl> 
<dt><b>algorithm </b><i>ENUM </i></dt> 
<dd>default: - <p>Mandatory. Sets the algorithm of the key.</p>  </dd>
</dl> <p>Supported values are:</p>

<dl> 
<dt><b> </b><b> </b><b> </b><i>hmac-md5</i></dt> 
 
<dt><b> </b><b> </b><b> </b><i>hmac-sha1</i></dt> 
 
<dt><b> </b><b> </b><b> </b><i>hmac-sha224</i></dt> 
 
<dt><b> </b><b> </b><b> </b><i>hmac-sha256</i></dt> 
 
<dt><b> </b><b> </b><b> </b><i>hmac-sha384</i></dt> 
 
<dt><b> </b><b> </b><b> </b><i>hmac-sha512</i></dt> 

</dl> <p>(the algorithm names are case insensitive)}</p> <dl> 
<dt><b>name </b><i>FQDN </i></dt> 
<dd>default: - <p>Mandatory. Sets the name of the key.</p> </dd> 
<dt><b>secret </b><i>TEXT </i></dt> 
<dd>default: - <p>Mandatory. Sets the value of the key. BASE64 encoded.</p> </dd>
</dl> 
<dl> 
<dt><b>&lt;key-roll&gt;</b></dt> 
<dd>Description of the key-rolls needed if 'dnssec policies' are used.</dd>
</dl>
 <dl> 
<dt><b>id </b><i>STR </i></dt> 
<dd>default: - <p><i>id</i> of the key-roll section.</p> </dd> 
<dt><b>generate </b><i>STR </i></dt> 
<dd>default: - <p>Time when the key must be generated.</p> </dd> 
<dt><b>publish </b><i>STR </i></dt> 
<dd>default: - <p>Time when the key must be published in the zone.</p> </dd> 
<dt><b>activate </b><i>STR </i></dt> 
<dd>default: - <p>Time when the key will be used for signing the zone or apex of the zone.</p> </dd> 
<dt><b>inactive </b><i>STR </i></dt> 
<dd>default: - <p>Time when the key will not be used anymore for signing.</p> </dd> 
<dt><b>delete </b><i>STR </i></dt> 
<dd>default: - <p>Time when the key will be removed out of the zone.</p> </dd>
</dl> 
<dl> 
<dt><b>&lt;key-template&gt;</b></dt> 
<dd>Description of the key-templates needed if 'dnssec policies' are used.</dd>
</dl>
 <dl> 
<dt><b>id </b><i>STR </i></dt> 
<dd>default: - <p><i>id</i> of the key-roll section.</p> </dd> 
<dt><b>generate </b><i>STR </i></dt> 
<dd>default: - <p>Time when the key must be generated.</p> </dd> 
<dt><b>publish </b><i>STR </i></dt> 
<dd>default: - <p>Time when the key must be published in the zone.</p> </dd> 
<dt><b>activate </b><i>STR </i></dt> 
<dd>default: - <p>Time when the key will be used for signing the zone or apex of the zone.</p> </dd> 
<dt><b>inactive </b><i>STR </i></dt> 
<dd>default: - <p>Time when the key will not be used anymore for signing.</p> </dd> 
<dt><b>delete </b><i>STR </i></dt> 
<dd>default: - <p>Time when the key will be removed out of the zone.</p> </dd>
</dl> 
<dl> 
<dt><b>&lt;channels&gt;</b></dt> 
<dd>Description of the logger outputs.</dd>
</dl>
<p>It contains a list descriptions of user-defined outputs for the logger. Depending on the kind of output, the format is different.</p>
<p>The &quot;name&quot; is arbitrary and is used for identification in the &lt;loggers&gt;. <br/> The &quot;stream-name&quot; defines the output type (i.e.: a file name, a program output or syslog). <br/> The &quot;arguments&quot; are specific to the output type (i.e.: unix file access rights or syslog options and facilities). <br/>
</p>
 <dl> 
<dt><b>*</b></dt> 
<dd>file output stream channel-name file-name access-rights (octal).</dd> 
<dt><b>*</b></dt> 
<dd>pipe to a program channel-name &quot;| shell command&quot; channel-name &quot;| path-to-program program arguments &gt;&gt; append-redirect&quot;</dd> 
<dt><b>*</b></dt> 
<dd>STDOUT, STDERR output stream channel-name stdout channel-name stderr</dd> 
<dt><b>*</b></dt> 
<dd>syslog channel-name syslog syslog-facility</dd>
</dl> 
<dl> 
<dt><b>&lt;loggers&gt;</b></dt> 
<dd>Description of the logger outputs sources.</dd>
</dl>
<p>Sets the output of a pre-defined logger for yakeyrolld. <br/>
</p>
<p>The format of the line is: logger-name output-filter comma-separated-channel-names <br/>
</p>
<p>Filters are: <br/> <i>DEBUG7</i>, <i>DEBUG6</i>, <i>DEBUG5</i>, <i>DEBUG4</i>, <i>DEBUG3</i>, <i>DEBUG2</i>, <i>DEBUG1</i>, <i>DEBUG</i>, <i>INFO</i>, <i>NOTICE</i>, <i>WARNING</i>, <i>ERR</i>, <i>CRIT</i>, <i>ALERT</i>, <i>EMERG</i> <br/>
</p>
<p>Additionally, there are: <br/>
</p>
 <dl> 
<dt><b>*</b></dt> 
<dd><i>ALL</i> (or '<i>*</i>') meaning all the filters.</dd> 
<dt><b>*</b></dt> 
<dd><i>PROD</i> means all but the DEBUG filters.</dd>
</dl> <p>The defined loggers are: <br/>
</p>

<dl> 
<dt><b>keyroll</b></dt> 
<dd>contains general messages about the keyroll</dd> 
<dt><b>dnssec</b></dt> 
<dd>contains messages about DNSSEC-related computations during the generation.</dd> 
<dt><b>system</b></dt> 
<dd>contains low level messages about the system such as memory allocation, threading, IOs, timers and cryptography, ...</dd>
</dl> <p>System operators will mostly be interested in the info and above messages of the keyroll and dnssec loggers.</p> <h2>EXAMPLES</h2>
<p>Examples of containers defined for a configuration file.</p>
<dl> 
<dt><b>*</b></dt> 
<dd>Main</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Config with includes</dd>
</dl> 
<pre># start yakeyrolld.conf &lt;yakeyrolld&gt; container
include /etc/yakeyrolld/conf.d/local.conf
# end yakeyrolld.conf &lt;yakeyrolld&gt; container
</pre> <dl> 
<dt>2.</dt> 
<dd>Main without includes</dd>
</dl> 
<pre>&lt;yakeyrolld&gt;
    # Detach from the console (alias: daemonize)
    daemon                  off
    # The directory to use for the log files
    log-path                 &quot;/var/log/yakeyrolld&quot;
    # The directory that yadifad uses to load private keys
    keys-path                &quot;/var/lib/yadifa/keys&quot;
    # The directory to use to store the plans
    plan-path                &quot;/var/lib/yadifa/plans&quot;
    generate-from &quot;now&quot;
    generate-until &quot;+1y&quot;
    server 127.0.0.1
    policy &quot;keyroll-policy&quot;
&lt;/yakeyrolld&gt;
</pre> 
<dl> 
<dt><b>*</b></dt> 
<dd>Key <br/> TSIG-key configuration</dd>
</dl>
 <dl> 
<dt>1.</dt> 
<dd>Admin-key key definition (the name is arbitrary)</dd>
</dl> 
<pre>&lt;key&gt;
    name        abroad-admin-key
    algorithm   hmac-md5
    secret      WorthlessKeyForExample==
&lt;/key&gt;
</pre> <dl> 
<dt>2.</dt> 
<dd>primary-secondary key definition</dd>
</dl> 
<pre>&lt;key&gt;
    name        primary-secondary
    algorithm   hmac-md5
    secret      PrimaryAndSecondaryKey==
&lt;/key&gt;
</pre> 
<dl> 
<dt><b>*</b></dt> 
<dd>DNSSEC-Policy</dd>
</dl>
<p>DNSSEC-Policy needs some extra sections: key-suite, key-roll, key-template</p>
 <dl> 
<dt>1.</dt> 
<dd>dnssec-policy example with all the needed sections <pre>&lt;dnssec-policy&gt;
    id              &quot;keyroll-policy&quot;
    description     &quot;Example of ZSK and KSK&quot;
    key-suite       &quot;zsk-1024&quot;
    key-suite       &quot;ksk-2048&quot;
&lt;/dnssec-policy&gt;
    </pre> </dd>
</dl>

<dl> 
<dt>2.</dt> 
<dd>key-suite <pre>&lt;key-suite&gt;                     
    id              &quot;ksk-2048&quot;
    key-template    &quot;ksk-2048&quot;
    key-roll        &quot;yearly-calendar&quot;
&lt;/key-suite&gt;                            
&lt;key-suite&gt;                     
    id              &quot;zsk-1024&quot;
    key-template    &quot;zsk-1024&quot;
    key-roll        &quot;monthly-calendar&quot;
&lt;/key-suite&gt;                            
    </pre> </dd> 
<dt>3.</dt> 
<dd>key-roll <pre>&lt;key-roll&gt;
    id                 &quot;yearly-calendar&quot;
    generate            11        10           *                   1            mon             1 # Januay, Monday of the second week at 10:11
    publish             11        10           *                   1            tue             * # following Tuesday at 10:11
    activate            11        10           *                   1            wed             * # following Wednesday at 10:11
    inactive            11        10           *                   1            mon             * # following Monday, a year after, at 10:11
    remove              11        10           *                   1            wed             * # following Wednesday at 10:11
&lt;/key-roll&gt;
&lt;key-roll&gt;
    id                 &quot;monthly-calendar&quot;
    generate            17        10           *                   *            mon             0 # 1st monday the month at 10:17
    publish             17        10           *                   *            tue             * # following tuesday at 10:17
    activate            17        10           *                   *            wed             * # following wednesday at 10:17
    inactive            17        10           *                   *            wed             * # following wednesday at 10:17 (one week after the activation)
    remove              17        10           *                   *            thu             * # following thursday at 10:17
&lt;/key-roll&gt;
    </pre> </dd> 
<dt>4.</dt> 
<dd>key-template <pre>&lt;key-template&gt;
    id              &quot;ksk-2048&quot;
    ksk             true
    algorithm       RSASHA512
    size            2048
&lt;/key-template&gt;
&lt;key-template&gt;
    id              &quot;zsk-1024&quot;
    ksk             false
    algorithm       RSASHA512
    size            1024
&lt;/key-template&gt;
    </pre> </dd>
</dl>
 

<dl> 
<dt><b>*</b></dt> 
<dd>Channels</dd>
</dl>
<p>Logging output-channel configurations:</p>
<p>It contains a list of user-defined outputs for the logger.</p>
<p>The &quot;name&quot; is arbitrary and is used for identification in the &lt;loggers&gt;. <br/> The &quot;stream-name&quot; defines the output type (i.e.: a file name, a program output or syslog). <br/> The &quot;arguments&quot; are specific to the output type (i.e.: unix file access rights or syslog options and facilities). <br/>
</p>
 
<dl> 
<dt>1.</dt> 
<dd>Example: logging channels definition.</dd>
</dl> 
<pre>&lt;channels&gt;
#   name        stream-name     arguments
    keyroll     keyroll.log     0644
    dnssec      dnssec.log      0644
    system      system.log      0644
    all         all.log         0644
&lt;/channels&gt;
</pre> 

<dl> 
<dt><b>*</b></dt> 
<dd>Loggers</dd>
</dl>
<p>Logging input configurations:</p>
<p>The &quot;bundle&quot; is the name of the section of yakeyroll being logged, sources are : database, dnssec, queries, server, stats, system, zone. <br/> The &quot;debuglevel&quot; uses the same names as syslog. <br/> Additionally, &quot;*&quot; or &quot;all&quot; means all the levels; &quot;prod&quot; means all but the debug levels. <br/>
</p>
<p>The &quot;channels&quot; are a comma-separated list of channels.</p>
 <dl> 
<dt>1.</dt> 
<dd>Example logger configuration</dd>
</dl> 
<pre>&lt;loggers&gt;
#   bundle          debuglevel                          channels
    keyroll         prod                                keyroll,all
    dnssec          prod                                dnssec,all
    system          prod                                system,all
&lt;/loggers&gt;
</pre> 
 <h2>SEE ALSO</h2>
<p><i>yakeyrolld</i>(8)</p> <h2>NOTES</h2>
<p>Since unquoted leading whitespace is generally ignored in the yadifad.conf you can indent everything to taste.</p> <h2>CHANGES</h2>
<p>Please check the file README from the sources.</p> <h2>VERSION</h2>
<p>Version: 3.0.9 of 2026-03-24.</p> <h2>MAILING LISTS</h2>
<p>There exists a mailinglist for questions relating to any program in the yadifa package: <br/>
</p>
<dl> 
<dt><b>*</b></dt> 
<dd><b>yadifa-users@mailinglists.yadifa.eu</b> <br/> for submitting questions/answers.</dd> 
<dt><b>*</b></dt> 
<dd><b>http://www.yadifa.eu/mailing-list-users</b> <br/> for subscription requests.</dd>
</dl>
<p>If you would like to stay informed about new versions and official patches send a subscription request to via:</p>
<dl> 
<dt><b>*</b></dt> 
<dd><b>http://www.yadifa.eu/mailing-list-announcements</b></dd>
</dl>
<p>(this is a readonly list).</p> <h2>LICENSE AND COPYRIGHT</h2>
<dl> 
<dt>Copyright</dt> 
<dd>(C)2011-2025, EURid <br/> B-1831 Diegem, Belgium <br/> <b>info@yadifa.eu</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Gery Van Emelen <br/> Email: <b>Gery.VanEmelen@EURid.eu</b> <br/> Eric Diaz Fernandez <br/> Email: <b>Eric.DiazFernandez@EURid.eu</b></p>
<p>WWW: <b>http://www.EURid.eu</b></p>
