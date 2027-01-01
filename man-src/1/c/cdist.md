---
title: "cdist(1)"
name: "cdist"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdist/"
description: "cdist – Usable Configuration Management"
---

<p>cdist – Usable Configuration Management</p> <h2>SYNOPSIS</h2>
<pre><code>cdist [-h] [-V] {banner,config,install,inventory,preos,shell,info} ...
cdist banner [-h] [-l LOGLEVEL] [-q] [-v]
cdist config [-h] [-l LOGLEVEL] [-q] [-v] [-b] [--colors WHEN]
             [-g CONFIG_FILE] [-4] [-6] [-C CACHE_PATH_PATTERN]
             [-c CONF_DIR] [-i MANIFEST] [-j [JOBS]] [--log-server]
             [-n] [-o OUT_PATH] [-P] [-R [{tar,tgz,tbz2,txz}]]
             [-r REMOTE_OUT_PATH] [--remote-copy REMOTE_COPY]
             [--remote-exec REMOTE_EXEC] [-S] [-I INVENTORY_DIR] [-A]
             [-a] [-f HOSTFILE] [-p [HOST_MAX]] [-s] [-t]
             [host [host ...]]
cdist install [-h] [-l LOGLEVEL] [-q] [-v] [-b] [--colors WHEN]
              [-g CONFIG_FILE] [-4] [-6] [-C CACHE_PATH_PATTERN]
              [-c CONF_DIR] [-i MANIFEST] [-j [JOBS]] [--log-server]
              [-n] [-o OUT_PATH] [-P] [-R [{tar,tgz,tbz2,txz}]]
              [-r REMOTE_OUT_PATH] [--remote-copy REMOTE_COPY]
              [--remote-exec REMOTE_EXEC] [-S] [-I INVENTORY_DIR] [-A]
              [-a] [-f HOSTFILE] [-p [HOST_MAX]] [-s] [-t]
              [host [host ...]]
cdist inventory [-h] {add-host,add-tag,del-host,del-tag,list} ...
cdist inventory add-host [-h] [-l LOGLEVEL] [-q] [-v] [-b] [--colors WHEN]
                         [-g CONFIG_FILE] [-I INVENTORY_DIR] [-f HOSTFILE]
                         [host [host ...]]
cdist inventory add-tag [-h] [-l LOGLEVEL] [-q] [-v] [-b] [--colors WHEN]
                        [-g CONFIG_FILE] [-I INVENTORY_DIR] [-f HOSTFILE]
                        [-T TAGFILE] [-t TAGLIST]
                        [host [host ...]]
cdist inventory del-host [-h] [-l LOGLEVEL] [-q] [-v] [-b] [--colors WHEN]
                         [-g CONFIG_FILE] [-I INVENTORY_DIR] [-a]
                         [-f HOSTFILE]
                         [host [host ...]]
cdist inventory del-tag [-h] [-l LOGLEVEL] [-q] [-v] [-b] [--colors WHEN]
                        [-g CONFIG_FILE] [-I INVENTORY_DIR] [-a]
                        [-f HOSTFILE] [-T TAGFILE] [-t TAGLIST]
                        [host [host ...]]
cdist inventory list [-h] [-l LOGLEVEL] [-q] [-v] [-b] [--colors WHEN]
                     [-g CONFIG_FILE] [-I INVENTORY_DIR] [-a] [-f HOSTFILE]
                     [-H] [-t]
                     [host [host ...]]
cdist preos [-h] [-l LOGLEVEL] [-q] [-v] [-c CONF_DIR] [-g CONFIG_FILE] [-L]
            [preos] ...
cdist preos [preos-options] debian [-h] [-l LOGLEVEL] [-q] [-v] [-b] [-a ARCH] [-B]
                                   [-C] [-c CDIST_PARAMS] [-D DRIVE] [-e REMOTE_EXEC]
                                   [-i MANIFEST] [-k KEYFILE ] [-m MIRROR]
                                   [-P ROOT_PASSWORD] [-p PXE_BOOT_DIR] [-r]
                                   [-S SCRIPT] [-s SUITE] [-y REMOTE_COPY]
                                   target_dir
cdist preos [preos-options] devuan [-h] [-l LOGLEVEL] [-q] [-v] [-b] [-a ARCH] [-B]
                                   [-C] [-c CDIST_PARAMS] [-D DRIVE] [-e REMOTE_EXEC]
                                   [-i MANIFEST] [-k KEYFILE ] [-m MIRROR]
                                   [-P ROOT_PASSWORD] [-p PXE_BOOT_DIR] [-r]
                                   [-S SCRIPT] [-s SUITE] [-y REMOTE_COPY]
                                   target_dir
cdist preos [preos-options] ubuntu [-h] [-l LOGLEVEL] [-q] [-v] [-b] [-a ARCH] [-B]
                                   [-C] [-c CDIST_PARAMS] [-D DRIVE] [-e REMOTE_EXEC]
                                   [-i MANIFEST] [-k KEYFILE ] [-m MIRROR]
                                   [-P ROOT_PASSWORD] [-p PXE_BOOT_DIR] [-r]
                                   [-S SCRIPT] [-s SUITE] [-y REMOTE_COPY]
                                   target_dir
