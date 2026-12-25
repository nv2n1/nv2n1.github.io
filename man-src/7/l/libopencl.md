---
title: "libopencl(7)"
name: "libopencl"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libopencl/"
description: "libOpenCL, libOpenCL.so – OCL-ICD implementation of OpenCL ICD loader"
---

<p>libOpenCL, libOpenCL.so – OCL-ICD implementation of OpenCL ICD loader</p> <h2>DESCRIPTION</h2>
<p>libOpenCL.so is the library linked by OpenCL programs. It does not contains any OpenCL implementation itself, but merely act as a dispatcher to real OpenCL implementations provided as OpenCL Installable Client Driver (ICD). An ICD loader should be able to load ICDs provided by any vendors.</p>
<p>According to OpenCL specifications from Khronos (see [Khronos]), the ICD Loader looks for files into <i>/etc/OpenCL/vendors</i> directory and, for each file whose name ends with <i>.icd</i>, the ICD Loader loads with <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3) the shared library whose name is on the first line of the <i>.icd</i> file.</p>
<p>Each shared library name in &quot;.icd&quot; files can have its path, or it can be a plain filename. In the latter case, the ICD shared library will be looked for into the standard dynamic library loader paths.</p> <h2>ENVIRONMENT</h2>
<p>Some environment variables can be used modify the default behavior of libOpenCL.</p>
<p><b>OPENCL_VENDOR_PATH</b></p>
<p>This variable allows one to modify the default <i>/etc/OpenCL/vendors</i> path. It is compatible with some other ICD loaders (but not all of them, as the variable is not part of the standard). Note that <b>$OCL_ICD_VENDORS</b> (see below) is used in priority if defined and not empty.</p>
<p><b>OCL_ICD_VENDORS</b></p>
<p>This variable allows one to change the way ICD are searched on the system. Several cases are considered:</p>
<p>1.if <b>$OCL_ICD_VENDORS</b> is a directory path, then this path replaces the &quot;/etc/OpenCL/vendors&quot; path in the standard behavior: the loader will use the <i>.icd</i> files in this directory;</p>

<p>2.else, if <b>$OCL_ICD_VENDORS</b> ends with <i>.icd</i>, libOpenCL.so will only load the ICD whose shared library name is wrote into the specified &quot;.icd&quot; file;</p><p>If there is no slashes into <b>$OCL_ICD_VENDORS</b>, libOpenCL.so will first try to use <i>/etc/OpenCL/vendors/</i><b>$OCL_ICD_VENDORS</b> (or <b>$OPENCL_VENDOR_PATH</b><i>/</i><b>$OCL_ICD_VENDORS</b> if <b>OPENCL_VENDOR_PATH</b> is defined). If this fail or if there are shashes, it uses <b>$OCL_ICD_VENDORS</b> (as a relative or absolute file name path).</p> 
<p>3.else libOpenCL.so will try to load <b>$OCL_ICD_VENDORS</b> as the ICD shared library itself (i.e. to load it directly with <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3)).</p> <p><b>OPENCL_LAYERS</b></p>
<p>This variable allows one to specify a colon separated list of layers to load, specifying their path.</p>
<p><b>OPENCL_LAYER_PATH</b></p>
<p>This variable allows one to override the default system layer search path (<i>/etc/OpenCL/layers</i>).</p>
<p><b>OCL_ICD_ASSUME_ICD_EXTENSION</b></p>
<p>If set to an non-empty value, contrary the Khronos specification, the loader will not check that the loaded ICDs declare the cl_khr_icd extension. It will also use the clGetPlatformInfo from the dispatch table if no such function is globally available. You may need to define this environment variable if you are using not (fully) compliant ICD, or if you are using the Intel ICD together with <b>optirun</b>(1). In the latter case, a bug into the Intel ICD will make the application crash.</p>
<p>If set to the <i>debug</i> value, some additional messages will be printed in debug mode (see <b>OCL_ICD_DEBUG</b> below).</p>
<p><b>OCL_ICD_PLATFORM_SORT</b></p>
<p>Allows one to choose the way platforms are sorted when presented to programs through <b>clGetPlatformIDs</b>(3). Current provided algorithms are:</p>
<p>•<b>devices</b>: first, list platforms that support most GPU, then most CPU then most accelerators. If <b>OCL_ICD_PLATFORM_SORT</b> is not set or set to an unknown value, this algorithm is used.</p>

<p>•<b>none</b>: no sort is done and the order can change at each run.</p> <p><b>OCL_ICD_DEFAULT_PLATFORM</b></p>
<p>Number of the platform to choose as default platform. Note that using this environment variable without ensuring the use of a sort algorithm for platforms is not really useful.</p>
<p><b>OCL_ICD_DEBUG</b></p>
<p>If ocl-icd has been compiled with debug support, you can set this environment variable to a value where each bit display some kind of informations. Defined values are:</p>
<p>•<b>1</b>: warnings (enabled by default if debug support is present and <b>OCL_ICD_DEBUG</b> is not set)</p>

<p>•<b>2</b>: informative messages</p>

<p>•<b>4</b>: entering/exiting for some OpenCL functions</p>

<p>•<b>8</b>: dump of the internal structure of loaded ICDs</p>
<p><b>OCL_ICD_DEBUG</b> is mainly useful for ocl-icd development itself and/or for ICD development.</p> <h2>SEE ALSO</h2>
<p>Khronos OpenCL registry website</p> <h2>AUTHOR</h2>
<p><b>Vincent Danjean</b> &lt;Vincent.Danjean@ens-lyon.org&gt;</p>
<p>Author.</p>
