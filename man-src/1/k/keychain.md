---

title: "keychain(1)"
name: "keychain"
section: "1"
letter: "k"
url: "/docs/linux/man/1-keychain/"
description: "keychain – Manager for ssh-agent, gpg-agent and private keys. Compatible with POSIX systems."
---

<p>keychain – Manager for ssh-agent, gpg-agent and private keys. Compatible with POSIX systems.</p> <h2>SYNOPSIS</h2>
<pre><code>keychain [ -hklQqV ] [ --clear --confhost --confallhosts --debug --extended --gpg2 --help --ignore-missing --list --noask --nocolor --nogui --noinherit --nolock --quick --quiet --ssh-allow-forwarded --ssh-allow-gpg --ssh-rm --ssh-spawn-gpg --systemd --version ] [ --ssh-agent-socket path ] [ --dir dirname ] [ --host name ] [ --lockwait seconds ] [ --stop which ] [ --timeout minutes ] [ --wipe which ] [ keys... ]</code></pre><h2>INTRODUCTION</h2>
<p><b>Keychain</b> helps you to manage SSH and GPG keys in a convenient and secure manner. It acts as a frontend to &quot;ssh-agent&quot; and &quot;ssh-add&quot;, but allows you to easily have one long-running &quot;ssh-agent&quot; process per system, rather than the norm of one &quot;ssh-agent&quot; per login session.</p>
<p>This dramatically reduces the number of times you need to enter your passphrase. With &quot;keychain&quot;, you only need to enter a passphrase once every time your local machine is rebooted. Keychain also makes it easy for remote cron jobs to securely &quot;hook in&quot; to a long running &quot;ssh-agent&quot; process, allowing your scripts to take advantage of key-based logins.</p>
<p>Keychain also supports GnuPG 2.1 and later, and will automatically start gpg-agent if any GPG keys are referenced on the command-line, and will ensure these credentials are cached in memory and available for use.</p>
<p>Official project home: &lt;https://github.com/danielrobbins/keychain&gt;.</p> <h2>COMPATIBILITY</h2>
<p>Keychain supports most UNIX-like operating systems and intentionally limits its scope to modern, widely deployed implementations of OpenSSH and GnuPG.</p>
<ul> <li>Minimum OpenSSH version: 7.3 <p>OpenSSH 7.3 (released 2016-08-01) introduced the &quot;-G&quot; (config dump) option used by Keychain to expand &quot;host:&quot; extended keys and the &quot;--confallhosts&quot; feature. Because this option is central to modern key discovery, Keychain officially targets OpenSSH 7.3 or newer. Earlier versions (&gt;=6.5) may appear to work for basic usage (loading explicitly named keys) but are not part of the supported test matrix.</p> <p>Key types supported under the 7.3+ baseline include RSA, ECDSA and Ed25519 (Ed25519 first appeared in OpenSSH 6.5). DSA keys have been disabled by default upstream since OpenSSH 7.0; Keychain will still list or load them if they are explicitly enabled and present, but they are considered legacy.</p> <p>Features leveraged from OpenSSH:</p>  <pre>    ssh -V            (implementation detection)
    ssh -nG host      (configuration expansion for host: extended keys)
    ssh-agent -s      (Bourne-compatible environment output; always forced)
    ssh-agent -t      (default key lifetime when spawning)
    ssh-agent -a path (explicit socket path when requested)
    ssh-add -l/-L     (list fingerprints / public keys)
    ssh-add -d/-D     (remove one / remove all keys)
    ssh-add -c        (confirmation mode)
    ssh-add -t        (per-key lifetime override)
    ssh-keygen -l -f  (fingerprint extraction, handles SHA256 &amp; legacy MD5)
    Forwarded agent sockets (optionally adopted with --ssh-allow-forwarded)
    </pre> </li> <li>GnuPG / gpg-agent <p>GnuPG 2.1 or later is required for gpg-agent integration. Keychain uses &quot;gpg-connect-agent&quot; &quot;GETINFO socket_name&quot; and &quot;GETINFO ssh_socket_name&quot; to detect, adopt or (optionally) spawn gpg-agent when acting as an SSH agent via &quot;--ssh-allow-gpg&quot; or &quot;--ssh-spawn-gpg&quot;. Earlier GnuPG versions (2.0.x) lacked reliable SSH key storage support and are not supported.</p> </li> <li>Shells <p>The Keychain script itself requires a POSIX / Bourne-compatible shell. It generates pidfiles for Bourne (&quot;...-sh&quot;), csh/tcsh (&quot;...-csh&quot;) and fish (&quot;...-fish&quot;) shells. Internally Keychain now always consumes the canonical Bourne output of ssh-agent (forced with &quot;-s&quot;) and derives the other shell formats. Bash, ksh and zsh consume the Bourne pidfiles.</p> <p>Keychain is officially supported on Git Bash (MSYS2) for Windows, including proper handling of Windows-style paths and usernames containing spaces.</p> <p>The csh/tcsh and fish pidfiles remain supported for backward compatibility. They are candidates for deprecation: a warning about planned removal will be announced at least two minor releases before any change.</p> </li> <li>Spaces in HOME and paths <p>Keychain 2.9.7+ properly handles home directories and private key paths containing spaces. All path variables in pidfiles (SSH_AUTH_SOCK) are quoted to ensure correct parsing by shells. The implementation uses a robust approach that evaluates ssh-agent output in a subshell to extract environment variables directly, rather than fragile string parsing. This ensures compatibility even if ssh-agent output format changes. File ownership detection uses POSIX-defined ls output format with logic to correctly parse usernames containing spaces.</p> </li> <li>Legacy / Other SSH implementations <p>SunSSH (found on older Oracle Solaris releases) may still function; code paths for SunSSH detection are retained but are not actively tested. They are scheduled for review and possible removal after three future minor releases unless community feedback requests retention.</p> <p>The historical commercial ssh.com implementation and its agent are no longer targets. If detected, behavior may fall back to simpler key loading; advanced features (confirmation, modern fingerprint parsing, host expansion) are not guaranteed. Reporting such usage via GitHub Issues will help shape any future support decisions.</p> </li> <li>Systemd user environment <p>On systems with systemd --user, Keychain can inject &quot;SSH_AUTH_SOCK&quot; (and optionally &quot;SSH_AGENT_PID&quot;) via &quot;--systemd&quot; for wider session availability.</p> </li>