cdist shell [-h] [-l LOGLEVEL] [-q] [-v] [--colors WHEN] [-s SHELL]
cdist info [-h] [-a] [-c CONF_DIR] [-e] [-F] [-f] [-g CONFIG_FILE] [-t]
           [pattern]
cdist scan -I INTERFACE [--m MODE] [--name-mapper PATH_TO_SCRIPT] [--list]
           [-d CONFIG_DELAY] [-t TRIGGER_DELAY]</code></pre><h2>DESCRIPTION</h2>
<p>cdist is the frontend executable to the cdist configuration management. It supports different subcommands as explained below.</p>
<p>It is written in Python so it requires <b><a href="/docs/linux/man/1-python/">python</a></b>(1) to be installed. It requires a minimal Python version 3.5.</p> <h2>GENERAL</h2>
<p>All commands accept the following options:</p> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show the help screen.</dd> 
<dt><b>--colors WHEN</b></dt> 
<dd>Colorize cdist's output. If enabled, cdist will use different colors for different log levels. WHEN recognizes the values 'always', 'never', and 'auto' (the default). <p>If the value is 'auto', colored output is enabled if stdout is a TTY unless the NO_COLOR (&lt;https://no-color.org/&gt;) environment variable is defined.</p> </dd> 
<dt><b>-l LOGLEVEL, --log-level LOGLEVEL</b></dt> 
<dd>Set the specified verbosity level. The levels, in order from the lowest to the highest, are: ERROR (-1), WARNING (0), INFO (1), VERBOSE (2), DEBUG (3), TRACE (4 or higher). If used along with -v then -v increases last set value and -l overwrites last set value.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Quiet mode: disables logging, including WARNING and ERROR.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Increase the verbosity level. Every instance of -v increments the verbosity level by one. Its default value is 0 which includes ERROR and WARNING levels. The levels, in order from the lowest to the highest, are: ERROR (-1), WARNING (0), INFO (1), VERBOSE (2), DEBUG (3), TRACE (4 or higher). If used along with -l then -l overwrites last set value and -v increases last set value.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show version and exit.</dd>
</dl><h2>BANNER</h2>
<p>Displays the cdist banner. Useful for printing cdist posters - a must have for every office.</p> <h2>CONFIG/INSTALL</h2>
<p>Configure/install one or more hosts. Install command is currently in beta.</p> <dl> 
<dt><b>-4, --force-ipv4</b></dt> 
<dd>Force to use IPv4 addresses only. No influence for custom remote commands.</dd> 
<dt><b>-6, --force-ipv6</b></dt> 
<dd>Force to use IPv6 addresses only. No influence for custom remote commands.</dd> 
<dt><b>-A, --all-tagged</b></dt> 
<dd>Use all hosts present in tags db. Currently in beta.</dd> 
<dt><b>-a, --all</b></dt> 
<dd>List hosts that have all specified tags, if -t/--tag is specified.</dd> 
<dt><b>-b, --beta</b></dt> 
<dd>Enable beta functionality.</dd> 
<dt><b>-C CACHE_PATH_PATTERN, --cache-path-pattern CACHE_PATH_PATTERN</b></dt> 
<dd>Specify custom cache path pattern. If it is not set then default hostdir is used. For more info on format see <b>CACHE PATH PATTERN FORMAT</b> below.</dd> 
<dt><b>-c CONF_DIR, --conf-dir CONF_DIR</b></dt> 
<dd>Add a configuration directory. Can be specified multiple times. If configuration directories contain conflicting types, explorers or manifests, then the last one found is used.</dd> 
<dt><b>-f HOSTFILE, --file HOSTFILE</b></dt> 
<dd>Read specified file for a list of additional hosts to operate on or if '-' is given, read stdin (one host per line). For the file format see <b>HOSTFILE FORMAT</b> below.</dd> 
<dt><b>-g CONFIG_FILE, --config-file CONFIG_FILE</b></dt> 
<dd>Use specified custom configuration file.</dd> 
<dt><b>-I INVENTORY_DIR, --inventory INVENTORY_DIR</b></dt> 
<dd>Use specified custom inventory directory. Inventory directory is set up by the following rules: if cdist configuration resolves this value then specified directory is used, if HOME env var is set then ~/.cdit/inventory is used, otherwise distribution inventory directory is used.</dd> 
<dt><b>-i MANIFEST, --initial-manifest MANIFEST</b></dt> 
<dd>Path to a cdist manifest or - to read from stdin.</dd> 
<dt><b>-j [JOBS], --jobs [JOBS]</b></dt> 
<dd>Operate in parallel in specified maximum number of jobs. Global explorers, object prepare and object run are supported. Without argument CPU count is used by default.</dd> 
<dt><b>--log-server</b></dt> 
<dd>Start a log server for sub processes to use. This is mainly useful when running cdist nested from a code- local script. Log server is always implicitly started for 'install' command.</dd> 
<dt><b>-n, --dry-run</b></dt> 
<dd>Do not execute code.</dd> 
<dt><b>-o OUT_PATH, --out-dir OUT_PATH</b></dt> 
<dd>Directory to save cdist output in.</dd> 
<dt><b>-P, --timestamp</b></dt> 
<dd>Timestamp log messages with the current local date and time in the format: YYYYMMDDHHMMSS.us.</dd> 
<dt><b>-p [HOST_MAX], --parallel [HOST_MAX]</b></dt> 
<dd>Operate on multiple hosts in parallel for specified maximum hosts at a time. Without argument CPU count is used by default.</dd> 
<dt><b>-R [{tar,tgz,tbz2,txz}], --use-archiving [{tar,tgz,tbz2,txz}]</b></dt> 
<dd>Operate by using archiving with compression where appropriate. Supported values are: tar - tar archive, tgz - gzip tar archive (the default), tbz2 - bzip2 tar archive and txz - lzma tar archive. Currently in beta.</dd> 
<dt><b>-r REMOTE_OUT_PATH, --remote-out-dir REMOTE_OUT_PATH</b></dt> 
<dd>Directory to save cdist output in on the target host.</dd> 
<dt><b>-S, --disable-saving-output-streams</b></dt> 
<dd>Disable saving output streams.</dd> 
<dt><b>-s, --sequential</b></dt> 
<dd>Operate on multiple hosts sequentially (default).</dd> 
<dt><b>--remote-copy REMOTE_COPY</b></dt> 
<dd>Command to use for remote copy (should behave like scp).</dd> 
<dt><b>--remote-exec REMOTE_EXEC</b></dt> 
<dd>Command to use for remote execution (should behave like ssh).</dd> 
<dt><b>-t, --tag</b></dt> 
<dd>Host is specified by tag, not hostname/address; list all hosts that contain any of specified tags. Currently in beta.</dd>
</dl><h3>HOSTFILE FORMAT</h3>
<p>The HOSTFILE contains one host per line. A comment is started with '#' and continues to the end of the line. Any leading and trailing whitespace on a line is ignored. Empty lines are ignored/skipped.</p>
<p>The Hostfile lines are processed as follows. First, all comments are removed. Then all leading and trailing whitespace characters are stripped. If such a line results in empty line it is ignored/skipped. Otherwise, host string is used.</p> <h3>CACHE PATH PATTERN FORMAT</h3>
<p>Cache path pattern specifies path for a cache directory subdirectory. In the path, '%N' will be substituted by the target host, '%h' will be substituted by the calculated host directory, '%P' will be substituted by the current process id. All format codes that <b>python</b> <b>datetime.strftime()</b> function supports, except '%h', are supported. These date/time directives format cdist config/install start time.</p>
<p>If empty pattern is specified then default calculated host directory is used.</p>
<p>Calculated host directory is a hash of a host cdist operates on.</p>
<p>Resulting path is used to specify cache path subdirectory under which current host cache data are saved.</p> <h2>INVENTORY</h2>
<p>Manage inventory database. Currently in beta with all sub-commands.</p> <h2>INVENTORY ADD-HOST</h2>
<p>Add host(s) to inventory database.</p> <dl> 
<dt><b>host</b></dt> 
<dd>Host(s) to add.</dd> 
<dt><b>-b, --beta</b></dt> 
<dd>Enable beta functionality.</dd> 
<dt><b>-f HOSTFILE, --file HOSTFILE</b></dt> 
<dd>Read additional hosts to add from specified file or from stdin if '-' (each host on separate line). Hostfile format is the same as config hostfile format.</dd> 
<dt><b>-g CONFIG_FILE, --config-file CONFIG_FILE</b></dt> 
<dd>Use specified custom configuration file.</dd> 
<dt><b>-I INVENTORY_DIR, --inventory INVENTORY_DIR</b></dt> 
<dd>Use specified custom inventory directory. Inventory directory is set up by the following rules: if cdist configuration resolves this value then specified directory is used, if HOME env var is set then ~/.cdit/inventory is used, otherwise distribution inventory directory is used.</dd>
</dl><h2>INVENTORY ADD-TAG</h2>
<p>Add tag(s) to inventory database.</p> <dl> 
<dt><b>host</b></dt> 
<dd>List of host(s) for which tags are added.</dd> 
<dt><b>-b, --beta</b></dt> 
<dd>Enable beta functionality.</dd> 
<dt><b>-f HOSTFILE, --file HOSTFILE</b></dt> 
<dd>Read additional hosts to add tags from specified file or from stdin if '-' (each host on separate line). Hostfile format is the same as config hostfile format.</dd> 
<dt><b>-g CONFIG_FILE, --config-file CONFIG_FILE</b></dt> 
<dd>Use specified custom configuration file.</dd> 
<dt><b>-I INVENTORY_DIR, --inventory INVENTORY_DIR</b></dt> 
<dd>Use specified custom inventory directory. Inventory directory is set up by the following rules: if cdist configuration resolves this value then specified directory is used, if HOME env var is set then ~/.cdit/inventory is used, otherwise distribution inventory directory is used.</dd> 
<dt><b>-T TAGFILE, --tag-file TAGFILE</b></dt> 
<dd>Read additional tags to add from specified file or from stdin if '-' (each tag on separate line). Tagfile format is the same as config hostfile format.</dd> 
<dt><b>-t TAGLIST, --taglist TAGLIST</b></dt> 
<dd>Tag list to be added for specified host(s), comma separated values.</dd>
</dl><h2>INVENTORY DEL-HOST</h2>
<p>Delete host(s) from inventory database.</p> <dl> 
<dt><b>host</b></dt> 
<dd>Host(s) to delete.</dd> 
<dt><b>-a, --all</b></dt> 
<dd>Delete all hosts.</dd> 
<dt><b>-b, --beta</b></dt> 
<dd>Enable beta functionality.</dd> 
<dt><b>-f HOSTFILE, --file HOSTFILE</b></dt> 
<dd>Read additional hosts to delete from specified file or from stdin if '-' (each host on separate line). Hostfile format is the same as config hostfile format.</dd> 
<dt><b>-g CONFIG_FILE, --config-file CONFIG_FILE</b></dt> 
<dd>Use specified custom configuration file.</dd> 
<dt><b>-I INVENTORY_DIR, --inventory INVENTORY_DIR</b></dt> 
<dd>Use specified custom inventory directory. Inventory directory is set up by the following rules: if cdist configuration resolves this value then specified directory is used, if HOME env var is set then ~/.cdit/inventory is used, otherwise distribution inventory directory is used.</dd>
</dl><h2>INVENTORY DEL-TAG</h2>
<p>Delete tag(s) from inventory database.</p> <dl> 
<dt><b>host</b></dt> 
<dd>List of host(s) for which tags are deleted.</dd> 
<dt><b>-a, --all</b></dt> 
<dd>Delete all tags for specified host(s).</dd> 
<dt><b>-b, --beta</b></dt> 
<dd>Enable beta functionality.</dd> 
<dt><b>-f HOSTFILE, --file HOSTFILE</b></dt> 
<dd>Read additional hosts to delete tags for from specified file or from stdin if '-' (each host on separate line). Hostfile format is the same as config hostfile format.</dd> 
<dt><b>-g CONFIG_FILE, --config-file CONFIG_FILE</b></dt> 
<dd>Use specified custom configuration file.</dd> 
<dt><b>-I INVENTORY_DIR, --inventory INVENTORY_DIR</b></dt> 
<dd>Use specified custom inventory directory. Inventory directory is set up by the following rules: if cdist configuration resolves this value then specified directory is used, if HOME env var is set then ~/.cdit/inventory is used, otherwise distribution inventory directory is used.</dd> 
<dt><b>-T TAGFILE, --tag-file TAGFILE</b></dt> 
<dd>Read additional tags from specified file or from stdin if '-' (each tag on separate line). Tagfile format is the same as config hostfile format.</dd> 
<dt><b>-t TAGLIST, --taglist TAGLIST</b></dt> 
<dd>Tag list to be deleted for specified host(s), comma separated values.</dd>
</dl><h2>INVENTORY LIST</h2>
<p>List inventory database.</p> <dl> 
<dt><b>host</b></dt> 
<dd>Host(s) to list.</dd> 
<dt><b>-a, --all</b></dt> 
<dd>List hosts that have all specified tags, if -t/--tag is specified.</dd> 
<dt><b>-b, --beta</b></dt> 
<dd>Enable beta functionality.</dd> 
<dt><b>-f HOSTFILE, --file HOSTFILE</b></dt> 
<dd>Read additional hosts to list from specified file or from stdin if '-' (each host on separate line). If no host or host file is specified then, by default, list all. Hostfile format is the same as config hostfile format.</dd> 
<dt><b>-g CONFIG_FILE, --config-file CONFIG_FILE</b></dt> 
<dd>Use specified custom configuration file.</dd> 
<dt><b>-H, --host-only</b></dt> 
<dd>Suppress tags listing.</dd> 
<dt><b>-I INVENTORY_DIR, --inventory INVENTORY_DIR</b></dt> 
<dd>Use specified custom inventory directory. Inventory directory is set up by the following rules: if cdist configuration resolves this value then specified directory is used, if HOME env var is set then ~/.cdit/inventory is used, otherwise distribution inventory directory is used.</dd> 
<dt><b>-t, --tag</b></dt> 
<dd>Host is specified by tag, not hostname/address; list all hosts that contain any of specified tags.</dd>
</dl><h2>PREOS</h2>
<p>Create PreOS.</p> <dl> 
<dt><b>-c CONF_DIR, --conf-dir CONF_DIR</b></dt> 
<dd>Add configuration directory (one that contains &quot;preos&quot; subdirectory).</dd> 
<dt><b>-g CONFIG_FILE, --config-file CONFIG_FILE</b></dt> 
<dd>Use specified custom configuration file.</dd> 
<dt><b>-L, --list-preoses</b></dt> 
<dd>List available PreOS-es.</dd>
</dl><p>Currently, the following PreOS-es are supported:</p> <ul> <li>debian</li> <li>ubuntu</li> <li>devuan</li>
</ul><h2>PREOS DEBIAN/DEVUAN</h2> <dl> 
<dt><b>target_dir</b></dt> 
<dd>target directory where PreOS will be bootstrapped</dd> 
<dt><b>-a ARCH, --arch ARCH</b></dt> 
<dd>target debootstrap architecture, by default 'amd64'</dd> 
<dt><b>-B, --bootstrap</b></dt> 
<dd>do bootstrap step</dd> 
<dt><b>-b, --beta</b></dt> 
<dd>Enable beta functionality.</dd> 
<dt><b>-C, --configure</b></dt> 
<dd>do configure step</dd> 
<dt><b>-c CDIST_PARAMS, --cdist-params CDIST_PARAMS</b></dt> 
<dd>parameters that will be passed to cdist config, by default '-v' is used</dd> 
<dt><b>-D DRIVE, --drive-boot DRIVE</b></dt> 
<dd>create bootable PreOS on specified drive</dd> 
<dt><b>-e REMOTE_EXEC, --remote-exec REMOTE_EXEC</b></dt> 
<dd>remote exec that cdist config will use, by default internal script is used</dd> 
<dt><b>-i MANIFEST, --init-manifest MANIFEST</b></dt> 
<dd>init manifest that cdist config will use, by default internal init manifest is used</dd> 
<dt><b>-k KEYFILE, --keyfile KEYFILE</b></dt> 
<dd>ssh key files that will be added to cdist config; '<b>__ssh_authorized_keys root ...</b>' type is appended to initial manifest</dd> 
<dt><b>-m MIRROR, --mirror MIRROR</b></dt> 
<dd>use specified mirror for debootstrap</dd> 
<dt><b>-P ROOT_PASSWORD, --root-password ROOT_PASSWORD</b></dt> 
<dd>Set specified password for root, generated by default</dd> 
<dt><b>-p PXE_BOOT_DIR, --pxe-boot-dir PXE_BOOT_DIR</b></dt> 
<dd>PXE boot directory</dd> 
<dt><b>-r, --rm-bootstrap-dir</b></dt> 
<dd>remove target directory after finishing</dd> 
<dt><b>-S SCRIPT, --script SCRIPT</b></dt> 
<dd>use specified script for debootstrap</dd> 
<dt><b>-s SUITE, --suite SUITE</b></dt> 
<dd>suite used for debootstrap, by default 'stable'</dd> 
<dt><b>-y REMOTE_COPY, --remote-copy REMOTE_COPY</b></dt> 
<dd>remote copy that cdist config will use, by default internal script is used</dd>
</dl><h2>PREOS UBUNTU</h2> <dl> 
<dt><b>target_dir</b></dt> 
<dd>target directory where PreOS will be bootstrapped</dd> 
<dt><b>-a ARCH, --arch ARCH</b></dt> 
<dd>target debootstrap architecture, by default 'amd64'</dd> 
<dt><b>-B, --bootstrap</b></dt> 
<dd>do bootstrap step</dd> 
<dt><b>-b, --beta</b></dt> 
<dd>Enable beta functionality.</dd> 
<dt><b>-C, --configure</b></dt> 
<dd>do configure step</dd> 
<dt><b>-c CDIST_PARAMS, --cdist-params CDIST_PARAMS</b></dt> 
<dd>parameters that will be passed to cdist config, by default '-v' is used</dd> 
<dt><b>-D DRIVE, --drive-boot DRIVE</b></dt> 
<dd>create bootable PreOS on specified drive</dd> 
<dt><b>-e REMOTE_EXEC, --remote-exec REMOTE_EXEC</b></dt> 
<dd>remote exec that cdist config will use, by default internal script is used</dd> 
<dt><b>-i MANIFEST, --init-manifest MANIFEST</b></dt> 
<dd>init manifest that cdist config will use, by default internal init manifest is used</dd> 
<dt><b>-k KEYFILE, --keyfile KEYFILE</b></dt> 
<dd>ssh key files that will be added to cdist config; '<b>__ssh_authorized_keys root ...</b>' type is appended to initial manifest</dd> 
<dt><b>-m MIRROR, --mirror MIRROR</b></dt> 
<dd>use specified mirror for debootstrap</dd> 
<dt><b>-P ROOT_PASSWORD, --root-password ROOT_PASSWORD</b></dt> 
<dd>Set specified password for root, generated by default</dd> 
<dt><b>-p PXE_BOOT_DIR, --pxe-boot-dir PXE_BOOT_DIR</b></dt> 
<dd>PXE boot directory</dd> 
<dt><b>-r, --rm-bootstrap-dir</b></dt> 
<dd>remove target directory after finishing</dd> 
<dt><b>-S SCRIPT, --script SCRIPT</b></dt> 
<dd>use specified script for debootstrap</dd> 
<dt><b>-s SUITE, --suite SUITE</b></dt> 
<dd>suite used for debootstrap, by default 'xenial'</dd> 
<dt><b>-y REMOTE_COPY, --remote-copy REMOTE_COPY</b></dt> 
<dd>remote copy that cdist config will use, by default internal script is used</dd>
</dl><h2>SHELL</h2>
<p>This command allows you to spawn a shell that enables access to the types as commands. It can be thought as an &quot;interactive manifest&quot; environment. See below for example usage. Its primary use is for debugging type parameters.</p> <dl> 
<dt><b>-s SHELL, --shell SHELL</b></dt> 
<dd>Select shell to use, defaults to current shell. Used shell should be POSIX compatible shell.</dd>
</dl><h2>INFO</h2>
<p>Display information for cdist (global explorers, types).</p> <dl> 
<dt><b>pattern</b></dt> 
<dd>Glob pattern. If it contains special characters('?', '*', '[') then it is used as specified, otherwise it is translated to <i>*pattern*</i>.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show help message and exit.</dd> 
<dt><b>-a, --all</b></dt> 
<dd>Display all info. This is the default.</dd> 
<dt><b>-c CONF_DIR, --conf-dir CONF_DIR</b></dt> 
<dd>Add configuration directory (can be repeated).</dd> 
<dt><b>-e, --global-explorers</b></dt> 
<dd>Display info for global explorers.</dd> 
<dt><b>-F, --fixed-string</b></dt> 
<dd>Interpret pattern as a fixed string.</dd> 
<dt><b>-f, --full</b></dt> 
<dd>Display full details.</dd> 
<dt><b>-g CONFIG_FILE, --config-file CONFIG_FILE</b></dt> 
<dd>Use specified custom configuration file.</dd> 
<dt><b>-t, --types</b></dt> 
<dd>Display info for types.</dd>
</dl><h2>SCAN</h2>
<p>Runs cdist as a daemon that discover/watch on hosts and reconfigure them periodically.</p> <dl> 
<dt><b>-I INTERFACE, --interfaces INTERFACE</b></dt> 
<dd>Interface to listen on. Can be specified multiple times.</dd> 
<dt><b>-m MODE, --mode MODE</b></dt> 
<dd>Scanner components to enable. Can be specified multiple time to enable more than one component. Supported modes are: scan, trigger and config. Defaults to tiggger and scan.</dd> 
<dt><b>--name-mapper PATH_TO_SCRIPT</b></dt> 
<dd>Path to script used to resolve a remote host name from an IPv6 address.</dd> 
<dt><b>--list</b></dt> 
<dd>List known hosts and exit.</dd> 
<dt><b>-d CONFIG_DELAY, --config-delay CONFIG_DELAY</b></dt> 
<dd>How long (seconds) to wait before reconfiguring after last try (config mode only).</dd> 
<dt><b>-t TRIGGER_DELAY, --tigger-delay TRIGGER_DELAY</b></dt> 
<dd>How long (seconds) to wait between ICMPv6 echo requests (trigger mode only).</dd>
</dl><h2>CONFIGURATION</h2>
<p>cdist obtains configuration data from the following sources in the following order (from higher to lower precedence):</p> <dl> 
<dt>1.</dt> 
<dd>command-line options</dd> 
<dt>2.</dt> 
<dd>configuration file specified at command-line</dd> 
<dt>3.</dt> 
<dd>configuration file specified in CDIST_CONFIG_FILE environment variable</dd> 
<dt>4.</dt> 
<dd>environment variables</dd> 
<dt>5.</dt> 
<dd>user's configuration file (first one found of ~/.cdist.cfg, $XDG_CONFIG_HOME/cdist/cdist.cfg, in specified order)</dd> 
<dt>6.</dt> 
<dd>system-wide configuration file (/etc/cdist.cfg).</dd>
</dl>
<h3>CONFIGURATION FILE FORMAT</h3>
<p>cdist configuration file is in the INI file format. Currently it supports only [GLOBAL] section. The possible keywords and their meanings are as follows:</p> <dl> 
<dt><b>archiving</b></dt> 
<dd>Use specified archiving. Valid values include: 'none', 'tar', 'tgz', 'tbz2' and 'txz'.</dd> 
<dt><b>beta</b></dt> 
<dd>Enable beta functionality. It recognizes boolean values from 'yes'/'no', 'on'/'off', 'true'/'false' and '1'/'0'.</dd> 
<dt><b>cache_path_pattern</b></dt> 
<dd>Specify cache path pattern.</dd> 
<dt><b>colored_output</b></dt> 
<dd>Colorize cdist's output. cf. the <b>--colors</b> option.</dd> 
<dt><b>conf_dir</b></dt> 
<dd>List of configuration directories separated with the character conventionally used by the operating system to separate search path components (as in PATH), such as ':' for POSIX or ';' for Windows. If also specified at command line then values from command line are appended to this value.</dd> 
<dt><b>init_manifest</b></dt> 
<dd>Specify default initial manifest.</dd> 
<dt><b>inventory_dir</b></dt> 
<dd>Specify inventory directory.</dd> 
<dt><b>jobs</b></dt> 
<dd>Specify number of jobs for parallel processing. If -1 then the default, number of CPU's in the system is used. If 0 then parallel processing in jobs is disabled. If set to positive number then specified maximum number of processes will be used.</dd> 
<dt><b>local_shell</b></dt> 
<dd>Shell command used for local execution.</dd> 
<dt><b>out_path</b></dt> 
<dd>Directory to save cdist output in.</dd> 
<dt><b>parallel</b></dt> 
<dd>Process hosts in parallel. If -1 then the default, number of CPU's in the system is used. If 0 then parallel processing of hosts is disabled. If set to positive number then specified maximum number of processes will be used.</dd> 
<dt><b>remote_copy</b></dt> 
<dd>Command to use for remote copy (should behave like scp).</dd> 
<dt><b>remote_exec</b></dt> 
<dd>Command to use for remote execution (should behave like ssh).</dd> 
<dt><b>remote_out_path</b></dt> 
<dd>Directory to save cdist output in on the target host.</dd> 
<dt><b>remote_shell</b></dt> 
<dd>Shell command at remote host used for remote execution.</dd> 
<dt><b>save_output_streams</b></dt> 
<dd>Enable/disable saving output streams (enabled by default). It recognizes boolean values from 'yes'/'no', 'on'/'off', 'true'/'false' and '1'/'0'.</dd> 
<dt><b>timestamp</b></dt> 
<dd>Timestamp log messages with the current local date and time in the format: YYYYMMDDHHMMSS.us.</dd> 
<dt><b>verbosity</b></dt> 
<dd>Set verbosity level. Valid values are: 'ERROR', 'WARNING', 'INFO', 'VERBOSE', 'DEBUG', 'TRACE' and 'OFF'.</dd>
</dl><h2>FILES</h2> <dl> 
<dt><b>~/.cdist</b></dt> 
<dd>Your personal cdist config directory. If exists it will be automatically used.</dd> 
<dt><b>~/.cdist/cache</b></dt> 
<dd>Local cache directory.</dd> 
<dt><b>~/.cdist/inventory</b></dt> 
<dd>The home inventory directory. If ~/.cdist exists it will be used as default inventory directory.</dd> 
<dt><b>~/.cdist/preos</b></dt> 
<dd>PreOS plugins directory, if existing.</dd> 
<dt><b>cdist/conf</b></dt> 
<dd>The distribution configuration directory. It contains official types and explorers. This path is relative to cdist installation directory.</dd> 
<dt><b>cdist/inventory</b></dt> 
<dd>The distribution inventory directory. This path is relative to cdist installation directory.</dd> 
<dt><b>cdist/preos</b></dt> 
<dd>The distribution PreOS plugins directory.</dd> 
<dt><b>/etc/cdist.cfg</b></dt> 
<dd>Global cdist configuration file, if exists.</dd> 
<dt><b>~/.cdist.cfg or $XDG_CONFIG_HOME/cdist/cdist.cfg</b></dt> 
<dd>Local cdist configuration file, if exists.</dd>
</dl><h2>NOTES</h2>
<p>cdist detects if host is specified by IPv6 address. If so then remote_copy command is executed with host address enclosed in square brackets (see <b><a href="/docs/linux/man/1-scp/">scp</a></b>(1)).</p> <h2>EXAMPLES</h2> 
<pre># Configure ikq05.ethz.ch with debug enabled
% cdist config -vvv ikq05.ethz.ch
# Configure hosts in parallel and use a different configuration directory
% cdist config -c ~/p/cdist-nutzung \
    -p ikq02.ethz.ch ikq03.ethz.ch ikq04.ethz.ch
