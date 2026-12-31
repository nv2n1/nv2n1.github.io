---
title: "ecm-find-modules(7)"
name: "ecm-find-modules"
section: "7"
letter: "e"
url: "/docs/linux/man/7-ecm-find-modules/"
description: "ecm-find-modules – ECM Find Modules Reference"
---

<p>ecm-find-modules – ECM Find Modules Reference</p> <h2>INTRODUCTION</h2>
<p>Find modules are used by the CMake <b>find_package</b> command to search for packages that do not provide their own CMake package config files. CMake provides an extensive set of find modules, and Extra CMake Modules (ECM) adds to that.</p>
<p>To use ECM’s find modules, you need to tell CMake to find the ECM package, and then add either <b>${ECM_MODULE_PATH}</b> or <b>${ECM_FIND_MODULE_DIR}</b> to the <b>CMAKE_MODULE_PATH</b> variable:</p> 
<pre>find_package(ECM REQUIRED NO_MODULE)
set(CMAKE_MODULE_PATH ${ECM_FIND_MODULE_DIR})
</pre>
<p>Using <b>${ECM_MODULE_PATH}</b> will also make the modules intended for direct use by CMake scripts available (see <b><a href="/docs/linux/man/7-ecm-modules/">ecm-modules</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-ecm-modules/">ecm-modules</a>(7)&gt; and <b><a href="/docs/linux/man/7-ecm-kde-modules/">ecm-kde-modules</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-ecm-kde-modules/">ecm-kde-modules</a>(7)&gt;).</p>
<p>You can also make local copies of find modules using the <b>ecm_use_find_modules</b> function from <b>ECMUseFindModules</b> &lt;#module:ECMUseFindModules&gt;, which is automatically included when ECM is found:</p> 
<pre>find_package(ECM REQUIRED NO_MODULE)
ecm_use_find_modules(
    DIR &quot;${CMAKE_BINARY_DIR}/cmake&quot;
    MODULES FindEGL.cmake
)
set(CMAKE_MODULE_PATH &quot;${CMAKE_BINARY_DIR}/cmake&quot;)
</pre>
<p>This allows selective use of ECM’s find modules, and the NO_OVERRIDE argument can be used to ensure that if CMake ships its own version of that find module, it will be used instead.</p> <h2>ALL FIND MODULES</h2> <h3>Find7Zip</h3>
<p>Try to find 7-Zip.</p>
<p>If the 7-Zip executable is not in your PATH, you can provide an alternative name or full path location with the <b>7Zip_EXECUTABLE</b> variable.</p>
<p>This will define the following variables:</p> <dl> 
<dt><b><b>7Zip_FOUND</b></b></dt> 
<dd>TRUE if 7-Zip is available</dd> 
<dt><b><b>7Zip_EXECUTABLE</b></b></dt> 
<dd>Path to 7-Zip executable</dd>
</dl><p>If <b>7Zip_FOUND</b> is TRUE, it will also define the following imported target:</p> <dl> 
<dt><b><b>7Zip::7Zip</b></b></dt> 
<dd>Path to 7-Zip executable</dd>
</dl><p><b>Note:</b></p> <p>It will see to only find the original 7-Zip, not one of the p7zip forks.</p><p>Since 5.113.0.</p> <h3>Find7z</h3>
<p>Try to find 7z.</p>
<p>If the 7z executable is not in your PATH, you can provide an alternative name or full path location with the <b>7z_EXECUTABLE</b> variable.</p>
<p>This will define the following variables:</p> <dl> 
<dt><b><b>7z_FOUND</b></b></dt> 
<dd>TRUE if 7z is available</dd> 
<dt><b><b>7z_EXECUTABLE</b></b></dt> 
<dd>Path to 7z executable</dd>
</dl><p>If <b>7z_FOUND</b> is TRUE, it will also define the following imported target:</p> <dl> 
<dt><b><b>7z::7z</b></b></dt> 
<dd>Path to 7z executable</dd>
</dl><p><b>Note:</b></p> <p>Only works on Windows.</p><p>Deprecated: since 5.113, use <b>Find7Zip</b> &lt;#find-module:Find7Zip&gt;.</p>
<p>Since 5.85.0.</p> <h3>FindCanberra</h3>
<p>Try to find Canberra event sound library.</p>
<p>This will define the following variables:</p> <dl> 
<dt><b><b>Canberra_FOUND</b></b></dt> 
<dd>True if (the requested version of) Canberra is available</dd> 
<dt><b><b>Canberra_VERSION</b></b></dt> 
<dd>The version of Canberra</dd> 
<dt><b><b>Canberra_LIBRARIES</b></b></dt> 
<dd>The libraries of Canberra for use with target_link_libraries()</dd> 
<dt><b><b>Canberra_INCLUDE_DIRS</b></b></dt> 
<dd>The include dirs of Canberra for use with target_include_directories()</dd>
</dl><p>If <b>Canberra_FOUND</b> is TRUE, it will also define the following imported target:</p> <dl> 
<dt><b><b>Canberra::Canberra</b></b></dt> 
<dd>The Canberra library</dd>
</dl><p>In general we recommend using the imported target, as it is easier to use. Bear in mind, however, that if the target is in the link interface of an exported library, it must be made available by the package config file.</p>
<p>Since 5.56.0.</p> <h3>FindEGL</h3>
<p>Try to find EGL.</p>
<p>This will define the following variables:</p> <dl> 
<dt><b><b>EGL_FOUND</b></b></dt> 
<dd>True if (the requested version of) EGL is available</dd> 
<dt><b><b>EGL_VERSION</b></b></dt> 
<dd>The version of EGL; note that this is the API version defined in the headers, rather than the version of the implementation (eg: Mesa)</dd> 
<dt><b><b>EGL_LIBRARIES</b></b></dt> 
<dd>This can be passed to target_link_libraries() instead of the <b>EGL::EGL</b> target</dd> 
<dt><b><b>EGL_INCLUDE_DIRS</b></b></dt> 
<dd>This should be passed to target_include_directories() if the target is not used for linking</dd> 
<dt><b><b>EGL_DEFINITIONS</b></b></dt> 
<dd>This should be passed to target_compile_options() if the target is not used for linking</dd>
</dl><p>If <b>EGL_FOUND</b> is TRUE, it will also define the following imported target:</p> <dl> 
<dt><b><b>EGL::EGL</b></b></dt> 
<dd>The EGL library</dd>
</dl><p>In general we recommend using the imported target, as it is easier to use. Bear in mind, however, that if the target is in the link interface of an exported library, it must be made available by the package config file.</p>
<p>Since pre-1.0.0.</p> <h3>FindFFmpeg</h3>
<p>Try to find FFmpeg components.</p>
<p>The following components are available:</p> 
<pre>AVCODEC  AVFILTER    AVDEVICE  AVFORMAT
AVUTIL   SWRESAMPLE  SWSCALE   POSTPROCESS
</pre>
<p>If no components are specified in the find_module call, the following ones will be chosen as default:</p> 
<pre>AVFORMAT AVUTIL AVCODEC
</pre>
<h3>Imported Targets</h3>
<p>This module provides the following imported targets, if found:</p> <dl> 
<dt><b><b>FFmpeg::FFmpeg</b></b></dt> 
<dd>For all the required FFmpeg components</dd> 
<dt><b><b>FFmpeg::&lt;component&gt;</b></b></dt> 
<dd>For each &lt;component&gt; that was found</dd>
</dl><h3>Result Variables</h3>
<p>This will define the following variables:</p> <dl> 
<dt><b><b>FFMPEG_FOUND</b></b></dt> 
<dd>System has the all required components.</dd> 
<dt><b><b>FFMPEG_INCLUDE_DIRS</b></b></dt> 
<dd>Include directory necessary for using the required components headers.</dd> 
<dt><b><b>FFMPEG_LIBRARIES</b></b></dt> 
<dd>Link these to use the required FFmpeg components.</dd> 
<dt><b><b>FFMPEG_DEFINITIONS</b></b></dt> 
<dd>Compiler switches required for using the required FFmpeg components.</dd>
</dl><p>Additionally for each of the components, the following variables will be defined:</p> <dl> 
<dt><b><b>&lt;component&gt;_FOUND</b></b></dt> 
<dd>True if (the requestion version of) &lt;component&gt; is available</dd> 
<dt><b><b>&lt;component&gt;_INCLUDE_DIRS</b></b></dt> 
<dd>Include directory necessary for using the &lt;component&gt; headers</dd> 
<dt><b><b>&lt;component&gt;_LIBRARIES</b></b></dt> 
<dd>Link these to use &lt;component&gt;</dd> 
<dt><b><b>&lt;component&gt;_DEFINITIONS</b></b></dt> 
<dd>Compiler switches required for using &lt;component&gt;</dd> 
<dt><b><b>&lt;component&gt;_VERSION</b></b></dt> 
<dd>The components version (NOTE: always empty on Windows)</dd>
</dl><p>As the versions of the various FFmpeg components differ for a given release, and CMake supports only one common version for all components, use the following to specify required versions for multiple components:</p> 
<pre>find_package(FFmpeg 57.48 COMPONENTS AVCODEC)
find_package(FFmpeg 57.40 COMPONENTS AVFORMAT)
find_package(FFmpeg 55.27 COMPONENTS AVUTIL)
</pre>
<p>NOTE: version checking is skipped on Windows</p>
<p>Since 6.20.0.</p> <h3>FindGLIB2</h3>
<p>Try to locate the GLib2 library. If found, this will define the following variables:</p> <dl> 
<dt><b><b>GLIB2_FOUND</b></b></dt> 
<dd>True if the GLib2 library is available</dd> 
<dt><b><b>GLIB2_INCLUDE_DIRS</b></b></dt> 
<dd>The GLib2 include directories</dd> 
<dt><b><b>GLIB2_LIBRARIES</b></b></dt> 
<dd>The GLib2 libraries for linking</dd> 
<dt><b><b>GLIB2_INCLUDE_DIR</b></b></dt> 
<dd>Deprecated, use <b>GLIB2_INCLUDE_DIRS</b></dd> 
<dt><b><b>GLIB2_LIBRARY</b></b></dt> 
<dd>Deprecated, use <b>GLIB2_LIBRARIES</b></dd>
</dl><p>If <b>GLIB2_FOUND</b> is TRUE, it will also define the following imported target:</p> <dl> 
<dt><b><b>GLIB2::GLIB2</b></b></dt> 
<dd>The GLIB2 library</dd> 
<dt><b><b>GLIB2::GTHREAD2</b></b></dt> 
<dd>The GThread2 library (since 6.7.0)</dd> 
<dt><b><b>GLIB2::GOBJECT</b></b></dt> 
<dd>The GObject library (since 6.7.0)</dd> 
<dt><b><b>GLIB2::GIO</b></b></dt> 
<dd>The GIO library (since 6.7.0)</dd>
</dl><p>Since 5.41.0.</p> <h3>FindGperf</h3>
<p>Try to find GNU gperf.</p>
<p>If the gperf executable is not in your PATH, you can provide an alternative name or full path location with the <b>Gperf_EXECUTABLE</b> variable.</p>
<p>This will define the following variables:</p> <dl> 
<dt><b><b>Gperf_FOUND</b></b></dt> 
<dd>True if gperf is available.</dd> 
<dt><b><b>Gperf_EXECUTABLE</b></b></dt> 
<dd>The gperf executable.</dd> 
<dt><b><b>Gperf_VERSION</b></b></dt> 
<dd>The gperf version. (since 5.85)</dd>
</dl><p>If <b>Gperf_FOUND</b> is TRUE, it will also define the following imported target:</p> <dl> 
<dt><b><b>GPerf::Gperf</b></b></dt> 
<dd>The gperf executable.</dd>
</dl><p>and the following public function:</p> 
<pre>ecm_gperf_generate(&lt;GperfInput&gt; &lt;OutputFile&gt; &lt;OutputVariable(|target (since 5.83))&gt;
                   [GENERATION_FLAGS &lt;flags&gt;])