</ul>
<p>Summary: A supported environment is OpenSSH &gt;= 7.3 plus (optionally) GnuPG &gt;= 2.1, running under any modern UNIX-like OS with a POSIX shell. Earlier versions or unlisted SSH implementations may work for basic scenarios but are outside official scope.</p> <h2>LIFECYCLE</h2>
<p>Typically, you configure keychain to run when you first log in to a system. If you are using Bourne shell or bash, you will create a <i>~/.profile</i> or <i>~/.bash_profile</i> file and include the following line in it:</p>

<pre>    eval &quot;$(keychain --eval id_rsa)&quot;
</pre>
<p>Keychain will start ssh-agent if one isn't already running. Keychain then checks to make sure your private keys (in this example, &quot;id_rsa&quot;) are loaded into the agent. If they are not, you are prompted for any passphrase necessary to decrypt them, so that they are cached in memory and available for use.</p>
<p>In addition to printing some user-friendly output to your terminal, keychain will also output important ssh-agent environment variables, which the &quot;$( )&quot; (you can also use &quot;` `&quot;) captures, and the &quot;eval&quot; evaluates, setting these variables in your current shell.</p>
<p>These ssh-agent environment variables are also written to <i>~/.keychain/${HOSTNAME}-sh</i>, so that subsequent logins and non-interactive shells such as cron jobs can source the file to access the running ssh-agent and make passwordless ssh connections using the cached private keys -- even when you are logged out. These files are collectively called <b>pidfiles</b>.</p>
<p>The key files specified on the command-line will be searched for in the <i>~/.ssh/</i> directory, and keychain will expect to find the private key file with the same name, as well as a &quot;.pub&quot; public key. Keychain will also see if any GPG keys are specified, and if so, prompt for any passphrases to cache these keys into &quot;gpg-agent&quot;.</p>
<p>Typically, private SSH key files are specified by filename only, without path, although it is possible to specify an absolute or relative path to the private key file as well. Private key files can be symlinks to the actual key as long as your system has the &quot;readlink&quot; command available. More advanced features are available for specifying keys as well -- see the <b>--extended</b> and <b>--confallhosts</b> options for more information.</p>
<p>In addition, for GPG keys specified, similar steps will be taken to ensure that gpg-agent has the GPG key cached in memory and ready for use.</p> <h2>STREAMLINING AND SIMPLIFICATION</h2>
<p>Keychain 2.9.0 has been streamlined, and with this maintenance several command-line options have been retired as they are not completely necessary. This simplifies the use of the tool by making it more intuitive to use. The files created in <i>~/.keychain</i> have also been cleaned up. This section details all the important changes.</p> <h3>PIDFILE CHANGES</h3>
<p>&quot;Pidfile&quot; is the nickname for files created in <i>~/.keychain</i> which can then be sourced by your scripts to access a running agent.</p>
<p>When using gpg-agent for GPG keys, keychain will no longer create a <i>~/.keychain/${HOSTNAME}-sh-gpg</i> pidfile. This file is no longer needed as the canonical GPG socket inside <i>~/.gnupg/</i> will be used to detect the running gpg-agent, which is the modern convention. GnuPG 2.1 and later have stopped using environment variables to find the agent, so we follow this upstream change.</p> <h3>IMPROVED DEBUGGING</h3>
<p>A new <b>--debug</b> option is now available which will print additional information related to keychain's decisions regarding why and how an agent was found -- or not.</p> <h3>NEW (AND DEPRECATED) OPTIONS</h3>
<p>This section provides an overview of new and deprecated command-line options. For full details on each option, see the respective option definition under &quot;OPTIONS&quot;.</p>
<p><i>Keychain 2.9.2</i></p>
<p>The &quot;--confhost&quot; option has been deprecated. Instead of &quot;--confhost hostname&quot;, use &quot;--extended host:hostname&quot;. This extended format allows multiple keys of multiple types (SSH, GPG and SSH-from-hostname) to be specified on the command-line together. This is also fully compatible with &quot;--confallhosts&quot;, and keychain now de-duplicates the list of keys to be loaded.</p>
<p><i>Keychain 2.9.1</i></p>
<p>The short-lived &quot;--ssh-wipe&quot; and &quot;--gpg-wipe&quot; options that appeared only in version 2.9.0 were replaced with &quot;--wipe <i>which</i>&quot; to work similarly to the &quot;--stop&quot; option, and allows you to specify &quot;ssh&quot;, &quot;gpg&quot; or &quot;all&quot;.</p>
<p><i>Keychain 2.9.0</i></p>
<p>The &quot;--agents&quot; option is now deprecated. Keychain will always ensure an ssh-agent or equivalent is running, or if &quot;--ssh-spawn-gpg&quot; is used, potentially a gpg-agent for the purpose of storing SSH keys if no running ssh-agent is available. To simply use a gpg-agent if one is already running, falling back to launching ssh-agent if no agent is available, use the &quot;--ssh-allow-gpg&quot; option.</p>
<p>Specifying a GPG key on the command-line will instruct keychain to enable gpg-agent functionality automatically. This eliminates an option that you need to specify (&quot;--agents ssh,gpg&quot;) when invoking keychain, and for many will avoid spawning a GPG agent you may not be using.</p>
<p>Specifying the &quot;--agents&quot; option will now display a warning that it's deprecated, but keychain will not abort.</p>
<p>The &quot;--inherit&quot; option, which took one of four arguments, has been deprecated. Keychain's default behavior remains that of preferring to use an ssh-agent or equivalent referenced by its pidfile, falling back to finding an ssh-agent in its environment. By default, keychain will not use a gpg-agent socket for SSH keys unless at least &quot;--ssh-allow-gpg&quot; is specified. Similarly, the use of any forwarded SSH agent connection is disabled by default and can be enabled via &quot;--ssh-allow-forwarded&quot;. Again, see the full documentation for each option in the &quot;OPTIONS&quot; section.</p>
<p>You can still influence keychain's behavior via the still-present &quot;--noinherit&quot; option which will prevent all detection of existing SSH agents via the environment.</p>
<p>The &quot;--clear&quot; option is still available, but isn't intended to be a &quot;standalone&quot; option, meaning that it is used to perform an initial clearing of cached keys before loading any specified keys when Keychain is run. To perform the sole action of wiping all cached keys, use the &quot;--wipe&quot; action. To remove an individual cached SSH private key or keys, use the &quot;--ssh-rm&quot; <i>keyfile</i> option.</p>
<p>The &quot;--stop&quot; option will now only stop any running ssh-agent processes, and still supports three possible options: &quot;mine&quot;, &quot;others&quot; and &quot;all&quot;. It no longer stops gpg-agent processes, which tend to get auto-respawned by GPG tools, so killing gpg-agent typically doesn't make a lot of sense.</p> <h3>BETTER GNUPG INTEGRATION</h3>
<p>Keychain can now use an existing gpg-agent that has been started in your environment to store ssh keys, rather than spawning its own ssh-agent, by using the &quot;--ssh-allow-gpg&quot; option.</p>
<p>If you would like keychain to spawn gpg-agent instead of ssh-agent, and use it to store SSH keys, specify the &quot;--ssh-spawn-gpg&quot; option.</p>
<p>Without either option, keychain will not use an SSH_AUTH_SOCK that is provided by gpg-agent, and will spawn an official ssh-agent process.</p>
<p>In addition, behind the scenes, keychain now uses the gpg-connect-agent executable to restart the agent, get official PID and socket information, etc.</p>
<p>Please note that while gpg-agent provides full compatibility with ssh-agent, its password prompt is handled by pinentry and its store may encrypt your in-memory keys. For this reason, consider this new feature experimental, and use GitHub issues to report back any anomalies or suggested improvements for gpg-agent integration.</p> <h3>DISPLAY CHANGES</h3>
<p>When keychain uses gpg-agent for either GnuPG or SSH support, then keychain will display the GnuPG socket file in its output, rather than the PID. Since the socket file has the <i>~/.gnupg</i> path in it, this communicates to you that gpg-agent, not ssh-agent, is active. If you see an integer PID, this means that ssh-agent is being used.</p> <h3>STREAMLINED STARTUP</h3>
<p>By default, keychain will always ensure that an ssh-agent should be started. It will only start a gpg-agent if a GPG key is referenced on the command-line.</p>
<p>Modern versions of gpg-agent also support the caching of SSH keys, allowing it to be a drop-in replacement for ssh-agent. With keychain 2.9.0, a new &quot;--ssh-spawn-gpg&quot; option has been added, which when specified will give keychain permission to spawn a gpg-agent in place of ssh-agent.</p> <h3>CODE OPTIMIZATION</h3>
<p>With keychain 2.9.0, there has been significant code cleanup, reducing the size of the script from 1500 lines to about 1100 lines. In addition, the script is now fully compliant with ShellCheck &lt;https://shellcheck.net&gt;, which will be hugely helpful to ensure continued POSIX shell compatibility moving forward.</p> <h2>AGENT DETECTION AND STARTUP ALGORITHM</h2>
<p>This section documents the official algorithm used for detecting and if necessary starting ssh-agent, to facilitate understanding as well as developer maintenance of the codebase.</p> <h3>DEFINITIONS</h3>
<p>There are several important definition related to the algorithm:</p>
<dl> 
<dt>1. The <b>agent</b>, &quot;ssh-agent&quot;, which is a long-running daemon. This can also in some cases be &quot;gpg-agent&quot;, depending on command-line options.</dt> 
 
