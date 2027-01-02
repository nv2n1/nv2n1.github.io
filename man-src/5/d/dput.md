---
title: "dput(5)"
name: "dput"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dput/"
description: "dput – configuration file format for dput-ng"
---

<p>dput – configuration file format for dput-ng</p> <h2>DESCRIPTION</h2>
<p><b>dput</b> supports two configuration file formats. The old-style configuration format was originally introduced by dput and is described in <b>dput.cf(5)</b>. This manpage describes new-style configuration files only. All details are covered in in &lt;/usr/share/doc/dput-ng/html/reference/configs.html&gt; which is available in the dput-ng-doc package.</p> <h2>FILES AND FORMAT</h2>
<p>Upload targets are configured using JSON as described in <b>RFC 4627</b>. In a nutshell, <b>dput</b> configuration allows insignificant whitespace before or after any type statement. Each upload profile is stored in its own file and is represented as a pair of curly brackets surrounding name/value pairs described below. Both, name and values are strings. A single colon separates the name from the value. A string begins and ends with quotation marks and may be escaped. Booleans are either <i>true</i> or <i>false</i> (mind these are not surrounded by quotation marks).</p>
<p>Some keys names are accepting lists as possible value. A list is represented as square brackets surrounding zero or more values, separated by commas.</p>
<p><b>dput</b> reads, in order, these directories:</p>

<p>1.<i>/usr/share/dput-ng/</i></p>

<p>2.<i>/etc/dput.d/</i></p>

<p>3.<i>~/.dput.d/</i></p>

<p>4.The directory supplied via command line argument</p>
<p>Moreover, old-style configuration files are parsed and read. See <b>READING TRADITIONAL CONFIGURATION FILES</b> below. In general, packages are installing pre-defined defaults for popular upload targets to <i>/usr/share/dput-ng/profiles/</i>. System administrators who wish to override or create a new system-wide and shared target for many users may choose <i>/etc/dput.d/profiles</i>. Finally, local targets may be written to <i>~/.dput.d/profiles</i> for personal upload targets.</p>
<p>Within each configuration directory, there may be another tier of configuration directories. There, these actual configuration directories may exist:</p>

<p>•<b>metas/</b> define super-classes of upload profiles. They can define any name and value known to profiles (see below) which are shared across profiles.</p>

<p>•<b>profiles/</b> define upload profiles. Files therein are looked-up by their name as <i>HOST</i> argument by <b>dput</b>. This is, where upload hosts are defined.</p>
<p>Moreover, these directories can exist and are documented here for the sake of completeness. However, users typically do not need to touch these unless you are developing or customizing existing plug-ins to <b>dput</b> or <b>dcut</b></p>

<p>•<b>hooks/</b> define entry hooks to checker functions which are registered for use with <b>dput</b>. See <b>HOOKS</b> below.</p>

<p>•<b>commands/</b> define entry hooks to command functions which are registered for use with <b>dcut</b>.</p>

