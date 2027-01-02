---
title: "dotnet-nuget-trust(1)"
name: "dotnet-nuget-trust"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-nuget-trust/"
description: "dotnet-nuget-trust – Gets or sets trusted signers to the NuGet configuration."
---

<h2>dotnet nuget trust</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-nuget-trust - Gets or sets trusted signers to the NuGet configuration.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet nuget trust [command] [Options]
dotnet nuget trust -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet nuget trust command manages the trusted signers. By default, NuGet accepts all authors and repositories. These commands allow you to specify only a specific subset of signers whose signatures will be accepted, while rejecting all others. For more information, see Common NuGet configurations. For details on what the nuget.config schema looks like, refer to the NuGet config file reference.</p> <p>This command requires a certificate root store that is valid for both code signing and timestamping. Also, this command may not be supported on some combinations of operating system and .NET SDK. For more information, see NuGet signed package verification.</p> <h2>OPTIONS</h2>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h3>Commands</h3>
<p>If no command is specified, the command will default to list.</p> <h3>list</h3>
<p>Lists all the trusted signers in the configuration. This option will include all the certificates (with fingerprint and fingerprint algorithm) each signer has. If a certificate has a preceding [U], it means that certificate entry has allowUntrustedRoot set as true.</p> <h3>Synopsis:</h3>
<dl> 
 
<dd> <pre>dotnet nuget trust list [--configfile &lt;PATH&gt;] [-h|--help] [-v, --verbosity &lt;LEVEL&gt;]
    </pre> </dd>
</dl> <h3>Options:</h3>
<p><b>--configfile &lt;FILE&gt;</b><b></b></p>
<p>The NuGet configuration file (<i>nuget.config</i>) to use. If specified, only the settings from this file will be used. If not specified, the hierarchy of configuration files from the current directory will be used. For more information, see Common NuGet Configurations.</p>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. The default is minimal. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p> <h3>sync</h3>
<p>Deletes the current list of certificates and replaces them with an up-to-date list from the repository.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet nuget trust sync &lt;NAME&gt; [--configfile &lt;PATH&gt;] [-h|--help] [-v, --verbosity &lt;LEVEL&gt;]
    </pre> </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>NAME</b><b></b></dd>
</dl> <p>The name of the existing trusted signer to sync.</p> <h3>Options:</h3>
<p><b>--configfile &lt;FILE&gt;</b><b></b></p>
<p>The NuGet configuration file (<i>nuget.config</i>) to use. If specified, only the settings from this file will be used. If not specified, the hierarchy of configuration files from the current directory will be used. For more information, see Common NuGet Configurations.</p>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. The default is minimal. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p> <h3>remove</h3>
<p>Removes any trusted signers that match the given name.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet nuget trust remove &lt;NAME&gt; [--configfile &lt;PATH&gt;] [-h|--help] [-v, --verbosity &lt;LEVEL&gt;]
    </pre> </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>NAME</b><b></b></dd>
</dl> <p>The name of the existing trusted signer to remove.</p> <h3>Options:</h3>
<p><b>--configfile &lt;FILE&gt;</b><b></b></p>
<p>The NuGet configuration file (<i>nuget.config</i>) to use. If specified, only the settings from this file will be used. If not specified, the hierarchy of configuration files from the current directory will be used. For more information, see Common NuGet Configurations.</p>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. The default is minimal. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p> <h3>author</h3>
<p>Adds a trusted signer with the given name, based on the author signature of the package.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet nuget trust author &lt;NAME&gt; &lt;PACKAGE&gt; [--allow-untrusted-root] [--configfile &lt;PATH&gt;] [-h|--help] [-v, --verbosity &lt;LEVEL&gt;]
    </pre> </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>NAME</b><b></b></dd>
</dl> <p>The name of the trusted signer to add. If NAME already exists in the configuration, the signature is appended.</p> <dl> 
<dt>•</dt> 
<dd><b>PACKAGE</b><b></b></dd>
</dl> <p>The given PACKAGE should be a local path to the signed <i>.nupkg</i> file.</p> <h3>Options:</h3>
<dl> 
<dt>•</dt> 
<dd><b>--allow-untrusted-root</b><b></b></dd>
</dl> <p>Specifies if the certificate for the trusted signer should be allowed to chain to an untrusted root. This is not recommended.</p> <p><b>--configfile &lt;FILE&gt;</b><b></b></p>
<p>The NuGet configuration file (<i>nuget.config</i>) to use. If specified, only the settings from this file will be used. If not specified, the hierarchy of configuration files from the current directory will be used. For more information, see Common NuGet Configurations.</p>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. The default is minimal. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p> <h3>repository</h3>
<p>Adds a trusted signer with the given name, based on the repository signature or countersignature of a signed package.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet nuget trust repository &lt;NAME&gt; &lt;PACKAGE&gt; [--allow-untrusted-root] [--configfile &lt;PATH&gt;] [-h|--help] [--owners &lt;LIST&gt;] [-v, --verbosity &lt;LEVEL&gt;]
    </pre> </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>NAME</b><b></b></dd>
