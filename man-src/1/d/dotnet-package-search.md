---
title: "dotnet-package-search(1)"
name: "dotnet-package-search"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-package-search/"
description: "dotnet-package-search – Searches for a NuGet package."
---

<h2>dotnet package search</h2>
<p><b>This article applies to:</b> ✔️ .NET 8.0.2xx SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-package-search - Searches for a NuGet package.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet package search &lt;SEARCH TERM&gt; [--configfile &lt;FILE&gt;] [--exact-match] [--format &lt;FORMAT OPTION&gt;]
    [--interactive] [--prerelease] [--skip &lt;NUMBER&gt;] [--source &lt;SOURCE&gt;] [--take &lt;NUMBER&gt;]
    [--verbosity &lt;VERBOSITY VALUE&gt;]
dotnet package search -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet package search command searches for a NuGet package.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>search terms</b><b></b></dd>
</dl> <p>Specifies the search term to filter results. Use this argument to search for packages matching the provided query. Example: dotnet package search json.</p> <h2>OPTIONS</h2>
<p><b>--configfile &lt;FILE&gt;</b><b></b></p>
<p>The NuGet configuration file (<i>nuget.config</i>) to use. If specified, only the settings from this file will be used. If not specified, the hierarchy of configuration files from the current directory will be used. For more information, see Common NuGet Configurations.</p>
<dl> 
<dt>•</dt> 
<dd><b>--exact-match</b><b></b></dd>
</dl> <p>This option narrows the search to only include packages whose IDs exactly match the specified search term, effectively filtering out any partial matches. It provides a concise list of all available versions for the identified package. Causes --take and --skip options to be ignored. Utilize this option to display all available versions of a specified package.</p> <dl> 
<dt>•</dt> 
<dd><b>--format</b><b></b></dd>
</dl> <p>The format options are table and json. The default is table.</p> <p><b>--interactive</b><b></b></p>
<p>Allows the command to stop and wait for user input or action. For example, to complete authentication.</p>
<dl> 
<dt>•</dt> 
<dd><b>--prerelease</b><b></b></dd>
</dl> <p>Allow prerelease packages to be shown.</p> <dl> 
<dt>•</dt> 
<dd><b>--skip</b><b></b></dd>
</dl> <p>The number of results to skip, for pagination. The default value is 0.</p> <dl> 
<dt>•</dt> 
<dd><b>--source &lt;SOURCE&gt;</b><b></b></dd>
</dl> <p>The package source to search. You can pass multiple –source options to search multiple package sources.</p> <dl> 
<dt>•</dt> 
<dd><b>--take</b><b></b></dd>
</dl> <p>The number of results to return. The default value is 20.</p> <p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Search NuGet.org for packages that match the search term “Newtonsoft.Json,” and render the output as a table with up to 20 packages:</dd>
<dd> <pre>dotnet package search Newtonsoft.Json --source https://api.nuget.org/v3/index.json
    </pre> </dd> 
 
<dd> <pre>    Source: https://api.nuget.org/v3/index.json
    | Package ID                                  | Latest Version | Owners | Downloads       |
    |---------------------------------------------|----------------|--------|-----------------|
    | Newtonsoft.Json                             | 13.0.3         |        | 3,829,822,911   |
    |---------------------------------------------|----------------|--------|-----------------|
    | Newtonsoft.Json.Bson                        | 1.0.2          |        | 554,641,545     |
    |---------------------------------------------|----------------|--------|-----------------|
    | Newtonsoft.Json.Schema                      | 3.0.15         |        | 39,648,430      |
    |---------------------------------------------|----------------|--------|-----------------|
    | Microsoft.AspNetCore.Mvc.NewtonsoftJson     | 7.0.12         |        | 317,067,823     |
    |---------------------------------------------|----------------|--------|-----------------|
    ...
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Search NuGet.org for packages that match the search term “Newtonsoft.Json,” and render the output as json.</dd>
<dd> <pre>dotnet package search Newtonsoft.Json --source https://api.nuget.org/v3/index.json --format json
    </pre> </dd> 
 
<dd> <pre>    {
    &quot;version&quot;: 2,
    &quot;problems&quot;: [],
    &quot;searchResult&quot;: [
        {
        &quot;sourceName&quot;: &quot;https://api.nuget.org/v3/index.json&quot;,
        &quot;packages&quot;: [
            {
            &quot;id&quot;: &quot;Newtonsoft.Json&quot;,
            &quot;latestVersion&quot;: &quot;13.0.3&quot;,
            &quot;totalDownloads&quot;: 4456137550,
            &quot;owners&quot;: &quot;dotnetfoundation, jamesnk, newtonsoft&quot;
            },
            {
            &quot;id&quot;: &quot;Newtonsoft.Json.Bson&quot;,
            &quot;latestVersion&quot;: &quot;1.0.2&quot;,
            &quot;totalDownloads&quot;: 655362732,
            &quot;owners&quot;: &quot;dotnetfoundation, jamesnk, newtonsoft&quot;
            },
            {
            &quot;id&quot;: &quot;Newtonsoft.Json.Schema&quot;,
            &quot;latestVersion&quot;: &quot;3.0.15&quot;,
            &quot;totalDownloads&quot;: 46062119,
            &quot;owners&quot;: &quot;jamesnk, newtonsoft&quot;
            },
            {
            &quot;id&quot;: &quot;Microsoft.AspNetCore.Mvc.NewtonsoftJson&quot;,
            &quot;latestVersion&quot;: &quot;8.0.3&quot;,
            &quot;totalDownloads&quot;: 372202749,
            &quot;owners&quot;: &quot;aspnet, dotnetframework, Microsoft&quot;
            },
            {
            &quot;id&quot;: &quot;Newtonsoft.Json.Encryption&quot;,
            &quot;latestVersion&quot;: &quot;2.2.0&quot;,
            &quot;totalDownloads&quot;: 113101,
            &quot;owners&quot;: &quot;simoncropp&quot;
            }
        ]
        }
    ]
    }
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Search NuGet.org for packages using the search term “Newtonsoft.Json,” show only two results, and skip the first packages in the search result:</dd>
<dd> <pre>dotnet package search Newtonsoft.Json --source https://api.nuget.org/v3/index.json --skip 1 --take 2
    </pre> </dd> 
 
<dd> <pre>    Source: https://api.nuget.org/v3/index.json
    | Package ID                                  | Latest Version | Owners | Downloads       |
    |---------------------------------------------|----------------|--------|-----------------|
    | Newtonsoft.Json.Bson                        | 1.0.2          |        | 554,641,545     |
    | Newtonsoft.Json.Schema                      | 3.0.15         |        | 39,648,430      |
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Search for packages that exactly match “Newtonsoft.Json” and list all available versions of it, ignoring any packages that contain “Newtonsoft.Json” as a part of their name or description but don’t match it exactly:</dd>
<dd> <pre>dotnet package search Newtonsoft.Json --source https://api.nuget.org/v3/index.json --exact-match
    </pre> </dd> 
 
<dd> <pre>    Source: https://api.nuget.org/v3/index.json
    | Package ID                                  | Version | Owners | Downloads       |
    |---------------------------------------------|---------|--------|-----------------|
    | Newtonsoft.Json                             | 13.0.3  |        | 3,829,822,911   |
    </pre> </dd></dl>
