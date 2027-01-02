---
title: "sbuild.conf(5)"
name: "sbuild-conf"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sbuild-conf/"
description: "sbuild.conf – configuration file for sbuild"
---

<p>sbuild.conf – configuration file for sbuild</p> <h2>DESCRIPTION</h2>
<p><b>sbuild.conf</b> is a Perl script which is sourced by sbuild to permit configuration. It is run in a sandbox and restricted to setting a small number of variables, detailed below, which may be set to configure the behaviour of sbuild. Each variable has an internal name, shown in all caps, and a perl variable showing the default setting. Note that the internal name is not accessible within sbuild.conf; only the variable may be assigned. Also note that some of the defaults are set to be unique for each build, and so some of the defaults shown here are unique to the user and system used to build sbuild, and will be different for your system.</p>
<p>While sbuild permits many aspects of its behaviour to be configured, this should not normally be required. The defaults should be adequate for most uses, and should only be changed if you are doing something more advanced, or have specialist requirements.</p> <h2>CONFIGURATION</h2> <h3>Build environment</h3>
<dl> 
<dt><b>PATH</b></dt> 
<dd>STRING type. PATH to set when running dpkg-buildpackage.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--use-snapshot
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$path = '/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/games';
</p>
<dl> 
<dt><b>LD_LIBRARY_PATH</b></dt> 
<dd>STRING type. Library search path to use inside the chroot.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--use-snapshot
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$ld_library_path = undef;
</p> <h3>Build options</h3>
<dl> 
<dt><b>DISTRIBUTION</b></dt> 
<dd>STRING type. Default distribution. By default, no distribution is defined, and the user must specify it with the -d option. However, a default may be configured here if desired. Users must take care not to upload to the wrong distribution when this option is set, for example experimental packages will be built for upload to unstable when this is not what is required. In unshare mode, this setting controls how the chroot tarball is created as rules like $unshare_mmdebstrap_extra_args and $unshare_mmdebstrap_distro_mangle use the value of the distribution and not the chroot name.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>-d
<br/>
--dist
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$distribution = undef;
</p>
<dl> 
<dt><b>HOST_ARCH</b></dt> 
<dd>STRING type. Host architecture (Arch we are building for)</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--arch
<br/>
--host
</p>

<p>host_arch = ...;
</p>
<dl> 
<dt><b>BUILD_ARCH</b></dt> 
<dd>STRING type. Build architecture (Arch we are building on).</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--arch
<br/>
--build
</p>

<p>build_arch = ...;
</p>
<dl> 
<dt><b>BUILD_ARCH_ALL</b></dt> 
<dd>BOOL type. Build architecture: all packages by default.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--arch-all
<br/>
--no-arch-all
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$build_arch_all = undef;
</p>
<dl> 
<dt><b>BUILD_ARCH_ANY</b></dt> 
<dd>BOOL type. Build architecture: any packages by default.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--arch-any
<br/>
--no-arch-any
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$build_arch_any = 1;
</p>
<dl> 
<dt><b>BUILD_PROFILES</b></dt> 
<dd>STRING type. Build profiles. Separated by spaces. Defaults to the value of the DEB_BUILD_PROFILES environment variable when building natively and to the cross and nocheck profiles when cross-building.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--profiles
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$build_profiles = undef;
</p>
<dl> 
<dt><b>ENABLE_NETWORK</b></dt> 
<dd>STRING type. By default network access is blocked during build (only implemented for the unshare mode). This lifts the restriction.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--enable-network
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$enable_network = 0;
</p>
<dl> 
<dt><b>BUILD_ENV_CMND</b></dt> 
<dd>STRING type. This command is run with the dpkg-buildpackage command line passed to it (in the chroot, if doing a chrooted build). It is used by the sparc buildd (which is sparc64) to call the wrapper script that sets the environment to sparc (32-bit). It could be used for other build environment setup scripts. Note that this is superseded by schroot's 'command-prefix' option</dd>
<dd>Default:</dd></dl>

<p>$build_env_cmnd = '';
</p>
<dl> 
<dt><b>PGP_OPTIONS</b></dt> 
<dd>ARRAY:STRING type. Additional signing options for dpkg-buildpackage</dd>
<dd>Default:</dd></dl>

<p>$pgp_options = [
<br/> '-us',
<br/> '-uc'
<br/> ];
</p>
<dl> 
<dt><b>TOOLCHAIN_REGEX</b></dt> 
<dd>ARRAY:STRING type. Regular expressions identifying toolchain packages. Note that for backward compatibility, this is also settable using the array @toolchain_regex (deprecated), rather than an array reference.</dd>
<dd>Default:</dd></dl>

<p>$toolchain_regex = [
<br/> 'binutils$',
<br/> 'dpkg-dev$',
<br/> 'gcc-[\d.]+$',
<br/> 'g\+\+-[\d.]+$',
<br/> 'libstdc\+\+',
<br/> 'libc[\d.]+-dev$',
<br/> 'linux-kernel-headers$',
<br/> 'linux-libc-dev$',
<br/> 'gnumach-dev$',
<br/> 'hurd-dev$',
<br/> 'kfreebsd-kernel-headers$'
<br/> ];
</p>
<dl> 
<dt><b>CLEAN_APT_CACHE</b></dt> 
<dd>BOOL type. Run apt-get distclean before the build to clean the apt package cache if the command is available. This makes sure that the build environment is not polluted by extra information but means that you need to run apt update before manually installing packages for debugging. You can disable this to save the extra call but remember to not use the information from the apt cache. Also note that this silently fails when the command is not available to be compatible with older releases.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--apt-distclean
<br/>
--no-apt-distclean
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$clean_apt_cache = 1;
</p>
<dl> 
<dt><b>CHECK_SPACE</b></dt> 
<dd>BOOL type. Check free disk space prior to starting a build. sbuild requires the free space to be at least twice the size of the unpacked sources to allow a build to proceed. Can be disabled to allow building if space is very limited, but the threshold to abort a build has been exceeded despite there being sufficient space for the build to complete.</dd>
<dd>Default:</dd></dl>

<p>$check_space = 1;
</p>
<dl> 
<dt><b>BUILD_PATH</b></dt> 
<dd>STRING type. This option allows one to specify a custom path where the package is built inside the chroot. The sbuild user in the chroot must have permissions to create the path. Common writable locations are subdirectories of /tmp or /build. Using /tmp might be dangerous, because (depending on the chroot backend) the /tmp inside the chroot might be a world writable location that can be accessed by processes outside the chroot. The directory /build can only be accessed by the sbuild user and group and should be a safe location. The buildpath must be an empty directory because the last component of the path will be removed after the build is finished. Notice that depending on the chroot backend (see CHROOT_MODE), some locations inside the chroot might be bind mounts that are shared with other sbuild instances. You must avoid using these shared locations as the build path or otherwise concurrent runs of sbuild will likely fail. With the default schroot chroot backend, the directory /build is shared between multiple schroot sessions. You can change this behaviour in /etc/schroot/sbuild/fstab. The behaviour of other chroot backends will vary. To let sbuild choose a random build location of the format /build/packagename-XXXXXX/packagename-version/ where XXXXXX is a random ascii string, set this variable to the empty string.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--build-path
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$build_path = '/build/reproducible-path';
</p>
<dl> 
<dt><b>DSC_DIR</b></dt> 
<dd>STRING type. By default the package is built in a path of the following format /build/packagename-XXXXXX/packagename-version/ where packagename-version are replaced by the values in debian/changelog. This option allows one to specify a custom packagename-version path where the package is built inside the chroot. This is useful to specify a static path for different versions for example for ccache.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--dsc-dir
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$dsc_dir = undef;
</p>
<dl> 
<dt><b>FORCE_ORIG_SOURCE</b></dt> 
<dd>BOOL type. By default, the -s option only includes the .orig.tar.gz when needed (i.e. when the Debian revision is 0 or 1). By setting this option to 1, the .orig.tar.gz will always be included when -s is used.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--force-orig-source
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$force_orig_source = 0;
</p>
<dl> 
<dt><b>BUILD_SOURCE</b></dt> 
<dd>BOOL type. By default, do not build a source package (binary only build). Set to 1 to force creation of a source package, but note that this is inappropriate for binary NMUs, where the option will always be disabled.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>-s
<br/>
--source
<br/>
--no-source
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$build_source = 0;
</p>
<dl> 
<dt><b>BIN_NMU</b></dt> 
<dd>STRING type. Binary NMU changelog entry.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--make-binNMU
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$bin_nmu = undef;
</p>
<dl> 
<dt><b>BIN_NMU_VERSION</b></dt> 
<dd>STRING type. Binary NMU version number.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--binNMU
<br/>
--make-binNMU
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$bin_nmu_version = undef;
</p>
<dl> 
<dt><b>BIN_NMU_TIMESTAMP</b></dt> 
<dd>STRING type. Binary NMU timestamp. It can be conveyed in several ways. An integer prefixed with a plus sign is considered a Unix time. The special value &quot;now&quot; is interpreted as the current time. The special value &quot;increment&quot; deterministically computes a timestamp from the NMU version and the last sourceful changelog timestamp. Any other value should be a string in the format compatible with Debian changelog entries (i.e. as it is generated by date -R). The &quot;increment&quot; special value is used by default.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--binNMU-timestamp
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$bin_nmu_timestamp = 'increment';
</p>
<dl> 
<dt><b>APPEND_TO_VERSION</b></dt> 
<dd>STRING type. Suffix to append to version number. May be useful for derivative distributions.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--append-to-version
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$append_to_version = undef;
</p>
<dl> 
<dt><b>BIN_NMU_CHANGELOG</b></dt> 
<dd>STRING type. The content of a binary-only changelog entry. Leading and trailing newlines will be stripped.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--binNMU-changelog
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$bin_nmu_changelog = undef;
</p>
<dl> 
<dt><b>GCC_SNAPSHOT</b></dt> 
<dd>BOOL type. Build using current GCC snapshot?</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--use-snapshot
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$gcc_snapshot = 0;
</p>
<dl> 
<dt><b>CLEAN_SOURCE</b></dt> 
<dd>BOOL type. When running sbuild from within an unpacked source tree, run the 'clean' target before generating the source package. This might require some of the build dependencies necessary for running the 'clean' target to be installed on the host machine. Only disable if you start from a clean checkout and you know what you are doing.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--clean-source
<br/>
--no-clean-source
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$clean_source = 1;
</p>
<dl> 
<dt><b>SOURCE_ONLY_CHANGES</b></dt> 
<dd>BOOL type. Also produce a changes file suitable for a source-only upload.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--source-only-changes
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$source_only_changes = 0;
</p>
<dl> 
<dt><b>BUILD_AS_ROOT_WHEN_NEEDED</b></dt> 
<dd>BOOL type. Build packages as root when Rules-Requires-Root: binary-targets.</dd>
<dd>Default:</dd></dl>

