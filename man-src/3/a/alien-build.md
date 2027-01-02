---
title: "Alien::Build(3)"
name: "alien-build"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build/"
description: "Alien::Build – Build external dependencies for use in CPAN"
---

<p>Alien::Build – Build external dependencies for use in CPAN</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> my $build = Alien::Build-&gt;load('./alienfile');
 $build-&gt;load_requires('configure');
 $build-&gt;set_prefix('/usr/local');
 $build-&gt;set_stage('/foo/mystage');  # needs to be absolute
 $build-&gt;load_requires($build-&gt;install_type);
 $build-&gt;download;
 $build-&gt;build;
 # files are now in /foo/mystage, it is your job (or
 # ExtUtils::MakeMaker, Module::Build, etc) to copy
 # those files into /usr/local</code></pre><h2>DESCRIPTION</h2>
<p>This module provides tools for building external (non-CPAN) dependencies for CPAN. It is mainly designed to be used at install time of a CPAN client, and work closely with Alien::Base which is used at runtime.</p>
<p>This is the detailed documentation for the Alien::Build class. If you are starting out you probably want to do so from one of these documents:</p>
<dl> 
<dt>Alien::Build::Manual::Alien</dt> 
<dd>A broad overview of &quot;Alien-Build&quot; and its ecosystem.</dd> 
<dt>Alien::Build::Manual::AlienUser</dt> 
<dd>For users of an &quot;Alien::libfoo&quot; that is implemented using Alien::Base. (The developer of &quot;Alien::libfoo&quot; <i>should</i> provide the documentation necessary, but if not, this is the place to start).</dd> 
<dt>Alien::Build::Manual::AlienAuthor</dt> 
<dd>If you are writing your own Alien based on Alien::Build and Alien::Base.</dd> 
<dt>Alien::Build::Manual::FAQ</dt> 
<dd>If you have a common question that has already been answered, like &quot;How do I use alienfile with some build system&quot;.</dd> 
<dt>Alien::Build::Manual::PluginAuthor</dt> 
<dd>This is for the brave souls who want to write plugins that will work with Alien::Build + alienfile.</dd> 
<dt>Alien::Build::Manual::Security</dt> 
<dd>If you are concerned that Aliens might be downloading tarballs off the internet, then this is the place for you. This will discuss some of the risks of downloading (really any) software off the internet and will give you some tools to remediate these risks.</dd>
</dl>
<p>Note that you will not usually create a Alien::Build instance directly, but rather be using a thin installer layer, such as Alien::Build::MM (for use with ExtUtils::MakeMaker) or Alien::Build::MB (for use with Module::Build). One of the goals of this project is to remain installer agnostic.</p> <h2>CONSTRUCTORS</h2> <h3>new</h3>
<pre> my $build = Alien::Build-&gt;new;
</pre>
<p>This creates a new empty instance of Alien::Build. Normally you will want to use &quot;load&quot; below to create an instance of Alien::Build from an alienfile recipe.</p> <h3>load</h3>
<pre> my $build = Alien::Build-&gt;load($alienfile);
</pre>
<p>This creates an Alien::Build instance with the given alienfile recipe.</p> <h3>resume</h3>
<pre> my $build = Alien::Build-&gt;resume($alienfile, $root);
</pre>
<p>Load a checkpointed Alien::Build instance. You will need the original alienfile and the build root (usually &quot;_alien&quot;), and a build that had been properly checkpointed using the &quot;checkpoint&quot; method below.</p> <h2>PROPERTIES</h2>
<p>There are three main properties for Alien::Build. There are a number of properties documented here with a specific usage. Note that these properties may need to be serialized into something primitive like JSON that does not support: regular expressions, code references of blessed objects.</p>
<p>If you are writing a plugin (Alien::Build::Plugin) you should use a prefix like &quot;plugin_<i>name</i>&quot; (where <i>name</i> is the name of your plugin) so that it does not interfere with other plugin or future versions of Alien::Build. For example, if you were writing &quot;Alien::Build::Plugin::Fetch::NewProtocol&quot;, please use the prefix &quot;plugin_fetch_newprotocol&quot;:</p>

<pre> sub init
 {
   my($self, $meta) = @_;
 
   $meta-&gt;prop( plugin_fetch_newprotocol_foo =&gt; 'some value' );
 
   $meta-&gt;register_hook(
     some_hook =&gt; sub {
       my($build) = @_;
       $build-&gt;install_prop-&gt;{plugin_fetch_newprotocol_bar} = 'some other value';
       $build-&gt;runtime_prop-&gt;{plugin_fetch_newprotocol_baz} = 'and another value';
     }
   );
 }
</pre>
<p>If you are writing a alienfile recipe please use the prefix &quot;my_&quot;:</p>

<pre> use alienfile;
 
 meta_prop-&gt;{my_foo} = 'some value';
 
 probe sub {
   my($build) = @_;
   $build-&gt;install_prop-&gt;{my_bar} = 'some other value';
   $build-&gt;install_prop-&gt;{my_baz} = 'and another value';
 };
</pre>
<p>Any property may be used from a command:</p>