</pre>
<p>Run <b>gperf</b> on <b>&lt;GperfInput&gt;</b> to generate <b>&lt;OutputFile&gt;</b>, adding it to the <b>&lt;OutputVariable&gt;</b> variable which contains the source for the target where <b>&lt;OutputFile&gt;</b> is going to be built or, since KF 5.83, if the given argument is a target, to the list of private sources of that target. The target must not be an alias. The optional <b>GENERATION_FLAGS</b> argument is needed to pass extra parameters to <b>gperf</b> (note you cannot override that way the output file).</p>
<p>A simple invocation would be:</p> 
<pre>ecm_gperf_generate(simple.gperf ${CMAKE_CURRENT_BINARY_DIR}/simple.h MySources)
</pre>
<p>Since 5.35.0.</p> <h3>FindGradle</h3>
<p>Provides the ability to build Android AAR libraries using Gradle.</p>
<p>This relies on the Qt provided Gradle, so a Qt for Android installation is required.</p> 
<pre>gradle_add_aar(&lt;target&gt;
               BUIDLFILE build.gradle
               NAME &lt;aar-name&gt;)
</pre>
<p>This builds an Android AAR library using the given <b>build.gradle</b> file.</p> 
<pre>gradle_install_aar(&lt;target&gt;
                   DESTINATION &lt;dest&gt;)
