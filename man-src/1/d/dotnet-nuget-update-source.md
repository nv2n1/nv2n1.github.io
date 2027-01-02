---
title: "dotnet-nuget-update-source(1)"
name: "dotnet-nuget-update-source"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-nuget-update-source/"
description: "dotnet-nuget-update-source – Update a NuGet source."
---

<h2>dotnet nuget update source</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-nuget-update-source - Update a NuGet source.</p> <p>Use package sources that you trust.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet nuget update source &lt;NAME&gt; [--source &lt;SOURCE&gt;] [--username &lt;USER&gt;]
    [--password &lt;PASSWORD&gt;] [--store-password-in-clear-text]
    [--valid-authentication-types &lt;TYPES&gt;] [--configfile &lt;FILE&gt;]
dotnet nuget update source -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet nuget update source command updates an existing source in your NuGet configuration files.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>NAME</b><b></b></dd>
</dl> <p>Name of the source.</p> <h2>OPTIONS</h2>
<p><b>--configfile &lt;FILE&gt;</b><b></b></p>
<p>The NuGet configuration file (<i>nuget.config</i>) to use. If specified, only the settings from this file will be used. If not specified, the hierarchy of configuration files from the current directory will be used. For more information, see Common NuGet Configurations.</p>
<dl> 
<dt>•</dt> 
<dd><b>-p|--password &lt;PASSWORD&gt;</b><b></b></dd>
</dl> <p>Password to be used when connecting to an authenticated source.</p> <p>Be aware that encrypted passwords are only supported on Windows. Moreover, they can only be decrypted on the same machine and by the same user who originally encrypted them.</p> <dl> 
<dt>•</dt> 
<dd><b>-s|--source &lt;SOURCE&gt;</b><b></b></dd>
</dl> <p>Path to the package source.</p> <dl> 
<dt>•</dt> 
<dd><b>--store-password-in-clear-text</b><b></b></dd>
</dl> <p>Enables storing portable package source credentials by disabling password encryption.</p> <p>[!WARNING] Storing passwords in clear text is strongly discouraged. For more information on managing credentials securely, refer to the security best practices for consuming packages from private feeds.</p> <dl> 
<dt>•</dt> 
<dd><b>-u|--username &lt;USER&gt;</b><b></b></dd>
</dl> <p>Username to be used when connecting to an authenticated source.</p> <dl> 
<dt>•</dt> 
<dd><b>--valid-authentication-types &lt;TYPES&gt;</b><b></b></dd>
</dl> <p>Comma-separated list of valid authentication types for this source. Set this to basic if the server advertises NTLM or Negotiate and your credentials must be sent using the Basic mechanism, for instance when using a PAT with on-premises Azure DevOps Server. Other valid values include negotiate, kerberos, ntlm, and digest, but these values are unlikely to be useful.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Update a source with name of mySource:</dd>
<dd> <pre>dotnet nuget update source mySource --source c:\packages
    </pre> </dd></dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Security best practices for managing package source credentials</dd> 
<dt>•</dt> 
<dd>Package source sections in NuGet.config files</dd> 
<dt>•</dt> 
<dd>sources command (nuget.exe)</dd>
</dl>