<pre> probe [ 'some command %{.meta.plugin_fetch_newprotocol_foo}' ];
 probe [ 'some command %{.install.plugin_fetch_newprotocol_bar}' ];
 probe [ 'some command %{.runtime.plugin_fetch_newprotocol_baz}' ];
 probe [ 'some command %{.meta.my_foo}' ];
 probe [ 'some command %{.install.my_bar}' ];
 probe [ 'some command %{.runtime.my_baz}' ];
</pre> <h3>meta_prop</h3>
<pre> my $href = $build-&gt;meta_prop;
 my $href = Alien::Build-&gt;meta_prop;
</pre>
<p>Meta properties have to do with the recipe itself, and not any particular instance that probes or builds that recipe. Meta properties can be changed from within an alienfile using the &quot;meta_prop&quot; directive, or from a plugin from its &quot;init&quot; method (though should NOT be modified from any hooks registered within that &quot;init&quot; method). This is not strictly enforced, but if you do not follow this rule your recipe will likely be broken.</p>
<dl> 
<dt>arch</dt> 
<dd>This is a hint to an installer like Alien::Build::MM or Alien::Build::MB, that the library or tool contains architecture dependent files and so should be stored in an architecture dependent location. If not specified by your alienfile then it will be set to true.</dd> 
<dt>check_digest</dt> 
<dd>True if cryptographic digest should be checked when files are fetched or downloaded. This is set by Digest negotiator plugin.</dd> 
<dt>destdir</dt> 
<dd>Some plugins (Alien::Build::Plugin::Build::Autoconf for example) support installing via &quot;DESTDIR&quot;. They will set this property to true if they plan on doing such an install. This helps Alien::Build find the staged install files and how to locate them. <p>If available, &quot;DESTDIR&quot; is used to stage install files in a sub directory before copying the files into &quot;blib&quot;. This is generally preferred method if available.</p> </dd> 
<dt>destdir_filter</dt> 
<dd>Regular expression for the files that should be copied from the &quot;DESTDIR&quot; into the stage directory. If not defined, then all files will be copied.</dd> 
<dt>destdir_ffi_filter</dt> 
<dd>Same as &quot;destdir_filter&quot; except applies to &quot;build_ffi&quot; instead of &quot;build&quot;.</dd> 
<dt>digest</dt> 
<dd>This properties contains the cryptographic digests (if any) that should be used when verifying any fetched and downloaded files. It is a hash reference where the key is the filename and the value is an array reference containing a pair of values, the first being the algorithm ('SHA256' is recommended) and the second is the actual digest. The special filename &quot;*&quot; may be specified to indicate that any downloaded file should match that digest. If there are both real filenames and the &quot;*&quot; placeholder, the real filenames will be used for filenames that match and any other files will use the placeholder. Example:  <pre> $build-&gt;meta_prop-&gt;{digest} = {
   'foo-1.00.tar.gz' =&gt; [ SHA256 =&gt; '9feac593aa49a44eb837de52513a57736457f1ea70078346c60f0bfc5f24f2c1' ],
   'foo-1.01.tar.gz' =&gt; [ SHA256 =&gt; '6bbde6a7f10ae5924cf74afc26ff5b7bc4b4f9dfd85c6b534c51bd254697b9e7' ],
   '*'               =&gt; [ SHA256 =&gt; '33a20aae3df6ecfbe812b48082926d55391be4a57d858d35753ab1334b9fddb3' ],
 };
    </pre> <p>Cryptographic signatures will only be checked if the check_digest meta property is set and if the Digest negotiator plugin is loaded. (The Digest negotiator can be used directly, but is also loaded automatically if you use the digest directive is used by the alienfile).</p> </dd> 
<dt>env</dt> 
<dd>Environment variables to override during the build stage.</dd> 
<dt>env_interpolate</dt> 
<dd>Environment variable values will be interpolated with helpers. Example:  <pre> meta-&gt;prop-&gt;{env_interpolate} = 1;
 meta-&gt;prop-&gt;{env}-&gt;{PERL} = '%{perl}';
    </pre> </dd> 
<dt>local_source</dt> 
<dd>Set to true if source code package is available locally. (that is not fetched over the internet). This is computed by default based on the &quot;start_url&quot; property. Can be set by an alienfile or plugin.</dd> 
<dt>platform</dt> 
<dd>Hash reference. Contains information about the platform beyond just $^O.</dd>
</dl> <dl> 
<dt>platform.compiler_type</dt> 
<dd>Refers to the type of flags that the compiler accepts. May be expanded in the future, but for now, will be one of:</dd>
</dl> <dl> 
<dt>microsoft</dt> 
<dd>On Windows when using Microsoft Visual C++</dd> 
<dt>unix</dt> 
<dd>Virtually everything else, including gcc on windows.</dd>
</dl> <p>The main difference is that with Visual C++ &quot;-LIBPATH&quot; should be used instead of &quot;-L&quot;, and static libraries should have the &quot;.LIB&quot; suffix instead of &quot;.a&quot;.</p> <dl> 
<dt>platform.system_type</dt> 
<dd>$^O is frequently good enough to make platform specific logic in your alienfile, this handles the case when $^O can cover platforms that provide multiple environments that Perl might run under. The main example is windows, but others may be added in the future.</dd>
</dl> <dl> 
<dt>unix</dt> 
 
<dt>vms</dt> 
 
<dt>windows-activestate</dt> 
 
<dt>windows-microsoft</dt> 
 