<p>$build_as_root_when_needed = 0;
</p> <h3>Build timeouts</h3>
<dl> 
<dt><b>STALLED_PKG_TIMEOUT</b></dt> 
<dd>NUMERIC type. Time (in minutes) of inactivity after which a build is terminated. Activity is measured by output to the log file.</dd>
<dd>Default:</dd></dl>

<p>$stalled_pkg_timeout = 150;
</p>
<dl> 
<dt><b>MAX_LOCK_TRYS</b></dt> 
<dd>NUMERIC type. Number of times to try waiting for a lock.</dd>
<dd>Default:</dd></dl>

<p>$max_lock_trys = 120;
</p>
<dl> 
<dt><b>LOCK_INTERVAL</b></dt> 
<dd>NUMERIC type. Lock wait interval (seconds). Maximum wait time is (max_lock_trys x lock_interval).</dd>
<dd>Default:</dd></dl>

<p>$lock_interval = 5;
</p>
<dl> 
<dt><b>INDIVIDUAL_STALLED_PKG_TIMEOUT</b></dt> 
<dd>HASH:NUMERIC type. Some packages may exceed the general timeout (e.g. redirecting output to a file) and need a different timeout. This has is a mapping between source package name and timeout. Note that for backward compatibility, this is also settable using the hash %individual_stalled_pkg_timeout (deprecated) , rather than a hash reference.</dd>
<dd>Example:</dd></dl>

<p>$individual_stalled_pkg_timeout-&gt;{'llvm-toolchain-3.8'} = 300;
<br/>
$individual_stalled_pkg_timeout-&gt;{'kicad-packages3d'} = 90;
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$individual_stalled_pkg_timeout = {};
</p> <h3>Build validation</h3>
<dl> 
<dt><b>LINTIAN</b></dt> 
<dd>STRING type. Path to lintian binary</dd>
<dd>Default:</dd></dl>

<p>$lintian = 'lintian';
</p>
<dl> 
<dt><b>RUN_LINTIAN</b></dt> 
<dd>BOOL type. Run lintian?</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--run-lintian
<br/>
--no-run-lintian
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$run_lintian = 1;
</p>
<dl> 
<dt><b>LINTIAN_OPTIONS</b></dt> 
<dd>ARRAY:STRING type. Options to pass to lintian. Each option is a separate arrayref element. For example, ['-i', '-v'] to add -i and -v.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--lintian-opt
<br/>
--lintian-opts
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$lintian_opts = [];
</p>
<dl> 
<dt><b>LINTIAN_REQUIRE_SUCCESS</b></dt> 
<dd>BOOL type. Let sbuild fail if lintian fails.</dd>
<dd>Default:</dd></dl>

<p>$lintian_require_success = 0;
</p>
<dl> 
<dt><b>PIUPARTS</b></dt> 
<dd>STRING type. Path to piuparts binary</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--piuparts-opt
<br/>
--piuparts-opts
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$piuparts = 'piuparts';
</p>
<dl> 
<dt><b>RUN_PIUPARTS</b></dt> 
<dd>BOOL type. Run piuparts</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--run-piuparts
<br/>
--no-run-piuparts
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$run_piuparts = 0;
</p>
<dl> 
<dt><b>PIUPARTS_OPTIONS</b></dt> 
<dd>ARRAY:STRING type. Options to pass to piuparts. Each option is a separate arrayref element. For example, ['-b', '&lt;chroot_tarball&gt;'] to add -b and &lt;chroot_tarball&gt;.</dd>
<dd>Default:</dd></dl>

<p>$piuparts_opts = undef;
</p>
<dl> 
<dt><b>PIUPARTS_ROOT_ARGS</b></dt> 
<dd>ARRAY:STRING type. Preceding arguments to launch piuparts as root. With the default value (the empty array) &quot;sudo --&quot; will be used as a prefix unless sbuild is run in unshare mode. If the first element in the array is the empty string, no prefixing will be done. If the value is a scalar, it will be prefixed by that string. If the scalar is an empty string, no prefixing will be done.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--piuparts-root-arg
<br/>
--piuparts-root-args
</p>
<dl> 
 
<dd>Example:</dd>
</dl>

<p># prefix with &quot;sudo --&quot;:
<br/>
$piuparts_root_args = [];
<br/>
$piuparts_root_args = ['sudo', '--'];
<br/>
# prefix with &quot;env&quot;:
<br/>
$piuparts_root_args = ['env'];
<br/>
$piuparts_root_args = 'env';
<br/>
# prefix with nothing:
<br/>
$piuparts_root_args = '';
<br/>
$piuparts_root_args = [''];
<br/>
$piuparts_root_args = ['', 'whatever'];
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$piuparts_root_args = [];
</p>
<dl> 
<dt><b>PIUPARTS_REQUIRE_SUCCESS</b></dt> 
<dd>BOOL type. Let sbuild fail if piuparts fails.</dd>
<dd>Default:</dd></dl>

<p>$piuparts_require_success = 0;
</p>
<dl> 
<dt><b>AUTOPKGTEST</b></dt> 
<dd>STRING type. Path to autopkgtest binary</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--autopkgtest-opt
<br/>
--autopkgtest-opts
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$autopkgtest = 'autopkgtest';
</p>
<dl> 
<dt><b>RUN_AUTOPKGTEST</b></dt> 
<dd>BOOL type. Run autopkgtest</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--run-autopkgtest
<br/>
--no-run-autopkgtest
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$run_autopkgtest = 0;
</p>
<dl> 
<dt><b>AUTOPKGTEST_OPTIONS</b></dt> 
<dd>ARRAY:STRING type. Options to pass to autopkgtest. Each option is a separate arrayref element. For example, ['-b', '&lt;chroot_tarball&gt;'] to add -b and &lt;chroot_tarball&gt;.</dd>
<dd>Default:</dd></dl>

<p>$autopkgtest_opts = undef;
</p>
<dl> 
<dt><b>AUTOPKGTEST_ROOT_ARGS</b></dt> 
<dd>ARRAY:STRING type. Preceding arguments to launch autopkgtest as root. With the default value (the empty array) &quot;sudo --&quot; will be used as a prefix unless sbuild is run in unshare mode. If the first element in the array is the empty string, no prefixing will be done. If the value is a scalar, it will be prefixed by that string. If the scalar is an empty string, no prefixing will be done.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--autopkgtest-root-arg
<br/>
--autopkgtest-root-args
</p>
<dl> 
 
