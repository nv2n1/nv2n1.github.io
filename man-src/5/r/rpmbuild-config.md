---
title: "rpmbuild-config(5)"
name: "rpmbuild-config"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rpmbuild-config/"
description: "rpmbuild-config – rpmbuild macro configuration"
---

<p><b>rpmbuild-config</b> - rpmbuild macro configuration</p> <h2>SYNOPSIS</h2>
<pre><code>NAME VALUE</code></pre><h2>DESCRIPTION</h2>
<p>The primary configuration mechanism in <b>rpmbuild</b> is <b>rpm-macros</b>(7). See <b>rpm-config</b>(5) for the description of the general mechanism, this manual only describes the configurables affecting <b>rpmbuild</b> operation.</p> <h2>CONFIGURATION</h2>
<p>The following configurables are supported for the <b>rpm</b> build operation, typically invoked through the <b>rpmbuild</b> command.</p> <h3>Locations and filenames</h3>
<p><b>%_builddir</b> <i>DIRECTORY</i></p>
<p>The directory where the per-package build directories will be placed when building.</p>
<p><b>%_fileattrsdir</b> <i>DIRECTORY</i></p>
<p>The directory where the file classifier configuration is located.</p>
<p><b>%_rpmdir</b> <i>DIRECTORY</i></p>
<p>The directory where newly built binary packages will be written.</p>
<p><b>%_rpmfilename</b> <i>TEMPLATE</i></p>
<p>The output binary package filename query format used when building binary packages, as described by <b>rpm-queryformat</b>(7). The filename is considered relative to <b>%_rpmdir</b>.</p>
<p><b>%_sourcedir</b> <i>DIRECTORY</i></p>
<p>The directory where the sources and patches are found when building.</p>
<p><b>%_srcrpmdir</b> <i>DIRECTORY</i></p>
<p>The directory where newly built source packages will be written.</p>
<p><b>%_topdir</b> <i>DIRECTORY</i></p>
<p>The toplevel directory under which the package build directories reside by default.</p> <h3>Informational tags</h3>
<p>These are a special group of macros that if defined, behave as if the corresponding tag had been used in a specfile. This allows changing the values without modifying thousands of specfiles.</p>
<p><b>%bugurl</b> <i>URL</i></p>
<p>Configurable bug URL, same as BugURL: tag in a specfile. If set, should point to a website for searching for existing and filing new issues for this package.</p>
<p><b>%distribution</b> <i>STRING</i></p>
<p>Configurable distribution informationsame as Distribution: tag in a specfile.</p>
<p><b>%disturl</b> <i>URL</i></p>
<p>Configurable distribution URL, same as DistURL: tag in a specfile.</p>
<p><b>%disttag</b> <i>STRING</i></p>
<p>Configurable distribution tag, same as DistTag: tag in a specfile.</p>
<p><b>%modularitylabel</b> <i>STRING</i></p>
<p>Configurable modularity label, same as ModularityLabel: in a specfile. Obsolete.</p>
<p><b>%packager</b> <i>STRING</i></p>
<p>Configurable packager information, same as Packager: in a specfile.</p>
<p><b>%translationurl</b> <i>URL</i></p>
<p>Configurable translation URL, same as TranslationURL: in a specfile.</p>
<p><b>%upstreamreleases</b> <i>URL</i></p>
<p>Configurable URL for checking for newer upstream releases, same as UpstreamReleases: in a specfile.</p>
<p><b>%vendor</b> <i>STRING</i></p>
<p>Configurable vendor information, same as Vendor: in a specfile.</p> <h3>Build operation</h3>
<p>These settings affect various aspects of the build and can cause a build to fail or succeed, but have no direct impact on the produced packages.</p>
<p><b>%_build_pkgcheck</b> <i>EXECUTABLE</i></p>
<p>A program to call for each successfully built and written binary package, such as <b>rpmlint</b>. The path to the package is passed to the program as a command-line argument.</p>
<p><b>%_build_pkgcheck_set</b> <i>EXECUTABLE</i></p>
<p>A program to call for the whole binary package set after a successfully build, such as <b>rpmlint</b>. The paths to the package set are passed to the program as command-line arguments.</p>
<p><b>%_build_pkgcheck_srpm</b> <i>EXECUTABLE</i></p>
<p>A program to call for each successfully built and written source package, such as <b>rpmlint</b>. The path to the package is passed to the program as a command-line argument.</p>
<p><b>%_default_patch_flags</b> <i>STRING</i></p>
<p>Set of default options on all <b>%patch</b> applications.</p>
<p><b>%_default_patch_fuzz</b> <i>NUMBER</i></p>
<p>Default fuzz level for patch application in spec file. See <b><a href="/docs/linux/man/1-patch/">patch</a></b>(1) for details.</p>
<p><b>%_smp_ncpus_max</b> <i>NUMBER</i></p>
<p>A hard limit for maximum number of CPU's to use in parallel during a package build. Zero means unlimited.</p>
<p><b>%_smp_nthreads_max</b> <i>NUMBER</i></p>
<p>A hard limit for maximum number of threads to use in parallel during a package build. Zero means unlimited.</p>
<p><b>%_smp_tasksize_proc</b> <i>NUMBER</i></p>
<p>Assumed task size of build processes (during compilation). Used for tuning the amount of parallelism based on available memory.</p>
<p><b>%_smp_tasksize_thread</b> <i>NUMBER</i></p>
<p>Assumed task size of threads (during package generation). Used for tuning the amount of parallelism based on available memory.</p> <h3>Package generation</h3>
<p>These settings affect various aspects of the produced binary and source packages.</p>
<p><b>%build_mtime_policy</b> <i>POLICY</i></p>
<p>Define how file timestamps are handled in built packages. Clamping means ensuring the value does not exceed the threshold value.</p><ul> <li><b>clamp_to_buildtime</b>: Clamp file timestamps to package buildtime.</li> <li><b>clamp_to_source_date_epoch</b>: Clamp file timestamps to the <b>SOURCE_DATE_EPOCH</b> environment variable.</li>
</ul> <p><b>%clamp_mtime_to_source_date_epoch</b> <i>BOOLEAN</i></p>
<p>Alias for <b>%build_mtime_policy</b> <b>clamp_to_source_date_epoch</b>. Do not use. Deprecated and scheduled for removal.</p>
<p><b>%source_date_epoch_from_changelog</b> <i>BOOLEAN</i></p>
<p>Whether to set the <b>SOURCE_DATE_EPOCH</b> environment variable from the timestamp of the topmost <b>%changelog</b> entry.</p>
<p><b>%use_source_date_epoch_as_buildtime</b> <i>BOOLEAN</i></p>
<p>Whether to use the <b>SOURCE_DATE_EPOCH</b> environment variable value as the buildtime of packages.</p>
<p><b>%_binary_filedigest_algorithm</b> <i>HASHALGO</i></p>
<p>The algorithm to use for generating per-file checksums (aka digests) of binary packages. See <b>rpm-config</b>(5) for the supported values.</p>
<p><b>%_binary_payload</b> <i>IOFLAGS</i></p>
<p>The IO method and compression to use for generating the payload of binary packages. See <b>rpm-payloadflags</b>(7).</p>
<p><b>%_buildhost</b> <i>HOSTNAME</i></p>
<p>Use <i>HOSTNAME</i> as the package buildhost instead of acquiring the value from <b><a href="/docs/linux/man/2-gethostname/">gethostname</a></b>(2).</p>
<p><b>%_buildtime</b> <i>TIMESTAMP</i></p>
<p>Use <i>TIMESTAMP</i> as the package buildtime instead of acquiring the value from <b><a href="/docs/linux/man/2-time/">time</a></b>(2).</p>
<p><b>%_changelog_trimage</b> <i>TIMESTAMP</i></p>
<p>Maximum age of preserved changelog entries in binary packages, relative to newest existing entry. Unix timestamp format. The value of zero disables trimming by age.</p>
<p><b>%_changelog_trimtime</b> <i>TIMESTAMP</i></p>
<p>An alternative strategy for changelog trimming: trim all changelog entries older than the specified timestamp. Unix timestamp format. The value of zero disables trimming by time.</p>
<p><b>%_docdir_fmt</b> <i>TEMPLATE</i></p>
<p>A template for the per-package documentation directory name, ie. the files packaged with <b>%doc</b>.</p>
<p><b>%__docdir_path</b> <i>PATH</i></p>
<p>A colon separated list of directories whose contents should be always considered as documentation.</p>
<p><b>%_openpgp_autosign_id</b> <i>KEYID</i></p>
<p>The OpenPGP key id or fingerprint to use for automatically signing packages after a successful build. See also <b><a href="/docs/linux/man/1-rpmsign/">rpmsign</a></b>(1).</p>
<p><b>%_rpmformat</b> <i>VERSION</i></p>
<p>The RPM package format to produce. Supported values are:</p><ul> <li><b>4</b>: RPM v4 format</li> <li><b>6</b>: RPM v6 format</li>
</ul> <p><b>%_source_filedigest_algorithm</b> <i>HASHALGO</i></p>
<p>The algorithm to use for generating per-file checksums (aka digests) of source packages. See <b>rpm-config</b>(5) for the supported values.</p>
<p><b>%_source_payload</b></p>
<p>The IO method and compression to use for generating the payload of source packages. See <b>rpm-payloadflags</b>(7).</p>
<p><b>%__gpg_reserved_space</b> <i>NUMBER</i></p>
<p>The number of bytes to reserve for signatures in the signature header. This reserve helps to speed up package signing significantly.</p> <h3>Debuginfo generation</h3>
<p>Debuginfo sub-packages contain information necessary to debug otherwise release-specification builds with a debugger. These settings determine whether debuginfo packages are generated and various aspects of the generated debugging information.</p>
<p><b>%_build_id_links</b> <i>MODE</i></p>
<p>Defines how and if build_id links are generated for ELF files. The following settings are supported:</p><ul> <li><b>none</b>: No build_id links are generated.</li> <li><b>alldebug</b>: Generate rpm &lt; 4.14 style build_id links, ie everything in the -debuginfo package.</li> <li><b>separate</b>: Generate build_id links in binary packages.</li> <li><b>compat</b>: Same as <b>separate</b> but with a compatibility link(s) in the -debuginfo packages.</li>
</ul> <p><b>%_debuginfo_subpackages</b> <i>BOOLEAN</i></p>
<p>Whether rpm should create separate debuginfo packages for each subpackage.</p>
<p><b>%_debugsource_packages</b> <i>BOOLEAN</i></p>
<p>Whether rpm should put debug source files into their own subpackage.</p>
<p><b>%_enable_debug_packages</b> <i>BOOLEAN</i></p>
<p>Whether rpm should generate debuginfo subpackages.</p>
<p><b>%_include_gdb_index</b> <i>BOOLEAN</i></p>
<p>Include a .gdb_index section in the .debug files. Requires <b>%_enable_debug_packages</b> to be enabled and <b><a href="/docs/linux/man/1-gdb-add-index/">gdb-add-index</a></b>(1) to be installed.</p>
<p><b>%_include_minidebuginfo</b> <i>BOOLEAN</i></p>
<p>Include minimal debug information in build binaries. Requires <b>%_enable_debug_packages</b> to be enabled.</p>
<p><b>%_no_recompute_build_ids</b> <i>BOOLEAN</i></p>
<p>Disable recomputation of build-ids. Cannot be used with <b>%_unique_build_ids</b>.</p>
<p><b>%_unique_build_ids</b> <i>BOOLEAN</i></p>
<p>Whether build-ids should be made unique between package version/releases when generating debuginfo packages.</p>
<p><b>%_unique_debug_names</b> <i>BOOLEAN</i></p>
<p>Whether .debug files should be made unique between package version, release and architecture. Requires <b>%_unique_build_ids</b> to be enabled.</p>
<p><b>%_unique_debug_srcs</b> <i>BOOLEAN</i></p>
<p>Whether the /usr/debug/src/&lt;package&gt; directories should be unique between package version, release and architecture.</p>
<p><b>%__find_debuginfo</b> <i>EXECUTABLE</i></p>
<p>The location of the debuginfo helper executable.</p> <h3>Legacy compatibility</h3>
<p>These settings deal with several decades of backwards compatibility. Most of them determine whether a particular issue is considered an error or just a warning. Sometimes also useful for temporarily working around issues while packaging.</p>
<p><b>%_binaries_in_noarch_packages_terminate_build</b> <i>BOOLEAN</i></p>
<p>Whether ELF binaries in noarch packages should terminate a build.</p>
<p><b>%_duplicate_files_terminate_build</b> <i>BOOLEAN</i></p>
<p>Whether duplicate files in <b>%files</b> section should terminate a build.</p>
<p><b>%_empty_manifest_terminate_build</b> <i>BOOLEAN</i></p>
<p>Whether an empty <b>%files</b> manifest file should terminate a build.</p>
<p><b>%_invalid_encoding_terminates_build</b> <i>BOOLEAN</i></p>
<p>Whether a non-UTF8 encoding in package data should terminate a build.</p>
<p><b>%__find_provides</b> <i>EXECUTABLE</i></p>
<p>The executable to use for rpm 3.x style provides generation. Do not use. Deprecated and scheduled for removal.</p>
<p><b>%__find_requires</b> <i>EXECUTABLE</i></p>
<p>The executable to use for rpm 3.x style requires generation. Do not use. Deprecated and scheduled for removal.</p>
<p><b>%_missing_build_ids_terminate_build</b> <i>BOOLEAN</i></p>
<p>Whether ELF files without build-ids should terminate a build. For historical reasons, this is only applicable if <b>%_enable_debug_packages</b> is also enabled.</p>
<p><b>%_missing_doc_files_terminate_build</b> <i>BOOLEAN</i></p>
<p>Whether missing %doc files in the build directory should terminate a build.</p>
<p><b>%_unpackaged_files_terminate_build</b> <i>BOOLEAN</i></p>
<p>Whether unpackaged files in a build root should terminate a build.</p>
<p><b>%_nonzero_exit_pkgcheck_terminate_build</b> <i>BOOLEAN</i></p>
<p>Whether the build of packages should fail if package checker (if defined) returns an error? See the <b>%_build_pkgcheck_*</b> macros.</p>
<p><b>%_use_internal_dependency_generator</b> <i>BOOLEAN</i></p>
<p>If enabled, use rpm 3.x style dependency generation. Do not use. Deprecated and scheduled for removal.</p>
<p><b>%_use_weak_usergroup_deps</b> <i>BOOLEAN</i></p>
<p>If enabled, dilute user() and group() requires into recommends. Useful when transitioning to <b>rpm-sysusers</b>(7) based user/group management.</p>
<p><b>%_wrong_version_format_terminate_build</b> <i>BOOLEAN</i></p>
<p>Whether invalid version format in dependencies etc should terminate a build.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rpmbuild/">rpmbuild</a></b>(1), <b>rpm-common</b>(8), <b>rpm-macrofile</b>(5), <b>rpm-rpmrc</b>(5), <b>rpm-config</b>(5), <b>rpm-payloadflags</b>(7) <b>rpm-macros</b>(7)</p>