<dt>windows-mingw</dt> 
 
<dt>windows-strawberry</dt> 
 
<dt>windows-unknown</dt> 

</dl> <p>Note that &quot;cygwin&quot; and &quot;msys&quot; are considered &quot;unix&quot; even though they run on windows!</p> <dl> 
<dt>platform.cpu.count</dt> 
<dd>Contains a non-negative integer of available (possibly virtual) CPUs on the system. This can be used by build plugins to build in parallel. The environment variable &quot;ALIEN_CPU_COUNT&quot; can be set to override the CPU count.</dd> 
<dt>platform.cpu.arch.name</dt> 
<dd>Contains a normalized name for the architecture of the current Perl. This can be used by fetch plugins to determine which binary packages to download. The value may be one of the following, but this list will be expanded as needed.</dd>
</dl> <dl> 
<dt>&quot;armel&quot;</dt> 
<dd>32-bit ARM soft-float</dd> 
<dt>&quot;armhf&quot;</dt> 
<dd>32-bit ARM hard-float</dd> 
<dt>&quot;aarch64&quot;</dt> 
<dd>64-bit ARM</dd> 
<dt>&quot;ppc&quot;</dt> 
<dd>32-bit PowerPC (big-endian)</dd> 
<dt>&quot;ppc64&quot;</dt> 
<dd>64-bit PowerPC (big-endian)</dd> 
<dt>&quot;x86&quot;</dt> 
<dd>32-bit Intel (i386, i486, i686)</dd> 
<dt>&quot;x86_64&quot;</dt> 
<dd>64-bit Intel (AMD64)</dd> 
<dt>&quot;unknown&quot;</dt> 
<dd>Unable to detect architecture. Please report this if needed.</dd>
</dl>  
<dl> 
<dt>out_of_source</dt> 
<dd>Build in a different directory from the where the source code is stored. In autoconf this is referred to as a &quot;VPATH&quot; build. Everyone else calls this an &quot;out-of-source&quot; build. When this property is true, instead of extracting to the source build root, the downloaded source will be extracted to an source extraction directory and the source build root will be empty. You can use the &quot;extract&quot; install property to get the location of the extracted source.</dd> 
<dt>network</dt> 
<dd>True if a network fetch is available. This should NOT be set by an alienfile or plugin. This is computed based on the &quot;ALIEN_INSTALL_NETWORK&quot; environment variables.</dd> 
<dt>start_url</dt> 
<dd>The default or start URL used by fetch plugins.</dd>
</dl> <h3>install_prop</h3>
<pre> my $href = $build-&gt;install_prop;
</pre>
<p>Install properties are used during the install phase (either under &quot;share&quot; or &quot;system&quot; install). They are remembered for the entire install phase, but not kept around during the runtime phase. Thus they cannot be accessed from your Alien::Base based module.</p>
<dl> 
<dt>autoconf_prefix</dt> 
<dd>The prefix as understood by autoconf. This is only different on Windows Where MSYS is used and paths like &quot;C:/foo&quot; are represented as &quot;/C/foo&quot; which are understood by the MSYS tools, but not by Perl. You should only use this if you are using Alien::Build::Plugin::Build::Autoconf in your alienfile. This is set during before the build hook is run.</dd> 
<dt>download</dt> 
<dd>The location of the downloaded archive (tar.gz, or similar) or directory. This will be undefined until the archive is actually downloaded.</dd> 
<dt>download_detail</dt> 
<dd>This property contains optional details about a downloaded file. This property is populated by Alien::Build core. This property is a hash reference. The key is the path to the file that has been downloaded and the value is a hash reference with additional detail. All fields are optional.</dd>
</dl> <dl> 
<dt>download_detail.digest</dt> 
<dd>This, if available, with the cryptographic signature that was successfully matched against the downloaded file. It is an array reference with a pair of values, the algorithm (typically something like &quot;SHA256&quot;) and the digest.</dd> 
<dt>download_detail.protocol</dt> 
<dd>This, if available, will be the URL protocol used to fetch the downloaded file.</dd>
</dl> 
<dl> 
<dt>env</dt> 
<dd>Environment variables to override during the build stage. Plugins are free to set additional overrides using this hash.</dd> 
<dt>extract</dt> 
<dd>The location of the last source extraction. For a &quot;out-of-source&quot; build (see the &quot;out_of_source&quot; meta property above), this will only be set once. For other types of builds, the source code may be extracted multiple times, and thus this property may change.</dd> 
<dt>old</dt> 
<dd>[deprecated] <p>Hash containing information on a previously installed Alien of the same name, if available. This may be useful in cases where you want to reuse the previous install if it is still sufficient.</p> </dd>
</dl> <dl> 
<dt>old.prefix</dt> 
<dd>[deprecated] <p>The prefix for the previous install. Versions prior to 1.42 unfortunately had this in typo form of &quot;preifx&quot;.</p> </dd> 
<dt>old.runtime</dt> 
<dd>[deprecated] <p>The runtime properties from the previous install.</p> </dd>
</dl> 
<dl> 
<dt>patch</dt> 
<dd>Directory with patches, if available. This will be &quot;undef&quot; if there are no patches. When initially installing an alien this will usually be a sibling of the &quot;alienfile&quot;, a directory called &quot;patch&quot;. Once installed this will be in the share directory called &quot;_alien/patch&quot;. The former is useful for rebuilding an alienized package using af.</dd> 
<dt>prefix</dt> 
<dd>The install time prefix. Under a &quot;destdir&quot; install this is the same as the runtime or final install location. Under a non-&quot;destdir&quot; install this is the &quot;stage&quot; directory (usually the appropriate share directory under &quot;blib&quot;).</dd> 
<dt>root</dt> 
<dd>The build root directory. This will be an absolute path. It is the absolute form of &quot;./_alien&quot; by default.</dd> 
<dt>stage</dt> 
<dd>The stage directory where files will be copied. This is usually the root of the blib share directory.</dd> 
<dt>system_probe_class</dt> 
<dd>After the probe step this property may contain the plugin class that performed the system probe. It shouldn't be filled in directly by the plugin (instead if should use the hook property &quot;probe_class&quot;, see below). This is optional, and not all probe plugins will provide this information.</dd> 
<dt>system_probe_instance_id</dt> 
<dd>After the probe step this property may contain the plugin instance id that performed the system probe. It shouldn't be filled in directly by the plugin (instead if should use the hook property &quot;probe_instance_id&quot;, see below). This is optional, and not all probe plugins will provide this information.</dd>
</dl> <h3>plugin_instance_prop</h3>
<pre> my $href = $build-&gt;plugin_instance_prop($plugin);
</pre>
<p>This returns the private plugin instance properties for a given plugin. This method should usually only be called internally by plugins themselves to keep track of internal state. Because the content can be used arbitrarily by the owning plugin because it is private to the plugin, and thus is not part of the Alien::Build spec.</p> <h3>runtime_prop</h3>
<pre> my $href = $build-&gt;runtime_prop;
</pre>
<p>Runtime properties are used during the install and runtime phases (either under &quot;share&quot; or &quot;system&quot; install). This should include anything that you will need to know to use the library or tool during runtime, and shouldn't include anything that is no longer relevant once the install process is complete.</p>
<dl> 
<dt>alien_build_version</dt> 
<dd>The version of Alien::Build used to install the library or tool.</dd> 
<dt>alt</dt> 
<dd>Alternate configurations. If the alienized package has multiple libraries this could be used to store the different compiler or linker flags for each library. Typically this will be set by a plugin in the gather stage (for either share or system installs).</dd> 
<dt>cflags</dt> 
<dd>The compiler flags. This is typically set by a plugin in the gather stage (for either share or system installs).</dd> 
<dt>cflags_static</dt> 
<dd>The static compiler flags. This is typically set by a plugin in the gather stage (for either share or system installs).</dd> 
<dt>command</dt> 
<dd>The command name for tools where the name my differ from platform to platform. For example, the GNU version of make is usually &quot;make&quot; in Linux and &quot;gmake&quot; on FreeBSD. This is typically set by a plugin in the gather stage (for either share or system installs).</dd> 
<dt>ffi_name</dt> 
<dd>The name DLL or shared object &quot;name&quot; to use when searching for dynamic libraries at runtime. This is passed into FFI::CheckLib, so if your library is something like &quot;libarchive.so&quot; or &quot;archive.dll&quot; you would set this to &quot;archive&quot;. This may be a string or an array of strings. This is typically set by a plugin in the gather stage (for either share or system installs).</dd> 
<dt>ffi_checklib</dt> 
<dd>This property contains two sub properties:</dd>
</dl> <dl> 
<dt>ffi_checklib.share</dt> 
<dd> <pre> $build-&gt;runtime_prop-&gt;{ffi_checklib}-&gt;{share} = [ ... ];
    </pre> <p>Array of additional FFI::CheckLib flags to pass in to &quot;find_lib&quot; for a &quot;share&quot; install.</p> </dd> 
