---

title: "xbuild(1)"
name: "xbuild"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xbuild/"
description: "xbuild – Mono's tool to build MSBuild project files"
---

<p>xbuild – Mono's tool to build MSBuild project files</p> <h2>SYNOPSIS</h2>
<pre><code>xbuild [option] [project-file]</code></pre><h2>DESCRIPTION</h2>
<p>xbuild can be used to build MSBuild project files. Integrated Development Environments like MonoDevelop and &quot;Microsoft Visual Studio .NET&quot; use msbuild project file format.</p>
<p>xbuild takes the path of the project or solution file to build, as the main argument. If no file is specified then it tries to build any solution file or project file in the current directory, that has a *proj extension.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>/target:T1[,TN]</b></dt> 
<dd>List of targets to build</dd> 
<dt><b>/property:Name=Value</b></dt> 
<dd>Set or override project properties</dd> 
<dt><b>/logger:&lt;logger&gt;</b></dt> 
<dd>Custom logger to log build events</dd> 
<dt><b>/toolsversion:version , /tv:version</b></dt> 
<dd>Specify the toolset version to use. <p>Eg. /tv:4.0 <br/> This would cause 4.0 version of the Microsoft.Common.targets (among others) to be used. This overrides <br/> the value specified in a project file.</p> <p>Valid values: 2.0, 3.0, 3.5 and 4.0</p> </dd> 
<dt><b>/verbosity:&lt;level&gt;</b></dt> 
<dd>Logger verbosity level : quiet, minimal, normal, detailed, diagnostic</dd> 
<dt><b>/validate</b></dt> 
<dd>Validate the project file against the schema</dd> 
<dt><b>/validate:&lt;schema&gt;</b></dt> 
<dd>Validate the project file against the specified schema</dd> 
<dt><b>/consoleloggerparameters:&lt;params&gt; , /clp:&lt;params&gt;</b></dt> 
<dd>Parameters for the console logger : PerfomanceSummary, Summary, NoSummary, NoItemAndPropertyList, Verbosity</dd> 
<dt><b>/filelogger[n] , /fl[n]</b></dt> 
<dd>Logs the output to a file, named 'msbuild.log' by default. If the optional number 'n' is specified, then it logs to 'msbuild[n].log' . Parameters for this logger, including the log file name can be specified via a corresponding /flp[n] option. Default verbosity for file loggers is 'detailed. 'n' can be between 1-9.</dd> 
<dt><b>/fileloggerparameters[n]:&lt;params&gt; , /flp[n]:&lt;params&gt;</b></dt> 
<dd>Parameters for a file logger. This implies a corresponding /fl[n]. 'n' can be between 1-9, and is used to add upto 10 file loggers. Parameters can be, besides the ones available for console logger:</dd>
</dl> <dl> 
<dt><i>LogFile=&lt;file&gt;</i></dt> 
<dd>File to which the build log will be written.</dd> 
<dt><i>Append</i></dt> 
<dd>If this is used, then the log file is appended to, else a new one will be created.</dd> 
<dt><i>Encoding=&lt;encoding&gt;</i></dt> 
<dd>Encoding to use for the log file, eg. UTF-8, ASCII.</dd> 
<dt>Eg: xbuild foo.csproj /flp:Verbosity=normal &quot;/flp1:LogFile=build.log;Append;Encoding=ASCII&quot;</dt> 

