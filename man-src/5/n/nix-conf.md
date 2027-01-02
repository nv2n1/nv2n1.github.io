---
title: "nix.conf(5)"
name: "nix-conf"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nix-conf/"
description: "nix.conf – Nix configuration file"
---

<p>nix.conf - Nix configuration file</p> <h2>Description</h2>
<p>Nix supports a variety of configuration settings, which are read from configuration files or taken as command line flags.</p> <h3>Configuration file</h3>
<p>By default Nix reads settings from the following places, in that order:</p>
<dl> 
<dt>1.</dt> 
<dd>The system-wide configuration file sysconfdir/nix/nix.conf (i.e. /etc/nix/nix.conf on most systems), or $NIX_CONF_DIR/nix.conf if <b></b>NIX_CONF_DIR is set.</dd> 
 
<dd>Values loaded in this file are not forwarded to the Nix daemon. The client assumes that the daemon has already loaded them.</dd> 
<dt>2.</dt> 
<dd>If <b></b>NIX_USER_CONF_FILES is set, then each path separated by : will be loaded in reverse order.</dd> 
 
<dd>Otherwise it will look for nix/nix.conf files in XDG_CONFIG_DIRS and <b></b>XDG_CONFIG_HOME. If unset, XDG_CONFIG_DIRS defaults to /etc/xdg, and XDG_CONFIG_HOME defaults to $HOME/.config as per <b>XDG Base Directory Specification</b>.</dd> 
<dt>3.</dt> 
<dd>If <b></b>NIX_CONFIG is set, its contents are treated as the contents of a configuration file.</dd>
</dl> <h3>File format</h3>
<p>Configuration files consist of name = value pairs, one per line. Comments start with a # character.</p>
<p>Example:</p>

<pre>keep-outputs = true       # Nice for developers
keep-derivations = true   # Idem
</pre>
<p>Other files can be included with a line like include &lt;path&gt;, where &lt;path&gt; is interpreted relative to the current configuration file. A missing file is an error unless !include is used instead.</p>
<p>A configuration setting usually overrides any previous value. However, for settings that take a list of items, you can prefix the name of the setting by extra- to <i>append</i> to the previous value.</p>
<p>For instance,</p>

<pre>substituters = a b
extra-substituters = c d
</pre>
<p>defines the substituters setting to be a b c d.</p>
<p>Unknown option names are not an error, and are simply ignored with a warning.</p> <h3>Command line flags</h3>
<p>Configuration options can be set on the command line, overriding the values set in the <b>configuration file</b>:</p>
<dl> 
<dt>•</dt> 
<dd>Every configuration setting has corresponding command line flag (e.g. --max-jobs 16). Boolean settings do not need an argument, and can be explicitly disabled with the no- prefix (e.g. --keep-failed and --no-keep-failed).</dd>
<dd>Unknown option names are invalid flags (unless there is already a flag with that name), and are rejected with an error.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>The flag --option &lt;name&gt; &lt;value&gt; is interpreted exactly like a &lt;name&gt; = &lt;value&gt; in a setting file.</dd>
<dd>Unknown option names are ignored with a warning.</dd></dl>
<p>The extra- prefix is supported for settings that take a list of items (e.g. --extra-trusted users alice or --option extra-trusted-users alice).</p> <h3>Integer settings</h3>
<p>Settings that have an integer type support the suffixes K, M, G and T. These cause the specified value to be multiplied by 2^10, 2^20, 2^30 and 2^40, respectively. For instance, --min-free 1M is equivalent to --min-free 1048576.</p> <h2>Available settings</h2>
<dl> 
<dt>•</dt> 
<dd><b></b>abort-on-warn</dd>
<dd>If set to true, <b></b>builtins.warn throws an error when logging a warning.</dd> 
 
<dd>This will give you a stack trace that leads to the location of the warning.</dd> 
 
<dd>This is useful for finding information about warnings in third-party Nix code when you can not start the interactive debugger, such as when Nix is called from a non-interactive script. See <b></b>debugger-on-warn.</dd> 
 
<dd>Currently, a stack trace can only be produced when the debugger is enabled, or when evaluation is aborted.</dd> 
 
<dd>This option can be enabled by setting NIX_ABORT_ON_WARN=1 in the environment.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>accept-flake-config</dd>
<dd><b>Warning</b></dd> 
 
<dd>This setting is part of an <b>experimental feature</b>.</dd> 
 
<dd>To change this setting, make sure the <b></b>flakes experimental feature is enabled. For example, include the following in <b></b>nix.conf:</dd></dl>

<pre>extra-experimental-features = flakes
accept-flake-config = ...
</pre> <dl> 
 
<dd>Whether to accept Nix configuration settings from a flake without prompting.</dd> 
 
<dd><b>Default:</b> false</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>access-tokens</dd>
<dd>Access tokens used to access protected GitHub, GitLab, or other locations requiring token-based authentication.</dd> 
 