<dt>ffi_checklib.system</dt> 
<dd>Array of additional FFI::CheckLib flags to pass in to &quot;find_lib&quot; for a &quot;system&quot; install. <p>Among other things, useful for specifying the &quot;try_linker_script&quot; flag:</p>  <pre> $build-&gt;runtime_prop-&gt;{ffi_checklib}-&gt;{system} = [ try_linker_script =&gt; 1 ];
    </pre> </dd>
</dl> <p>This is typically set by a plugin in the gather stage (for either share or system installs).</p> <dl> 
<dt>inline_auto_include</dt> 
<dd>[version 2.53] <p>This property is an array reference of C code that will be passed into Inline::C to make sure that appropriate headers are automatically included. See &quot;auto_include&quot; in Inline::C for details.</p> </dd> 
<dt>install_type</dt> 
<dd>The install type. This is set by AB core after the probe hook is executed. Is one of:</dd>
</dl> <dl> 
<dt>system</dt> 
<dd>For when the library or tool is provided by the operating system, can be detected by Alien::Build, and is considered satisfactory by the &quot;alienfile&quot; recipe.</dd> 
<dt>share</dt> 
<dd>For when a system install is not possible, the library source will be downloaded from the internet or retrieved in another appropriate fashion and built.</dd>
</dl> 
<dl> 
<dt>libs</dt> 
<dd>The library flags. This is typically set by a plugin in the gather stage (for either share or system installs).</dd> 
<dt>libs_static</dt> 
<dd>The static library flags. This is typically set by a plugin in the gather stage (for either share or system installs).</dd> 
<dt>perl_module_version</dt> 
<dd>The version of the Perl module used to install the alien (if available). For example if Alien::curl is installing &quot;libcurl&quot; this would be the version of Alien::curl used during the install step.</dd> 
<dt>prefix</dt> 
<dd>The final install root. This is usually they share directory.</dd> 
<dt>version</dt> 
<dd>The version of the library or tool. This is typically set by a plugin in the gather stage (for either share or system installs).</dd>
</dl> <h3>hook_prop</h3>
<pre> my $href = $build-&gt;hook_prop;
</pre>
<p>Hook properties are for the currently running (if any) hook. They are used only during the execution of each hook and are discarded after. If no hook is currently running then &quot;hook_prop&quot; will return &quot;undef&quot;.</p>
<dl> 
<dt>name</dt> 
<dd>The name of the currently running hook.</dd> 
<dt>version (probe)</dt> 
<dd>Probe and PkgConfig plugins <i>may</i> set this property indicating the version of the alienized package. Not all plugins and configurations may be able to provide this.</dd> 
<dt>probe_class (probe)</dt> 
<dd>Probe and PkgConfig plugins <i>may</i> set this property indicating the plugin class that made the probe. If the probe results in a system install this will be propagated to &quot;system_probe_class&quot; for later use.</dd> 
<dt>probe_instance_id (probe)</dt> 
<dd>Probe and PkgConfig plugins <i>may</i> set this property indicating the plugin instance id that made the probe. If the probe results in a system install this will be propagated to &quot;system_probe_instance_id&quot; for later use.</dd>
</dl> <h2>METHODS</h2> <h3>checkpoint</h3>
<pre> $build-&gt;checkpoint;
</pre>
<p>Save any install or runtime properties so that they can be reloaded on a subsequent run in a separate process. This is useful if your build needs to be done in multiple stages from a &quot;Makefile&quot;, such as with ExtUtils::MakeMaker. Once checkpointed you can use the &quot;resume&quot; constructor (documented above) to resume the probe/build/install] process.</p> <h3>root</h3>
<pre> my $dir = $build-&gt;root;
</pre>
<p>This is just a shortcut for:</p>