</pre>
<p>Installs a Android AAR library that has been created with <b>gradle_add_aar</b>.</p>
<p>Since 5.76.0.</p> <h3>FindIcoTool</h3>
<p>Try to find icotool.</p>
<p>If the icotool executable is not in your PATH, you can provide an alternative name or full path location with the <b>IcoTool_EXECUTABLE</b> variable.</p>
<p>This will define the following variables:</p> <dl> 
<dt><b><b>IcoTool_FOUND</b></b></dt> 
<dd>True if icotool is available.</dd> 
<dt><b><b>IcoTool_EXECUTABLE</b></b></dt> 
<dd>The icotool executable.</dd>
</dl><p>If <b>IcoTool_FOUND</b> is TRUE, it will also define the following imported target:</p> <dl> 
<dt><b><b>IcoTool::IcoTool</b></b></dt> 
<dd>The icotool executable.</dd>
</dl><p>Since 5.49.</p> <h3>FindInotify</h3> <dl> 
<dt><b>Try to find inotify on this system. This finds:</b></dt> 

</dl> <ul> <li>libinotify on Unix like systems, or</li> <li>the kernel’s inotify.</li>
</ul>
<p>This will define the following variables:</p> <dl> 
<dt><b><b>Inotify_FOUND</b></b></dt> 
<dd>True if inotify is available</dd> 
<dt><b><b>Inotify_LIBRARIES</b></b></dt> 
<dd>This has to be passed to target_link_libraries()</dd> 
<dt><b><b>Inotify_INCLUDE_DIRS</b></b></dt> 
<dd>This has to be passed to target_include_directories()</dd>
</dl><p>On some platforms like Linux and SunOS, the libraries and include directories are empty, even though <b>Inotify_FOUND</b> may be set to TRUE. This is because no special includes or libraries are needed. On other systems these may be needed to use inotify.</p>
<p>Since 5.32.0.</p> <h3>FindIsoCodes</h3>
<p>Try to find iso-codes data files. Once done this will define:</p> <dl> 
<dt><b><b>IsoCodes_FOUND</b></b></dt> 
<dd>Whether the system has iso-codes</dd> 
<dt><b><b>IsoCodes_PREFIX</b></b></dt> 
<dd>The location in which the iso-codes data files are found</dd> 
<dt><b><b>IsoCodes_DOMAINS</b></b></dt> 
<dd>The available domains provided by iso-codes</dd>
</dl><p>Since 5.80.0.</p> <h3>FindKF5</h3>
<p>Find KDE Frameworks 5 with a single find_package() call.</p>
<p>This will use the package config files provided by the individual frameworks. For example, if you wish to find KArchive, which presents itself to CMake as KF5Archive (ie: you would do <b>find_package(KF5Archive)</b> to find it directly), you can do</p> 
<pre>find_package(KF5 COMPONENTS Archive)
</pre>
<p>If all the required components (those given in the COMPONENTS argument, but not those given in the OPTIONAL_COMPONENTS argument) are found, <b>KF5_FOUND</b> will be set to true. Otherwise, it will be set to false.</p>
<p>Since pre-1.0.0.</p> <h3>FindKF6</h3>
<p>Find KDE Frameworks 6 with a single find_package() call.</p>
<p>This will use the package config files provided by the individual frameworks. For example, if you wish to find KArchive, which presents itself to CMake as KF6Archive (ie: you would do <b>find_package(KF6Archive)</b> to find it directly), you can do</p> 
<pre>find_package(KF6 COMPONENTS Archive)
</pre>
<p>If all the required components (those given in the COMPONENTS argument, but not those given in the OPTIONAL_COMPONENTS argument) are found, <b>KF6_FOUND</b> will be set to true. Otherwise, it will be set to false.</p>
<p>Since 6.0.0.</p> <h3>FindLibExiv2</h3>
<p>Try to find the Exiv2 library.</p>
<p>This will define the following variables:</p> <dl> 
<dt><b><b>LibExiv2_FOUND</b></b></dt> 
<dd>True if (the requested version of) Exiv2 is available</dd> 
<dt><b><b>LibExiv2_VERSION</b></b></dt> 
<dd>The version of Exiv2</dd> 
<dt><b><b>LibExiv2_INCLUDE_DIRS</b></b></dt> 
<dd>The include dirs of Exiv2 for use with target_include_directories()</dd> 
<dt><b><b>LibExiv2_LIBRARIES</b></b></dt> 
<dd>The Exiv2 library for use with target_link_libraries(). This can be passed to target_link_libraries() instead of the <b>LibExiv2::LibExiv2</b> target</dd>
</dl><p>If <b>LibExiv2_FOUND</b> is TRUE, it will also define the following imported target:</p> <dl> 
<dt><b><b>LibExiv2::LibExiv2</b></b></dt> 
<dd>The Exiv2 library</dd>
</dl><p>In general we recommend using the imported target, as it is easier to use. Bear in mind, however, that if the target is in the link interface of an exported library, it must be made available by the package config file.</p>
<p>Since 5.53.0.</p> <h3>FindLibGit2</h3>
<p>Try to find libgit2 on a Unix system.</p>
<p>This will define the following variables:</p> <dl> 
<dt><b><b>LIBGIT2_FOUND</b></b></dt> 
<dd>True if (the requested version of) libgit2 is available</dd> 
<dt><b><b>LIBGIT2_VERSION</b></b></dt> 
<dd>The version of libgit2</dd> 
<dt><b><b>LIBGIT2_LIBRARIES</b></b></dt> 
<dd>This can be passed to target_link_libraries() instead of the <b>LibGit2::LibGit2</b> target</dd> 
<dt><b><b>LIBGIT2_INCLUDE_DIRS</b></b></dt> 
<dd>This should be passed to target_include_directories() if the target is not used for linking</dd> 
<dt><b><b>LIBGIT2_DEFINITIONS</b></b></dt> 
<dd>This should be passed to target_compile_options() if the target is not used for linking</dd>
</dl><p>If <b>LIBGIT2_FOUND</b> is TRUE, it will also define the following imported target:</p> <dl> 
<dt><b><b>LibGit2::LibGit2</b></b></dt> 
<dd>The libgit2 library</dd>
</dl><p>In general we recommend using the imported target, as it is easier to use. Bear in mind, however, that if the target is in the link interface of an exported library, it must be made available by the package config file.</p>
<p>Since 1.3.0.</p> <h3>FindLibMount</h3>
<p>Try to find the libmount library (part of util-linux), once done this will define:</p> <dl> 
<dt><b><b>LibMount_FOUND</b></b></dt> 
<dd>LibMount was found on the system.</dd> 
<dt><b><b>LibMount_INCLUDE_DIRS</b></b></dt> 
<dd>The libmount include directory.</dd> 
<dt><b><b>LibMount_LIBRARIES</b></b></dt> 
<dd>The libmount libraries.</dd> 
<dt><b><b>LibMount_VERSION</b></b></dt> 
<dd>The libmount version.</dd>
</dl><p>If <b>LibMount_FOUND</b> is TRUE, it will also define the following imported target:</p> <dl> 
<dt><b><b>LibMount::LibMount</b></b></dt> 
<dd>The libmount library</dd>
</dl><p>Since 5.83.0</p> <h3>FindLibcap</h3>
<p>Try to find the setcap binary and cap libraries</p>
<p>This will define:</p> <dl> 
<dt><b><b>Libcap_FOUND</b></b></dt> 
<dd>system has the cap library and setcap binary</dd> 
<dt><b><b>Libcap_LIBRARIES</b></b></dt> 
<dd>cap libraries to link against</dd> 
<dt><b><b>SETCAP_EXECUTABLE</b></b></dt> 
<dd>path of the setcap binary</dd> 
<dt><b>In addition, the following targets are defined:</b></dt> 
<dd><b>Libcap::SetCapabilities</b></dd>
</dl><p>Since 5.80.0</p> <h3>FindOpenEXR</h3>
<p>Try to find the OpenEXR libraries.</p>
<p>This will define the following variables:</p> <dl> 
<dt><b><b>OpenEXR_FOUND</b></b></dt> 
<dd>True if OpenEXR is available</dd> 
<dt><b><b>OpenEXR_LIBRARIES</b></b></dt> 
<dd>Link to these to use OpenEXR</dd> 
<dt><b><b>OpenEXR_INCLUDE_DIRS</b></b></dt> 
<dd>Include directory for OpenEXR</dd> 
<dt><b><b>OpenEXR_DEFINITIONS</b></b></dt> 
<dd>Compiler flags required to link against OpenEXR</dd>
</dl><p>and the following imported targets:</p> <dl> 
<dt><b><b>OpenEXR::IlmImf</b></b></dt> 
<dd>The OpenEXR core library</dd>
</dl><p>In general we recommend using the imported target, as it is easier to use. Bear in mind, however, that if the target is in the link interface of an exported library, it must be made available by the package config file.</p>
<p>Since pre-1.0.0.</p> <h3>FindPhoneNumber</h3>
<p>Try to find PhoneNumber.</p>
<p>This is a component-based find module, which makes use of the COMPONENTS and OPTIONAL_COMPONENTS arguments to find_module. The following components are available:</p> 
<pre>PhoneNumber  GeoCoding
</pre>
<p>If no components are specified, this module will act as though all components were passed to OPTIONAL_COMPONENTS.</p>
<p>This module will define the following variables, independently of the components searched for or found:</p> <dl> 
<dt><b><b>PhoneNumber_FOUND</b></b></dt> 
<dd>True if (the requestion version of) PhoneNumber is available</dd>
</dl><p>For each searched-for components, <b>PhoneNumber_&lt;component&gt;_FOUND</b> will be set to TRUE if the corresponding library was found, and FALSE otherwise. If <b>PhoneNumber_&lt;component&gt;_FOUND</b> is TRUE, the imported target <b>PhoneNumber::&lt;component&gt;</b> will be defined.</p>
<p>Since 5.54.0.</p> <h3>FindPoppler</h3>
<p>Try to find Poppler.</p>
<p>This is a component-based find module, which makes use of the COMPONENTS and OPTIONAL_COMPONENTS arguments to find_module. The following components are available:</p> 
<pre>Core  Cpp  Qt5  Qt4  Glib
</pre>
<p>If no components are specified, this module will act as though all components were passed to OPTIONAL_COMPONENTS.</p>
<p>This module will define the following variables, independently of the components searched for or found:</p> <dl> 
<dt><b><b>Poppler_FOUND</b></b></dt> 
<dd>TRUE if (the requested version of) Poppler is available</dd> 
<dt><b><b>Poppler_VERSION</b></b></dt> 
<dd>Found Poppler version</dd> 
<dt><b><b>Poppler_TARGETS</b></b></dt> 
<dd>A list of all targets imported by this module (note that there may be more than the components that were requested)</dd> 
<dt><b><b>Poppler_LIBRARIES</b></b></dt> 
<dd>This can be passed to target_link_libraries() instead of the imported targets</dd> 
<dt><b><b>Poppler_INCLUDE_DIRS</b></b></dt> 
<dd>This should be passed to target_include_directories() if the targets are not used for linking</dd> 
<dt><b><b>Poppler_DEFINITIONS</b></b></dt> 
<dd>This should be passed to target_compile_options() if the targets are not used for linking</dd>
</dl><p>For each searched-for components, <b>Poppler_&lt;component&gt;_FOUND</b> will be set to TRUE if the corresponding Poppler library was found, and FALSE otherwise. If <b>Poppler_&lt;component&gt;_FOUND</b> is TRUE, the imported target <b>Poppler::&lt;component&gt;</b> will be defined. This module will also attempt to determine <b>Poppler_*_VERSION</b> variables for each imported target, although <b>Poppler_VERSION</b> should normally be sufficient.</p>
<p>In general we recommend using the imported targets, as they are easier to use and provide more control. Bear in mind, however, that if any target is in the link interface of an exported library, it must be made available by the package config file.</p>
<p>Since 5.19</p> <h3>FindPulseAudio</h3>
<p>Try to locate the PulseAudio library. If found, this will define the following variables:</p> <dl> 
<dt><b><b>PulseAudio_FOUND</b></b></dt> 
<dd>True if the system has the PulseAudio library of at least the minimum version specified by either the version parameter to find_package() or the variable PulseAudio_MINIMUM_VERSION</dd> 
<dt><b><b>PulseAudio_INCLUDE_DIRS</b></b></dt> 
<dd>The PulseAudio include directory</dd> 
<dt><b><b>PulseAudio_LIBRARIES</b></b></dt> 
<dd>The PulseAudio libraries for linking</dd> 
<dt><b><b>PulseAudio_MAINLOOP_LIBRARY</b></b></dt> 
<dd>The libraries needed to use PulseAudio Mainloop</dd> 
<dt><b><b>PulseAudio_VERSION</b></b></dt> 
<dd>The version of PulseAudio that was found</dd> 
<dt><b><b>PulseAudio_INCLUDE_DIR</b></b></dt> 
<dd>Deprecated, use <b>PulseAudio_INCLUDE_DIRS</b></dd> 
<dt><b><b>PulseAudio_LIBRARY</b></b></dt> 
<dd>Deprecated, use <b>PulseAudio_LIBRARIES</b></dd>
</dl><p>If <b>PulseAudio_FOUND</b> is TRUE, it will also define the following imported target:</p> <dl> 
<dt><b><b>PulseAudio::PulseAudio</b></b></dt> 
<dd>The PulseAudio library</dd>
</dl><p>Since 5.41.0.</p> <h3>FindQtWaylandScanner</h3>
<p>Try to find qtwaylandscanner.</p>
<p>If the qtwaylandscanner executable is not in your PATH, you can provide an alternative name or full path location with the <b>QtWaylandScanner_EXECUTABLE</b> variable.</p>
<p>This will define the following variables:</p> <dl> 
<dt><b><b>QtWaylandScanner_FOUND</b></b></dt> 
<dd>True if qtwaylandscanner is available</dd> 
<dt><b><b>QtWaylandScanner_EXECUTABLE</b></b></dt> 
<dd>The qtwaylandscanner executable.</dd>
</dl><p>If <b>QtWaylandScanner_FOUND</b> is TRUE, it will also define the following imported target:</p> <dl> 
<dt><b><b>Wayland::QtScanner</b></b></dt> 
<dd>The qtwaylandscanner executable.</dd>
</dl><p>This module provides the following functions to generate C++ protocol implementations:</p> <ul> <li><b>ecm_add_qtwayland_client_protocol</b></li> <li><b>ecm_add_qtwayland_server_protocol</b></li>
</ul>

