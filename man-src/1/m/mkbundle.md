---

title: "mkbundle(1)"
name: "mkbundle"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkbundle/"
description: "mkbundle, mkbundle2 – Creates a bundled executable."
---

<p>mkbundle, mkbundle2 – Creates a bundled executable.</p> <h2>SYNOPSIS</h2>
<pre><code>mkbundle [options] assembly1 [assembly2 ...]</code></pre><h2>DESCRIPTION</h2>
<p><i>mkbundle</i> generates an executable program that will contain static copies of the assemblies listed on the command line. By default only the assemblies specified in the command line will be included in the bundle. To automatically include all of the dependencies referenced, use the &quot;--deps&quot; command line option.</p>
<p>There are two modes of operation, one uses an existing Mono binary or a server-hosted list of binaries and is enabled when you use either the <b>--cross,</b> <b>--sdk</b> or the <b>--runtime</b> command line options.</p>
<p>An older mechanism creates a small C stub that links against the libmono library to produce a self-contained executable and requires a C compiler. It is described in the &quot;OLD EMBEDDING&quot; section below.</p>
<p>For example, to create a bundle for hello world, use the following command:</p>
<pre>	$ mkbundle -o hello --simple hello.exe
</pre>
<p>You can configure options to be passed to the Mono runtime directly into your executable, for this, use the <i>--options</i> flag. For example, the following disables inlining, by passing the &quot;-O=-inline&quot; command line option to the embedded executable:</p>
<pre>	$ mkbundle -o hello --options -O=-inline --simple hello.exe
</pre>
<pre>The simple version allows for cross-compiling, this requires a Mono
runtime to be installed in the ~/.mono/targets/TARGET/mono to be
available.   You can use the &quot;--local-targets&quot; to list all available
targets, and the &quot;--cross&quot; argument to specify the target, like this:
	$ mkbundle --local-targets	
	Available targets:
		default	- Current System Mono
		4.4.0-macosx-x86
		4.4.0-debian-8-arm64
	$ mkbundle --cross 4.4.0-debian-8-powerpc hello.exe -o hello-debian
</pre>
<p>The above will bundle your native library into hello-debian for a Debian 8 system running on a PowerPC machine.</p>
<p>We provide pre-packages binaries for Mono for various architectures, which allow you to cross compile, use the <b>--list-targets</b> to get a list of all targets supported, and use the <b>--fetch-target</b> flag to retrieve a target that you do not have installed, like this:</p>
<pre>	
	$ mkbundle --list-targets
	Cross-compilation targets available:
	4.4.0-linux-libc2.13-amd64
	4.4.0-linux-libc2.13-armel
	4.4.0-linux-libc2.13-armhf
	4.4.0-linux-libc2.13-i386
	4.4.0-macos-10.7-amd64
	4.4.0-macos-10.7-i386
	4.4.2-linux-libc2.13-amd64
	4.4.2-linux-libc2.13-armel
	4.4.2-linux-libc2.13-armhf
	4.4.2-linux-libc2.13-i386
	4.4.2-macos-10.7-amd64
	4.4.2-macos-10.7-i386
	$ mkbundle --fetch-target 4.4.2-macos-10.7-i386