<pre> my $root = $build-&gt;install_prop-&gt;{root};
</pre>
<p>Except that it will be created if it does not already exist.</p> <h3>install_type</h3>
<pre> my $type = $build-&gt;install_type;
</pre>
<p>This will return the install type. (See the like named install property above for details). This method will call &quot;probe&quot; if it has not already been called.</p> <h3>is_system_install</h3>
<pre> my $boolean = $build-&gt;is_system_install;
</pre>
<p>Returns true if the alien is a system install type.</p> <h3>is_share_install</h3>
<pre> my $boolean = $build-&gt;is_share_install;
</pre>
<p>Returns true if the alien is a share install type.</p> <h3>download_rule</h3>
<pre> my $rule = $build-&gt;download_rule;
</pre>
<p>This returns install rule as a string. This is determined by the environment and should be one of:</p>
<dl> 
<dt>&quot;warn&quot;</dt> 
<dd>Warn only if fetching via non secure source (secure sources include &quot;https&quot;, and bundled files, may include other encrypted protocols in the future).</dd> 
<dt>&quot;digest&quot;</dt> 
<dd>Require that any downloaded source package have a cryptographic signature in the alienfile and that signature matches what was downloaded.</dd> 
<dt>&quot;encrypt&quot;</dt> 
<dd>Require that any downloaded source package is fetched via secure source.</dd> 
<dt>&quot;digest_or_encrypt&quot;</dt> 
<dd>Require that any downloaded source package is <b>either</b> fetched via a secure source <b>or</b> has a cryptographic signature in the alienfile and that signature matches what was downloaded.</dd> 
<dt>&quot;digest_and_encrypt&quot;</dt> 
<dd>Require that any downloaded source package is <b>both</b> fetched via a secure source <b>and</b> has a cryptographic signature in the alienfile and that signature matches what was downloaded.</dd>
</dl>
<p>The current default is &quot;warn&quot;, but in the near future this will be upgraded to &quot;digest_or_encrypt&quot;.</p> <h3>set_prefix</h3>
<pre> $build-&gt;set_prefix($prefix);
</pre>
<p>Set the final (unstaged) prefix. This is normally only called by Alien::Build::MM and similar modules. It is not intended for use from plugins or from an alienfile.</p> <h3>set_stage</h3>
<pre> $build-&gt;set_stage($dir);
</pre>
<p>Sets the stage directory. This is normally only called by Alien::Build::MM and similar modules. It is not intended for use from plugins or from an alienfile.</p> <h3>requires</h3>
<pre> my $hash = $build-&gt;requires($phase);
</pre>
<p>Returns a hash reference of the modules required for the given phase. Phases include:</p>
<dl> 
<dt>configure</dt> 
<dd>These modules must already be available when the alienfile is read.</dd> 
<dt>any</dt> 
<dd>These modules are used during either a &quot;system&quot; or &quot;share&quot; install.</dd> 
<dt>share</dt> 
<dd>These modules are used during the build phase of a &quot;share&quot; install.</dd> 
<dt>system</dt> 
<dd>These modules are used during the build phase of a &quot;system&quot; install.</dd>
</dl> <h3>load_requires</h3>
<pre> $build-&gt;load_requires($phase);
</pre>
<p>This loads the appropriate modules for the given phase (see &quot;requires&quot; above for a description of the phases).</p> <h3>probe</h3>
<pre> my $install_type = $build-&gt;probe;
</pre>
<p>Attempts to determine if the operating system has the library or tool already installed. If so, then the string &quot;system&quot; will be returned and a system install will be performed. If not, then the string &quot;share&quot; will be installed and the tool or library will be downloaded and built from source.</p>
<p>If the environment variable &quot;ALIEN_INSTALL_TYPE&quot; is set, then that will force a specific type of install. If the detection logic cannot accommodate the install type requested then it will fail with an exception.</p> <h3>download</h3>
<pre> $build-&gt;download;
</pre>
<p>Download the source, usually as a tarball, usually from the internet.</p>
<p>Under a &quot;system&quot; install this does not do anything.</p> <h3>fetch</h3>
<pre> my $res = $build-&gt;fetch;
 my $res = $build-&gt;fetch($url, %options);