<dd>Example:</dd>
</dl>

<p># prefix with &quot;sudo --&quot;:
<br/>
$autopkgtest_root_args = [];
<br/>
$autopkgtest_root_args = ['sudo', '--'];
<br/>
# prefix with &quot;env&quot;:
<br/>
$autopkgtest_root_args = ['env'];
<br/>
$autopkgtest_root_args = 'env';
<br/>
# prefix with nothing:
<br/>
$autopkgtest_root_args = '';
<br/>
$autopkgtest_root_args = [''];
<br/>
$autopkgtest_root_args = ['', 'whatever'];
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$autopkgtest_root_args = [];
</p>
<dl> 
<dt><b>AUTOPKGTEST_REQUIRE_SUCCESS</b></dt> 
<dd>BOOL type. Let sbuild fail if autopkgtest fails.</dd>
<dd>Default:</dd></dl>

<p>$autopkgtest_require_success = 0;
</p> <h3>Chroot options</h3>
<dl> 
<dt><b>CHROOT</b></dt> 
<dd>STRING type. Default chroot (defaults to distribution[-arch][-sbuild]). In unshare mode, this setting is used to decide the name of the tarball in ~/.cache/sbuild. This setting does not influence what options are used to create the chroot in unshare mode (unless as the very last fallback for $unshare_mmdebstrap_extra_args). Use the distribution name (either in debian/changelog or by using --dist) for that.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>-c
<br/>
--chroot
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$chroot = undef;
</p>
<dl> 
<dt><b>PACKAGE_CHECKLIST</b></dt> 
<dd>STRING type. Where to store list currently installed packages inside chroot</dd>
<dd>Default:</dd></dl>

<p>$package_checklist = '/var/lib/sbuild/package-checklist';
</p>
<dl> 
<dt><b>PURGE_BUILD_DEPS</b></dt> 
<dd>STRING type. When to purge the build dependencies after a build; possible values are &quot;never&quot;, &quot;successful&quot;, and &quot;always&quot;</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>-p
<br/>
--purge
<br/>
--purge-deps
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$purge_build_deps = 'always';
</p>
<dl> 
<dt><b>PURGE_BUILD_DIRECTORY</b></dt> 
<dd>STRING type. When to purge the build directory after a build; possible values are &quot;never&quot;, &quot;successful&quot;, and &quot;always&quot;</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>-p
<br/>
--purge
<br/>
--purge-build
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$purge_build_directory = 'always';
</p>
<dl> 
<dt><b>PURGE_SESSION</b></dt> 
<dd>STRING type. Purge the schroot session following a build. This is useful in conjunction with the --purge and --purge-deps options when using snapshot chroots, since by default the snapshot will be deleted. Possible values are &quot;always&quot; (default), &quot;never&quot;, and &quot;successful&quot;</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>-p
<br/>
--purge
<br/>
--purge-session
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$purge_session = 'always';
</p>
<dl> 
<dt><b>CHROOT_MODE</b></dt> 
<dd>STRING type. Mechanism to use for chroot virtualisation. Possible value are &quot;schroot&quot;, &quot;sudo&quot;, &quot;autopkgtest&quot; and &quot;unshare&quot; (default).</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--chroot-mode
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$chroot_mode = undef;
</p>
<dl> 
<dt><b>CHROOT_ALIASES</b></dt> 
<dd>HASH:STRING type. A mapping of distribution names to their aliases which will be used to look up chroots. This is similar to the &quot;aliases&quot; schroot configuration option. With the unshare backend, this has a similar effect as placing a symlink into ~/.cache/sbuild. Use the $unshare_mmdebstrap_distro_mangle option instead of this option if you want to declare a mapping from an &quot;overlay&quot; distribution (like experimental or backcports) to its base. This option is a hash because the order of its entries does not matter. Note, that if you are using unshare mode, you might still need an entry in $unshare_mmdebstrap_distro_mangle in addition to an entry in this option because this option only influences the chroot lookup. The distribution name passed to mmdebstrap is not influenced by this option.</dd>
<dd>Default:</dd></dl>

<p>$chroot_aliases = {
<br/> 'UNRELEASED' =&gt; 'unstable',
<br/> 'rc-buggy' =&gt; 'experimental'
<br/> };
</p>
<dl> 
<dt><b>CHROOT_SPLIT</b></dt> 
<dd>BOOL type. Run in split mode? In split mode, apt-get and dpkg are run on the host system, rather than inside the chroot.</dd>
<dd>Default:</dd></dl>

<p>$chroot_split = 0;
</p>
<dl> 
<dt><b>CHROOT_SETUP_SCRIPT</b></dt> 
<dd>STRING type. Script to run to perform custom setup tasks in the chroot.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--setup-hook
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$chroot_setup_script = undef;
</p>
<dl> 
<dt><b>APT_CLEAN</b></dt> 
<dd>BOOL type. APT clean. 1 to enable running &quot;apt-get clean&quot; at the start of each build, or 0 to disable.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--apt-clean
<br/>
--no-apt-clean
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$apt_clean = 0;
</p>
<dl> 
<dt><b>APT_KEEP_DOWNLOADED_PACKAGES</b></dt> 
<dd>BOOL type. Keep downloaded packages in cache by APT. Controls APT::Keep-Downloaded-Packages option used when downloading dependencies. This option only makes sense if /var/cache/apt/archive inside the chroot is made persistent between multiple sbuild invocations. 1 to keep downloaded packages in cache, or 0 to delete them after installation.</dd>
<dd>Default:</dd></dl>

<p>$apt_keep_downloaded_packages = 0;
</p>
<dl> 
<dt><b>APT_UPDATE</b></dt> 
<dd>BOOL type. APT update. 1 to enable running &quot;apt-get update&quot; at the start of each build, or 0 to disable. This option only applies to the default repositories of the chroot: the internal sbuild apt repository, the repository for extra packages (see EXTRA_PACKAGES) and any repositories set via EXTRA_REPOSITORIES are always updated. It is not recommended to set this option to 0 because you should build using the latest available packages in each distribution. If you do disable updates you need to ensure that the chroot contains downloaded package lists or apt will be unable to install any packages. If you are using the unshare chroot mode you can add &quot;--skip=cleanup/apt/lists&quot; to UNSHARE_MMDEBSTRAP_EXTRA_ARGS to retain the package lists inside the chroot taball.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--apt-update
<br/>
--no-apt-update
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$apt_update = 1;
</p>
<dl> 
<dt><b>APT_UPGRADE</b></dt> 
<dd>BOOL type. APT upgrade. 1 to enable running &quot;apt-get upgrade&quot; at the start of each build, or 0 to disable.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--apt-upgrade
<br/>
--no-apt-upgrade
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$apt_upgrade = 0;
</p>
<dl> 
<dt><b>APT_DISTUPGRADE</b></dt> 
<dd>BOOL type. APT distupgrade. 1 to enable running &quot;apt-get dist-upgrade&quot; at the start of each build, or 0 to disable.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--apt-distupgrade
<br/>
--no-apt-distupgrade
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$apt_distupgrade = 1;
</p>
<dl> 
<dt><b>APT_ALLOW_UNAUTHENTICATED</b></dt> 
<dd>BOOL type. Force APT to accept unauthenticated packages. By default, unauthenticated packages are not allowed. This is to keep the build environment secure, using <a href="/docs/linux/man/8-apt-secure/">apt-secure</a>(8). By setting this to 1, APT::Get::AllowUnauthenticated is set to &quot;true&quot; when running apt-get. This is disabled by default: only enable it if you know what you are doing.</dd>
<dd>Default:</dd></dl>

<p>$apt_allow_unauthenticated = 0;
</p>
<dl> 
<dt><b>EXTERNAL_COMMANDS</b></dt> 
<dd>HASH:ARRAY:STRING type. External commands to run at various stages of a build. Commands are held in a hash of arrays of arrays data structure. There is no equivalent for the --anything-failed-commands command line option. All percent escapes mentioned in the sbuild man page can be used.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--setup-hook
<br/>
--pre-build-commands
<br/>
--chroot-setup-commands
<br/>
--chroot-update-failed-commands
<br/>
--build-deps-failed-commands
<br/>
--build-failed-commands
<br/>
--anything-failed-commands
<br/>
--starting-build-commands
<br/>
--finished-build-commands
<br/>
--chroot-cleanup-commands
<br/>
--post-build-commands
<br/>
--post-build-failed-commands
</p>
<dl> 
 
<dd>Example:</dd>
</dl>