<pre>ecm_add_qtwayland_client_protocol(&lt;target&gt;
                                  PROTOCOL &lt;xmlfile&gt;
                                  BASENAME &lt;basename&gt;
                                  [PREFIX &lt;prefix&gt;]
                                  [PRIVATE_CODE])
ecm_add_qtwayland_client_protocol(&lt;source_files_var&gt;
                                  PROTOCOL &lt;xmlfile&gt;
                                  BASENAME &lt;basename&gt;
                                  [PREFIX &lt;prefix&gt;]
                                  [PRIVATE_CODE])
</pre>
<p>Generate C++ wrapper to Wayland client protocol files from <b>&lt;xmlfile&gt;</b> XML definition for the <b>&lt;basename&gt;</b> interface and append those files to <b>&lt;source_files_var&gt;</b> or <b>&lt;target&gt;</b>. Pass the <b>&lt;prefix&gt;</b> argument if the interface names don’t start with <b>qt_</b> or <b>wl_</b>. <b>PRIVATE_CODE</b> instructs wayland-scanner to hide marshalling code from the compiled DSO for use in other DSOs. The default is to export this code.</p>
<p>WaylandScanner is required and will be searched for.</p> 
<pre>ecm_add_qtwayland_server_protocol(&lt;target&gt;
                                  PROTOCOL &lt;xmlfile&gt;
                                  BASENAME &lt;basename&gt;
                                  [PREFIX &lt;prefix&gt;]
                                  [PRIVATE_CODE])