<p>•<b>interfaces/</b> define entry hooks to user interface functions which are registered for use with <b>dput</b> and <b>dcut</b>. They are responsible to retrieve data from the user.</p>
<p>By default <b>all</b> configuration file locations are parsed, and overlaid in a additive manner. This way both, entire profiles and actual settings within a profile is inherited from any parent location defining a key within the current scope. Details are explained in the <b>INHERITANCE OF KEYS</b> section.</p> <h2>PROFILES</h2>
<p>Profiles are indexed as <i>&lt;profile name&gt;.json</i> within the <i>profiles/</i> configuration directory. Every profile may define these keys. Optionally a profile called <i>DEFAULT.json</i> can be defined as a superset of all existing profiles. Any other profile will inherit values from this profile. For a finer grained control see <b>meta</b> keyword and <b>META-CLASSES</b> below.</p>
<p>Following is an example configuration for a local upload profile, named &quot;<i>localhost.json</i>&quot;.</p>
 <pre>{
    &quot;+hooks&quot;: [
        &quot;lintian&quot;
    ],
    &quot;-hooks&quot;: [
        &quot;gpg&quot;
    ],
    &quot;incoming&quot;: &quot;~/incoming&quot;,
    &quot;meta&quot;: &quot;debian&quot;,
    &quot;method&quot;: &quot;local&quot;,
    &quot;run_lintian&quot;: true
}</pre> <p>Supported keys are:</p>
<p><b>allow_dcut</b> (boolean)</p>
<p>This defines if you are allowed to upload a dcut changes file to the queue to remove or move files. See <b>dcut(1)</b>.</p>
<p><b>allow_unsigned_uploads</b> (boolean)</p>
<p>This defines if you are allowed to upload files without a GnuPG signature to this host or not.</p>
<p><b>allowed_distributions</b> (string)</p>
<p>A regular expression (of Python re module syntax) that the distribution field must match or dput will refuse the upload.</p>
<p><b>default_host_main</b> (string)</p>
<p>This defines the default host for packages that are allowed to be uploaded to the main archive. This variable is used when guessing the host to upload to.</p>
<p><b>default_keyid</b> (string)</p>
<p>This defines the default GPG key ID to be used to sign dcut commands. This option can be overridden by -k parameter.</p>
<p><b>full_upload_log</b> (boolean)</p>
<p>This defines the verbosity of upload logs. When set to <b>true</b>, logs will include more details. This setting might be overridden on the command line and defaults to <b>false</b>.</p>
<p><b>fqdn</b> (string)</p>
<p>This is the fully qualified domain name that <b>dput</b> will connect to as a target site.</p>
<p><b>distributions</b> (string)</p>
<p>This defines a comma-separated list of distributions that this host accepts, used to guess the host to use when none is given on the command line.</p>
<p><b>hash</b> (string)</p>
<p>The hash algorithm that should be used in calculating the checksum of the files before uploading them. Currently, dput accepts the following values for hash:</p>
<p>•<i>sha1</i>: Perform validation of the SHA-1 hash (default when omitted)</p>

<p>•<i>sha256</i>: Perform validation of the SHA-256 hash</p>

<p>•<i>md5</i>: Perform validation of the MD5 hash</p> <p><b>hooks</b> (list of string)</p>
<p>Defines a list of checkers which are running before or after the upload. See <b>HOOKS</b> below.</p>
<p><b>interface</b> (string)</p>
<p>Not supported yet. This is a known limitation.</p>
<p><b>incoming</b> (string)</p>
<p>The directory that <b>dput</b> should upload files to. Most upload sites do not allow writes in the log-in directory. Specify a path here, to which <b>dput</b> should change the directory to, before starting to write files.</p>
<p><b>method</b> (string)</p>
<p>Use the specified method to upload your package. Currently these alternatives are supported:</p>
<p>•<i>ftp</i>:: Use FTP to upload files</p>

<p>•<i>http</i> or <i>https</i>:: Use HTTP or HTTPS to upload files</p>

<p>•<i>local</i>:: Upload to a locally mounted location of the file system. Internally this calls <b><a href="/docs/linux/man/1-install/">install</a>(1)</b>.</p>

<p>•<i>rsync</i>:: Use rsync to upload files.</p>

<p>•<i>scp</i>:: Use scp to upload files (requires python-paramiko). <b>This method is deprecated</b>, use <i>sftp</i> instead when possible.</p>

