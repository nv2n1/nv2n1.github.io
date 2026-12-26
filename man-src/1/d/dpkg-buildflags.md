---

title: "dpkg-buildflags(1)"
name: "dpkg-buildflags"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpkg-buildflags/"
description: "dpkg-buildflags – returns build flags to use during package build"
---

<p>dpkg-buildflags – returns build flags to use during package build</p> <h2>SYNOPSIS</h2>
<pre><code>dpkg-buildflags [option...] [command]</code></pre><h2>DESCRIPTION</h2>
<p><b>dpkg-buildflags</b> is a tool to retrieve compilation flags to use during build of Debian packages.</p>
<p>The default flags are defined by the vendor but they can be extended/overridden in several ways:</p>
<dl> 
<dt>1.</dt> 
<dd>system-wide with <b>/etc/dpkg/buildflags.conf</b>;</dd> 
<dt>2.</dt> 
<dd>for the current user with <b>$XDG_CONFIG_HOME</b><b>/dpkg/buildflags.conf</b> where <b></b><b>$XDG_CONFIG_HOME</b><b></b> defaults to <b></b><b>$HOME</b><b>/.config</b>;</dd> 
<dt>3.</dt> 
<dd>temporarily by the user with environment variables (see section &quot;ENVIRONMENT&quot;);</dd> 
<dt>4.</dt> 
<dd>dynamically by the package maintainer with environment variables set via <b>debian/rules</b> (see section &quot;ENVIRONMENT&quot;).</dd>
</dl>
<p>The configuration files can contain four types of directives:</p>
<dl> 
<dt><b>SET</b> <i>flag</i> <i>value</i></dt> 
<dd>Override the flag named <i>flag</i> to have the value <i>value</i>.</dd> 
<dt><b>STRIP</b> <i>flag</i> <i>value</i></dt> 
<dd>Strip from the flag named <i>flag</i> all the build flags listed in <i>value</i>. Since dpkg 1.16.1.</dd> 
<dt><b>APPEND</b> <i>flag</i> <i>value</i></dt> 
<dd>Extend the flag named <i>flag</i> by appending the options given in <i>value</i>. A space is prepended to the appended value if the flag's current value is non-empty.</dd> 
<dt><b>PREPEND</b> <i>flag</i> <i>value</i></dt> 
<dd>Extend the flag named <i>flag</i> by prepending the options given in <i>value</i>. A space is appended to the prepended value if the flag's current value is non-empty. Since dpkg 1.16.1.</dd>
</dl>
<p>The configuration files can contain comments on lines starting with a hash (#). Empty lines are also ignored.</p>
<p>This program was introduced in dpkg 1.15.7.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>--dump</b></dt> 
<dd>Print to standard output all compilation flags and their values. It prints one flag per line separated from its value by an equal sign (“<i>flag</i>=<i>value</i>”). This is the default action.</dd> 
<dt><b>--list</b></dt> 
<dd>Print the list of flags supported by the current vendor (one per line). See the &quot;SUPPORTED FLAGS&quot; section for more information about them.</dd> 
<dt><b>--status</b></dt> 
<dd>Display any information that can be useful to explain the behavior of <b>dpkg-buildflags</b> (since dpkg 1.16.5): relevant environment variables, current vendor, state of all feature flags. Also print the resulting compiler flags with their origin. <p>This is intended to be run from <b>debian/rules</b>, so that the build log keeps a clear trace of the build flags used. This can be useful to diagnose problems related to them.</p> </dd> 
<dt><b>--export=</b><i>format</i></dt> 
<dd>Print to standard output commands that can be used to export all the compilation flags for some particular tool. If the <i>format</i> value is not given, <b>sh</b> is assumed. Only compilation flags starting with an upper case character are included, others are assumed to not be suitable for the environment. Supported formats:</dd>
</dl> <dl> 
<dt><b>sh</b></dt> 
<dd>Shell commands to set and export all the compilation flags in the environment. The flag values are quoted so the output is ready for evaluation by a shell.</dd> 
<dt><b>cmdline</b></dt> 
<dd>Arguments to pass to a build program's command line to use all the compilation flags (since dpkg 1.17.0). The flag values are quoted in shell syntax.</dd> 
<dt><b>configure</b></dt> 
<dd>This is a legacy alias for <b>cmdline</b>.</dd> 
<dt><b>make</b></dt> 
<dd>Make directives to set and export all the compilation flags in the environment. Output can be written to a Makefile fragment and evaluated using an <b>include</b> directive.</dd>
</dl> 
<dl> 
<dt><b>--get</b> <i>flag</i></dt> 
<dd>Print the value of the flag on standard output. Exits with 0 if the flag is known otherwise exits with 1.</dd> 
<dt><b>--origin</b> <i>flag</i></dt> 
<dd>Print the origin of the value that is returned by <b>--get</b>. Exits with 0 if the flag is known otherwise exits with 1. The origin can be one of the following values:</dd>
</dl> <dl> 
<dt><b>vendor</b></dt> 
<dd>the original flag set by the vendor is returned;</dd> 
<dt><b>system</b></dt> 
<dd>the flag is set/modified by a system-wide configuration;</dd> 
<dt><b>user</b></dt> 
<dd>the flag is set/modified by a user-specific configuration;</dd> 
<dt><b>env</b></dt> 
<dd>the flag is set/modified by an environment-specific configuration.</dd>
</dl> 
<dl> 
<dt><b>--query</b></dt> 
<dd>Print any information that can be useful to explain the behavior of the program: current vendor, relevant environment variables, feature areas, state of all feature flags, whether a feature is handled as a builtin default by the compiler (since dpkg 1.21.14), and the compiler flags with their origin (since dpkg 1.19.0). <p>For example:</p>  <pre> Vendor: Debian
 Environment:
  DEB_CFLAGS_SET=-O0 -Wall
 Area: qa
 Features:
  bug=no
  canary=no
 Builtins:
 Area: hardening
 Features:
  pie=no
 Builtins:
  pie=yes
 Area: reproducible
 Features:
  timeless=no
 Builtins:
 Flag: CFLAGS
 Value: -O0 -Wall
 Origin: env
 Flag: CPPFLAGS
 Value: -D_FORTIFY_SOURCE=3
 Origin: vendor
    </pre> </dd> 
<dt><b>--query-features</b> <i>area</i></dt> 
<dd>Print the features enabled for a given area (since dpkg 1.16.2). If the feature is handled (even if only on some architectures) as a builtin default by the compiler, then a <b>Builtin</b> field is printed (since dpkg 1.21.14). See the &quot;FEATURE AREAS&quot; section for more details about the currently recognized areas. Exits with 0 if the area is known otherwise exits with 1. <p>The output is in RFC822 format, with one section per feature. For example:</p>  <pre> Feature: pie
 Enabled: yes
 Builtin: yes
 Feature: stackprotector
 Enabled: yes
    </pre> </dd> 
<dt><b>--help</b></dt> 
<dd>Show the usage message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd>
</dl> <h2>SUPPORTED FLAGS</h2>
<dl> 
<dt><b>ASFLAGS</b></dt> 
<dd>Options for the host assembler. Default value: empty. Since dpkg 1.21.0.</dd> 
<dt><b>CFLAGS</b></dt> 
<dd>Options for the host C compiler. The default value set by the vendor includes <b>-g</b> and the default optimization level (<b>-O2</b> usually, or <b>-O0</b> if the <b>DEB_BUILD_OPTIONS</b> environment variable defines <i>noopt</i>).</dd> 
<dt><b>CPPFLAGS</b></dt> 
<dd>Options for the host C preprocessor. Default value: empty.</dd> 
<dt><b>CXXFLAGS</b></dt> 
<dd>Options for the host C++ compiler. Same as <b>CFLAGS</b>.</dd> 
<dt><b>OBJCFLAGS</b></dt> 
<dd>Options for the host Objective C compiler. Same as <b>CFLAGS</b>. Since dpkg 1.17.7.</dd> 
<dt><b>OBJCXXFLAGS</b></dt> 
<dd>Options for the host Objective C++ compiler. Same as <b>CXXFLAGS</b>. Since dpkg 1.17.7.</dd> 
<dt><b>DFLAGS</b></dt> 
<dd>Options for the host D compiler (ldc or gdc). Since dpkg 1.20.6.</dd> 
<dt><b>FFLAGS</b></dt> 
<dd>Options for the host Fortran 77 compiler. A subset of <b>CFLAGS</b>.</dd> 
<dt><b>FCFLAGS</b></dt> 
<dd>Options for the host Fortran 9x compiler. Same as <b>FFLAGS</b>. Since dpkg 1.17.7.</dd> 
<dt><b>RUSTFLAGS</b></dt> 
<dd>Options for the host Rust compiler (rustc). Since dpkg 1.22.6ubuntu12.</dd> 
<dt><b>LDFLAGS</b></dt> 
<dd>Options passed to the host compiler when linking executables or shared objects. <p><b>Note</b>: It is not safe to pass this variable directly to <b><a href="/docs/linux/man/1-ld/">ld</a></b>(1), but if the variable needs to be passed anyway, then these options should be sanitized to allow only options known to work. In general <b>-Wl</b>, <b>-l</b> and <b>-L</b> options should be safe, with <b>-Wl</b> getting stripped and <b>,</b> in its arguments replaced with spaces. But whether any sanitized option is safe to be passed through, will depend on the intended semantics of the <b><a href="/docs/linux/man/1-ld/">ld</a></b>(1) invocation.</p> <p>Default value: empty.</p> </dd> 
<dt><b>ASFLAGS_FOR_BUILD</b></dt> 
<dd>Options for the build assembler. Default value: empty. Since dpkg 1.22.1.</dd> 
<dt><b>CFLAGS_FOR_BUILD</b></dt> 
<dd>Options for the build C compiler. The default value set by the vendor includes <b>-g</b> and the default optimization level (<b>-O2</b> usually, or <b>-O0</b> if the <b>DEB_BUILD_OPTIONS</b> environment variable defines <i>noopt</i>). Since dpkg 1.22.1.</dd> 
<dt><b>CPPFLAGS_FOR_BUILD</b></dt> 
<dd>Options for the build C preprocessor. Default value: empty. Since dpkg 1.22.1.</dd> 
<dt><b>CXXFLAGS_FOR_BUILD</b></dt> 
<dd>Options for the build C++ compiler. Same as <b>CFLAGS_FOR_BUILD</b>. Since dpkg 1.22.1.</dd> 
<dt><b>OBJCFLAGS_FOR_BUILD</b></dt> 
<dd>Options for the build Objective C compiler. Same as <b>CFLAGS_FOR_BUILD</b>. Since dpkg 1.22.1.</dd> 
<dt><b>OBJCXXFLAGS_FOR_BUILD</b></dt> 
<dd>Options for the build Objective C++ compiler. Same as <b>CXXFLAGS_FOR_BUILD</b>. Since dpkg 1.22.1.</dd> 
<dt><b>DFLAGS_FOR_BUILD</b></dt> 
<dd>Options for the build D compiler (ldc or gdc). Since dpkg 1.22.1.</dd> 
<dt><b>FFLAGS_FOR_BUILD</b></dt> 
<dd>Options for the build Fortran 77 compiler. A subset of <b>CFLAGS_FOR_BUILD</b>. Since dpkg 1.22.1.</dd> 
<dt><b>FCFLAGS_FOR_BUILD</b></dt> 
<dd>Options for the build Fortran 9x compiler. Same as <b>FFLAGS_FOR_BUILD</b>. Since dpkg 1.22.1.</dd> 
<dt><b>LDFLAGS_FOR_BUILD</b></dt> 
<dd>Options passed to the build compiler when linking executables or shared objects. <p><b>Note</b>: It is not safe to pass this variable directly to <b><a href="/docs/linux/man/1-ld/">ld</a></b>(1), but if the variable needs to be passed anyway, then these options should be sanitized to allow only options known to work. In general <b>-Wl</b>, <b>-l</b> and <b>-L</b> options should be safe, with <b>-Wl</b> getting stripped and <b>,</b> in its arguments replaced with spaces. But whether any sanitized option is safe to be passed through, will depend on the intended semantics of the <b><a href="/docs/linux/man/1-ld/">ld</a></b>(1) invocation.</p> <p>Default value: empty.</p> <p>Since dpkg 1.22.1.</p> </dd> 
<dt><b>RUSTFLAGS_FOR_BUILD</b></dt> 
<dd>Options for the build Rust compiler (rustc). Since dpkg 1.22.6ubuntu12.</dd>
</dl>
<p>New flags might be added in the future if the need arises (for example to support other languages).</p> <h2>FEATURE AREAS</h2>
<p>Feature areas are currently vendor specific, and the ones described below are only recognized on Debian and derivatives.</p>
<p>Each area feature can be enabled and disabled in the <b>DEB_BUILD_OPTIONS</b> and <b>DEB_BUILD_MAINT_OPTIONS</b> environment variable's area value with the ‘<b>+</b>’ and ‘<b>-</b>’ modifier. Following the general syntax of these variables (described in <b><a href="/docs/linux/man/1-dpkg-buildpackage/">dpkg-buildpackage</a></b>(1)), multiple feature areas can be specified separated by spaces, where each get feature specifiers as mandatory parameters after an equal sign (‘<b>=</b>’). The feature specifiers are comma-separated and parsed from left to right, where the settings within the same feature specifier override previous ones, even if the feature specifiers are split across multiple space-separated feature area settings for the same area.</p>
<p>For example, to enable the <b>hardening</b> “pie” feature and disable the “fortify” feature you can do this in <b>debian/rules</b>:</p>

<pre>    export DEB_BUILD_MAINT_OPTIONS = hardening=+pie,-fortify
</pre>
<p>The special feature <b>all</b> (valid in any area) can be used to enable or disable all area features at the same time. Thus disabling everything in the <b>hardening</b> area and enabling only “format” and “fortify” can be achieved with:</p>

<pre>    export DEB_BUILD_MAINT_OPTIONS = hardening=-all,+format,+fortify
</pre>
<p>Multiple feature areas can be set:</p>

<pre>    export DEB_BUILD_MAINT_OPTIONS = hardening=+pie abi=+lfs
</pre>
<p>The override behavior applies as much to the <b>all</b> special feature, as to specific features, which should allow for composition. Thus to enable “lfs” in the <b>abi</b> area, and only “pie” and “fortify” in the <b>hardening</b> area, but “format” only when CONDITION is defined, this could be done with:</p>

<pre>    export DEB_BUILD_MAINT_OPTIONS = hardening=-all,+pie,+format abi=+lfs
    …
    DEB_BUILD_MAINT_OPTIONS += hardening=+fortify
    ifdef CONDITION
    DEB_BUILD_MAINT_OPTIONS += hardening=-format
    endif
</pre> <h3>abi</h3>
<p>Several compile-time options (detailed below) can be used to enable features that can change the ABI of a package, but cannot be enabled by default due to backwards compatibility reasons unless coordinated or checked individually.</p>
<dl> 
<dt><b>lfs</b></dt> 
<dd>This setting (since dpkg 1.22.0; disabled by default) enables Large File Support on 32-bit architectures where their ABI does not include LFS by default, by adding <b>-D_LARGEFILE_SOURCE -D_FILE_OFFSET_BITS=64</b> to <b>CPPFLAGS</b>. <p>When this feature is enabled it will override the value from the same feature in the <b>future</b> feature area.</p> </dd> 
<dt><b>time64</b></dt> 
<dd>This setting (since dpkg 1.22.0; enabled by default except for i386 and hurd-i386 since dpkg 1.22.5) enables 64-bit time_t support on 32-bit architectures where their ABI does not include it by default, by adding <b>-D_TIME_BITS=64</b> to <b>CPPFLAGS</b>. This setting automatically enables the <b>lfs</b> feature from the <b>abi</b> feature area. <p>If the setting is enabled explicitly then it gets enabled on all architectures including i386 but not hurd-i386 (where the kernel does not have time64 interfaces), ignoring the binary backwards compatibility default.</p> <p>It is also enabled by default by gcc on the armel, armhf, hppa, m68k, mips, mipsel, powerpc and sh4 Debian architectures, where disabling the feature will add instead <b>-U_LARGEFILE_SOURCE -U_FILE_OFFSET_BITS -U_TIME_BITS</b> to <b>CPPFLAGS</b>.</p> </dd>
</dl> <h3>future</h3>
<p>Several compile-time options (detailed below) can be used to enable features that should be enabled by default, but cannot due to backwards compatibility reasons.</p>
<dl> 
<dt><b>lfs</b></dt> 
<dd>This setting (since dpkg 1.19.0; disabled by default) is now an alias for the <b>lfs</b> feature in the <b>abi</b> area, use that instead. The feature from the <b>abi</b> area overrides this setting.</dd>
</dl> <h3>qa</h3>
<p>Several compile-time options (detailed below) can be used to help detect problems in the source code or build system.</p>
<dl> 
<dt><b>bug-implicit-func</b></dt> 
<dd>This setting (since dpkg 1.22.3; enabled by default since dpkg 1.22.6) adds <b>-Werror=implicit-function-declaration</b> to <b>CFLAGS</b>.</dd> 
<dt><b>bug</b></dt> 
<dd>This setting (since dpkg 1.17.4; disabled by default) adds any warning option that reliably detects problematic source code. The warnings are fatal. The only currently supported flags are <b>CFLAGS</b> and <b>CXXFLAGS</b> with flags set to <b>-Werror=array-bounds</b>, <b>-Werror=clobbered</b>, <b>-Werror=implicit-function-declaration</b> and <b>-Werror=volatile-register-var</b>. <p>This feature handles <b>-Werror=implicit-function-declaration</b> via the <b>bug-implicit-func</b> feature, if that has not been specified.</p> </dd> 
<dt><b>canary</b></dt> 
<dd>This setting (since dpkg 1.17.14; disabled by default) adds dummy canary options to the build flags, so that the build logs can be checked for how the build flags propagate and to allow finding any omission of normal build flag settings. The only currently supported flags are <b>CPPFLAGS</b>, <b>CFLAGS</b>, <b>OBJCFLAGS</b>, <b>CXXFLAGS</b> and <b>OBJCXXFLAGS</b> with flags set to <b>-D__DEB_CANARY_</b><i>flag</i>_<i>random-id</i><b>__</b>, and <b>LDFLAGS</b> set to <b>-Wl,-z,deb-canary-</b><i>random-id</i>.</dd> 
<dt><b>elfpackagemetadata</b></dt> 
<dd>This setting (since dpkg 1.22.6ubuntu11; enabled by default) adds an ELF note containing package metadata to every ELF binary being built. If the $DEB_BUILD_DEBUG_INFO_URL environment variable is defined, it will be used to include the value as a debuginfod URL. This follows the specification defined at: https://systemd.io/ELF_PACKAGE_METADATA/</dd>
</dl> <h3>optimize</h3>
<p>Several compile-time options (detailed below) can be used to help optimize a resulting binary (since dpkg 1.21.0). <b>Note</b>: Enabling <b>all</b> these options can result in unreproducible binary artifacts.</p>
<dl> 
<dt><b>lto</b></dt> 
<dd>This setting (since dpkg 1.21.0) enables Link Time Optimization by adding <b>-flto=auto -ffat-lto-objects</b> to <b>CFLAGS</b>, <b>CXXFLAGS</b>, <b>OBJCFLAGS</b>, <b>OBJCXXFLAGS</b>, <b>FFLAGS</b>, <b>FCFLAGS</b> and <b>LDFLAGS</b>. <p>Note: this option is enabled by default in Ubuntu on all 64bit architectures, except for riscv64. A list of packages with LTO disabled by default is maintained in <b>/usr/share/lto-disabled-list/lto-disabled-list</b>, provided by the lto-disabled-list package.</p> </dd>
</dl> <h3>sanitize</h3>
<p>Several compile-time options (detailed below) can be used to help sanitize a resulting binary against memory corruptions, memory leaks, use after free, threading data races and undefined behavior bugs. <b>Note</b>: These options should <b>not</b> be used for production builds as they can reduce reliability for conformant code, reduce security or even functionality.</p>
<dl> 
<dt><b>address</b></dt> 
<dd>This setting (since dpkg 1.18.0; disabled by default) adds <b>-fsanitize=address</b> to <b>LDFLAGS</b> and <b>-fsanitize=address -fno-omit-frame-pointer</b> to <b>CFLAGS</b> and <b>CXXFLAGS</b>.</dd> 
<dt><b>thread</b></dt> 
<dd>This setting (since dpkg 1.18.0; disabled by default) adds <b>-fsanitize=thread</b> to <b>CFLAGS</b>, <b>CXXFLAGS</b> and <b>LDFLAGS</b>.</dd> 
<dt><b>leak</b></dt> 
<dd>This setting (since dpkg 1.18.0; disabled by default) adds <b>-fsanitize=leak</b> to <b>LDFLAGS</b>. It gets automatically disabled if either the <b>address</b> or the <b>thread</b> features are enabled, as they imply it.</dd> 
<dt><b>undefined</b></dt> 
<dd>This setting (since dpkg 1.18.0; disabled by default) adds <b>-fsanitize=undefined</b> to <b>CFLAGS</b>, <b>CXXFLAGS</b> and <b>LDFLAGS</b>.</dd>
</dl> <h3>hardening</h3>
<p>Several compile-time options (detailed below) can be used to help harden a resulting binary against memory corruption attacks, or provide additional warning messages during compilation. Except as noted below, these are enabled by default for architectures that support them.</p>
<dl> 
<dt><b>format</b></dt> 
<dd>This setting (since dpkg 1.16.1; enabled by default) adds <b>-Wformat -Werror=format-security</b> to <b>CFLAGS</b>, <b>CXXFLAGS</b>, <b>OBJCFLAGS</b> and <b>OBJCXXFLAGS</b>. This will warn about improper format string uses, and will fail when format functions are used in a way that represent possible security problems. At present, this warns about calls to <b>printf</b> and <b>scanf</b> functions where the format string is not a string literal and there are no format arguments, as in <b>printf(foo);</b> instead of <b>printf(&quot;%s&quot;, foo);</b> This may be a security hole if the format string came from untrusted input and contains ‘%n’.</dd> 
<dt><b>fortify</b></dt> 
<dd>This setting (since dpkg 1.16.1; enabled by default) adds <b>-D_FORTIFY_SOURCE=3</b> to <b>CPPFLAGS</b>. During code generation the compiler knows a great deal of information about buffer sizes (where possible), and attempts to replace insecure unlimited length buffer function calls with length-limited ones. This is especially useful for old, crufty code. Additionally, format strings in writable memory that contain ‘%n’ are blocked. If an application depends on such a format string, it will need to be worked around. <p>Note that for this option to have any effect, the source must also be compiled with <b>-O1</b> or higher. If the environment variable <b>DEB_BUILD_OPTIONS</b> contains <i>noopt</i>, then <b>fortify</b> support will be disabled, due to new warnings being issued by glibc 2.16 and later.</p> </dd> 
<dt><b>stackprotector</b></dt> 
<dd>This setting (since dpkg 1.16.1; enabled by default if stackprotectorstrong is not in use) adds <b>-fstack-protector --param=ssp-buffer-size=4</b> to <b>CFLAGS</b>, <b>CXXFLAGS</b>, <b>OBJCFLAGS</b>, <b>OBJCXXFLAGS</b>, <b>FFLAGS</b> and <b>FCFLAGS</b>. This adds safety checks against stack overwrites. This renders many potential code injection attacks into aborting situations. In the best case this turns code injection vulnerabilities into denial of service or into non-issues (depending on the application). <p>This feature requires linking against glibc (or another provider of <b>__stack_chk_fail</b>), so needs to be disabled when building with <b>-nostdlib</b> or <b>-ffreestanding</b> or similar.</p> </dd> 
<dt><b>stackprotectorstrong</b></dt> 
<dd>This setting (since dpkg 1.17.11; enabled by default) adds <b>-fstack-protector-strong</b> to <b>CFLAGS</b>, <b>CXXFLAGS</b>, <b>OBJCFLAGS</b>, <b>OBJCXXFLAGS</b>, <b>FFLAGS</b> and <b>FCFLAGS</b>. This is a stronger variant of <b>stackprotector</b>, but without significant performance penalties. <p>Disabling <b>stackprotector</b> will also disable this setting.</p> <p>This feature has the same requirements as <b>stackprotector</b>, and in addition also requires gcc 4.9 and later.</p> </dd> 
<dt><b>stackclash</b></dt> 
<dd>This setting (since dpkg 1.22.0; enabled by default) adds <b>-fstack-clash-protection</b> on <b>amd64</b>, <b>arm64</b>, <b>armhf</b> and <b>armel</b> to <b>CFLAGS</b>, <b>CXXFLAGS</b>, <b>OBJCFLAGS</b>, <b>OBJCXXFLAGS</b>, <b>FFLAGS</b> and <b>FCFLAGS</b>. This adds code to prevent stack clash style attacks.</dd> 
<dt><b>branch</b></dt> 
<dd>This setting (since dpkg 1.22.0; enabled by default) adds <b>-fcf-protection</b> on <b>amd64</b> and <b>-mbranch-protection=standard</b> on <b>arm64</b> to <b>CFLAGS</b>, <b>CXXFLAGS</b>, <b>OBJCFLAGS</b>, <b>OBJCXXFLAGS</b>, <b>FFLAGS</b> and <b>FCFLAGS</b>. This adds branch protection to indirect calls, jumps and returns to check whether these are valid at run-time.</dd> 
<dt><b>relro</b></dt> 
<dd>This setting (since dpkg 1.16.1; enabled by default) adds <b>-Wl,-z,relro</b> to <b>LDFLAGS</b>. During program load, several ELF memory sections need to be written to by the linker. This flags the loader to turn these sections read-only before turning over control to the program. Most notably this prevents GOT overwrite attacks. If this option is disabled, <b>bindnow</b> will become disabled as well.</dd> 
<dt><b>bindnow</b></dt> 
<dd>This setting (since dpkg 1.16.1; disabled by default) adds <b>-Wl,-z,now</b> to <b>LDFLAGS</b>. During program load, all dynamic symbols are resolved, allowing for the entire PLT to be marked read-only (due to <b>relro</b> above). The option cannot become enabled if <b>relro</b> is not enabled.</dd> 
<dt><b>pie</b></dt> 
<dd>This setting (since dpkg 1.16.1; with no global default since dpkg 1.18.23, as it is enabled by default now by gcc on the amd64, arm64, armel, armhf, hurd-i386, i386, mips, mipsel, mips64el, powerpc, ppc64, ppc64el, riscv64, s390x, sparc and sparc64 Debian architectures) adds the required options to enable or disable PIE via gcc specs files, if needed, depending on whether gcc injects on that architecture the flags by itself or not. When the setting is enabled and gcc injects the flags, it adds nothing. When the setting is enabled and gcc does not inject the flags, it adds <b>-fPIE</b> (via <i>/usr/share/dpkg/pie-compiler.specs</i>) to <b>CFLAGS</b>, <b>CXXFLAGS</b>, <b>OBJCFLAGS</b>, <b>OBJCXXFLAGS</b>, <b>FFLAGS</b> and <b>FCFLAGS</b>, and <b>-fPIE -pie</b> (via <i>/usr/share/dpkg/pie-link.specs</i>) to <b>LDFLAGS</b>. When the setting is disabled and gcc injects the flags, it adds <b>-fno-PIE</b> (via <i>/usr/share/dpkg/no-pie-compile.specs</i>) to <b>CFLAGS</b>, <b>CXXFLAGS</b>, <b>OBJCFLAGS</b>, <b>OBJCXXFLAGS</b>, <b>FFLAGS</b> and <b>FCFLAGS</b>, and <b>-fno-PIE -no-pie</b> (via <i>/usr/share/dpkg/no-pie-link.specs</i>) to <b>LDFLAGS</b>. <p>Position Independent Executable (PIE) is needed to take advantage of Address Space Layout Randomization (ASLR), supported by some kernel versions. While ASLR can already be enforced for data areas in the stack and heap (brk and mmap), the code areas must be compiled as position-independent. Shared libraries already do this (<b>-fPIC</b>), so they gain ASLR automatically, but binary .text regions need to be built as PIE to gain ASLR. When this happens, ROP (Return Oriented Programming) attacks are much harder since there are no static locations to bounce off of during a memory corruption attack.</p> <p>PIE is not compatible with <b>-fPIC</b>, so in general care must be taken when building shared objects. But because the PIE flags emitted get injected via gcc specs files, it should always be safe to unconditionally set them regardless of the object type being compiled or linked.</p> <p>Static libraries can be used by programs or other shared libraries. Depending on the flags used to compile all the objects within a static library, these libraries will be usable by different sets of objects:</p> </dd>
</dl> <dl> 
<dt>none</dt> 
<dd>Cannot be linked into a PIE program, nor a shared library.</dd> 
<dt><b>-fPIE</b></dt> 
<dd>Can be linked into any program, but not a shared library (recommended).</dd> 
<dt><b>-fPIC</b></dt> 
<dd>Can be linked into any program and shared library.</dd>
</dl> <p>If there is a need to set these flags manually, bypassing the gcc specs injection, there are several things to take into account. Unconditionally and explicitly passing <b>-fPIE</b>, <b>-fpie</b> or <b>-pie</b> to a build-system using libtool is safe as these flags will get stripped when building shared libraries. Otherwise on projects that build both programs and shared libraries you might need to make sure that when building the shared libraries <b>-fPIC</b> is always passed last (so that it overrides any previous <b>-PIE</b>) to compilation flags such as <b>CFLAGS</b>, and <b>-shared</b> is passed last (so that it overrides any previous <b>-pie</b>) to linking flags such as <b>LDFLAGS</b>. <b>Note</b>: This should not be needed with the default gcc specs machinery.</p>
<p>Additionally, since PIE is implemented via a general register, some register starved architectures (but not including i386 anymore since optimizations implemented in gcc &gt;= 5) can see performance losses of up to 15% in very text-segment-heavy application workloads; most workloads see less than 1%. Architectures with more general registers (e.g. amd64) do not see as high a worst-case penalty.</p> <h3>reproducible</h3>
<p>The compile-time options detailed below can be used to help improve build reproducibility or provide additional warning messages during compilation. Except as noted below, these are enabled by default for architectures that support them.</p>
<dl> 
<dt><b>timeless</b></dt> 
<dd>This setting (since dpkg 1.17.14; enabled by default) adds <b>-Wdate-time</b> to <b>CPPFLAGS</b>. This will cause warnings when the <b>__TIME__</b>, <b>__DATE__</b> and <b>__TIMESTAMP__</b> macros are used.</dd> 
<dt><b>fixfilepath</b></dt> 
<dd>This setting (since dpkg 1.19.1; enabled by default) adds <b>-ffile-prefix-map=</b><i>BUILDPATH</i><b>=.</b> to <b>CFLAGS</b>, <b>CXXFLAGS</b>, <b>OBJCFLAGS</b>, <b>OBJCXXFLAGS</b>, <b>FFLAGS</b> and <b>FCFLAGS</b> where <b>BUILDPATH</b> is set to the top-level directory of the package being built. This has the effect of removing the build path from any generated file. <p>If both <b>fixdebugpath</b> and <b>fixfilepath</b> are set, this option takes precedence, because it is a superset of the former.</p> <p><b>Note</b>: If the build process captures the build flags into the resulting built objects, that will make the package unreproducible. And while disabling this option might make some of the objects reproducible again this would also require disabling <b>fixdebugpath</b>, which might make any generated debug symbols objects unreproducible. The ideal fix is to stop capturing build flags.</p> </dd> 
<dt><b>fixdebugpath</b></dt> 
<dd>This setting (since dpkg 1.18.5; enabled by default) adds <b>-fdebug-prefix-map=</b><i>BUILDPATH</i><b>=/usr/src/</b><i>PKGNAME-PKGVER</i> to <b>CFLAGS</b>, <b>CXXFLAGS</b>, <b>OBJCFLAGS</b>, <b>OBJCXXFLAGS</b>, <b>FFLAGS</b> and <b>FCFLAGS</b> where <b>BUILDPATH</b> is set to the top-level directory of the package being built. This has the effect of removing the build path from any generated debug symbols and replacing it with <i>/usr/src/PKGNAME-PKGVER</i>, where <i>PKGNAME</i> is the source package name and <i>PKGVER</i> is the source package version. <p><b>Note</b>: This feature has similar reproducible properties as <b>fixfilepath</b>.</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>There are 2 sets of environment variables doing the same operations, the first one (DEB_<i>flag</i>_<i>op</i>) should never be used within <b>debian/rules</b>. It's meant for any user that wants to rebuild the source package with different build flags. The second set (DEB_<i>flag</i>_MAINT_<i>op</i>) should only be used in <b>debian/rules</b> by package maintainers to change the resulting build flags.</p>
<dl> 
<dt><b>DEB_</b><i>flag</i><b>_SET</b></dt> 
 
<dt><b>DEB_</b><i>flag</i><b>_MAINT_SET</b> (since dpkg 1.16.1)</dt> 
<dd>This variable can be used to force the value returned for the given <i>flag</i>.</dd> 
<dt><b>DEB_</b><i>flag</i><b>_STRIP</b> (since dpkg 1.16.1)</dt> 
 
<dt><b>DEB_</b><i>flag</i><b>_MAINT_STRIP</b> (since dpkg 1.16.1)</dt> 
<dd>This variable can be used to provide a space separated list of options that will be stripped from the set of flags returned for the given <i>flag</i>.</dd> 
<dt><b>DEB_</b><i>flag</i><b>_APPEND</b></dt> 
 
<dt><b>DEB_</b><i>flag</i><b>_MAINT_APPEND</b> (since dpkg 1.16.1)</dt> 
<dd>This variable can be used to append supplementary options to the value returned for the given <i>flag</i>.</dd> 
<dt><b>DEB_</b><i>flag</i><b>_PREPEND</b> (since dpkg 1.16.1)</dt> 
 
<dt><b>DEB_</b><i>flag</i><b>_MAINT_PREPEND</b> (since dpkg 1.16.1)</dt> 
<dd>This variable can be used to prepend supplementary options to the value returned for the given <i>flag</i>.</dd> 
<dt><b>DEB_BUILD_OPTIONS</b></dt> 
 
<dt><b>DEB_BUILD_MAINT_OPTIONS</b> (since dpkg 1.16.1)</dt> 
<dd>These variables can be used by a user or maintainer to disable/enable various area features that affect build flags. The <b>DEB_BUILD_MAINT_OPTIONS</b> variable overrides any setting in the <b>DEB_BUILD_OPTIONS</b> feature areas. See the &quot;FEATURE AREAS&quot; section for details. <p>Some build profiles might currently require their counterpart to also be included in the build options, the list of such build profiles is vendor specific. For more information about build profiles, see <b><a href="/docs/linux/man/1-dpkg-buildpackage/">dpkg-buildpackage</a></b>(1).</p> </dd> 
<dt><b>DEB_VENDOR</b></dt> 
<dd>This setting defines the current vendor. If not set, it will discover the current vendor by reading <b>/etc/dpkg/origins/default</b>.</dd> 
<dt><b>DEB_BUILD_PATH</b></dt> 
<dd>This variable sets the build path (since dpkg 1.18.8) to use in features such as <b>fixfilepath</b> so that they can be controlled by the caller. This variable is currently Debian and derivatives-specific.</dd> 
<dt><b>DEB_BUILD_DEBUGPATH</b></dt> 
<dd>This variable sets the debug build path (since dpkg 1.21.9ubuntu2) to use in features such as <b>fixdebugpath</b> so that they can be controlled by the caller. This variable is currently Ubuntu-specific.</dd> 
<dt><b>DEB_HOST_ARCH</b></dt> 
<dd>Sets the host architecture. This affects the build flags that are emitted, which is typically relevant when cross-compiling, where <b>DEB_HOST_ARCH</b> is different to <b>DEB_BUILD_ARCH</b>.</dd> 
<dt><b>DPKG_COLORS</b></dt> 
<dd>Sets the color mode (since dpkg 1.18.5). The currently accepted values are: <b>auto</b> (default), <b>always</b> and <b>never</b>.</dd> 
<dt><b>DPKG_NLS</b></dt> 
<dd>If set, it will be used to decide whether to activate Native Language Support, also known as internationalization (or i18n) support (since dpkg 1.19.0). The accepted values are: <b>0</b> and <b>1</b> (default).</dd>
</dl> <h2>FILES</h2> <h3>Configuration files</h3>
<dl> 
<dt><b>/etc/dpkg/buildflags.conf</b></dt> 
<dd>System wide configuration file.</dd> 
<dt><b>$XDG_CONFIG_HOME</b><b>/dpkg/buildflags.conf</b> or</dt> 
 
<dt><b>$HOME</b><b>/.config/dpkg/buildflags.conf</b></dt> 
<dd>User configuration file.</dd>
</dl> <h3>Packaging support</h3>
<dl> 
<dt><b>/usr/share/dpkg/buildflags.mk</b></dt> 
<dd>Makefile snippet that loads (and optionally exports) all flags supported by <b>dpkg-buildflags</b> into variables (since dpkg 1.16.1).</dd> 
<dt><b>/usr/share/dpkg/buildtools.mk</b></dt> 
<dd>Makefile snippet that sets suitable host and build tools (and optionally exports them) into variables (since dpkg 1.19.0).</dd>
</dl> <h3>LTO exclusion list</h3>
<dl> 
<dt><b>/usr/share/lto-disabled-list/lto-disabled-list</b></dt> 
<dd>A text file, listing source packages and architectures where LTO should not be enabled, allowing the package to build without modifying it.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To pass build flags to a build command in a Makefile:</p>

<pre> $(MAKE) $(shell dpkg-buildflags --export=cmdline)
 ./configure $(shell dpkg-buildflags --export=cmdline)
</pre>
<p>To set build flags in a shell script or shell fragment, <b>eval</b> can be used to interpret the output and to export the flags in the environment:</p>

<pre> eval &quot;$(dpkg-buildflags --export=sh)&quot; &amp;&amp; make
</pre>
<p>or to set the positional parameters to pass to a command:</p>

<pre> eval &quot;set -- $(dpkg-buildflags --export=cmdline)&quot;
 for dir in a b c; do (cd $dir &amp;&amp; ./configure &quot;$@&quot; &amp;&amp; make); done
</pre> <h3>Usage in debian/rules</h3>
<p>You should call <b>dpkg-buildflags</b> or include <b>buildflags.mk</b> from the <b>debian/rules</b> file to obtain the needed build flags to pass to the build system. Note that older versions of <b>dpkg-buildpackage</b> (before dpkg 1.16.1) exported these flags automatically. However, you should not rely on this, since this breaks manual invocation of <b>debian/rules</b>.</p>
<p>For packages with autoconf-like build systems, you can pass the relevant options to configure or <b><a href="/docs/linux/man/1-make/">make</a></b>(1) directly, as shown above.</p>
<p>For other build systems, or when you need more fine-grained control about which flags are passed where, you can use <b>--get</b>. Or you can include <b>buildflags.mk</b> instead, which takes care of calling <b>dpkg-buildflags</b> and storing the build flags in make variables.</p>
<p>If you want to export all buildflags into the environment (where they can be picked up by your build system):</p>

<pre> DPKG_EXPORT_BUILDFLAGS = 1
 include /usr/share/dpkg/buildflags.mk
</pre>
<p>For some extra control over what is exported, you can manually export the variables (as none are exported by default):</p>

<pre> include /usr/share/dpkg/buildflags.mk
 export CPPFLAGS CFLAGS LDFLAGS
</pre>
<p>And you can of course pass the flags to commands manually:</p>

<pre> include /usr/share/dpkg/buildflags.mk
 build-arch:
        $(CC) -o hello hello.c $(CPPFLAGS) $(CFLAGS) $(LDFLAGS)
</pre>
