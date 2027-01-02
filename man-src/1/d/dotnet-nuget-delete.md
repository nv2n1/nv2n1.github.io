---
title: "dotnet-nuget-delete(1)"
name: "dotnet-nuget-delete"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-nuget-delete/"
description: "dotnet-nuget-delete – Deletes or unlists a package from the server."
---

<h2>dotnet nuget delete</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-nuget-delete - Deletes or unlists a package from the server.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet nuget delete [&lt;PACKAGE_NAME&gt; &lt;PACKAGE_VERSION&gt;] [--force-english-output]
    [--interactive] [-k|--api-key &lt;API_KEY&gt;] [--no-service-endpoint]
    [--non-interactive] [-s|--source &lt;SOURCE&gt;]
dotnet nuget delete -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet nuget delete command deletes or unlists a package from the server. For nuget.org (https://www.nuget.org/), the action is to unlist the package.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>PACKAGE_NAME</b><b></b></dd>
</dl> <p>Name/ID of the package to delete.</p> <dl> 
<dt>•</dt> 
<dd><b>PACKAGE_VERSION</b><b></b></dd>
</dl> <p>Version of the package to delete.</p> <h2>OPTIONS</h2>
<dl> 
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
<dd><b>--no-service-endpoint</b><b></b></dd>
</dl> <p>By default, the command appends “/api/v2/package” to the specified URL. This option is for custom feeds that must use the exact source URL as specified with the --source option. For more information, see the --source option later in this article.</p> <dl> 
<dt>•</dt> 
<dd><b>--non-interactive</b><b></b></dd>
</dl> <p>Doesn’t prompt for user input or confirmations.</p> <dl> 
<dt>•</dt> 
<dd><b>-s|--source &lt;SOURCE&gt;</b><b></b></dd>
</dl> <p>Specifies the server URL. The URL specified by using this option can be either V2 (https://www.nuget.org/api/v2/) or V3 (https://api.nuget.org/v3/index.json). For private feeds, replace the host name (for example, %hostname%/api/v3/index.json).</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Deletes version 1.0 of package Microsoft.AspNetCore.Mvc:</dd>
<dd> <pre>dotnet nuget delete Microsoft.AspNetCore.Mvc 1.0
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Deletes version 1.0 of package Microsoft.AspNetCore.Mvc, not prompting user for credentials or other input:</dd>
<dd> <pre>dotnet nuget delete Microsoft.AspNetCore.Mvc 1.0 --non-interactive
    </pre> </dd></dl>
