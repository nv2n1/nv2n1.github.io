---
title: "rpm-config(5)"
name: "rpm-config"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rpm-config/"
description: "rpm-config – rpm runtime macro configuration"
---

<p><b>rpm-config</b> - rpm runtime macro configuration</p> <h2>SYNOPSIS</h2>
<pre><code>NAME VALUE</code></pre><h2>FILES</h2>
<p><i>/usr/lib/rpm/macros</i> <br/> <i>/usr/lib/rpm/macros.d/macros.*</i> <br/> <i>/usr/lib/rpm/platform/%{_target}/macros</i> <br/> <i>/usr/lib/rpm/fileattrs/*.attr</i> <br/> <i>/usr/lib/rpm/&lt;vendor&gt;/macros</i> <br/> <i>/etc/rpm/macros.*</i> <br/> <i>/etc/rpm/macros</i> <br/> <i>/etc/rpm/%{_target}/macros</i> <br/> <i>~/.config/rpm/macros</i></p> <h2>DESCRIPTION</h2>
<p>The primary configuration mechanism in <b>rpm</b> is <b>rpm-macros</b>(7). On startup, <b>rpm</b> reads a set of <b>rpm-macrofile</b>(5) files determined by the <i>macro path</i>.</p>
<p>Each file or <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) pattern in the colon-separated <i>macro path</i> is read sequentially by <b>rpm</b> for macro definitions. <b>%{_target}</b> is expanded to the detected &lt;arch&gt;-&lt;os&gt; platform. Tildes are expanded to the value of the environment variable <b>HOME</b>.</p>
<p>If a macro is defined multiple times, the last entry wins. The default <i>macro path</i> uses this to achieve the following hierarchy of settings:</p>
<dl> 
<dt>1.</dt> 
<dd>Generic <b>rpm</b> factory defaults</dd> 
<dt>2.</dt> 
<dd>Platform-specific <b>rpm</b> factory defaults</dd> 
<dt>3.</dt> 
<dd>Vendor (distribution) specific settings</dd> 
<dt>4.</dt> 
<dd>Host specific settings</dd> 
<dt>5.</dt> 
<dd>User specific settings</dd> 
<dt>6.</dt> 
<dd>Command-line override settings</dd>
</dl>
<p>The default <i>macro path</i> can be inspected with <b>rpm --showrc|grep ^Macro</b>.</p>
<p>In older versions of rpm, the path of per-user macros was <i>~/.rpmmacros</i>. This is still processed if it exists and the new configuration directory does not exist.</p> <h2>CONFIGURATION</h2>
<p>The following configurables are supported for the <b>rpm</b> runtime (as opposed to just package building) parts:</p>
<p><b>%_color_output</b> <i>MODE</i></p>
<p>Output coloring mode. Valid values are <b>never</b> and <b>auto</b>.</p>
<p><b>%_db_backend</b> <i>BACKEND</i></p>
<p>The database backend to use. Possible values for <i>BACKEND</i> are:</p><ul> <li><b>dummy</b>: Dummy backend (no actual functionality)</li> <li><b>bdb_ro</b>: Berkeley DB (read-only)</li> <li><b>ndb</b>: Native database (no external dependencies)</li> <li><b>sqlite</b>: Sqlite database</li>
</ul> <p><b>%_dbpath</b> <i>DIRECTORY</i></p>
<p>The location of the rpm database file(s).</p>
<p><b>%_excludedocs</b> <i>VALUE</i></p>
<p>Boolean (i.e. 1 == &quot;yes&quot;, 0 == &quot;no&quot;) that controls whether files marked as %doc should be installed.</p>
<p><b>%_flush_io</b> <i>VALUE</i></p>
<p>Flush file IO during transactions (at a severe cost in performance for rotational disks). Possible values are 1 to enable, 0 to disable.</p>
<p><b>%_group_path</b> <i>PATHS</i></p>
<p>A colon separated list of <b><a href="/docs/linux/man/5-group/">group</a></b>(5) file paths for group name and GID lookups in package operations. Files are consulted in the given order until a match is found.</p><p>If unset or empty, <b>rpm</b> uses NSS (Name Service Switch) when operating on the system root, or <i>/etc/group</i> inside the target root when using <b>--root</b> (see <b>rpm-common</b>(8) for details).</p> <p><b>%_httpport</b> <i>PORT</i></p>
<p>The port of HTTP proxy (used for FTP/HTTP).</p>
<p><b>%_httpproxy</b> <i>HOSTNAME</i></p>
<p>The hostname of HTTP proxy (used for FTP/HTTP).</p>
<p><b>%_install_langs</b> <i>LOCALES</i></p>
<p>A colon separated list of desired locales to be installed; <b>all</b> means install all locale specific files.</p>
<p><b>%_install_script_path</b> <i>PATH</i></p>
<p>The PATH used in <b>rpm-scriptlet</b>(7) execution environment.</p>
<p><b>%_keyring</b> <i>BACKEND</i></p>
<p>The keyring type to use. Possible values for <i>BACKEND</i> are:</p><ul> <li><b>fs</b>: Plain ASCII files in a directory</li> <li><b>openpgp</b>: Shared OpenPGP certificate directory</li> <li><b>rpmdb</b>: Pseudo-packages in the rpmdb</li>
</ul> <p><b>%_keyringpath</b> <i>DIRECTORY</i></p>
<p>The location of the keyring path for non-rpmdb variants.</p>
<p><b>%_minimize_writes</b> <i>VALUE</i></p>
<p>Minimize writes during transactions (at the cost of more reads) to conserve eg SSD disks (EXPERIMENTAL). Possible values are:</p><ul> <li><b>0</b>: disable</li> <li><b>1</b>: enable</li> <li><b>-1</b>: (or undefined) autodetect on platforms where supported, otherwise default to disabled</li>
</ul> <p><b>%_netsharedpath</b> <i>PATH</i></p>
<p>A colon separated list of paths where files should <b>not</b> be installed. Usually, these are network filesystem mount points.</p>
<p><b>%_passwd_path</b> <i>PATHS</i></p>
<p>A colon separated list of <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5) file paths for username and UID lookups in package operations. Files are consulted in the given order until a match is found.</p><p>If unset or empty, <b>rpm</b> uses NSS (Name Service Switch) when operating on the system root, or <i>/etc/passwd</i> inside the target root when using <b>--root</b> (see <b>rpm-common</b>(8) for details).</p> <p><b>%_pkgverify_digests</b> <i>HASHALGOS</i></p>
<p>A colon separated list of hash algorithms to calculate digests on the entire package files during verification. The calculated digests are stored in the <b>Packagedigests</b> tag of packages in the rpmdb, and the corresponding algorithms in the <b>Packagedigestalgos</b> tag. No package digests are calculated or stored if <b>--noverify</b> is used during package installation.</p>
<p><b>%_pkgverify_flags</b> <i>VSFLAGS</i></p>
<p>Transaction package verification flags, used for fine-grained control of <b>%_pkgverify_level</b> operation. Set to 0x0 for full compatibility with v4 packages.</p>
<p><b>%_pkgverify_level</b> <i>MODE</i></p>
<p>Enforced package verification mode in transactions, where <i>MODE</i> is one of:</p><ul> <li><b>all</b>: require valid digest(s) and signature(s)</li> <li><b>signature</b>: require valid signature(s)</li> <li><b>digest</b>: require valid digest(s)</li> <li><b>none</b>: legacy rpm behavior, nothing required</li>
</ul> <p><b>%_prefer_color</b> <i>VALUE</i></p>
<p>Package conflict resolution in bi-arch transactions. See also <b>%_transaction_color</b>. Possible values are:</p><ul> <li><b>0</b>: disabled</li> <li><b>1</b>: prefer 32-bit packages</li> <li><b>2</b>: prefer 64-bit packages</li>
</ul> <p><b>%__plugindir</b> <i>DIRECTORY</i></p>
<p>Transaction plugin directory.</p>
<p><b>%_query_all_fmt</b> <i>FORMAT</i></p>
<p>Default output format for <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8) query operations, as described by <b>rpm-queryformat</b>(7). Percent signs need to be escaped, for example <b>%%{nevra}</b>.</p>
<p><b>%_rpmlock_path</b> <i>FILE</i></p>
<p>The path of the file used for transaction fcntl lock.</p>
<p><b>%_tmppath</b> <i>PATH</i></p>
<p>The directory where temporary files are created.</p>
<p><b>%__urlhelpercmd</b> <i>EXECUTABLE</i></p>
<p>The executable to use for retrieving remote files.</p>
<p><b>%__urlhelperopts</b> <i>OPTIONS</i></p>
<p>Generic options to pass to the <b>%__urlhelpercmd</b> command.</p>
<p><b>%__urlhelper_localopts</b> <i>OPTIONS</i></p>
<p>User/host specific options to pass to the <b>%__urlhelpercmd</b> command.</p>
<p><b>%__urlhelper_proxyopts</b> <i>OPTIONS</i></p>
<p>Proxy options to pass to the <b>%__urlhelpercmd</b> command.</p>
<p><b>%_urlhelper</b> <i>COMMAND</i></p>
<p>Full command (with options) to use when retrieving remote files. Normally pieced together from the double-underscore <b>%__urlhelper*</b> macros.</p>
<p><b>%_transaction_color</b> <i>VALUE</i></p>
<p>Package and file conflict behavior in bi-arch transactions. See also <b>%_prefer_color</b>. Possible values are:</p><ul> <li><b>0</b>: do not consider &quot;colors&quot;, only use arch compatibility map</li> <li><b>1</b>: only allow 32-bit packages</li> <li><b>2</b>: only allow 64-bit packages</li> <li><b>3</b>: allow 32- and 64-bit packages to share files</li>
</ul> <p><b>%_vsflags_erase</b> <i>VSFLAGS</i></p>
<p>Transaction verification flags used when erasing or updating packages.</p>
<p><b>%_vsflags_install</b> <i>VSFLAGS</i></p>
<p>Transaction verification flags used when installing packages.</p>
<p><b>%_vsflags_query</b> <i>VSFLAGS</i></p>
<p>Transaction verification flags used when querying packages.</p>
<p><b>%_vsflags_rebuilddb</b> <i>VSFLAGS</i></p>
<p>Transaction verification flags used when rebuilding the database.</p>
<p><b>%_vsflags_verify</b> <i>VSFLAGS</i></p>
<p>Transaction verification flags used when verifying packages.</p> <h3>Verification flags</h3>
<p>Digest/signature verification flags for various rpm operations are controlled by a bitmask known as <i>VSFLAGS</i>. These flags control various aspects of digital checksum and signature verification when reading rpm package files and their headers.</p>
<p><i>VSFLAGS</i> is formed by bitwise or'ing the individual flags:</p>
<ul> <li><b>0x00001</b> (RPMVSF_NOHDRCHK): don't verify headers from rpmdb</li> <li><b>0x00100</b> (RPMVSF_NOSHA1HEADER): don't verify header SHA1 digest</li> <li><b>0x00200</b> (RPMVSF_NOSHA256HEADER): don't verify header SHA256 digest</li> <li><b>0x00400</b> (RPMVSF_NODSAHEADER): don't verify header DSA signature(s)</li> <li><b>0x00800</b> (RPMVSF_NORSAHEADER): don't verify header RSA signature(s)</li> <li><b>0x01000</b> (RPMVSF_NOOPENPGP): don't verify header OpenPGP signature(s)</li> <li><b>0x02000</b> (RPMVSF_NOSHA3_256HEADER): don't verify header SHA3_256 digest</li> <li><b>0x04000</b> (RPMVSF_NOSHA512PAYLOAD): don't verify package payload SHA512 digest</li> <li><b>0x08000</b> (RPMVSF_NOSHA3_256PAYLOAD): don't verify package payload SHA3_256 digest</li> <li><b>0x10000</b> (RPMVSF_NOSHA256PAYLOAD): don't verify package payload SHA256 digest</li> <li><b>0x20000</b> (RPMVSF_NOMD5): don't verify legacy header+payload MD5 digest</li> <li><b>0x40000</b> (RPMVSF_NODSA): don't verify legacy header+payload DSA signature</li> <li><b>0x80000</b> (RPMVSF_NORSA): don't verify legacy header+payload RSA signature</li>
</ul>
<p>RPM's Python bindings can be helpful for working with these values, for example:</p> <pre>&gt;&gt;&gt; import rpm
&gt;&gt;&gt; hex(rpm.RPMVSF_NOSHA1HEADER)
'0x100'
&gt;&gt;&gt; hex(rpm.RPMVSF_NOSHA1HEADER|rpm.RPMVSF_NOMD5)
'0x20100'
&gt;&gt;&gt;</pre> <h3>Hash algorithms</h3>
<p>The following hash algorithms (denoted by <i>HASHALGO</i>) are known to rpm, but availability can vary depending how rpm and it's underlying libraries have been built:</p>
<ul> <li><b>1</b>: MD5 (obsolete)</li> <li><b>2</b>: SHA1 (obsolete)</li> <li><b>8</b>: SHA256</li> <li><b>9</b>: SHA384</li> <li><b>10</b>: SHA512</li> <li><b>12</b>: SHA3-256</li> <li><b>14</b>: SHA3-512</li>
</ul> <h2>ENVIRONMENT</h2>
<p>If <b>XDG_CONFIG_HOME</b> environment variable is set, it replaces <i>~/.config</i> in the <i>macro path</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8), <b>rpm-common</b>(8), <b>rpm-macrofile</b>(5), <b>rpm-rpmrc</b>(5), <b>rpm-macros</b>(7)</p>