<dt>2. The <b>inherited agent</b>, which is the agent or forwarded agent that was not started by keychain, but is detected in the environment or by other means.</dt> 
 
<dt>3. The <b>adopted agent</b>, which is an <b>inherited agent</b> whose information has been persisted by being written to the <b>pidfiles</b> (see below).</dt> 
 
<dt>4. The <b>environment variables</b> &quot;SSH_AUTH_SOCK&quot;, which points to the socket file used to communicate with ssh-agent, and optionally &quot;SSH_AGENT_PID&quot;, which indicates its process ID if running locally (although gpg-agent does not define &quot;SSH_AGENT_PID&quot;, even if running locally.)</dt> 
 
<dt>5. The file <i>~/.keychain/${HOSTNAME}-sh</i> and related files, which are collectively referred to as &quot;<b>pidfiles</b>&quot;. Pidfiles are used to persistently store &quot;SSH_AUTH_SOCK&quot; and &quot;SSH_AGENT_PID&quot; environment variables for use by other scripts, as well as by keychain itself, formatted so that they can be &quot;sourced&quot; by shells of various types.</dt> 
 
<dt>6. Relevant <b>command-line options</b> affecting behavior, which include <b>--noinherit</b>, <b>--ssh-allow-gpg</b>, <b>--ssh-spawn-gpg</b>, and <b>--ssh-allow-forwarded</b>.</dt> 