<p>•<i>sftp</i>:: Use the sftp protocol (a secured file transfer via SSH, requires python-paramiko).</p> <p><b>login</b> (string)</p>
<p>Your login on the machine named before. A single asterisk (<i>*</i>) will cause the <i>scp</i>, <i>sftp</i> and uploaders to not supply a login name when calling trying to authenticate.</p>
<p><b>meta</b> (list of string)</p>
<p>Specify a list of super classes from which the profile should inherit settings explicitly. This is different to the <i>DEFAULT.json</i> profile in such that this defines settings conditionally, and not for all profiles.</p>
<p><b>passive_ftp</b> (boolean)</p>
<p>This option defines whether <b>dput</b> should use passive or active FTP for uploading a package to one of the upload queues. This name is only meaningful when <i>method</i> is set to <i>ftp</i>.</p>
<p><b>post_upload_command</b> (string)</p>
<p>This option defines a command to be run by dput after a successful upload. The command is invoked via the shell and does not get passed any argument. See <b>PROCESSORS</b> for more sophisticated approaches which are integrated in the upload process.</p>
<p><b>pre_upload_command</b> (string)</p>
<p>This option defines a command to be run by dput before an upload. The command is invoked via the shell and does not get passed any argument. See <b>HOOKS</b> for more sophisticated approaches which are integrated in the upload process and can gracefully interrupt the upload process.</p>
<p><b>run_lintian</b> (boolean)</p>
<p>This option defines if lintian should be run before the package will be uploaded or not. <b>This setting is deprecated</b> but works as a fallback to the corresponding <b>HOOK</b>. The Lintian hook allows much more fine grained control over the Lintian invocation.</p> <h2>READING TRADITIONAL CONFIGURATION FILES</h2>
<p>As outlined initially, <b>dput</b> reads and parses traditional INI style configuration files. It’s format is documented in <b>dput.cf(5)</b>. These files are deprecated, but for the time being read and parsed. We encourage the removal of these global and local configuration files entirely.</p>
<p>Having that said, when in place old-style configuration files will overrule new style files, to preserve a possibly modified legacy behavior. That means, in order configuration values are inherited and keys are successively overwritten in this order:</p>

<p>1.<i>/etc/dput.d/profiles</i></p>

<p>2.<i>/etc/dput.cf</i></p>

<p>3.<i>~/.dput.d/profiles</i></p>

<p>4.<i>$XDG_CONFIG_HOME/dput/dput.cf</i>, or if that does not exist <i>~/.dput.cf</i></p>
<p>This means, old-style configuration files always take relative precedence when installed. Use them with caution.</p> <h2>INHERITANCE OF KEYS</h2>
<p>By default, keys will override any previously defined value. However, as a special case, there are three operators (<b>=</b>, <b>+</b> and <b>-</b>) that may be prefixed to names to merge with existing inherited values. This is beneficial when a profile wishes to add or remove values from an existing key which accepts lists of values. This is mostly useful to <b>hooks</b> which may want to extend an existing profile key that is inheriting values via it’s meta-class or parent.</p>

<p>•The <b>=</b> operator is the default operator when no operator was explicitly provided. It overwrites any previous key.</p>

<p>•The <b>+</b> operator is additive. When set, it merges the supplied value(s) with any previous value</p>

