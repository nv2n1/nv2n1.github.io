---
title: "clBuildProgram(3)"
name: "clbuildprogram"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clbuildprogram/"
description: "clBuildProgram – Builds (compiles and links) a program executable from the program source or binary."
---

<p>clBuildProgram – Builds (compiles and links) a program executable from the program source or binary.</p> <h2></h2>
<p><b>cl_int clBuildProgram(cl_program </b><i>program</i><b>, cl_uint </b><i>num_devices</i><b>, const cl_device_id *</b><i>device_list</i><b>, const char *</b><i>options</i><b>, void </b><i>(CL_CALLBACK *pfn_notify)(cl_program program, void *user_data)</i><b>, void *</b><i>user_data</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> program </i></p>
<p>The program object.</p>
<p><i> device_list </i></p>
<p>A pointer to a list of devices associated with <i>program</i>. If <i>device_list</i> is NULL value, the program executable is built for all devices associated with <i>program</i> for which a source or binary has been loaded. If <i>device_list</i> is a non-NULL value, the program executable is built for devices specified in this list for which a source or binary has been loaded.</p>
<p><i> num_devices </i></p>
<p>The number of devices listed in <i>device_list</i>.</p>
<p><i>options</i></p>
<p>A pointer to a null-terminated string of characters that describes the build options to be used for building the program executable. The list of supported options is described below.</p>
<p><i> pfn_notify </i></p>
<p>A function pointer to a notification routine. The notification routine is a callback function that an application can register and which will be called when the program executable has been built (successfully or unsuccessfully). If <i>pfn_notify</i> is not NULL, <b>clBuildProgram</b> does not need to wait for the build to complete and can return immediately once the build operation can begin. The build operation can begin if the context, program whose sources are being compiled and linked, list of devices and build options specified are all valid and appropriate host and device resources needed to perform the build are available. If <i>pfn_notify</i> is NULL, <b>clBuildProgram</b> does not return until the build has completed. This callback function may be called asynchronously by the OpenCL implementation. It is the application’s responsibility to ensure that the callback function is thread-safe.</p>
<p><i> user_data </i></p>
<p>Passed as an argument when <i>pfn_notify</i> is called. <i>user_data</i> can be NULL.</p> <h2>NOTES</h2>
<p>Builds (compiles &amp; links) a program executable from the program source or binary for all the devices or a specific device(s) in the OpenCL context associated with <i>program</i>. OpenCL allows program executables to be built using the source or the binary. <b>clBuildProgram</b> must be called for <i>program</i> created using either <b>clCreateProgramWithSource</b>(3clc) or <b>clCreateProgramWithBinary</b>(3clc) to build the program executable for one or more devices associated with <i>program</i>. If <i>program</i> is created with <b>clCreateProgramWithBinary</b>(3clc), then the program binary must be an executable binary (not a compiled binary or library).</p>
<p>The executable binary can be queried using <b>clGetProgramInfo</b>(3clc)(<i>program</i>, <b>CL_PROGRAM_BINARIES</b>, ...) and can be specified to <b>clCreateProgramWithBinary</b>(3clc) to create a new program object. Compiler Options.PP The compiler options are categorized as pre-processor options, options for math intrinsics, options that control optimization and miscellaneous options. This specification defines a standard set of options that must be supported by the OpenCL C compiler when building program executables online or offline. These may be extended by a set of vendor- or platform specific options. Preprocessor Options.PP These options control the OpenCL C preprocessor which is run on each program source before actual compilation.</p>
<p>-D options are processed in the order they are given in the options argument to <b>clBuildProgram</b> or or <b>clCompileProgram</b>.</p>
<p>-D name</p>
<p>Predefine <i>name</i> as a macro, with definition 1.</p>
<p>-D name=definition</p>
<p>The contents of <i>definition</i> are tokenized and processed as if they appeared during translation phase three in a `#define' directive. In particular, the definition will be truncated by embedded newline characters.</p>
<p>-I dir</p>
<p>Add the directory <i>dir</i> to the list of directories to be searched for header files.</p><p>Math Intrinsics Options</p><p>These options control compiler behavior regarding floating-point arithmetic. These options trade off between speed and correctness.</p>

<p>-cl-single-precision-constant</p>
<p>Treat double precision floating-point constant as single precision constant.</p>
<p>-cl-denorms-are-zero</p>
<p>This option controls how single precision and double precision denormalized numbers are handled. If specified as a build option, the single precision denormalized numbers may be flushed to zero; double precision denormalized numbers may also be flushed to zero if the optional extension for double precsion is supported. This is intended to be a performance hint and the OpenCL compiler can choose not to flush denorms to zero if the device supports single precision (or double precision) denormalized numbers.</p><p>This option is ignored for single precision numbers if the device does not support single precision denormalized numbers i.e. <b>CL_FP_DENORM</b> bit is not set in <b>CL_DEVICE_SINGLE_FP_CONFIG</b>.</p>
<p>This option is ignored for double precision numbers if the device does not support double precision or if it does support double precison but <b>CL_FP_DENORM</b> bit is not set in <b>CL_DEVICE_DOUBLE_FP_CONFIG</b>.</p>
<p>This flag only applies for scalar and vector single precision floating-point variables and computations on these floating-point variables inside a program. It does not apply to reading from or writing to image objects.</p> <p>-cl-fp32-correctly-rounded-divide-sqrt</p>
<p>The -cl-fp32-correctly-rounded-divide-sqrt build option to <b>clBuildProgram</b> or <b>clCompileProgram</b> allows an application to specify that single precision floating-point divide (x/y and 1/x) and sqrt used in the program source are correctly rounded. If this build option is not specified, the minimum numerical accuracy of single precision floating-point divide and sqrt are as defined in section 7.4 of the OpenCL specification.</p><p>This build option can only be specified if the <b>CL_FP_CORRECTLY_ROUNDED_DIVIDE_SQRT</b> is set in <b>CL_DEVICE_SINGLE_FP_CONFIG</b> (as defined in in the table of allowed values for <i>param_name</i> for <b>clGetDeviceInfo</b>(3clc)) for devices that the program is being build. <b>clBuildProgram</b> or <b>clCompileProgram</b> will fail to compile the program for a device if the -cl-fp32-correctly-rounded-divide-sqrt option is specified and <b>CL_FP_CORRECTLY_ROUNDED_DIVIDE_SQRT</b> is not set for the device.</p><p>Optimization Options.PP These options control various sorts of optimizations. Turning on optimization flags makes the compiler attempt to improve the performance and/or code size at the expense of compilation time and possibly the ability to debug the program.</p><p>-cl-opt-disable</p>
<p>This option disables all optimizations. The default is optimizations are enabled.</p>
<p>The following options control compiler behavior regarding floating-point arithmetic. These options trade off between performance and correctness and must be specifically enabled. These options are not turned on by default since it can result in incorrect output for programs which depend on an exact implementation of IEEE 754 rules/specifications for math functions.</p>
<p>-cl-mad-enable</p>
<p>Allow a * b + c to be replaced by a mad. The mad computes a * b + c with reduced accuracy. For example, some OpenCL devices implement mad as truncate the result of a * b before adding it to c.</p>
<p>-cl-no-signed-zeros</p>
<p>Allow optimizations for floating-point arithmetic that ignore the signedness of zero. IEEE 754 arithmetic specifies the distinct behavior of +0.0 and -0.0 values, which then prohibits simplification of expressions such as x+0.0 or 0.0*x (even with -clfinite-math only). This option implies that the sign of a zero result isn't significant.</p>
<p>-cl-unsafe-math-optimizations</p>
<p>Allow optimizations for floating-point arithmetic that (a) assume that arguments and results are valid, (b) may violate IEEE 754 standard and (c) may violate the OpenCL numerical compliance requirements as defined in section 7.4 for single precision and double precision floating-point, and edge case behavior in section 7.5. This option includes the -cl-no-signed-zeros and -cl-mad-enable options.</p>
<p>-cl-finite-math-only</p>
<p>Allow optimizations for floating-point arithmetic that assume that arguments and results are not NaNs or ±∞. This option may violate the OpenCL numerical compliance requirements defined in section 7.4 for single precision and double precision floating point, and edge case behavior in section 7.5.</p>
<p>-cl-fast-relaxed-math</p>
<p>Sets the optimization options -cl-finite-math-only and -cl-unsafe-math-optimizations. This allows optimizations for floating-point arithmetic that may violate the IEEE 754 standard and the OpenCL numerical compliance requirements defined in the specification in section 7.4 for single-precision and double precision floating-point, and edge case behavior in section 7.5. This option causes the preprocessor macro __FAST_RELAXED_MATH__ to be defined in the OpenCL program.</p><p>Options to Request or Suppress Warnings</p><p>Warnings are diagnostic messages that report constructions which are not inherently erroneous but which are risky or suggest there may have been an error. The following languageindependent options do not enable specific warnings but control the kinds of diagnostics produced by the OpenCL compiler.</p>

<p>-w</p>
<p>Inhibit all warning messages.</p>
<p>-Werror</p>
<p>Make all warnings into errors.</p><p>Options Controlling the OpenCL C Version</p><p>The following option controls the version of OpenCL C that the compiler accepts.</p>

<p>-cl-std=</p>
<p>Determine the OpenCL C language version to use. A value for this option must be provided. Valid values are:</p><p>CL1.1 - Support all OpenCL C programs that use the OpenCL C language features defined in section 6 of the OpenCL 1.1 specification.</p>
<p>CL1.2 – Support all OpenCL C programs that use the OpenCL C language features defined in section 6 of the OpenCL 1.2 specification.</p> <p>Calls to <b>clBuildProgram</b> or <b>clCompileProgram</b> with the -cl-std=CL1.1 option will fail to compile the program for any devices with <b>CL_DEVICE_OPENCL_C_VERSION</b> = OpenCL C 1.0. Calls to <b>clBuildProgram</b> or <b>clCompileProgram</b> with the -cl-std=CL1.2 option will fail to compile the program for any devices with <b>CL_DEVICE_OPENCL_C_VERSION</b> = OpenCL C 1.0 or OpenCL C 1.1.</p>
<p>If the -cl-std build option is not specified, the <b>CL_DEVICE_OPENCL_C_VERSION</b> is used to select the version of OpenCL C to be used when compiling the program for each device. Options for Querying Kernel Argument Information</p>
<p>-cl-kernel-arg-info</p>
<p>This option allows the compiler to store information about the arguments of a kernel(s) in the program executable. The argument information stored includes the argument name, its type, the address and access qualifiers used. Refer to description of <b>clGetKernelArgInfo</b>(3clc) on how to query this information.</p><p>Linker Options</p><p>This specification defines a standard set of linker options that must be supported by the OpenCL C compiler when linking compiled programs online or offline. These linker options are categorized as library linking options and program linking options. These may be extended by a set of vendor- or platform-specific options.</p>
<p>Library Linking Options</p>
<p>The following options can be specified when creating a library of compiled binaries.</p>

<p>-create-library</p>
<p>Create a library of compiled binaries specified in <i>input_programs</i> argument to <b>clLinkProgram</b>(3clc).</p>
<p>-enable-link-options</p>
<p>Allows the linker to modify the library behavior based on one or more link options (described in Program Linking Options, below) when this library is linked with a program executable. This option must be specified with the –create-library option.</p><p>Program Linking Options</p><p>The following options can be specified when linking a program executable.</p>

<p>•-cl-denorms-are-zero .RE</p>
<p>•-cl-no-signed-zeroes .RE</p>
<p>•-cl-unsafe-math-optimizations .RE</p>
<p>•-cl-finite-math-only .RE</p>
<p>•-cl-fast-relaxed-mat .RE</p><p>The linker may apply these options to all compiled program objects specified to <b>clLinkProgram</b>(3clc). The linker may apply these options only to libraries which were created with the –enable-link-option.</p>
<p>Separate Compilation and Linking of Programs.PP OpenCL 1.2 extends how programs are compiled and linked to support the following:</p>

<p>• Separate compilation and link stages. Program sources can be compiled to generate a compiled binary object and linked in a separate stage with other compiled program objects to the program exectuable.</p>

<p>• Embedded headers. In OpenCL 1.0 and 1.1, the –I build option could be used to specify the list of directories to be searched for headers files that are included by a program source(s). OpenCL 1.2 extends this by allowing the header sources to come from program objects instead of just header files.</p>

<p>• Libraries. The linker can be used to link compiled objects and libraries into a program executable or to create a library of compiled binarie</p> <h2>ERRORS</h2>
<p><b>clBuildProgram</b> returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_PROGRAM if <i>program</i> is not a valid program object.</p>

<p>•CL_INVALID_VALUE if <i>device_list</i> is NULL and <i>num_devices</i> is greater than zero, or if <i>device_list</i> is not NULL and <i>num_devices</i> is zero.</p>

<p>•CL_INVALID_VALUE if <i>pfn_notify</i> is NULL but <i>user_data</i> is not NULL.</p>

<p>•CL_INVALID_DEVICE if OpenCL devices listed in <i>device_list</i> are not in the list of devices associated with <i>program</i>.</p>

<p>•CL_INVALID_BINARY if <i>program</i> is created with <b>clCreateProgramWithBinary</b>(3clc) and devices listed in <i>device_list</i> do not have a valid program binary loaded.</p>

<p>•CL_INVALID_BUILD_OPTIONS if the build options specified by <i>options</i> are invalid.</p>

<p>•CL_INVALID_OPERATION if the build of a program executable for any of the devices listed in <i>device_list</i> by a previous call to <b>clBuildProgram</b> for <i>program</i> has not completed.</p>

<p>•CL_COMPILER_NOT_AVAILABLE if <i>program</i> is created with <b>clCreateProgramWithSource</b>(3clc) and a compiler is not available i.e. CL_DEVICE_COMPILER_AVAILABLE specified in the table of OpenCL Device Queries for <b>clGetDeviceInfo</b>(3clc) is set to CL_FALSE.</p>

<p>•CL_BUILD_PROGRAM_FAILURE if there is a failure to build the program executable. This error will be returned if <b>clBuildProgram</b> does not return until the build has completed.</p>

<p>•CL_INVALID_OPERATION if there are kernel objects attached to <i>program</i>.</p>

<p>•CL_INVALID_OPERATION if program was not created with <b>clCreateProgramWithSource</b>(3clc) or <b>clCreateProgramWithBinary</b>(3clc).</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clGetDeviceInfo</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 137, section 5.6.2 - Building Program Executables</p>