</dl> <h3>ALGORITHM OVERVIEW</h3>
<p>When the keychain script is run, it will first attempt to find a running ssh-agent.</p>
<dl> 
<dt>Phase 1: pidfile: To do this, it will first look for an existing <b>pidfile</b>. If one exists, it will be inspected and used to find a running agent, in alignment with specified <b>command-line options</b>. If this process is successful, a &quot;keychain-spawned&quot; agent is found and this process is complete. Otherwise, we continue to the next step.</dt> 
 
<dt>Phase 2: environment: If keychain's <b>pidfile</b> did not yield a running agent, keychain looks at <b>environment variables</b> defined in the current environment. This step will be skipped if the <b>--noinherit</b> option is specified. If an agent is found that is in alignment with specified <b>command-line options</b>, it is considered &quot;<b>inherited</b>&quot; by keychain, and the process is complete. Otherwise, we continue to the next step.</dt> 
 
<dt>Phase 3: spawn agent: In the absence of finding a keychain-spawned or existing agent that can be adopted, keychain will spawn a new ssh-agent, or a new gpg-agent if <b>--ssh-spawn-gpg</b> is specified and gpg-agent is available.</dt> 
 
<dt>Final Phase: update pidfile: In addition, the <b>pidfile</b>s will be updated to reflect the keychain-spawned or <b>&quot;inherited&quot;</b> agent. An <b>&quot;inherited&quot;</b> agent, once written to the <b>pidfile</b>, is now considered to be <b>&quot;adopted&quot;</b>.</dt> 
 