ecm_add_qtwayland_server_protocol(&lt;source_files_var&gt;
                                  PROTOCOL &lt;xmlfile&gt;
                                  BASENAME &lt;basename&gt;
                                  [PREFIX &lt;prefix&gt;]
                                  [PRIVATE_CODE])
</pre>
<p>Generate C++ wrapper to Wayland server protocol files from <b>&lt;xmlfile&gt;</b> XML definition for the <b>&lt;basename&gt;</b> interface and append those files to <b>&lt;source_files_var&gt;</b> or <b>&lt;target&gt;</b>. Pass the <b>&lt;prefix&gt;</b> argument if the interface names don’t start with <b>qt_</b> or <b>wl_</b>. <b>PRIVATE_CODE</b> instructs wayland-scanner to hide marshalling code from the compiled DSO for use in other DSOs. The default is to export this code.</p>
<p>WaylandScanner is required and will be searched for.</p>
<p>Since 1.4.0.</p> <h3>FindSasl2</h3>
<p>Try to find the SASL2 library.</p>
<p>This will define the following variables:</p> <dl> 
<dt><b><b>Sasl2_FOUND</b></b></dt> 
<dd>System has SASL2.</dd> 
<dt><b><b>Sasl2_VERSION</b></b></dt> 
<dd>The version of SASL2.</dd> 
<dt><b><b>Sasl2_INCLUDE_DIRS</b></b></dt> 
<dd>This should be passed to target_include_directories() if the target is not used for linking.</dd> 
<dt><b><b>Sasl2_LIBRARIES</b></b></dt> 
<dd>The SASL2 library. This can be passed to target_link_libraries() instead of the <b>Sasl2::Sasl2</b> target</dd>
</dl><p>If <b>Sasl2_FOUND</b> is TRUE, the following imported target will be available:</p> <dl> 
<dt><b><b>Sasl2::Sasl2</b></b></dt> 
<dd>The SASL2 library</dd>
</dl><p>Since 5.41.0.</p> <h3>FindSeccomp</h3>
<p>Try to locate the libseccomp library.</p>
<p>This will define the following variables:</p> <dl> 
<dt><b><b>Seccomp_FOUND</b></b></dt> 
<dd>True if the seccomp library is available</dd> 
<dt><b><b>Seccomp_INCLUDE_DIRS</b></b></dt> 
<dd>The seccomp include directories</dd> 
<dt><b><b>Seccomp_LIBRARIES</b></b></dt> 
<dd>The seccomp libraries for linking</dd>
</dl><p>If <b>Seccomp_FOUND</b> is TRUE, it will also define the following imported target:</p> <dl> 
<dt><b><b>Seccomp::Seccomp</b></b></dt> 
<dd>The Seccomp library</dd>
</dl><p>Since 5.44.0.</p> <h3>FindSharedMimeInfo</h3>
<p>Try to find the shared-mime-info package.</p>
<p>This will define the following variables:</p> <dl> 
<dt><b><b>SharedMimeInfo_FOUND</b></b></dt> 
<dd>True if system has the shared-mime-info package</dd> 
<dt><b><b>UPDATE_MIME_DATABASE_EXECUTABLE</b></b></dt> 
<dd>The update-mime-database executable</dd>
</dl><p>and the following imported targets:</p> <dl> 
<dt><b><b>SharedMimeInfo::UpdateMimeDatabase</b></b></dt> 
<dd>The update-mime-database executable</dd>
</dl><p>The follow macro is available:</p> 
<pre>update_xdg_mimetypes(&lt;path&gt;)
</pre>
<p>Updates the XDG mime database at install time (unless the <b>$DESTDIR</b> environment variable is set, in which case it is up to package managers to perform this task).</p>
<p>Since pre-1.0.0.</p> <h3>FindTaglib</h3>
<p>Try to find the Taglib library.</p>
<p>This will define the following variables:</p> <dl> 
<dt><b><b>Taglib_FOUND</b></b></dt> 
<dd>True if the system has the taglib library of at least the minimum version specified by the version parameter to find_package()</dd> 
<dt><b><b>Taglib_INCLUDE_DIRS</b></b></dt> 
<dd>The taglib include dirs for use with target_include_directories</dd> 
<dt><b><b>Taglib_LIBRARIES</b></b></dt> 
<dd>The taglib libraries for use with target_link_libraries()</dd> 
<dt><b><b>Taglib_VERSION</b></b></dt> 
<dd>The version of taglib that was found</dd>
</dl><p>If <b>Taglib_FOUND</b> is TRUE, it will also define the following imported target:</p> <dl> 
<dt><b><b>Taglib::Taglib</b></b></dt> 
<dd>The Taglib library</dd>
</dl><p>Since 5.72.0</p> <h3>FindUDev</h3>
<p>Try to find the UDev library.</p>
<p>This will define the following variables:</p> <dl> 
<dt><b><b>UDev_FOUND</b></b></dt> 
<dd>System has UDev.</dd> 
<dt><b><b>UDev_INCLUDE_DIRS</b></b></dt> 
<dd>The libudev include directory.</dd> 
<dt><b><b>UDev_LIBRARIES</b></b></dt> 
<dd>The libudev libraries.</dd> 
<dt><b><b>UDev_VERSION</b></b></dt> 
<dd>The libudev version.</dd>
</dl><p>If <b>UDev_FOUND</b> is TRUE, it will also define the following imported target:</p> <dl> 
<dt><b><b>UDev::UDev</b></b></dt> 
<dd>The UDev library</dd>
</dl><p>Since 5.57.0.</p> <h3>FindWayland</h3>
<p>Try to find Wayland.</p>
<p>This is a component-based find module, which makes use of the COMPONENTS and OPTIONAL_COMPONENTS arguments to find_module. The following components are available:</p> 
<pre>Client  Server  Cursor  Egl
</pre>
<p>If no components are specified, this module will act as though all components were passed to OPTIONAL_COMPONENTS.</p>
<p>This module will define the following variables, independently of the components searched for or found:</p> <dl> 
<dt><b><b>Wayland_FOUND</b></b></dt> 
<dd>TRUE if (the requested version of) Wayland is available</dd> 
<dt><b><b>Wayland_VERSION</b></b></dt> 
<dd>Found Wayland version</dd> 
<dt><b><b>Wayland_TARGETS</b></b></dt> 
<dd>A list of all targets imported by this module (note that there may be more than the components that were requested)</dd> 
<dt><b><b>Wayland_LIBRARIES</b></b></dt> 
<dd>This can be passed to target_link_libraries() instead of the imported targets</dd> 
<dt><b><b>Wayland_INCLUDE_DIRS</b></b></dt> 
<dd>This should be passed to target_include_directories() if the targets are not used for linking</dd> 
<dt><b><b>Wayland_DEFINITIONS</b></b></dt> 
<dd>This should be passed to target_compile_options() if the targets are not used for linking</dd> 
<dt><b><b>Wayland_DATADIR</b></b></dt> 
<dd>The core wayland protocols data directory Since 5.73.0</dd>
</dl><p>For each searched-for components, <b>Wayland_&lt;component&gt;_FOUND</b> will be set to TRUE if the corresponding Wayland library was found, and FALSE otherwise. If <b>Wayland_&lt;component&gt;_FOUND</b> is TRUE, the imported target <b>Wayland::&lt;component&gt;</b> will be defined. This module will also attempt to determine <b>Wayland_*_VERSION</b> variables for each imported target, although <b>Wayland_VERSION</b> should normally be sufficient.</p>
<p>In general we recommend using the imported targets, as they are easier to use and provide more control. Bear in mind, however, that if any target is in the link interface of an exported library, it must be made available by the package config file.</p>
<p>Since pre-1.0.0.</p> <h3>FindWaylandProtocols</h3>
<p>Try to find wayland-protocols on a Unix system.</p>
<p>This will define the following variables:</p> <dl> 
<dt><b><b>WaylandProtocols_FOUND</b></b></dt> 
<dd>True if (the requested version of) wayland-protocols is available</dd> 
<dt><b><b>WaylandProtocols_VERSION</b></b></dt> 
<dd>The version of wayland-protocols</dd> 
<dt><b><b>WaylandProtocols_DATADIR</b></b></dt> 
<dd>The wayland protocols data directory</dd>
</dl><h3>FindWaylandScanner</h3>
<p>Try to find wayland-scanner.</p>
<p>If the wayland-scanner executable is not in your PATH, you can provide an alternative name or full path location with the <b>WaylandScanner_EXECUTABLE</b> variable.</p>
<p>This will define the following variables:</p> <dl> 
<dt><b><b>WaylandScanner_FOUND</b></b></dt> 
<dd>True if wayland-scanner is available.</dd> 
<dt><b><b>WaylandScanner_EXECUTABLE</b></b></dt> 
<dd>The wayland-scanner executable.</dd>
</dl><p>If <b>WaylandScanner_FOUND</b> is TRUE, it will also define the following imported target:</p> <dl> 
<dt><b><b>Wayland::Scanner</b></b></dt> 
<dd>The wayland-scanner executable.</dd>
</dl><p>This module provides the following functions to generate C protocol implementations:</p> <ul> <li><b>ecm_add_wayland_client_protocol</b></li> <li><b>ecm_add_wayland_server_protocol</b></li>
</ul>

