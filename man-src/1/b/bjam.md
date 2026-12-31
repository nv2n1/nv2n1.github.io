---

title: "bjam(1)"
name: "bjam"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bjam/"
description: "B2 – software build tool"
---

<p>B2 – software build tool</p> <h2>DESCRIPTION</h2>
<p>B2 5.3.2 (OS=LINUX)</p>
<p>Project-specific help:</p>
<dl> 
 
<dd>Project has jamfile at Jamroot</dd>
</dl>
<p>Usage:</p>
<dl> 
 
<dd>b2 [options] [properties] [install|stage]</dd> 
 
<dd>Builds and installs Boost.</dd>
</dl>
<p>Targets and Related Options:</p>
<dl> 
<dt>install</dt> 
<dd>Install headers and compiled library files to the</dd> 
<dt>=======</dt> 
<dd>configured locations (below).</dd> 
<dt><b>--prefix=</b>&lt;PREFIX&gt;</dt> 
<dd>Install architecture independent files here. Default: C:\Boost on Windows Default: <i>/usr/local</i> on Unix, Linux, etc.</dd> 
<dt><b>--exec-prefix=</b>&lt;EPREFIX&gt; Install architecture dependent files here.</dt> 
<dd>Default: &lt;PREFIX&gt;</dd> 
<dt><b>--libdir=</b>&lt;LIBDIR&gt;</dt> 
<dd>Install library files here. Default: &lt;EPREFIX&gt;/lib</dd> 
<dt><b>--includedir=</b>&lt;HDRDIR&gt;</dt> 
<dd>Install header files here. Default: &lt;PREFIX&gt;/include</dd> 
<dt><b>--cmakedir=</b>&lt;CMAKEDIR&gt;</dt> 
<dd>Install CMake configuration files here. Default: &lt;LIBDIR&gt;/cmake</dd> 
<dt><b>--no-cmake-config</b></dt> 
<dd>Do not install CMake configuration files.</dd> 
<dt>stage</dt> 
<dd>Build and install only compiled library files to the</dd> 
<dt>=====</dt> 
<dd>stage directory.</dd> 
<dt><b>--stagedir=</b>&lt;STAGEDIR&gt;</dt> 
<dd>Install library files here Default: ./stage</dd>
</dl>
<p>Other Options:</p>
<dl> 
<dt><b>--build-type=</b>&lt;type&gt;</dt> 
<dd>Build the specified pre-defined set of variations of the libraries. Note, that which variants get built depends on what each library supports.</dd> 
<dt><b>--</b> minimal <b>--</b> (default) Builds a minimal set of</dt> 
<dd>variants. On Windows, these are static multithreaded libraries in debug and release modes, using shared runtime. On Linux, these are static and shared multithreaded libraries in release mode.</dd>
<dd><b>--</b> complete <b>--</b> Build all possible variations.</dd></dl>
<dl> 
<dt><b>--build-dir</b>=<i>DIR</i></dt> 
<dd>Build in this location instead of building within the distribution tree. Recommended!</dd> 
<dt><b>--show-libraries</b></dt> 
<dd>Display the list of Boost libraries that require build and installation steps, and then exit.</dd> 
<dt><b>--layout=</b>&lt;layout&gt;</dt> 
<dd>Determine whether to choose library names and header locations such that multiple versions of Boost or multiple compilers can be used on the same system.</dd> 
<dt><b>--</b> versioned <b>--</b> Names of boost binaries include</dt> 
<dd>the Boost version number, name and version of the compiler and encoded build properties. Boost headers are installed in a subdirectory of &lt;HDRDIR&gt; whose name contains the Boost version number.</dd> 
<dt><b>--</b> tagged <b>--</b> Names of boost binaries include the</dt> 
<dd>encoded build properties such as variant and threading, but do not including compiler name and version, or Boost version. This option is useful if you build several variants of Boost, using the same compiler.</dd> 
<dt><b>--</b> system <b>--</b> Binaries names do not include the</dt> 
<dd>Boost version number or the name and version number of the compiler. Boost headers are installed directly into &lt;HDRDIR&gt;. This option is intended for system integrators building distribution packages.</dd> 
<dt>The default value is 'versioned' on Windows, and</dt> 
<dd>'system' on Unix.</dd> 
<dt><b>--buildid</b>=<i>ID</i></dt> 
<dd>Add the specified ID to the name of built libraries. The default is to not add anything.</dd> 
<dt><b>--python-buildid</b>=<i>ID</i></dt> 
<dd>Add the specified ID to the name of built libraries that depend on Python. The default is to not add anything. This ID is added in addition to <b>--buildid</b>.</dd> 
<dt><b>--help</b></dt> 
<dd>This message.</dd> 
<dt><b>--with-</b>&lt;library&gt;</dt> 
<dd>Build and install the specified &lt;library&gt;. If this option is used, only libraries specified using this option will be built.</dd> 
<dt><b>--without-</b>&lt;library&gt;</dt> 
<dd>Do not build, stage, or install the specified &lt;library&gt;. By default, all libraries are built.</dd>
</dl>
<p>Properties:</p>
<dl> 
<dt>toolset=toolset</dt> 
<dd>Indicate the toolset to build with.</dd> 
<dt>variant=debug|release</dt> 
<dd>Select the build variant</dd> 
<dt>link=static|shared</dt> 
<dd>Whether to build static or shared libraries</dd> 
<dt>threading=single|multi</dt> 
<dd>Whether to build single or multithreaded binaries</dd> 
<dt>runtime-link=static|shared</dt> 
<dd>Whether to link to static or shared C and C++ runtime.</dd>
</dl>
<p>General command line usage:</p>
<dl> 
 
<dd>b2 [options] [properties] [targets]</dd> 
 
<dd>Options, properties and targets can be specified in any order.</dd>
</dl>
<p>Important Options:</p>
<dl> 
 
<dd>* <b>--clean</b> Remove targets instead of building * <b>-a</b> Rebuild everything * <b>-n</b> Don't execute the commands, only print them * <b>-d</b>+2 Show commands as they are executed * <b>-d0</b> Suppress all informational messages * <b>-q</b> Stop at first error * <b>--reconfigure</b> Rerun all configuration checks * <b>--durations</b>[=<i>N</i>] Report top N targets by execution time * <b>--debug-configuration</b> Diagnose configuration * <b>--debug-building</b> Report which targets are built with what properties * <b>--debug-generator</b> Diagnose generator search/execution</dd>
</dl>
<p>Further Help:</p>
<dl> 
 
<dd>The following options can be used to obtain additional documentation.</dd> 
 
<dd>* <b>--help-options</b> Print more obscure command line options. * <b>--help-internal</b> B2 implementation details. * <b>--help-doc-options</b> Implementation details doc formatting.</dd>
</dl>
<p>...found 1 target...</p>