<dt>Pidfile update exception: If the <b>--ssh-allow-forwarded</b> option was specified, and a forwarded SSH socket was found -- which is identified as a valid SSH socket defined in a &quot;SSH_AUTH_SOCK&quot; variable, which has no associated or valid &quot;SSH_AGENT_PID&quot; also defined in the environment and is also determined to not be the socket of any running gpg-agent -- then this agent will simply be used, <b>but not persisted</b> in any <b>pidfile</b>. This is because this SSH-supplied socket will disappear when the underlying SSH connection terminates, and thus it cannot be relied on to be available persistently.</dt> 

</dl> <h3>THE QUICK SHORT-CIRCUIT</h3>
<p>When the <b>--quick</b> option is specified, a special algorithm will run prior to the main agent-detection algorithm listed above. A pidfile, if it exists, will be evaluated as per Phase 1 of the main algorithm. If a valid running agent is found, it will be queried for valid keys. If at least one valid key is loaded into the agent, the quick start is considered successful, and keychain will skip the regular agent startup algorithm, and will use this found agent.</p> <h3>SUMMARY AND RATIONALE</h3>
<p>The keychain ssh-agent detection and startup algorithm is somewhat sophisticated for a reason. There is an intention behind its behavior.</p>
<p>The algorithm has been specifically designed to prefer an agent spawned by keychain, or previously adopted, if that agent is currently available. This is by design, because other system software could spawn ssh-agent and/or gpg-agent processes, and we want keychain to not coerced into using these new agents which may suddenly appear in the environment unexpectedly when new desktop sessions start and in other circumstances. If keychain is too &quot;suggestible&quot;, it will lose track of the agent which currently holds valid keys, which can result in unnecessary prompting for passphrases, and general confusion.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--absolute</b></dt> 
<dd>This option can be used with the <b>--dir</b> option, if you would like to specify a non-default directory to store pidfiles (defaults to <i>~/.keychain</i>). When this option is used, the script does not automatically append <i>/.keychain</i> to the path, allowing you to use any arbitrary directory name for the storing of pidfiles. Please note that Keychain 2.9.3 adds some extra security checks related to directory and file permissions -- you must have exclusive ownership of any directory that keychain uses to store pidfiles, or keychain will abort.</dd> 
<dt><b>--clear</b></dt> 
<dd>When specified, this option adds an initial step prior to adding any keys to the agents of wiping all existing cached keys/passphrases. This is intended to be used alongside keychain --eval to ensure that only the specified keys are loaded, and that keychain should assume that you are an intruder until proven otherwise and force all interactive logins to specify valid passphrases. This option increases security and still allows your cron jobs to use your ssh keys when you're logged out.</dd> 
<dt><b>--confallhosts</b></dt> 
<dd>In addition to any keys specified on the command-line, this option will tell keychain to scour <i>~/.ssh/config</i> for all private keys referenced in all &quot;IdentityFile&quot; lines, and load all keys for all hosts.</dd> 
<dt><b>--confirm</b></dt> 
<dd>Keys are subject to interactive confirmation by the SSH_ASKPASS program before being used for authentication. See the -c option for <b><a href="/docs/linux/man/1-ssh-add/">ssh-add</a></b>(1).</dd> 
<dt><b>--debug</b></dt> 
<dd>Keychain 2.9.0 introduces the <b>--debug</b> option, which will output additional information related to how Keychain makes its agent-selection process. Specifically, it will output when an <b>SSH_AUTH_SOCK</b> is rejected because it is being supplied by gpg-agent -- and this is not allowed due to no <b>--ssh-allow-gpg</b> option, or when it is rejected because it appears to be from a forwarded SSH connection, and <b>--ssh-allow-forwarded</b> was not supplied.</dd> 
<dt><b>--dir</b> <i>dirname</i></dt> 
<dd>This option allows you to use another directory besides <i>$HOME</i><i>/.keychain</i> for the storing of pidfiles. Please note that Keychain 2.9.3 adds some extra security checks related to directory and file permissions -- you must have exclusive ownership of any directory that keychain uses to store pidfiles, or the script will abort. Also see the <b>--absolute</b> option.</dd> 
<dt><b>--env</b> <i>filename</i></dt> 
<dd>After parsing options, keychain will load additional environment settings from &quot;filename&quot;. By default, if &quot;--env&quot; is not given, then keychain will attempt to load from <i>~/.keychain/[hostname]-env</i> or alternatively <i>~/.keychain/env</i>. The purpose of this file is to override settings such as PATH, in case ssh is stored in a non-standard place.</dd> 
<dt><b>--eval</b></dt> 
<dd>Keychain will print lines to be evaluated in the shell on stdout. It respects the SHELL environment variable to determine if Bourne shell or C shell output is expected.</dd> 
<dt><b>--extended</b></dt> 
<dd>This enables extended command-line key processing with more features, and is a replacement for the old &quot;--confhost&quot; option. When specified, each key specified on the command-line must have a prefix to explicitly categorize it. SSH keys must have a prefix of &quot;sshk:&quot; immediately followed by the path or key name (the part after the &quot;sshk:&quot; is processed just like a SSH key is without the &quot;--extended&quot; option). GPG keys must be in the format &quot;gpgk:&quot; immediately followed by the 8 or 16-character fingerprint. If &quot;host:&lt;hostname&gt;&quot; is specified, then Keychain will extract the SSH configuration for the specified hostname, grab all identityfile options (private keys) specified, and these keys will be included in the set of keys to be loaded by keychain. This allows multiple keys of multiple types, including SSH-keys-by-host, to be specified together, which wasn't possible with &quot;--confhost&quot;.</dd> 
<dt><b>--gpg2</b></dt> 
<dd>This option changes the default gpg calls to use gpg2 instead to support distributions such as Ubuntu which has both gpg and gpg2</dd> 
<dt><b>-h --help</b></dt> 
<dd>Show help that looks remarkably like this man-page. As of 2.6.10, help is sent to stdout so it can be easily piped to a pager.</dd> 
<dt><b>--host</b> <i>name</i></dt> 
<dd>Set alternate hostname for creation of pidfiles</dd> 
<dt><b>--ignore-missing</b></dt> 
<dd>Don't warn if some keys on the command-line can't be found. This is useful for situations where you have a shared .bash_profile, but your keys might not be available on every machine where keychain is run.</dd> 
<dt><b>-l --list</b></dt> 
<dd>List signatures of all active SSH keys, and exit, similar to &quot;ssh-add -l&quot;.</dd> 
<dt><b>-L --list-fp</b></dt> 
<dd>List fingerprints of all active SSH keys, and exit, similar to &quot;ssh-add -L&quot;.</dd> 
<dt><b>--lockwait</b> <i>seconds</i></dt> 
<dd>How long to wait for the lock to become available. Defaults to 5 seconds. Specify a value of zero or more. If the lock cannot be acquired within the specified number of seconds, then this keychain process will forcefully acquire the lock.</dd> 
<dt><b>--noask</b></dt> 
<dd>This option tells keychain do everything it normally does (ensure ssh-agent is running, set up the <i>~/.keychain/[hostname]-{c}sh</i> files) except that it will not prompt you to add any of the keys you specified if they haven't yet been added to ssh-agent.</dd> 
<dt><b>--nocolor</b></dt> 
<dd>Disable color highlighting for non ANSI-compatible terms.</dd> 
<dt><b>--nogui</b></dt> 
<dd>Don't honor SSH_ASKPASS, if it is set. This will cause ssh-add to prompt on the terminal instead of using a graphical program.</dd> 
<dt><b>--noinherit</b></dt> 
<dd>Don't inherit any agent processes, overriding the default behavior of inheriting all non-forwarded ssh-agent and any existing gpg-agent processes. Also see &quot;AGENT DETECTION AND STARTUP ALGORITHM&quot;.</dd> 
<dt><b>--nolock</b></dt> 
<dd>Don't attempt to use a lockfile while manipulating files, pids and keys.</dd> 
<dt><b>--query</b></dt> 
<dd>Keychain will print lines in KEY=value format representing the values which are set by the agents.</dd> 
<dt><b>-Q --quick</b></dt> 
<dd>If an ssh-agent process is running then use it. Don't verify the list of keys, other than making sure it's non-empty. This option avoids locking when possible so that multiple terminals can be opened simultaneously without waiting on each other. See the &quot;THE QUICK SHORT-CIRCUIT&quot; section for more information regarding how this fits into the overall startup algorithm.</dd> 
<dt><b>-q --quiet</b></dt> 
<dd>Only print messages in case of warning, error or required interactivity. As of version 2.6.10, this also suppresses &quot;Identities added&quot; messages for ssh-agent.</dd> 
<dt><b>-k --stop</b> <i>which</i></dt> 
<dd>Kill currently running ssh-agent processes and exit. <p>Note that previous versions of keychain (2.8.5 and earlier) allowed killing of gpg-agent as well. This functionality was removed as ssh-agent and gpg-agent have a bit different design philosophies and you almost always only have at most one gpg-agent running at a time. Use &quot;killall gpg-agent&quot; if you really want to kill gpg-agent. However, since this option also removes pidfiles, it will remove any gpg-agent processes adopted by keychain that were being used to store ssh keys.</p> <p>The following values are valid for &quot;which&quot; which controls which ssh-agents to target:</p> </dd>
</dl> <dl> 
<dt>all</dt> 
<dd>Kill all ssh-agent processes and quit keychain immediately. Prior to keychain-2.5.0, this was the behavior of the bare &quot;--stop&quot; option.</dd> 
<dt>others</dt> 
<dd>Kill agent processes other than the ones keychain is providing. Prior to keychain-2.5.0, keychain would do this automatically. The new behavior requires that you specify it explicitly if you want it.</dd> 
<dt>mine</dt> 
<dd>Kill keychain's agent processes, leaving other agents alone.</dd>
</dl> 
<dl> 
<dt><b>--ssh-agent-socket</b> <i>path</i></dt> 
<dd>Use this option to specify the path to the socket file that you would like ssh-agent to create and use as its official socket. By default, ssh-agent will create its own socket file, typically in /tmp.</dd> 
<dt><b>--ssh-allow-forwarded</b></dt> 
<dd>By default, keychain will not use a forwarded ssh-agent connection, which is a ssh-agent socket created by SSH that has no associated local process. To permit keychain to use a forwarded ssh-agent connection, specify this option. If a SSH-forwarded socket is used, it will not be persisted in the pidfiles, as it is not likely to be available outside of the currently-active SSH session.</dd> 
<dt><b>--ssh-allow-gpg</b></dt> 
<dd>Would you like to have keychain use an already-running gpg-agent to store your SSH keys, rather than spawning a new ssh-agent? This option does just that. When this option is specified, keychain will accept an SSH_AUTH_SOCK environment variable in its environment, even if it was created by gpg-agent. Modern versions of gpg-agent are also able to store SSH keys. By default, keychain has a special check to avoid using a gpg-agent that has set the SSH_AUTH_SOCK environment variable, and will instead spawn its own ssh-agent. With this option enabled, this restriction is turned off. Please note that this option does not actually instruct keychain to <i>spawn</i> a gpg-agent for storing SSH keys if no agent is available -- if you want that, see the <b>--ssh-spawn-gpg</b> option, below. <p>ALSO NOTE: When a gpg-agent is adopted for ssh-agent duties in this way, the <i>~/.keychain/${HOSTNAME}-sh</i> pidfile will be updated to reference the gpg-agent socket, so it will be seamlessly used by future cron jobs needing an ssh-agent, as well as by future invocations of keychain, as long as the <b>--ssh-allow-gpg</b> or <b>--ssh-spawn-gpg</b> (which implies <b>--ssh-allow-gpg</b>) are specified.</p> </dd> 
<dt><b>--ssh-spawn-gpg</b></dt> 
<dd>This is the option to use if you're really on-board with using gpg-agent as a replacement for ssh-agent. Not only will keychain use a running gpg-agent if found as per the <b>--ssh-allow-gpg</b>, but if it needs to spawn a new ssh-agent, it will go ahead and spawn a gpg-agent in its place, and use it instead. Also see notes for the <b>--ssh-allow-gpg</b> option, as this option also implies <b>--ssh-allow-gpg</b>.</dd> 
<dt><b>--ssh-rm -r</b> <i>keys</i></dt> 
<dd>Only perform the single action of removing the specified cached keys from the running ssh-agent, and then exit.</dd> 
<dt><b>--systemd</b></dt> 
<dd>Inject environment variables into the systemd --user session.</dd> 
<dt><b>--timeout</b> <i>minutes</i></dt> 
<dd>Allows a timeout to be set for identities added to ssh-agent. When this option is used with a keychain invocation that starts ssh-agent itself, then keychain uses the appropriate ssh-agent option to set the default timeout for ssh-agent. The --timeout option also gets passed to ssh-add invocations, so any keys added to a running ssh-agent will be individually configured to have the timeout specified, overriding any ssh-agent default. <p>Most users can simply use the timeout setting they desire and get the result they want -- with all identities having the specified timeout, whether added by keychain or not. More advanced users can use one invocation of keychain to set the default timeout, and optionally set different timeouts for keys added by using a subsequent invocation of keychain.</p> </dd> 
<dt><b>-V --version</b></dt> 
<dd>Show version information.</dd> 
<dt><b>--wipe</b> <i>which</i></dt> 
<dd>Only perform the single action of wiping all agent's cached keys. Specify 'ssh', 'gpg' or 'all' for SSH keys, GPG keys and all agents respectively. Also see the &quot;--ssh-rm&quot; action and the &quot;--clear&quot; option.</dd>
</dl> <h2>EXAMPLES</h2>
<p>This snippet should work in most shells to load two ssh keys and one gpg key:</p>