<p># general format
<br/>
$external_commands = {
<br/> &quot;pre-build-commands&quot; =&gt; [
<br/> ['foo', 'arg1', 'arg2'],
<br/> ['bar', 'arg1', 'arg2', 'arg3'],
<br/> ],
<br/> &quot;chroot-setup-commands&quot; =&gt; [
<br/> ['foo', 'arg1', 'arg2'],
<br/> ['bar', 'arg1', 'arg2', 'arg3'],
<br/> ],
<br/> &quot;chroot-update-failed-commands&quot; =&gt; [
<br/> ['foo', 'arg1', 'arg2'],
<br/> ['bar', 'arg1', 'arg2', 'arg3'],
<br/> ],
<br/> &quot;build-deps-failed-commands&quot; =&gt; [
<br/> ['foo', 'arg1', 'arg2'],
<br/> ['bar', 'arg1', 'arg2', 'arg3'],
<br/> ],
<br/> &quot;build-failed-commands&quot; =&gt; [
<br/> ['foo', 'arg1', 'arg2'],
<br/> ['bar', 'arg1', 'arg2', 'arg3'],
<br/> ],
<br/> &quot;starting-build-commands&quot; =&gt; [
<br/> ['foo', 'arg1', 'arg2'],
<br/> ['bar', 'arg1', 'arg2', 'arg3'],
<br/> ],
<br/> &quot;finished-build-commands&quot; =&gt; [
<br/> ['foo', 'arg1', 'arg2'],
<br/> ['bar', 'arg1', 'arg2', 'arg3'],
<br/> ],
<br/> &quot;chroot-cleanup-commands&quot; =&gt; [
<br/> ['foo', 'arg1', 'arg2'],
<br/> ['bar', 'arg1', 'arg2', 'arg3'],
<br/> ],
<br/> &quot;post-build-commands&quot; =&gt; [
<br/> ['foo', 'arg1', 'arg2'],
<br/> ['bar', 'arg1', 'arg2', 'arg3'],
<br/> ],
<br/> &quot;post-build-failed-commands&quot; =&gt; [
<br/> ['foo', 'arg1', 'arg2'],
<br/> ['bar', 'arg1', 'arg2', 'arg3'],
<br/> ],
<br/>
};
<br/>
# the equivalent of specifying --anything-failed-commands=%SBUILD_SHELL on the
<br/>
# command line
<br/>
$external_commands = {
<br/> &quot;chroot-update-failed-commands&quot; =&gt; [ [ '%SBUILD_SHELL' ] ],
<br/> &quot;build-deps-failed-commands&quot; =&gt; [ [ '%SBUILD_SHELL' ] ],
<br/> &quot;build-failed-commands&quot; =&gt; [ [ '%SBUILD_SHELL' ] ],
<br/> &quot;post-build-failed-commands&quot; =&gt; [ [ '%SBUILD_SHELL' ] ],
<br/>
};
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$external_commands = {
<br/> 'build-deps-failed-commands' =&gt; [],
<br/> 'build-failed-commands' =&gt; [],
<br/> 'chroot-cleanup-commands' =&gt; [],
<br/> 'chroot-setup-commands' =&gt; [],
<br/> 'chroot-update-failed-commands' =&gt; [],
<br/> 'finished-build-commands' =&gt; [],
<br/> 'post-build-commands' =&gt; [],
<br/> 'pre-build-commands' =&gt; [],
<br/> 'starting-build-commands' =&gt; []
<br/> };
</p>
<dl> 
<dt><b>LOG_EXTERNAL_COMMAND_OUTPUT</b></dt> 
<dd>BOOL type. Log standard output of commands run by sbuild?</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--log-external-command-output
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$log_external_command_output = 1;
</p>
<dl> 
<dt><b>LOG_EXTERNAL_COMMAND_ERROR</b></dt> 
<dd>BOOL type. Log standard error of commands run by sbuild?</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--log-external-command-error
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$log_external_command_error = 1;
</p>
<dl> 
<dt><b>PURGE_EXTRA_PACKAGES</b></dt> 
<dd>BOOL type. Try to remove all additional packages that are not strictly required for the build right after build dependencies were installed. This currently works best with the aspcud resolver. The apt resolver will not make as much effort to remove all unneeded packages and will keep all providers of a virtual package and all packages from any dependency alternative that happen to be installed. The aptitude and xapt resolver do not implement this feature yet. The removed packages are not yet added again after the build finished. This can have undesirable side effects like lintian not working (because there is no apt to install its dependencies) or bare chroots becoming totally unusable after apt was removed from them. Thus, this option should only be used with throw-away chroots like schroot provides them where the original state is automatically restored after each build.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--purge-extra-packages
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$purge_extra_packages = 0;
</p> <h3>Chroot options (unshare)</h3>
<dl> 
<dt><b>UNSHARE_TMPDIR_TEMPLATE</b></dt> 
<dd>STRING type. Template used to create the temporary unpack directory for the unshare chroot mode. Uses $TMPDIR if set and /tmp otherwise. In unshare mode, all components of the path need to be accessible by the unshared user (world execute permissions). In unshare mode, the unshared user needs to have write permissions to this directory.</dd>
<dd>Example:</dd></dl>

<p># Choose /var/tmp if /tmp is too small
<br/>
$unshare_tmpdir_template = '/var/tmp/tmp.sbuild.XXXXXXXXXX';
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$unshare_tmpdir_template = '/tmp/tmp.sbuild.XXXXXXXXXX';
</p>
<dl> 
<dt><b>UNSHARE_BIND_MOUNTS</b></dt> 
<dd>ARRAY type. Bind mount directories from the outside to a mountpoint inside the chroot in unshare mode.</dd>
<dd>Example:</dd></dl>

<p>$unshare_bind_mounts = [ { directory =&gt; &quot;/home/path/outside&quot;, mountpoint =&gt; &quot;/path/inside&quot; } ];
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$unshare_bind_mounts = [];
</p>
<dl> 
<dt><b>UNSHARE_MMDEBSTRAP_AUTO_CREATE</b></dt> 
<dd>BOOL type. This is an experimental feature. In unshare mode, if the desired chroot tarball does not exist or if it is too old (see UNSHARE_MMDEBSTRAP_MAX_AGE), run mmdebstrap to create a new chroot that will be used for the build. Refer to UNSHARE_MMDEBSTRAP_EXTRA_ARGS to learn how to customize the mmdebstrap invocation for your chroots.</dd>
<dd>Default:</dd></dl>

<p>$unshare_mmdebstrap_auto_create = 1;
</p>
<dl> 
<dt><b>MMDEBSTRAP</b></dt> 
<dd>STRING type. Path to mmdebstrap binary</dd>
<dd>Default:</dd></dl>

<p>$mmdebstrap = 'mmdebstrap';
</p>
<dl> 
<dt><b>UNSHARE_MMDEBSTRAP_KEEP_TARBALL</b></dt> 
<dd>BOOL type. This is an experimental feature. In unshare mode and only if UNSHARE_MMDEBSTRAP_AUTO_CREATE is true, write the created tarball back to its appropriate location in ~/.cache/sbuild/${release}-${arch}.tar. If a chroot tarball was given explicitly by passing a path with the --chroot option, that chroot will never be updated by sbuild. But if the chroot tarball was outdated (see UNSHARE_MMDEBSTRAP_MAX_AGE), it will still get re-created and used but not saved back to the given path.</dd>
<dd>Default:</dd></dl>

<p>$unshare_mmdebstrap_keep_tarball = 0;
</p>
<dl> 
<dt><b>UNSHARE_MMDEBSTRAP_EXTRA_ARGS</b></dt> 
<dd>HASH:STRING type. This is an experimental feature. In unshare mode, when mmdebstrap is run because UNSHARE_MMDEBSTRAP_AUTO_CREATE was set to true, pass these extra arguments to the mmdebstrap invocation. The option array is given as key/value pairs. Each key will be matched against strings created from sbuild configuration variables, namely: DISTRIBUTION, DISTRIBUTION-BUILD_ARCH, DISTRIBUTION-BUILD_ARCH-HOST_ARCH as well as against the name of the chroot itself (defined if you use --chroot). If a key matches one of these strings, the value, containing extra mmdebstrap arguments is appended to the mmdebstrap argument list. A key can be a plain string, in which case glob-style expressions can be used. If the key is a plain string, it has to fully match. If the key is a plain string, percentage escapes %a and %r will be replaced by host architecture and distribution of the current build, respectively. A key can also be a precompiled qr// regular expression but match groups cannot be referenced in the extra arguments. The value is an array of extra arguments which are appended to the end of the mmdebstrap exec array.</dd>
<dd>Example:</dd></dl>