</dl> <p>The name of the trusted signer to add. If NAME already exists in the configuration, the signature is appended.</p> <dl> 
<dt>•</dt> 
<dd><b>PACKAGE</b><b></b></dd>
</dl> <p>The given PACKAGE should be a local path to the signed <i>.nupkg</i> file.</p> <h3>Options:</h3>
<dl> 
<dt>•</dt> 
<dd><b>--allow-untrusted-root</b><b></b></dd>
</dl> <p>Specifies if the certificate for the trusted signer should be allowed to chain to an untrusted root. This is not recommended.</p> <p><b>--configfile &lt;FILE&gt;</b><b></b></p>
<p>The NuGet configuration file (<i>nuget.config</i>) to use. If specified, only the settings from this file will be used. If not specified, the hierarchy of configuration files from the current directory will be used. For more information, see Common NuGet Configurations.</p>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<dl> 
<dt>•</dt> 
<dd><b>--owners &lt;LIST&gt;</b><b></b></dd>
</dl> <p>Semicolon-separated list of trusted owners to further restrict the trust of a repository.</p> <p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. The default is minimal. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p> <h3>certificate</h3>
<p>Adds a trusted signer with the given name, based on a certificate fingerprint.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet nuget trust certificate &lt;NAME&gt; &lt;FINGERPRINT&gt; [--algorithm &lt;ALGORITHM&gt;] [--allow-untrusted-root] [--configfile &lt;PATH&gt;] [-h|--help] [-v, --verbosity &lt;LEVEL&gt;]
    </pre> </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>NAME</b><b></b></dd>
</dl> <p>The name of the trusted signer to add. If a trusted signer with the given name already exists, the certificate item is added to that signer. Otherwise a trusted author is created with a certificate item from the given certificate information.</p> <dl> 
<dt>•</dt> 
<dd><b>FINGERPRINT</b><b></b></dd>
</dl> <p>The fingerprint of the certificate.</p> <h3>Options:</h3>
<dl> 
<dt>•</dt> 
<dd><b>--algorithm &lt;ALGORITHM&gt;</b><b></b></dd>
</dl> <p>Specifies the hash algorithm used to calculate the certificate fingerprint. Defaults to SHA256. Values supported are SHA256, SHA384 and SHA512.</p> <dl> 
<dt>•</dt> 
<dd><b>--allow-untrusted-root</b><b></b></dd>
</dl> <p>Specifies if the certificate for the trusted signer should be allowed to chain to an untrusted root. This is not recommended.</p> <p><b>--configfile &lt;FILE&gt;</b><b></b></p>
<p>The NuGet configuration file (<i>nuget.config</i>) to use. If specified, only the settings from this file will be used. If not specified, the hierarchy of configuration files from the current directory will be used. For more information, see Common NuGet Configurations.</p>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. The default is minimal. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p> <h3>source</h3>
<p>Adds a trusted signer based on a given package source.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet nuget trust source &lt;NAME&gt; [--configfile &lt;PATH&gt;] [-h|--help] [--owners &lt;LIST&gt;] [--source-url] [-v, --verbosity &lt;LEVEL&gt;]
    </pre> </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>NAME</b><b></b></dd>
</dl> <p>The name of the trusted signer to add. If only &lt;NAME&gt; is provided without --&lt;source-url&gt;, the package source from your NuGet configuration files with the same name is added to the trusted list. If &lt;NAME&gt; already exists in the configuration, the package source is appended to it.</p> <h3>Options:</h3>
<p><b>--configfile &lt;FILE&gt;</b><b></b></p>
<p>The NuGet configuration file (<i>nuget.config</i>) to use. If specified, only the settings from this file will be used. If not specified, the hierarchy of configuration files from the current directory will be used. For more information, see Common NuGet Configurations.</p>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p>
<dl> 
<dt>•</dt> 
<dd><b>--owners &lt;LIST&gt;</b><b></b></dd>
</dl> <p>Semicolon-separated list of trusted owners to further restrict the trust of a repository.</p> <dl> 
<dt>•</dt> 
<dd><b>--source-url</b><b></b></dd>
</dl> <p>If a source-url is provided, it must be a v3 package source URL (like https://api.nuget.org/v3/index.json). Other package source types are not supported.</p> <p><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></p>
<p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. The default is minimal. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>List trusted signers:</dd>
<dd> <pre>dotnet nuget trust list
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Trust source <i>NuGet</i> in specified <i>nuget.config</i> file:</dd>
<dd> <pre>dotnet nuget trust source NuGet --configfile ..\nuget.config
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Trust an author from signed nupkg package file <i>foo.nupkg</i>:</dd>
<dd> <pre>dotnet nuget trust author PackageAuthor .\foo.nupkg
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Trust a repository from signed nupkg package file <i>foo.nupkg</i>:</dd>
<dd> <pre>dotnet nuget trust repository PackageRepository .\foo.nupkg
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Trust a package signing certificate using its SHA256 fingerprint:</dd>
<dd> <pre>  dotnet nuget trust certificate MyCert  F99EC8CDCE5642B380296A19E22FA8EB3AEF1C70079541A2B3D6E4A93F5E1AFD --algorithm SHA256
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Trust owners <i>Nuget</i> and <i>Microsoft</i> from the repository https://api.nuget.org/v3/index.json:</dd>
<dd> <pre>  dotnet nuget trust source NuGetTrust --source-url https://api.nuget.org/v3/index.json --owners &quot;Nuget;Microsoft&quot;
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Remove trusted signer named <i>NuGet</i> from specified <i>nuget.config</i> file:</dd>
<dd> <pre>  dotnet nuget trust remove NuGet --configfile ..\nuget.config
    </pre> </dd></dl>