<pre>    eval `keychain --eval id_rsa id_dsa 0123ABCD`
</pre>
<p>For the fish shell, use the following format:</p>

<pre>    if status --is-interactive
        keychain --eval --quiet -Q id_rsa | source
    end
</pre>
<p>If you have trouble with that in csh:</p>

<pre>    setenv SHELL /bin/csh
    eval `keychain --eval id_rsa id_dsa 0123ABCD`
</pre>
<p>This is equivalent for Bourne shells (including bash and zsh) but doesn't use keychain's --eval feature:</p>

<pre>    keychain id_rsa id_dsa 0123ABCD
    [ -z &quot;$HOSTNAME&quot; ] &amp;&amp; HOSTNAME=`uname -n`
    [ -f $HOME/.keychain/$HOSTNAME-sh ] &amp;&amp; \
            . $HOME/.keychain/$HOSTNAME-sh
</pre>
<p>This is equivalent for C shell (including tcsh):</p>

<pre>    keychain id_rsa id_dsa 0123ABCD
    host=`uname -n`
    if (-f $HOME/.keychain/$host-csh) then
            source $HOME/.keychain/$host-csh
    endif
</pre>
<p>Likewise, the following commands can be used in fish:</p>

<pre>    keychain id_rsa id_dsa 0123ABCD
    test -z &quot;$hostname&quot;; and set hostname (uname -n)
    if test -f &quot;$HOME/.keychain/$hostname-fish&quot;
        source $HOME/.keychain/$hostname-fish
    end
