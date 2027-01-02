---
title: "dotnet-nuget-locals(1)"
name: "dotnet-nuget-locals"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-nuget-locals/"
description: "dotnet-nuget-locals – Clears or lists local NuGet resources."
---

<h2>dotnet nuget locals</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-nuget-locals - Clears or lists local NuGet resources.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet nuget locals &lt;CACHE_LOCATION&gt; [(-c|--clear)|(-l|--list)] [--force-english-output]
dotnet nuget locals -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet nuget locals command clears or lists local NuGet resources in the http-request cache, temporary cache, or machine-wide global packages folder.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>CACHE_LOCATION</b><b></b></dd>
</dl> <p>The cache location to list or clear. It accepts one of the following values:</p>
<dl> 
<dt>•</dt> 
<dd>all - Indicates that the specified operation is applied to all cache types: http-request cache, global packages cache, temporary cache, and plugins cache.</dd> 
<dt>•</dt> 
<dd>http-cache - Indicates that the specified operation is applied only to the http-request cache. The other cache locations aren’t affected.</dd> 
<dt>•</dt> 
<dd>global-packages - Indicates that the specified operation is applied only to the global packages cache. The other cache locations aren’t affected.</dd> 
<dt>•</dt> 
<dd>temp - Indicates that the specified operation is applied only to the temporary cache. The other cache locations aren’t affected.</dd> 
<dt>•</dt> 
<dd>plugins-cache - Indicates that the specified operation is applied only to the plugins cache. The other cache locations aren’t affected.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>--force-english-output</b><b></b></dd>
</dl> <p>Forces the application to run using an invariant, English-based culture.</p> <p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<dl> 
<dt>•</dt> 
<dd><b>-c|--clear</b><b></b></dd>
</dl> <p>The clear option executes a clear operation on the specified cache type. The contents of the cache directories are deleted recursively. The executing user/group must have permission to the files in the cache directories. If not, an error is displayed indicating the files/folders that weren’t cleared.</p> <dl> 
<dt>•</dt> 
<dd><b>-l|--list</b><b></b></dd>
</dl> <p>The list option is used to display the location of the specified cache type.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Displays the paths of all the local cache directories (http-cache directory, global-packages cache directory, temporary cache directory, and plugins cache directory):</dd>
<dd> <pre>dotnet nuget locals all -l
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Displays the path for the local http-cache directory:</dd>
<dd> <pre>dotnet nuget locals http-cache --list
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Displays the path for the local plugins cache directory:</dd>
<dd> <pre>dotnet nuget locals plugins-cache --list
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Clears all files from all local cache directories (http-cache directory, global-packages cache directory, temporary cache directory, and plugins cache directory):</dd>
<dd> <pre>dotnet nuget locals all --clear
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Clears all files in local global-packages cache directory:</dd>
<dd> <pre>dotnet nuget locals global-packages -c
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Clears all files in local temporary cache directory:</dd>
<dd> <pre>dotnet nuget locals temp -c
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Clears all files in local plugins cache directory:</dd>
<dd> <pre>dotnet nuget locals plugins-cache -c
    </pre> </dd></dl> <h3>Troubleshooting</h3>
<p>For information on common problems and errors while using the dotnet nuget locals command, see Managing the NuGet cache.</p>
