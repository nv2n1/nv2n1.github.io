---
title: "dotnet-sdk-check(1)"
name: "dotnet-sdk-check"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-sdk-check/"
description: "dotnet-sdk-check – Lists the latest available version of the .NET SDK and .NET Runtime, for each feature band."
---

<h2>dotnet sdk check</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-sdk-check - Lists the latest available version of the .NET SDK and .NET Runtime, for each feature band.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet sdk check
dotnet sdk check -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet sdk check command makes it easier to track when new versions of the SDK and Runtimes are available. Within each feature band it tells you:</p>
<dl> 
<dt>•</dt> 
<dd>The latest available version of the .NET SDK and .NET Runtime.</dd> 
<dt>•</dt> 
<dd>Whether your installed versions are up-to-date or out of support.</dd>
</dl>
<p>Here’s an example of output from the command:</p>
<dl> 
 
<dd> <pre>.NET SDKs:
Version      Status
----------------------------------------
3.1.426      .NET 3.1 is out of support.
7.0.103      Up to date.
7.0.200      Patch 7.0.201 is available.
.NET Runtimes:
Name                              Version      Status
--------------------------------------------------------------------------
Microsoft.AspNetCore.App          5.0.17       .NET 5.0 is out of support.
Microsoft.NETCore.App             5.0.17       .NET 5.0 is out of support.
Microsoft.WindowsDesktop.App      5.0.17       .NET 5.0 is out of support.
Microsoft.NETCore.App             6.0.10       Patch 6.0.14 is available.
Microsoft.NETCore.App             6.0.11       Patch 6.0.14 is available.
Microsoft.NETCore.App             6.0.13       Patch 6.0.14 is available.
Microsoft.AspNetCore.App          7.0.3        Up to date.
Microsoft.NETCore.App             7.0.3        Up to date.
Microsoft.WindowsDesktop.App      7.0.3        Up to date.
The latest versions of .NET can be installed from https://aka.ms/dotnet-core-download. For more information about .NET lifecycles, see https://aka.ms/dotnet-core-support.
    </pre> </dd>
</dl> <h2>OPTIONS</h2>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Show up-to-date status of installed .NET SDKs and .NET Runtimes.</dd>
<dd> <pre>dotnet sdk check
    </pre> </dd></dl> <h2>SEE ALSO</h2>
<p>To get similar SDK status information as a build warning for the SDK that your build resolves, set the CheckSdkVulnerabilities MSBuild property to true in your project. See NETSDK1238, NETSDK1239, and NETSDK1240.</p>
