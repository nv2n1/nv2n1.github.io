---
title: "cmake-instrumentation(7)"
name: "cmake-instrumentation"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cmake-instrumentation/"
description: "cmake-instrumentation – CMake Instrumentation"
---

<p>cmake-instrumentation – CMake Instrumentation</p>
<p>Added in version 4.3.</p>
 <h2>INTRODUCTION</h2>
<p>The CMake Instrumentation API allows for the collection of timing data, target information and system diagnostic information during the configure, generate, build, test and install steps for a CMake project.</p>
<p>All interactions with the CMake instrumentation API must specify both an API version and a Data version. At this time, there is only one version for each of these: see the API v1 and Data Version.</p>
<p><b>Note:</b></p> <p>This feature is only available for projects using the Makefile Generators &lt;#makefile-generators&gt;, Ninja Generators &lt;#ninja-generators&gt; or <b>FASTBuild</b> &lt;#generator:FASTBuild&gt;.</p><h3>Overview</h3>
<p>CMake Instrumentation works in 2 major stages: Data Collection, and Indexing.</p>
<p>Data Collection is the process by which CMake writes out instrumentation data into a project build tree. The commands instrumented in this way range from overall builds, to individual compile commands. The full list of commands instrumented is documented under the v1 Snippet File.</p>
<p>Collected data will accumulate until Indexing occurs: the process of collating the generated data. Indexing occurs on events called &quot;hooks&quot;, which can be configured as part of the v1 Query Files. A v1 Index File is created and passed to any user-defined Callbacks provided to process the data. Once all Callbacks have run, CMake deletes the files.</p>
<p>Without the need for any custom Callbacks, CMake can submit instrumentation data to CDash, or generate a Google Trace File for visualization.</p> <h3>Data Collection</h3>
<p>Whenever a command is executed with instrumentation enabled, a v1 Snippet File is created in the project build tree with data specific to that command. These files remain until after Indexing occurs.</p>
<p>CMake sets the <b>RULE_LAUNCH_COMPILE</b> &lt;#prop_gbl:RULE_LAUNCH_COMPILE&gt;, <b>RULE_LAUNCH_LINK</b> &lt;#prop_gbl:RULE_LAUNCH_LINK&gt; and <b>RULE_LAUNCH_CUSTOM</b> &lt;#prop_gbl:RULE_LAUNCH_CUSTOM&gt; global properties to wrap each compile, link and custom command invocation in a launcher that performs instrumentation and writes out a v1 Snippet File. If the project has been configured with <b>CTestUseLaunchers</b> &lt;#module:CTestUseLaunchers&gt;, the launcher will collect instrumentation data in addition to performing the communication typically handled by that module.</p> <h3>Indexing</h3>
<p>Indexing is the process of collating generated instrumentation data. The available hooks to trigger indexing include options such as after every build, or every <b>ctest</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; invocation, and are configured as part of the v1 Query Files. Whenever a hook is triggered, an index file is generated containing a list of snippet files newer than the previous indexing. This index file is passed to user-defined Callbacks commands to process the data.</p>
<p>Indexing and can also be performed by manually invoking <b>ctest --collect-instrumentation</b> &lt;#cmdoption-ctest-collect-instrumentation&gt;.</p>
<p>Indexing, and the subsequent callbacks, will not occur concurrently in a single build tree. When multiple hooks trigger indexing at the same time, a file-based lock is used to ensure one indexing completes, executes all of its callbacks, and deletes the instrumentation data before the next indexing can begin.</p> <h3>Callbacks</h3>
<p>As part of the v1 Query Files, users can provide a list of callbacks intended to handle data collected by this feature.</p>
<p>Whenever Indexing occurs, each provided callback is executed, passing the path to the generated v1 Index File as an additional argument.</p>
<p>These callbacks, defined either at the user-level or project-level, should read the instrumentation data and perform any desired handling of it. The index file and its listed snippets are automatically deleted by CMake once all callbacks have completed. Note that a callback should never move or delete these data files manually as they may be needed by other callbacks.</p>
<p>If indexing is triggered again before Callbacks have finished running, the generated index file will contain only instrumentation data generated since the previous indexing.</p> <h2>ENABLING INSTRUMENTATION</h2>
<p>Instrumentation can be enabled either for an individual CMake project, or for all CMake projects configured and built by a user. In all cases, a &quot;query&quot; represents a request for instrumentation behavior. See the v1 Query Files for details on configuring this feature.</p> <h3>Enabling Instrumentation at the Project-Level</h3>
<p>Project code can contain instrumentation queries by using the <b>cmake_instrumentation()</b> &lt;#command:cmake_instrumentation&gt; command.</p>
<p>In addition, query files can be placed manually under <b>&lt;build&gt;/.cmake/instrumentation/&lt;version&gt;/query/</b> at the top of a build tree. This version of CMake supports only one version schema, API v1.</p> <h3>Enabling Instrumentation at the User-Level</h3>
<p>Instrumentation can be configured at the user-level by placing query files in the <b>CMAKE_CONFIG_DIR</b> &lt;#envvar:CMAKE_CONFIG_DIR&gt; under <b>&lt;config_dir&gt;/instrumentation/&lt;version&gt;/query/</b>.</p> <h3>Enabling Instrumentation for CDash Submissions</h3>
<p>You can enable instrumentation when using <b>CTest</b> &lt;#module:CTest&gt; in Dashboard Client &lt;#dashboard-client&gt; mode by setting the <b>CTEST_USE_INSTRUMENTATION</b> &lt;#envvar:CTEST_USE_INSTRUMENTATION&gt; environment variable. Doing so automatically enables the <b>dynamicSystemInformation</b> option.</p>
<p>The following table shows how each type of instrumented command gets mapped to a corresponding type of CTest XML file.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Snippet Role</td> <td>CTest XML File</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>configure</b></td> <td><b>Configure.xml</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>generate</b></td> <td><b>Configure.xml</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>compile</b></td> <td><b>Build.xml</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>link</b></td> <td><b>Build.xml</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>custom</b></td> <td><b>Build.xml</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>build</b></td> <td>unused!</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>cmakeBuild</b></td> <td><b>Build.xml</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>cmakeInstall</b></td> <td><b>Build.xml</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>install</b></td> <td><b>Build.xml</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ctest</b></td> <td><b>Build.xml</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>test</b></td> <td><b>Test.xml</b></td> </tr>
</table>
<p>By default the command line reported to CDash is truncated at the first space. You can instead choose to report the full command line (including arguments) by setting <b>CTEST_USE_VERBOSE_INSTRUMENTATION</b> &lt;#envvar:CTEST_USE_VERBOSE_INSTRUMENTATION&gt; to 1.</p>
<p>Alternatively, you can use the v1 Query Files to enable instrumentation for CDash using the <b>cdashSubmit</b> and <b>cdashVerbose</b> options.</p>
<p>In order for the submitted <b>Build.xml</b> file to group the snippet files correctly, all configure and build commands should be executed with CTest in Dashboard Client mode.</p> <h2>API V1</h2>
<p>The API version specifies the layout of the instrumentation directory, as well as the general format of the query files and <b>cmake_instrumentation()</b> &lt;#command:cmake_instrumentation&gt; command arguments.</p>
<p>The Instrumentation API v1 is housed in the <b>instrumentation/v1/</b> directory under either <b>&lt;build&gt;/.cmake/</b> for output data and project-level queries, or <b>&lt;config_dir&gt;/</b> for user-level queries. The <b>v1</b> component of this directory is what signifies the API version. It has the following subdirectories:</p> <dl> 
<dt><b><b>query/</b></b></dt> 
<dd>Holds query files written by users or clients. Any file with the <b>.json</b> file extension will be recognized as a query file. These files are owned by whichever client or user creates them.</dd> 
<dt><b><b>query/generated/</b></b></dt> 
<dd>Holds query files generated by a CMake project with the <b>cmake_instrumentation()</b> &lt;#command:cmake_instrumentation&gt; command or the <b>CTEST_USE_INSTRUMENTATION</b> &lt;#envvar:CTEST_USE_INSTRUMENTATION&gt; variable. These files are owned by CMake and are deleted and regenerated automatically during the CMake configure step.</dd> 
<dt><b><b>data/</b></b></dt> 
<dd>Holds instrumentation data collected on the project. CMake owns all data files, they should never be removed by other processes. Data collected here remains until after Indexing occurs and all Callbacks are executed.</dd> 
<dt><b><b>data/index/</b></b></dt> 
<dd>A subset of the collected data, containing any v1 Index Files.</dd> 
<dt><b><b>data/content/</b></b></dt> 
<dd>A subset of the collected data, containing any v1 CMake Content Files.</dd> 
<dt><b><b>data/trace/</b></b></dt> 
<dd>A subset of the collected data, containing the Google Trace File created from the most recent Indexing. Unlike other data files, the most recent trace file remains even after Indexing occurs and all Callbacks are executed, until the next time Indexing occurs.</dd> 
<dt><b><b>cdash/</b></b></dt> 
<dd>Holds temporary files used internally to generate XML content to be submitted to CDash.</dd>
</dl><h3>Data Version</h3>
<p>The data version specifies the contents of the output files generated by the API v1 as part of the Data Collection and Indexing processes.</p>
<p>v1 Query Files, or a <b>cmake_instrumentation()</b> &lt;#command:cmake_instrumentation&gt; invocation, should request a specific Data Version, and v1 Data Files of the corresponding version will be generated and sent to the user Callbacks defined in that query.</p>
<p>Currently, the only supported version is <b>1.0</b>. A new major version number will be created whenever previously included data is removed or reformatted such that scripts written to parse this data may become incompatible with the new format. A new minor version number will be created whenever new data becomes available.</p> <h3>v1 Query Files</h3>
<p>Any file with the <b>.json</b> extension under the <b>instrumentation/v1/query/</b> directory is recognized as a query for instrumentation data.</p>
<p>These files must contain a JSON object with the following keys. The <b>version</b> key is required, but all other fields are optional.</p> <dl> 
<dt><b><b>version</b></b></dt> 
<dd>The Data Version of snippet files to generate. <p>In query files, this may be specified either as an integer major version or as an object with <b>major</b> and <b>minor</b> members. For example, <b>1</b> and <b>{ &quot;major&quot;: 1, &quot;minor&quot;: 0 }</b> both request version <b>1.0</b>. Specifying a minor version is optional. CMake will always generate instrumentation data for the most recent minor version, even if an earlier minor version is requested.</p> <p>Currently, the only supported version is <b>1.0</b>. Query files with an unknown data version will be ignored.</p> </dd> 
<dt><b><b>callbacks</b></b></dt> 
<dd>A list of command-line strings for Callbacks to handle collected instrumentation data. Whenever these callbacks are executed, the full path to a v1 Index File is appended to the arguments included in the string.</dd> 
<dt><b><b>hooks</b></b></dt> 
<dd>A list of strings specifying when Indexing should occur automatically. These are the intervals when instrumentation data should be collated and user Callbacks should be invoked to handle the data. Elements in this list should be one of the following:</dd>
</dl> <ul> <li><b>postGenerate</b></li> <li><b>preBuild</b> (called when <b>ninja</b> or <b>make</b> is invoked)</li> <li><b>postBuild</b> (called when <b>ninja</b> or <b>make</b> completes)</li> <li><b>preCMakeBuild</b> (called when <b>cmake --build</b> &lt;#cmdoption-cmake-build&gt; is invoked)</li> <li><b>postCMakeBuild</b> (called when <b>cmake --build</b> &lt;#cmdoption-cmake-build&gt; completes)</li> <li><b>postCMakeInstall</b></li> <li><b>postCMakeWorkflow</b></li> <li><b>postCTest</b></li>
</ul>
<p><b>preBuild</b> and <b>postBuild</b> are not supported when using the <b>MSYS Makefiles</b> &lt;#generator:MSYS Makefiles&gt; or <b>FASTBuild</b> &lt;#generator:FASTBuild&gt; generators. Additionally, they will not be triggered when the build tool is invoked by <b>cmake --build</b> &lt;#cmdoption-cmake-build&gt;.</p>
<dl> 
<dt><b><b>options</b></b></dt> 
<dd>A list of strings used to enable certain optional behavior, including the collection of certain additional data. Elements in this list should be one of the following:</dd>
</dl> <dl> 
<dt><b><b>staticSystemInformation</b></b></dt> 
<dd>Enables collection of the static information about the host machine CMake is being run from. This data is collected during Indexing and is included in the generated v1 Index File.</dd> 
<dt><b><b>dynamicSystemInformation</b></b></dt> 
<dd>Enables collection of the dynamic information about the host machine CMake is being run from. Data is collected for every v1 Snippet File generated by CMake, and includes information from immediately before and after the command is executed.</dd> 
<dt><b><b>cdashSubmit</b></b></dt> 
<dd>Enables including instrumentation data in CDash. This is equivalent to having the <b>CTEST_USE_INSTRUMENTATION</b> &lt;#envvar:CTEST_USE_INSTRUMENTATION&gt; environment variable enabled.</dd> 
<dt><b><b>cdashVerbose</b></b></dt> 
<dd>Enables including the full untruncated commands in data submitted to CDash. Equivalent to having the <b>CTEST_USE_VERBOSE_INSTRUMENTATION</b> &lt;#envvar:CTEST_USE_VERBOSE_INSTRUMENTATION&gt; and <b>CTEST_USE_INSTRUMENTATION</b> &lt;#envvar:CTEST_USE_INSTRUMENTATION&gt; environment variables enabled.</dd> 
<dt><b><b>trace</b></b></dt> 
<dd>Enables generation of a Google Trace File during Indexing to visualize data from the v1 Snippet Files collected.</dd>
</dl>
<p>The <b>callbacks</b> listed will be invoked during the specified hooks <i>at a minimum</i>. When there are multiple query files, the <b>callbacks</b>, <b>hooks</b> and <b>options</b> between them will be merged. Therefore, if any query file includes any <b>hooks</b>, every <b>callback</b> across all query files will be executed at every <b>hook</b> across all query files. Additionally, if any query file requests optional data using the <b>options</b> field, any related data will be present in all snippet files. User written <b>callbacks</b> should be able to handle the presence of this optional data, since it may be requested by an unrelated query.</p>
<p>The JSON format is described in machine-readable form by <b>this JSON schema</b>.</p>
<p>Example:</p> 
<pre>{
  &quot;version&quot;: 1,
  &quot;callbacks&quot;: [
    &quot;/usr/bin/python callback.py&quot;,
    &quot;/usr/bin/cmake -P callback.cmake arg&quot;,
  ],
  &quot;hooks&quot;: [
    &quot;postCMakeBuild&quot;,
    &quot;postCMakeInstall&quot;
  ],
  &quot;options&quot;: [
    &quot;staticSystemInformation&quot;,
    &quot;dynamicSystemInformation&quot;,
    &quot;cdashSubmit&quot;,
    &quot;trace&quot;
  ]
}
</pre>
<p>In this example, after every <b>cmake --build</b> &lt;#cmdoption-cmake-build&gt; or <b>cmake --install</b> &lt;#cmdoption-cmake-install&gt; invocation, an index file <b>index-&lt;timestamp&gt;.json</b> will be generated in <b>&lt;build&gt;/.cmake/instrumentation/v1/data/index</b> containing a list of data snippet files created since the previous indexing. The commands <b>/usr/bin/python callback.py index-&lt;timestamp&gt;.json</b> and <b>/usr/bin/cmake -P callback.cmake arg index-&lt;timestamp&gt;.json</b> will be executed in that order. The index file will contain the <b>staticSystemInformation</b> data and each snippet file listed in the index will contain the <b>dynamicSystemInformation</b> data. Additionally, the index file will contain the path to the generated Google Trace File. Once both callbacks have completed, the index file and data files listed by it (including snippet files, but not the trace file) will be deleted from the project build tree. The instrumentation data will be present in the XML files submitted to CDash, but with truncated command strings because <b>cdashVerbose</b> was not enabled.</p> <h3>v1 Data Files</h3>
<p>There are four types of data files generated as part of API v1: the v1 Snippet File, v1 Index File, v1 CMake Content File, and the Google Trace File. These files live in <b>&lt;build&gt;/.cmake/instrumentation/v1/data/</b> under the project build tree.</p>
<p>Note that the <b>v1</b> delineation of these files refers to the API v1. The Data Version of these files is specified with a <b>version</b> field as part of the file contents.</p> <h3>v1 Snippet File</h3>
<p>Snippet files are generated for every compile, link and custom command invoked as part of the CMake build or install step and contain instrumentation data about the command executed. Additionally, snippet files are created for the following:</p> <ul> <li>The CMake configure step</li> <li>The CMake generate step</li> <li>Entire build step (executed with <b>cmake --build</b> &lt;#cmdoption-cmake-build&gt;)</li> <li>Entire install step (executed with <b>cmake --install</b> &lt;#cmdoption-cmake-install&gt;)</li> <li>Each time <b>ctest</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; is invoked to run tests &lt;#run-tests&gt; (even if no tests are found)</li> <li>Each individual test executed by <b>ctest</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;</li>
</ul><p>These files remain in the build tree until after Indexing occurs and any user-specified Callbacks are executed.</p>
<p><b>Note:</b></p> <p>Configure and generate snippet files are not written by CMake until the generate step is complete. When using <b><a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)&gt; or <b><a href="/docs/linux/man/1-ccmake/">ccmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ccmake/">ccmake</a>(1)&gt;, triggering only configure step(s) without generating the project files will not generate any configure snippets. Once the generate step is run, there will be one configure snippet for each time the configure step was run.</p><p>Snippet files have a filename with the syntax <b>&lt;role&gt;-&lt;hash&gt;-&lt;timestamp&gt;.json</b> and contain the following data:</p> <dl> 
<dt><b><b>version</b></b></dt> 
<dd>The Data Version of the snippet file. Currently the version is always <b>{ &quot;major&quot;: 1, &quot;minor&quot;: 0 }</b>.</dd> 
<dt><b><b>command</b></b></dt> 
<dd>The full command executed. Excluded when <b>role</b> is <b>build</b>.</dd> 
<dt><b><b>workingDir</b></b></dt> 
<dd>The working directory in which the <b>command</b> was executed.</dd> 
<dt><b><b>result</b></b></dt> 
<dd>The exit code of the command, an integer. This will be <b>null</b> when <b>role</b> is <b>build</b>.</dd> 
<dt><b><b>role</b></b></dt> 
<dd>The type of command executed, which will be one of the following values:</dd>
</dl> <ul> <li><b>configure</b>: the CMake configure step</li> <li><b>generate</b>: the CMake generate step</li> <li><b>compile</b>: an individual compile step invoked during the build</li> <li><b>link</b>: an individual link step invoked during the build</li> <li><b>custom</b>: an individual custom command invoked during the build</li> <li><b>build</b>: a complete <b>make</b> or <b>ninja</b> invocation (not through <b>cmake --build</b> &lt;#cmdoption-cmake-build&gt;).</li> <li><b>cmakeBuild</b>: a complete <b>cmake --build</b> &lt;#cmdoption-cmake-build&gt; invocation</li> <li><b>cmakeInstall</b>: a complete <b>cmake --install</b> &lt;#cmdoption-cmake-install&gt; invocation</li> <li><b>install</b>: an individual <b>cmake -P cmake_install.cmake</b> invocation</li> <li><b>ctest</b>: a complete <b>ctest</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt; command invocation</li> <li><b>test</b>: a single test executed by <b>ctest</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;</li>
</ul>
<dl> 
<dt><b><b>target</b></b></dt> 
<dd>The CMake target associated with the command. Only included when <b>role</b> is <b>compile</b> or <b>link</b>, or when <b>role</b> is <b>custom</b> and the custom command is attached to a target with <b>add_custom_command(TARGET)</b> &lt;#target&gt;. In conjunction with <b>cmakeContent</b>, this can be used to look up the target <b>TYPE</b> &lt;#prop_tgt:TYPE&gt; and <b>LABELS</b> &lt;#prop_tgt:LABELS&gt;.</dd> 
<dt><b><b>timeStart</b></b></dt> 
<dd>Time at which the command started, expressed as the number of milliseconds since the system epoch.</dd> 
<dt><b><b>duration</b></b></dt> 
<dd>The duration that the command ran for, expressed in milliseconds.</dd> 
<dt><b><b>outputs</b></b></dt> 
<dd>The command's output file(s), an array. Only included when <b>role</b> is one of: <b>compile</b>, <b>link</b>, <b>custom</b>.</dd> 
<dt><b><b>outputSizes</b></b></dt> 
<dd>The size(s) in bytes of the <b>outputs</b>, an array. For files which do not exist, the size is 0. Included under the same conditions as the <b>outputs</b> field.</dd> 
<dt><b><b>source</b></b></dt> 
<dd>The source file being compiled. Only included when <b>role</b> is <b>compile</b>.</dd> 
<dt><b><b>language</b></b></dt> 
<dd>The language of the source file being compiled. Only included when <b>role</b> is <b>compile</b> or <b>link</b>.</dd> 
<dt><b><b>testName</b></b></dt> 
<dd>The name of the test being executed. Only included when <b>role</b> is <b>test</b>.</dd> 
<dt><b><b>config</b></b></dt> 
<dd>The Build Configuration &lt;#build-configurations&gt;, such as <b>Release</b> or <b>Debug</b>. Only included when <b>role</b> is one of: <b>compile</b>, <b>link</b>, <b>custom</b>, <b>install</b>, <b>test</b>.</dd> 
<dt><b><b>dynamicSystemInformation</b></b></dt> 
<dd>Specifies the dynamic information collected about the host machine CMake is being run from. Data is collected for every snippet file generated by CMake, with data immediately before and after the command is executed. Only included when enabled by the v1 Query Files.</dd>
</dl> <dl> 
<dt><b><b>beforeHostMemoryUsed</b></b></dt> 
<dd>The Host Memory Used in KiB at <b>timeStart</b>.</dd> 
<dt><b><b>afterHostMemoryUsed</b></b></dt> 
<dd>The Host Memory Used in KiB at <b>timeStart + duration</b>.</dd> 
<dt><b><b>beforeCPULoadAverage</b></b></dt> 
<dd>The Average CPU Load at <b>timeStart</b>, or <b>null</b> if it cannot be determined.</dd> 
<dt><b><b>afterCPULoadAverage</b></b></dt> 
<dd>The Average CPU Load at <b>timeStart + duration</b>, or <b>null</b> if it cannot be determined.</dd>
</dl>
<dl> 
<dt><b><b>cmakeContent</b></b></dt> 
<dd>The path to a v1 CMake Content File located under <b>data</b>, which contains information about the CMake configure and generate steps responsible for generating the <b>command</b> in this snippet. When using <b><a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)&gt; or <b><a href="/docs/linux/man/1-ccmake/">ccmake</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-ccmake/">ccmake</a>(1)&gt;, this field may be <b>null</b> for all configure steps up to the most recent one before the generate step.</dd> 
<dt><b><b>showOnly</b></b></dt> 
<dd>A boolean representing whether the <b>--show-only</b> &lt;#cmdoption-ctest-N&gt; option was passed to <b>ctest</b> &lt;#manual:<a href="/docs/linux/man/1-ctest/">ctest</a>(1)&gt;. Only included when <b>role</b> is <b>ctest</b>.</dd>
</dl>
<p>Example:</p> 
<pre>{
  &quot;version&quot;: {
    &quot;major&quot;: 1,
    &quot;minor&quot;: 0
  },
  &quot;command&quot; : &quot;\&quot;/usr/bin/c++\&quot; \&quot;-MD\&quot; \&quot;-MT\&quot; \&quot;CMakeFiles/main.dir/main.cxx.o\&quot; \&quot;-MF\&quot; \&quot;CMakeFiles/main.dir/main.cxx.o.d\&quot; \&quot;-o\&quot; \&quot;CMakeFiles/main.dir/main.cxx.o\&quot; \&quot;-c\&quot; \&quot;&lt;src&gt;/main.cxx\&quot;&quot;,
  &quot;role&quot; : &quot;compile&quot;,
  &quot;result&quot; : 1,
  &quot;target&quot;: &quot;main&quot;,
  &quot;language&quot; : &quot;C++&quot;,
  &quot;outputs&quot; : [ &quot;CMakeFiles/main.dir/main.cxx.o&quot; ],
  &quot;outputSizes&quot; : [ 0 ],
  &quot;source&quot; : &quot;&lt;src&gt;/main.cxx&quot;,
  &quot;config&quot; : &quot;Debug&quot;,
  &quot;dynamicSystemInformation&quot; :
  {
    &quot;afterCPULoadAverage&quot; : 2.3500000000000001,
    &quot;afterHostMemoryUsed&quot; : 6635680.0
    &quot;beforeCPULoadAverage&quot; : 2.3500000000000001,
    &quot;beforeHostMemoryUsed&quot; : 6635832.0
  },
  &quot;timeStart&quot; : 1737053448177,
  &quot;duration&quot; : 31,
  &quot;cmakeContent&quot; : &quot;content/cmake-2025-07-11T12-46-32-0572.json&quot;
}
</pre>
<h3>v1 Index File</h3>
<p>Index files contain a list of v1 Snippet Files. It serves as an entry point for navigating the instrumentation data. They are generated whenever Indexing occurs and deleted after any user-specified Callbacks are executed.</p> <dl> 
<dt><b><b>version</b></b></dt> 
<dd>The Data Version of the index file. Currently this is always written as: <b>{ &quot;major&quot;: 1, &quot;minor&quot;: 0 }</b>.</dd> 
<dt><b><b>buildDir</b></b></dt> 
<dd>The build directory of the CMake project.</dd> 
<dt><b><b>dataDir</b></b></dt> 
<dd>The full path to the <b>&lt;build&gt;/.cmake/instrumentation/v1/data/</b> directory.</dd> 
<dt><b><b>hook</b></b></dt> 
<dd>The name of the hook responsible for generating the index file. In addition to the hooks that can be specified by one of the v1 Query Files, this value may be set to <b>manual</b> if indexing is performed by invoking <b>ctest --collect-instrumentation</b> &lt;#cmdoption-ctest-collect-instrumentation&gt;. <p>Note that the hook is not directly tied to what data may be available. A <b>postBuild</b> hook, for example, may include <b>test</b> or <b>install</b> snippets, if these steps were run since the previous indexing.</p> </dd> 
<dt><b><b>snippets</b></b></dt> 
<dd>Contains a list of v1 Snippet Files. This includes all snippet files generated since the previous index file was created. The file paths are relative to <b>dataDir</b>. <p>This list may be empty if indexing was run twice in succession, such as when building multiple times with both the <b>preBuild</b> and <b>postBuild</b> hooks enabled.</p> </dd> 
<dt><b><b>trace</b></b></dt> 
<dd>Contains the path to the Google Trace File. This includes data from all corresponding <b>snippets</b> in the index file. The file path is relative to <b>dataDir</b>. Only included when enabled by the v1 Query Files.</dd> 
<dt><b><b>staticSystemInformation</b></b></dt> 
<dd>Specifies the static information collected about the host machine CMake is being run from. If CMake is unable to determine the value of any given field, it will be <b>null</b>. See <b>cmake_host_system_information()</b> &lt;#command:cmake_host_system_information&gt; for a description of each of the following fields. <p>Only included when enabled by the v1 Query Files.</p> </dd>
</dl> <ul> <li><b>OSName</b></li> <li><b>OSPlatform</b></li> <li><b>OSRelease</b></li> <li><b>OSVersion</b></li> <li><b>familyId</b></li> <li><b>hostname</b></li> <li><b>is64Bits</b></li> <li><b>modelId</b></li> <li><b>modelName</b></li> <li><b>numberOfLogicalCPU</b></li> <li><b>numberOfPhysicalCPU</b></li> <li><b>processorAPICID</b></li> <li><b>processorCacheSize</b></li> <li><b>processorClockFrequency</b></li> <li><b>processorName</b></li> <li><b>totalPhysicalMemory</b></li> <li><b>totalVirtualMemory</b></li> <li><b>vendorID</b></li> <li><b>vendorString</b></li>
</ul>
<p>Example:</p> 
<pre>{
  &quot;version&quot;: {
    &quot;major&quot;: 1,
    &quot;minor&quot;: 0
  },
  &quot;hook&quot;: &quot;manual&quot;,
  &quot;buildDir&quot;: &quot;&lt;build&gt;&quot;,
  &quot;dataDir&quot;: &quot;&lt;build&gt;/.cmake/instrumentation/v1/data&quot;,
  &quot;snippets&quot;: [
    &quot;configure-&lt;hash&gt;-&lt;timestamp&gt;.json&quot;,
    &quot;generate-&lt;hash&gt;-&lt;timestamp&gt;.json&quot;,
    &quot;compile-&lt;hash&gt;-&lt;timestamp&gt;.json&quot;,
    &quot;compile-&lt;hash&gt;-&lt;timestamp&gt;.json&quot;,
    &quot;link-&lt;hash&gt;-&lt;timestamp&gt;.json&quot;,
    &quot;install-&lt;hash&gt;-&lt;timestamp&gt;.json&quot;,
    &quot;ctest-&lt;hash&gt;-&lt;timestamp&gt;.json&quot;,
    &quot;test-&lt;hash&gt;-&lt;timestamp&gt;.json&quot;,
    &quot;test-&lt;hash&gt;-&lt;timestamp&gt;.json&quot;,
  ],
  &quot;trace&quot;: &quot;trace/trace-&lt;timestamp&gt;.json&quot;
}
</pre>
<h3>v1 CMake Content File</h3>
<p>CMake content files contain information about the CMake configure and generate steps. Each v1 Snippet File provides the path to one of these files corresponding to the CMake invocation responsible for generating its command.</p>
<p>Each CMake content file contains the following:</p> <dl> 
<dt><b><b>version</b></b></dt> 
<dd>The Data Version of the content file. Currently the version is always <b>{ &quot;major&quot;: 1, &quot;minor&quot;: 0 }</b>.</dd> 
<dt><b><b>project</b></b></dt> 
<dd>The value of <b>CMAKE_PROJECT_NAME</b> &lt;#variable:CMAKE_PROJECT_NAME&gt;.</dd> 
<dt><b><b>custom</b></b></dt> 
<dd>An object containing arbitrary JSON data specified by the user with the Custom CMake Content &lt;#cmake-instrumentation-custom-content&gt; functionality of the <b>cmake_instrumentation()</b> &lt;#command:cmake_instrumentation&gt; command.</dd> 
<dt><b><b>targets</b></b></dt> 
<dd>An object containing CMake targets, indexed by name, that have corresponding instrumentation data. Each target contains the following:</dd>
</dl> <dl> 
<dt><b><b>type</b></b></dt> 
<dd>The <b>TYPE</b> &lt;#prop_tgt:TYPE&gt; property of the target. Only <b>EXECUTABLE</b>, <b>STATIC_LIBRARY</b>, <b>SHARED_LIBRARY</b>, <b>MODULE_LIBRARY</b> and <b>OBJECT_LIBRARY</b> targets are included.</dd> 
<dt><b><b>labels</b></b></dt> 
<dd>The <b>LABELS</b> &lt;#prop_tgt:LABELS&gt; property of the target.</dd>
</dl>
<h3>Google Trace File</h3>
<p>CMake can generate a file in the Google Trace Event Format &lt;https://docs.google.com/document/d/1CvAClvFfyA5R-PhYUmn5OOQtYMH4h6I0nSsKchNAySU/preview&gt; to help visualize collected instrumentation data. Enabling the <b>trace</b> option in the v1 Query Files causes such a file to be generated under <b>&lt;build&gt;/.cmake/instrumentation/v1/data/trace</b> whenever Indexing occurs.</p>
<p>Generated trace files include data from all v1 Snippet Files listed in the current index file.</p>
<p>When instrumentation data is deleted by CMake after Indexing, the most recent trace file remains so that it can be manually inspected without the need for any custom Callbacks.</p>
<p>Trace files are stored in the <b>JSON Array Format</b>, where each v1 Snippet File corresponds to a single trace event object. Each trace event contains the following data:</p> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>A descriptive name generated by CMake based on the given snippet data.</dd> 
<dt><b><b>cat</b></b></dt> 
<dd>The <b>role</b> from the v1 Snippet File.</dd> 
<dt><b><b>ph</b></b></dt> 
<dd>Currently, always <b>&quot;X&quot;</b> to represent &quot;Complete Events&quot;.</dd> 
<dt><b><b>ts</b></b></dt> 
<dd>The <b>timeStart</b> from the v1 Snippet File, converted from milliseconds to microseconds.</dd> 
<dt><b><b>dur</b></b></dt> 
<dd>The <b>duration</b> from the v1 Snippet File, converted from milliseconds to microseconds.</dd> 
<dt><b><b>pid</b></b></dt> 
<dd>Unused (always zero).</dd> 
<dt><b><b>tid</b></b></dt> 
<dd>An integer ranging from zero to the number of concurrent jobs with which the processes being indexed ran. This is a synthetic ID calculated by CMake based on the <b>ts</b> and <b>dur</b> of all snippet files being indexed in order to produce a more useful visualization of the process concurrency.</dd> 
<dt><b><b>args</b></b></dt> 
<dd>Contains all data from the v1 Snippet File corresponding to this trace event.</dd>
</dl><h2>Copyright</h2>
<p>2000-2026 Kitware, Inc. and Contributors</p>