<p>•The <b>-</b> operator is subtractive. When set, it removes the supplied value(s) from any previous value.</p> <h3>The DEFAULT Profile</h3>
<p>There is a special profile called <i>DEFAULT</i> (&quot;<i>DEFAULT.json</i>&quot; in any configuration location). This profile is the root profile. All profiles are automatically inheriting values from this profile. Values set there are global defaults. The profile itself is subject to the same inheritance rules as any other profile itself as well.</p>
<p>All keys and values can be set in the <i>DEFAULT</i> profile.</p> <h3>META PROFILES</h3>
<p>Configuration files may declare an optional <b>meta</b> key, who’s value is the name of a meta-configuration to be placed under this configuration. You can check for meta-configuration in <i>/usr/share/dput-ng/metas</i>, <i>/etc/dput.d/metas</i> or <i>~/.dput.d/metas</i>. This helps declare common settings (such as general Debian archive configuration values (GPG requirements, enforcing that binary files exist, etc) without having to maintain may of the same values in many places).</p>
<p>They are different to the <i>DEFAULT</i> profile in such, that no profile automatically inherits values from a meta profile, but only upon explicit request.</p>
<p>Meta profiles can in turn inherit itself values from other meta profiles.</p> <h3>OVERRIDING SINGLE VALUES</h3>
<p>Here’s an example stanza from a local dput config to remove an annoying hook from being run:</p>
<p><i>~/.dput.d/profiles/DEFAULT.json</i>:</p>
 <pre>{
    &quot;hooks&quot;: [
        &quot;gpg&quot;,
        &quot;lintian&quot;
    ]
}</pre> <p>At this point, every profile will invoke the hooks <i>gpg</i>, <i>lintian</i></p>
<p><i>~/.dput.d/metas/my-defaults.json</i>:</p>
 <pre>{
    &quot;hooks&quot;: [
        &quot;checksum&quot;,
    ]
}</pre> <p>This defines a meta profile named <i>my-defaults</i>, which will also invoke the <i>checksum</i> hook. At this point this meta profile, inherits values from <i>DEFAULT</i> and therefore invokes the hooks <i>gpg</i>, <i>lintian</i> and <i>checksum</i>.</p>
<p><i>~/.dput.d/profiles/ftp-master.json</i>:</p>
 <pre>{
    &quot;-hooks&quot;: [
        &quot;lintian&quot;
    ]
    &quot;meta&quot;: [
            &quot;my-defaults&quot;
    ]
}</pre> <p>At this point, the profile <i>ftp-master</i> will inherit values from <i>DEFAULT</i> and <i>my-defaults</i>. However, the <i>-</i> operator prefix removes <i>lintian</i> from the checker list. Hence, <i>ftp-master</i> will run the checkers <i>gpg</i> and <i>checksum</i>.</p> <h2>HOOKS</h2>
<p>Hooks are pre- or post-uupload checks, They are pluggable components running before or after the upload of a package. Whether they run before or after the upload is determined by the JSON definition of a hook. That is an implementation detail the user typically does not need to worry about.</p> <h3>Pre-Upload Hooks</h3>
<p>Pre-upload hooks are pluggable components which are designed to run before the upload actually happens. This typically involves consistency checks, sanity checks and similar tasks. The list of available pre-upload hooks can be obtained using <b>dirt(1)</b>. The hooks invoked by default are determined on a per-profile basis by retrieving the setting of the <b>hooks</b> key. Hooks also run in simulation and check-only mode.</p>
<p>It is easy to write your own hook extensions. Consult the manual for instructions.</p> <h3>Post-Upload Hooks</h3>
<p>Processors are pluggable components which are designed to run after the upload actually happens. They cannot interrupt the upload, because they are invoked after a successful upload only. They do <i>not</i> run when <b>dput</b> was invoked with check-only or simulation mode. Such post-upload hooks may invoke post- processing tasks such as closing or filing bugs. The list of available processors can be obtained using <b>dirt(1)</b>. The hooks invoked by default are determined on a per-profile basis by retrieving the setting of the <b>hooks</b> key and follow the same rules as pre-upload hooks.</p>
<p>It is easy to write your own hook extensions. Consult the manual for instructions.</p> <h2>FILES</h2> <pre>/usr/share/dput-ng/
/etc/dput.d/
~/.dput.d/</pre> <h2>AUTHOR</h2>
<p>dput-ng was originally written by Arno Töll &lt;arno(a)debian.org&gt; and Paul Richard I by the Grace of God of the United Kingdom of Debian and Ubuntu and of his other realms and territories King Head of the Fluxbox Window Manager Defender of the Faith Tagliamonte &lt;paultag(a)debian.org&gt;.</p> <h2>RESOURCES</h2>
<p><b>RFC 4627</b>, <b>/usr/share/doc/dput-ng/html/reference/</b>, <b>dput(1)</b>, <b>dcut(1)</b>, <b>dcut(1)</b></p>