<dd>Access tokens are specified as a string made up of space-separated host=token values. The specific token used is selected by matching the host portion against the “host” specification of the input. The host portion may contain a path element which matches against the prefix URL for the input. (eg: github.com/org=token). The actual use of the token value is determined by the type of resource being accessed:</dd></dl> <ul> <li>Github: the token value is the OAUTH-TOKEN string obtained as the Personal Access Token from the Github server (see <i>https://docs.github.com/en/developers/apps/building-oauth-apps/authorizing-oauth-apps</i>).</li> <li>Gitlab: the token value is either the OAuth2 token or the Personal Access Token (these are different types tokens for gitlab, see <i>https://docs.gitlab.com/12.10/ee/api/README.html#authentication</i>). The token value should be type:tokenstring where type is either OAuth2 or PAT to indicate which type of token is being specified.</li>
</ul> <dl> 
 
<dd>Example ~/.config/nix/nix.conf:</dd>
</dl>

<pre>access-tokens = github.com=23ac...b289 gitlab.mycompany.com=PAT:A123Bp_Cd..EfG gitlab.com=OAuth2:1jklw3jk
</pre>
<dl> 
 
<dd>Example ~/code/flake.nix:</dd>
</dl>

<pre>input.foo = {
type = &quot;gitlab&quot;;
host = &quot;gitlab.mycompany.com&quot;;
owner = &quot;mycompany&quot;;
repo = &quot;pro&quot;;
};
</pre>
<dl> 
 
<dd>This example specifies three tokens, one each for accessing github.com, gitlab.mycompany.com, and gitlab.com.</dd> 
 
<dd>The input.foo uses the “gitlab” fetcher, which might requires specifying the token type along with the token value.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>allow-dirty</dd>
<dd>Whether to allow dirty Git/Mercurial trees.</dd> 
 
<dd><b>Default:</b> true</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>allow-dirty-locks</dd>
<dd><b>Warning</b></dd> 
 
<dd>This setting is part of an <b>experimental feature</b>.</dd> 
 
<dd>To change this setting, make sure the <b></b>flakes experimental feature is enabled. For example, include the following in <b></b>nix.conf:</dd></dl>

<pre>extra-experimental-features = flakes
allow-dirty-locks = ...
</pre> <dl> 
 
<dd>Whether to allow dirty inputs (such as dirty Git workdirs) to be locked via their NAR hash. This is generally bad practice since Nix has no way to obtain such inputs if they are subsequently modified. Therefore lock files with dirty locks should generally only be used for local testing, and should not be pushed to other users.</dd> 
 
<dd><b>Default:</b> false</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>allow-import-from-derivation</dd>
<dd>By default, Nix allows <b>Import from Derivation</b>.</dd> 
 
<dd>With this option set to false, Nix throws an error when evaluating an expression that uses this feature, even when the required store object is readily available. This ensures that evaluation doesn’t require any builds to take place, regardless of the state of the store.</dd> 
 
<dd><b>Default:</b> true</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>allow-new-privileges</dd>
<dd>(Linux-specific.) By default, builders on Linux cannot acquire new privileges by calling setuid/setgid programs or programs that have file capabilities. For example, programs such as sudo or ping should fail. (Note that in sandbox builds, no such programs are available unless you bind-mount them into the sandbox via the sandbox-paths option.) You can allow the use of such programs by enabling this option. This is impure and usually undesirable, but may be useful in certain scenarios (e.g. to spin up containers or set up userspace network interfaces in tests).</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>allow-symlinked-store</dd>
<dd>If set to true, Nix stops complaining if the store directory (typically /nix/store) contains symlink components.</dd> 
 
<dd>This risks making some builds “impure” because builders sometimes “canonicalise” paths by resolving all symlink components. Problems occur if those builds are then deployed to machines where /nix/store resolves to a different location from that of the build machine. You can enable this setting if you are sure you’re not going to do that.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>allow-unsafe-native-code-during-evaluation</dd>
<dd>Enable built-in functions that allow executing native code.</dd> 
 
<dd>In particular, this adds:</dd></dl> <dl> 
<dt>•</dt> 
<dd>builtins.importNative <i>path</i> <i>symbol</i></dd>
<dd>Opens dynamic shared object (DSO) at <i>path</i>, loads the function with the symbol name <i>symbol</i> from it and runs it. The loaded function must have the following signature: cpp extern &quot;C&quot; typedef void (*ValueInitialiser) (EvalState &amp; state, Value &amp; v); </dd> 
 
<dd>The <b>Nix C++ API documentation</b> has more details on evaluator internals.</dd></dl> <dl> 
<dt>•</dt> 
<dd>builtins.exec <i>arguments</i></dd>
<dd>Execute a program, where <i>arguments</i> are specified as a list of strings, and parse its output as a Nix expression.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>allowed-impure-host-deps</dd>
<dd>Which prefixes to allow derivations to ask for access to (primarily for Darwin).</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>allowed-uris</dd>
<dd>A list of URI prefixes to which access is allowed in restricted evaluation mode. For example, when set to https://github.com/NixOS, builtin functions such as fetchGit are allowed to access https://github.com/NixOS/patchelf.git.</dd> 
 
<dd>Access is granted when</dd></dl> <ul> <li>the URI is equal to the prefix,  </li> <li>or the URI is a subpath of the prefix,  </li> <li>or the prefix is a URI scheme ended by a colon : and the URI has the same scheme.</li>
</ul> <dl> 
 
<dd><b>Default:</b> <i>empty</i></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>allowed-users</dd>
<dd>A list of user names, separated by whitespace. These users are allowed to connect to the Nix daemon.</dd> 
 
<dd>You can specify groups by prefixing names with @. For instance, @wheel means all users in the wheel group. Also, you can allow all users by specifying *.</dd><dd><b>Note</b></dd> 
 
<dd>Trusted users (set in <b></b>trusted-users) can always connect to the Nix daemon.</dd>
<dd><b>Default:</b> *</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>always-allow-substitutes</dd>
<dd>If set to true, Nix ignores the <b></b>allowSubstitutes attribute in derivations and always attempt to use <b>available substituters</b>.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>auto-allocate-uids</dd>
<dd><b>Warning</b></dd> 
 
<dd>This setting is part of an <b>experimental feature</b>.</dd> 
 
<dd>To change this setting, make sure the <b></b>auto-allocate-uids experimental feature is enabled. For example, include the following in <b></b>nix.conf:</dd></dl>

<pre>extra-experimental-features = auto-allocate-uids
auto-allocate-uids = ...
</pre> <dl> 
 
<dd>Whether to select UIDs for builds automatically, instead of using the users in build-users-group.</dd> 
 
<dd>UIDs are allocated starting at 872415232 (0x34000000) on Linux and 56930 on macOS.</dd> 
 
<dd><b>Default:</b> false</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>auto-optimise-store</dd>
<dd>If set to true, Nix automatically detects files in the store that have identical contents, and replaces them with hard links to a single copy. This saves disk space. If set to false (the default), you can still run nix-store --optimise to get rid of duplicate files.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>bash-prompt</dd>
<dd>The bash prompt (PS1) in nix develop shells.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>bash-prompt-prefix</dd>
<dd>Prefix prepended to the PS1 environment variable in nix develop shells.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>bash-prompt-suffix</dd>
<dd>Suffix appended to the PS1 environment variable in nix develop shells.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>build-dir</dd>
<dd>Override the build-dir store setting for all stores that have this setting.</dd> 
 
<dd>See also the per-store <b></b>build-dir setting.</dd> 
 
<dd><b>Default:</b> ``</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>build-hook</dd>
<dd>The path to the helper program that executes remote builds.</dd> 
 
<dd>Nix communicates with the build hook over stdio using a custom protocol to request builds that cannot be performed directly by the Nix daemon. The default value is the internal Nix binary that implements remote building.</dd><dd><b>Important</b></dd> 
 
<dd>Change this setting only if you really know what you’re doing.</dd>
<dd><b>Default:</b> nix __build-remote</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>build-poll-interval</dd>
<dd>How often (in seconds) to poll for locks.</dd> 
 
<dd><b>Default:</b> 5</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>build-users-group</dd>
<dd>This options specifies the Unix group containing the Nix build user accounts. In multi-user Nix installations, builds should not be performed by the Nix account since that would allow users to arbitrarily modify the Nix store and database by supplying specially crafted builders; and they cannot be performed by the calling user since that would allow him/her to influence the build result.</dd> 
 
<dd>Therefore, if this option is non-empty and specifies a valid group, builds are performed under the user accounts that are a member of the group specified here (as listed in /etc/group). Those user accounts should not be used for any other purpose!</dd> 
 
<dd>Nix never runs two builds under the same user account at the same time. This is to prevent an obvious security hole: a malicious user writing a Nix expression that modifies the build result of a legitimate Nix expression being built by another user. Therefore it is good to have as many Nix build user accounts as you can spare. (Remember: uids are cheap.)</dd> 
 
<dd>The build users should have permission to create files in the Nix store, but not delete them. Therefore, /nix/store should be owned by the Nix account, its group should be the group specified here, and its mode should be 1775.</dd> 
 
<dd>If the build users group is empty, builds are performed under the uid of the Nix process (that is, the uid of the caller if NIX_REMOTE is empty, the uid under which the Nix daemon runs if NIX_REMOTE is daemon). Obviously, this should not be used with a nix daemon accessible to untrusted clients.</dd> 
 
<dd>Defaults to nixbld when running as root, <i>empty</i> otherwise.</dd> 
 
<dd><b>Default:</b> <i>machine-specific</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>builders</dd>
<dd>A semicolon- or newline-separated list of build machines.</dd> 
 
<dd>In addition to the <b>usual ways of setting configuration options</b>, the value can be read from a file by prefixing its absolute path with @.</dd><dd><b>Example</b></dd> 
 
<dd>This is the default setting:</dd></dl>

<pre>builders = @/etc/nix/machines
</pre> <dl> 
 
<dd>Each machine specification consists of the following elements, separated by spaces. Only the first element is required. To leave a field at its default, set it to -.</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>The URI of the remote store in the format ssh://[username@]hostname[:port].</dd>
<dd><b>Example</b></dd> 
 
<dd>ssh://nix@mac</dd></dl> <dl> 
 
<dd>For backward compatibility, ssh:// may be omitted. The hostname may be an alias defined in ~/.ssh/config.</dd> 
<dt>2.</dt> 
<dd>A comma-separated list of <b>Nix system types</b>. If omitted, this defaults to the local platform type.</dd>
<dd><b>Example</b></dd> 
 
<dd>aarch64-darwin</dd><dd>It is possible for a machine to support multiple platform types.</dd>
<dd><b>Example</b></dd> 
 
<dd>i686-linux,x86_64-linux</dd></dl> <dl> 
<dt>3.</dt> 
<dd>The SSH identity file to be used to log in to the remote machine. If omitted, SSH uses its regular identities.</dd>
<dd><b>Example</b></dd> 
 
<dd>/home/user/.ssh/id_mac</dd></dl> <dl> 
<dt>4.</dt> 
<dd>The maximum number of builds that Nix executes in parallel on the machine. Typically this should be equal to the number of CPU cores.</dd> 
<dt>5.</dt> 
<dd>The “speed factor”, indicating the relative speed of the machine as a positive integer. If there are multiple machines of the right type, Nix prefers the fastest, taking load into account.</dd> 
<dt>6.</dt> 
<dd>A comma-separated list of supported <b>system features</b>.</dd> 
 
<dd>A machine is only used to build a derivation if all the features in the derivation’s <b></b>requiredSystemFeatures attribute are supported by that machine.</dd> 
<dt>7.</dt> 
<dd>A comma-separated list of required <b>system features</b>.</dd> 
 
<dd>A machine is only used to build a derivation if all of the machine’s required features appear in the derivation’s <b></b>requiredSystemFeatures attribute.</dd> 
<dt>8.</dt> 
<dd>The (base64-encoded) public host key of the remote machine. If omitted, SSH uses its regular known_hosts file.</dd> 
 
<dd>The value for this field can be obtained via base64 -w0.</dd>
<dd><b>Example</b></dd> 
 
<dd>Multiple builders specified on the command line:</dd></dl>

<pre>--builders 'ssh://mac x86_64-darwin ; ssh://beastie x86_64-freebsd'
</pre>
<dl> 
 
<dd><b>Example</b></dd> 
 
<dd>This specifies several machines that can perform i686-linux builds:</dd>
</dl>

<pre>nix@scratchy.labs.cs.uu.nl i686-linux /home/nix/.ssh/id_scratchy 8 1 kvm
nix@itchy.labs.cs.uu.nl    i686-linux /home/nix/.ssh/id_scratchy 8 2
nix@poochie.labs.cs.uu.nl  i686-linux /home/nix/.ssh/id_scratchy 1 2 kvm benchmark
</pre>
<dl> 
 
<dd>However, poochie only builds derivations that have the attribute</dd>
</dl>

<pre>requiredSystemFeatures = [ &quot;benchmark&quot; ];
</pre>
<dl> 
 
<dd>or</dd>
</dl>

<pre>requiredSystemFeatures = [ &quot;benchmark&quot; &quot;kvm&quot; ];
</pre>
<dl> 
 
<dd>itchy cannot do builds that require kvm, but scratchy does support such builds. For regular builds, itchy is preferred over scratchy because it has a higher speed factor.</dd>
<dd>For Nix to use substituters, the calling user must be in the <b></b>trusted-users list.</dd><dd><b>Note</b></dd> 
 
<dd>A build machine must be accessible via SSH and have Nix installed. nix must be available in $PATH for the user connecting over SSH.</dd> 
 
<dd><b>Warning</b></dd> 
 
<dd>If you are building via the Nix daemon (default), the Nix daemon user account on the local machine (that is, root) requires access to a user account on the remote machine (not necessarily root).</dd> 
 
<dd>If you can’t or don’t want to configure root to be able to access the remote machine, set <b></b>store to any <b>local store</b>, e.g. by passing --store /tmp to the command on the local machine.</dd>
<dd>To build only on remote machines and disable local builds, set <b></b>max-jobs to 0.</dd> 
 
<dd>If you want the remote machines to use substituters, set <b></b>builders-use-substitutes to true.</dd> 
 
<dd><b>Default:</b> <i>machine-specific</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>builders-use-substitutes</dd>
<dd>If set to true, Nix instructs <b>remote build machines</b> to use their own <b></b>substituters if available.</dd> 
 
<dd>It means that remote build hosts fetch as many dependencies as possible from their own substituters (e.g, from cache.nixos.org) instead of waiting for the local machine to upload them all. This can drastically reduce build times if the network connection between the local machine and the remote build host is slow.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>commit-lock-file-summary</dd>
<dd><b>Warning</b></dd> 
 
<dd>This setting is part of an <b>experimental feature</b>.</dd> 
 
<dd>To change this setting, make sure the <b></b>flakes experimental feature is enabled. For example, include the following in <b></b>nix.conf:</dd></dl>

<pre>extra-experimental-features = flakes
commit-lock-file-summary = ...
</pre> <dl> 
 
<dd>The commit summary to use when committing changed flake lock files. If empty, the summary is generated based on the action performed.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd> 
 
<dd><b>Deprecated alias:</b> commit-lockfile-summary</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>compress-build-log</dd>
<dd>If set to true (the default), build logs written to /nix/var/log/nix/drvs are compressed on the fly using bzip2. Otherwise, they are not compressed.</dd> 
 
<dd><b>Default:</b> true</dd> 
 
<dd><b>Deprecated alias:</b> build-compress-log</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>connect-timeout</dd>
<dd>The timeout (in seconds) for establishing connections in the binary cache substituter. It corresponds to curl’s --connect-timeout option. A value of 0 means no limit.</dd> 
 
<dd><b>Default:</b> 15</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>cores</dd>
<dd>Sets the value of the NIX_BUILD_CORES environment variable in the <b>invocation of the </b>builder executable of a derivation. The builder executable can use this variable to control its own maximum amount of parallelism.</dd> 
 
<dd>For instance, in Nixpkgs, if the attribute enableParallelBuilding for the mkDerivation build helper is set to true, it passes the -j${NIX_BUILD_CORES} flag to GNU Make.</dd> 
 
<dd>If set to 0, nix will detect the number of CPU cores and pass this number via NIX_BUILD_CORES.</dd><dd><b>Note</b></dd> 
 
<dd>The number of parallel local Nix build jobs is independently controlled with the <b></b>max-jobs setting.</dd>
<dd><b>Default:</b> 0</dd> 
 
<dd><b>Deprecated alias:</b> build-cores</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>debugger-on-trace</dd>
<dd>If set to true and the --debugger flag is given, the following functions enter the debugger like <b></b>builtins.break:</dd></dl> <ul> <li><b></b>builtins.trace  </li> <li><b></b>builtins.traceVerbose if <b></b>trace-verbose is set to true.  </li> <li><b></b>builtins.warn</li>
</ul> <dl> 
 
<dd>This is useful for debugging warnings in third-party Nix code.</dd> 
 
<dd><b>Default:</b> false</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>debugger-on-warn</dd>
<dd>If set to true and the --debugger flag is given, <b></b>builtins.warn will enter the debugger like <b></b>builtins.break.</dd> 
 
<dd>This is useful for debugging warnings in third-party Nix code.</dd> 
 
<dd>Use <b></b>debugger-on-trace to also enter the debugger on legacy warnings that are logged with <b></b>builtins.trace.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>diff-hook</dd>
<dd>Absolute path to an executable capable of diffing build results. The hook is executed if run-diff-hook is true, and the output of a build is known to not be the same. This program is not executed to determine if two results are the same.</dd> 
 
<dd>The diff hook is executed by the same user and group who ran the build. However, the diff hook does not have write access to the store path just built.</dd> 
 
<dd>The diff hook program receives three parameters:</dd></dl> <dl> 
<dt>1.</dt> 
<dd>A path to the previous build’s results</dd> 
<dt>2.</dt> 
<dd>A path to the current build’s results</dd> 
<dt>3.</dt> 
<dd>The path to the build’s derivation</dd> 
<dt>4.</dt> 
<dd>The path to the build’s scratch directory. This directory exists only if the build was run with --keep-failed.</dd>
<dd>The stderr and stdout output from the diff hook isn’t displayed to the user. Instead, it prints to the nix-daemon’s log.</dd> 
 
<dd>When using the Nix daemon, diff-hook must be set in the nix.conf configuration file, and cannot be passed at the command line.</dd> 
 
<dd><b>Default:</b> ``</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>download-attempts</dd>
<dd>The number of times Nix attempts to download a file before giving up.</dd> 
 
<dd><b>Default:</b> 5</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>download-buffer-size</dd>
<dd>The size of Nix’s internal download buffer in bytes during curl transfers. If data is not processed quickly enough to exceed the size of this buffer, downloads may stall. The default is 1048576 (1 MiB).</dd> 
 
<dd><b>Default:</b> 1048576</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>download-speed</dd>
<dd>Specify the maximum transfer rate in kilobytes per second you want Nix to use for downloads.</dd> 
 
<dd><b>Default:</b> 0</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>eval-attrset-update-layer-rhs-threshold</dd>
<dd>Tunes the maximum size of an attribute set that, when used as a right operand in an <b>attribute set update expression</b>, uses a more space-efficient linked-list representation of attribute sets.</dd> 
 
<dd>Setting this to larger values generally leads to less memory allocations, but may lead to worse evaluation performance.</dd> 
 
<dd>A value of 0 disables this optimization completely.</dd> 
 
<dd>This is an advanced performance tuning option and typically should not be changed. The default value is chosen to balance performance and memory usage. On 32 bit systems where memory is scarce, the default is a large value to reduce the amount of allocations.</dd> 
 
<dd><b>Default:</b> 16</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>eval-cache</dd>
<dd>Whether to use the flake evaluation cache. Certain commands won’t have to evaluate when invoked for the second time with a particular version of a flake. Intermediate results are not cached.</dd> 
 
<dd><b>Default:</b> true</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>eval-profile-file</dd>
<dd>Specifies the file where <b>evaluation profile</b> is saved.</dd> 
 
<dd><b>Default:</b> nix.profile</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>eval-profiler</dd>
<dd>Enables evaluation profiling. The following modes are supported:</dd></dl> <dl> 
<dt>•</dt> 
<dd>flamegraph stack sampling profiler. Outputs folded format, one line per stack (suitable for flamegraph.pl and compatible tools).</dd>
<dd>Use <b></b>eval-profile-file to specify where the profile is saved.</dd> 
 
<dd>See <b>Using the </b>eval-profiler.</dd> 
 
<dd><b>Default:</b> disabled</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>eval-profiler-frequency</dd>
<dd>Specifies the sampling rate in hertz for sampling evaluation profilers. Use 0 to sample the stack after each function call. See <b></b>eval-profiler.</dd> 
 
<dd><b>Default:</b> 99</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>eval-system</dd>
<dd>This option defines <b></b>builtins.currentSystem in the Nix language if it is set as a non-empty string. Otherwise, if it is defined as the empty string (the default), the value of the <b></b>system configuration setting is used instead.</dd> 
 
<dd>Unlike system, this setting does not change what kind of derivations can be built locally. This is useful for evaluating Nix code on one system to produce derivations to be built on another type of system.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>experimental-features</dd>
<dd>Experimental features that are enabled.</dd> 
 
<dd>Example:</dd></dl>

<pre>experimental-features = nix-command flakes
</pre>
<dl> 
 
<dd>The following experimental features are available:</dd>
</dl> <ul> <li><b></b>auto-allocate-uids  </li> <li><b></b>blake3-hashes  </li> <li><b></b>ca-derivations  </li> <li><b></b>cgroups  </li> <li><b></b>configurable-impure-env  </li> <li><b></b>daemon-trust-override  </li> <li><b></b>dynamic-derivations  </li> <li><b></b>external-builders  </li> <li><b></b>fetch-closure  </li> <li><b></b>fetch-tree  </li> <li><b></b>flakes  </li> <li><b></b>git-hashing  </li> <li><b></b>impure-derivations  </li> <li><b></b>local-overlay-store  </li> <li><b></b>mounted-ssh-store  </li> <li><b></b>nix-command  </li> <li><b></b>parse-toml-timestamps  </li> <li><b></b>pipe-operators  </li> <li><b></b>read-only-local-store  </li> <li><b></b>recursive-nix  </li> <li><b></b>verified-fetches</li>
</ul> <dl> 
 
<dd>Experimental features are <b>further documented in the manual</b>.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>external-builders</dd>
<dd>Helper programs that execute derivations.</dd> 
 
<dd>The program is passed a JSON document that describes the build environment as the final argument. The JSON document looks like this:</dd> 
 
<dd>{ “args”: [ “-e”, “/nix/store/vj1c3wf9…-source-stdenv.sh”, “/nix/store/shkw4qm9…-default-builder.sh” ], “builder”: “/nix/store/s1qkj0ph…-bash-5.2p37/bin/bash”, “env”: { “HOME”: “/homeless-shelter”, “builder”: “/nix/store/s1qkj0ph…-bash-5.2p37/bin/bash”, “nativeBuildInputs”: “/nix/store/l31j72f1…-version-check-hook”, “out”: “/nix/store/2yx2prgx…-hello-2.12.2” … }, “inputPaths”: [ “/nix/store/14dciax3…-glibc-2.32-54-dev”, “/nix/store/1azs5s8z…-gettext-0.21”, … ], “outputs”: { “out”: “/nix/store/2yx2prgx…-hello-2.12.2” }, “realStoreDir”: “/nix/store”, “storeDir”: “/nix/store”, “system”: “aarch64-linux”, “tmpDir”: “/private/tmp/nix-build-hello-2.12.2.drv-0/build”, “tmpDirInSandbox”: “/build”, “topTmpDir”: “/private/tmp/nix-build-hello-2.12.2.drv-0”, “version”: 1 }</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>extra-platforms</dd>
<dd>System types of executables that can be run on this machine.</dd> 
 
<dd>Nix only builds a given <b>store derivation</b> locally when its system attribute equals any of the values specified here or in the <b></b>system option.</dd> 
 
<dd>Setting this can be useful to build derivations locally on compatible machines:</dd></dl> <ul> <li>i686-linux executables can be run on x86_64-linux machines (set by default)  </li> <li>x86_64-darwin executables can be run on macOS aarch64-darwin with Rosetta 2 (set by default where applicable)  </li> <li>armv6 and armv5tel executables can be run on armv7  </li> <li>some aarch64 machines can also natively run 32-bit ARM code  </li> <li>qemu-user may be used to support non-native platforms (though this may be slow and buggy)</li>
</ul> <dl> 
 
<dd>Build systems usually detect the target platform to be the current physical system and therefore produce machine code incompatible with what may be intended in the derivation. You should design your derivation’s builder accordingly and cross-check the results when using this option against natively-built versions of your derivation.</dd> 
 
<dd><b>Default:</b> <i>machine-specific</i></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>fallback</dd>
<dd>If set to true, Nix falls back to building from source if a binary substitute fails. This is equivalent to the --fallback flag. The default is false.</dd> 
 
<dd><b>Default:</b> false</dd> 
 
<dd><b>Deprecated alias:</b> build-fallback</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>filter-syscalls</dd>
<dd>Whether to prevent certain dangerous system calls, such as creation of setuid/setgid files or adding ACLs or extended attributes. Only disable this if you’re aware of the security implications.</dd> 
 
<dd><b>Default:</b> true</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>flake-registry</dd>
<dd><b>Warning</b></dd> 
 
<dd>This setting is part of an <b>experimental feature</b>.</dd> 
 
<dd>To change this setting, make sure the <b></b>flakes experimental feature is enabled. For example, include the following in <b></b>nix.conf:</dd></dl>

<pre>extra-experimental-features = flakes
flake-registry = ...
</pre> <dl> 
 
<dd>Path or URI of the global flake registry.</dd> 
 
<dd>When empty, disables the global flake registry.</dd> 
 
<dd><b>Default:</b> https://channels.nixos.org/flake-registry.json</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>fsync-metadata</dd>
<dd>If set to true, changes to the Nix store metadata (in /nix/var/nix/db) are synchronously flushed to disk. This improves robustness in case of system crashes, but reduces performance. The default is true.</dd> 
 
<dd><b>Default:</b> true</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>fsync-store-paths</dd>
<dd>Whether to call fsync() on store paths before registering them, to flush them to disk. This improves robustness in case of system crashes, but reduces performance. The default is false.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>gc-reserved-space</dd>
<dd>Amount of reserved disk space for the garbage collector.</dd> 
 
<dd><b>Default:</b> 8388608</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>hashed-mirrors</dd>
<dd>A list of web servers used by builtins.fetchurl to obtain files by hash. Given a hash algorithm <i>ha</i> and a base-16 hash <i>h</i>, Nix tries to download the file from <i>hashed-mirror</i>/<i>ha</i>/<i>h</i>. This allows files to be downloaded even if they have disappeared from their original URI. For example, given an example mirror http://tarballs.nixos.org/, when building the derivation</dd></dl>

<pre>builtins.fetchurl {
url = &quot;https://example.org/foo-1.2.3.tar.xz&quot;;
sha256 = &quot;2c26b46b68ffc68ff99b453c1d30413413422d706483bfa0f98a5e886266e7ae&quot;;
}
</pre>
<dl> 
 
<dd>Nix will attempt to download this file from http://tarballs.nixos.org/sha256/2c26b46b68ffc68ff99b453c1d30413413422d706483bfa0f98a5e886266e7ae first. If it is not available there, it tries the original URI.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>http-connections</dd>
<dd>The maximum number of parallel TCP connections used to fetch files from binary caches and by other downloads. It defaults to 25. 0 means no limit.</dd> 
 
<dd><b>Default:</b> 25</dd> 
 
<dd><b>Deprecated alias:</b> binary-caches-parallel-connections</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>http2</dd>
<dd>Whether to enable HTTP/2 support.</dd> 
 
<dd><b>Default:</b> true</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>id-count</dd>
<dd>The number of UIDs/GIDs to use for dynamic ID allocation.</dd> 
 
<dd><b>Default:</b> 8388608</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>ignore-try</dd>
<dd>If set to true, ignore exceptions inside ‘tryEval’ calls when evaluating Nix expressions in debug mode (using the –debugger flag). By default the debugger pauses on all exceptions.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>ignored-acls</dd>
<dd>A list of ACLs that should be ignored, normally Nix attempts to remove all ACLs from files and directories in the Nix store, but some ACLs like security.selinux or system.nfs4_acl can’t be removed even by root. Therefore it’s best to just ignore them.</dd> 
 
<dd><b>Default:</b> security.csm security.selinux system.nfs4_acl</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>impersonate-linux-26</dd>
<dd>Whether to impersonate a Linux 2.6 machine on newer kernels.</dd> 
 
<dd><b>Default:</b> false</dd> 
 
<dd><b>Deprecated alias:</b> build-impersonate-linux-26</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>impure-env</dd>
<dd><b>Warning</b></dd> 
 
<dd>This setting is part of an <b>experimental feature</b>.</dd> 
 
<dd>To change this setting, make sure the <b></b>configurable-impure-env experimental feature is enabled. For example, include the following in <b></b>nix.conf:</dd></dl>

<pre>extra-experimental-features = configurable-impure-env
impure-env = ...
</pre> <dl> 
 
<dd>A list of items, each in the format of:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>name=value: Set environment variable name to value.</dd>
<dd>If the user is trusted (see trusted-users option), when building a fixed-output derivation, environment variables set in this option is passed to the builder if they are listed in <b></b>impureEnvVars.</dd> 
 
<dd>This option is useful for, e.g., setting https_proxy for fixed-output derivations and in a multi-user Nix installation, or setting private access tokens when fetching a private repository.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>json-log-path</dd>
<dd>A file or unix socket to which JSON records of Nix’s log output are written, in the same format as --log-format internal-json (without the @nix prefixes on each line). Concurrent writes to the same file by multiple Nix processes are not supported and may result in interleaved or corrupted log records.</dd> 
 
<dd><b>Default:</b> ``</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>keep-build-log</dd>
<dd>If set to true (the default), Nix writes the build log of a derivation (i.e. the standard output and error of its builder) to the directory /nix/var/log/nix/drvs. The build log can be retrieved using the command nix-store -l path.</dd> 
 
<dd><b>Default:</b> true</dd> 
 
<dd><b>Deprecated alias:</b> build-keep-log</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>keep-derivations</dd>
<dd>If true (default), the garbage collector keeps the derivations from which non-garbage store paths were built. If false, they are deleted unless explicitly registered as a root (or reachable from other roots).</dd> 
 
<dd>Keeping derivation around is useful for querying and traceability (e.g., it allows you to ask with what dependencies or options a store path was built), so by default this option is on. Turn it off to save a bit of disk space (or a lot if keep-outputs is also turned on).</dd> 
 
<dd><b>Default:</b> true</dd> 
 
<dd><b>Deprecated alias:</b> gc-keep-derivations</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>keep-env-derivations</dd>
<dd>If false (default), derivations are not stored in Nix user environments. That is, the derivations of any build-time-only dependencies may be garbage-collected.</dd> 
 
<dd>If true, when you add a Nix derivation to a user environment, the path of the derivation is stored in the user environment. Thus, the derivation isn’t garbage-collected until the user environment generation is deleted (nix-env --delete-generations). To prevent build-time-only dependencies from being collected, you should also turn on keep-outputs.</dd> 
 
<dd>The difference between this option and keep-derivations is that this one is “sticky”: it applies to any user environment created while this option was enabled, while keep-derivations only applies at the moment the garbage collector is run.</dd> 
 
<dd><b>Default:</b> false</dd> 
 
<dd><b>Deprecated alias:</b> env-keep-derivations</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>keep-failed</dd>
<dd>Whether to keep temporary directories of failed builds.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>keep-going</dd>
<dd>Whether to keep building derivations when another build fails.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>keep-outputs</dd>
<dd>If true, the garbage collector keeps the outputs of non-garbage derivations. If false (default), outputs are deleted unless they are GC roots themselves (or reachable from other roots).</dd> 
 
<dd>In general, outputs must be registered as roots separately. However, even if the output of a derivation is registered as a root, the collector still deletes store paths that are used only at build time (e.g., the C compiler, or source tarballs downloaded from the network). To prevent it from doing so, set this option to true.</dd> 
 
<dd><b>Default:</b> false</dd> 
 
<dd><b>Deprecated alias:</b> gc-keep-outputs</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>lint-absolute-path-literals</dd>
<dd>Controls handling of absolute path literals (paths starting with /) and home path literals (paths starting with ~/).</dd></dl> <ul> <li>ignore: Ignore without warning (default)  </li> <li>warn: Emit a warning about non-portability  </li> <li>fatal: Treat as a parse error</li>
</ul> <dl> 
 
<dd>It is true that some files are more difficult to reference with relative paths, because they would require lots of ../../.. upward traversing to reach them. But firstly, it is probably not a good idea to reference these files — such paths often make Nix expressions less portable and reproducible, as they depend on the file system layout of the machine evaluating the expression.</dd> 
 
<dd>Secondly, with <b>pure evaluation mode</b>, most such files are prohibited to access anyway, whether by absolute or relative paths. In that case, enabling this lint in fatal mode is less disruptive, because the paths pure eval allows are usually not the ones that would be ergonomically expressed with absolute paths anyway.</dd> 
 
<dd><b>Default:</b> ignore</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>lint-short-path-literals</dd>
<dd>Controls handling of relative path literals that don’t start with ./ or ../.</dd></dl> <ul> <li>ignore: Ignore without warning (default)  </li> <li>warn: Emit a warning suggesting to use ./ prefix  </li> <li>fatal: Treat as a parse error</li>
</ul> <dl> 
 
<dd>For example, with this setting set to warn or fatal, foo/bar would suggest using ./foo/bar instead.</dd> 
 
<dd>This is useful for improving code readability and making path literals more explicit.</dd> 
 
<dd><b>Default:</b> ignore</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>lint-url-literals</dd>
<dd>Controls handling of unquoted URLs as part of the Nix language syntax. The Nix language allows for URL literals, like so:</dd></dl>

<pre>$ nix repl
nix-repl&gt; http://foo
&quot;http://foo&quot;
</pre>
<dl> 
 
<dd>Setting this to warn or fatal will cause the Nix parser to warn or throw an error when encountering a URL literal:</dd>
</dl>

<pre>$ nix repl --lint-url-literals fatal
nix-repl&gt; http://foo
error: URL literal 'http://foo' is deprecated
     at «string»:1:1:
          1| http://foo
           | ^
</pre>
<dl> 
 
<dd>Unquoted URLs are being deprecated and their usage is discouraged.</dd> 
 
<dd>The reason is that, as opposed to path literals, URLs have no special properties that distinguish them from regular strings, URLs containing query parameters have to be quoted anyway, and unquoted URLs may confuse external tooling.</dd> 
 
<dd><b>Default:</b> ignore</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>log-lines</dd>
<dd>The number of lines of the tail of the log to show if a build fails.</dd> 
 
<dd><b>Default:</b> 25</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>max-build-log-size</dd>
<dd>This option defines the maximum number of bytes that a builder can write to its stdout/stderr. If the builder exceeds this limit, it’s killed. A value of 0 (the default) means that there is no limit.</dd> 
 
<dd><b>Default:</b> 0</dd> 
 
<dd><b>Deprecated alias:</b> build-max-log-size</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>max-call-depth</dd>
<dd>The maximum function call depth to allow before erroring.</dd> 
 
<dd><b>Default:</b> 10000</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>max-free</dd>
<dd>When a garbage collection is triggered by the min-free option, it stops as soon as max-free bytes are available. The default is infinity (i.e. delete all garbage).</dd> 
 
<dd><b>Default:</b> 9223372036854775807</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>max-jobs</dd>
<dd>Maximum number of jobs that Nix tries to build locally in parallel.</dd> 
 
<dd>The special value auto causes Nix to use the number of CPUs in your system. Use 0 to disable local builds and directly use the remote machines specified in <b></b>builders. This doesn’t affect derivations that have <b></b>preferLocalBuild = true, which are always built locally.</dd><dd><b>Note</b></dd> 
 
<dd>The number of CPU cores to use for each build job is independently determined by the <b></b>cores setting.</dd>
<dd>The setting can be overridden using the --max-jobs (-j) command line switch.</dd> 
 
<dd><b>Default:</b> 1</dd> 
 
<dd><b>Deprecated alias:</b> build-max-jobs</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>max-silent-time</dd>
<dd>This option defines the maximum number of seconds that a builder can go without producing any data on standard output or standard error. This is useful (for instance in an automated build system) to catch builds that are stuck in an infinite loop, or to catch remote builds that are hanging due to network problems. It can be overridden using the --max-silent-time command line switch.</dd> 
 
<dd>The value 0 means that there is no timeout. This is also the default.</dd> 
 
<dd><b>Default:</b> 0</dd> 
 
<dd><b>Deprecated alias:</b> build-max-silent-time</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>max-substitution-jobs</dd>
<dd>This option defines the maximum number of substitution jobs that Nix tries to run in parallel. The default is 16. The minimum value one can choose is 1 and lower values are interpreted as 1.</dd> 
 
<dd><b>Default:</b> 16</dd> 
 
<dd><b>Deprecated alias:</b> substitution-max-jobs</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>min-free</dd>
<dd>When free disk space in /nix/store drops below min-free during a build, Nix performs a garbage-collection until max-free bytes are available or there is no more garbage. A value of 0 (the default) disables this feature.</dd> 
 
<dd><b>Default:</b> 0</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>min-free-check-interval</dd>
<dd>Number of seconds between checking free disk space.</dd> 
 
<dd><b>Default:</b> 5</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>nar-buffer-size</dd>
<dd>Maximum size of NARs before spilling them to disk.</dd> 
 
<dd><b>Default:</b> 33554432</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>narinfo-cache-meta-ttl</dd>
<dd>The TTL in seconds for caching binary cache metadata (i.e. /nix-cache-info). This determines how long information about a binary cache (such as its store directory, priority, and whether it wants mass queries) is considered valid before being refreshed.</dd> 
 
<dd><b>Default:</b> 604800</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>narinfo-cache-negative-ttl</dd>
<dd>The TTL in seconds for negative lookups. If a store path is queried from a <b>substituter</b> but was not found, a negative lookup is cached in the local disk cache database for the specified duration.</dd> 
 
<dd>Set to 0 to force updating the lookup cache.</dd> 
 
<dd>To wipe the lookup cache completely:</dd></dl>

<pre>$ rm $HOME/.cache/nix/binary-cache-v*.sqlite*
# rm /root/.cache/nix/binary-cache-v*.sqlite*
</pre>
<dl> 
 
<dd><b>Default:</b> 3600</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>narinfo-cache-positive-ttl</dd>
<dd>The TTL in seconds for positive lookups. If a store path is queried from a substituter, the result of the query is cached in the local disk cache database including some of the NAR metadata. The default TTL is a month, setting a shorter TTL for positive lookups can be useful for binary caches that have frequent garbage collection, in which case having a more frequent cache invalidation would prevent trying to pull the path again and failing with a hash mismatch if the build isn’t reproducible.</dd> 
 
<dd><b>Default:</b> 2592000</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>netrc-file</dd>
<dd>If set to an absolute path to a netrc file, Nix uses the HTTP authentication credentials in this file when trying to download from a remote host through HTTP or HTTPS. Defaults to $NIX_CONF_DIR/netrc.</dd> 
 
<dd>The netrc file consists of a list of accounts in the following format:</dd> 
 
<dd>machine my-machine login my-username password my-password</dd> 
 
<dd>For the exact syntax, see <b>the </b>curl documentation.</dd><dd><b>Note</b></dd> 
 
<dd>This must be an absolute path, and ~ is not resolved. For example, ~/.netrc won’t resolve to your home directory’s .netrc.</dd>
<dd><b>Default:</b> /dummy/netrc</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>nix-path</dd>
<dd>List of search paths to use for <b>lookup path</b> resolution. This setting determines the value of <b></b>builtins.nixPath and can be used with <b></b>builtins.findFile.</dd></dl> <ul> <li>The configuration setting is overridden by the <b></b>NIX_PATH environment variable.  </li> <li>NIX_PATH is overridden by <b>specifying the setting as the command line flag</b> --nix-path.  </li> <li>Any current value is extended by the <b></b>-I option or --extra-nix-path.</li>
</ul> <dl> 
 
<dd>If the respective paths are accessible, the default values are:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>$HOME/.nix-defexpr/channels</dd>
<dd>The <b>user channel link</b>, pointing to the current state of <b>channels</b> for the current user.</dd></dl> <dl> 
<dt>•</dt> 
<dd>nixpkgs=$NIX_STATE_DIR/profiles/per-user/root/channels/nixpkgs</dd>
<dd>The current state of the nixpkgs channel for the root user.</dd></dl> <dl> 
<dt>•</dt> 
<dd>$NIX_STATE_DIR/profiles/per-user/root/channels</dd>
<dd>The current state of all channels for the root user.</dd> 
 
<dd>These files are set up by the <b>Nix installer</b>. See <b></b>NIX_STATE_DIR for details on the environment variable.</dd><dd><b>Note</b></dd> 
 
<dd>If <b>restricted evaluation</b> is enabled, the default value is empty.</dd> 
 
<dd>If <b>pure evaluation</b> is enabled, builtins.nixPath <i>always</i> evaluates to the empty list [ ].</dd>
<dd><b>Default:</b> <i>machine-specific</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>nix-shell-always-looks-for-shell-nix</dd>
<dd>Before Nix 2.24, <b></b>nix-shell would only look at shell.nix if it was in the working directory - when no file was specified.</dd> 
 
<dd>Since Nix 2.24, nix-shell always looks for a shell.nix, whether that’s in the working directory, or in a directory that was passed as an argument.</dd> 
 
<dd>You may set this to false to temporarily revert to the behavior of Nix 2.23 and older.</dd> 
 
<dd>Using this setting is not recommended. It will be deprecated and removed.</dd> 
 
<dd><b>Default:</b> true</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>nix-shell-shebang-arguments-relative-to-script</dd>
<dd>Before Nix 2.24, relative file path expressions in arguments in a nix-shell shebang were resolved relative to the working directory.</dd> 
 
<dd>Since Nix 2.24, nix-shell resolves these paths in a manner that is relative to the <b>base directory</b>, defined as the script’s directory.</dd> 
 
<dd>You may set this to false to temporarily revert to the behavior of Nix 2.23 and older.</dd> 
 
<dd>Using this setting is not recommended. It will be deprecated and removed.</dd> 
 
<dd><b>Default:</b> true</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>plugin-files</dd>
<dd>A list of plugin files to be loaded by Nix. Each of these files is dlopened by Nix. If they contain the symbol nix_plugin_entry(), this symbol is called. Alternatively, they can affect execution through static initialization. In particular, these plugins may construct static instances of RegisterPrimOp to add new primops or constants to the expression language, RegisterStoreImplementation to add new store implementations, RegisterCommand to add new subcommands to the nix command, and RegisterSetting to add new nix config settings. See the constructors for those types for more details.</dd> 
 
<dd>Warning! These APIs are inherently unstable and may change from release to release.</dd> 
 
<dd>Since these files are loaded into the same address space as Nix itself, they must be DSOs compatible with the instance of Nix running at the time (i.e. compiled against the same headers, not linked to any incompatible libraries). They should not be linked to any Nix libraries directly, as those are already available at load time.</dd> 
 
<dd>If an entry in the list is a directory, all files in the directory are loaded as plugins (non-recursively).</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>post-build-hook</dd>
<dd>Optional. The path to a program to execute after each build.</dd> 
 
<dd>This option is only settable in the global nix.conf, or on the command line by trusted users.</dd> 
 
<dd>When using the nix-daemon, the daemon executes the hook as root. If the nix-daemon is not involved, the hook runs as the user executing the nix-build.</dd></dl> <ul> <li>The hook executes after an evaluation-time build.</li> <li>The hook does not execute on substituted paths.</li> <li>The hook’s output always goes to the user’s terminal.</li> <li>If the hook fails, the build succeeds but no further builds execute.</li> <li>The hook executes synchronously, and blocks other builds from progressing while it runs.</li>
</ul> <dl> 
 
<dd>The program executes with no arguments. The program’s environment contains the following environment variables:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>DRV_PATH The derivation for the built paths.</dd>
<dd>Example: /nix/store/5nihn1a7pa8b25l9zafqaqibznlvvp3f-bash-4.4-p23.drv</dd></dl>
<dl> 
<dt>•</dt> 
<dd>OUT_PATHS Output paths of the built derivation, separated by a space character.</dd>
<dd>Example: /nix/store/l88brggg9hpy96ijds34dlq4n8fan63g-bash-4.4-p23-dev /nix/store/vch71bhyi5akr5zs40k8h2wqxx69j80l-bash-4.4-p23-doc /nix/store/c5cxjywi66iwn9dcx5yvwjkvl559ay6p-bash-4.4-p23-info /nix/store/scz72lskj03ihkcn42ias5mlp4i4gr1k-bash-4.4-p23-man /nix/store/a724znygmd1cac856j3gfsyvih3lw07j-bash-4.4-p23.</dd><dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>pre-build-hook</dd>
<dd>If set, the path to a program that can set extra derivation-specific settings for this system. This is used for settings that can’t be captured by the derivation model itself and are too variable between different versions of the same system to be hard-coded into nix.</dd> 
 
<dd>The hook is passed the derivation path and, if sandboxes are enabled, the sandbox directory. It can then modify the sandbox and send a series of commands to modify various settings to stdout. The currently recognized commands are:</dd></dl> <dl> 
<dt>•</dt> 
<dd>extra-sandbox-paths <br/> Pass a list of files and directories to be included in the sandbox for this build. One entry per line, terminated by an empty line. Entries have the same format as sandbox-paths.</dd>
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>preallocate-contents</dd>
<dd>Whether to preallocate files when writing objects with known size.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>print-missing</dd>
<dd>Whether to print what paths need to be built or downloaded.</dd> 
 
<dd><b>Default:</b> true</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>pure-eval</dd>
<dd>Pure evaluation mode ensures that the result of Nix expressions is fully determined by explicitly declared inputs, and not influenced by external state:</dd></dl> <ul> <li>Restrict file system and network access to files specified by cryptographic hash  </li> <li>Disable impure constants:  </li> <li><b></b>builtins.currentSystem  </li> <li><b></b>builtins.currentTime  </li> <li><b></b>builtins.nixPath  </li> <li><b></b>builtins.storePath</li>
</ul> <dl> 
 
<dd><b>Default:</b> false</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>require-drop-supplementary-groups</dd>
<dd>Following the principle of least privilege, Nix attempts to drop supplementary groups when building with sandboxing.</dd> 
 
<dd>However this can fail under some circumstances. For example, if the user lacks the CAP_SETGID capability. Search <a href="/docs/linux/man/2-setgroups/">setgroups</a>(2) for EPERM to find more detailed information on this.</dd> 
 
<dd>If you encounter such a failure, setting this option to false enables you to ignore it and continue. But before doing so, you should consider the security implications carefully. Not dropping supplementary groups means the build sandbox is less restricted than intended.</dd> 
 
<dd>This option defaults to true when the user is root (since root usually has permissions to call setgroups) and false otherwise.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>require-sigs</dd>
<dd>If set to true (the default), any non-content-addressed path added or copied to the Nix store (e.g. when substituting from a binary cache) must have a signature by a trusted key. A trusted key is one listed in trusted-public-keys, or a public key counterpart to a private key stored in a file listed in secret-key-files.</dd> 
 
<dd>Set to false to disable signature checking and trust all non-content-addressed paths unconditionally.</dd> 
 
<dd>(Content-addressed paths are inherently trustworthy and thus unaffected by this configuration option.)</dd> 
 
<dd><b>Default:</b> true</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>restrict-eval</dd>
<dd>If set to true, the Nix evaluator doesn’t allow access to any files outside of <b></b>builtins.nixPath, or to URIs outside of <b></b>allowed-uris.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>run-diff-hook</dd>
<dd>If true, enable the execution of the diff-hook program.</dd> 
 
<dd>When using the Nix daemon, run-diff-hook must be set in the nix.conf configuration file, and cannot be passed at the command line.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>sandbox</dd>
<dd>If set to true, builds are performed in a <i>sandboxed</i> <i>environment</i>, i.e., they’re isolated from the normal file system hierarchy and only see their dependencies in the Nix store, the temporary build directory, private versions of /proc, /dev, /dev/shm and /dev/pts (on Linux), and the paths configured with the sandbox-paths option. This is useful to prevent undeclared dependencies on files in directories such as /usr/bin. In addition, on Linux, builds run in private PID, mount, network, IPC and UTS namespaces to isolate them from other processes in the system (except that fixed-output derivations do not run in private network namespace to ensure they can access the network).</dd> 
 
<dd>Currently, sandboxing only work on Linux and macOS. The use of a sandbox requires that Nix is run as root (so you should use the “build users” feature to perform the actual builds under different users than root).</dd> 
 
<dd>If this option is set to relaxed, then fixed-output derivations and derivations that have the __noChroot attribute set to true do not run in sandboxes.</dd> 
 
<dd>The default is true on Linux and false on all other platforms.</dd> 
 
<dd><b>Default:</b> true</dd> 
 
<dd><b>Deprecated alias:</b> build-use-chroot, build-use-sandbox</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>sandbox-build-dir</dd>
<dd><i>Linux only</i></dd> 
 
<dd>The build directory inside the sandbox.</dd> 
 
<dd>This directory is backed by <b></b>build-dir on the host.</dd> 
 
<dd><b>Default:</b> /build</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>sandbox-dev-shm-size</dd>
<dd><i>Linux only</i></dd> 
 
<dd>This option determines the maximum size of the tmpfs filesystem mounted on /dev/shm in Linux sandboxes. For the format, see the description of the size option of tmpfs in <a href="/docs/linux/man/8-mount/">mount</a>(8). The default is 50%.</dd> 
 
<dd><b>Default:</b> 50%</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>sandbox-fallback</dd>
<dd>Whether to disable sandboxing when the kernel doesn’t allow it.</dd> 
 
<dd><b>Default:</b> true</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>sandbox-paths</dd>
<dd>A list of paths bind-mounted into Nix sandbox environments. You can use the syntax target=source to mount a path in a different location in the sandbox; for instance, /bin=/nix-bin mounts the path /nix-bin as /bin inside the sandbox. If <i>source</i> is followed by ?, then it is not an error if <i>source</i> does not exist; for example, /dev/nvidiactl? specifies that /dev/nvidiactl only be mounted in the sandbox if it exists in the host filesystem.</dd> 
 
<dd>If the source is in the Nix store, then its closure is added to the sandbox as well.</dd> 
 
<dd>Depending on how Nix was built, the default value for this option may be empty or provide /bin/sh as a bind-mount of bash.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd> 
 
<dd><b>Deprecated alias:</b> build-chroot-dirs, build-sandbox-paths</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>secret-key-files</dd>
<dd>A whitespace-separated list of files containing secret (private) keys. These are used to sign locally-built paths. They can be generated using nix-store --generate-binary-cache-key. The corresponding public key can be distributed to other users, who can add it to trusted-public-keys in their nix.conf.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>show-trace</dd>
<dd>Whether Nix should print out a stack trace in case of Nix expression evaluation errors.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>ssl-cert-file</dd>
<dd>The path of a file containing CA certificates used to authenticate https:// downloads. Nix by default uses the first of the following files that exists:</dd></dl> <dl> 
<dt>1.</dt> 
<dd>/etc/ssl/certs/ca-certificates.crt  </dd> 
<dt>2.</dt> 
<dd>/nix/var/nix/profiles/default/etc/ssl/certs/ca-bundle.crt</dd>
<dd>The path can be overridden by the following environment variables, in order of precedence:</dd></dl> <dl> 
<dt>1.</dt> 
<dd>NIX_SSL_CERT_FILE  </dd> 
<dt>2.</dt> 
<dd>SSL_CERT_FILE</dd>
<dd><b>Default:</b> <i>machine-specific</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>stalled-download-timeout</dd>
<dd>The timeout (in seconds) for receiving data from servers during download. Nix cancels idle downloads after this timeout’s duration.</dd> 
 
<dd><b>Default:</b> 300</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>start-id</dd>
<dd>The first UID and GID to use for dynamic ID allocation.</dd> 
 
<dd><b>Default:</b> 872415232</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>store</dd>
<dd>The <b>URL of the Nix store</b> to use for most operations. See the <b>Store Types</b> section of the manual for supported store types and settings.</dd> 
 
<dd><b>Default:</b> auto</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>substitute</dd>
<dd>If set to true (default), Nix uses binary substitutes if available. This option can be disabled to force building from source.</dd> 
 
<dd><b>Default:</b> true</dd> 
 
<dd><b>Deprecated alias:</b> build-use-substitutes</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>substituters</dd>
<dd>A list of <b>URLs of Nix stores</b> to be used as substituters, separated by whitespace. A substituter is an additional <b>store</b> from which Nix can obtain <b>store objects</b> instead of building them.</dd> 
 
<dd>Substituters are tried based on their priority value, which each substituter can set independently. Lower value means higher priority. The default is https://cache.nixos.org, which has a priority of 40.</dd> 
 
<dd>At least one of the following conditions must be met for Nix to use a substituter:</dd></dl> <ul> <li>The substituter is in the <b></b>trusted-substituters list  </li> <li>The user calling Nix is in the <b></b>trusted-users list</li>
</ul> <dl> 
 
<dd>In addition, each store path should be trusted as described in <b></b>trusted-public-keys</dd> 
 
<dd><b>Default:</b> https://cache.nixos.org/</dd> 
 
<dd><b>Deprecated alias:</b> binary-caches</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>sync-before-registering</dd>
<dd>Whether to call sync() before registering a path as valid.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>system</dd>
<dd>The system type of the current Nix installation. Nix only builds a given <b>store derivation</b> locally when its system attribute equals any of the values specified here or in <b></b>extra-platforms.</dd> 
 
<dd>The default value is set when Nix itself is compiled for the system it will run on. The following system types are widely used, as Nix is actively supported on these platforms:</dd></dl> <ul> <li>x86_64-linux  </li> <li>x86_64-darwin  </li> <li>i686-linux  </li> <li>aarch64-linux  </li> <li>aarch64-darwin  </li> <li>armv6l-linux  </li> <li>armv7l-linux</li>
</ul> <dl> 
 
<dd>In general, you do not have to modify this setting. While you can force Nix to run a Darwin-specific builder executable on a Linux machine, the result would obviously be wrong.</dd> 
 
<dd>This value is available in the Nix language as <b></b>builtins.currentSystem if the <b></b>eval-system configuration option is set as the empty string.</dd> 
 
<dd><b>Default:</b> aarch64-linux</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>system-features</dd>
<dd>A set of system “features” supported by this machine.</dd> 
 
<dd>This complements the <b></b>system and <b></b>extra-platforms configuration options and the corresponding <b></b>system attribute on derivations.</dd> 
 
<dd>A derivation can require system features in the <b></b>requiredSystemFeatures attribute, and the machine to build the derivation must have them.</dd> 
 
<dd>System features are user-defined, but Nix sets the following defaults:</dd></dl> <dl> 
<dt>•</dt> 
<dd>apple-virt</dd>
<dd>Included on Darwin if virtualization is available.</dd></dl> <dl> 
<dt>•</dt> 
<dd>kvm</dd>
<dd>Included on Linux if /dev/kvm is accessible.</dd></dl> <dl> 
<dt>•</dt> 
<dd>nixos-test, benchmark, big-parallel</dd>
<dd>These historical pseudo-features are always enabled for backwards compatibility, as they are used in Nixpkgs to route Hydra builds to specific machines.</dd></dl> <dl> 
<dt>•</dt> 
<dd>ca-derivations</dd>
<dd>Included by default if the <b></b>ca-derivations experimental feature is enabled.</dd> 
 
<dd>This system feature is implicitly required by derivations with the <b></b>__contentAddressed attribute.</dd></dl> <dl> 
<dt>•</dt> 
<dd>recursive-nix</dd>
<dd>Included by default if the <b></b>recursive-nix experimental feature is enabled.</dd></dl> <dl> 
<dt>•</dt> 
<dd>uid-range</dd>
<dd>On Linux, Nix can run builds in a user namespace where they run as root (UID 0) and have 65,536 UIDs available. This is primarily useful for running containers such as systemd-nspawn inside a Nix build. For an example, see [tests/systemd-nspawn/nix][nspawn].</dd> 
 
<dd>[nspawn]: <i>https://github.com/NixOS/nix/blob/67bcb99700a0da1395fa063d7c6586740b304598/tests/systemd-nspawn.nix</i></dd> 
 
<dd>Included by default on Linux if the <b></b>auto-allocate-uids setting is enabled.</dd> 
 
<dd><b>Default:</b> <i>machine-specific</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>tarball-ttl</dd>
<dd>The number of seconds a downloaded tarball is considered fresh. If the cached tarball is stale, Nix checks whether it is still up to date using the ETag header. Nix downloads a new version if the ETag header is unsupported, or the cached ETag doesn’t match.</dd> 
 
<dd>Setting the TTL to 0 forces Nix to always check if the tarball is up to date.</dd> 
 
<dd>Nix caches tarballs in $XDG_CACHE_HOME/nix/tarballs.</dd> 
 
<dd>Files fetched via NIX_PATH, fetchGit, fetchMercurial, fetchTarball, and fetchurl respect this TTL.</dd> 
 
<dd><b>Default:</b> 3600</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>timeout</dd>
<dd>This option defines the maximum number of seconds that a builder can run. This is useful (for instance in an automated build system) to catch builds that are stuck in an infinite loop but keep writing to their standard output or standard error. It can be overridden using the --timeout command line switch.</dd> 
 
<dd>The value 0 means that there is no timeout. This is also the default.</dd> 
 
<dd><b>Default:</b> 0</dd> 
 
<dd><b>Deprecated alias:</b> build-timeout</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>trace-function-calls</dd>
<dd>If set to true, the Nix evaluator traces every function call. Nix prints a log message at the “vomit” level for every function entrance and function exit.</dd> 
 
<dd>function-trace entered undefined position at 1565795816999559622 function-trace exited undefined position at 1565795816999581277 function-trace entered /nix/store/…/example.nix:226:41 at 1565795253249935150 function-trace exited /nix/store/…/example.nix:226:41 at 1565795253249941684</dd> 
 
<dd>The undefined position means the function call is a builtin.</dd> 
 
<dd>Use the contrib/stack-collapse.py script distributed with the Nix source code to convert the trace logs in to a format suitable for flamegraph.pl.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>trace-import-from-derivation</dd>
<dd>By default, Nix allows <b>Import from Derivation</b>.</dd> 
 
<dd>When this setting is true, Nix logs a warning indicating that it performed such an import. This option has no effect if allow-import-from-derivation is disabled.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>trace-verbose</dd>
<dd>Whether builtins.traceVerbose should trace its first argument when evaluated.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>trust-tarballs-from-git-forges</dd>
<dd>If enabled (the default), Nix considers tarballs from GitHub and similar Git forges to be locked if a Git revision is specified, e.g. github:NixOS/patchelf/7c2f768bf9601268a4e71c2ebe91e2011918a70f. This requires Nix to trust that the provider returns the correct contents for the specified Git revision.</dd> 
 
<dd>If disabled, such tarballs are only considered locked if a narHash attribute is specified, e.g. github:NixOS/patchelf/7c2f768bf9601268a4e71c2ebe91e2011918a70f?narHash=sha256-PPXqKY2hJng4DBVE0I4xshv/vGLUskL7jl53roB8UdU%3D.</dd> 
 
<dd><b>Default:</b> true</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>trusted-public-keys</dd>
<dd>A whitespace-separated list of public keys.</dd> 
 
<dd>At least one of the following condition must be met for Nix to accept copying a store object from another Nix store (such as a <b>substituter</b>):</dd></dl> <ul> <li>the store object has been signed using a key in the trusted keys list  </li> <li>the <b></b>require-sigs option has been set to false  </li> <li>the store URL is configured with trusted=true  </li> <li>the store object is <b>content-addressed</b></li>
</ul> <dl> 
 
<dd><b>Default:</b> cache.nixos.org-1:6NCHdD59X431o0gWypbMrAURkbJ16ZPMQFGspcDShjY=</dd> 
 
<dd><b>Deprecated alias:</b> binary-cache-public-keys</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>trusted-substituters</dd>
<dd>A list of <b>Nix store URLs</b>, separated by whitespace. These are not used by default, but users of the Nix daemon can enable them by specifying <b></b>substituters.</dd> 
 
<dd>Unprivileged users (those set in only <b></b>allowed-users but not <b></b>trusted-users) can pass as substituters only those URLs listed in trusted-substituters.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd> 
 
<dd><b>Deprecated alias:</b> trusted-binary-caches</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>trusted-users</dd>
<dd>A list of user names, separated by whitespace. These users will have additional rights when connecting to the Nix daemon, such as the ability to specify additional <b>substituters</b>, or to import unsigned realisations or unsigned input-addressed store objects.</dd> 
 
<dd>You can also specify groups by prefixing names with @. For instance, @wheel means all users in the wheel group.</dd><dd><b>Warning</b></dd> 
 
<dd>Adding a user to trusted-users is essentially equivalent to giving that user root access to the system. For example, the user can access or replace store path contents that are critical for system security.</dd>
<dd><b>Default:</b> root</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>upgrade-nix-store-path-url</dd>
<dd>Used by nix upgrade-nix, the URL of the file that contains the store paths of the latest Nix release.</dd> 
 
<dd><b>Default:</b> https://github.com/NixOS/nixpkgs/raw/master/nixos/modules/installer/tools/nix-fallback-paths.nix</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>use-case-hack</dd>
<dd>Whether to enable a macOS-specific hack for dealing with file name case collisions.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>use-cgroups</dd>
<dd>Whether to execute builds inside cgroups. This is only supported on Linux.</dd> 
 
<dd>Cgroups are required and enabled automatically for derivations that require the uid-range system feature.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>use-registries</dd>
<dd><b>Warning</b></dd> 
 
<dd>This setting is part of an <b>experimental feature</b>.</dd> 
 
<dd>To change this setting, make sure the <b></b>flakes experimental feature is enabled. For example, include the following in <b></b>nix.conf:</dd></dl>

<pre>extra-experimental-features = flakes
use-registries = ...
</pre> <dl> 
 
<dd>Whether to use flake registries to resolve flake references.</dd> 
 
<dd><b>Default:</b> true</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>use-sqlite-wal</dd>
<dd>Whether SQLite should use WAL mode.</dd> 
 
<dd><b>Default:</b> true</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>use-xdg-base-directories</dd>
<dd>If set to true, Nix conforms to the <b>XDG Base Directory Specification</b> for files in $HOME. The environment variables used to implement this are documented in the <b>Environment Variables section</b>.</dd><dd><b>Warning</b> This changes the location of some well-known symlinks that Nix creates, which might break tools that rely on the old, non-XDG-conformant locations.</dd>
<dd>In particular, the following locations change: <table border="1" style="border-style: solid;"> <tr> <td><b>Old</b></td> <td><b>New</b></td> </tr> <tr> <td>~/.nix-profile</td> <td>$XDG_STATE_HOME/nix/profile</td> </tr> <tr> <td>~/.nix-defexpr</td> <td>$XDG_STATE_HOME/nix/defexpr</td> </tr> <tr> <td>~/.nix-channels</td> <td>$XDG_STATE_HOME/nix/channels</td> </tr> </table> </dd> 
 
<dd>If you already have Nix installed and are using <b>profiles</b> or <b>channels</b>, you should migrate manually when you enable this option. If $XDG_STATE_HOME is not set, use $HOME/.local/state/nix instead of $XDG_STATE_HOME/nix. This can be achieved with the following shell commands:</dd></dl>

<pre>nix_state_home=${XDG_STATE_HOME-$HOME/.local/state}/nix
mkdir -p $nix_state_home
mv $HOME/.nix-profile $nix_state_home/profile
mv $HOME/.nix-defexpr $nix_state_home/defexpr
mv $HOME/.nix-channels $nix_state_home/channels
</pre>
<dl> 
 
<dd><b>Default:</b> false</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b></b>user-agent-suffix</dd>
<dd>String appended to the user agent in HTTP requests.</dd> 
 
<dd><b>Default:</b> <i>empty</i></dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>warn-dirty</dd>
<dd>Whether to warn about dirty Git/Mercurial trees.</dd> 
 
<dd><b>Default:</b> true</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>warn-large-path-threshold</dd>
<dd>Warn when copying a path larger than this number of bytes to the Nix store (as determined by its NAR serialisation). Default is 0, which disables the warning. Set it to 1 to warn on all paths.</dd> 
 
<dd><b>Default:</b> 0</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>warn-short-path-literals</dd>
<dd>Deprecated. Use <b></b>lint-short-path-literals= warn instead.</dd> 
 
<dd><b>Default:</b> false</dd></dl>