</pre>
<p>To load keychain variables from a script (for example from cron) and abort unless id_dsa is available:</p>

<pre>    # Load keychain variables and check for id_dsa
    [ -z &quot;$HOSTNAME&quot; ] &amp;&amp; HOSTNAME=`uname -n`
    . $HOME/.keychain/$HOSTNAME-sh 2&gt;/dev/null
    ssh-add -l 2&gt;/dev/null | grep -q id_dsa || exit 1
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a></b>(1), <b><a href="/docs/linux/man/1-gpg-agent/">gpg-agent</a></b>(1), <b><a href="/docs/linux/man/1-ssh-add/">ssh-add</a></b>(1), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1)</p> <h2>NOTES</h2>
<p>Keychain was created and is currently maintained by Daniel Robbins. To report a bug or request an enhancement, use the issue tracker at &lt;https://github.com/danielrobbins/keychain&gt;.</p>
<p>Keychain includes bash completion support for command-line options, SSH keys, GPG keys, and extended mode prefixes (&quot;sshk:&quot;, &quot;gpgk:&quot;, &quot;host:&quot;). The completion script is included in the source tarball at &quot;completions/keychain.bash&quot;. For installation instructions, see the README file or run &quot;make install-completions&quot;.</p>
<p>The former Funtoo Linux wiki page is preserved only as an historical reference: &lt;https://www.funtoo.org/Funtoo:Keychain&gt;.</p>