</dl> <dl> 
<dt><b>/nologo</b></dt> 
<dd>Don't show the initial xbuild banner</dd> 
<dt><b>/help</b></dt> 
<dd>Show xbuild usage</dd> 
<dt><b>/version</b></dt> 
<dd>Display xbuild version</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><i>XBUILD_EMIT_SOLUTION</i></dt> 
<dd>If this variable is set, then the project file generated from a solution file is emitted.</dd> 
<dt><i>XBUILD_LOG_REFERENCE_RESOLVER</i></dt> 
<dd>References are resolved by trying a list of assembly search paths ($(AssemblySearchPaths)). If xbuild is unable to resolve a reference, then it logs details of why the various search paths failed. If this variable is set, then it logs the same even for references that were resolved successfully. These logs show up if the verbosity is set to detailed or higher.</dd> 
<dt><i>MSBuildExtensionsPath</i></dt> 
<dd>MSBuild extensions are usually installed in $(MSBuildExtensionsPath), which xbuild resolves to $prefix/lib/mono/xbuild . When used in Import, like: <p> <br/> &lt;Import Project=&quot;$(MSBuildExtensionsPath)\TestTargets.targets&quot;/&gt;</p> <p>xbuild tries various values for the msbuild property $(MSBuildExtensionsPath), in order:</p> <p> <br/> 1. Paths specified in the environment variable $MSBuildExtensionsPath. <br/> 2. /Library/Frameworks/Mono.framework/External/xbuild on Mac OSX. <br/> 3. $XDG_CONFIG_HOME/xbuild/tasks (or Environment.SpecialFolder.ApplicationData) <br/> 4. $prefix/lib/mono/xbuild (default location)</p> <p>Anywhere else in the project files, $(MSBuildExtensionsPath) will always resolve to the default location. This is a xbuild-only feature. This is also applicable for the properties $(MSBuildExtensionsPath32) and $(MSBuildExtensionsPath64), and the environment variables have the corresponding names - MSBuildExtensionsPath32/64 .</p> </dd> 
<dt><i>XBUILD_FRAMEWORK_FOLDERS_PATH</i></dt> 
<dd>With ToolsVersion 4.0, projects can target arbitrary frameworks referenced by TargetFrameworkMoniker, which is of the format: <p> <br/> Identifier,Version=&lt;version&gt;[,Profile=&lt;profile&gt;]</p> <p>Eg. &quot;.NETFramework,Version=v4.0&quot;</p> <p>The 3 parts of the moniker are given by the msbuild properties:</p> <p> <br/> $(TargetFrameworkIdentifier), $(TargetFrameworkVersion) and $(TargetFrameworkProfile)</p> <p>This moniker maps to a framework description file on disk:</p> <p> <br/> &lt;framework_root&gt;/Identifier/Version/[Profile]/RedistList/FrameworkList.xml</p> <p>This file is used to determine the path where to find the framework assemblies for this particular framework.</p> <p>Framework root here is configurable and is resolved in the following order:</p>  <pre>  1. Paths specified in the environment variable $XBUILD_FRAMEWORK_FOLDERS_PATH
  2. /Library/Frameworks/Mono.framework/External/xbuild-frameworks on Mac OSX.
  3. MSBuild property $(TargetFrameworkRoot)
  4. $prefix/lib/mono/xbuild-frameworks (default location)</pre> <p>XBuild tries the paths given above, in order, till it finds a FrameworkList.xml for the moniker. Running with /v:detailed or higher verbosity will show the various paths that it tries.</p> <p>The FrameworkList.xml itself just has a root element like:</p> <p> <br/> &lt;FileList Name=&quot;.NET Framework 3.5&quot; TargetFrameworkDirectory=&quot;..\..\..\..\3.5&quot; IncludeFramework=&quot;v3.0&quot;&gt; <br/> &lt;/FileList&gt;</p> <p>Here the TargetFrameworkDirectory attribute specifies the directory where the assemblies for this particular framework can be found. If this is not set, then the parent of the folder containing the xml file is taken as the framework directory.</p> <p>IncludeFramework attribute specifies the version of a framework (under the *same* $(TargetFrameworkIdentifier)) which should be included in the final list of Target framework directories.</p>  </dd> 
<dt><i>XBUILD_COLORS</i></dt> 
<dd>If this variable is set, it contains a string of the form &quot;type=foreground,type=..&quot; that specifies which color to use to display errors/warnings etc on some terminals. Type here can be:  <pre>	errors, warnings, messages or events
	events: These are project/target/task start and end event
	        messages.</pre> <p>The possible colors for foreground are: <b>black, red, brightred, green, brightgreen, yellow, brightyellow,</b> blue, brightblue, magenta, brightmagenta, cyan, brightcyan, grey, white and brightwhite.</p> <p>For example, you could set this variable from your shell:</p> <pre>	export XBUILD_COLORS
	XBUILD_COLORS=errors=brightred,warnings=blue</pre> <p>You can disable the built-in color scheme by setting this variable to &quot;disable&quot;.</p>  </dd>
</dl> <h2>NOTES</h2>
<p>On Mac OSX, for locating pkg-config (.pc) files, xbuild additionally looks in &quot;/Library/Frameworks/Mono.framework/External/pkgconfig&quot; .</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mono/">mono</a></b>(1), <b><a href="/docs/linux/man/1-mcs/">mcs</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011 Novell, Inc (http://www.novell.com)</p> <h2>MAILING LISTS</h2>
<p>Visit http://lists.ximian.com/mailman/listinfo/mono-devel-list for details.</p> <h2>WEB SITE</h2>
<p>Visit: http://www.mono-project.com for details</p>