</pre>
<p>And then you can produce a binary that will run on 32-bit Mono on MacOS:</p>
<pre>	$ mkbundle --cross 4.4.2-macos-10.7-i386 hello.exe -o hello-macos
</pre>
<p>Downloaded targets are stored <b>~/.mono/targets</b> directory.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>--config FILE</i></dt> 
<dd>Specifies that a DLLMAP Mono config file must be bundled as well. In the simple and cross compiler modes, if no config file is specified the one for the current target is picked (either the system one in the case of the simple mode, or the one that came from the cross compilation target for the cross compiling mode).</dd> 
<dt><i>--config-dir DIR</i></dt> 
<dd>When passed, DIR will be set for the MONO_CFG_DIR environment variable</dd> 
<dt><i>--cross target</i></dt> 
<dd>Use this to request mkbundle generate a cross-compiled binary. It Creates a bundle for the specified target platform. The target must be a directory in ~/.mono/targets/ that contains an SDK installation as produced by the mono-package-runtime tool. You can get a list of the precompiled versions of the runtime using --list-targets and you can fetch a specific target using the --fetch-target command line option. <p>This flag is mutually exclusive with <i>--sdk</i> which is used to specify an absolute path to resolve the Mono runtime from and the --runtime option which is used to manually construct the cross-platform package.</p> </dd> 
<dt><i>--deps</i></dt> 
<dd>This option will bundle all of the referenced assemblies for the assemblies listed on the command line option. This is useful to distribute a self-contained image.</dd> 
<dt><i>--env KEY=VALUE</i></dt> 
<dd>Use this to hardcode an environment variable at runtime for KEY to be mapped to VALUE. This is useful in scenarios where you want to enable certain Mono runtime configuration options that are controlled by environment variables.</dd> 
<dt><i>--fetch-target target</i></dt> 
<dd>Downloads a precompiled runtime for the specified target from the Mono distribution site.</dd> 
<dt><i>--i18n encoding</i></dt> 
<dd>Specified which encoding tables to ship with the executable. By default, Mono ships the supporting I18N.dll assembly and the I18N.West.dll assembly. If your application will use the System.Text.Encoding.GetEncoding with encodings other than the West encodings, you should specify them here. <p>You can use the <b>none</b> parameter to request that no implicit encodings should be bundled, including the supporting I18N.dll, use this option if you have ran a linker on your own.</p> <p>You can use the <b>all</b> flag to bundle all available encodings.</p> <p>Or you can use a comma delimited list of the workds CJK, MidWest, Other, Rare and West to specificy which encoding assemblies to distribute.</p> </dd> 
<dt><i>-L path</i></dt> 
<dd>Adds the `path' do the search list for assemblies. The rules are the same as for the compiler -lib: or -L flags.</dd> 
<dt><i>--library [LIB,]PATH</i></dt> 
<dd>Embeds the dynamic library file pointed to by `PATH' and optionally give it the name `LIB' into the bundled executable. This is used to ship native library dependencies that are unpacked at startup and loaded from the runtime. Multiple libraries should be specified in dependency order, where later ones on the command line depend on earlier ones.</dd> 
<dt><i>--lists-targets</i></dt> 
<dd>Lists all of the available local cross compilation targets available as precompiled binaries on the Mono distribution server.</dd> 
<dt><i>--local-targets</i></dt> 
<dd>Lists all of the available local cross compilation targets.</dd> 
<dt><i>--cil-strip PATH</i></dt> 
<dd>Provides a CIL stripper that mkbundle will use if able to. The intended use is to help reduce file size on AOT.</dd> 
<dt><i>--in-tree path/to/mono/source/root</i></dt> 
<dd>Provides mkbundle with a mono source repository from which to pull the necessary headers for compilation. This allows mkbundle to run out of the project's source tree, useful for working with multiple runtimes and for testing without installing.</dd> 
<dt><i>--managed-linker PATH</i></dt> 
<dd>Provides mkbundle access to a managed linker to preprocess the assemblies.</dd> 
<dt><i>--machine-config FILE</i></dt> 
<dd>Uses the given FILE as the machine.config file for the generated application. The machine config contains an XML file that is used by System.Configuration APIs to configure the .NET stack. Typically this is <i>$prefix/etc/mono/4.5/machine.config.</i> <p>If you want to disable this automatic bundling, you can use the <i>--no-machine-config</i> flag. In the simple and cross compiler modes, if no machine.config file is specified the one for the current target is picked (either the system one in the case of the simple mode, or the one that came from the cross compilation target for the cross compiling mode).</p> </dd> 
<dt><i>--no-config</i></dt> 
<dd>In simple or cross compiling mode, this prevents mkbundle from automatically bundling a config file.</dd> 
<dt><i>--nodeps</i></dt> 
<dd>This is the default: <i>mkbundle</i> will only include the assemblies that were specified on the command line to reduce the size of the resulting image created.</dd> 
<dt><i>--no-machine-config</i></dt> 
<dd>In simple or cross compiling mode, this prevents mkbundle from automatically bundling a machine.config file.</dd> 
<dt><i>-o filename</i></dt> 
<dd>Places the output on `out'. If the flag -c is specified, this is the C host program. If not, this contains the resulting executable.</dd> 
<dt><i>--options OPTS</i></dt> 
<dd>Since the resulting executable will be treated as a standalone program, you can use this option to pass configuration options to the Mono runtime and bake those into the resulting executable. These options are specified as <i>OPTS.</i> <p>You can use the above to configure options that you would typically pass on the command line to Mono, before the main program is executed.</p> <p>Additionally, users of your binary can still configure their own options by setting the <i>MONO_ENV_OPTIONS</i> environment variable.</p> </dd> 
<dt><i>--sdk SDK_PATH</i></dt> 
<dd>Use this flag to specify a path from which mkbundle will resolve the Mono SDK from. The SDK path should be the prefix path that you used to configure a Mono installation. And would typically contain files lik <i>SDK_PATH/bin/mono</i> , <i>SDK_PATH/lib/mono/4.5</i> and so on. <p>When this flag is specified, <i>mkbundle</i> will resolve the runtime, the framework libraries, unmanaged resources and configuration files from the files located in this directory.</p> <p>This flag is mutually exlusive with <i>--cross</i></p> </dd> 
<dt><i>--target-server SERVER</i></dt> 
<dd>By default the mkbundle tool will download from a Mono server the target runtimes, you can specify a different server to provide cross-compiled runtimes.</dd> 
<dt><i>--mono-api-struct-path FILE</i></dt> 
<dd>FILE points to a file with the definition of the <i>BundleMonoAPI</i> structure which contains the required pointers to various Mono API functions used throughout the generated code. This mechanism is meant to be used by third parties which embed the Mono runtime and dynamically load and initialize it as part of the application startup, in which case the Mono APIs will not be available for the shared library loader and the bundle will fail to work (one example of such an embedding third party is Xamarin.Android). <p>After providing the definition FILE, the embedder must call the <i>void initialize_mono_api (const BundleMonoAPI *info)</i> function found in the generated code <b>before</b> calling <i>void mono_mkbundle_init ()</i>. The structure passed to <i>initialize_mono_api</i> doesn't need to be dynamically allocated as its contents is copied to the local structure in the generated code and no pointer to the passed structure is retained or used after <i>initialize_mono_api</i> returns.</p> <p>The list of pointers is not documented here. Instead, please look at the <i>bundle-mono-api.inc</i> file found in the mkbundle source directory in your Mono source tree (<i>mcs/tools/mkbundle</i>) or in the Mono's GitHub repository, https://github.com/mono/mono/blob/master/mcs/tools/mkbundle/bundle-mono-api.inc</p> <p>Please note that your structure must match the one expected by your version of the Mono runtime.</p> <p>The file must also define the <i>mkbundle_log_error</i> function with the following signature:</p>  <pre>	static void mkbundle_log_error (const char *format, ...) {}</pre> <p>The function should implement logging API specific to the embedder.</p>  </dd>
</dl> <h2>OLD EMBEDDING</h2>
<p>The old embedding system compiles a small C stub that embeds the C code and compiles the resulting executable using the system compiler. This requires both a working C compiler installation and only works to bundle binaries for the current host.</p>
<p>The feature is still available, but we recommend the simpler, faster and more convenient new mode.</p>
<p>For example, to create a bundle for hello world, use the following command:</p>
<pre>	$ mkbundle -o hello hello.exe</pre>
<p>The above will pull hello.exe into a native program called &quot;hello&quot;. Notice that the produced image still contains the CIL image and no precompilation is done.</p>
<p>In addition, it is possible to control whether <i>mkbundle</i> should compile the resulting executable or not with the -c option. This is useful if you want to link additional libraries or control the generated output in more detail. For example, this could be used to link some libraries statically:</p>
<pre>	$ mkbundle -c -o host.c -oo bundles.o --deps hello.exe
	$ cc host.c bundles.o /usr/lib/libmono.a -lc -lrt</pre>
<p>You may also use <i>mkbundle</i> to generate a bundle you can use when embedding the Mono runtime in a native application. In that case, use both the -c and --nomain options. The resulting host.c file will not have a main() function. Call mono_mkbundle_init() before initializing the JIT in your code so that the bundled assemblies are available to the embedded runtime.</p> <h2>OLD EMBEDDING OPTIONS</h2>
<p>These options can only be used instead of using the <b>--cross, --runtime</b> or <b>--simple</b> options.</p>
<dl> 
<dt><i>-c</i></dt> 
<dd>Produce the stub file, do not compile the resulting stub.</dd> 
<dt><i>-oo filename</i></dt> 
<dd>Specifies the name to be used for the helper object file that contains the bundle.</dd> 
<dt><i>--keeptemp</i></dt> 
<dd>By default <i>mkbundle</i> will delete the temporary files that it uses to produce the bundle. This option keeps the file around.</dd> 
<dt><i>--nomain</i></dt> 
<dd>With the -c option, generate the host stub without a main() function.</dd> 
<dt><i>--static</i></dt> 
<dd>By default <i>mkbundle</i> dynamically links to mono and glib. This option causes it to statically link instead.</dd> 
<dt><i>-z</i></dt> 
<dd>Compresses the assemblies before embedding. This results in smaller executable files, but increases startup time and requires zlib to be installed on the target system.  </dd>
</dl> <h2>AOT Options</h2>
<p>These options support an mkbundle using AOT compilation with static linking. A native compiler toolchain is required.</p>
<dl> 
<dt><i>--aot-runtime PATH</i></dt> 
<dd>Provide the path to the mono runtime to use for AOTing assemblies.</dd> 
<dt><i>--aot-dedup</i></dt> 
<dd>(Experimental) Deduplicate AOT'ed methods based on a unique mangling of method names.</dd> 
<dt><i>--aot-mode MODE</i></dt> 
<dd>MODE can be either &quot;full&quot;, &quot;llvmonly&quot; or &quot;hybrid&quot; at this time. Currently, mkbundle supports four AOT modes. The default mode (this option unset) will AOT methods but will fall back on runtime codegen where it is much faster or offers a more full compatibility profile. The &quot;full&quot; setting will generate the necessary stubs to not require runtime code generation. The &quot;llvmonly&quot; setting does the same as the &quot;full&quot; mode, but forces all codegen to go through the llvm backend. The &quot;hybrid&quot; mode allows the IL to be stripped, similar to the &quot;full&quot; mode, but without fully disabling JIT.  </dd>
</dl> <h2>WINDOWS</h2>
<p>If you are using the old embedding on Windows systems, it possible to use a Unix-like toolchain like cygwin's and install gcc, gcc-mingw packages or use Visual Studio 2015/2017 VC toolchain together with Clang for Visual Studio as assembler. Clang can be installed as an individual component, &quot;Clang/C2&quot;, using Visual Studio installer.</p>
<p>Using Visual Studio toolchain, mkbundle will, by default, use latest installed Visual Studio compiler and linker as well as Windows SDK. If executed from one of the Visual Studio developer command prompts, mkbundle will retrieve information directly from that build environment.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><i>AS</i></dt> 
<dd>Assembler command. The default is &quot;as&quot;. For Visual Studio, default is &quot;clang.exe&quot;. If &quot;clang.exe&quot; for Visual Studio is not installed, mkbundle will fall back using &quot;as&quot;.</dd> 
<dt><i>CC</i></dt> 
<dd>C compiler command. The default is &quot;cc&quot; for Linux, &quot;gcc&quot; for cygwin and &quot;cl.exe&quot; for Visual Studio.</dd> 
<dt><i>MONO_BUNDLED_OPTIONS</i></dt> 
<dd>Options to be passed to the bundled Mono runtime, separated by spaces. See the <a href="/docs/linux/man/1-mono/">mono</a>(1) manual page or run mono --help.</dd>
</dl> <h2>WINDOWS VISUAL STUDIO ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><i>VisualStudioVersion</i></dt> 
<dd>Visual Studio version used in mkbundle build. Default, latest installed Visual Studio version. Values, &quot;14.0&quot; for Visual Studio 2015 or &quot;15.0&quot; for Visual Studio 2017.</dd> 
<dt><i>WindowsSdkVersion</i></dt> 
<dd>Windows SDK version used in mkbundle build. Default/unknown, latest installed Windows SDK. Values, &quot;8.1&quot;, &quot;10.0.10240.0&quot;, &quot;10.0.15063.0&quot; etc.</dd> 
<dt><i>VSCMD_ARG_TGT_ARCH</i></dt> 
<dd>Output target architecture used in mkbundle build. Default/unknown, use architecture of .NET runtime executing mkbundle. Values, &quot;x86&quot; or &quot;x64&quot;. NOTE, when running from a Visual Studio command prompt, this variable should already be set by the command prompt and match the rest of that build environment.</dd> 
<dt><i>INCLUDE</i></dt> 
<dd>Override all custom include paths passed to &quot;cl.exe&quot;. Predefined by Visual Studio developer command prompt or auto detected by mkbundle when undefined.</dd> 
<dt><i>LIB</i></dt> 
<dd>Override all custom library paths passed to &quot;link.exe&quot;. Predefined by Visual Studio developer command prompt or auto detected by mkbundle when undefined.</dd> 
<dt><i>MONOPREFIX</i></dt> 
<dd>Use a custom Mono SDK install root matching the output target architecture (x86/x64). Default, mkbundle will look for installed Mono SDK’s matching targeted architecture.</dd> 
<dt><i>MONOLIB</i></dt> 
<dd>Use a different mono library name or an absolute path to the mono library passed to linker. Default, mkbundle will use default mono library name depending on mkbundle dynamic/static use case. NOTE, supplied mono library needs to match mkbundle dynamic/static use case and target architecture.</dd> 
<dt><i>VCCRT</i></dt> 
<dd>Override C-runtime library linker settings. Default &quot;MD&quot;, mkbundle will use dynamic C-runtime linking on Windows compatible with Mono SDK distribution. If a custom built Mono runtime using static C-Runtime linkage is used, setting this variable to &quot;MT&quot; will link using static C-runtime libraries.</dd> 
<dt><i>VCSUBSYSTEM</i></dt> 
<dd>Override Windows subsystem. Default, &quot;windows&quot;. If console subsystem is preferred, use &quot;console&quot;. NOTE, if console output is expected from output target process then set this variable to &quot;console&quot;.</dd>
</dl> <h2>FILES</h2>
<p>This program will load referenced assemblies from the Mono assembly cache.</p>
<p>Targets are loaded from ~/.mono/targets/TARGETNAME/mono</p>  <h2>MAILING LISTS</h2>
<p>Visit http://lists.ximian.com/mailman/listinfo/mono-devel-list for details.</p> <h2>WEB SITE</h2>
<p>Visit: http://www.mono-project.com for details</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mcs/">mcs</a></b>(1), <b><a href="/docs/linux/man/1-mono/">mono</a></b>(1), <b><a href="/docs/linux/man/5-mono-config/">mono-config</a></b>(5)</p>
