---
title: "dotnet-nuget-push(1)"
name: "dotnet-nuget-push"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-nuget-push/"
description: "dotnet-nuget-push – Pushes a package to the server and publishes it."
---

<h2>dotnet nuget push</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-nuget-push - Pushes a package to the server and publishes it.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet nuget push [&lt;ROOT&gt;] [--allow-insecure-connections] [-d|--disable-buffering] [--force-english-output]
    [--interactive] [-k|--api-key &lt;API_KEY&gt;] [-n|--no-symbols]
    [--no-service-endpoint] [-s|--source &lt;SOURCE&gt;] [--skip-duplicate]
    [-sk|--symbol-api-key &lt;API_KEY&gt;] [-ss|--symbol-source &lt;SOURCE&gt;]
    [-t|--timeout &lt;TIMEOUT&gt;]
    [--configfile &lt;FILE&gt;]
dotnet nuget push -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet nuget push command pushes a package to the server and publishes it. The push command uses server and credential details found in the system’s NuGet config file or chain of config files. For more information on config files, see Configuring NuGet Behavior. NuGet’s default configuration is obtained by loading <i>%AppData%.config</i> (Windows) or <i>$HOME/.nuget/NuGet/NuGet.Config</i> (Linux/macOS), then loading any <i>nuget.config</i> or <i>.nuget.config</i> starting from the root of drive and ending in the current directory.</p>
<p>The command pushes an existing package. It doesn’t create a package. To create a package, use dotnet pack.</p> <h3>Hierarchical folder structure</h3>
<p>This command can store packages in a hierarchical folder structure, which is recommended to optimize performance. It stores packages in a hierarchical folder structure when publishing to a local folder (feed), like nuget add does, if there already is at least one package in the feed that is in a hierarchical folder structure. If the feed has a hierarchical folder structured package already in it, dotnet nuget push respects that structure. So, if you want to publish to a local feed using the .NET CLI instead of the NuGet CLI:</p>
<dl> 
<dt>•</dt> 
<dd>Before you publish the first package, go to your global packages folder, at *%userprofile%.nuget, and select the root folder of a package id. It can be any package that is not part of a framework, like .NET standard or ASP.NET.</dd> 
<dt>•</dt> 
<dd>Copy the selected package folder into the root folder of the local feed.</dd> 
<dt>•</dt> 
<dd>Use dotnet nuget push to publish your package to the local feed.</dd> 
<dt>•</dt> 
<dd>You can now delete the folder you previously copied in, and you can freely use dotnet nuget push to publish to your local feed.</dd>
</dl>
<p>Alternatively, use the NuGet CLI for the first package, then you can use dotnet nuget push for the rest. For more information, see Local feeds.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>ROOT</b><b></b></dd>
</dl> <p>Specifies the file path to the package to be pushed.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>--allow-insecure-connections</b><b></b></dd>
</dl> <p>Allows pushing to HTTP sources (insecure). Available since .NET 10 SDK.</p> <dl> 
<dt>•</dt> 
<dd><b>-d|--disable-buffering</b><b></b></dd>
</dl> <p>Disables buffering when pushing to an HTTP(S) server to reduce memory usage.</p> <dl> 
<dt>•</dt> 
<dd><b>--force-english-output</b><b></b></dd>
</dl> <p>Forces the application to run using an invariant, English-based culture.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<p><b>--interactive</b><b></b></p>
<p>Allows the command to stop and wait for user input or action. For example, to complete authentication.</p>
<dl> 
<dt>•</dt> 
<dd><b>-k|--api-key &lt;API_KEY&gt;</b><b></b></dd>
</dl> <p>The API key for the server.</p> <dl> 
<dt>•</dt> 
<dd><b>-n|--no-symbols</b><b></b></dd>
</dl> <p>Doesn’t push symbols (even if present).</p> <dl> 
<dt>•</dt> 
<dd><b>--no-service-endpoint</b><b></b></dd>
</dl> <p>Doesn’t append “api/v2/package” to the source URL.</p> <dl> 
<dt>•</dt> 
<dd><b>-s|--source &lt;SOURCE&gt;</b><b></b></dd>
</dl> <p>Specifies the server URL. NuGet identifies a UNC or local folder source and simply copies the file there instead of pushing it using HTTP. &gt; &gt; Starting with NuGet 3.4.2, this is a mandatory parameter unless the NuGet config file specifies a DefaultPushSource value. For more information, see Configuring NuGet behavior.</p> <dl> 
<dt>•</dt> 
<dd><b>--skip-duplicate</b><b></b></dd>
</dl> <p>When pushing multiple packages to an HTTP(S) server, treats any 409 Conflict response as a warning so that other pushes can continue.</p> <dl> 
<dt>•</dt> 
<dd><b>-sk|--symbol-api-key &lt;API_KEY&gt;</b><b></b></dd>
</dl> <p>The API key for the symbol server.</p> <dl> 
<dt>•</dt> 
<dd><b>-ss|--symbol-source &lt;SOURCE&gt;</b><b></b></dd>
</dl> <p>Specifies the symbol server URL.</p> <dl> 
<dt>•</dt> 
<dd><b>-t|--timeout &lt;TIMEOUT&gt;</b><b></b></dd>
</dl> <p>Specifies the timeout for pushing to a server in seconds. Defaults to 300 seconds (5 minutes). Specifying 0 applies the default value.</p> <dl> 
<dt>•</dt> 
<dd><b>--configfile</b><b></b></dd>
</dl> <p>The NuGet configuration file (<i>nuget.config</i>) to use. If specified, only the settings from this file will be used. If not specified, the hierarchy of configuration files from the current directory will be used. For more information, see Common NuGet Configurations. Available since .NET 9 SDK.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Push <i>foo.nupkg</i> to the default push source specified in the NuGet config file, using an API key:</dd>
<dd> <pre>dotnet nuget push foo.nupkg -k 4003d786-cc37-4004-bfdf-c4f3e8ef9b3a
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Push <i>foo.nupkg</i> to the official NuGet server, specifying an API key:</dd>
<dd> <pre>dotnet nuget push foo.nupkg -k 4003d786-cc37-4004-bfdf-c4f3e8ef9b3a -s https://api.nuget.org/v3/index.json
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Push <i>foo.nupkg</i> to the custom push source https://customsource, specifying an API key:</dd>
<dd> <pre>dotnet nuget push foo.nupkg -k 4003d786-cc37-4004-bfdf-c4f3e8ef9b3a -s https://customsource/
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Push <i>foo.nupkg</i> to the default push source specified in the NuGet config file:</dd>
<dd> <pre>dotnet nuget push foo.nupkg
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Push <i>foo.symbols.nupkg</i> to the default symbols source:</dd>
<dd> <pre>dotnet nuget push foo.symbols.nupkg
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Push <i>foo.nupkg</i> to the default push source specified in the NuGet config file, with a 360-second timeout:</dd>
<dd> <pre>dotnet nuget push foo.nupkg --timeout 360
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Push all <i>.nupkg</i> files in the current directory to the default push source specified in the NuGet config file:</dd>
<dd> <pre>dotnet nuget push &quot;*.nupkg&quot;
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Push all <i>.nupkg</i> files to the default push source specified in the NuGet config file, even if a 409 Conflict response is returned by an HTTP(S) server:</dd>
<dd> <pre>dotnet nuget push &quot;*.nupkg&quot; --skip-duplicate
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Push all <i>.nupkg</i> files in the current directory to a local feed directory:</dd>
<dd> <pre>dotnet nuget push &quot;*.nupkg&quot; -s c:\mydir
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>For pushing to Azure Artifacts, see Azure Artifacts’ push documentation.</dd>
</dl>