# Use custom remote exec / copy commands
% cdist config --remote-exec /path/to/my/remote/exec \
    --remote-copy /path/to/my/remote/copy \
    -p ikq02.ethz.ch ikq03.ethz.ch ikq04.ethz.ch
# Configure hosts read from file loadbalancers
% cdist config -f loadbalancers
# Configure hosts read from file web.hosts using 16 parallel jobs
% cdist config -j 16 -f web.hosts
# Display banner
cdist banner
# Show help
% cdist --help
# Show Version
% cdist --version
# Enter a shell that has access to emulated types
% cdist shell
% __git
usage: __git --source SOURCE [--state STATE] [--branch BRANCH]
             [--group GROUP] [--owner OWNER] [--mode MODE] object_id
# Install ikq05.ethz.ch with debug enabled
% cdist install -vvv ikq05.ethz.ch
# List inventory content
% cdist inventory list -b
# List inventory for specified host localhost
% cdist inventory list -b localhost
# List inventory for specified tag loadbalancer
% cdist inventory list -b -t loadbalancer
# Add hosts to inventory
% cdist inventory add-host -b web1 web2 web3
# Delete hosts from file old-hosts from inventory
% cdist inventory del-host -b -f old-hosts
# Add tags to specified hosts
% cdist inventory add-tag -b -t europe,croatia,web,static web1 web2
# Add tag to all hosts in inventory
% cdist inventory add-tag -b -t vm
# Delete all tags from specified host
% cdist inventory del-tag -b -a localhost
# Delete tags read from stdin from hosts specified by file hosts
% cdist inventory del-tag -b -T - -f hosts
# Configure hosts from inventory with any of specified tags
% cdist config -b -t web dynamic
# Configure hosts from inventory with all specified tags
% cdist config -b -t -a web dynamic
# Configure all hosts from inventory db
$ cdist config -b -A
# Create default debian PreOS in debug mode
$ cdist preos debian /preos/preos-debian -vvvv -C \
    -k ~/.ssh/id_rsa.pub -p /preos/pxe-debian