<p>
<br/>
$unshare_mmdebstrap_extra_args = [
<br/> &quot;*-%a-arm64&quot; =&gt; [ ... ] # options for cross-builds with arm64 as the host architecture
<br/> &quot;debcargo-unstable-%a&quot; =&gt; [&quot;--include=dh-cargo,cargo&quot;], # %a will be replaced by the host architecture
<br/> &quot;ubuntu-*&quot; =&gt; [ &quot;--components=main,universe,multiverse&quot; ], # add universe and multiverse for ubuntu
<br/> &quot;/srv/custom-chroot.tar&quot; =&gt; [ &quot;--variant=apt&quot;, --arch=&quot;i386,ppc64el&quot; ],
<br/> qr/(jessie|stretch)-amd64/ =&gt; [ ... ] # do something special for jessie and stretch
<br/> &quot;{jessie,stretch}-amd64&quot; =&gt; [ ... ] # the same as above but with a glob instead of a regex
<br/>
];
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$unshare_mmdebstrap_extra_args = [
<br/> qr/^(.*)-(backports|backports-sloppy|proposed-updates|updates)$/,
<br/> [
<br/> '--setup-hook=echo &quot;deb http://deb.debian.org/debian %r main&quot; &gt; &quot;$1&quot;/etc/apt/sources.list.d/%r.list'
<br/> ],
<br/> qr/^(experimental|rc-buggy)$/,
<br/> [
<br/> '--setup-hook=echo &quot;deb http://deb.debian.org/debian %r main&quot; &gt; &quot;$1&quot;/etc/apt/sources.list.d/%r.list'
<br/> ],
<br/> qr/^unreleased$/,
<br/> [
<br/> '--setup-hook=echo &quot;deb http://deb.debian.org/debian-ports %r main&quot; &gt; &quot;$1&quot;/etc/apt/sources.list.d/%r.list'
<br/> ],
<br/> 'resolute-backports',
<br/> [
<br/> '--components=main,universe',
<br/> '--include=ca-certificates',
<br/> '--setup-hook=echo &quot;deb [signed-by=/usr/share/keyrings/ubuntu-archive-keyring.gpg] https://snapshot.ubuntu.com/ubuntu resolute-backports main universe&quot; &gt; &quot;$1&quot;/etc/apt/sources.list.d/backports.list'
<br/> ],
<br/> 'jammy-proposed',
<br/> [
<br/> '--components=main,universe',
<br/> '--include=ca-certificates',
<br/> '--setup-hook=echo &quot;deb [signed-by=/usr/share/keyrings/ubuntu-archive-keyring.gpg] https://snapshot.ubuntu.com/ubuntu jammy-proposed main universe&quot; &gt; &quot;$1&quot;/etc/apt/sources.list.d/proposed.list',
<br/> '--aptopt=APT::Default-Release &quot;jammy&quot;;'
<br/> ],
<br/> 'questing-security',
<br/> [
<br/> '--components=main,universe',
<br/> '--setup-hook=sed -i /-updates/d &quot;$1&quot;/etc/apt/sources.list'
<br/> ],
<br/> 'stonking-backports',
<br/> [
<br/> '--components=main,universe',
<br/> '--include=ca-certificates',
<br/> '--setup-hook=echo &quot;deb [signed-by=/usr/share/keyrings/ubuntu-archive-keyring.gpg] https://snapshot.ubuntu.com/ubuntu stonking-backports main universe&quot; &gt; &quot;$1&quot;/etc/apt/sources.list.d/backports.list'
<br/> ],
<br/> 'noble-security',
<br/> [
<br/> '--components=main,universe',
<br/> '--setup-hook=sed -i /-updates/d &quot;$1&quot;/etc/apt/sources.list'
<br/> ],
<br/> 'jammy',
<br/> [
<br/> '--components=main,universe'
<br/> ],
<br/> 'resolute-security',
<br/> [
<br/> '--components=main,universe',
<br/> '--setup-hook=sed -i /-updates/d &quot;$1&quot;/etc/apt/sources.list'
<br/> ],
<br/> 'noble-backports',
<br/> [
<br/> '--components=main,universe',
<br/> '--include=ca-certificates',
<br/> '--setup-hook=echo &quot;deb [signed-by=/usr/share/keyrings/ubuntu-archive-keyring.gpg] https://snapshot.ubuntu.com/ubuntu noble-backports main universe&quot; &gt; &quot;$1&quot;/etc/apt/sources.list.d/backports.list'
<br/> ],
<br/> 'questing-backports',
<br/> [
<br/> '--components=main,universe',
<br/> '--include=ca-certificates',
<br/> '--setup-hook=echo &quot;deb [signed-by=/usr/share/keyrings/ubuntu-archive-keyring.gpg] https://snapshot.ubuntu.com/ubuntu questing-backports main universe&quot; &gt; &quot;$1&quot;/etc/apt/sources.list.d/backports.list'
<br/> ],
<br/> 'stonking-security',
<br/> [
<br/> '--components=main,universe',
<br/> '--setup-hook=sed -i /-updates/d &quot;$1&quot;/etc/apt/sources.list'
<br/> ],
<br/> 'questing-proposed',
<br/> [
<br/> '--components=main,universe',
<br/> '--include=ca-certificates',
<br/> '--setup-hook=echo &quot;deb [signed-by=/usr/share/keyrings/ubuntu-archive-keyring.gpg] https://snapshot.ubuntu.com/ubuntu questing-proposed main universe&quot; &gt; &quot;$1&quot;/etc/apt/sources.list.d/proposed.list',
<br/> '--aptopt=APT::Default-Release &quot;questing&quot;;'
<br/> ],
<br/> 'noble-proposed',
<br/> [
<br/> '--components=main,universe',
<br/> '--include=ca-certificates',
<br/> '--setup-hook=echo &quot;deb [signed-by=/usr/share/keyrings/ubuntu-archive-keyring.gpg] https://snapshot.ubuntu.com/ubuntu noble-proposed main universe&quot; &gt; &quot;$1&quot;/etc/apt/sources.list.d/proposed.list',
<br/> '--aptopt=APT::Default-Release &quot;noble&quot;;'
<br/> ],
<br/> 'resolute',
<br/> [
<br/> '--components=main,universe'
<br/> ],
<br/> 'jammy-security',
<br/> [
<br/> '--components=main,universe',
<br/> '--setup-hook=sed -i /-updates/d &quot;$1&quot;/etc/apt/sources.list'
<br/> ],
<br/> 'stonking',
<br/> [
<br/> '--components=main,universe'
<br/> ],
<br/> 'noble',
<br/> [
<br/> '--components=main,universe'
<br/> ],
<br/> 'questing',
<br/> [
<br/> '--components=main,universe'
<br/> ],
<br/> 'resolute-proposed',
<br/> [
<br/> '--components=main,universe',
<br/> '--include=ca-certificates',
<br/> '--setup-hook=echo &quot;deb [signed-by=/usr/share/keyrings/ubuntu-archive-keyring.gpg] https://snapshot.ubuntu.com/ubuntu resolute-proposed main universe&quot; &gt; &quot;$1&quot;/etc/apt/sources.list.d/proposed.list',
<br/> '--aptopt=APT::Default-Release &quot;resolute&quot;;'
<br/> ],
<br/> 'jammy-backports',
<br/> [
<br/> '--components=main,universe',
<br/> '--include=ca-certificates',
<br/> '--setup-hook=echo &quot;deb [signed-by=/usr/share/keyrings/ubuntu-archive-keyring.gpg] https://snapshot.ubuntu.com/ubuntu jammy-backports main universe&quot; &gt; &quot;$1&quot;/etc/apt/sources.list.d/backports.list'
<br/> ],
<br/> 'stonking-proposed',
<br/> [
<br/> '--components=main,universe',
<br/> '--include=ca-certificates',
<br/> '--setup-hook=echo &quot;deb [signed-by=/usr/share/keyrings/ubuntu-archive-keyring.gpg] https://snapshot.ubuntu.com/ubuntu stonking-proposed main universe&quot; &gt; &quot;$1&quot;/etc/apt/sources.list.d/proposed.list',
<br/> '--aptopt=APT::Default-Release &quot;stonking&quot;;'
<br/> ]
<br/> ];
</p>
<dl> 
<dt><b>UNSHARE_MMDEBSTRAP_ENV_CMD</b></dt> 
<dd>ARRAY type. This is an experimental feature. In unshare mode, when mmdebstrap is used to create the chroot environment, prefix that command with this option array.</dd>
<dd>Example:</dd></dl>

