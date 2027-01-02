---
title: "dotnet-store(1)"
name: "dotnet-store"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-store/"
description: "dotnet-store – Stores the specified assemblies in the runtime package store."
---

<h2>dotnet store</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <p>[!WARNING] The dotnet store command and the runtime package store feature are <b>deprecated and no longer supported</b>. This command has known issues with .NET 6 and later versions and <b>is not recommended for use</b>. The .NET team plans to eventually stop shipping this command. For more information, see GitHub issue #24752 (https://github.com/dotnet/sdk/issues/24752).</p> <h2>NAME</h2>
<p>dotnet-store - Stores the specified assemblies in the runtime package store.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet store [-m|--manifest &lt;PATH_TO_MANIFEST_FILE&gt;]
  [-f|--framework &lt;FRAMEWORK_VERSION&gt;] [--disable-build-servers]
  [--framework-version &lt;FRAMEWORK_VERSION&gt;]
  [--output &lt;OUTPUT_DIRECTORY&gt;] [-r|--runtime &lt;RUNTIME_IDENTIFIER&gt;] 
  [--skip-optimization] [--skip-symbols]
  [--ucr|--use-current-runtime] [-v|--verbosity &lt;LEVEL&gt;]
  [--working-dir &lt;WORKING_DIRECTORY&gt;]
dotnet store -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2> <p>[!CAUTION] The runtime package store feature is deprecated and no longer functional on .NET 6+. This command might fail with crossgen-related errors. Even when using the --skip-optimization workaround, the generated stores might not work correctly.</p> <p>dotnet store stores the specified assemblies in the runtime package store. By default, assemblies are optimized for the target runtime and framework. For more information, see the runtime package store topic.</p> <h3>Required options</h3>
<dl> 
<dt>•</dt> 
<dd><b>-f|--framework &lt;FRAMEWORK&gt;</b><b></b></dd>
</dl> <p>Specifies the target framework. The target framework has to be specified in the project file.</p> <p><b>--disable-build-servers</b><b></b></p>
<p>Forces the command to ignore any persistent build servers. This option provides a consistent way to disable all use of build caching, which forces a build from scratch. A build that doesn’t rely on caches is useful when the caches might be corrupted or incorrect for some reason. Available since .NET 7 SDK.</p>
<dl> 
<dt>•</dt> 
<dd><b>-m|--manifest &lt;PATH_TO_MANIFEST_FILE&gt;</b><b></b></dd>
</dl> <p>The <i>package store manifest file</i> is an XML file that contains the list of packages to store. The format of the manifest file is compatible with the SDK-style project format. So, a project file that references the desired packages can be used with the -m|--manifest option to store assemblies in the runtime package store. To specify multiple manifest files, repeat the option and path for each file. For example: --manifest packages1.csproj --manifest packages2.csproj.</p> <dl> 
<dt>•</dt> 
<dd><b>-r|--runtime &lt;RUNTIME_IDENTIFIER&gt;</b><b></b></dd>
</dl> <p>The runtime identifier to target.</p> <h3>Optional options</h3>
<dl> 
<dt>•</dt> 
<dd><b>--framework-version &lt;FRAMEWORK_VERSION&gt;</b><b></b></dd>
</dl> <p>Specifies the .NET SDK version. This option enables you to select a specific framework version beyond the framework specified by the -f|--framework option.</p> <dl> 
<dt>•</dt> 
<dd><b>-o|--output &lt;OUTPUT_DIRECTORY&gt;</b><b></b></dd>
</dl> <p>Specifies the path to the runtime package store. If not specified, it defaults to the <i>store</i> subdirectory of the user profile .NET installation directory.</p> <dl> 
<dt>•</dt> 
<dd><b>--skip-optimization</b><b></b></dd>
</dl> <p>Skips the optimization phase. For more information about optimization, see Preparing a runtime environment.</p> <dl> 
<dt>•</dt> 
<dd><b>--skip-symbols</b><b></b></dd>
</dl> <p>Skips symbol generation. Currently, you can only generate symbols on Windows and Linux.</p> <dl> 
<dt>•</dt> 
<dd><b>--ucr|--use-current-runtime</b><b></b></dd>
</dl> <p>Use current runtime as the target runtime. The default is false.</p> <p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p>
<dl> 
<dt>•</dt> 
<dd><b>-w|--working-dir &lt;WORKING_DIRECTORY&gt;</b><b></b></dd>
</dl> <p>The working directory used by the command. If not specified, it uses the <i>obj</i> subdirectory of the current directory.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Store the packages specified in the <i>packages.csproj</i> project file for .NET 6.0.1:</dd>
<dd> <pre>dotnet store --manifest packages.csproj --framework-version 6.0.1 --framework net6.0 --runtime win-x64
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Store the packages specified in the <i>packages.csproj</i> without optimization:</dd>
<dd> <pre>dotnet store --manifest packages.csproj --skip-optimization --framework net6.0 --runtime linux-x64
    </pre> </dd></dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Runtime package store</dd>
</dl>
