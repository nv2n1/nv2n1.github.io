---
title: "gocryptfs(1)"
name: "gocryptfs"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gocryptfs/"
description: "gocryptfs – create or mount an encrypted filesystem"
---

<p>gocryptfs – create or mount an encrypted filesystem</p> <h2>SYNOPSIS</h2>
<h3>Initialize new encrypted filesystem</h3><p>gocryptfs -init [OPTIONS] CIPHERDIR</p><h3>Mount</h3><p>gocryptfs [OPTIONS] CIPHERDIR MOUNTPOINT [-o COMMA-SEPARATED-OPTIONS]</p><h3>Unmount</h3><p>fusermount -u MOUNTPOINT</p><h3>Change password</h3><p>gocryptfs -passwd [OPTIONS] CIPHERDIR</p><h3>Check consistency</h3><p>gocryptfs -fsck [OPTIONS] CIPHERDIR</p><h3>Show filesystem information</h3><p>gocryptfs -info [OPTIONS] CIPHERDIR</p><h2>DESCRIPTION</h2>
<p>gocryptfs is an encrypted overlay filesystem written in Go. Encrypted files are stored in CIPHERDIR, and a plain-text view can be presented by mounting the filesystem at MOUNTPOINT.</p>
<p>gocryptfs was inspired by <a href="/docs/linux/man/1-encfs/">encfs</a>(1) and strives to fix its security issues while providing good performance.</p> <h2>ACTION FLAGS</h2>
<p>Unless one of the following <i>action flags</i> is passed, the default action is to mount a filesystem (see SYNOPSIS).</p> <h3>-fsck</h3>
<p>Check CIPHERDIR for consistency. If corruption is found, the exit code is 26.</p> <h3>-h, -help</h3>
<p>Print a short help text that shows the more-often used options.</p> <h3>-hh</h3>
<p>Long help text, shows all available options.</p> <h3>-info</h3>
<p>Pretty-print the contents of the config file in CIPHERDIR for human consumption, stripping out sensitive data.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>$ gocryptfs -info my_cipherdir
Creator:      gocryptfs v2.0-beta2
FeatureFlags: GCMIV128 HKDF DirIV EMENames LongNames Raw64
EncryptedKey: 64B
ScryptObject: Salt=32B N=65536 R=8 P=1 KeyLen=32
    </pre> </dd>