<p>$unshare_mmdebstrap_env_cmd = [ &quot;env&quot;, &quot;TMPDIR=/dev/shm/&quot; ];
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$unshare_mmdebstrap_env_cmd = [];
</p>
<dl> 
<dt><b>UNSHARE_MMDEBSTRAP_MAX_AGE</b></dt> 
<dd>NUMERIC type. This is an experimental feature. In unshare mode, with UNSHARE_MMDEBSTRAP_AUTO_CREATE=1, consider tarballs as outdated if they are older than the number of seconds given by this option. A negative value completely disables this check.</dd>
<dd>Default:</dd></dl>

<p>$unshare_mmdebstrap_max_age = 604800;
</p>
<dl> 
<dt><b>UNSHARE_MMDEBSTRAP_DISTRO_MANGLE</b></dt> 
<dd>ARRAY:STRING type. The distribution you want to build for might be an &quot;overlay&quot; for another distribution. For example if you build for stable-backports, you want to create a chroot for stable and then add backports or to build for experimental you want to build for unstable and then add experimental on top. This option allows one to perform this name mangling from distribution name to desired base distribution. The option array is given as substitution pairs. The first regex which matches is applied and the remaining regexes are skipped. If instead you want to define an alias of one name to another like the &quot;aliases&quot; schroot configuration option or symlinks in unshare mode, use the $chroot_aliases option instead. This option is an array instead of a hash because the order of entries matters.</dd>
<dd>Example:</dd></dl>

<p>$unshare_mmdebstrap_distro_mangle = [qr/(.*)-armhf$/ =&gt; '$1-arm64'];
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$unshare_mmdebstrap_distro_mangle = [
<br/> qr/^(experimental|rc-buggy|unreleased|UNRELEASED.*)$/,
<br/> 'unstable',
<br/> qr/^(.*)-(security|backports|backports-sloppy|proposed|proposed-updates|updates)$/,
<br/> '$1'
<br/> ];
</p> <h3>Core options</h3>
<dl> 
<dt><b>BUILD_USER</b></dt> 
<dd>STRING type. Username used for running dpkg-buildpackage. By default the user running sbuild and `sbuild` for the unshare mode is used within the chroot as well but that might allow a process from within the chroot to break out of the chroot by attaching to a process running outside the chroot with eg. gdb and then becoming root inside the chroot through schroot and thus be able to leave the chroot.</dd>
</dl>

<p>build_user = ...;
</p>
<dl> 
<dt><b>BUILD_DIR</b></dt> 
<dd>STRING type. Output directory for build artifacts created by dpkg-buildpackage and the log file. Defaults to the current directory if unspecified. It is used as the location of chroot symlinks (obsolete) and for current build log symlinks and some build logs. There is no default; if unset, it defaults to the current working directory. $HOME/build is another common configuration.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--build-dir
</p>
<dl> 
 
<dd>Example:</dd>
</dl>

<p>$build_dir = '/home/pete/build';
</p>

<p>build_dir = ...;
</p>
<dl> 
<dt><b>SBUILD_MODE</b></dt> 
<dd>STRING type. sbuild behaviour; possible values are &quot;user&quot; (exit status reports build failures) and &quot;buildd&quot; (exit status does not report build failures) for use in a buildd setup. &quot;buildd&quot; also currently implies enabling of &quot;legacy features&quot; such as chroot symlinks in the build directory and the creation of current symlinks in the build directory.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--sbuild-mode
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$sbuild_mode = 'user';
</p>
<dl> 
<dt><b>ENVIRONMENT_FILTER</b></dt> 
<dd>ARRAY:STRING type. Only environment variables matching one of the regular expressions in this arrayref will be passed to dpkg-buildpackage and other programs run by sbuild. The default value for this configuration setting is the list of variable names as returned by Dpkg::BuildInfo::get_build_env_allowed() which is also the list of variable names that is whitelisted to be recorded in .buildinfo files. Caution: the default value listed below was retrieved from the dpkg Perl library version available when this man page was generated. It might be different if your dpkg Perl library version differs.</dd>
<dd>Example:</dd></dl>

<p># Setting the old environment filter
<br/>
$environment_filter = ['^PATH$',
<br/> '^DEB(IAN|SIGN)?_[A-Z_]+$',
<br/> '^(C(PP|XX)?|LD|F)FLAGS(_APPEND)?$',
<br/> '^USER(NAME)?$',
<br/> '^LOGNAME$',
<br/> '^HOME$',
<br/> '^TERM$',
<br/> '^SHELL$'];
<br/>
# Appending FOOBAR to the default
<br/>
use Dpkg::BuildInfo;
<br/>
$environment_filter = [(sort (map &quot;^$_\$&quot;, Dpkg::BuildInfo::get_build_env_allowed())), '^FOOBAR$'];
<br/>
# Removing FOOBAR from the default
<br/>
use Dpkg::BuildInfo;
<br/>
$environment_filter = [ sort (map /^FOOBAR$/ ? () : &quot;^$_\$&quot;, Dpkg::BuildInfo::get_build_env_allowed()) ];
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$environment_filter = [
<br/> '^AR$',
<br/> '^ARFLAGS$',
<br/> '^AS$',
<br/> '^ASFLAGS$',
<br/> '^ASFLAGS_FOR_BUILD$',
<br/> '^AWK$',
<br/> '^CC$',
<br/> '^CFLAGS$',
<br/> '^CFLAGS_FOR_BUILD$',
<br/> '^CPP$',
<br/> '^CPPFLAGS$',
<br/> '^CPPFLAGS_FOR_BUILD$',
<br/> '^CXX$',
<br/> '^CXXFLAGS$',
<br/> '^CXXFLAGS_FOR_BUILD$',
<br/> '^DATEMSK$',
<br/> '^DEB_BUILD_OPTIONS$',
<br/> '^DEB_BUILD_PROFILES$',
<br/> '^DEB_VENDOR$',
<br/> '^DFLAGS$',
<br/> '^DFLAGS_FOR_BUILD$',
<br/> '^DPKG_ADMINDIR$',
<br/> '^DPKG_DATADIR$',
<br/> '^DPKG_GENSYMBOLS_CHECK_LEVEL$',
<br/> '^DPKG_ORIGINS_DIR$',
<br/> '^DPKG_ROOT$',
<br/> '^FC$',
<br/> '^FFLAGS$',
<br/> '^FFLAGS_FOR_BUILD$',
<br/> '^GCONV_PATH$',
<br/> '^GETCONF_DIR$',
<br/> '^GNUMAKEFLAGS$',
<br/> '^I18NPATH$',
<br/> '^LANG$',
<br/> '^LANGUAGE$',
<br/> '^LC_ADDRESS$',
<br/> '^LC_ALL$',
<br/> '^LC_COLLATE$',
<br/> '^LC_CTYPE$',
<br/> '^LC_IDENTIFICATION$',
<br/> '^LC_MEASUREMENT$',
<br/> '^LC_MESSAGES$',
<br/> '^LC_MONETARY$',
<br/> '^LC_NAME$',
<br/> '^LC_NUMERIC$',
<br/> '^LC_PAPER$',
<br/> '^LC_TELEPHONE$',
<br/> '^LC_TIME$',
<br/> '^LD$',
<br/> '^LDFLAGS$',
<br/> '^LDFLAGS_FOR_BUILD$',
<br/> '^LD_ASSUME_KERNEL$',
<br/> '^LD_AUDIT$',
<br/> '^LD_BIND_NOT$',
<br/> '^LD_BIND_NOW$',
<br/> '^LD_DYNAMIC_WEAK$',
<br/> '^LD_LIBRARY_PATH$',
<br/> '^LD_ORIGIN_PATH$',
<br/> '^LD_PREFER_MAP_32BIT_EXEC$',
<br/> '^LD_PRELOAD$',
<br/> '^LEX$',
<br/> '^LFLAGS$',
<br/> '^LOCPATH$',
<br/> '^M2C$',
<br/> '^MAKE$',
<br/> '^MAKEFLAGS$',
<br/> '^NLSPATH$',
<br/> '^OBJC$',
<br/> '^OBJCFLAGS$',
<br/> '^OBJCFLAGS_FOR_BUILD$',
<br/> '^OBJCXX$',
<br/> '^OBJCXXFLAGS$',
<br/> '^OBJCXXFLAGS_FOR_BUILD$',
<br/> '^PC$',
<br/> '^POSIXLY_CORRECT$',
<br/> '^RANLIB$',
<br/> '^RESOLV_HOST_CONF$',
<br/> '^RESOLV_MULTI$',
<br/> '^RESOLV_REORDER$',
<br/> '^RES_OPTIONS$',
<br/> '^SOURCE_DATE_EPOCH$',
<br/> '^TZ$',
<br/> '^TZDIR$',
<br/> '^YACC$',
<br/> '^YFLAGS$'
<br/> ];
</p>
<dl> 
<dt><b>BUILD_ENVIRONMENT</b></dt> 
<dd>HASH:STRING type. Environment to set during the build. Defaults to setting PATH and LD_LIBRARY_PATH only. Note that these environment variables are not subject to filtering with ENVIRONMENT_FILTER. Example:</dd>
<dd>Example:</dd></dl>

