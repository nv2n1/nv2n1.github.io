---
title: "dotnet-nuget-verify(1)"
name: "dotnet-nuget-verify"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotnet-nuget-verify/"
description: "dotnet-nuget-verify – Verifies a signed NuGet package."
---

<h2>dotnet nuget verify</h2>
<p><b>This article applies to:</b> ✔️ .NET 6 SDK and later versions</p> <h2>NAME</h2>
<p>dotnet-nuget-verify - Verifies a signed NuGet package.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dotnet nuget verify [&lt;package-path(s)&gt;]
    [--all]
    [--certificate-fingerprint &lt;FINGERPRINT&gt;]
    [-v|--verbosity &lt;LEVEL&gt;]
    [--configfile &lt;FILE&gt;]
dotnet nuget verify -h|--help
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The dotnet nuget verify command verifies a signed NuGet package. In .NET 10 and later versions, the command also outputs the package’s content hash, which might be useful to investigate lock file validation errors.</p> <p>This command requires a certificate root store that is valid for both code signing and timestamping. Also, this command may not be supported on some combinations of operating system and .NET SDK. For more information, see NuGet signed package verification.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>•</dt> 
<dd><b>package-path(s)</b><b></b></dd>
</dl> <p>Specifies the file path to the package(s) to be verified. Multiple position arguments can be passed in to verify multiple packages.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>--all</b><b></b></dd>
</dl> <p>Specifies that all verifications possible should be performed on the package(s). By default, only signatures are verified.</p> <p>This command currently supports only signature verification.</p> <dl> 
<dt>•</dt> 
<dd><b>--certificate-fingerprint &lt;FINGERPRINT&gt;</b><b></b></dd>
</dl> <p>Verify that the signer certificate matches with one of the specified SHA256 fingerprints. This option can be supplied multiple times to provide multiple fingerprints.</p> <dl> 
<dt>•</dt> 
<dd><b>-v|--verbosity &lt;LEVEL&gt;</b><b></b></dd>
</dl> <p>Sets the verbosity level of the command. Allowed values are q[uiet], m[inimal], n[ormal], d[etailed], and diag[nostic]. The default is minimal. For more information, see &lt;xref:Microsoft.Build.Framework.LoggerVerbosity&gt;.</p>
<p>The following table shows what is displayed for each verbosity level.</p>

<table> <tr style="border-bottom-style: solid;"> <td>​</td> <td>q[uiet]</td> <td>m[inimal]</td> <td>n[ormal]</td> <td>d[etailed]</td> <td>diag[nostic]</td> </tr> <tr> <td>Certificate chain Information</td> <td>❌</td> <td>❌</td> <td>❌</td> <td>✔️</td> <td>✔️</td> </tr> <tr> <td>Path to package being verified</td> <td>❌</td> <td>❌</td> <td>✔️</td> <td>✔️</td> <td>✔️</td> </tr> <tr> <td>Hashing algorithm used for signature</td> <td>❌</td> <td>❌</td> <td>✔️</td> <td>✔️</td> <td>✔️</td> </tr> <tr> <td>Author/Repository Certificate -&gt; SHA1 hash</td> <td>❌</td> <td>❌</td> <td>✔️</td> <td>✔️</td> <td>✔️</td> </tr> <tr> <td>Author/Repository Certificate -&gt; Issued By</td> <td>❌</td> <td>❌</td> <td>✔️</td> <td>✔️</td> <td>✔️</td> </tr> <tr> <td>Timestamp Certificate -&gt; Issued By</td> <td>❌</td> <td>❌</td> <td>✔️</td> <td>✔️</td> <td>✔️</td> </tr> <tr> <td>Timestamp Certificate -&gt; SHA-256 hash</td> <td>❌</td> <td>❌</td> <td>✔️</td> <td>✔️</td> <td>✔️</td> </tr> <tr> <td>Timestamp Certificate -&gt; Validity period</td> <td>❌</td> <td>❌</td> <td>✔️</td> <td>✔️</td> <td>✔️</td> </tr> <tr> <td>Timestamp Certificate -&gt; SHA1 hash</td> <td>❌</td> <td>❌</td> <td>✔️</td> <td>✔️</td> <td>✔️</td> </tr> <tr> <td>Timestamp Certificate -&gt; Subject name</td> <td>❌</td> <td>❌</td> <td>✔️</td> <td>✔️</td> <td>✔️</td> </tr> <tr> <td>Author/Repository Certificate -&gt; Subject name</td> <td>❌</td> <td>✔️</td> <td>✔️</td> <td>✔️</td> <td>✔️</td> </tr> <tr> <td>Author/Repository Certificate -&gt; SHA-256 hash</td> <td>❌</td> <td>✔️</td> <td>✔️</td> <td>✔️</td> <td>✔️</td> </tr> <tr> <td>Author/Repository Certificate -&gt; Validity period</td> <td>❌</td> <td>✔️</td> <td>✔️</td> <td>✔️</td> <td>✔️</td> </tr> <tr> <td>Author/Repository Certificate -&gt; Service index URL (If applicable)</td> <td>❌</td> <td>✔️</td> <td>✔️</td> <td>✔️</td> <td>✔️</td> </tr> <tr> <td>Package name being verified</td> <td>❌</td> <td>✔️</td> <td>✔️</td> <td>✔️</td> <td>✔️</td> </tr> <tr> <td>Type of signature (author or repository)</td> <td>❌</td> <td>✔️</td> <td>✔️</td> <td>✔️</td> <td>✔️</td> </tr>
</table>
<p>❌ indicates details that are <b>not</b> displayed. ✔️ indicates details that are displayed.</p> <p><b>--configfile &lt;FILE&gt;</b><b></b></p>
<p>The NuGet configuration file (<i>nuget.config</i>) to use. If specified, only the settings from this file will be used. If not specified, the hierarchy of configuration files from the current directory will be used. For more information, see Common NuGet Configurations.</p>
<p><b>-?|-h|--help</b><b></b></p>
<p>Prints out a description of how to use the command.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Verify <i>foo.nupkg</i>:</dd>
<dd> <pre>dotnet nuget verify foo.nupkg
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Verify multiple NuGet packages - <i>foo.nupkg</i> and <i>all .nupkg files in the directory specified</i>:</dd>
<dd> <pre>dotnet nuget verify foo.nupkg c:\mydir\*.nupkg
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Verify <i>foo.nupkg</i> signature matches with the specified certificate fingerprint:</dd>
<dd> <pre>dotnet nuget verify foo.nupkg --certificate-fingerprint CE40881FF5F0AD3E58965DA20A9F571EF1651A56933748E1BF1C99E537C4E039
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Verify <i>foo.nupkg</i> signature matches with one of the specified certificate fingerprints:</dd>
<dd> <pre>dotnet nuget verify foo.nupkg --certificate-fingerprint CE40881FF5F0AD3E58965DA20A9F571EF1651A56933748E1BF1C99E537C4E039 --certificate-fingerprint EC10992GG5F0AD3E58965DA20A9F571EF1651A56933748E1BF1C99E537C4E027
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Verify the signature of <i>foo.nupkg</i> by using settings (packagesources and trustedSigners) only from the specified <i>nuget.config</i> file:</dd>
<dd> <pre>dotnet nuget verify foo.nupkg --configfile ..\Settings\nuget.config
    </pre> </dd></dl>