</dl> <h3>-init</h3>
<p>Initialize encrypted directory.</p> <h3>-passwd</h3>
<p>Change the password. Will ask for the old password, check if it is correct, and ask for a new one.</p>
<p>This can be used together with -masterkey if you forgot the password but know the master key. Note that without the old password, gocryptfs cannot tell if the master key is correct and will overwrite the old one without mercy. It will, however, create a backup copy of the old config file as gocryptfs.conf.bak. Delete it after you have verified that you can access your files with the new password.</p> <h3>-speed</h3>
<p>Run crypto speed test. Benchmark Go’s built-in GCM against OpenSSL (if available). The library that will be selected on “-openssl=auto” (the default) is marked as such.</p> <h3>-version</h3>
<p>Print version and exit. The output contains three fields separated by “;”. Example: “gocryptfs v1.1.1-5-g75b776c; go-fuse 6b801d3; 2016-11-01 go1.7.3”. Field 1 is the gocryptfs version, field 2 is the version of the go-fuse library, field 3 is the compile date and the Go version that was used.</p> <h2>INIT OPTIONS</h2>
<p>Available options for -init are listed below. Usually, you don’t need any. Defaults are fine.</p> <h3>-aessiv</h3>
<p>Use the AES-SIV encryption mode. This is slower than AES-GCM but is secure with deterministic nonces as used in “-reverse” mode.</p>
<p>Run gocryptfs -speed to find out if and how much slower.</p> <h3>-deterministic-names</h3>
<p>Disable file name randomisation and creation of gocryptfs.diriv files. This can prevent sync conflicts when synchronising files, but leaks information about identical file names across directories (“Identical names leak” in https://nuetzlich.net/gocryptfs/comparison/#file-names ).</p>
<p>The resulting gocryptfs.conf has “DirIV” missing from “FeatureFlags”.</p> <h3>-devrandom</h3>
<p>Obsolete and ignored on gocryptfs v2.2 and later.</p>
<p>See https://github.com/rfjakob/gocryptfs/commit/f3c777d5eaa682d878c638192311e52f9c204294 and https://github.com/rfjakob/gocryptfs/issues/596 for background info.</p> <h3>-hkdf</h3>
<p>Use HKDF to derive separate keys for content and name encryption from the master key. Default true.</p> <h3>-longnamemax</h3>
<dl> 
 
<dd> <pre>integer value, allowed range 62...255
    </pre> </dd>
</dl>
<p>Hash file names that (in encrypted form) exceed this length. The default is 255, which aligns with the usual name length limit on Linux and provides best performance.</p>
<p>However, online storage may impose lower limits on file name and/or path length. In this case, setting -longnamemax to a lower value can be helpful.</p>
<p>The lower the value, the more extra .name files must be created, which slows down directory listings.</p>
<p>Values below 62 are not allowed as then the hashed name would be longer than the original name.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>-longnamemax 100
    </pre> </dd>
</dl> <h3>-plaintextnames</h3>
<p>Do not encrypt file names and symlink targets.</p> <h3>-raw64</h3>
<p>Use unpadded base64 encoding for file names. This gets rid of the trailing “\=\=”. A filesystem created with this option can only be mounted using gocryptfs v1.2 and higher. Default true.</p> <h3>-reverse</h3>
<p>Reverse mode shows a read-only encrypted view of a plaintext directory. Implies -aessiv.</p>
<p>If you want to mount the encrypted view using -masterkey, you <i>must</i> specify -aessiv.</p> <h3>-xchacha</h3>
<p>Use XChaCha20-Poly1305 file content encryption. This should be much faster than AES-GCM on CPUs that lack AES acceleration.</p>
<p>Run gocryptfs -speed to find out if and how much faster.</p> <h2>MOUNT OPTIONS</h2>
<p>Available options for mounting are listed below. Usually, you don’t need any. Defaults are fine.</p> <h3>-acl</h3>
<p>Enable ACL enforcement. When you want to use ACLs, you must enable this option.</p> <h3>-allow_other</h3>
<p>By default, the Linux kernel prevents any other user (even root) to access a mounted FUSE filesystem. Settings this option allows access for other users, subject to file permission checking. Only works if user_allow_other is set in /etc/fuse.conf. This option is equivalent to “allow_other” plus “default_permissions” described in fuse(8).</p> <h3>-badname string</h3>
<p>When gocryptfs encounters a “bad” file name (cannot be decrypted or decrypts to garbage), a warning is logged and the file is hidden from the plaintext view.</p>
<p>With the -badname option, you can select “bad” file names that should still be shown in the plaintext view instead of hiding them. Bad files will get GOCRYPTFS_BAD_NAME appended to their name.</p>
<p>Glob pattern. Can be passed multiple times for multiple patterns.</p>
<p>Examples:</p>
<p>Dropbox sync conflicts:</p>
<dl> 
 
<dd> <pre>-badname '*conflicted copy*'
    </pre> </dd>
</dl>
<p>Syncthing sync conflicts:</p>
<dl> 
 
<dd> <pre>-badname '*.sync-conflict*'
    </pre> </dd>
</dl>
<p>Show all invalid filenames:</p>
<dl> 
 
<dd> <pre>-badname '*'
    </pre> </dd>
</dl> <h3>-context string</h3>
<p>Set the SELinux context. See <a href="/docs/linux/man/8-mount/">mount</a>(8) for details.</p>
<p>This option was added for compatibility with xfstests which sets this option via -o context=&quot;system_u:object_r:root_t:s0&quot;.</p>
<p>Only works when mounting as root, otherwise you get this error from fusermount3:</p>
<dl> 
 
<dd> <pre>fusermount3: unknown option 'context=&quot;system_u:object_r:root_t:s0&quot;'
    </pre> </dd>
</dl> <h3>-ctlsock string</h3>
<p>Create a control socket at the specified location. The socket can be used to decrypt and encrypt paths inside the filesystem. When using this option, make sure that the directory you place the socket in is not world-accessible. For example, /run/user/UID/my.socket would be suitable.</p> <h3>-dev, -nodev</h3>
<p>Enable (-dev) or disable (-nodev) device files in a gocryptfs mount (default: -nodev). If both are specified, -nodev takes precedence. You need root permissions to use -dev.</p> <h3>-e PATH, -exclude PATH</h3>
<p>Only for reverse mode: exclude relative plaintext path from the encrypted view, matching only from root of mounted filesystem. Can be passed multiple times.</p>
<p>Example that excludes the directories “Music” and “Movies” from the root directory:</p>
<dl> 
 
<dd> <pre>gocryptfs -reverse -exclude Music -exclude Movies /home/user /mnt/user.encrypted
    </pre> </dd>
</dl>
<p>See also -exclude-wildcard, -exclude-from and the EXCLUDING FILES section.</p> <h3>-ew GITIGNORE-PATTERN, -exclude-wildcard GITIGNORE-PATTERN</h3>
<p>Only for reverse mode: exclude paths from the encrypted view in <a href="/docs/linux/man/5-gitignore/">gitignore</a>(5) syntax, wildcards supported. Pass multiple times for multiple patterns.</p>
<p>Example to exclude all .mp3 files in any directory:</p>
<dl> 
 
<dd> <pre>gocryptfs -reverse -exclude-wildcard '*.mp3' /home/user /mnt/user.encrypted
    </pre> </dd>
</dl>
<p>Example to to exclude everything but the directory `important' in the root dir:</p>
<dl> 
 
<dd> <pre>gocryptfs -reverse -exclude-wildcard '*' -exclude-wildcard '!/important' /home/user /mnt/user.encrypted
    </pre> </dd>
</dl>
<p>See also -exclude-from and the EXCLUDING FILES section.</p> <h3>-exclude-from FILE</h3>
<p>Only for reverse mode: reads gitignore patterns from a file. Can be passed multiple times. Example:</p>
<dl> 
 
<dd> <pre>gocryptfs -reverse -exclude-from ~/crypt-exclusions /home/user /mnt/user.encrypted
    </pre> </dd>
</dl>
<p>See also -exclude, -exclude-wildcard and the EXCLUDING FILES section.</p> <h3>-exec, -noexec</h3>
<p>Enable (-exec) or disable (-noexec) executables in a gocryptfs mount (default: -exec). If both are specified, -noexec takes precedence.</p> <h3>-fg, -f</h3>
<p>Stay in the foreground instead of forking away. For compatibility, “-f” is also accepted, but “-fg” is preferred.</p>
<p>Unless -notifypid is also passed, the logs go to stdout and stderr instead of syslog.</p> <h3>-force_owner string</h3>
<p>If given a string of the form “uid:gid” (where both “uid” and “gid” are substituted with positive integers), presents all files as owned by the given uid and gid, regardless of their actual ownership. Implies “allow_other”.</p>
<p>This is rarely desired behavior: One should <i>usually</i> run gocryptfs as the account which owns the backing-store files, which should <i>usually</i> be one and the same with the account intended to access the decrypted content. An example of a case where this may be useful is a situation where content is stored on a filesystem that doesn’t properly support UNIX ownership and permissions.</p> <h3>-forcedecode</h3>
<p>Obsolete and ignored on gocryptfs v2.2 and later.</p>
<p>See https://github.com/rfjakob/gocryptfs/commit/d023cd6c95fcbc6b5056ba1f425d2ac3df4abc5a for what it was and why it was dropped.</p> <h3>-fsname string</h3>
<p>Override the filesystem name (first column in df -T). Can also be passed as “-o fsname=” and is equivalent to libfuse’s option of the same name. By default, CIPHERDIR is used.</p> <h3>-fusedebug</h3>
<p>Enable fuse library debug output.</p> <h3>-i duration, -idle duration</h3>
<p>Only for forward mode: automatically unmount the filesystem if it has been idle for the specified duration. Durations can be specified like “500s” or “2h45m”. 0 (the default) means stay mounted indefinitely.</p>
<p>When a process has open files or its working directory in the mount, this will keep it not idle indefinitely.</p> <h3>-kernel_cache</h3>
<p>Enable the kernel_cache option of the FUSE filesystem, see fuse(8) for details.</p> <h3>-ko</h3>
<p>Pass additional mount options to the kernel (comma-separated list). FUSE filesystems are mounted with “nodev,nosuid” by default. If gocryptfs runs as root, you can enable device files by passing the opposite mount option, “dev”, and if you want to enable suid-binaries, pass “suid”. “ro” (equivalent to passing the “-ro” option) and “noexec” may also be interesting. For a complete list see the section FILESYSTEM-INDEPENDENT MOUNT OPTIONS in <a href="/docs/linux/man/8-mount/">mount</a>(8). On MacOS, “local” enables volume-based trash if you have .Trashes folder in the root of your volume (might need to be manually created) note, though, that “local” is marked as “experimental” in <a href="https://github.com/osxfuse/osxfuse/wiki/Mount-options#local">osxfuse</a>; “noapplexattr”, “noappledouble” may also be interesting.</p>
<p>Note that unlike “-o”, “-ko” is a regular option and must be passed BEFORE the directories. Example:</p>
<dl> 
 
<dd> <pre>gocryptfs -ko noexec /tmp/foo /tmp/bar
    </pre> </dd>
</dl> <h3>-longnames</h3>
<p>Store names that are longer than 175 bytes in extra files (default true).</p>
<p>This flag is only useful when recovering very old gocryptfs filesystems (gocryptfs v0.8 and earlier) using “-masterkey”. It is ignored (stays at the default) otherwise.</p> <h3>-nodev</h3>
<p>See -dev, -nodev.</p> <h3>-noexec</h3>
<p>See -exec, -noexec.</p> <h3>-nofail</h3>
<p>Having the nofail option in /etc/fstab instructs systemd to continue booting normally even if the mount fails (see man systemd.fstab).</p>
<p>The option is ignored by gocryptfs itself and has no effect outside /etc/fstab.</p> <h3>-nonempty</h3>
<p>Allow mounting over non-empty directories. FUSE by default disallows this to prevent accidental shadowing of files.</p> <h3>-noprealloc</h3>
<p>Disable preallocation before writing. By default, gocryptfs preallocates the space the next write will take using <a href="/docs/linux/man/2-fallocate/">fallocate</a>(2) in mode FALLOC_FL_KEEP_SIZE. The preallocation makes sure it cannot run out of space in the middle of the write, which would cause the last 4kB block to be corrupt and unreadable.</p>
<p>On ext4, preallocation is fast and does not cause a noticeable performance hit. Unfortunately, on Btrfs, preallocation is very slow, especially on rotational HDDs. The “-noprealloc” option gives users the choice to trade robustness against out-of-space errors for a massive speedup.</p>
<p>For benchmarks and more details of the issue see https://github.com/rfjakob/gocryptfs/issues/63 .</p> <h3>-nosuid</h3>
<p>See -suid, -nosuid.</p> <h3>-nosyslog</h3>
<p>Diagnostic messages are normally redirected to syslog once gocryptfs daemonizes. This option disables the redirection and messages will continue be printed to stdout and stderr.</p> <h3>-notifypid int</h3>
<p>Send USR1 to the specified process after successful mount. This is used internally for daemonization.</p> <h3>-one-file-system</h3>
<p>Don’t cross filesystem boundaries (like rsync’s --one-file-system). Mountpoints will appear as empty directories.</p>
<p>Only applicable to reverse mode.</p>
<p>Limitation: Mounted single files (yes this is possible) are NOT hidden.</p> <h3>-rw, -ro</h3>
<p>Mount the filesystem read-write (-rw, default) or read-only (-ro). If both are specified, -ro takes precedence.</p> <h3>-reverse</h3>
<p>See the -reverse section in INIT OPTIONS. You need to specify the -reverse option both at -init and at mount.</p> <h3>-serialize_reads</h3>
<p>The kernel usually submits multiple concurrent reads to service userspace requests and kernel readahead. gocryptfs serves them concurrently and in arbitrary order. On backing storage that performs poorly for concurrent or out-of-order reads (like Amazon Cloud Drive), this behavior can cause very slow read speeds.</p>
<p>The -serialize_reads option does two things: (1) reads will be submitted one-by-one (no concurrency) and (2) gocryptfs tries to order the reads by file offset order.</p>
<p>The ordering requires gocryptfs to wait a certain time before submitting a read. The serialization introduces extra locking. These factors will limit throughput to below 70MB/s.</p>
<p>For more details visit https://github.com/rfjakob/gocryptfs/issues/92 .</p> <h3>-sharedstorage</h3>
<p>Enable work-arounds so gocryptfs works better when the backing storage directory is concurrently accessed by multiple gocryptfs instances.</p>
<p>At the moment, it does two things:</p>
<dl> 
<dt>1.</dt> 
<dd>Disable stat() caching so changes to the backing storage show up immediately.</dd> 
<dt>2.</dt> 
<dd>Disable hard link tracking, as the inode numbers on the backing storage are not stable when files are deleted and re-created behind our back. This would otherwise produce strange “file does not exist” and other errors.</dd>
</dl>
<p>When “-sharedstorage” is active, performance is reduced and hard links cannot be created.</p>
<p>Even with this flag set, you may hit occasional problems. Running gocryptfs on shared storage does not receive as much testing as the usual (exclusive) use-case. Please test your workload in advance and report any problems you may hit.</p>
<p>More info: https://github.com/rfjakob/gocryptfs/issues/156</p> <h3>-suid, -nosuid</h3>
<p>Enable (-suid) or disable (-nosuid) suid and sgid executables in a gocryptfs mount (default: -nosuid). If both are specified, -nosuid takes precedence. You need root permissions to use -suid.</p> <h3>-zerokey</h3>
<p>Use all-zero dummy master key. This options is only intended for automated testing as it does not provide any security.</p> <h2>COMMON OPTIONS</h2>
<p>Options that apply to more than one action are listed below. Each options lists where it is applicable. Again, usually you don’t need any.</p> <h3>-config string</h3>
<p>Use specified config file instead of CIPHERDIR/gocryptfs.conf.</p>
<p>Applies to: all actions that use a config file: mount, -fsck, -passwd, -info, -init.</p> <h3>-cpuprofile string</h3>
<p>Write cpu profile to specified file.</p>
<p>Applies to: all actions.</p> <h3>-d, -debug</h3>
<p>Enable debug output.</p>
<p>Applies to: all actions.</p> <h3>-extpass CMD [-extpass ARG1 ...]</h3>
<p>Use an external program (like ssh-askpass) for the password prompt. The program should return the password on stdout, a trailing newline is stripped by gocryptfs. If you just want to read from a password file, see -passfile.</p>
<p>When -extpass is specified once, the string argument will be split on spaces. For example, -extpass &quot;md5sum my password.txt&quot; will be executed as &quot;md5sum&quot; &quot;my&quot; &quot;password.txt&quot;, which is NOT what you want.</p>
<p>Specify -extpass twice or more to use the string arguments as-is. For example, you DO want to call md5sum like this: -extpass &quot;md5sum&quot; -extpass &quot;my password.txt&quot;.</p>
<p>If you want to prevent splitting on spaces but don’t want to pass arguments to your program, use &quot;--&quot;, which is accepted by most programs: -extpass &quot;my program&quot; -extpass &quot;--&quot;</p>
<p>Applies to: all actions that ask for a password.</p>
<p>BUG: In -extpass -X, the -X will be interpreted as --X. Please use -extpass=-X to prevent that. See <b>Dash duplication</b> in the <b>BUGS</b> section for details.</p> <h3>-fido2 DEVICE_PATH</h3>
<p>Use a FIDO2 token to initialize and unlock the filesystem. Use fido2-token -L to obtain the FIDO2 token device path. For linux, <b>fido2-tools</b> package is needed.</p>
<p>Applies to: all actions that ask for a password.</p> <h3>-fido2-assert-option OPTION</h3>
<p>Options passed to fido2-assert with -t option. This option may be specified multiple times, each time it will add two arguements -t OPTION to fido2-assert. See man fido2-assert to check supported options.</p>
<p>Examples:</p>
<p>Creating a filesystem with no pin verification:</p>
<dl> 
 
<dd> <pre>gocryptfs -init -fido2 DEVICE_PATH -fido2-assert-option pin=false CIPHERDIR
    </pre> </dd>
</dl>
<p>Creating a filesystem with both user verification and pin verification:</p>
<dl> 
 
<dd> <pre>gocryptfs -init -fido2 DEVICE_PATH -fido2-assert-option uv=true -fido2-assert-option pin=true CIPHERDIR
    </pre> </dd>
</dl>
<p>Creating a filesystem with both user presence and user verification:</p>
<dl> 
 
<dd> <pre>gocryptfs -init -fido2 DEVICE_PATH -fido2-assert-option up=true -fido2-assert-option uv=true CIPHERDIR
    </pre> </dd>
</dl> <h3>-masterkey string</h3>
<p>Use an explicit master key specified on the command line or, if the special value “stdin” is used, read the masterkey from stdin, instead of reading the config file and asking for the decryption password.</p>
<p>Note that the command line, and with it the master key, is visible to anybody on the machine who can execute “ps -auxwww”. Use “-masterkey=stdin” to avoid that risk.</p>
<p>The masterkey option is meant as a recovery option for emergencies, such as if you have forgotten the password or lost the config file.</p>
<p>Even if a config file exists, it will not be used. All non-standard settings have to be passed on the command line: -aessiv when you mount a filesystem that was created using reverse mode, or -plaintextnames for a filesystem that was created with that option.</p>
<p>Example 1: Mount a filesystem that was created using default options:</p>
<dl> 
 
<dd> <pre>gocryptfs -masterkey=6f717d8b-6b5f8e8a-fd0aa206-778ec093-62c5669b-abd229cd-241e00cd-b4d6713d cipher mnt
gocryptfs -masterkey=stdin cipher mnt
    </pre> </dd>
</dl>
<p>Example 2: Mount a gocryptfs -reverse filesystem (note that you <i>must</i> specify -aessiv):</p>
<dl> 
 
<dd> <pre>gocryptfs -masterkey=stdin -aessiv cipher mnt
    </pre> </dd>
</dl>
<p>Applies to: all actions that ask for a password.</p> <h3>-memprofile string</h3>
<p>Write memory profile to the specified file. This is useful when debugging memory usage of gocryptfs.</p>
<p>Applies to: all actions.</p> <h3>-o COMMA-SEPARATED-OPTIONS</h3>
<p>For compatibility with <a href="/docs/linux/man/1-mount/">mount</a>(1), options are also accepted as “-o COMMA-SEPARATED-OPTIONS” at the end of the command line. For example, “-o q,zerokey” is equivalent to passing “-q -zerokey”.</p>
<p>Note that you can only use options that are understood by gocryptfs with “-o”. If you want to pass special flags to the kernel, you should use “-ko” (<i>k</i>ernel <i>o</i>ption). This is different in libfuse-based filesystems, that automatically pass any “-o” options they do not understand along to the kernel.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>gocryptfs /tmp/foo /tmp/bar -o q,zerokey
    </pre> </dd>
</dl>
<p>Applies to: all actions.</p> <h3>-openssl bool/“auto”</h3>
<p>Use OpenSSL instead of built-in Go crypto (default “auto”). Using built-in crypto is 4x slower unless your CPU has AES instructions and you are using Go 1.6+. In mode “auto”, gocrypts chooses the faster option.</p>
<p>Applies to: all actions.</p> <h3>-passfile FILE [-passfile FILE2 ...]</h3>
<p>Read password from the specified plain text file. The file should contain exactly one line (do not use binary files!). A warning will be printed if there is more than one line, and only the first line will be used. A single trailing newline is allowed and does not cause a warning.</p>
<p>Pass this option multiple times to read the first line from multiple files. They are concatenated for the effective password.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>echo hello &gt; hello.txt
echo world &gt; world.txt
gocryptfs -passfile hello.txt -passfile world.txt
    </pre> </dd>
</dl>
<p>The effective password will be “helloworld”.</p>
<p>Applies to: all actions that ask for a password.</p> <h3>-q, -quiet</h3>
<p>Quiet - silence informational messages.</p>
<p>Applies to: all actions.</p> <h3>-scryptn int</h3>
<p>gocryptfs uses <i>scrypt</i> for hashing the password when mounting, which protects from brute-force attacks.</p>
<p>-scryptn controls the <i>scrypt</i> cost parameter “N” expressed as scryptn=log2(N). Possible values are -scryptn=10 to -scryptn=28, representing N=2^10 to N=2^28.</p>
<p>Setting this to a lower value speeds up mounting and reduces its memory needs, but makes the password susceptible to brute-force attacks. The default is 16.</p>
<p>The memory usage for <i>scrypt</i> during mounting is as follows:</p>
<dl> 
 
<dd> <pre>scryptn     Memory Usage  
=======     ============
10          1   MiB
11          2 
12          4 
13          8 
14          16  
15          32  
16          64  
17          128 
18          256 
19          512 
20          1   GiB
21          2 
22          4 
23          8 
24          16  
25          32  
26          64  
27          128 
28          256 
    </pre> </dd>
</dl>
<p>Applies to: -init, -passwd</p>
<p>See also: the benchmarks in the gocryptfs source code in internal/configfile.</p> <h3>-trace string</h3>
<p>Write execution trace to file. View the trace using “go tool trace FILE”.</p>
<p>Applies to: all actions.</p> <h3>-wpanic</h3>
<p>When encountering a warning, panic and exit immediately. This is useful in regression testing.</p>
<p>Applies to: all actions.</p> <h3>--</h3>
<p>Stop option parsing. Helpful when CIPHERDIR may start with a dash “-”.</p>
<p>Applies to: all actions.</p> <h2>EXCLUDING FILES</h2>
<p>In reverse mode, it is possible to exclude files from the encrypted view, using the -exclude, -exclude-wildcard and -exclude-from options.</p>
<p>-exclude matches complete paths, so -exclude file.txt only excludes a file named file.txt in the root of the mounted filesystem; files named file.txt in subdirectories are still visible. Wildcards are NOT supported. This option is kept for compatibility with the behavior up to version 1.6.x. New users should use -exclude-wildcard instead.</p>
<p>-exclude-wildcard uses gitignore syntax and matches files anywhere, so -exclude-wildcard file.txt excludes files named file.txt in any directory. If you want to match complete paths, you can prefix the filename with a /: -exclude-wildcard /file.txt excludes only file.txt in the root of the mounted filesystem.</p>
<p>If there are many exclusions, you can use -exclude-from to read gitignore patterns from a file. As with -exclude-wildcard, use a leading / to match complete paths.</p>
<p>The rules for exclusion are that of <a href="https://git-scm.com/docs/gitignore#_pattern_format">gitignore</a>. In short:</p>
<dl> 
<dt>1.</dt> 
<dd>A blank line matches no files, so it can serve as a separator for readability.</dd> 
<dt>2.</dt> 
<dd>A line starting with # serves as a comment. Put a backslash (\) in front of the first hash for patterns that begin with a hash.</dd> 
<dt>3.</dt> 
<dd>Trailing spaces are ignored unless they are quoted with backslash (\).</dd> 
<dt>4.</dt> 
<dd>An optional prefix ! negates the pattern; any matching file excluded by a previous pattern will become included again. It is not possible to re-include a file if a parent directory of that file is excluded. Put a backslash (\) in front of the first ! for patterns that begin with a literal !, for example, \!important!.txt.</dd> 
<dt>5.</dt> 
<dd>If the pattern ends with a slash, it is removed for the purpose of the following description, but it would only find a match with a directory. In other words, foo/ will match a directory foo and paths underneath it, but will not match a regular file or a symbolic link foo.</dd> 
<dt>6.</dt> 
<dd>If the pattern does not contain a slash /, it is treated as a shell glob pattern and checked for a match against the pathname relative to the root of the mounted filesystem.</dd> 
<dt>7.</dt> 
<dd>Otherwise, the pattern is treated as a shell glob suitable for consumption by <a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3) with the FNM_PATHNAME flag: wildcards in the pattern will not match a / in the pathname. For example, Documentation/*.html matches Documentation/git.html but not Documentation/ppc/ppc.html or tools/perf/Documentation/perf.html.</dd> 
<dt>8.</dt> 
<dd>A leading slash matches the beginning of the pathname. For example, /*.c matches cat-file.c but not mozilla-sha1/sha1.c.</dd> 
<dt>9.</dt> 
<dd>Two consecutive asterisks (**) in patterns matched against full pathname may have special meaning:</dd>
</dl> <dl> 
<dt> i.</dt> 
<dd>A leading ** followed by a slash means match in all directories. For example, **/foo matches file or directory foo anywhere, the same as pattern foo. **/foo/bar matches file or directory bar anywhere that is directly under directory foo.</dd> 
<dt> ii.</dt> 
<dd>A trailing /** matches everything inside. For example, abc/** matches all files inside directory abc, with infinite depth.</dd> 
<dt>iii.</dt> 
<dd>A slash followed by two consecutive asterisks then a slash matches zero or more directories. For example, a/**/b matches a/b, a/x/b, a/x/y/b and so on.</dd> 
<dt> iv.</dt> 
<dd>Other consecutive asterisks are considered invalid.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Init</h3>
<p>Create an encrypted filesystem in directory “mydir.crypt”, mount it on “mydir”:</p>
<dl> 
 
<dd> <pre>mkdir mydir.crypt mydir
gocryptfs -init mydir.crypt
gocryptfs mydir.crypt mydir
    </pre> </dd>
</dl> <h3>Mount</h3>
<p>Mount an encrypted view of joe’s home directory using reverse mode:</p>
<dl> 
 
<dd> <pre>mkdir /home/joe.crypt
gocryptfs -init -reverse /home/joe
gocryptfs -reverse /home/joe /home/joe.crypt
    </pre> </dd>
</dl> <h3>fstab</h3>
<p>Adding this line to /etc/fstab will mount /tmp/cipher to /tmp/plain on boot, using the password in /tmp/passfile. Use sudo mount -av to test the line without having to reboot. Adjust the gocryptfs path acc. to the output of the command which gocryptfs. Do use the nofail option to prevent an unbootable system if the gocryptfs mount fails (see the -nofail option for details).</p>
<dl> 
 
<dd> <pre>/tmp/cipher /tmp/plain fuse./usr/local/bin/gocryptfs nofail,allow_other,passfile=/tmp/password 0 0
    </pre> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2> <h3>NO_COLOR</h3>
<p>If NO_COLOR is set (regardless of value), colored output is disabled (see https://no-color.org/).</p> <h2>EXIT CODES</h2>
<p>0: success</p>
<p>6: CIPHERDIR is not an empty directory (on “-init”)</p>
<p>10: MOUNTPOINT is not an empty directory</p>
<p>12: password incorrect</p>
<p>22: password is empty (on “-init”)</p>
<p>23: could not read gocryptfs.conf</p>
<p>24: could not write gocryptfs.conf (on “-init” or “-password”)</p>
<p>26: fsck found errors</p>
<p>other: please check the error message</p>
<p>See also: https://github.com/rfjakob/gocryptfs/blob/master/internal/exitcodes/exitcodes.go</p> <h2>BUGS</h2> <h3>Dash duplication</h3>
<p>gocryptfs v2.1 switched to the pflag library for command-line parsing to support flags and positional arguments in any order. To stay compatible with single-dash long options like -extpass, an ugly hack was added: The command line is preprocessed, and all single-dash options are converted to double-dash.</p>
<p>Unfortunately, this means that in</p>
<dl> 
 
<dd> <pre>gocryptfs -extpass myapp -extpass -X
    </pre> </dd>
</dl>
<p>gocryptfs transforms the -X to --X, and it will call myapp --X as the extpass program.</p>
<p>Please use</p>
<dl> 
 
<dd> <pre>gocryptfs -extpass myapp -extpass=-X
    </pre> </dd>
</dl>
<p>to work around this bug.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-mount/">mount</a>(2) fuse(8) <a href="/docs/linux/man/2-fallocate/">fallocate</a>(2) <a href="/docs/linux/man/1-encfs/">encfs</a>(1) <a href="/docs/linux/man/5-gitignore/">gitignore</a>(5)</p> <h2>AUTHORS</h2>
<p>github.com/rfjakob.</p>