<p>$build_environment = {
<br/> 'CCACHE_DIR' =&gt; '/build/cache'
<br/>
};
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$build_environment = {};
</p>
<dl> 
<dt><b>BATCH_MODE</b></dt> 
<dd>BOOL type. Enable batch mode?</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>-b
<br/>
--batch
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$batch_mode = 0;
</p>
<dl> 
<dt><b>CORE_DEPENDS</b></dt> 
<dd>ARRAY:STRING type. Packages which must be installed in the chroot for all builds.</dd>
<dd>Default:</dd></dl>

<p>$core_depends = [
<br/> 'build-essential:native'
<br/> ];
</p>
<dl> 
<dt><b>MANUAL_DEPENDS</b></dt> 
<dd>ARRAY:STRING type. Additional per-build dependencies.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--add-depends
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$manual_depends = [];
</p>
<dl> 
<dt><b>MANUAL_CONFLICTS</b></dt> 
<dd>ARRAY:STRING type. Additional per-build dependencies.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--add-conflicts
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$manual_conflicts = [];
</p>
<dl> 
<dt><b>MANUAL_DEPENDS_ARCH</b></dt> 
<dd>ARRAY:STRING type. Additional per-build dependencies.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--add-depends-arch
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$manual_depends_arch = [];
</p>
<dl> 
<dt><b>MANUAL_CONFLICTS_ARCH</b></dt> 
<dd>ARRAY:STRING type. Additional per-build dependencies.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--add-conflicts-arch
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$manual_conflicts_arch = [];
</p>
<dl> 
<dt><b>MANUAL_DEPENDS_INDEP</b></dt> 
<dd>ARRAY:STRING type. Additional per-build dependencies.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--add-depends-indep
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$manual_depends_indep = [];
</p>
<dl> 
<dt><b>MANUAL_CONFLICTS_INDEP</b></dt> 
<dd>ARRAY:STRING type. Additional per-build dependencies.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--add-conflicts-indep
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$manual_conflicts_indep = [];
</p>
<dl> 
<dt><b>ARCHIVE</b></dt> 
<dd>STRING type. Archive being built. Only set in build log. This might be useful for derivative distributions.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--archive
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$archive = undef;
</p>
<dl> 
<dt><b>JOB_FILE</b></dt> 
<dd>STRING type. Job status file (only used in batch mode)</dd>
<dd>Default:</dd></dl>

<p>$job_file = 'build-progress';
</p> <h3>Dependency resolution</h3>
<dl> 
<dt><b>BUILD_DEP_RESOLVER</b></dt> 
<dd>STRING type. Build dependency resolver. The 'apt' resolver is currently the default, and recommended for most users. This resolver uses apt-get to resolve dependencies. Alternative resolvers are 'apt', 'aptitude' and 'aspcud'. The 'apt' resolver uses a built-in resolver module while the 'aptitude' resolver uses aptitude to resolve build dependencies. The aptitude resolver is similar to apt, but is useful in more complex situations, such as where multiple distributions are required, for example when building from experimental, where packages are needed from both unstable and experimental, but defaulting to unstable. If the dependency situation is too complex for either apt or aptitude to solve it, you can use the 'aspcud' resolver which (in contrast to apt and aptitude) is a real solver (in the math sense) and will thus always find a solution if a solution exists. Additionally, the 'null' solver is provided. It is a dummy resolver which does not install, upgrade or remove any packages. This allows one to completely control package installation via hooks.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--build-dep-resolver
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$build_dep_resolver = 'apt';
</p>
<dl> 
<dt><b>ASPCUD_CRITERIA</b></dt> 
<dd>STRING type. Optimization criteria in extended MISC 2012 syntax passed to aspcud through apt-cudf. Optimization criteria are separated by commas, sorted by decreasing order of priority and are prefixed with a polarity (+ to maximize and - to minimize). The default criteria is '-removed,-changed,-new' which first minimizes the number of removed packages, then the number of changed packages (up or downgrades) and then the number of new packages. A common task is to minimize the number of packages from experimental. To do this you can add a criteria like '-count(solution,APT-Release:=/a=experimental/)' to the default criteria. This will then minimize the number of packages in the solution which contain the string 'a=experimental' in the 'APT-Release' field of the EDSP output created by apt. See the apt-cudf man page help on the --criteria option for more information.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--aspcud-criteria
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$aspcud_criteria = '-removed,-changed,-new';
</p>
<dl> 
<dt><b>RESOLVE_ALTERNATIVES</b></dt> 
<dd>BOOL type. Should the dependency resolver use alternatives in Build-Depends, Build-Depends-Arch and Build-Depends-Indep? By default, using 'apt' resolver, only the first alternative will be used; all other alternatives will be removed. When using the 'aptitude' resolver, it will default to using all alternatives. Note that this does not include architecture-specific alternatives, which are reduced to the build architecture prior to alternatives removal. This should be left disabled when building for unstable; it may be useful when building for experimental or backports. Set to undef to use the default, 1 to enable, or 0 to disable.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--resolve-alternatives
<br/>
--no-resolve-alternatives
</p>
<dl> 
 
<dd>Example:</dd>
</dl>

<p>$resolve_alternatives = 0;
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$resolve_alternatives = undef;
</p>
<dl> 
<dt><b>EXTRA_PACKAGES</b></dt> 
<dd>ARRAY:STRING type. Additional per-build packages available as build dependencies.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--extra-package
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$extra_packages = [];
</p>
<dl> 
<dt><b>EXTRA_REPOSITORY_KEYS</b></dt> 
<dd>ARRAY:STRING type. Additional per-build apt repository keys.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--extra-repository-key
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$extra_repository_keys = [];
</p>
<dl> 
<dt><b>EXTRA_REPOSITORIES</b></dt> 
<dd>ARRAY:STRING type. Additional per-build apt repositories.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--extra-repository
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$extra_repositories = [];
</p>
<dl> 
<dt><b>BD_UNINSTALLABLE_EXPLAINER</b></dt> 
<dd>STRING type. Method to use for explaining build dependency installation failures. Possible value are &quot;dose3&quot; (default), &quot;apt&quot; and &quot;none&quot;. Set to &quot;none&quot;, the empty string &quot;&quot; or Perl undef to disable running any explainer.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--bd-uninstallable-explainer
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$bd_uninstallable_explainer = 'dose3';
</p> <h3>Logging options</h3>
<dl> 
<dt><b>VERBOSE</b></dt> 
<dd>NUMERIC type. Verbose logging level</dd>
<dd>Default:</dd></dl>

<p>$verbose = 0;
</p>
<dl> 
<dt><b>DEBUG</b></dt> 
<dd>NUMERIC type. Debug logging level</dd>
<dd>Default:</dd></dl>

<p>$debug = 0;
</p>
<dl> 
<dt><b>NOLOG</b></dt> 
<dd>BOOL type. Disable use of log file</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>-n
<br/>
--nolog
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$nolog = 0;
</p>
<dl> 
<dt><b>LOG_DIR</b></dt> 
<dd>STRING type. Directory for storing build logs. This defaults to '.' when SBUILD_MODE is set to 'user' (the default), and to '$HOME/logs' when SBUILD_MODE is set to 'buildd'.</dd>
<dd>Default:</dd></dl>

<p>$log_dir = undef;
</p>
<dl> 
<dt><b>LOG_FILENAME_TIMESTAMP_FORMAT</b></dt> 
<dd>STRING type. Set the format of the timestamp used in the build log filename</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--log-filename-ts-format
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$log_filename_timestamp_format = '%FT%TZ';
</p>
<dl> 
<dt><b>LOG_COLOUR</b></dt> 
<dd>BOOL type. Add colour highlighting to interactive log messages (informational, warning and error messages). Log files will not be coloured.</dd>
<dd>Default:</dd></dl>

<p>$log_colour = 1;
</p>
<dl> 
<dt><b>LOG_FILTER</b></dt> 
<dd>BOOL type. Filter variable strings from log messages such as the chroot name and build directory</dd>
<dd>Default:</dd></dl>