# Create ubuntu PreOS
$ cdist preos ubuntu /preos/preos-ubuntu -C \
    -k ~/.ssh/id_rsa.pub -p /preos/pxe-ubuntu
# Create ubuntu PreOS on drive /dev/sdb
# and set root password to 'password'.
$ cdist preos ubuntu /mnt -B -C \
    -k ~/.ssh/id_rsa.pub -D /dev/sdb \
    -P password
</pre>
<h2>ENVIRONMENT</h2> <dl> 
<dt><b>TMPDIR, TEMP, TMP</b></dt> 
<dd>Setup the base directory for the temporary directory. See &lt;http://docs.python.org/py3k/library/tempfile.html&gt; for more information. This is rather useful, if the standard directory used does not allow executables.</dd> 
<dt><b>CDIST_PATH</b></dt> 
<dd>Colon delimited list of config directories.</dd> 
<dt><b>CDIST_LOCAL_SHELL</b></dt> 
<dd>Selects shell for local script execution, defaults to /bin/sh.</dd> 
<dt><b>CDIST_REMOTE_SHELL</b></dt> 
<dd>Selects shell for remote script execution, defaults to /bin/sh.</dd> 
<dt><b>CDIST_OVERRIDE</b></dt> 
<dd>Allow overwriting type parameters.</dd> 
<dt><b>CDIST_ORDER_DEPENDENCY</b></dt> 
<dd>Create dependencies based on the execution order. Note that in version 6.2.0 semantic of this processing mode is finally fixed and well defined.</dd> 
<dt><b>CDIST_REMOTE_EXEC</b></dt> 
<dd>Use this command for remote execution (should behave like ssh).</dd> 
<dt><b>CDIST_REMOTE_COPY</b></dt> 
<dd>Use this command for remote copy (should behave like scp).</dd> 
<dt><b>CDIST_INVENTORY_DIR</b></dt> 
<dd>Use this directory as inventory directory.</dd> 
<dt><b>CDIST_BETA</b></dt> 
<dd>Enable beta functionality.</dd> 
<dt><b>CDIST_CACHE_PATH_PATTERN</b></dt> 
<dd>Custom cache path pattern.</dd> 
<dt><b>CDIST_COLORED_OUTPUT</b></dt> 
<dd>Colorize cdist's output. cf. the <b>--colors</b> option.</dd> 
<dt><b>CDIST_CONFIG_FILE</b></dt> 
<dd>Custom configuration file.</dd>
</dl><h2>EXIT STATUS</h2>
<p>The following exit values shall be returned:</p>
<p>0 Successful completion.</p>
<p>1 One or more host configurations failed.</p> <h2>AUTHORS</h2>
<p>Originally written by Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt; and Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;.</p> <h2>CAVEATS</h2>
<p>When operating in parallel, either by operating in parallel for each host (-p/--parallel) or by parallel jobs within a host (-j/--jobs), and depending on target SSH server and its configuration you may encounter connection drops. This is controlled with sshd <b>MaxStartups</b> configuration options. You may also encounter session open refusal. This happens with ssh multiplexing when you reach maximum number of open sessions permitted per network connection. In this case ssh will disable multiplexing. This limit is controlled with sshd <b>MaxSessions</b> configuration options. For more details refer to <b><a href="/docs/linux/man/5-sshd_config/">sshd_config</a></b>(5).</p>
<p>When requirements for the same object are defined in different manifests (see example below), for example, in init manifest and in some other type manifest and those requirements differ then dependency resolver cannot detect dependencies correctly. This happens because cdist cannot prepare all objects first and run all objects afterwards. Some object can depend on the result of type explorer(s) and explorers are executed during object run. cdist will detect such case and display a warning message. An example of such a case:</p> 
<pre>init manifest:
    __a a
    require=&quot;__e/e&quot; __b b
    require=&quot;__f/f&quot; __c c
    __e e
    __f f
    require=&quot;__c/c&quot; __d d
    __g g
    __h h
type __g manifest:
    require=&quot;__c/c __d/d&quot; __a a
Warning message:
    WARNING: cdisttesthost: Object __a/a already exists with requirements:
    /usr/home/darko/ungleich/cdist/cdist/test/config/fixtures/manifest/init-deps-resolver /tmp/tmp.cdist.test.ozagkg54/local/759547ff4356de6e3d9e08522b0d0807/data/conf/type/__g/manifest: set()
    /tmp/tmp.cdist.test.ozagkg54/local/759547ff4356de6e3d9e08522b0d0807/data/conf/type/__g/manifest: {'__c/c', '__d/d'}
    Dependency resolver could not handle dependencies as expected.
</pre>
<h2>COPYING</h2>
<p>Copyright (C) 2011-2020 Nico Schottelius. Free use of this software is granted under the terms of the GNU General Public License v3 or later (GPLv3+).</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
