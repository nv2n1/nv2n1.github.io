---
title: "dotnet-workload-install(1)"
name: "dotnet-workload-install"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-workload-install/"
description: "dotnet-workload-install – Installs optional workloads."
---

<h2>dotnet workload install</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-workload-install - Installs optional workloads.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet workload install &lt;WORKLOAD_ID&gt;...
    [--configfile &lt;FILE&gt;] [--disable-parallel]
    [--ignore-failed-sources] [--include-previews] [--interactive]
    [--no-cache] [--skip-manifest-update] [--source &lt;SOURCE&gt;]
    [--temp-dir &lt;PATH&gt;] [-v|--verbosity &lt;LEVEL&gt;] [--version &lt;VERSION&gt;]
dotnet workload install -?|-h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet workload install command installs one or more <i>optional workloads</i>. Optional workloads can be installed on top of the .NET SDK to provide support for various application types, such as .NET MAUI and Blazor WebAssembly AOT (https://devblogs.microsoft.com/aspnet/asp-net-core-updates-in-net-6-preview-4/#blazor-webassembly-ahead-of-time-aot-compilation).</p>
<p>When the command is in workload-set update mode, workload versions installed:</p>
<dl> 
<dt>•</dt> 
<dd>Are from the latest workload set or a workload set version specified in a global.json or --version option.</dd> 
<dt>•</dt> 
<dd>Might not be the latest version available of each individual workload. For example, the install command won’t install a newer workload set if you previously used the --version flag.</dd>
</dl>
<p>For more information, see .NET SDK workload sets. workload-set update mode is available since 8.0.400 SDK.</p>
<p>Use dotnet workload search to learn what workloads are available to install.</p> <h3>When to run elevated</h3>
<p>For macOS and Linux SDK installations that are installed to a protected directory, the command needs to run elevated (use the sudo command). On Windows, the command doesn’t need to run elevated even if the SDK is installed to the <i>Program Files</i> directory. For Windows, the command uses MSI installers for that location.</p> <h3>Results vary by SDK version</h3>
<p>The dotnet workload commands operate in the context of specific SDK versions. Suppose you have both .NET 6.0.100 SDK and .NET 6.0.200 SDK installed. The dotnet workload commands will give different results depending on which SDK version you select. This behavior applies to major and minor version and feature band differences, not to patch version differences. For example, .NET SDK 6.0.101 and 6.0.102 give the same results, whereas 6.0.100 and 6.0.200 give different results. You can specify the SDK version by using the <i>global.json</i> file.</p> <h3>Advertising manifests</h3>
<p>The names and versions of the assets that a workload installation requires are maintained in <i>manifests</i>. By default, the dotnet workload install command downloads the latest available manifests before it installs a workload. The local copy of a manifest then provides the information needed to find and download the assets for a workload.</p>
<p>The dotnet workload list command compares the versions of installed workloads with the currently available versions. When it finds that a version newer than the installed version is available, it advertises that fact in the command output. These newer-version notifications in dotnet workload list are available starting in .NET 6.</p>
<p>To enable these notifications, the latest available versions of the manifests are downloaded and stored as <i>advertising manifests</i>. These downloads happen asynchronously in the background when any of the following commands are run.</p>
<dl> 
<dt>•</dt> 
<dd>dotnet build</dd> 
<dt>•</dt> 
<dd>dotnet pack</dd> 
<dt>•</dt> 
<dd>dotnet publish</dd> 
<dt>•</dt> 
<dd>dotnet restore</dd> 
<dt>•</dt> 
<dd>dotnet run</dd> 
<dt>•</dt> 
<dd>dotnet test</dd>
</dl>
<p>If a command finishes before the manifest download finishes, the download is stopped. The download is tried again the next time one of these commands is run. You can set environment variables to disable these background downloads or control their frequency. By default, they don’t happen more than once a day.</p>
<p>You can prevent the dotnet workload install command from doing manifest downloads by using the --skip-manifest-update option.</p>
<p>The dotnet workload update command also downloads advertising manifests. The downloads are required to learn if an update is available, so there is no option to prevent them from running. However, you can use the --advertising-manifests-only option to skip workload updates and only do the manifest downloads. This option is available starting in .NET 6.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>WORKLOAD_ID</b><b>...</b></dd>
</dl> <p>The workload ID or multiple IDs to install. Use dotnet workload search to learn what workloads are available.</p> <h2>OPTIONS</h2>
<p><b>--configfile &lt;FILE&gt;</b><b></b></p>
<p>The NuGet configuration file (<i>nuget.config</i>) to use. If specified, only the settings from this file will be used. If not specified, the hierarchy of configuration files from the current directory will be used. For more information, see Common NuGet Configurations.</p>
<p><b>--disable-parallel</b><b></b></p>
<p>Prevents restoring multiple projects in parallel.</p>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<p><b>--ignore-failed-sources</b><b></b></p>
<p>Treats package source failures as warnings.</p>
<p><b>--include-previews</b><b></b></p>
<p>Allows prerelease workload manifests.</p>
<p><b>--interactive</b><b></b></p>
<p>Allows the command to stop and wait for user input or action. For example, to complete authentication.</p>
<p><b>--no-cache</b><b></b></p>
<p>Prevents caching of packages and http requests.</p>
<p><b>--skip-manifest-update</b><b></b></p>
<p>Skip updating the workload manifests. The workload manifests define what assets and versions need to be installed for each workload.</p>
<p><b>-s|--source &lt;SOURCE&gt;</b><b></b></p>
<p>Specifies the URI of the NuGet package source to use. This setting overrides all of the sources specified in the <i>nuget.config</i> files. Multiple sources can be provided by specifying this option multiple times.</p>
<p><b>--temp-dir &lt;PATH&gt;</b><b></b></p>
<p>Specify the temporary directory used to download and extract NuGet packages (must be secure).</p>
<p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. The default is minimal. If you specify detailed or diagnostic verbosity, the command displays information about the Nuget packages that it downloads.</p>
<p><b>version &lt;WORKLOAD_VERSION&gt;</b><b></b></p>
<p>A workload version to display, or one or more workloads and their versions joined by the @ character. Support for the @ character is available since 9.0.200 SDK.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Install the maui workload:</dd>
<dd> <pre>dotnet workload install maui
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Install the maui-android and maui-ios workloads:</dd>
<dd> <pre>dotnet workload install maui-android maui-ios
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Install the workload version specified by the @ character:</dd>
<dd> <pre>dotnet workload install maui@10.0.100
    </pre> </dd></dl>