</pre>
<p>Fetch a resource using the fetch hook. Returns the same hash structure described below in the fetch hook documentation.</p>
<p>[version 2.39]</p>
<p>As of Alien::Build 2.39, these options are supported:</p>
<dl> 
<dt>http_headers</dt> 
<dd> <pre> my $res = $build-&gt;fetch($url, http_headers =&gt; [ $key1 =&gt; $value1, $key2 =&gt; $value 2, ... ]);
    </pre> <p>Set the HTTP request headers on all outgoing HTTP requests. Note that not all protocols or fetch plugins support setting request headers, but the ones that do not <i>should</i> issue a warning if you try to set request headers and they are not supported.</p> </dd>
</dl> <h3>check_digest</h3>
<p>[experimental]</p>

<pre> my $bool = $build-&gt;check_digest($path);
</pre>
<p>Checks any cryptographic signatures for the given file. The file is specified by $path which may be one of:</p>
<dl> 
<dt>string</dt> 
<dd>Containing the path to the file to be checked.</dd> 
<dt>Path::Tiny</dt> 
<dd>Containing the path to the file to be checked.</dd> 
<dt>&quot;HASH&quot;</dt> 
<dd>A Hash reference containing information about a file. See the fetch hook for details on the format.</dd>
</dl>
<p>Returns true if the cryptographic signature matches, false if cryptographic signatures are disabled. Will throw an exception if the signature does not match, or if no plugin provides the correct algorithm for checking the signature.</p> <h3>decode</h3>
<pre> my $decoded_res = $build-&gt;decode($res);
</pre>
<p>Decode the HTML or file listing returned by &quot;fetch&quot;. Returns the same hash structure described below in the decode hook documentation.</p> <h3>prefer</h3>
<pre> my $sorted_res = $build-&gt;prefer($res);
</pre>
<p>Filter and sort candidates. The preferred candidate will be returned first in the list. The worst candidate will be returned last. Returns the same hash structure described below in the prefer hook documentation.</p> <h3>extract</h3>
<pre> my $dir = $build-&gt;extract;
 my $dir = $build-&gt;extract($archive);
</pre>
<p>Extracts the given archive into a fresh directory. This is normally called internally to Alien::Build, and for normal usage is not needed from a plugin or alienfile.</p> <h3>build</h3>
<pre> $build-&gt;build;
</pre>
<p>Run the build step. It is expected that &quot;probe&quot; and &quot;download&quot; have already been performed. What it actually does depends on the type of install:</p>
<dl> 
<dt>share</dt> 
<dd>The source is extracted, and built as determined by the alienfile recipe. If there is a &quot;gather_share&quot; that will be executed last.</dd> 
<dt>system</dt> 
<dd>The gather_system hook will be executed.</dd>
</dl> <h3>test</h3>
<pre> $build-&gt;test;
</pre>
<p>Run the test phase</p> <h3>clean_install</h3>
<pre> $build-&gt;clean_install
</pre>
<p>Clean files from the final install location. The default implementation removes all files recursively except for the &quot;_alien&quot; directory. This is helpful when you have an old install with files that may break the new build.</p>
<p>For a non-share install this doesn't do anything.</p> <h3>system</h3>
<pre> $build-&gt;system($command);
 $build-&gt;system($command, @args);
</pre>
<p>Interpolates the command and arguments and run the results using the Perl &quot;system&quot; command.</p> <h3>log</h3>
<pre> $build-&gt;log($message);
</pre>
<p>Send a message to the log. By default this prints to &quot;STDOUT&quot;.</p> <h3>meta</h3>
<pre> my $meta = Alien::Build-&gt;meta;
 my $meta = $build-&gt;meta;
</pre>
<p>Returns the meta object for your Alien::Build class or instance. The meta object is a way to manipulate the recipe, and so any changes to the meta object should be made before the &quot;probe&quot;, &quot;download&quot; or &quot;build&quot; steps.</p> <h2>META METHODS</h2> <h3>prop</h3>
<pre> my $href = $build-&gt;meta-&gt;prop;
</pre>
<p>Meta properties. This is the same as calling &quot;meta_prop&quot; on the class or Alien::Build instance.</p> <h3>add_requires</h3>
<pre> Alien::Build-&gt;meta-&gt;add_requires($phase, $module =&gt; $version, ...);
</pre>
<p>Add the requirement to the given phase. Phase should be one of:</p>
<dl> 
<dt>configure</dt> 
 
