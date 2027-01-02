---
title: "dotnet-nuget-add-source(1)"
name: "dotnet-nuget-add-source"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-nuget-add-source/"
description: "dotnet-nuget-add-source – Add a NuGet source."
---

<h2>dotnet nuget add source</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-nuget-add-source - Add a NuGet source.</p> <p>Use package sources that you trust.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet nuget add source &lt;PACKAGE_SOURCE_PATH&gt; [--name &lt;SOURCE_NAME&gt;] [--username &lt;USER&gt;]
    [--password &lt;PASSWORD&gt;] [--store-password-in-clear-text]
    [--valid-authentication-types &lt;TYPES&gt;] [--configfile &lt;FILE&gt;] [--allow-insecure-connections]
dotnet nuget add source -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet nuget add source command adds a new package source to your NuGet configuration files.</p> <p>[!WARNING] When adding multiple package sources, be careful not to introduce a dependency confusion vulnerability.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>PACKAGE_SOURCE_PATH</b><b></b></dd>
</dl> <p>Path to the package source.</p> <h2>OPTIONS</h2>
<p><b>--configfile &lt;FILE&gt;</b><b></b></p>
<p>The NuGet configuration file (<i>nuget.config</i>) to use. If specified, only the settings from this file will be used. If not specified, the hierarchy of configuration files from the current directory will be used. For more information, see Common NuGet Configurations.</p>
<dl> 
<dt>•</dt> 
<dd><b>--allow-insecure-connections</b><b></b></dd>
</dl> <p>Allows HTTP connections for adding or updating packages. This method is not secure. Available since .NET 9 SDK.</p> <dl> 
<dt>•</dt> 
<dd><b>-n|--name &lt;SOURCE_NAME&gt;</b><b></b></dd>
</dl> <p>Name of the source.</p> <dl> 
<dt>•</dt> 
<dd><b>-p|--password &lt;PASSWORD&gt;</b><b></b></dd>
</dl> <p>Password to be used when connecting to an authenticated source.</p> <p>Be aware that encrypted passwords are only supported on Windows. Moreover, they can only be decrypted on the same machine and by the same user who originally encrypted them.</p> <dl> 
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
<dd>Add nuget.org as a source:</dd>
<dd> <pre>dotnet nuget add source https://api.nuget.org/v3/index.json -n nuget.org
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Add c:\packages as a local source:</dd>
<dd> <pre>dotnet nuget add source c:\packages
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Add a source that needs authentication:</dd>
<dd> <pre>dotnet nuget add source https://someServer/myTeam -n myTeam -u myUsername -p myPassword
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Add a source that needs authentication (then go install credential provider):</dd>
<dd> <pre>dotnet nuget add source https://azureartifacts.microsoft.com/myTeam -n myTeam
    </pre> </dd></dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Security best practices for managing package source credentials</dd> 
<dt>•</dt> 
<dd>Package source sections in NuGet.config files</dd> 
<dt>•</dt> 
<dd>sources command (nuget.exe)</dd>
</dl>
