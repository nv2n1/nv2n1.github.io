---
title: "dotnet-workload-config(1)"
name: "dotnet-workload-config"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-workload-config/"
description: "dotnet-workload-config – Enables or disables workload-set update mode."
---

<h2>dotnet workload config</h2>
<p><b>This article applies to:</b> ✔️ .NET 8.0.400 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-workload-config - Enables or disables workload-set update mode.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet workload config
[--update-mode [&lt;workload-set&gt;|&lt;manifests&gt;]]
dotnet workload config -?|-h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>For more information about the dotnet workload config command, see .NET SDK workload sets.</p> <h2>OPTIONS</h2>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<dl> 
<dt>•</dt> 
<dd><b>--update-mode [&lt;workload-set&gt;|&lt;manifests&gt;]</b><b></b></dd>
</dl> <p>Controls whether updates look for workload set versions or individual manifest versions. To display the current mode, specify this option without an argument. For more information, see .NET SDK workload sets.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Enable workload-set update mode:</dd>
<dd> <pre>dotnet workload config --update-mode workload-set
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Disable workload-set update mode:</dd>
<dd> <pre>dotnet workload config --update-mode manifests
    </pre> </dd></dl>