<pre>ecm_add_wayland_client_protocol(&lt;target&gt;
                                PROTOCOL &lt;xmlfile&gt;
                                BASENAME &lt;basename&gt;
                                [PRIVATE_CODE])
ecm_add_wayland_client_protocol(&lt;source_files_var&gt;
                                PROTOCOL &lt;xmlfile&gt;
                                BASENAME &lt;basename&gt;
                                [PRIVATE_CODE])
</pre>
<p>Generate Wayland client protocol files from <b>&lt;xmlfile&gt;</b> XML definition for the <b>&lt;basename&gt;</b> interface and append those files to <b>&lt;source_files_var&gt;</b> or <b>&lt;target&gt;</b>.</p>
<p><b>PRIVATE_CODE</b> instructs wayland-scanner to hide marshalling code from the compiled DSO for use in other DSOs. The default is to export this code.</p> 
<pre>ecm_add_wayland_server_protocol(&lt;target&gt;
                                PROTOCOL &lt;xmlfile&gt;
                                BASENAME &lt;basename&gt;
                                [PRIVATE_CODE])
ecm_add_wayland_server_protocol(&lt;source_files_var&gt;
                                PROTOCOL &lt;xmlfile&gt;
                                BASENAME &lt;basename&gt;
                                [PRIVATE_CODE])