<dt>any</dt> 
 
<dt>share</dt> 
 
<dt>system</dt> 

</dl> <h3>interpolator</h3>
<pre> my $interpolator = $build-&gt;meta-&gt;interpolator;
 my $interpolator = Alien::Build-&gt;interpolator;
</pre>
<p>Returns the Alien::Build::Interpolate instance for the Alien::Build class.</p> <h3>has_hook</h3>
<pre> my $bool = $build-&gt;meta-&gt;has_hook($name);
 my $bool = Alien::Build-&gt;has_hook($name);
</pre>
<p>Returns if there is a usable hook registered with the given name.</p> <h3>register_hook</h3>
<pre> $build-&gt;meta-&gt;register_hook($name, $instructions);
 Alien::Build-&gt;meta-&gt;register_hook($name, $instructions);
</pre>
<p>Register a hook with the given name. $instruction should be either a code reference, or a command sequence, which is an array reference.</p> <h3>default_hook</h3>
<pre> $build-&gt;meta-&gt;default_hook($name, $instructions);
 Alien::Build-&gt;meta-&gt;default_hook($name, $instructions);
</pre>
<p>Register a default hook, which will be used if the alienfile does not register its own hook with that name.</p> <h3>around_hook</h3>
<pre> $build-&gt;meta-&gt;around_hook($hook_name, $code);
 Alien::Build-&gt;meta-&gt;around_hook($hook_name, $code);
</pre>
<p>Wrap the given hook with a code reference. This is similar to a Moose method modifier, except that it wraps around the given hook instead of a method. For example, this will add a probe system requirement:</p>

<pre> $build-&gt;meta-&gt;around_hook(
   probe =&gt; sub {
     my $orig = shift;
     my $build = shift;
     my $type = $orig-&gt;($build, @_);
     return $type unless $type eq 'system';
     # also require a configuration file
     if(-f '/etc/foo.conf')
     {
       return 'system';
     }
     else
     {
       return 'share';
     }
   },
 );
</pre> <h3>after_hook</h3>
<pre> $build-&gt;meta-&gt;after_hook($hook_name, sub {
   my(@args) = @_;
   ...
 });
</pre>
<p>Execute the given code reference after the hook. The original arguments are passed into the code reference.</p> <h3>before_hook</h3>
<pre> $build-&gt;meta-&gt;before_hook($hook_name, sub {
   my(@args) = @_;
   ...
 });
</pre>
<p>Execute the given code reference before the hook. The original arguments are passed into the code reference.</p> <h3>apply_plugin</h3>
<pre> Alien::Build-&gt;meta-&gt;apply_plugin($name);
 Alien::Build-&gt;meta-&gt;apply_plugin($name, @args);
</pre>
<p>Apply the given plugin with the given arguments.</p> <h2>ENVIRONMENT</h2>
<p>Alien::Build responds to these environment variables:</p>
<dl> 
<dt>ALIEN_BUILD_LOG</dt> 
<dd>The default log class used. See Alien::Build::Log and Alien::Build::Log::Default.</dd> 
<dt>ALIEN_BUILD_PKG_CONFIG</dt> 
<dd>Override the logic in Alien::Build::Plugin::PkgConfig::Negotiate which chooses the best &quot;pkg-config&quot; plugin.</dd> 
<dt>ALIEN_BUILD_POSTLOAD</dt> 
<dd>semicolon separated list of plugins to automatically load after parsing your alienfile.</dd> 
<dt>ALIEN_BUILD_PRELOAD</dt> 
<dd>semicolon separated list of plugins to automatically load before parsing your alienfile.</dd> 
<dt>ALIEN_BUILD_RC</dt> 
<dd>Perl source file which can override some global defaults for Alien::Build, by, for example, setting preload and postload plugins.</dd> 
<dt>ALIEN_DOWNLOAD_RULE</dt> 
<dd>This value determines the rules by which types of downloads are allowed. The legal values listed under &quot;download_rule&quot;, plus &quot;default&quot; which will be the default for the current version of Alien::Build. For this version that default is &quot;warn&quot;.</dd> 
<dt>ALIEN_INSTALL_NETWORK</dt> 
<dd>If set to true (the default), then network fetch will be allowed. If set to false, then network fetch will not be allowed. <p>What constitutes a local vs. network fetch is determined based on the &quot;start_url&quot; and &quot;local_source&quot; meta properties. An alienfile or plugin &quot;could&quot; override this detection (possibly inappropriately), so this variable is not a substitute for properly auditing of Perl modules for environments that require that.</p> </dd> 
<dt>ALIEN_INSTALL_TYPE</dt> 
<dd>If set to &quot;share&quot; or &quot;system&quot;, it will override the system detection logic. If set to &quot;default&quot;, it will use the default setting for the alienfile. The behavior of other values is undefined. <p>Although the recommended way for a consumer to use an Alien::Base based Alien is to declare it as a static configure and build-time dependency, some consumers may prefer to fallback on using an Alien only when the consumer itself cannot detect the necessary package. In some cases the consumer may want the user to opt-in to using an Alien before requiring it.</p> <p>To keep the interface consistent among Aliens, the consumer of the fallback opt-in Alien may fallback on the Alien if the environment variable &quot;ALIEN_INSTALL_TYPE&quot; is set to any value. The rationale is that by setting this environment variable the user is aware that Alien modules may be installed and have indicated consent. The actual implementation of this, by its nature would have to be in the consuming CPAN module.</p> </dd> 
<dt>DESTDIR</dt> 
<dd>This environment variable will be manipulated during a destdir install.</dd> 
<dt>PKG_CONFIG</dt> 
<dd>This environment variable can be used to override the program name for &quot;pkg-config&quot; when using the command line plugin: Alien::Build::Plugin::PkgConfig::CommandLine.</dd> 
<dt>ftp_proxy, all_proxy</dt> 
<dd>If these environment variables are set, it may influence the Download negotiation plugin Alien::Build::Plugin::Download::Negotiate. Other proxy variables may be used by some Fetch plugins, if they support it.</dd>
</dl> <h2>SUPPORT</h2>
<p>The intent of the &quot;Alien-Build&quot; team is to support the same versions of Perl that are supported by the Perl toolchain. As of this writing that means 5.16 and better.</p>
<p>Please feel encouraged to report issues that you encounter to the project GitHub Issue tracker:</p>
<dl> 
<dt>&lt;https://github.com/PerlAlien/Alien-Build/issues&gt;</dt> 