<p>$log_filter = 0;
</p>
<dl> 
<dt><b>LOG_HIDDEN_SECTIONS</b></dt> 
<dd>ARRAY:STRING type. Log sections to prevent from being printed to standard output. Supported section names that can be hidden are: postbuild, cleanup, changes, buildinfo, contents and summary.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--hide-log-sections
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$log_hidden_sections = [];
</p>
<dl> 
<dt><b>MAILTO</b></dt> 
<dd>STRING type. email address to mail build logs to</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--mail-log-to
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$mailto = '';
</p>
<dl> 
<dt><b>MAILTO_HASH</b></dt> 
<dd>HASH:STRING type. Like MAILTO, but per-distribution. This is a hashref mapping distribution name to MAILTO. Note that for backward compatibility, this is also settable using the hash %mailto (deprecated), rather than a hash reference.</dd>
<dd>Default:</dd></dl>

<p>$mailto_hash = {};
</p>
<dl> 
<dt><b>MAILFROM</b></dt> 
<dd>STRING type. email address set in the From line of build logs</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--mailfrom
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$mailfrom = 'Source Builder &lt;sbuild&gt;';
</p>
<dl> 
<dt><b>COMPRESS_BUILD_LOG_MAILS</b></dt> 
<dd>BOOL type. Should build log mails be compressed?</dd>
<dd>Default:</dd></dl>

<p>$compress_build_log_mails = 1;
</p>
<dl> 
<dt><b>MIME_BUILD_LOG_MAILS</b></dt> 
<dd>BOOL type. Should build log mails be MIME encoded?</dd>
<dd>Default:</dd></dl>

<p>$mime_build_log_mails = 1;
</p> <h3>Maintainer options</h3>
<dl> 
<dt><b>MAINTAINER_NAME</b></dt> 
<dd>STRING type. Name to use as override in .changes files for the Maintainer field. The Maintainer field will not be overridden unless set here.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>-m
<br/>
--maintainer
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$maintainer_name = undef;
</p>
<dl> 
<dt><b>UPLOADER_NAME</b></dt> 
<dd>STRING type. Name to use as override in .changes file for the Changed-By: field.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>-e
<br/>
--uploader
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$uploader_name = undef;
</p>
<dl> 
<dt><b>KEY_ID</b></dt> 
<dd>STRING type. Key ID to use in .changes for the current upload. It overrides both $maintainer_name and $uploader_name.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>-k
<br/>
--keyid
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$key_id = undef;
</p> <h3>Multiarch support (transitional)</h3>
<dl> 
<dt><b>CROSSBUILD_CORE_DEPENDS</b></dt> 
<dd>HASH:ARRAY:STRING type. Per-architecture dependencies required for cross-building. By default, if a Debian architecture is not found as a key in this hash, the following will be added to the Build-Depends: crossbuild-essential-${hostarch}:native, libc-dev, libstdc++-dev. The latter two are to work around bug #815172.</dd>
<dd>Example:</dd></dl>

<p>
<br/>
$crossbuild_core_depends = {
<br/> nios2 =&gt; ['crossbuild-essential-nios2:native', 'special-package'],
<br/> musl-linux-mips =&gt; ['crossbuild-essential-musl-linux-mips:native', 'super-special'],
<br/>
};
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$crossbuild_core_depends = {};
</p> <h3>Programs</h3>
<dl> 
<dt><b>MAILPROG</b></dt> 
<dd>STRING type. Program to use to send mail</dd>
<dd>Default:</dd></dl>

<p>$mailprog = '/usr/sbin/sendmail';
</p>
<dl> 
<dt><b>SUDO</b></dt> 
<dd>STRING type. Path to sudo binary</dd>
<dd>Default:</dd></dl>

<p>$sudo = 'sudo';
</p>
<dl> 
<dt><b>SCHROOT</b></dt> 
<dd>STRING type. Path to schroot binary</dd>
<dd>Default:</dd></dl>

<p>$schroot = 'schroot';
</p>
<dl> 
<dt><b>SCHROOT_OPTIONS</b></dt> 
<dd>ARRAY:STRING type. Additional command-line options for schroot</dd>
<dd>Default:</dd></dl>

<p>$schroot_options = [
<br/> '-q'
<br/> ];
</p>
<dl> 
<dt><b>AUTOPKGTEST_VIRT_SERVER</b></dt> 
<dd>STRING type. Path to autopkgtest-virt-* binary, selecting the virtualization server.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--autopkgtest-virt-server
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$autopkgtest_virt_server = 'autopkgtest-virt-schroot';
</p>
<dl> 
<dt><b>AUTOPKGTEST_VIRT_SERVER_OPTIONS</b></dt> 
<dd>ARRAY:STRING type. Additional command-line options for autopkgtest-virt-*</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--autopkgtest-virt-server-opt
<br/>
--autopkgtest-virt-server-opts
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$autopkgtest_virt_server_options = [];
</p>
<dl> 
<dt><b>APT_GET</b></dt> 
<dd>STRING type. Path to apt-get binary</dd>
<dd>Default:</dd></dl>

<p>$apt_get = 'apt-get';
</p>
<dl> 
<dt><b>APT_CACHE</b></dt> 
<dd>STRING type. Path to apt-cache binary</dd>
<dd>Default:</dd></dl>

<p>$apt_cache = 'apt-cache';
</p>
<dl> 
<dt><b>APTITUDE</b></dt> 
<dd>STRING type. Path to aptitude binary</dd>
<dd>Default:</dd></dl>

<p>$aptitude = 'aptitude';
</p>
<dl> 
<dt><b>XAPT</b></dt> 
<dd>STRING type.</dd>
<dd>Default:</dd></dl>

<p>$xapt = 'xapt';
</p>
<dl> 
<dt><b>DPKG_BUILDPACKAGE_USER_OPTIONS</b></dt> 
<dd>ARRAY:STRING type. Additional command-line options for dpkg-buildpackage.</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--debbuildopt
<br/>
--debbuildopts
<br/>
--jobs
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$dpkg_buildpackage_user_options = [];
</p>
<dl> 
<dt><b>DPKG_FILE_SUFFIX</b></dt> 
<dd>STRING type. Suffix to add to filename for files generated by dpkg-buildpackage</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--dpkg-file-suffix
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$dpkg_file_suffix = '';
</p>
<dl> 
<dt><b>DPKG_SOURCE</b></dt> 
<dd>STRING type. Path to dpkg-source binary</dd>
<dd>Default:</dd></dl>

<p>$dpkg_source = 'dpkg-source';
</p>
<dl> 
<dt><b>DPKG_SOURCE_OPTIONS</b></dt> 
<dd>ARRAY:STRING type. Additional command-line options for dpkg-source</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--dpkg-source-opt
<br/>
--dpkg-source-opts
</p>
<dl> 
 
<dd>Default:</dd>
</dl>

<p>$dpkg_source_opts = [];
</p> <h3>Statistics</h3>
<dl> 
<dt><b>STATS_DIR</b></dt> 
<dd>STRING type. Directory for writing build statistics to</dd>
<dd>Related <b>sbuild</b>(1) command line options:</dd></dl>

<p>--stats-dir
</p>

<p>stats_dir = ...;
</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/sbuild/sbuild.conf</i></dt> 
<dd>Configuration, maintained by the system administrator. This may be used to override the defaults.</dd> 
<dt><i>~/.sbuildrc</i></dt> 
<dd>User-specific configuration.</dd>
</dl> <h2>AUTHORS</h2>
<p>Roman Hodek &lt;Roman.Hodek@informatik.uni-erlangen.de&gt;.</p>
<p><b>sbuild</b> is based on debbuild, written by James Troup &lt;james@nocrew.org&gt; and has been modified by</p>
<pre>Ben Collins &lt;bcollins@debian.org&gt;,
Ryan Murray &lt;rmurray@debian.org&gt;,
Francesco Paolo Lovergine &lt;frankie@debian.org&gt;,
Michael Banck &lt;mbanck@debian.org&gt;, and
Roger Leigh &lt;rleigh@debian.org&gt;</pre> <h2>COPYRIGHT</h2>
<pre>Copyright © 1998-2000 Roman Hodek &lt;roman@hodek.net&gt;
Copyright © 1998-1999 James Troup &lt;troup@debian.org&gt;
Copyright © 2003-2006 Ryan Murray &lt;rmurray@debian.org&gt;
Copyright © 2001-2003 Rick Younie &lt;younie@debian.org&gt;
Copyright © 2003-2004 Francesco Paolo Lovergine &lt;frankie@debian.org&gt;
Copyright © 2005      Michael Banck &lt;mbanck@debian.org&gt;
Copyright © 2005-2009 Roger Leigh &lt;rleigh@debian.org&gt;</pre> <h2>SEE ALSO</h2>
<p><b>sbuild</b>(1).</p>