</pre>
<p>Generate Wayland server protocol files from <b>&lt;xmlfile&gt;</b> XML definition for the <b>&lt;basename&gt;</b> interface and append those files to <b>&lt;source_files_var&gt;</b> or <b>&lt;target&gt;</b>.</p>
<p><b>PRIVATE_CODE</b> instructs wayland-scanner to hide marshalling code from the compiled DSO for use in other DSOs. The default is to export this code.</p>
<p>Since 1.4.0.</p> <h3>FindX11_XCB</h3>
<p>Try to find the X11 XCB compatibility library.</p>
<p>This will define the following variables:</p> <dl> 
<dt><b><b>X11_XCB_FOUND</b></b></dt> 
<dd>True if (the requested version of) libX11-xcb is available</dd> 
<dt><b><b>X11_XCB_VERSION</b></b></dt> 
<dd>The version of libX11-xcb (this is not guaranteed to be set even when X11_XCB_FOUND is true)</dd> 
<dt><b><b>X11_XCB_LIBRARIES</b></b></dt> 
<dd>This can be passed to target_link_libraries() instead of the <b>EGL::EGL</b> target</dd> 
<dt><b><b>X11_XCB_INCLUDE_DIR</b></b></dt> 
<dd>This should be passed to target_include_directories() if the target is not used for linking</dd> 
<dt><b><b>X11_XCB_DEFINITIONS</b></b></dt> 
<dd>This should be passed to target_compile_options() if the target is not used for linking</dd>
</dl><p>If <b>X11_XCB_FOUND</b> is TRUE, it will also define the following imported target:</p> <dl> 
<dt><b><b>X11::XCB</b></b></dt> 
<dd>The X11 XCB compatibility library</dd>
</dl><p>In general we recommend using the imported target, as it is easier to use. Bear in mind, however, that if the target is in the link interface of an exported library, it must be made available by the package config file.</p>
<p>Since pre-1.0.0.</p> <h3>FindXCB</h3>
<p>Try to find XCB.</p>
<p>This is a component-based find module, which makes use of the COMPONENTS and OPTIONAL_COMPONENTS arguments to find_module. The following components are available:</p> 
<pre>XCB
ATOM         AUX          COMPOSITE    CURSOR       DAMAGE
DPMS         DRI2         DRI3         EVENT        EWMH
GLX          ICCCM        IMAGE        KEYSYMS      PRESENT
RANDR        RECORD       RENDER       RENDERUTIL   RES
SCREENSAVER  SHAPE        SHM          SYNC         UTIL
XF86DRI      XFIXES       XINERAMA     XINPUT       XKB
XTEST        XV           XVMC
</pre>
<p>If no components are specified, this module will act as though all components were passed to OPTIONAL_COMPONENTS. Before 5.82 this excluded XINPUT. Since 5.82 all components are searched for.</p>
<p>This module will define the following variables, independently of the components searched for or found:</p> <dl> 
<dt><b><b>XCB_FOUND</b></b></dt> 
<dd>True if (the requestion version of) xcb is available</dd> 
<dt><b><b>XCB_VERSION</b></b></dt> 
<dd>Found xcb version</dd> 
<dt><b><b>XCB_TARGETS</b></b></dt> 
<dd>A list of all targets imported by this module (note that there may be more than the components that were requested)</dd> 
<dt><b><b>XCB_LIBRARIES</b></b></dt> 
<dd>This can be passed to target_link_libraries() instead of the imported targets</dd> 
<dt><b><b>XCB_INCLUDE_DIRS</b></b></dt> 
<dd>This should be passed to target_include_directories() if the targets are not used for linking</dd> 
<dt><b><b>XCB_DEFINITIONS</b></b></dt> 
<dd>This should be passed to target_compile_options() if the targets are not used for linking</dd>
</dl><p>For each searched-for components, <b>XCB_&lt;component&gt;_FOUND</b> will be set to true if the corresponding xcb library was found, and false otherwise. If <b>XCB_&lt;component&gt;_FOUND</b> is true, the imported target <b>XCB::&lt;component&gt;</b> will be defined. This module will also attempt to determine <b>XCB_*_VERSION</b> variables for each imported target, although <b>XCB_VERSION</b> should normally be sufficient.</p>
<p>In general we recommend using the imported targets, as they are easier to use and provide more control. Bear in mind, however, that if any target is in the link interface of an exported library, it must be made available by the package config file.</p>
<p>Since pre-1.0.0.</p> <h3>Findepoxy</h3>
<p>Try to find libepoxy on a Unix system.</p>
<p>This will define the following variables:</p> <dl> 
<dt><b><b>epoxy_FOUND</b></b></dt> 
<dd>True if (the requested version of) libepoxy is available</dd> 
<dt><b><b>epoxy_VERSION</b></b></dt> 
<dd>The version of libepoxy</dd> 
<dt><b><b>epoxy_LIBRARIES</b></b></dt> 
<dd>This should be passed to target_link_libraries() if the target is not used for linking</dd> 
<dt><b><b>epoxy_INCLUDE_DIRS</b></b></dt> 
<dd>This should be passed to target_include_directories() if the target is not used for linking</dd> 
<dt><b><b>epoxy_DEFINITIONS</b></b></dt> 
<dd>This should be passed to target_compile_options() if the target is not used for linking</dd> 
<dt><b><b>epoxy_HAS_GLX</b></b></dt> 
<dd>True if GLX support is available</dd>
</dl><p>If <b>epoxy_FOUND</b> is TRUE, it will also define the following imported target:</p> <dl> 
<dt><b><b>epoxy::epoxy</b></b></dt> 
<dd>The epoxy library</dd>
</dl><p>In general we recommend using the imported target, as it is easier to use. Bear in mind, however, that if the target is in the link interface of an exported library, it must be made available by the package config file.</p> <h3>Findgzip</h3>
<p>Try to find gzip.</p>
<p>If the gzip executable is not in your PATH, you can provide an alternative name or full path location with the <b>gzip_EXECUTABLE</b> variable.</p>
<p>This will define the following variables:</p> <dl> 
<dt><b><b>gzip_FOUND</b></b></dt> 
<dd>TRUE if gzip is available</dd> 
<dt><b><b>gzip_EXECUTABLE</b></b></dt> 
<dd>Path to gzip executable</dd>
</dl><p>If <b>gzip_FOUND</b> is TRUE, it will also define the following imported target:</p> <dl> 
<dt><b><b>gzip::gzip</b></b></dt> 
<dd>Path to gzip executable</dd>
</dl><p>Since 5.85.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-ecm/">ecm</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-ecm/">ecm</a>(7)&gt;, <b><a href="/docs/linux/man/7-ecm-modules/">ecm-modules</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-ecm-modules/">ecm-modules</a>(7)&gt;, <b><a href="/docs/linux/man/7-ecm-kde-modules/">ecm-kde-modules</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-ecm-kde-modules/">ecm-kde-modules</a>(7)&gt;</p> <h2>Copyright</h2>
<p>KDE Developers</p>