</dl>
<p>Better if you can fix the issue yourself, please feel encouraged to open pull-request on the project GitHub:</p>
<dl> 
<dt>&lt;https://github.com/PerlAlien/Alien-Build/pulls&gt;</dt> 

</dl>
<p>If you are confounded and have questions, join us on the &quot;#native&quot; channel on irc.perl.org. The &quot;Alien-Build&quot; developers frequent this channel and can probably help point you in the right direction. If you don't have an IRC client handy, you can use this web interface:</p>
<dl> 
<dt>&lt;https://chat.mibbit.com/?channel=%23native&amp;server=irc.perl.org&gt;</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Alien::Build::Manual::AlienAuthor, Alien::Build::Manual::AlienUser, Alien::Build::Manual::Contributing, Alien::Build::Manual::FAQ, Alien::Build::Manual::PluginAuthor</p>
<p>alienfile, Alien::Build::MM, Alien::Build::Plugin, Alien::Base, Alien</p> <h2>THANKS</h2>
<p>Alien::Base was originally written by Joel Berger, the rest of this project would not have been possible without him getting the project started. Thanks to his support I have been able to augment the original Alien::Base system with a reliable set of tools (Alien::Build, alienfile, Test::Alien), which make up this toolset.</p>
<p>The original Alien::Base is still copyright (c) 2012-2020 Joel Berger. It has the same license as the rest of the Alien::Build and related tools distributed as &quot;Alien-Build&quot;. Joel Berger thanked a number of people who helped in in the development of Alien::Base, in the documentation for that module.</p>
<p>I would also like to acknowledge the other members of the PerlAlien github organization, Zakariyya Mughal (sivoais, ZMUGHAL) and mohawk (ETJ). Also important in the early development of Alien::Build were the early adopters Chase Whitener (genio, CAPOEIRAB, author of Alien::libuv), William N. Braswell, Jr (willthechill, WBRASWELL, author of Alien::JPCRE2 and Alien::PCRE2) and Ahmad Fatoum (a3f, ATHREEF, author of Alien::libudev and Alien::LibUSB).</p>
<p>The Alien ecosystem owes a debt to Dan Book, who goes by Grinnz on IRC, for answering question about how to use Alien::Build and friends.</p> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Diab Jerius (DJERIUS)</p>
<p>Roy Storey (KIWIROY)</p>
<p>Ilya Pavlov</p>
<p>David Mertens (run4flat)</p>
<p>Mark Nunberg (mordy, mnunberg)</p>
<p>Christian Walde (Mithaldu)</p>
<p>Brian Wightman (MidLifeXis)</p>
<p>Zaki Mughal (zmughal)</p>
<p>mohawk (mohawk2, ETJ)</p>
<p>Vikas N Kumar (vikasnkumar)</p>
<p>Flavio Poletti (polettix)</p>
<p>Salvador Fandiño (salva)</p>
<p>Gianni Ceccarelli (dakkar)</p>
<p>Pavel Shaydo (zwon, trinitum)</p>
<p>Kang-min Liu (劉康民, gugod)</p>
<p>Nicholas Shipp (nshp)</p>
<p>Juan Julián Merelo Guervós (JJ)</p>
<p>Joel Berger (JBERGER)</p>
<p>Petr Písař (ppisar)</p>
<p>Lance Wicks (LANCEW)</p>
<p>Ahmad Fatoum (a3f, ATHREEF)</p>
<p>José Joaquín Atria (JJATRIA)</p>
<p>Duke Leto (LETO)</p>
<p>Shoichi Kaji (SKAJI)</p>
<p>Shawn Laffan (SLAFFAN)</p>
<p>Paul Evans (leonerd, PEVANS)</p>
<p>Håkon Hægland (hakonhagland, HAKONH)</p>
<p>nick nauwelaerts (INPHOBIA)</p>
<p>Florian Weimer</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
